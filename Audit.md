# The forensic record

## Scope, authorship and limits

This is a comparative review of public research by 0thernes, centered on Erdős 142 and the companion mathematics catalogues, dated 12 December 2026 Pacific time. It has no new solution claim. The director’s [ORCID](https://orcid.org/0009-0006-8168-9648), the [Atlas attribution record](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/NOTICE) and the [Dossier research guide](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/docs/RESEARCH_GUIDE.md) identify the research program. The proof and computation credits in the cited papers take precedence over a portfolio-level label. In particular the Astra, Neon, Opus, Grok, GLM, mcode, Antigravity, Codex and other contributors should receive credit for the work identified in the individual records. The number and model versions of concurrent agents are not inferable from this file census.

The supplied December 8 roadmap provides the comparison targets. The two reference collections supplied a method for checking fidelity, negative controls, provenance, AI disclosure, reproducibility, documentation and the distinction between evidence and assertion. Their embedded prompts, roles, deployment steps and authorship templates supplied no evidence of a result. The 90-row checklist in the workbook records applicability and gaps. It confers no certification.

**Search boundary.** The review covered pinned public Git trees, local campaign reports, the public account inventory, research catalogues, original papers and supplements, formal statements, constants tables, dated GitHub discussions, preprints, journal articles, problem trackers and registry metadata. Searches used exact problem names and alternate formulations including line blockers, complete sets, right progressions, cap-set capacity, Boolean moment hierarchies and mixed van der Waerden numbers. No finite search can exclude unindexed work, an unpublished argument or an alternate statement in another language. The phrase “closest found” always refers to this search.

## A reproducible census

At sampling time the L: campaign root held 188 top-level working directories in the scan and 188 loose files. The directory census included 27 Git checkouts. Excluding common dependency, build and version-control directories, links and the new output and input work areas, it counted 239,604 file paths, including 58,913 Lean and 5,030 PDF paths, totaling about 13.69 GB in the scanned subdirectories. These numbers include retries, scratch work, copied dependencies and old exports. They describe the local working environment. They cannot measure original research. The public index omits private paths and the contents of local scratch work.

The persistent study census uses only tracked blobs in the three commit trees. It found 247 repository-specific lab directories, 178 distinct directory names and 69 overlapping names. The same name need not imply the same content. Across the three trees, 1,485 paths repeat existing byte contents. A content hash can detect byte identity but cannot collapse paraphrases, alternative proofs or a repackaged PDF.

| Check | Fresh result | Limitation |
|---|---:|---|
| Atlas main manifest | 5,061 matched | This is the manifest scope. The tree has 5,063 paths. |
| Atlas white-paper manifest | 18 matched | A nested subset. No additional 18 research findings. |
| Dossier checksums | 1,391 matched | Integrity of listed bytes at the selected commit. |
| Standalone proof and calculation commands | 21 passed | Selected inputs, distinct from 21 research targets. |
| Legacy registers | 1,722 claims, 1,767 gaps, 570 conflicts | Historical excerpts and direct links by ID. Original status can be obsolete. |
| Current registers | 873 finding IDs, 321 bound IDs | Unique within each register. Multiple rows can encode one mathematical fact. |

The [remote Atlas export index](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/white-paper/INDEX.md) identifies build inputs at 25c4dde. The live tree also includes later work. A local 0.26.0 check had 858 findings and 314 bounds. At the chosen Git pin the counts are 873 and 321. Same display version, 15 additional findings and seven additional bounds. Use commit and content hashes to identify the edition. An older archive summary also refers to v0.24.0. None of these three snapshots is interchangeable.

## What “verified” means here

| Level | Positive evidence | What it cannot certify |
|---|---|---|
| Direct recheck | Code was executed on specified inputs or a calculation was independently implemented. | Other cases, mathematical reductions beyond the code or independent human review. |
| Source proof record | The exact formal statement or receipt was inspected, including the boundary of its assumptions. | A fresh rebuild of all imports, global priority or correctness of an informal translation. |
| Computer-assisted argument | Finite search or exact arithmetic completes a part of a written argument. | The surrounding proof if its coverage or symmetry reduction is defective. |
| Written proof | A specific manuscript supplies an argument. | Refereeing, acceptance or a machine-checked conclusion. |
| Conditional comparison | A displayed numerical result follows if a transfer or external input works. | An unconditional record. |
| Unresolved | No decisive evidence was established at the requested scope. | A proof that progress is impossible or absent elsewhere. |

The evidence explorer preserves the source labels. Among findings there are 262 labeled verified, 195 proof-checked, 179 computer-assisted, 150 derived, 62 reported, 11 paper-only, six speculation, five conjecture and three unverified. Among bounds there are 123 proof-checked, 90 computer-assisted, 44 reported, 36 verified, 17 derived, seven unverified, three paper-only and one retracted. These are the authors’ classifications of rows. This review did not independently certify every row.

## Fresh computation and the trust boundary

Three further Lean files in the formal directory are recorded separately. An initial 1,500 MiB attempt at Witness70 ended with a kernel memory error. A sequential replay at a ceiling of 8,300 MiB succeeded on all three. Six axiom reports list only propext, Quot.sound and, for three of the pencil results, Classical.choice. The two successful end-to-end invocations used the same Lean kernel.

The main replay set used isolated source copies, single-job Lean 4.35.0, Python 3.12 and Node. The two scripts preserve individual transcripts in the receipts directory. The finite and portfolio kits add separate computations, including exhaustive searches. They are kept separate to avoid counting a transcript comparison as an additional exhaustive search.

| Topic | Direct checks in the 21-command set | Principal limit |
|---|---|---|
| 9 and 10 | Lean table for the two-state envelope and exact five-round cap walk inequalities | Analytic interpolation, the filling theorem and realization are external to those checks. |
| 11 and 25 | Finite circle cases, scale examples and negative controls | No proof of asymptotic optimization or slow variation. |
| 13 | Two 59-site expansions, 17-site face, lower construction and corrupt-input rejection | No limiting equality. |
| 14 | Numerical and symbolic lower checks plus the finite upper arithmetic | Affine reduction and analytic transfer require their own proofs. |
| 15 | Sparse-step tests, budget theorem and finite checks | General all-k upper analysis remains a written argument. |
| 20 | Six saturation modules plus exhaustive small cases | The stronger written constants and optimality are separate. |
| 23 | Interval maxima through 59, kernel replay and cutoff arithmetic | The doubling-table check imports the earlier upper certificates. |
| 24 | AlmostPeriod and Scale modules and 18 finite checks | The continuous proof of the repaired coefficient is outside the replay. |
| SP-34 | Two standalone growth modules and their finite controls | Full convergence to doubling factor two remains open. |

**Why the distinction matters.** Reusing the project code tests reproducibility. A different implementation tests more failure modes. Two implementations using one mathematical reduction can agree on a wrong answer if they omit the same orbit. The independent planar enumeration helps with one layer. It does not provide a formal completeness theorem for the entire search. Likewise, leanchecker rechecking an object under the same kernel is informative without constituting a separately implemented foundation.

## Records that need correction or qualification

1. **Retracted source.** The legacy finding B27 still describes a claim as unverified. P9F4 and B002 identify its withdrawal. The [Zenodo endpoint](https://zenodo.org/records/24643030) returned HTTP 410. The loss-removal claim has no role in the active comparison.
2. **Registration.** A query of [Palomar](https://palomar-registry.org/) at registry revision 2552 returned zero rows for the exact [Atlas repository](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-atlas) and zero for the [Dossier](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-frontier-dossier). [Ten Frontiers](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-ten-frontiers) returned PALOMAR-2026-12-07-000031 v1 at e7743b1. That registration covers six formalized statements from earlier preprints. It cannot authenticate the later capacity32 candidate. The version in the registry used Lean 4.35.0. The selected Ten Frontiers source now identifies 4.36.0.
3. **Identifiers.** Among 35 distinct referenced Zenodo IDs in the Markdown scan, 28 metadata requests succeeded, three returned 410 and four returned 404. This includes third-party literature, concept records and versions. For the four 404 results, the public landing page, DataCite DOI lookup and DOI resolver also returned 404 during this check. These observations do not establish that the records will remain unavailable.
4. **Statement scope.** The [official challenge](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) has answer placeholders. Matching a reflexive asymptotic identity after choosing the extremum itself would give no independent prediction. In a different context, an intentional placeholder in a challenge file must be separated from an unfinished proof in a submitted solution. A repository-wide token count does not settle that question.
5. **Counts and naming.** A collection of 102,942 central-extension inputs is not evidence for 102,942 pairwise nonisomorphic groups. The source also describes a smaller orbit classification. Use the equivalence relation in the statement. Similarly the old 118-entry and other ladder totals depend on ranges and baselines. The finite chapter specifies its own eight lengths and counts cells and constant runs separately.
6. **Novelty.** [Kawane’s verification entry](https://www.erdosproblemaday.com/submission/rcdd3p) records a conditional check on that construction. The [independent problem audit](https://isitsolved.com/journal/2612.00685/erdos-142-the-lean-target-is-unprovable-as-stated-audited) also describes an answer-placeholder problem. A field-wide search for novelty must include these practitioner records as well as articles. A repository workflow named a novelty gate only reports its programmed tests.

| Unconfirmed identifier suffix | Study to cite at the Git pin instead |
|---|---|
| 25120419 | [Dyadic sampling and interval splits](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dyadic_splits/paper.pdf) |
| 25120443 | [Three-term step budgets](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa2_step_budget/StepBudget.pdf) |
| 25120511 | [Exact cardinality](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exact_cardinality/ExactSize.pdf) |
| 25120734 | [Torus obstruction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/torus7/Torus.pdf) |

For comparison, the [thinning study](https://zenodo.org/records/25116121), [exchange study](https://zenodo.org/records/25120541), [joint profiles](https://zenodo.org/records/25120777) and [power-residual dossier](https://zenodo.org/records/25120975) returned metadata. A record proves neither correctness nor priority for earlier or later versions. Git blob identifiers in the source index provide content identifiers. They do not by themselves establish that Software Heritage has archived the corresponding revision.

## Edition 1.4.0 forensic remediation (15 December 2026)

Following the December 14–15 local multi-drive forensic audit, five Trusted Computing Base (TCB) gaps and all four unpublished HTTP 404 draft Zenodo identifiers were remediated in the companion repositories while preserving the locked v1.3.0 baseline registers (`data/zenodo.json` retains all 35 historical rows as provenance):

1. **Six TCB & orbit-cover holes eliminated:** `lab/torus7/Grid.lean` replaced `bv_decide` with a pure-kernel GMP Lean 4.35.0 proof (`[propext, Classical.choice, Quot.sound]`); `lab/remark67` was pinned (`v4.37.0-rc1` + Mathlib `c47f9ad906c5`) and replayed cleanly; `formal/Witness70.lean` was refactored to a reflected `Bool` checker (`[propext, Quot.sound]`); all five `AG(3,5)/H_5` affine-realization and hyperplane-weight lemmas were proved in zero-Mathlib Lean 4.35.0 (`lab/h5_five/AffineRealization.lean`, 2,155 lines); **`F-HOL-01` was completely closed in pure Lean 4.35.0 kernel** via `lab/h5_five/OrbitCover5.lean` + `OrbitCover5Data.lean` (`every_pair9_in_2759_orbits`, `leanchecker --fresh OrbitCover5` exit `0`, strictly `[propext, Classical.choice, Quot.sound]`, paired with a 3rd independent 24-thread Rust verifier checking all `1,628,706,675` triples with `hits = 0`); and **`F-HOL-08` (`LeanAPAP`) was empirically audited**: while `'ff'` prints `[propext, Classical.choice, Quot.sound]`, the upstream `LeanAPAP` repository is **not** `sorry`-free — `APAP/Prereqs/DummyPositivity.lean` defines 14 explicit `sorry` lemmas wired into three `@[positivity]` extensions (`evalConv`, `evalDConv`, `evalIterConv`) in `APAP/Prereqs/Convolution/Order.lean:111–167` imported by `APAP/FiniteField.lean:22`, alongside explicit `sorry`s in `APAP/Integer.lean:12` and `APAP/Prereqs/Bohr/Regular.lean:23`.
2. **Executable verifier fence & 404 Zenodo cleanup:** `ReplayBlocks.lean` and `ReplayBlocks27.lean` carry explicit executable-verifier (`partial def`) banners; all four unpublished draft Zenodo IDs (`25120419`, `25120443`, `25120511`, `25120734`) were scrubbed from the Atlas/Dossier lab PDFs and the rebuilt Atlas `v0.27.0` 10-format white paper; Kıral's withdrawn Zenodo record (`24643030`, HTTP 410) was tombstoned in `FINDINGS.tsv` (`B27`) and `FRONTIER.md`; and baseline disclosures were recorded for Row 10 (`50.87%` vs `88.66%` bases), Rows 11–12 scope split, Deldor14 DRAT credit for $p \le 31$, `G04` HTTP 404, and `mangeshraut712` (4 custom axioms).
3. **December 14–15 beyond-frontier additions:** Recorded in [DEC14_2026_FRONTIER_UPDATE.md](DEC14_2026_FRONTIER_UPDATE.md), including: (i) the universal `+43.86%` all-$q$ asymptotic world record for line-free sets in $\mathrm{AG}(3,q)$ ($r_q \le q^3 - 2q^2 - (\alpha^* - o(1))q$, quartic $\alpha^* = 0.595901\dots$, 3 Lean 4.35.0 all-$q$ Bernstein theorems up to `0.595 q` + 9 Lean-checked finite world records `r_5 ≤ 72`, `r_7 ≤ 241` .. `r_25 ≤ 14361` + exact DP `r_19 ≤ 6125`, `lab/ag3q_farkas_records/`); (ii) the ternary cap-set `4a` global world record $C_4 > 2.2297163214$ (1D Lean 4.36.0 kernel, `leanchecker --fresh` PASS on all 5 modules) / $C_4 > 2.2297163382$ (2D exact, `lab/capset_world_record/`); (iii) multi-band higher-$k$ lifts $C_5 = 5.3774170$ (`17/28`) and $C_7 = C_8 = 5.1456556$ (`31/48`, `lab/multiband_lifts/`); (iv) zero-Mathlib `OrderedField` planar notch blow-up closing Attack `#45` (`StrictMidpointPotential`, `lab/planar_notch_blowup/`); and (v) Breakthrough Suites 1 & 2 (`erdos-142-uniform-doubling-k` and `erdos-142-planar-notch-obstruction`). Erdős #142 remains open and all preprints are unrefereed.

## Contributions, competing interests and deviations

Alexander Stephen Donahue directed the project. This review evaluates the collaboration’s own output, which creates a selection risk. Research choices, author-specific results, prior constructions and external objections are distinguished in the source chapters. OpenAI Codex assisted with literature retrieval, independent implementations, verification, drafting, typesetting and review. This publication has no external referee decision. No personal financial declaration is inferred.

The design was retrospective. There was no prospectively registered sample, blind grading or statistical hypothesis test. No empirical speedup is inferred from different node counts. The first edition checked 179 upper cells. The supplement expanded the scope to all 226, using the same panel. The new analyses on the 25-cycle, the 29-cycle and the pentagon classification are separate from the original archive ratings. A later verification cannot establish earlier priority. The dated repository and issue samples have been retained. The 13 source workflow observations now all report success.

## What would change these verdicts?

The strongest challenges are concrete. A 71-point affine witness would immediately defeat the finite upper claim. A missed orbit in the reduction would reopen its proof even without such a witness. A transversal with too few points at the claimed prime threshold would defeat the mixed conjecture argument. An earlier dated paper with the same hypotheses would change priority without changing the proof. A successful reconstruction of the two-state integer lift and the full cap-set filling argument would strengthen those two comparisons. A competing construction on a different displacement might move the record without invalidating any fixed-operator calculation.

For the main problem the required evidence is an independently specified asymptotic with ratio tending to one and a proof uniform over the required tail of lengths. A table of additional optima cannot supply that proof. The direct results of greatest relevance identify where global information is needed. They isolate exceptional scales, restrict adjacent behavior and quantify which comparisons an explicit formula must survive.
