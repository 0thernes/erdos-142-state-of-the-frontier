# Erdős 142 · State of the frontier

[![Offline checks](https://github.com/0thernes/erdos-142-state-of-the-frontier/actions/workflows/verify.yml/badge.svg)](https://github.com/0thernes/erdos-142-state-of-the-frontier/actions/workflows/verify.yml)
[![Edition 1.4.0](docs/edition.svg)](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases/tag/v1.4.0)
[![Apache 2.0](docs/license.svg)](LICENSE)

This atlas compares the 0thernes collaboration’s work on arithmetic progressions with the closest bounds we could document, and gives readers the examples, tests and sources needed to challenge the comparison.

**Erdős #142 remains open.** The question asks for an asymptotic formula for the largest subset of an integer interval avoiding a fixed length of progression. The 70-point example lives in a finite affine space. The computational upper bound in that space has a separate [coverage question](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues/2).

**21 December 2026 · working revision of edition 1.4.0.** This working revision records the companion status after the 20–21 December documentation passes. It is not a new tagged release. Cite the [v1.4.0 edition](https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/v1.4.0) for the 15 December comparison, and cite an exact commit for later work.

- **21–22 December 2026 audited additions (live on GitHub, CI green):**
  - [`0thernes/erdos-142-iter136-audited-lean4`](https://github.com/0thernes/erdos-142-iter136-audited-lean4) (`v1.0.0`, `6f477499`, archive `0TH-2026-066`): independently audited **131/131** zero-Mathlib Lean 4.36.0 suite (`123,453` lines, `4,885` public theorems, `0` forbidden axioms, `leanchecker --fresh` exit `0`, `13` raw defects formally refuted inside Lean 4, newly verified `110`-point 5-AP-free set in $\mathbb{F}_7^3$; raw browser extracts preserved untouched at `3/131`).
  - [`0thernes/erdos-142-m03-shared-shift-draft`](https://github.com/0thernes/erdos-142-m03-shared-shift-draft) (`v1.0.1`, `9fe1ddea`): 24-page fixed-$\mathbb{F}_p^n$ working paper (`M03 v6`) with 2 zero-Mathlib Lean 4.36.0 modules (`Merge.lean`, `Tags.lean`) and 4 exact Python checks (`replay.py`). Unrefereed draft; does not close integer $r_4(N)$.
  - [`0thernes/erdos142-battlespace-dashboard`](https://0thernes.github.io/erdos142-battlespace-dashboard/) (`76/76` public repos CI green) & live [**ISR-IPB v56.0 Audited Battlespace Atlas**](https://0thernes.github.io/erdos142-battlespace-dashboard/atlas-v56.html). Live 21 December Tao [4b table](https://github.com/teorth/optimizationproblems/blob/main/constants/4b.md) also lists starred `Don2026-4b` at `0.7580764741243*` (`#2*`) behind `Tir2026-4b-v2` at `≥ 0.758076588229*`. Erdős #142 remains open.
- [Atlas](https://github.com/0thernes/erdos-142-atlas/tree/de0c363e63c91e9310f80a4d538dab65a6443d79) main is `de0c363e` after [PR 22](https://github.com/0thernes/erdos-142-atlas/pull/22), [PR 23](https://github.com/0thernes/erdos-142-atlas/pull/23), [PR 24](https://github.com/0thernes/erdos-142-atlas/pull/24), [PR 25](https://github.com/0thernes/erdos-142-atlas/pull/25) and [PR 26](https://github.com/0thernes/erdos-142-atlas/pull/26). Those merges regenerated inventories, qualified the 15 December 4a/4c candidate rows, labelled incomplete Lean files without filling `sorry`, refreshed sealed lab checksums after those comment-only labels, and matched the live 21 December 4c table. The Atlas README still labels the source edition v0.27.0 from 15 December; later files belong to working revisions.
- [Frontier Dossier](https://github.com/0thernes/erdos-142-frontier-dossier/tree/38cbb1ed47b3b8bf928e651f740f2e38b006de76) main is `38cbb1ed`.
- The live [4a table](https://teorth.github.io/optimizationproblems/constants/4a.html) and [4c table](https://teorth.github.io/optimizationproblems/constants/4c.html), read on 21 December 2026, list later starred candidates than the 15 December project rows. For 4a, Tir2026-4a-v2 is listed at \(> 2.2304323250\). For 4c, later starred rows include Tir2026-4c at \(2.5053321955\), NW2026-4cR3 below \(2.50533219533908\), and Don2026-4c4 at \(2.505331884734\). Starred table entries are not refereed world records. The [4c v3 integer transfer](https://github.com/0thernes/erdos-142-behrend-4c-record-v3/tree/452a11de25c9482e8b273b9ba068a8f026b1b258) remains conditional. The [4a Lu-v2 study](https://github.com/0thernes/erdos142-capset-4a-lu-v2-record/tree/7767ed5d72302c0e687cd49cada49b1230e29680) records its trial base \(2.2304314751\) against that later starred 4a row.
- The earlier mirror [`erdos142-subquarter-ghost-and-spec`](https://github.com/0thernes/erdos142-subquarter-ghost-and-spec) is superseded by [`erdos142-subquarter-ghost-erdos160`](https://github.com/0thernes/erdos142-subquarter-ghost-erdos160/tree/aabe4155f4710ca28cd5be540f25a90fadef84fc). Erdős #160 also remains open. Conditional Roth hypotheses in that successor stay labelled conditional.

## Research updates

**26 December 2026 · Two finite-field questions with different quantifiers**

- In affine three-space over the field of order 19, [Lean verifies an upper bound of 6,125](https://github.com/0thernes/erdos-142-atlas/tree/21f22b1c764a89bd4ce1d6d0611f06d8a8612543/lab/ag3q_farkas_records) for sets avoiding a complete line. A [second proof](https://github.com/0thernes/erdos-142-atlas/tree/b73c282d1c22dd955e2048ac2823c547130e0258/lab/ag3q_barrier) shows why adjusting the weights in the same three tests cannot lower this to 6,124. The [Dossier checker](https://github.com/0thernes/erdos-142-frontier-dossier/blob/c52cf86d0a4111ec85ed9ca5b0c5f715d764563e/docs/AFFINE_734.md) tests proposed 734-point complements. [Equality remains open in this work](https://github.com/0thernes/erdos-142-atlas/issues/29).
- For the [Campaign v60 recurrence](https://github.com/0thernes/erdos-142-battlespace-campaign-v60/tree/ffc2f1f2b9b1b463379825933657d25e1b785327), Lean proves $(n+2)R(n)\le 2p^n$ under the displayed recurrence and size assumptions, including $R(0)\le 1$. The shift is sharp uniformly for numerator two. The [general construction of prime-field slices](https://github.com/0thernes/erdos-142-battlespace-campaign-v60/issues/1) is on paper. The conditional induction alone gives no asymptotic formula on integer intervals.

These links update the working guide. The dated report and its recorded comparison set are unchanged.

Research edition **1.4.0** preserves the [original report](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/1d8dea6122932edf17fc894927bc95086c8d804f/Report.pdf) and [original dossier](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/1d8dea6122932edf17fc894927bc95086c8d804f/Dossier.pdf). The [report](Report.pdf) and [dossier](Dossier.pdf) in this working revision include later edits. [Check the source ZIP](REPLICATION.md#1--check-the-distributed-edition) before comparing versions.

**20 December 2026** · The [15 December edition](https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/v1.4.0) is a dated comparison. Later work is listed below with its proof limits. The [portable checks](REPLICATION.md) cover files in this repository. Readers can replay each external result at the cited revision.

**[Six companion studies and their verification limits](docs/six-results.md)** · Read the mixed prime proof, the doubling-fibre correction and the torus exclusion alongside the remaining growth hypotheses. The comparison distinguishes integer upper bounds from finite-field cap estimates.

**SP-46 · A strict gain over one quarter · 20 December 2026.** The “Open” label for [Atlas question 8](https://github.com/0thernes/erdos-142-atlas/issues/8) in the [report](Report.md) and [dossier](Dossier.md) records the earlier status. The unconditional [Lean proof](https://github.com/0thernes/erdos-142-atlas/blob/55c7981d9144c6d05a0a051f758d0a3d0f1f859c/lab/strict_quarter/StrictQuarter.lean) gives one infinite set of nonnegative integers with no nonconstant three-term arithmetic progression and a fixed integer $q>0$. At every positive length $n$ its count in $[0,n)$ is at least $(1/4+1/(4q))r_3(n)$, where $r_3(n)$ is the largest size of a progression-free subset of that interval. This answers the liminf question. The optimal constant and the asymptotic in Erdős #142 remain open. [Paper](https://github.com/0thernes/erdos-142-atlas/blob/55c7981d9144c6d05a0a051f758d0a3d0f1f859c/lab/strict_quarter/StrictQuarter.pdf) · [Replay](https://github.com/0thernes/erdos-142-atlas/blob/55c7981d9144c6d05a0a051f758d0a3d0f1f859c/lab/strict_quarter/README.md#replay)

**Exact size in the moment relaxation · 20 December 2026.** The [written Fourier proof](https://github.com/0thernes/erdos-142-frontier-dossier/tree/42830d73ff6a233e67ae48fe2eaec8ca1171cc3e/lab/fourier_direct) gives sizes through $\max(1,\lfloor pN/4\rfloor)$ for the paper’s fixed-order density $p$. Lean verifies the $Q/6$ comparison. [The expansion](https://github.com/0thernes/erdos-142-frontier-dossier/issues/15) and interval assembly still need Lean proofs. A feasible moment table need not describe a set.

**Triple counting · 20 December 2026 · proof-checked under the stated hypotheses.** Suppose each point lies in at most two triples. Match as many intersecting triples as possible, breaking ties in favor of pairs sharing two points. The [Atlas product bound](https://github.com/0thernes/erdos-142-atlas/blob/ab6e91463edb9030c44435e3780ad1ee93f5de01/lab/entropy_sharp/Residual.lean) allows unmatched triples. For $b$ pairs, [Lean proves the sharp deletion estimate](https://github.com/0thernes/erdos-142-atlas/blob/ab6e91463edb9030c44435e3780ad1ee93f5de01/lab/entropy_sharp/Credit.lean) if the charges in the [supplement](https://github.com/0thernes/erdos-142-atlas/blob/ab6e91463edb9030c44435e3780ad1ee93f5de01/lab/entropy_sharp/Unmatched.pdf) sum to at most $4b$. The eight-point equality example scores 10 against a limit of 8. [The unrestricted formal proof remains open](https://github.com/0thernes/erdos-142-atlas/issues/19).

## Earlier updates

**Question 18 · 365 sites · 17 December 2026.** The [historical dossier](Dossier.md#18--the-212-and-365-barriers) required at least 13 omissions from the 64-point ternary seed. A [later computer-assisted search](https://github.com/0thernes/erdos-142-frontier-dossier/blob/bf25d5e9db0012b72dc66ac0d3280ca39b691421/lab/ternary365/EndpointCharge.pdf) excludes every case through 15 omissions. Any 65-point subset of 365 consecutive integers with no three-term arithmetic progression must therefore omit at least 16 seed points, retain at most 48 and add at least 17. [Lean](https://github.com/0thernes/erdos-142-frontier-dossier/blob/bf25d5e9db0012b72dc66ac0d3280ca39b691421/lab/ternary365/EndpointCharge.lean) verifies the endpoint constraints. The [exhaustive enumeration](https://github.com/0thernes/erdos-142-frontier-dossier/blob/bf25d5e9db0012b72dc66ac0d3280ca39b691421/lab/ternary365/README.md#replay) runs separately in C++. Whether such a set exists remains open.

**Five-term progressions · verification edition 1.1.0 · 20 December 2026.** The [Atlas study](https://github.com/0thernes/erdos-142-atlas/blob/b7375ff55e1e599b00a9f7680792624cada0d063/lab/five_fronts/README.md) proves a density of $38/63$ with one upper-digit count and the best uniform allowance $+1$ for the two-interval test. Its [Lean proof](https://github.com/0thernes/erdos-142-atlas/blob/b7375ff55e1e599b00a9f7680792624cada0d063/lab/five_fronts/concentration/SharpReal.lean) gives the factor $(\log_2 N)^{-1/3}$ in the earlier two-interval bound for $N\ge 2^{4096}$. The [three-term comparison](https://github.com/0thernes/erdos-142-atlas/blob/b7375ff55e1e599b00a9f7680792624cada0d063/lab/five_fronts/matching/README.md) still depends on analytic estimates. The asymptotic problem remains open. [Replay the four Lean projects](https://github.com/0thernes/erdos-142-atlas/blob/b7375ff55e1e599b00a9f7680792624cada0d063/lab/five_fronts/VERIFICATION.md). The concentration bound uses the two-interval construction. Combining it with the three-interval alphabet remains [open](https://github.com/0thernes/erdos-142-atlas/issues/20).

**Triple counting · 17 December 2026 · paper-only.** The [Atlas manuscript](https://github.com/0thernes/erdos-142-atlas/blob/dc65a1aaaaeb8105b923a29b7489934caec99643/lab/entropy_sharp/Sharp.pdf) gives the sharp deletion factor $\sqrt{304/343}$ and classifies equality. [Lean](https://github.com/0thernes/erdos-142-atlas/blob/dc65a1aaaaeb8105b923a29b7489934caec99643/lab/entropy_sharp/Perfect.lean) proves the case of paired triples at maximum point degree two. The [general implication](https://github.com/0thernes/erdos-142-atlas/blob/dc65a1aaaaeb8105b923a29b7489934caec99643/lab/entropy_sharp/Accounting.lean) still assumes the decomposition for unmatched triples. The all-length counting question and Erdős #142 remain open.

**Historical companion records** · [Scholarly index](docs/CROSS_REGISTRY_SCHOLARLY_INDEX.md) · [22-project ledger](docs/HIGH_STRANGENESS_22_PILLAR_BREAKTHROUGHS_2026-12-15.md) · [Profile](https://github.com/0thernes/0thernes). Counts, rankings and service observations belong to their original dates. This unrefereed edition does not independently validate external priority, registry status or every proof in those projects.

**Finite geometry · 20 December 2026.** Why do four sorted profiles need five searches? In (9,9,10,10,16), affine maps preserve whether the largest section lies at the midpoint of the two smallest ones. The Atlas supplement [H5 v1.1.1](https://github.com/0thernes/erdos-142-atlas/releases/tag/h5-encoding-v1.1.1) proves this split and the abstract Boolean encoding in Lean. The corrected checker rejects six malformed RAT cases. Two checkers accepted five fresh refutations for pair 0. The match across all 13,795 cases concerns input hash prefixes. The [upper bound of 70](Finite.md) remains computer-assisted. [Open formalization steps](https://github.com/0thernes/erdos-142-atlas/issues/15).

**Earlier five-term bounds · 17 December 2026.** The [two-band theorem](https://github.com/0thernes/erdos-142-frontier-dossier/tree/bb069e343546966b4c772b2c654bf7449b5f78f8/lab/prefix_barrier) limits the passing alphabet to $3q/5+20$ digits, with sharp limiting density $3/5$. The [five-term construction](https://github.com/0thernes/erdos-142-frontier-dossier/tree/bb069e343546966b4c772b2c654bf7449b5f78f8/lab/five_uniform) gives the exact binary coefficient $6(\log_2(5/3))^{1/3}$ with polynomial factor $(\log_2 N)^{-2/3}$ for $N\ge 2^{4096}$. These results postdate the report below. Both concern a restricted construction. The fixed-length asymptotic remains open. [Papers and checked sources](https://github.com/0thernes/erdos-142-frontier-dossier/releases/tag/five-terms-v1.1.0). The later Atlas study sharpens the additive allowance to $+1$ and the logarithmic factor to $L^{-1/3}$ for $L=\log_2 N$.

[**Explore the atlas**](https://0thernes.github.io/erdos-142-state-of-the-frontier/) · [**Try the lab**](https://0thernes.github.io/erdos-142-state-of-the-frontier/Lab.html) · [**Download the offline edition**](https://github.com/0thernes/erdos-142-state-of-the-frontier/archive/1d8dea6122932edf17fc894927bc95086c8d804f.zip) · [**Quickstart**](#quickstart) · [**Usage**](#usage) · [**Limitations**](#limitations)

| Start with a question | Read or use |
|---|---|
| Can a 71st point be excluded? | [Seven-page white paper](WhitePaper.pdf) · [TeX source](paper) · [proofs](formal) · [finite audit](Finite.md) |
| Where are we ahead, level or behind? | [76-page comparative report](Report.pdf) · [Markdown](Report.md) · [literature](Literature.md) · [portfolio](Portfolio.md) |
| Which goals changed? | [14-page dossier](Dossier.pdf) · [Markdown](Dossier.md). Seven review questions and 21 research targets, also included in the report. |
| Can I inspect a specific claim? | [Atlas](https://0thernes.github.io/erdos-142-state-of-the-frontier/) with 25 collections, eight numerical comparisons, two finite witnesses and all 226 periodic words. [Lab](https://0thernes.github.io/erdos-142-state-of-the-frontier/Lab.html) with six investigations and 12 questions. |
| Can I work with the data? | [29-sheet workbook](Evidence.xlsx) · [registers](data) · [42 exact ratios](data/ratios.csv) · [file-by-file comparison](data/edition-audit.csv) |
| What could overturn the conclusions? | [Claims and tests](CLAIMS.md) · [prior corrections](Corrections.md) · [review record](docs/PAPER_REVIEW.md) · [replication](REPLICATION.md) |

## Who leads on which question?

[**Browse the 31 public GitHub records**](https://0thernes.github.io/erdos-142-state-of-the-frontier/#publicmap) · [Why each one counts or was excluded](docs/PUBLIC_MAP.md) · [Corrections and coverage limits](docs/PATCH_AUDIT.md) · [Glossary](docs/glossary.md)

The [interactive comparison](https://0thernes.github.io/erdos-142-state-of-the-frontier/#field) follows 22 records in five areas. Each gives the contributor, date, result, scope and source. The final four chapters cover [interval competitors](docs/INTERVAL_AUDIT.md), [finite records](docs/FINITE_AUDIT.md), [formalization and AI](docs/FORMAL_LANDSCAPE.md) and the [public repository index](docs/PUBLIC_MAP.md).

- **Intervals.** Outside groups supply the major general upper bounds. OpenAI’s manuscript claims a stronger rate than the quantitative Lean conclusion. The designated comparator tests the reciprocal-sum consequence. The project’s three-term coefficient changes the closest listed shared construction only in the seventh decimal place.
- **Finite geometry.** The 70-point example belongs to earlier work. The strongest proposed project contribution excludes 71. Two exhaustive computations rely on a common reduction. A missed class would reopen the argument.
- **Statement fidelity.** [Left to Solve](https://lefttosolve.com/p/Erdos142.erdos_142) records a checked submission against a mis-stated target. A formula that effectively enumerates the original search space leaves the mathematical question open.

The [30-tier repository review](REVIEW.md) groups all 90 supplied controls into reader questions. [Filter the evidence](https://0thernes.github.io/erdos-142-state-of-the-frontier/Atlas.html#tiers) and inspect the three criteria behind each status. The [latest audit](docs/PATCH_AUDIT.md) records 7 groups complete, 18 partial, 3 outstanding and 2 outside scope.

## The closest comparisons

| Question | Closest comparison used here | Result and evidence boundary |
|---|---|---|
| Maximum number of points avoiding a full line in AG(3,19) | [Elsholtz et al., Corollary 1.4](https://arxiv.org/pdf/2310.03382v2#page=2) gives 6,130 after rounding down its first bound. | [At most 6,125](https://github.com/0thernes/erdos-142-atlas/blob/21f22b1c764a89bd4ce1d6d0611f06d8a8612543/lab/ag3q_farkas_records/Order19.lean), proof-checked. This compares two upper bounds and makes no priority claim. |
| Maximum number of points avoiding a full line in AG(3,5) | [Published 70–73](https://link.springer.com/article/10.1007/s10998-024-00617-x), then [70–72 on 7 December](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd) | [70](Finite.md). The example was known. Two rerun searches exclude a blocker of size 54 under a shared reduction. The exact upper bound is computer-assisted and awaits outside review. |
| How much larger can a progression-free set be on twice the interval? | [Earlier uniform lower ratio of 15/14](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/uniform_doubling) | [At least 160/137 for all k ≥ 3, and 3/2 for k ≥ 4](Case-studies.md). The named Lean modules passed fresh checks. Convergence to two for fixed k remains open. |
| Five-term construction coefficient in base two | [O’Bryant’s 6](https://arxiv.org/abs/0811.3057v3), then 5.51744584 in the project | [5.419596929](Literature.md). A 9.67% reduction from 6 and 1.77% from the earlier project value at unchanged exponent 1/3. The optimization includes a written argument. |
| Three-term construction coefficient in base two | [Same witness, reported bound below 2.505367167](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) | [Proposed 2.50536707966](Literature.md). The incremental gain is about 0.00000348%. Prior work supplied the geometry and witness. The transfer to integers needs review. |
| Fourth strong power of the 29-cycle | [42,017 words in a published construction](https://combinatorialpress.com/article/ars/Volume%20066/volume-66-paper-19.pdf#page=11) | [42,050 words](Portfolio.md). An independent check inspected 3,364,000 directed neighbors. [MathWorld](https://mathworld.wolfram.com/ShannonCapacity.html) credits Donahue’s lower bounds for the 25- and 29-cycles. |

The [21 research decisions](Dossier.md) include three met milestones, one refuted proposal, nine partial results, two conditional comparisons, two draft arguments and four open targets. A refuted guess can be valuable. For example, the new interval lower bound 952/2475 exceeds 8/21.


For bounded steps, the 226 cells cover about 4.35 times the 52 entries in the matched printed table. Edition 1.0 checked 179 upper bounds. The [additional computations](finite-check/README.md) cover all 47 missing cases, with a periodic lower example for every cell. The coverage ratio counts table entries. It says nothing about priority or the size of an asymptotic gain.

## Quickstart

Open the [hosted atlas](https://0thernes.github.io/erdos-142-state-of-the-frontier/) or extract the [complete ZIP](https://github.com/0thernes/erdos-142-state-of-the-frontier/archive/1d8dea6122932edf17fc894927bc95086c8d804f.zip) and open **Atlas.html** in a browser with JavaScript enabled. Both the atlas and **Lab.html** run locally without a server or account. External references require an internet connection. GitHub’s file view displays source code.

![Interactive finite witness, line inspector, benchmark and step cutoff explorer](Preview.png)

### Usage

Start with **Who leads?**. Select **Browse GitHub** to check repository dates, scope and exclusions. Search for `=G08` to see exactly what a ProofMesh proof establishes. Select a research question, switch between contributors and choose **Inspect** to see the exact evidence row. On smaller screens use the Collection menu. Search **Cutoff values** for `=6/11` or **Repository review** for `=T30`.

1. Select **28 decisions**, search for `=21` and inspect the five planes. Switch witnesses and follow a line through the grid.
2. In **Restricted differences**, choose length 6 and cutoff 11 to see the density 58/89 and a period-89 example. Filter the register and export the selected rows.
3. In the [lab](https://0thernes.github.io/erdos-142-state-of-the-frontier/Lab.html), start with the period-27 word of density 8/27. Try the deliberately damaged example and look for the failure at step 1. Restore the word. Borrow the D = 12 triple witness, increase the cutoff to 13 and check why it fails.
4. Use **Clear**, select **Research ledger**, and enter `=R5` for the 29-cycle evidence. The retracted row B002 in the bound register records a change of evidence.

### Verify a download

From the extracted folder with Python 3.12, run the following offline check. It needs only the standard library.

~~~sh
python -B verify.py
~~~

Expect exit status zero and PASS messages for the registers, witnesses, recorded dependencies, finite calculations and portfolio checks. A changed byte should fail the manifest check. Preserve a failed download for comparison. [Replication](REPLICATION.md) describes optional browser, workbook, proof and search runs. [Architecture](docs/ARCHITECTURE.md) shows which inputs produce each artifact. [Examples](examples) include exact rational calculations.

### What do the counts mean?

The [three public source snapshots](data/corpus.json) contain 6,499 paths representing 5,014 distinct Git blobs, including 1,046 Lean file contents and 141 PDF contents. The 873 findings and 321 bounds include prior results, corrections and unresolved assertions. The [broader inventory](Portfolio.md) covers 89 public non-forks sampled before this repository was created, 127 archive records, 120 mathematics dossiers and 2,006 Mega-Atlas entries. The collections overlap. None of these counts measures original theorems.

### Why does a finite maximum leave the problem open?

Here rₖ(N) means the largest subset of N consecutive integers containing no arithmetic progression of length k with positive step. The [interval question](Literature.md) asks for an explicit function asymptotic to that maximum as N grows. A line problem in a finite field, a cutoff on allowed steps and a single exact interval value each have different quantifiers. The [case studies](Case-studies.md) explain the available implications.


## Scope of the formal result

The following six lines are the complete saved axiom reports for the three [included Lean files](formal/README.md), in the order Witness70, Chart5 and Pencil54. The files cover the example, coordinate change and specified implications about plane counts. The reduction and final exhaustive exclusion still require human and computational review.

~~~text
'FivePointWitness.lower_bound' depends on axioms: [propext, Quot.sound]
'FivePointChart.right_iff_line' depends on axioms: [propext, Quot.sound]
'Pencil54.excludeEight' depends on axioms: [propext, Quot.sound]
'Pencil54.largePlane' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pencil54.fromFlags' depends on axioms: [propext, Classical.choice, Quot.sound]
'Pencil54.fourCases' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

## Limitations

This is a dated sample of public research. It does not measure a world ranking, a percentage solved or a time lead. The 21 selected replays do not verify every theorem in the archive. Both upper searches share a geometric reduction. An earlier release ran the portable checks on [Ubuntu 24.04 and Windows Server 2025](https://github.com/0thernes/erdos-142-state-of-the-frontier/actions/runs/48981922137). The reader interface is in English. The browser checks use Chromium at two widths. Native mobile browsers, Safari, Firefox and a full macOS build remain untested in this edition. [Limitations](LIMITATIONS.md), [errata](ERRATA.md) and the [scholarly review](docs/SCHOLARLY_REVIEW.md) describe the evidence still needed.

## Working with the project

[Changes](CHANGELOG.md) · [Versions](https://github.com/0thernes/erdos-142-state-of-the-frontier/releases) · [Activity](https://github.com/0thernes/erdos-142-state-of-the-frontier/activity) · [Review issues](https://github.com/0thernes/erdos-142-state-of-the-frontier/milestone/2) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md) · [Privacy](docs/privacy.md) · [Threats and checks](docs/threat-model.md)

The [14 supplemental inputs](data/inputs.json) informed the lab, historical corrections and review process. The [90 repository checks](data/checklist.csv) and [43 research questions](data/release-review.json) record what was demonstrated and what remains pending. A check on a file is distinct from an expert endorsement.

## Credit, corrections and preservation

Research program directed by [Alexander Stephen Donahue](https://orcid.org/0009-0006-8168-9648) with the 0thernes collaboration. OpenAI Codex assisted the comparison, writing, programming and verification. This is an **unrefereed, dated research review**. The individual papers and [attribution notes](THIRD_PARTY_NOTICES.md) identify the prior authors and contributors. No claim of worldwide priority is made.

Use [CITATION.cff](CITATION.cff) for the edition and cite the original work for mathematical results. Offsite archival preservation: Software Heritage snapshot `swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92` (Save Code Now request `2763761`, `accepted`/`succeeded`/`full`; companion SWHIDs recorded in [Audit.md](Audit.md)). To suggest a correction, [open an issue](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues) with the edition, item ID, exact claim, counterexample or earlier source and the effect on the conclusion. Keep private material out of public issues. The tagged edition is a frozen observation. Corrections should have a new version and [change record](CHANGELOG.md). Original work is licensed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE), [third-party terms](THIRD_PARTY_NOTICES.md) and [reporting guidance](SECURITY.md).

## Four-atlas current evidence

See the [maintained Triple Crown Atlas](atlas-suite/README.md), synchronized from the [four-atlas public evidence hub](https://0thernes.github.io/erdos-142-atlas/atlas-suite/). Historical editions are retained; current numerical status and proof scope are distinguished.
