<!-- community-maintenance:start -->
## Community maintenance

This community-maintained version includes updates to Starlark source, compared with the shared Tronbyt ancestor in the September 21, 2026 audit. Original author and license notices remain in the source, manifest, and any original documentation below. Maintenance credit does not replace original authorship.

Original authors and other contributors can follow [Updating your app](../../docs/UPDATING_YOUR_APP.md) and [CONTRIBUTING.md](../../CONTRIBUTING.md). Preserve app IDs, settings compatibility, original credits, and applicable licenses. Describe changes and actual test results in your pull request.

See [known compatibility differences](../../docs/COMPATIBILITY.md) and [maintenance history](../../docs/MAINTENANCE.md). These notes do not certify live integration or compatibility with every runtime. Earlier setup instructions below may describe the upstream version.
<!-- community-maintenance:end -->

# World Capitals

Choose a region and language. Daily (the default) and Hourly advance at UTC boundaries. Random on refresh picks a country each time the app renders. A display may replay that image for several rotations, and a random pick can repeat.

The app works offline. It no longer reads or needs a REST Countries API key.

## Country data

The [bundled database](countries.star) is adapted from [mledoze/countries and contributors](https://github.com/mledoze/countries/blob/f25f71e68111ea6f28144aa7dd83a56685419057/countries.json) under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). This extract is available under the same licence. It keeps the region, first listed capital, English and first native common names, and five translations for each ISO alpha-3 code, sorted by code. Missing names fall back to English. The existing flag images are separate from this database.

![World Capitals](screenshot.png)
