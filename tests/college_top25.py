"""Run: python3 tests/college_top25.py ../niblet-cli/niblet (no network).

"Top 25" must request the division scoreboard (groups=50 basketball, groups=80
FBS) and keep only games with a team ranked 1-25. Team Focus and conferences
are not rank-filtered.
"""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
runtime = str(Path(sys.argv[1]).resolve())
base = json.loads((root / "tests/ncaaf_event.json").read_text())


def event(identity, home_rank, away_rank, team="T1"):
    game = copy.deepcopy(base)
    game["id"] = identity
    game["date"] = "2026-11-04T23:00Z"
    competitors = game["competitions"][0]["competitors"]
    competitors[0]["team"]["id"] = team
    for competitor, rank in zip(competitors, (home_rank, away_rank)):
        competitor.pop("curatedRank", None)
        if rank is not None:
            competitor["curatedRank"] = {"current": rank}
    return game


events = [
    event("ranked-home", 5, 99),
    event("ranked-away", 99, 25),
    event("unranked", 99, 99, "UNR"),
    event("no-rank-key", None, None),
    event("rank-26", 26, 99),
]
ranked = ["ranked-away", "ranked-home"]
everything = sorted(e["id"] for e in events)

with tempfile.TemporaryDirectory() as temporary:
    tmp = Path(temporary)
    (tmp / "pixel.png").write_bytes((root / "apps/nhlnextgame/images/ana.png").read_bytes())
    for league, division in (("ncaam", "50"), ("ncaaw", "50"), ("ncaaf", "80")):
        app = root / f"apps/{league}scores"
        shutil.copytree(app / "logos", tmp / "logos", dirs_exist_ok=True)
        source = (app / f"{league}_scores.star").read_text()
        source = source.replace("def main(config):", "def app_main(config):", 1)
        source = source.replace("def get_cachable_data(", "def original_get_cachable_data(", 1)
        if league == "ncaaf":
            all_call = 'get_scores(API + "?limit=300&groups=%s", {"timezone": "UTC"}, "%s", %s)'
        else:
            all_call = 'get_scores({LEAGUE: API + "?limit=300&groups=%s"}, "%s", %s)'
            team_call = 'get_scores({LEAGUE: API + "?limit=300&groups=%s&dates=20261103-20261110"}, "%s", %s)'
        team_call = all_call if league == "ncaaf" else team_call
        # Replace only HTTP access. Any query not in FIXTURES (e.g. no groups) fails.
        source += f'''
load("pixel.png", TEST_LOGO = "file")
FIXTURES = {{q: json.decode({json.dumps(json.dumps(events))}) for q in ["limit=300&groups={division}", "limit=300&groups=2"]}}
def get_cachable_data(url, ttl_seconds = CACHE_TTL_SECONDS):
    if "/scoreboard" not in url:
        return TEST_LOGO.readall()
    query = url.strip().split("?", 1)[1].split("&dates=")[0]
    if query not in FIXTURES:
        fail("unexpected scoreboard query: " + url)
    return json.encode({{"events": FIXTURES[query]}})

def ids(scores):
    return sorted([s["id"] for s in scores])

def main(config):
    for got, expected, case in [
        (ids({all_call % (division, "all", "True")}), {json.dumps(ranked)}, "top 25"),
        (ids({all_call % ("2", "all", "False")}), {json.dumps(everything)}, "conference"),
        (ids({team_call % (division, "UNR", "True")}), ["unranked"], "team focus"),
    ]:
        if got != expected:
            fail("%s: expected %s, got %s" % (case, expected, got))
    if not app_main(config):
        fail("app rendered nothing for " + str(config.get("conferenceType")))
    return [render.Root(child = render.Text("OK"))]
'''
        path = tmp / f"{league}.star"
        path.write_text(source)
        for setting in ([], ["conferenceType=0"], ["conferenceType=2"], ["conferenceType=0", "selectedTeam=UNR"]):
            result = subprocess.run([runtime, "render", str(path), *setting, "--now", "2026-11-04T18:00:00Z",
                                     "--output", str(tmp / "test.webp"), "--silent"], capture_output=True, text=True)
            assert result.returncode == 0, (league, setting, result.stderr[-800:])
        print(f"{league}: Top 25 requests groups={division} and keeps only ranked games; conference and team focus unfiltered")
