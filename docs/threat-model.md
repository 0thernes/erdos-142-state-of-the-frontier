# Trust boundaries of the reading copy

**15 December 2026 · Edition 1.4.0**

The main assets are faithful theorem statements, source credit, integrity of downloaded files and the privacy of a reader’s input. A reader can stay offline. The optional GitHub site, archives and source projects add distinct parties. Local research replays can execute external code.

| Entry point and failure | Mitigation | How to inspect it |
|---|---|---|
| A substituted download contains unexpected bytes. | Check the external archive digest, the internal manifest, the Git tree and tagged attestations where available. A digest shipped beside a file relies on the same distributor. | [Release procedure](../REPLICATION.md) and [integrity control](../FALSIFIABILITY.md) |
| A source record or filter value is treated as HTML. | Escape embedded data and build result text with DOM text APIs. The app requires no analytics or off-site query submission. | [Rendering source](../web/atlas.js) and [browser request and export checks](../tests/browser.py) |
| A spreadsheet treats text as an active formula. | Write string values and reject workbook formulas in the full test. Import delimited sources as text. | [Workbook checks](../verify.py) |
| A reader shares a saved URL or exported quiz with unwanted personal details. | Review fragments before sharing and keep saved responses local. No third-party grading service is needed. | [Handling and retention](privacy.md) and [export checks](../tests/browser.py) |
| A rebuild executes code outside the trust boundary of the reviewer. | Keep upstream replay separate, inspect code and run without credentials. The portable check uses shipped scripts. | [Native replay instructions](../finite-check/README.md) and [verification tiers](../REPLICATION.md) |
| A publication contains a private working document or an unreviewed site file. | Use an explicit site list, review tracked files before publication and separate test from publication permissions. | [Site list](../site_build.py), [revision inventory](../data/edition-audit.csv) and [CI permissions](../.github/workflows/verify.yml) |
| An incomplete reduction is presented as a mechanically verified theorem. | Give the exact formal scope, publish counterexample conditions and request independent scrutiny. | [Lean statements](../formal/README.md), [claim table](../CLAIMS.md) and [review issue](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues/2) |

A link to source code is an inspection route. It does not guarantee detection of all failures. See [security reporting](../SECURITY.md) and [residual limits](../LIMITATIONS.md).
