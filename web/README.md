# Browser sources

[Atlas template](../atlas-template.html), [styles](atlas.css) and [logic](atlas.js) build the searchable reader. [Lab markup](lab.html) and [script](lab.js) build the exercises. The root builder embeds their data, so an extracted edition works from local files. Run `python -B build.py docs` in a disposable build copy with [dependencies](../REPLICATION.md), then `python -B tests/browser.py`. The [site exporter](../site_build.py) copies selected public files to an empty output directory. See [reader privacy](../docs/privacy.md).

The [flex layout subset](bootstrap-flex.css) includes the Bootstrap license. The field comparison is generated from [comparisons](../data/comparisons.json). The review groups are rebuilt from [the control map](../review.py). Both are visible in the evidence explorer. No live network request is needed to render either view.
