# Corrections and superseded statements

## Edition 1.4.0

Edition 1.3.0 left four auxiliary documents carrying `Edition 1.1.0` headers (`docs/SCHOLARLY_REVIEW.md`, `docs/PAPER_REVIEW.md`, `finite-check/README.md`, `portfolio-check/README.md`) and retained `"The second edition"` in `Assessment.md`. All four headers are now synchronized to `Edition 1.4.0` and enforced in `tests/contracts.py` (`version_fields`); the immutable Edition 1.0.0/1.1.0 computation kit files (`blocks.cpp`, `receipt.json`, `supplement.json`) remain byte-frozen. `Assessment.md` pairs the 226 bounded-step cells with their 59 constant-density plateaus; `Case-studies.md` pairs both Round-3 SA bracket baselines (`88.66%` vs `[8/21, 848/2177]` and `50.87%` vs `[53/138, 188/487]`); `Finite.md` explicitly classifies Atlas `ReplayBlocks.lean` and `ReplayBlocks27.lean` as executable verifiers (`partial def`) rather than kernel-proved theorems; `Portfolio.md` notes the `zero-error-torus-frontier` Lovász fix at commit `5985170` and live Crossref Mazzotta DOI `10.46298/cm.12763`; `CITATION.cff`, `README.md`, and `Audit.md` record the live minted Software Heritage snapshot SWHID (`swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92`, request `2763761`) plus all six companion SWHIDs; and `Audit.md` records the eliminated TCB holes (`torus7`, `remark67`, `Witness70`, `OrbitCover5`, `FiveAsymptotic`, `mb5_boundary`) and the removal of four unpublished HTTP 404 Zenodo draft IDs from Atlas/Dossier lab PDFs (while preserving all 35 historical rows in `data/zenodo.json`).

## Edition 1.3.0

Edition 1.2.0 assigned the Lean threshold of 2.50735 to the wrong progression length in F08. It applies to triples. The separate 2.50725 argument for four terms uses written reasoning and exact arithmetic. F09 now separates a public inequality from decimal evaluation by the project. F11 cited an unrelated block study and F17 linked the same directory twice. Both now cite the corresponding manuscripts. F16, F18 and F22 distinguish submission status, manuscript and posting dates, logarithmic density and contributor roles. The paper corrects the 1981 title. [Details](docs/PATCH_AUDIT.md).

## Edition 1.2.0

The 1.1.0 report PDF on page 45 pointed to a local copy of Literature.md. Use [the 1.1.0 literature chapter](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.1.0/Literature.md). This release resolves relative citations in combined reports to their corresponding public tag and checks for non-public URI annotations. Earlier downloadable artifacts retain their original hashes.

The short paper now gives the actual title of the Bronder-directed Gemini Carbon submission and the title and sole named author of the pinned 11 December manuscript. Codex assistance is acknowledged separately. [Cariboni's 2018 list](https://oeis.org/A003002/a003002.txt) establishes the historical 43-point lower example already at 209. Credit the retained witness to its source and the later 212 campaign to Ergezer. The [finite audit](docs/FINITE_AUDIT.md) explains the distinction.

The [formal landscape](docs/FORMAL_LANDSCAPE.md) distinguishes acceptance of a proof from the fidelity of its target. The [interval audit](docs/INTERVAL_AUDIT.md) separates printed, claimed and mechanically checked strengths. These corrections leave the 28 assessments unchanged.

## Edition 1.1.0

- **R127.** The archive grouped a lower example and an upper ceiling with different feasibility predicates. The lower example has the second predicate verified at n = 4. Extending the bridge to n ≥ 5 remains an obligation. The [portfolio chapter](Portfolio.md) traces E35 and preserves the earlier record.
- **Coverage.** Edition 1.0.0 left 47 of 226 upper checks outstanding in this review. The [supplement](finite-check/supplement.json) closes the verification gap for this fixed panel. The original receipt remains valid for its 179 cases.
- **Priority and comparisons.** The earlier 70-point set and geometric ideas remain credited. The upper exclusion and five-term optimization require [outside checks](ROADMAP.md). The [audit](Audit.md) explains why a withdrawn item and unconfirmed deposit identifiers are excluded from positive evidence.
- **Earlier input paper.** [All 23 historical allegations](Corrections.md) have dispositions. H01 identifies a remainder problem. The printed ceiling in H02 is visible in the supplied rendering. H03 depends on which rounding rule is used. The [scholarly notes](docs/SCHOLARLY_REVIEW.md) add the period-versus-prefix distinction, the length-41 equality case and further checks.

The original documents retain their own version numbers. This page records interpretations and changes in the comparative edition. It does not amend upstream files. For a future correction give the old and proposed text, exact location, source date and impact on the verdict. See [contributing](CONTRIBUTING.md) and [version history](CHANGELOG.md).
