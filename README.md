# Erdős 142 · State of the frontier

[![Offline checks](https://github.com/0thernes/erdos-142-state-of-the-frontier/actions/workflows/verify.yml/badge.svg)](https://github.com/0thernes/erdos-142-state-of-the-frontier/actions/workflows/verify.yml)
[![Edition 1.0.0](https://img.shields.io/badge/edition-1.0.0-146358)](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/tag/v1.0.0)

**12 December 2026** · A comparison of the 0thernes research program with the literature on progression-free sets, including a new 28-part assessment, numerical rechecks and a searchable offline atlas.

**Erdős #142 remains open.** The clearest candidate for an advance is an exact maximum of 70 in a finite space. For the actual interval problem, the project proves uniform gains when an interval doubles. The powers in the upper and lower estimates for three terms are still far apart.

[**Download the complete offline edition**](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/download/v1.0.0/Erdos142-Frontier-2026-12-12.zip) · [**Read the report**](Report.md) · [**Read the dossier**](Dossier.md) · [**Check the evidence**](REPLICATION.md)

| Start here | Contents |
|---|---|
| [Report PDF](Report.pdf) · [Markdown](Report.md) | 46 pages, including the dossier, with comparisons, counterexamples, methods and limitations. |
| [Dossier PDF](Dossier.pdf) · [Markdown](Dossier.md) | 14 pages for reviewers. Seven questions about verification and dissemination, then all 21 research targets. |
| [Interactive atlas](Atlas.html) | 19 collections, eight comparisons, a line inspector for two finite witnesses, and every periodic word in the 226-cell study. Open the extracted file locally. |
| [Evidence workbook](Evidence.xlsx) | 21 sheets with filters, source links, registers, research and catalogue records, and a 90-item review checklist. |
| [Replication guide](REPLICATION.md) | Manifest, recorded replays, independent checks and optional upstream recomputations. |

## What changed

| Question | Closest comparison used here | Result and evidence boundary |
|---|---|---|
| Maximum number of points avoiding a full line in AG(3,5) | [Published 70–73](https://link.springer.com/article/10.1007/s10998-024-00617-x), then [70–72 on 7 December](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd) | [70](Finite.md). The example was known. Two rerun searches exclude a blocker of size 54 under a shared reduction. The exact upper bound is computer-assisted and awaits outside review. |
| How much larger can a progression-free set be on twice the interval? | [Earlier uniform lower ratio of 15/14](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/uniform_doubling) | [At least 160/137 for all k ≥ 3, and 3/2 for k ≥ 4](Case-studies.md). The named Lean modules passed fresh checks. Convergence to two for fixed k remains open. |
| Five-term construction coefficient in base two | [O’Bryant’s 6](https://arxiv.org/abs/0811.3057v3), then 5.51744584 in the project | [5.419596929](Literature.md). A 9.67% reduction from 6 and 1.77% from the earlier project value at unchanged exponent 1/3. The optimization includes a written argument. |
| Three-term construction coefficient in base two | [Same-witness refinement of 2.50536716690](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) | [Proposed 2.50536707966](Literature.md). The incremental gain is about 0.00000348%. Prior work supplied the geometry and witness. The transfer to integers needs review. |
| Fourth strong power of the 29-cycle | [42,017 words in a published construction](https://combinatorialpress.com/article/ars/Volume%20066/volume-66-paper-19.pdf#page=11) | [42,050 words](Portfolio.md). An independent check inspected 3,364,000 directed neighbors. [MathWorld](https://mathworld.wolfram.com/ShannonCapacity.html) credits Donahue’s lower bounds for the 25- and 29-cycles. |

The [21 research decisions](Dossier.md) include three met milestones, one refuted proposal, nine partial results, two conditional comparisons, two draft arguments and four open targets. A refuted guess can be valuable. For example, the new interval lower bound 952/2475 exceeds 8/21.

## Explore the evidence

Extract the complete ZIP and open **Atlas.html** in a current browser with JavaScript enabled. GitHub’s file view shows the HTML source. No server or account is needed. The reports and charts work offline. Links to the original research need an internet connection.

![The atlas with the 70-point witness, line inspector, benchmark comparison and step cutoff explorer](Preview.png)

- Select **28 decisions** and enter `=21` to inspect the finite result. Switch witnesses and highlight a line through the grid.
- In **Restricted differences**, choose length 6 and cutoff 11 to inspect the density 58/89 and its period-89 witness. The colors distinguish 179 cells checked on both sides from 47 with a newly checked lower witness only.
- Use **Clear**, select **Research ledger**, and enter `=R5` for the 29-cycle evidence. The **Bound register** filter for retracted entries explains why B002 stays out of the active comparison.

### What do the counts mean?

The [three public source snapshots](data/corpus.json) contain 6,499 paths representing 5,014 distinct Git blobs, including 1,046 Lean file contents and 141 PDF contents. The 873 findings and 321 bounds include prior results, corrections and unresolved assertions. The [broader inventory](Portfolio.md) covers 89 public non-forks sampled before this repository was created, 127 archive records, 120 mathematics dossiers and 2,006 Mega-Atlas entries. The collections overlap. None of these counts measures original theorems.

### Why does a finite maximum leave the problem open?

Here rₖ(N) means the largest subset of N consecutive integers containing no arithmetic progression of length k with positive step. The [interval question](Literature.md) asks for an explicit function asymptotic to that maximum as N grows. A line problem in a finite field, a cutoff on allowed steps and a single exact interval value each have different quantifiers. The [case studies](Case-studies.md) explain the available implications.

### What was verified?

Run `python -B verify.py` with Python 3.12 from the extracted directory. It checks the release files and performs offline mathematical tests. [Replication](REPLICATION.md) explains the separate full browser and workbook tests, the 21 recorded source commands and the much larger searches. The [forensic record](Audit.md) identifies four unresolved DOI records, source version differences, withdrawn material and specific ways to challenge the conclusions.

## Credit, corrections and preservation

Research program directed by [Alexander Stephen Donahue](https://orcid.org/0009-0006-8168-9648) with the 0thernes collaboration. OpenAI Codex assisted the comparison, writing, programming and verification. This is an **unrefereed, dated research review**. The individual papers and [attribution notes](THIRD_PARTY_NOTICES.md) identify the prior authors and contributors. No claim of worldwide priority is made.

Use [CITATION.cff](CITATION.cff) for the edition and cite the original work for mathematical results. To suggest a correction, [open an issue](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues) with the edition, item ID, exact claim, counterexample or earlier source and the effect on the conclusion. Keep private material out of public issues. The tagged edition is a frozen observation. Corrections should have a new version and [change record](CHANGELOG.md). See [terms](LICENSE.md) and [reporting guidance](SECURITY.md).
