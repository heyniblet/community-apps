<!-- community-maintenance:start -->
## Community maintenance

This community-maintained version includes updates to Starlark source, previews, compared with the shared Tronbyt ancestor in the September 21, 2026 audit. Original author and license notices remain in the source, manifest, and any original documentation below. Maintenance credit does not replace original authorship.

Original authors and other contributors can follow [Updating your app](../../docs/UPDATING_YOUR_APP.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md). Preserve app IDs, settings compatibility, original credits, and applicable licenses. Describe changes and actual test results in your pull request.

See [known compatibility differences](../../docs/COMPATIBILITY.md) and [maintenance history](../../docs/MAINTENANCE.md). These notes do not certify live integration or compatibility with every runtime. Earlier setup instructions below may describe the upstream version.
<!-- community-maintenance:end -->

# NCAA Womens Basketball Scores for Tidbyt

Displays live NCAA Womens Basketball scores and gambling odds for upcoming games. Updated every 2 minutes. No API key required.

![NCAA Womens Basketball Scores for Tidbyt](screenshot.png)



### September 21 score-data resilience

Edwin adapted the missing-odds and series-summary fixes from [Luke Solomon’s upstream change](https://github.com/tronbyt/apps/commit/edf5e1f5cb7ff319e8d805ae6a6f7325b1a51cf2) across the score apps. Missing optional odds, series summaries, or notes no longer abort playback. Unavailable odds stay blank; scores and final status remain visible. Existing settings, game ordering, and card timing are preserved. Offline missing-field and full-sequence renders are covered by `tests/sports_playback.py`; this does not certify provider availability or physical display playback.

Live score replacement between cards is enabled with League Name or Game Info headers. Current Time headers keep complete snapshot playback: their predicted per-card clocks must not be rebased midway through a sequence. Refresh scheduling remains independent of playback in all modes.

### Timezone setup (local change)

The Location prompt is replaced by an optional **Timezone** field. Leave it
blank to follow the device timezone, or enter an IANA name such as
`America/New_York` or `Europe/London`. A host that supplies no device timezone
uses UTC. Coordinates and city lookup are no longer needed.

Cloud's reviewed upgrade copies the old location timezone into the new field,
preserving saved choices and the previous New York default when no location was
saved. Clear the migrated field to follow the device instead. The app also
accepts a legacy location in direct render configurations when the new field
is absent. Teams, styling, ordering, card timing and refresh behavior are unchanged.
This requires a new catalog release and configuration migration; it is not live.

Validation: all 12 timezone/schema cases and the existing full sports playback
regression passed with the card-capable Niblet runtime, with network access
denied. Formatter and lint passed. Live provider and physical-screen checks
were not repeated for this setup-only change.

## Timezone settings (September 2026)

Timezone is now a searchable IANA timezone setting. Leave it blank to follow the display timezone. Existing installations retain their previous effective timezone through the reviewed Cloud migration.

Downstream change, original authorship retained. Requires the Niblet runtime with timezone Text metadata. All changed schemas were evaluated with networking denied. Migration and rendering evidence is recorded in the timezone release audit; schema checks alone do not certify live provider behavior.

### December 2026: Top 25 filter (local change)

**Conference: Top 25** used to show ESPN's default scoreboard, which is not a
Top 25 list. On days with no ranked games, it showed only unranked teams. Top 25
now loads the Division I scoreboard (`groups=50`) and keeps only games where
at least one team has an ESPN rank from 1 to 25. When no ranked team plays,
the app skips its turn in the rotation. With a Team Focus team selected, all of
that team's games are shown, ranked or not.

Choosing a conference still shows every game involving that conference's
teams, including non-conference opponents, and the setting now says so.
Settings and app IDs are unchanged, so no reinstall or migration is needed.

Validation: `tests/college_top25.py` (offline fixtures: ranked, unranked,
missing-rank and rank-26 games; conference and team-focus views), the existing
score-app regressions, and `niblet lint`, `check` and `format`. Not yet checked
against live ESPN or on a physical display.

Not live yet: this ships in a later catalog-apps source-pin bump and Cloud
catalog rollout, together with other pending catalog changes.
