# Modified in this community-maintained version; see Git history for contributors.
# Original author and license notices are retained below.
# See README.md for maintenance and compatibility notes.

"""
Applet: WorldCapitals
Summary: Displays a world capital
Description: Displays a world capital daily, hourly or at random on refresh.
Author: Jake Manske
"""

load("countries.star", "COUNTRIES")
load("flags.star", "FLAGS")
load("random.star", "random")
load("render.star", "canvas", "render")
load("schema.star", "schema")
load("time.star", "time")

# start on Jan 1 2023
REFERENCE_DATE = time.parse_time("2023-01-01T00:00:00Z")

def main(config):
    """ gets the country based on the current configuration

    Args:
        config (dict): configuration for the app
    Returns:
        widget to display
    """

    scale = 2 if canvas.is2x() else 1
    font = "terminus-12" if scale == 2 else "tom-thumb"

    region = config.get("region") or "all"
    codes = [code for code, row in COUNTRIES.items() if row[0] == region] or COUNTRIES.keys()
    frequency = config.get("frequency", "24")
    if frequency == "0":
        index = random.number(0, len(codes) - 1)
    else:
        hours = (time.now() - REFERENCE_DATE).hours
        index = int(hours // (1 if frequency == "1" else 24)) % len(codes)

    code = codes[index]
    _, capital_city, names = COUNTRIES[code]
    country_name = names.get(config.get("language"), names["eng"])
    flag = FLAGS[code].readall()

    # render the widget
    return render.Root(
        child = render.Column(
            main_align = "center",
            cross_align = "center",
            expanded = True,
            children = [
                render.Marquee(
                    align = "center",
                    child = render.Text(
                        content = country_name,
                        font = font,
                    ),
                    width = canvas.width(),
                ),
                render.Image(
                    src = flag,
                    height = 19 * scale,
                ),
                render.Box(
                    height = 1 * scale,
                ),
                render.Marquee(
                    align = "center",
                    child = render.Text(
                        content = capital_city,
                        font = font,
                    ),
                    width = canvas.width(),
                ),
            ],
        ),
    )

def get_schema():
    region_options = [
        schema.Option(
            display = "All",
            value = "all",
        ),
        schema.Option(
            display = "Africa",
            value = "africa",
        ),
        schema.Option(
            display = "Americas",
            value = "americas",
        ),
        schema.Option(
            display = "Asia",
            value = "asia",
        ),
        schema.Option(
            display = "Europe",
            value = "europe",
        ),
        schema.Option(
            display = "Oceania",
            value = "oceania",
        ),
    ]

    languages = [
        schema.Option(
            display = "English",
            value = "eng",
        ),
        schema.Option(
            display = "Native",
            value = "native",
        ),
        schema.Option(
            display = "German",
            value = "deu",
        ),
        schema.Option(
            display = "French",
            value = "fra",
        ),
        schema.Option(
            display = "Italian",
            value = "ita",
        ),
        schema.Option(
            display = "Japanese",
            value = "jpn",
        ),
        schema.Option(
            display = "Spanish",
            value = "spa",
        ),
    ]

    frequency = [
        schema.Option(
            display = "Daily",
            value = "24",
        ),
        schema.Option(
            display = "Hourly",
            value = "1",
        ),
        schema.Option(
            display = "Random on refresh",
            value = "0",
        ),
    ]

    return schema.Schema(
        version = "1",
        fields = [
            schema.Dropdown(
                id = "region",
                name = "Region",
                desc = "Limit world capitals to this region.",
                icon = "globe",
                default = "all",
                options = region_options,
            ),
            schema.Dropdown(
                id = "language",
                name = "Language",
                desc = "The language to use for the country name.",
                icon = "language",
                default = "eng",
                options = languages,
            ),
            schema.Dropdown(
                id = "frequency",
                name = "Frequency",
                desc = "Random picks a country when the app refreshes, which can take several playlist cycles.",
                icon = "repeat",
                default = "24",
                options = frequency,
            ),
        ],
    )
