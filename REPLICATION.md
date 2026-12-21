# How to reproduce the checks

The edition has three levels of verification. Each answers a different question. Use Python 3.12 with UTF-8 enabled and run the commands from the package root. On Windows, `py -3.12` can replace `python`. Leave optimization disabled. The source collection tools use assertions.

For a clean, dependency-free portable run, use `python -B tasks.py setup` to check the interpreter and `python -B tasks.py reproduce` for the same checks as the test recipe. Rendering dependencies and long computations are separate.

## Checking the 1.4.0 audit

The [release tag](https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/1d8dea6122932edf17fc894927bc95086c8d804f), downloadable ZIP and moving main branch are separate comparison targets. Use the manifest shipped with the exact source under review. Later corrections and the [research updates](README.md#research-updates) can change files on main while the historical edition number stays fixed. The 21 December working revision records companion status and qualified 4a/4c wording; it is not a new tagged release. On Pages, `index.html` adds a link to the updates and shows the publication date. Compare the actual [Atlas.html](https://0thernes.github.io/erdos-142-state-of-the-frontier/Atlas.html) against its main-branch digest. The historical hero date in the standalone file predates publication.

Use `python -B research_index.py` to compare the GitHub appendix with the 31 decisions in the public index. This checks recorded URLs and revisions locally. To inspect an external claim, follow its pinned file, check its hypotheses against the adjacent text, and compare the relevant manuscript and proof. A matching hash or working URL cannot perform that review. HTTP observations are reused for unchanged links from the same day. To refresh them in a disposable checkout, run `python -B citations.py --all` after rendering the report.

Run `python -B review.py` to compare the three-control groups against the original review rows and the per-repository inventory. The 22 field comparisons and 30 groups are embedded in both the atlas and workbook. `python -B tests/browser.py` tests their interface as well as the lab. See [the operational audit](docs/RECHECK.md) for optional accessibility checks and remaining limits.

## Evidence inherited from 1.1.0

The [seven-page paper](WhitePaper.pdf) has an [editable TeX project](paper/README.md). The [lab](Lab.html) adds six interactive investigations and 12 questions. For desktop and mobile browser tests including the period-27 regression, the D = 12 boundary, answer key and both export buttons use `python -B tests/browser.py`. Use [the dossier](Dossier.md) for hypotheses and [corrections](Corrections.md) for the historical record.

The new upper-bound supplement verifies 46 cells against checkpoints and one by a separate state search. See [the exact commands and resource requirements](finite-check/README.md) before starting the long native run. Use [the portfolio instructions](portfolio-check/README.md) to reconstruct 202 pinned inputs. To repeat the three formal checks, run `python -B formal/replay.py` with Lean 4.35.0. These checks are separate from the 21 earlier transcripts.

After installing the renderer dependencies, use `python -B tasks.py build` in a disposable copy without replacing the original release. This includes a Tectonic build of the short paper. For a cached TeX bundle use `python -B paper/build.py --cached`. For a publication update, build documents first, then run `python -B citations.py --all --write` on a trusted network to refresh the HTTP observations, inspect exceptions and rebuild the workbook. Historical snapshots should keep their original observations.

## 1 · Check the distributed edition

Download the [source ZIP at the v1.4.0 commit](https://github.com/0thernes/erdos-142-state-of-the-frontier/archive/1d8dea6122932edf17fc894927bc95086c8d804f.zip). On 20 December the [release page](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/tag/v1.4.0) offered a checksum text and a timestamp file. The previously advertised custom ZIP and sidecar were absent. The source ZIP contains the complete tagged tree.

From a current checkout run `python -B tests/tagged_edition.py /path/to/download.zip`. This [standalone check](tests/tagged_edition.py) verifies the 231 distinct file paths, the original manifest digest and every listed file before extraction. The expected SHA-256 of the tagged `SHA256SUMS` is `784436f21b9fd4b38f5e5fae72ace843cf2865083a79e2264e0fe4261222babf`. Compare the file contents because GitHub can repackage a ZIP. This check establishes consistency with the pinned revision, leaving mathematical correctness and authorship to separate review.

The tagged `release.py --check` reports a mismatch because its serializer uses LF and the original manifest contains 230 CRLF lines. All 230 individual digests agree. Preserve the original bytes. Extract the full directory before opening Atlas.html. Use the following portable command in the extracted root.

```sh
python -B verify.py
```

This uses only the standard library. It checks the mandatory SHA256SUMS file and every listed entry, the two registers against original bytes, the ID and decision counts, all 226 periodic witnesses, 21 receipt hashes and exit codes, the finite evidence kit, the 25- and 29-cycle constructions and other portfolio examples. It checks stored proof references and catalogue relationships. The reference links in the report are compared with [the frozen citation inventory](data/citations.json). Of 431 distinct destinations, 12 point to files in the tagged edition, 160 paths were checked against the three public revisions, 255 returned HTTP 200, one returned 202 and one returned 403. Two intentionally point to a withdrawn record and its API response (HTTP 410). The 202 and 403 responses do not establish retrieval of the cited document. These are observations, with no assurance about future availability, peer review or the correctness of a source.

In a Git checkout of current main, run `python -B release.py --check` too. This verifies that the manifest covers exactly the tracked files except itself and checks for unstaged changes. A fresh ZIP has no Git metadata, so the default verifier is the portable option. GitHub Actions runs both tests on Linux and Windows. A green check covers this level only.

## 2 · Inspect the published outputs or rebuild them

Use an isolated Python environment for these optional commands. Only rendering and the full tests require the extra dependencies.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python -B verify.py --full
```

Skip the browser download when setting the environment variable `CHROME` to an existing compatible executable. The builder also looks for standard Windows installations of Chrome and Edge. The full test compares the embedded atlas payload to the underlying data, exercises filtering, paging, expansion, comparison, geometry, each cutoff length, the 58/89 example and the no-results path. At widths 1440 and 390 it checks overflow and records page errors and remote requests. It extracts both PDF texts, checks all 28 decision headings and external link coverage, then compares workbook records cell by cell, including data types and the no-formula condition on record sheets. It compares the 90 controls, the 43 publication checks and the URL observations, then tests the short PDF and lab. Manual review is still needed for typography, mathematical meaning and assistive technology.

To regenerate the outputs, **work in a disposable copy**. Keep the original release intact. Leave the distributed manifest intact. The rendered-output check below compares regenerated content separately and never claims a digest match. Rebuild with the same dependencies and browser.

```sh
python -B prepare.py
python -B build.py
python -B tests/rendered.py
```

The inputs are the ten review chapters, [roadmap.txt](roadmap.txt), [atlas template](atlas-template.html), CSS, source and catalogue extracts, finite kit and saved receipts. The preparation step derives the dossier, replay index and expanded cutoffs. The builder emits the combined report and renders the atlas, preview, PDFs, HTML and workbook. Font availability, PDF metadata, ZIP metadata, line endings and browser versions can alter bytes or pagination. For verification of the distributed bytes, use the original package. Never regenerate a manifest to make an unexpected mismatch disappear.

## 3 · Recompute from the research sources

### Pinned inputs

Create clean checkouts in a sibling directory named `inputs` with the following local names. Use the exact commits in [corpus.json](data/corpus.json). Configure Git to preserve original bytes (`core.autocrlf=false`) before checkout. On Windows use a short parent path and enable long path handling if necessary.

| Directory | Public source | Commit |
|---|---|---|
| atlas | [Erdős 142 Atlas](https://github.com/0thernes/erdos-142-atlas) | `58561c07aa30982ed1fe9545a3eb8e961358403e` |
| dossier | [Frontier Dossier](https://github.com/0thernes/erdos-142-frontier-dossier) | `9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce` |
| ten | [Ten Frontiers](https://github.com/0thernes/erdos-142-ten-frontiers) | `30528345af76f4597fff1fab317832fef6ad5cdd` |

In a disposable review copy, the following commands rebuild the Git census, manifest observations and historical extracts.

```sh
python -B collect.py ../inputs/atlas ../inputs/dossier ../inputs/ten
python -B history.py ../inputs/atlas
```

The fixed Git snapshot is recoverable separately from the time-sensitive issue, workflow, repository-visibility, local-scale, DOI and registry observations. Those observations are supplied as frozen data. The local scale is reported only in aggregate. The review judgments and underlying literature comparisons are authored analysis and must be examined directly.

### Direct finite computations

Use the [finite kit](finite-check/README.md). The two additional independent C++17 checks implement planar mask enumeration and upper-bound prefix search. The separate source replay runs seven SAT tests and two overlapping searches for the 54-point blocker. The compiler, solver and expert review of the mathematical reduction remain in the trust boundary.

```sh
python -B finite-check/audit.py --build
python -B finite-check/audit.py --repo ../inputs/atlas
```

Use GCC or Clang for the first command. The second also requires python-sat with CaDiCaL support and runs upstream code. The heavy passes compare outputs with saved transcripts. The transcript-only pass in level 1 does much less work.

### Selected source proof and calculation replays

Use Git, Python 3.12, Node (tested with 25.8.2), and elan with Lean 4.35.0 installed and available on PATH. The scripts copy the selected public source directories to temporary working folders and execute the recorded commands. Inspect them before use. They replace receipts in the disposable review copy. The Ten Frontiers repository is included in the census but its newer toolchain is outside this 21-command selection.

```sh
python -B replay.py ../inputs
python -B standalone.py ../inputs
python -B prepare.py
```

Compare the resulting 11 Dossier records and 10 Atlas records to [receipts](receipts). Check commands, exit codes, statements and calculations even when environment-specific timing text differs. Rebuild level 2 outputs to reflect changed evidence. Read [Audit](Audit.md) before extrapolating from a selected theorem to an entire proof chain.

### Portfolio and catalogues

```sh
python -B portfolio-check/verify.py --check
python -B portfolio-check/catalog_audit.py
python -B portfolio-check/catalog_audit.py --sources
```

Only the last command fetches public sources. It compares the selected ledger fields, two catalogues, their external-match counts and 711 declaration pointers in 189 files with the pinned material. A matching token at a given line establishes traceability. It does not establish the meaning or validity of a proof. The independent portfolio checks use concrete examples described in [Portfolio](Portfolio.md).

## Preparing a new distribution

In a dedicated Git repository, review the files to include, update the edition text, dates, version for a new edition, then stage the intended files. Fetch the baseline tag v1.0.0 if needed. Run `python -B edition.py --write` and stage llms-full.txt and data/edition-audit.csv as [described here](data/README.md). Run `python -B release.py --manifest`, stage SHA256SUMS, run `python -B release.py --check` and the full verifier, then commit. On a clean commit, `python -B release.py --zip` writes a ZIP and sidecar in the parent directory and compares every archived file with its original. It refuses to overwrite an existing ZIP. Never include temporary source checkouts, local working notes, browser profiles, credentials or privately shared materials.
