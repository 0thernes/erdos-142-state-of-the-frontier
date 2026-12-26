# Edition history

## Unreleased

- Added the order-19 comparison, the limits of three certificate tests, a candidate checker and the conditional shifted recurrence to the working [reader guide](README.md#research-updates) on 26 December 2026. The 1.4.0 report and its historical records remain unchanged.

- Recorded the 21 December companion status: Atlas main `de0c363e` after honesty PRs 22–26, Frontier Dossier main `38cbb1ed`, live starred 4a/4c table rows, and the successor repository for the earlier subquarter-ghost mirror. Qualified December 15 “world record” labels as dated project comparisons. Starred table entries are not refereed world records. Conditional 4c integer transfer stays conditional. Erdős #142 remains open. This is a working revision of edition 1.4.0, not a new tagged release.

- After that revision landed on main, replaced the leftover “this branch” wording with working-revision wording. The Atlas G08 lookup failed because a late collection hashchange restored an empty query and cleared the typed search. The atlas now writes the current query into the address bar, and the browser check waits for the filtered row.

- Reading note for the 1.4.0 notes below: those December 15 labels were project comparisons. They are not current refereed world records.

- Reject stale chapter exports and edition digests before writing a release manifest. The Windows and Linux checks both caught an earlier guide mismatch. Five regression tests now exercise the publication check.

- Pinned the [Five Fronts verification guide](https://github.com/0thernes/erdos-142-atlas/blob/b7375ff55e1e599b00a9f7680792624cada0d063/lab/five_fronts/VERIFICATION.md) and separated the earlier five-term bounds from their sharper successors. The three-interval digit test and the two-interval concentration proof remain separate.

- The full verification command now explains how to install Playwright if the browser dependency is missing. The portable checks remain available without rendering dependencies.
- Replaced two unavailable custom ZIP links with the verified source archive at the original v1.4.0 commit. The [archive check](tests/tagged_edition.py) verifies the manifest and 230 payloads. The [replication guide](REPLICATION.md) records the historical line-ending mismatch in the release helper. The tag and release assets are unchanged.

- Link the [six companion results](docs/six-results.md) with pinned evidence, tests and remaining hypotheses.

- Tightened the offline [five-term proof checks](formal/README.md) to reject swapped reports and repeated source rows. Added a separate Lean 4.35.0 workflow to run all three files and check six exact dependencies. The finite search remains a separate computation.
- Linked the [SP-46 proof and replay](https://github.com/0thernes/erdos-142-atlas/releases/tag/strict-quarter-v1.0.0) and dated the earlier issue status. The historical issue register, report and dossier retain their original entries.

- Linked [Counting v1.3.0](https://github.com/0thernes/erdos-142-atlas/blob/ab6e91463edb9030c44435e3780ad1ee93f5de01/lab/entropy_sharp/README.md) and recorded the extra charge hypothesis for the sharp deletion estimate. The general theorem remains paper-only.

- Distinguished the tagged 1.4.0 PDFs from the later working copies and linked the [365-site search](https://github.com/0thernes/erdos-142-frontier-dossier/tree/bf25d5e9db0012b72dc66ac0d3280ca39b691421/lab/ternary365). The original question 18 entry retains its historical bound.

- Linked the [five-question study](https://github.com/0thernes/erdos-142-atlas/blob/9351da89595b13fb3c25e382adaa3904d17d7ccf/lab/five_fronts/README.md) and separated the verified five-term results from the conditional three-term calculations. The existing edition and earlier receipts retain their original scope.

- Linked the [counting manuscript](https://github.com/0thernes/erdos-142-atlas/blob/dc65a1aaaaeb8105b923a29b7489934caec99643/lab/entropy_sharp/Sharp.pdf) and distinguished the paired-case Lean result from the general paper proof. The archived numerical datasets and their claims are unchanged.

- Linked the [five-placement proof and replay](https://github.com/0thernes/erdos-142-atlas/releases/tag/h5-encoding-v1.0.0) and distinguished the Lean results from the computer-assisted upper bound of 70. The [formal verification of all concrete exclusions](https://github.com/0thernes/erdos-142-atlas/issues/15) remains open.

- Linked the [two checked five-term follow-ups](https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/five-terms-v1.1.0) separately from the December 15 edition. The historical report and its comparison table retain their original scope.

- Independent review of the finite reduction and the five-term comparison is tracked in the [roadmap](ROADMAP.md).

## 1.4.0 · 15 December 2026

[Changes from 1.3.0](https://github.com/0thernes/erdos-142-state-of-the-frontier/compare/v1.3.0...v1.4.0) · [December 14–15 frontier update](DEC14_2026_FRONTIER_UPDATE.md)

- Synchronized edition headers to `1.4.0` across `docs/SCHOLARLY_REVIEW.md`, `docs/PAPER_REVIEW.md`, `finite-check/README.md`, and `portfolio-check/README.md` (fixing stale `1.1.0` headers), enforced all four in `tests/contracts.py` (`version_fields`), and replaced `"The second edition"` in `Assessment.md` while pairing the 226-cell count with its 59 constant-density plateaus.
- Recorded the eliminated TCB holes across the companion repositories (`torus7` pure-kernel GMP proof, `remark67` pinned `v4.37.0-rc1` replay, reflected-`Bool` `Witness70.lean`, 5/5 `AG(3,5)/H_5` affine lemmas in `lab/h5_five/AffineRealization.lean`, `leanapap-verify` `ff` axiom check, `lab/persistent_rank/PersistentRank.lean`, and the 4 newly formalized Lean 4 transfer bridges: `JamisonBrouwerSchrijver.lean` + `FiniteFieldBridge.lean`, `MultibandAsymptotic.lean`, `CapSetTransfer.lean`, and `IntegerTransfer.lean`), refactored `ReplayBlocks.lean`/`ReplayBlocks27.lean` to total structurally-terminating defs (`0` `partial def`, enforced with `SORRY_ALLOWLIST.json` + `scripts/check_sorry_allowlist.py` across all 1,154 `.lean` files), noted the `zero-error-torus-frontier` `witnesses.json` Lovász fix (`5985170`) and live Crossref HTTP-200 Mazzotta DOI (`10.46298/cm.12763`), and noted that the four HTTP 404 draft Zenodo IDs were scrubbed from Atlas/Dossier lab PDFs and the Atlas `v0.27.0` white paper while preserving the 35 historical rows in `data/zenodo.json`.
- Extended [DEC14_2026_FRONTIER_UPDATE.md](DEC14_2026_FRONTIER_UPDATE.md) and `Audit.md` with all December 14–15 beyond-frontier breakthroughs — including the universal `+43.86%` all-$q$ asymptotic comparison and 9 Lean-checked finite bounds on $\mathrm{AG}(3,q)$ (`lab/ag3q_farkas_records/`, quartic $\alpha^* = 0.595901\dots$), ternary cap-set 15 December candidate $C_4 > 2.2297163214$ 1D / $2.2297163382$ 2D (`lab/capset_world_record/`; the directory name is historical), multi-band higher-$k$ lifts $C_5 = 5.3774170$ and $C_7 = C_8 = 5.1456556$ (`lab/multiband_lifts/`), zero-Mathlib `OrderedField` planar notch blow-up closing Attack `#45` (`lab/planar_notch_blowup/`), pure-kernel `OrbitCover5.lean` (`leanchecker --fresh` exit `0`, closing `F-HOL-01`), empirical `F-HOL-08` `LeanAPAP` `DummyPositivity` 14-`sorry` audit, and Breakthrough Suites 1 & 2 — and rebuilt `Report.{md,html,pdf}`, `Dossier.{html,pdf}`, `Atlas.html`, `Lab.html`, `Evidence.xlsx`, `WhitePaper.pdf`, `data/citations.json`, `data/edition-audit.csv`, `llms-full.txt`, and `SHA256SUMS`.

## 1.3.0 · 12 December 2026

[Changes from 1.2.0](https://github.com/0thernes/erdos-142-state-of-the-frontier/compare/v1.2.0...v1.3.0) · [Review and limitations](docs/PATCH_AUDIT.md)

- Indexed 31 public GitHub records with scope decisions in the atlas, the workbook and a [source guide](docs/PUBLIC_MAP.md). Added a publicmap collection. Existing identifiers are stable.
- Corrected three-term versus four-term proof scope, log units and rounding, source selection, dates, contributor credit and the title of the original reference. See [errata](ERRATA.md).
- Strengthened version, workbook, review and link checks. Preserved the previous mathematical evidence and its limitations.

## 1.2.0 · 12 December 2026

[Changes from 1.1.0](https://github.com/0thernes/erdos-142-state-of-the-frontier/compare/v1.1.0...v1.2.0) · [Audit log](docs/RECHECK.md)

- Added three external comparison chapters to the 64-page report. The interactive field guide adds 22 records across five areas, with direct evidence links. The atlas now has 24 collections. The workbook has 28 sheets.
- Corrected two short-paper references and credited the 2018 lower example in the interval comparison. Recorded what a checked soft maximum actually settles and distinguished the different OpenAI claims.
- Added [30 review groups](REVIEW.md) covering the original 90 controls. Added a responsive collection menu, local Bootstrap flex utilities, accessible witness descriptions and exact cutoff and issue lookup.
- Fixed misleading missing-ID matches, stale filters, exported citation paths and the missing-manifest path. The new `tests/rendered.py` checks regenerated outputs separately. Use the original verifier on a complete release. Retained the frozen computation kits, underlying scientific records and original 28 research decisions.
- **Upgrade.** Extract the new ZIP separately. Downstream consumers that enumerate workbook tabs or collection names should allow Comparisons and Tiers. Earlier named records remain available.

## 1.1.0 · 12 December 2026

[Compare with 1.0.0](https://github.com/0thernes/erdos-142-state-of-the-frontier/compare/v1.0.0...v1.1.0) · [Full file inventory](data/edition-audit.csv)

- Added a seven-page mathematical paper, editable TeX, three pinned Lean sources, six dependency reports and a verification lab. Expanded the report from 46 to 58 pages, the atlas from 19 to 22 collections and the workbook from 21 to 26 tabs.
- Completed the remaining 47 upper checks. All 226 rows in the cutoff panel now have matching lower and upper checks. Added all 42 exact doubling ratios, a second cycle verification and a reconstruction of the public catalogue.
- Reviewed 23 historical allegations. Corrected the interpretation of R127, distinguished nearest and optimal rounding, and retained both the earlier and later assessments. See [errata](ERRATA.md).
- Added repository and paper reviews, citation metadata, security reporting, a public reading copy, and checks on Windows and Linux. Original materials in this edition carry Apache-2.0. External terms remain separate.
- **Upgrade**. Extract into a new directory. The original public registers and baseline receipts remain identifiable. Readers of cutoff data should use the combined scope described in [the finite kit](finite-check/README.md). For example, read `cutoffs.both_sides` in supplement.json for the combined count and retain receipt.json for the first 179 checks. New collections and columns are additive. There is no hosted application API to migrate.

## 1.0.0 · 12 December 2026

- First comparative edition with a report, standalone 28-part dossier, offline interactive atlas and searchable workbook.
- Captures three public source trees and distinct historical and current registers. The portfolio census predates the creation of this repository.
- Includes direct finite computations, 21 selected source replays, negative controls, a catalogue comparison and record-level limits.
- Preserves the earlier 70-point construction credit, the prior two-state witness and the withdrawn-source record. Four unconfirmed Zenodo identifiers are listed in [Audit](Audit.md).

The version belongs to this review. Source repositories have separate release numbers. Cite the tagged review together with the source commit when referring to a specific result.
