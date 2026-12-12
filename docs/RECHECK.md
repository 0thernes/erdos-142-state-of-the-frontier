# What changed after the 1.1.0 review

**12 December 2026 · Edition 1.2.0** · [Reader overview](../README.md) · [Thirty review questions](../REVIEW.md) · [Claims and tests](../CLAIMS.md)

This is an AI-assisted comparison of public research and a software audit. The earlier release is preserved at [a506f5b](https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/a506f5beddc4315460315c2b78be6eae149bf75f). The three specialist repositories still matched the [frozen revisions](../data/corpus.json) at the follow-up check. The scientific kits preserve their dated records. The new comparison makes no claim of a new proof or fresh execution of every native search.

## Whose contribution is stronger?

| Question | Evidence that changes the assessment |
|---|---|
| Which results apply to the general integer question? | [Interval audit](INTERVAL_AUDIT.md). Outside authors supply the main upper bounds. The closest project construction comparisons concern a leading coefficient, with specified hypotheses and logs. One cannot report a percentage of the open question solved. |
| Which lower witness already existed? | [Finite audit](FINITE_AUDIT.md). Cariboni had 43 points by 209. The retained witness in the later 212 study differs after translation in one point. The 70-point affine construction was also known. |
| Did an AI system solve the original problem? | [Formal and AI review](FORMAL_LANDSCAPE.md). The accepted Lean entry on Left to Solve is explicitly flagged as a statement mismatch. The OpenAI manuscript, concluding Lean estimate and reciprocal-sum comparison have different targets. |
| How does the work compare outside #142? | [Portfolio](../Portfolio.md). Keep theory, checked examples, archived results, overlapping project lists and software activity separate. The review covers public records located by subject and source. It cannot rank all researchers, private systems or MSC areas. |

The [comparison register](../data/comparisons.json) is a selection of 22 records organized by five questions. Its dates refer to cited documents, submissions or review windows. A submission date, an online publication date and a later check are distinct. A project record may describe several contributors. No institution or model gets credit merely for providing a platform.

## Source coverage

The first-party comparison follows papers, manuscripts, b-files, exact Git references and technical discussions. The [citation table](../data/citations.json) inventories distinct HTTPS destinations in the compiled report. It records 11 tagged edition paths checked locally, 159 paths validated against the pinned project trees, 220 responses with HTTP 200, two withdrawal responses with 410, a 202 for a dissertation landing page and a 403 for the ScienceDirect page. The dissertation PDF was checked separately. The latter two responses alone establish neither content nor availability. The withdrawn claim stays out of active comparisons.

We rehashed all 14 named supplemental inputs. The earlier inventory of both supporting folder trees contained 599 files, and all 599 indexed file digests matched in the follow-up. These include old exports, duplicate copies and binary materials. The [input register](../data/inputs.json) identifies the editions reviewed in depth. Private material remains outside this release.

## Defects and corrective tests

| Observation in the previous edition | Change and reproduction route |
|---|---|
| The earlier report PDF had one local citation on page 45. A pre-release build raised that count to 11. | The builder now resolves these links against the tagged public tree. The verifier rejects non-HTTPS URI annotations and checks the referenced files exist. |
| A missing SHA256SUMS allowed a run to continue. A document rebuild had no reliable separate path for checking changed bytes. | [verify.py](../verify.py) now requires a manifest, rejects duplicate paths, and checks digests. [Rendered-only check](../tests/rendered.py) tests a disposable rebuild without making an integrity claim. |
| Rows with no ID could all match the literal query =undefined. Saved state could leave a filter with no valid selection. | [Browser tests](../tests/browser.py) exercise exact item and cutoff selection, empty results, invalid saved filters, last-page clamping, and keyboard reset. |
| A named link back to the 28 decisions could leave the wrong collection active. Mobile filtering required scrolling through a long collection list. | The jump restores all decisions. A compact native selector replaces the sidebar at 900 CSS pixels and below. Both access the same records and export path. |
| A forced witness mutation could keep an unrelated period or convention. | The demonstration starts from the documented 27-site form before adding residue 2. The reader can still change any other word directly. |
| The first atlas witness heading skipped a level. Several descriptions were available only as hover text. | The heading order is corrected and the highlighted line has a textual coordinate and occupancy description. Selected Bootstrap 5.3.8 flex utilities are embedded with the MIT notice. No CDN or framework JavaScript is required. |
| The short paper used two descriptive bibliography labels in place of original titles and overgeneralized the project manuscript byline. | The source now identifies the Bronder-directed submission and the Donahue manuscript by their titles, and distinguishes authorship from computational assistance. The [TeX sources](../paper/) and [dependency records](../formal/) are included. |

## Browser and publication tests

Use [replication instructions](../REPLICATION.md) from a complete extraction. For an optional automated accessibility check, install axe-core 4.11.1 in an isolated directory and supply the absolute path to its axe.min.js as the argument to `python -B tests/accessibility.py`. The test loads local files, injects the checker into disposable Chromium pages and reports rule failures. The original scan found one moderate heading-order issue in the atlas. A second scan at 375 pixels revealed 14 horizontally scrollable report tables that could not be focused directly. The tables gained keyboard focus and a visible outline. All eight scans of the corrected default pages returned zero violations in the selected rules. Screen reader testing, native mobile browsing, translated interfaces and every possible dynamic state are outside that scan.

The packaged application is a static, self-contained browser reader built from a Python data and publication pipeline. Computation, filters, the quiz and exports run locally. GitHub Pages serves static files. There is no server-side account, database or upload endpoint. This keeps the same controls available from a disconnected ZIP.

The [30 review groups](../REVIEW.md) preserve the full checklist, including outstanding and inapplicable controls. The [43-question paper record](PAPER_REVIEW.md) remains dated to the earlier edition. See the [release history](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases) for final tag, checksums, downloads and provenance. No new registry submission or archival deposit is part of this review.
