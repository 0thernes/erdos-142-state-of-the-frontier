# White paper review

**Edition 1.4.0 · 15 December 2026 · Internal, AI-assisted assessment**

The [short paper](../WhitePaper.pdf) evaluates a proposed computational exclusion of a 71-point line-free set. The three Lean files cover a lower example, a change of coordinates and arithmetic implications. Both completion programs rely on the same reduction. An independent check of that reduction and of the exhaustive search would have the greatest effect on confidence in the upper bound. The interval asymptotic remains open.

The review applies the 43 questions in §8 of *Defensible Independent AI Research*, merged edition 1.3, prepared for Alex Donahue and revised 24 November 2026. It also uses the corrections to the *Independent Scientist’s Verification Playbook* for the distinction between a source scan, a dependency report and a separate kernel replay. These privately supplied guides inform the questions. The observations come from this edition’s public files. The original templates, private conversations and proposed outreach are excluded.

## Reading the record

[Machine-readable observations](../data/release-review.json) follow the guide’s original order. Each evidence field points to a file relative to the repository root. For an unresolved item the link identifies where to inspect the available evidence or its limits. A missing receipt establishes only what this edition can document.

| Status | Items | Interpretation |
|---|---:|---|
| Supported | 7 | Direct evidence within the stated scope or a reasoned alternative allowed by the question. |
| Partial | 19 | Some elements established. The observation identifies the missing part. |
| Provisional | 3 | Requires a check of final bytes or a hosted result at the release revision. |
| Open | 9 | This review has no record establishing the requested safeguard. |
| Outside scope | 5 | The retrospective design or current publication stage makes the proposed procedure inapplicable. |

These counts are an inventory. They carry no quality score, external certification or release authorization. The snapshot predates final publication checks. Later tags or service receipts should be compared with the exact version, commit and file digests.

## Proof obligations and executable checks

| ID | Criterion | Status | Observation | Evidence |
|---|---|---|---|---|
| WP01 | Claims and evidence classes | Partial | The indexed claims carry historical statuses. The finite review distinguishes proof, computation and open questions, but individual prose claims lack exhaustive tags. | [claims.json](../data/claims.json) |
| WP02 | Lean source scan | Partial | A local scan of the three supplied Lean sources found no listed proof escapes or added axioms. Continuous scanning across all source repositories is unverified. | [README.md](../formal/README.md) |
| WP03 | Axiom dependencies | Supported | The six printed dependency lists from the three rerun files stay within propext, Classical.choice and Quot.sound. They cover selected declarations only. | [replay.py](../formal/replay.py) |
| WP04 | Exact dependency output | Partial | The six exact lines are preserved in the formal transcripts. The replay compares fresh output line by line. Hosted regeneration for this revision requires a run record. | [Pencil54.txt](../formal/Pencil54.txt) |
| WP05 | Formal linting | Partial | The Lean rerun treats warnings as errors. No complete Mathlib style or declaration linter report accompanies these Std-only imports. | [replay.py](../formal/replay.py) |
| WP06 | Fresh toolchain build | Supported | The three standalone files were run directly with pinned Lean 4.35.0. They import Std only and use no project Lake dependency cache or manifest. | [lean-toolchain](../formal/lean-toolchain) |
| WP07 | Independent kernel replay | Open | The recorded execution uses Lean. Multiple independent kernel verdicts on the bundled declarations remain unestablished. | [README.md](../formal/README.md) |
| WP08 | Satisfiable hypotheses | Partial | The 70-point construction is explicit. Arithmetic implications for a hypothetical 54-point blocker need an audit of each premise and its geometric derivation. | [Pencil54.lean](../formal/Pencil54.lean) |
| WP09 | Isolated challenge comparison | Open | No challenge and solution pair or external comparator receipt accompanies the three imports. Acceptance by a registry is unverified. | [README.md](../formal/README.md) |
| WP10 | Statement correspondence | Partial | The formal table relates each file to its claim and outstanding dependencies. Human approval of each statement is unrecorded. | [README.md](../formal/README.md) |
| WP11 | Dependency map | Supported | Three standalone Std imports have no interfile proof dependencies. A file-to-claim table describes their role. A separate Blueprint would omit the decisive native search. | [README.md](../formal/README.md) |
| WP12 | Falsification tests | Partial | Small cases, deliberately corrupted records and a planted completion exercise the checks. A false Lean variant for each headline declaration remains untested here. | [README.md](../finite-check/README.md) |
| WP13 | SAT proof traces | Open | The prime solver returned seven infeasibility verdicts. This replay retained no independently checked LRAT traces for them. | [primes.txt](../finite-check/primes.txt) |
| WP14 | Encoding equivalence | Partial | Separate direct searches exclude covers for primes 5 and 7. A full equivalence test of both CNF encoders and a complete numerical code classification remain outstanding. | [independent.py](../finite-check/independent.py) |

## Sources, study design and reproducibility

| ID | Criterion | Status | Observation | Evidence |
|---|---|---|---|---|
| WP15 | Dated literature search | Partial | The review dates its corpus and gives search terms, alternate definitions and primary references. It lacks a complete query log for all scholarly databases. | [Audit.md](../Audit.md) |
| WP16 | Citation integrity | Partial | Source links and DOI exceptions are documented. Resolution of every reference and a comprehensive retraction database check remain unverified. | [Audit.md](../Audit.md) |
| WP17 | Advance registration | Outside scope | The paper retrospectively compares known results and retained runs. It claims no timestamped plan preceding the data. | [Frontier.tex](../paper/Frontier.tex) |
| WP18 | Deviations and retries | Partial | A failed low-memory witness run and its successful retry are documented. There was no prospective protocol against which to enumerate every change. | [README.md](../formal/README.md) |
| WP19 | Negative findings | Supported | The review discloses failed extensions, unresolved gaps and restricted exclusions, including the distinction between a local search and unrestricted existence. | [Finite.md](../Finite.md) |
| WP20 | Prespecified inference | Outside scope | The main comparisons use integer counts, rational bounds and descriptive differences. No sampling distribution or significance test underlies them. | [Finite.md](../Finite.md) |
| WP21 | Blinded scoring | Outside scope | The public projects and their outcomes were known when the comparison was designed. No blinded ranking is claimed. | [Frontier.tex](../paper/Frontier.tex) |
| WP22 | Execution details | Partial | Selected commands, limits, deterministic counts and results are supplied. Uniform hardware records and seeds for every upstream experiment are unavailable. | [REPLICATION.md](../REPLICATION.md) |
| WP23 | Rebuild environment | Partial | The Lean version and Python rendering packages are pinned. A digest-pinned system image and complete lock of native tools are absent from this review. | [requirements.txt](../requirements.txt) |

## Credit, integrity and preservation

| ID | Criterion | Status | Observation | Evidence |
|---|---|---|---|---|
| WP24 | Redistribution and attribution | Partial | The notices identify upstream projects, modified extracts, witness authors and data terms. They do not establish a file-by-file legal clearance. | [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md) |
| WP25 | Artifact inventory | Provisional | The release script hashes tracked files except the manifest itself. Verify the final staged file set with release.py --check after the edition freezes. | [release.py](../release.py) |
| WP26 | Independent time evidence | Open | No paired OpenTimestamps proof and RFC 3161 token for this edition’s manifest are evidenced here. | [SHA256SUMS](../SHA256SUMS) |
| WP27 | Edition tag | Provisional | The version and citation target v1.1.0. Confirm that the public tag resolves to the intended commit before citing that release. | [CITATION.cff](../CITATION.cff) |
| WP28 | Build provenance | Provisional | Hosted attestation coverage remains to be verified against the final PDF, certificate records and dependency transcripts by digest. | [verify.yml](../.github/workflows/verify.yml) |
| WP29 | Permanent archive identifiers | Open | The citation file identifies the project. No edition-specific DOI or Software Heritage identifier has been established here. | [CITATION.cff](../CITATION.cff) |
| WP30 | Citation metadata | Partial | The edition’s CFF metadata passed validation. Archive identifiers are absent. Schema validation alone cannot establish preservation. | [CITATION.cff](../CITATION.cff) |
| WP31 | Researcher identity | Partial | The named researcher has an ORCID link and an independent researcher designation. A DOI-linked profile update is unverified. | [CITATION.cff](../CITATION.cff) |

## Responsibility, disclosures and review

| ID | Criterion | Status | Observation | Evidence |
|---|---|---|---|---|
| WP32 | Contributions and AI use | Partial | The paper identifies program direction and Codex assistance in research, writing and computation. It gives no complete contributor-approved CRediT matrix. | [Frontier.tex](../paper/Frontier.tex) |
| WP33 | Private research logs | Open | The public distribution records selected computational outputs. A redacted, hashed archive of prompts and conversations is unconfirmed. | [REPLICATION.md](../REPLICATION.md) |
| WP34 | Competing interests | Supported | The paper discloses that contributors are assessing their own program and identifies possible selection bias. | [Frontier.tex](../paper/Frontier.tex) |
| WP35 | Distribution terms | Partial | Apache-2.0 covers original code and exposition. Separate upstream terms persist. The suggested CC BY text split and universal SPDX headers are absent. | [NOTICE](../NOTICE) |
| WP36 | Threats to validity | Supported | The review names the shared search reduction, limited source coverage and unresolved outside replication. It distinguishes the finite and asymptotic claims. | [WhitePaper.pdf](../WhitePaper.pdf) |
| WP37 | Export review | Open | No documented export screening or professional opinion is cited. This evidence review makes no compliance finding. | [NOTICE](../NOTICE) |
| WP38 | Title and abstract | Supported | The abstract describes an examination of the 71-point exclusion and leaves the interval asymptotic open. It attributes the construction to prior work. | [Frontier.tex](../paper/Frontier.tex) |
| WP39 | Corrections and version history | Partial | The paper and citation metadata specify 1.1.0. The change record and corrections document revisions. Alignment with external archive versions remains provisional. | [CHANGELOG.md](../CHANGELOG.md) |
| WP40 | Venue disclosures | Outside scope | This is a project review. Any later venue submission needs human confirmation of its contribution statement and applicable disclosure rules. | [Frontier.tex](../paper/Frontier.tex) |
| WP41 | Outside reproduction | Open | Repeatable instructions and local reruns are available. No unaffiliated person’s clean build and report are evidenced here. | [REPLICATION.md](../REPLICATION.md) |
| WP42 | Separate review sessions | Open | The ten lenses below organize one assessment. There is no record here of ten independent sessions with separate outcomes. | [PAPER_REVIEW.md](../docs/PAPER_REVIEW.md) |
| WP43 | Dissemination sequence | Outside scope | The reference proposes a publication sequence. This inventory establishes no journal submission, registry acceptance, archive deposit or outreach. | [CITATION.cff](../CITATION.cff) |

## Ten lenses for follow-up review

The guide’s §9 describes ten perspectives. This single review uses them to identify specific tests a future reviewer could perform. No independent sessions, personal approvals or referee reports are implied.

| Lens | What would test this edition most directly? |
|---|---|
| 1 · Claim scope | Trace each abstract sentence to one source or computation. Separate the known 70-point construction from the proposed exclusion of 71. |
| 2 · Definitions | Check that the affine predicate forbids all five sites on a line. A four-term test would disqualify the same witness. |
| 3 · Formal trust | Compare the six dependency lines with a clean execution and export the declarations for another kernel. Inspect the hypotheses of the pencil argument. |
| 4 · Prior art | Search for a minimum blocker of size 55 as well as a maximum line-free set of size 70. An earlier exact result would change the attribution. |
| 5 · Citation quality | Follow the published figure, the December manuscript and each unresolved identifier to their dated versions. Check later corrections. |
| 6 · Quantitative methods | Recalculate the ratios as exact fractions and verify the baseline endpoints. Overlapping searches cannot be added as independent trials. |
| 7 · Reproduction | Ask an unaffiliated reviewer to start from the release archive, regenerate the paper and separately repeat the native searches. Record any undeclared dependency. |
| 8 · Provenance | Compare the release tag, archived commit, manifest and attestation subjects against the actual downloaded bytes. |
| 9 · Research conduct | Check each source credit and license exception. Seek contributor confirmation of the roles and self-assessment disclosure. |
| 10 · Adversarial mathematics | Try to find a section orbit missed by both normalizations or a valid completion incorrectly rejected by the common reduction. Even a single survivor would require renewed analysis. |

## Practical checks

From the repository root, run `python -B formal/replay.py --records` to inspect saved dependency statements and source identities. Remove `--records` for a fresh Lean execution. Run `python -B finite-check/audit.py` for the offline mathematical tests. The [native replay guide](../finite-check/README.md) distinguishes the longer searches. The [Tectonic instructions](../paper/README.md) explain how to rebuild the PDF. None of these local checks can attest to an external deposit or another researcher’s review.
