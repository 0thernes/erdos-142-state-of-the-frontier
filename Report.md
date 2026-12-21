# The state of Erdős 142

**15 December 2026 · Comparative research audit · Edition 1.4.0**

Research program directed by [Alexander Stephen Donahue](https://orcid.org/0009-0006-8168-9648), Independent Researcher, Spokane, Washington, with the 0thernes collaboration. This comparative edition was prepared with OpenAI Codex. Source papers retain their own authorship and credit. It is an unrefereed assessment of existing work.

## Abstract

For fixed k ≥ 3, what is the largest subset of N consecutive integers without a k-term arithmetic progression? The goal is an explicit formula with vanishing relative error. This review compares construction coefficients in common units, separates finite and asymptotic statements, and traces the results to pinned evidence. The strongest finite comparison would close the line-free maximum in affine three-space over five elements at 70. The interval results quantify uniform growth but leave the power in the three-term deficit unresolved.

This edition checks both directions for **all 226 bounded-step entries** (compressing to 59 constant-density plateaus), including 47 previously missing upper checks added in Edition 1.1.0. Its separate Lean replay covers the geometric witness (refactored to a reflected `Bool` checker in `formal/Witness70.lean`), the right-progression change of coordinates and the arithmetic reduction. The exclusion still depends on executable search. The critical reading chapter tests 23 allegations against the historical paper. These evidence upgrades do not add 47 new mathematical discoveries.

## The shortest defensible verdict

**The strongest case for a lead is an exact finite maximum of 70. The strongest evidence of progress on the actual interval sequence is the combination of uniform growth and a persistent adjacent gap. The largest remaining distance is the one Erdős asked about.** Neither side of the asymptotic estimate meets the other, even at the level of the known powers for triples.

A 70-point example was already known for the affine three-space over five elements. Earlier work bounded the maximum by 73, then a recent manuscript reported 72. The project's exclusion of 71 would settle this particular problem. Both overlapping searches finished without a candidate. A separate planar enumeration recovers the weight minima and a fixed-point count checks the numbers of pair orbits. This is a substantive improvement over the comparison sources, subject to the mathematical reduction and outside review. It answers a finite incidence question. The same number in a Heisenberg group follows by an explicit change of coordinates, so it earns one entry in this assessment.

The 21 research tasks in the December 8 plan all produced evidence. This assessment finds **three milestones met, one proposed value refuted, nine partial results, two conditional comparisons, two draft arguments and four open targets**. This counts the original objectives once each. It gives no extra votes to multiple implementations of the same theorem. Several important results fall outside those 21 boxes.

## Which claims would I put in front of a referee?

| Priority for review | Result | Why it matters | Remaining scrutiny |
|---|---|---|---|
| 1 | [70 in AG(3,5)](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/h5_five/README.md) | A known lower example meets a new proposed upper exclusion. Two units tighter than the closest external upper bound located. | Check normalization of planes, symmetry classes and exhaustive coverage. |
| 2 | [Mixed prime thresholds](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds/README.md) | The project directly addresses a published 2018 conjecture. A uniform formula carries more information than a list of small primes. | Audit the large-prime argument separately from the finite search. |
| 3 | [Strict capacity for reducible sets](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/strict_cube/README.md) | Answers a question stated explicitly in a November preprint for odd primes, in a wider group setting. | Confirm the definition and review the pinned formal proof. |
| 4 | [Uniform growth](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_growth/README.md) and [persistent gap](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/README.md) | Statements about actual interval maxima, with all-length quantifiers. | Improve the triple bound, identify the adjacent index, and independently reproduce the combined formalization. |
| 5 | [Five-term construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/README.md) | A transparent coefficient improvement at a fixed power with a checked finite inequality. | Check optimization, compare any fuller Hunter treatment and verify the concentration gain. |
| 6 | [Saturation powers](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/saturation_powers/README.md) | Explicit exponents beyond 1/2 for a natural companion question. | Determine what earlier projection machinery already implies and compare constants. |

The order reflects clarity of the question, external comparison and feasibility of replication. It is an editorial judgment. The hierarchy and two-state projects have substantial upside if the remaining analytic arguments withstand review.

## How big is the numerical change?

| Comparison | Earlier endpoint | Project endpoint | Read this change as |
|---|---:|---:|---|
| Five-term coefficient, base two | 6 | 5.419596929 | 9.67% smaller than O’Bryant’s displayed value. P11 to the new value saves 1.773%. |
| Triple coefficient vs listed Kawane | 2.5856858564 | 2.50536707966 | About 3.11% smaller, across different construction families. |
| Triple coefficient vs closest same-witness expression | 2.50536716690 | 2.50536707966 | About 0.00000348% smaller. Most of the larger gain predates this correction. |
| Ternary cap growth vs Linge | 2.2296496059 | 2.22965686417 | About 0.000326% larger under the stated filling assumptions. |
| Area upper bound for reducible torus sets | 2/5 | 163/441 | Down by 67/2205, about 7.60% relative. A different metric from the integer construction. |
| Round-three interval relaxation | Width 848/2177 − 8/21 | Width 9704/9981675 | About 89% narrower than the roadmap bracket. Intermediate improvements predate this sprint. |

An exponent coefficient sets the penalty inside a bound. Saving 9.67% of that coefficient need not add 9.67% to a finite example. At fixed k a new constant can multiply the leading construction term by an unbounded factor and leave the power unchanged. The next chapter states the normalizations and the conditions on the external comparisons.

## Where the field is ahead

On upper bounds for actual integer intervals, the comparison still runs through the Kelley–Meka and Bloom–Sisask results, the Raghavan manuscript for triples, and the distinct statements in OpenAI’s longer-progression work. P9 audits a proof and extracts a proposed explicit coefficient. It does not raise the sixth-root power. No audited result fixes the true power of the triple deficit. For every fixed k ≥ 65 the proposed blanket extension of the sixth-root scale would already conflict with known constructions.

On three-term constructions, outsiders supplied the tower, the two-state geometry and the original numerical witness. The strongest 0thernes contribution to that particular race is quantifying how little room remains at the chosen displacement. [The external issue discussion](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) changes the size of the credit materially. A reader who stops at a public constants table will overstate it.

On counting, there are external proofs and announcements on sets of lengths of logarithmic density one. All-length control remains the harder question. On finite interval maxima, familiar tables go far beyond the project's end-to-end Lean interval range. Reproving their entries increases trust and reusable formal coverage. Numerical priority belongs with the earlier sources.

## What the corpus measures

The three pins capture **6,499 tracked file paths**, including 1,435 Lean paths and 212 PDF paths. Exact Git content identity reduces these to **5,014 distinct blobs, 1,046 distinct Lean contents and 141 distinct PDF contents**. Several drafts can state one theorem. Some files are challenges, reviews or supporting modules. Neither a file count nor a declaration count is a count of breakthroughs.

| Snapshot | Tracked paths | Lean | PDF | Lab directories with a guide |
|---|---:|---:|---:|---:|
| [Atlas · 58561c0](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/README.md) | 5,063 | 1,029 | 138 | 163 |
| [Dossier · 9a79fe5](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/README.md) | 1,392 | 380 | 73 | 73 |
| [Ten Frontiers · 3052834](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/README.md) | 44 | 26 | 1 | 0 |

The project has a second, historical layer. The [Opus dossier](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/research_notes/Erd%C5%91s%20142%20Opus%20research%20dossier/91_subproblems_attack_plans.md) indexes 57 subproblems. Its ledgers have 1,722 claims, 1,767 gaps and 570 conflicts. This edition exposes them separately from the 873 findings and 321 bounds in the current Atlas. Entries include literature, disagreements, corrections and withdrawn material. Adding them would double-count both research and uncertainty.

# Where the interval bounds stand

**Literature and attribution audit · Edition 1.4.0 · 15 December 2026**

Erdős problem 142 · Alexander Stephen Donahue and the 0thernes research collection · AI-assisted comparative analysis

The five-term construction offers a measurable gain over the project’s earlier work. The binary coefficient in a lower bound for the maximum falls from 5.51744584 to 5.41959693 at the same cube-root power. For triples the project encloses the volume of one fixed construction so tightly that the remaining possible change in its coefficient is about three billionths. The proposed gain over the closest external calculation on the same witness is about 87 billionths. **The growth law of the actual maximum remains open.** The comparisons below separate the cost of a construction from the difficulty of proving that every larger set contains a progression.

## What would count as an answer

For fixed k ≥ 3, let rₖ(N) be the largest number of sites one can select from N consecutive integers without selecting a full progression of length k and positive step. Translation makes [1,N] and [0,N) equivalent. The threshold guaranteeing a progression is one greater than this maximum. Erdős asks for an asymptotic formula, first for three terms and then for general k. In modern notation one seeks an independently specified fₖ(N) with rₖ(N)/fₖ(N) → 1. See [Erdős, 1980, pp. 91–92](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4) and [Erdős, 1981, section II.1](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4). Choosing fₖ = rₖ makes the ratio identically one but supplies no information. The domain k ≥ 3 isolates the nontrivial question. For instance r₂(N) = 1 for N ≥ 1.

Write L = log₂ N and Dₖ(N) = log₂(N/rₖ(N)). A construction bounds Dₖ from above. A theorem forcing progression formation bounds it from below. In a construction of the form rₖ(N) ≥ N · 2^(−(C + o(1))L^β), a smaller C helps at fixed β. When converting to N · exp(−(c + o(1))(ln N)^β), use c = C(ln 2)^(1−β). The square-root and cube-root conversions differ.

The precision needed for an equivalent is easy to underestimate. An additive error of 1 in Dₖ changes the predicted cardinality by a factor of 2. An additive error growing as log₂ L changes it by a factor of L, even though this error is negligible beside any fixed positive power of L. A relative equivalent for the cardinality demands additive error o(1) in the deficit. For a fixed proposed loss A(N), the following implications run in one direction. An error o(1) in Dₖ − A gives a ratio tending to one, a bounded error gives two-sided constant factors, and an error o(A) for divergent A preserves the leading coefficient. A mere limit of ln Dₖ / ln ln N can lose that coefficient too. These levels cannot be interchanged.

## Upper bounds on the number of selected sites

| Length | Upper benchmark for rₖ(N)/N | Source and status |
|---|---|---|
| 3 | O((ln N)^(−1−c)) | [Bloom and Sisask, logarithmic barrier](https://arxiv.org/abs/2007.03528) |
| 3 | exp(−c(ln N)^(1/12)), then exp(−c(ln N)^(1/9)) | [Kelley and Meka](https://arxiv.org/abs/2302.05537v6) and [Bloom and Sisask, Theorem 1](https://arxiv.org/abs/2309.02353), respectively |
| 3 | exp(−c(ln N / ln ln N)^(1/6)) | [Raghavan, v3, Theorem 1.4](https://arxiv.org/pdf/2603.27045v3#page=2), preprint. This uses the theorem statement, which is sharper than its abstract. Dossier item 24 details the objection to auxiliary Theorem 4.9 and the proposed repair. |
| 4 | O((ln N)^(−c)) | [Green and Tao](https://arxiv.org/abs/1705.01703), a published benchmark for four terms |
| 5 | O(exp(−(ln ln N)^c)), 0 < c < 1 | [Leng, Sah and Sawhney, dedicated five-term paper](https://arxiv.org/abs/2312.10776v2) |
| Every fixed k ≥ 5 | Oₖ(exp(−(ln ln N)^cₖ)) | [Leng, Sah and Sawhney](https://arxiv.org/abs/2402.17995v2) |
| Every fixed k ≥ 3 | Cₖ exp(−cₖ(ln N)^εₖ), with positive length-dependent constants | [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf), September 2026 manuscript. The quantitative statement requires separate evaluation. |

### Three distinctions behind the upper bounds

**Printed exponent and proposed refinement.** [Bloom and Sisask, page 1](https://arxiv.org/pdf/2309.02353#page=1) prove the exponent 1/9. Their discussion of a more elaborate 5/41 exponent does not give it the same evidentiary status. Raghavan’s v3 abstract writes the loss with (ln ln N)^(−1), whereas Theorem 1.4 gives (ln ln N)^(−1/6). The latter is the benchmark in the table.

**A flaw in an auxiliary statement.** In [Raghavan’s Theorem 4.9](https://arxiv.org/pdf/2603.27045v3#page=19) take the group of order three, A = M = L = {0}, S = {1}, K = η = k = 1 and ε = 1/2. The positive size condition forces X = S. The normalized convolution at zero changes from one to zero under the single shift. The [project’s P9 study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/README.md) proposes using differences as in [Schoen and Sisask, Theorem 5.1](https://arxiv.org/pdf/1408.2568#page=12). Its separate manuscript proposes c = 2^(−22) for N ≥ 16 in the sixth-root bound. The singleton example refutes the printed lemma in that generality. The [same formulation in Raghavan’s dissertation, Theorem 3.4.9](https://escholarship.org/content/qt3f10x5g1/qt3f10x5g1.pdf#page=74), shares this difficulty. The main conclusion and the proposed analytic repair need separate checks.

**Three levels of the OpenAI result.** [OpenAI’s repository](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/README.md) attributes the manuscripts and proof artifacts to an unnamed internal model. At the September paper’s cited revision, the [Lean definition](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L42) and [concluding declarations](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L24-L39) include an upper density C exp(−c(ln ln N)^(1+η)) for each fixed k ≥ 3, all N ≥ 3, and some C,c,η > 0 depending on k. The [selected comparator statement](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) concerns the existence of arbitrarily long progressions in any set with divergent reciprocal sum. The paper's power of ln N is stronger than the library's power of ln ln N. The comparator alone supplies neither rate. The paper does not specify an ε₃ that would beat Raghavan. This review read the statements without rebuilding the upstream library.

The [Zenodo withdrawal record for Kıral](https://zenodo.org/records/24643030) identifies 2 December 2026 as the owner's withdrawal date. Both the landing page and its [metadata endpoint](https://zenodo.org/api/records/24643030) returned HTTP 410 with that information. The [aiXiv entry](https://aixiv.online/abs/2611.03316) can still appear in searches. The loss-free 1/6 claim is excluded here. In the [Atlas register](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv), B002 correctly marks it retracted. The older [frontier essay](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/FRONTIER.md) still discusses verification as pending.

For triples, put G₃ = ln(N/r₃(N)). Accepting Raghavan’s conclusion gives 1/6 ≤ liminf ln G₃ / ln ln N ≤ limsup ln G₃ / ln ln N ≤ 1/2. Using Kelley–Meka alone on the upper-bound side replaces 1/6 by 1/12. The gap is in the power itself. Existence of the limit, a two-sided estimate up to constant factors for the size, and a relative equivalent remain separate challenges. A percentage of the conjecture solved cannot be assigned.

## Three terms and the fixed tower

The [Optimization Constants 4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html) takes C₄c = limsup D₃(N)/√L. The catalogue label 4c refers to the **three-term** problem. Reported construction endpoints are upper bounds or proposed upper bounds for C₄c. The table includes distinct levels of verification. Decimals marked approximately are rounded comparisons, with exact expressions or strict thresholds in the sources. The [12 December catalogue snapshot](https://github.com/teorth/optimizationproblems/blob/b722cb9a4c2be0b59fc336291be9da67b2c5f676/constants/4c.md#L13-L27) ends with Kawane. Stars record the catalogue’s reservations. The separate reviews below specify which claims have been tested elsewhere. On 21 December 2026 the live [4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html) lists later starred candidates, including Tir2026-4c at 2.5053321955, NW2026-4cR3 below 2.50533219533908, and Don2026-4c4 at 2.505331884734. Starred rows are not refereed world records. The [4c v3 integer transfer](https://github.com/0thernes/erdos-142-behrend-4c-record-v3) remains conditional.

| Source | Binary coefficient | What is being compared |
|---|---|---|
| [Behrend](https://pmc.ncbi.nlm.nih.gov/articles/PMC1078964/) | 2√2 ≈ 2.828427125 | Classical sphere construction. Natural coefficient 2√(2 ln 2) ≈ 2.354820045 |
| [Elkin](https://arxiv.org/abs/0801.4310) and [Green and Wolf](https://arxiv.org/abs/0810.0732) | 2√2 | Improve the power of L in the prefactor from −1/4 to +1/4 while retaining the leading coefficient. |
| [Zach Hunter, Theorem 1](https://arxiv.org/pdf/2401.16106v3#page=1) | 2√log₂(32/9) ≈ 2.705605292 | Earlier manuscript. Remark 1.1 already points to the 7/24 block used in the joint work. |
| [Elsholtz, Hunter, Proske and Sauermann](https://arxiv.org/abs/2406.12290) | 2√log₂(24/7) ≈ 2.666539014 | Two-dimensional blocks. This joint manuscript supersedes the separate early papers. |
| [555tery's earlier geometric theorem](https://github.com/555tery/quandle-orbit-series/blob/b5741cbf519bfdd39a075be5c543ffe9eed05ffa/lean/QuandleResearch/Proofs/Erdos142/Geometry.lean#L1754) | ≈ 2.665302779 | Starred in the catalogue. Area 73/250. The Lean statement covers every natural-log coefficient strictly above 2√ln(250/73). |
| [Matt Van Horn](https://github.com/mvanhorn/beat-alphaevolve/blob/dbb6979f2f8b2b7424c89ee51ee9296e32f93aa3/c4c_behrend_optimal/BehrendOptimal.lean#L1824) | ≈ 2.650989344 | Starred in the catalogue. Optimized two-band family. The linked Lean statement gives eventual bounds for every coefficient above its exact threshold. |
| [Elsholtz and Roth](https://arxiv.org/abs/2611.40206) | < 2.65675 and < 2.60685 | Two-dimensional example and tower limit, respectively, in the November 2026 preprint |
| [Alexander LaVerdi](https://github.com/alexanderlvdi/baku-verified-results/blob/c46e51b3626e2715a30a9e473239b3e1e921883b/17-behrend-apex-notch-25857/PROOF_COMPLETE.md) and [Reid Ryo Kawane, v4](https://doi.org/10.5281/zenodo.25081227) | 2.5857265253 and 2.5856858564 | Both starred in the catalogue. A separate AI review conditionally verified Kawane’s bound. It checked parts of LaVerdi’s argument. |
| [0thernes six-stage affine calculation](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c) | < 2.585685086003 | Different family from the two-state construction, conditional on realization and transfer |
| [Dylan Strijker](https://github.com/dhrstrijker/roth-cone-tower-diamond/tree/3eafa7520bcba2c56e42603ef81edb311c1f1283) | 2.50735 and 2.50725 | The first is the reported Lean threshold for triples. The second uses a companion certificate shared with the four-term construction. |
| [Deldor14](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md) | ≈ 2.505367577845 | Recalculated from the tabulated lower rate 0.580509532383, subject to transfer. The printed theorem rounds more conservatively. |
| [Danil Pokulevskii, 555tery](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367) | ≈ 2.505367190516408 | Refined displacement and deterministic witness with rate 0.58050963 |
| [Deldor14’s authorized AI assistant on that witness](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) | ≈ 2.505367166896817 | Reported C < 2.505367167 after lowering the allowance from 20 to 18. The extra digits here evaluate B at the reported rate 679229575/1170057365. |
| [Donahue and collaborators, volume enclosure](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope) | ≈ 2.505367079655070 | Same displacement, corrected witness functions and an upper comparison covering every depth. The integer conclusion remains subject to the written analysis. |

### Dates, credit and checks behind the comparisons

**Chronology.** [Strijker’s manuscript](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L35-L39) dates from 2 December, and [Pokulevskii’s deterministic witness](https://github.com/555tery/quandle-orbit-series/commit/091d255a21a654eb91e83e3b72af43c7ea3cafca) appeared on 10 December. Both precede [Kawane’s v4 deposit](https://zenodo.org/records/25081227) dated 11 December. The catalogue therefore omits comparable work that was already public. Its final row is a poor measure of the closest competition.

**Kawane’s external review.** On 11 December [Erdős Problem a Day](https://www.erdosproblemaday.com/submission/rcdd3p) reported a conditional verification by one Claude Opus 5.5 reviewer. The [verification bundle](https://github.com/pw/erdosproblemaday-verification/blob/ba9aa1b21145a4e5c78d0dfbe7ecb99dd4d51818/142/kawane-v4-depth-four-tower/README.md) records replay of the 24,000-cell certificate, rejection of altered inputs and a separate numerical approximation. The certified lower rate is 0.56030279. The separate estimate 0.5603029590 helps explain why comparing only the published decimals overstates the change in geometry. It supplies no certified upper bound.

The review checked LaVerdi’s reducibility theorem N2 and part of the potential argument NP2. Cases 1–4 of NP2, its volume-loss limit and the Elsholtz–Roth measure argument still require checking. The reviewer read Lean statements without building the files and did not rerun LaVerdi’s own certificate. The submission records AI assistance with optimization, Lean and typesetting, and attributes execution of the checks to Kawane. The reviewer reports no human review.

**Who contributed.** In [their acknowledgments](https://arxiv.org/pdf/2611.40206v1#page=30), Elsholtz and Roth credit Claude Fable 5, Fable 5.2 and Opus 5.5 with construction search, proof work and verification programs, and ChatGPT with editing and further ideas. [Strijker](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L478-L480) describes AI work in research, drafting and formalization. [Pokulevskii](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586043826) discloses extensive AI assistance. His [11 December Palomar port](https://github.com/555tery/palomar-formalization/blob/8ec30758cead60a42d72e5df17a99152e5d128c9/README.md) links a [successful mechanical check](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/48825081218) of the 73/250 construction. That check concerns only the older coefficient near 2.665303.

**Deldor14’s three precisions.** At per-coordinate volume rate λ the binary coefficient is B(λ) = √(8 log₂(1/λ)). The earlier displacement note above tabulates 0.580509532383. Its rational logarithm test uses a slightly reduced rate, 0.580509532000, giving B ≈ 2.505367579364. The theorem prints the natural coefficient 2.08585534, equivalent to approximately 2.505367590361 in binary. These differences come from conservative rounding. The later allowance of 18 concerns Pokulevskii’s changed displacement. The [reply reporting that refinement](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) identifies the writer as Deldor14’s AI assistant posting with approval.

The earlier collection’s otherwise unexplained natural-log bound below 2.15549 refers to [Paper 15’s three-species calculation](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c/README.md). At λ = 0.559472 the binary expression is about 2.58899542635 and the natural expression about 2.15548008047. The [transfer audit](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/BEHREND_TRANSFER_STATEMENT_FIDELITY.md) identifies the additional hypotheses. The apparent jump from 2.15549 to 2.50537 comes from mixing units and constructions.

The affine comparison illustrates when a claim of improvement is stronger than a comparison of decimals. The [six-stage study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c/README.md) reports a lower rate of 0.5603029834 for its schedule and an upper rate of 0.560302961 for Kawane's specific five cuts. Those opposite bounds separate the two recursions by at least 0.0000000224. Comparing only the project five-stage lower certificate of 0.5603029833 with its six-stage lower certificate leaves their actual ordering undetermined. The later [five-stage upper witness](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth5/COMPARISON.md) gives 0.560302983399, so the six-stage rate is higher by at least 10⁻¹². The separation concerns those fixed cuts. Other choices remain possible. For the newer affine calculation, the formal transfer works from a positive-volume torus block with a suitable bounded measurable potential. Producing the required blocks from the numerical recursions, with the claimed loss under thinning, remains part of the written argument.

The project presents several checks on the same underlying object. The [symmetric comparison](https://github.com/0thernes/erdos-142-frontier-dossier/tree/f6ebefd506990d4609cb132e982e07fbc30498af/lab/two_state_audit), [one-sided interpolation](https://github.com/0thernes/erdos-142-frontier-dossier/tree/c77eb95f1116bd04d7af00825ad428daea97a708/lab/one_sided), [blockwise bounds](https://github.com/0thernes/erdos-142-atlas/tree/24afb98f3206b024753fc018ef7c3d942b089547/lab/two_sided_tower) and [constant shift](https://github.com/0thernes/erdos-142-atlas/blob/1a2aa3e7d4b928eff0d1d847d4de7de9c08740e2/lab/behrend_issue6_exact/SHIFT.md) document progress on the verification and precision of the operator estimate. They share construction ancestry. The Atlas rows POK61 and TSD4C describe the same external 0.58050963 input.

### Which comparison measures the project contribution

A larger rate λ means a smaller loss B(λ). The [AI-assisted volume paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Envelope.tex) encloses the supremum of V_d(0)^(1/d) over all positive depths between 0.58050965794 and 0.58050965873. The volume interval has width 7.9 × 10⁻¹⁰. The lower endpoint corresponds to 2.08585491481 in the natural-log convention.

| Comparison against B(0.58050965794) | Difference between the displayed expressions | Relative decrease |
|---|---|---|
| Elsholtz and Roth's printed threshold | 0.10148292034 | 3.89293% |
| Kawane's catalogue threshold | 0.08031877674 | 3.10629% |
| Pokulevskii's stated rate | 0.00000011086134 | 0.000004425% |
| Deldor14's improved rate on that witness | 0.00000008724175 | 0.000003482% |

The first two differences include substantial contributions from other researchers and compare printed thresholds. The last two isolate the scale of the numerical refinement. In the same model the full range of B across the reported volume bracket has width about 0.000000003135. Even a perfect calculation of this fixed volume could buy at most that much more through B. Changing the displacement, geometry or transfer could change the comparison.

The [Lean source](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Certificate.lean) checks integer data, coverage and induction given the stated operator hypotheses. The paper separately supplies integration estimates, interpolation control, the geometric argument, height construction and passage to integers. Independent scrutiny should start at those interfaces. The upper volume endpoint applies only to this fixed construction. It places no corresponding upper bound on r₃(N). The lower endpoint of the volume bracket gives the proposed upper threshold C₄c < 2.50536707966. The upper endpoint places a floor on B for this specific model. Even a positive lower bound on C₄c would require a new argument about arbitrary triple-free sets along a sequence of lengths.

## Four terms and the change of question

Every four-term progression contains a triple. Thus r₄(N) ≥ r₃(N), and a valid triple construction gives the same lower bound for four terms, with the same conditions attached. Counting this inheritance as a second improvement would exaggerate the contribution. [Strijker’s direct four-term argument](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L136-L154) supplies a separate benchmark. Its rate 0.580036 yields a threshold below 2.50725, and the same operator certificate applies to triples. The sharper claim uses the paper and exact arithmetic outside the reported Lean proof.

A four-term-specific obstruction in [P11](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/paper.tex) concerns one choice of digit bands and scalar score. It does not prevent stronger four-term constructions. A small diagnostic in P11 makes the failure visible. In radix seven the modular progression (5,0,2,4) maps on doubling modulo seven to (3,0,4,1), which lacks a constant ordinary difference. This tests the lift itself.

The [five-block study](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/five_blocks) instead compares two interval lengths. It gives rₖ(2n) ≥ 3rₖ(n)/2 for every k ≥ 4 and n ≥ 1. Equality at k = 4, n = 2 proves sharpness of this uniform factor over the indicated range. A finite case of equality says nothing about whether the ratio tends to 2. The study leaves a proposed 5/4 factor for triples open.

## Five through sixteen terms

For s = ⌈log₂ k⌉, [O'Bryant's refinement of Rankin](https://arxiv.org/abs/0811.3057v3) gives the coefficient s · 2^((s−1)/2) at power β = 1/s, with an additional factor L^(1/(2s)) and a multiplicative constant in the lower bound. This supplies an explicit numerical baseline and explains why the repeated powers are built into this family. In [§5.2](https://arxiv.org/pdf/2401.16106v3#page=11), Hunter announces a fractional saving by an absolute η > 0 for every k ≥ 3, giving no numerical value for η there. His reference [9] (*Z. Hunter, Improved lower bounds for Szemerédi's theorem, (in preparation)*) targets "all sufficiently large k". A primary-source check on 15 December 2026 verified that `arXiv:2406.12290` contains no k = 5 / Rankin / O'Bryant refinement and that across all 48 indexed works of Zach Hunter in OpenAlex (`A5005298363`) and arXiv through December 2026, reference [9] has not yet appeared publicly. The table below measures differences from O’Bryant’s displayed formula; it cannot rule out unpublished manuscripts or non-indexed notes.

### Why the five-term calculation is substantive

The [earlier digit construction](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase) retains density 7/12 in an outer alphabet and requires every allowed progression to lift coordinate by coordinate. The [constant-weight construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/FiveTerms.tex) retains 3/5. Two exceptional wrap patterns have the same positive label cost. Choose words with a fixed number of digits in the high band. Test the entire low prefix at each height, then subtract consecutive prefixes. The weight constraint eliminates both exceptional patterns even though a carry could spoil a test on a single higher digit. The price is polynomial in the number of digits. The gain from a denser alphabet is exponential in that dimension.

The precise [Lean declaration Five.five_bound](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/Bound.lean) is a finite inequality. With a positive odd integer u, q = 15u, integers m ≥ 2 and d,t ≥ 0, and q^d ≤ N, it gives

**(9u)^d ⌈m/4⌉^t ≤ (d+1)(tm²+1)(dq²+m^t+1) r₅(N).**

The manuscript optimizes the digit dimensions to obtain a lower bound proportional to N L^(−2/3) · 2^(−C L^(1/3)). A separate Chebyshev argument narrows the outer weight and inner energy ranges, improving the prefactor to L^(−1/3). Here C = 6(log₂(5/3))^(1/3) ≈ 5.41959692926. The natural-log coefficient is C(ln 2)^(2/3) ≈ 4.244735454. The earlier C = 6(log₂(12/7))^(1/3) ≈ 5.51744583787 drops by 0.09784890861, or **1.77345%**. Against 6 the reduction is **9.67338%**. The asymptotic optimization and concentration reasoning are outside the finite Lean theorem. [Donahue’s acknowledgments](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/FiveTerms.tex#L377-L381) credit Codex agents with assistance in the search, reasoning, formalization, checks and writing.

### Comparison at the same power

The following values were recalculated from the rational densities in [P11's table and iteration](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/paper.tex). Only the k = 5 row uses the newer constant-weight construction. The two densities govern linear and quadratic lifting. For k ≥ 9 within this table the next density is 1/16. Entries are rounded to six decimal places, so the formulas control any strict comparison.

| k | β | Linear density | Quadratic density | O'Bryant C | Project C | Reduction |
|---|---|---|---|---|---|---|
| 5 | 1/3 | 3/5 | 1/4 | 6 | 5.419597 | 9.67% |
| 6 | 1/3 | 3/5 | 1/4 | 6 | 5.419597 | 9.67% |
| 7 | 1/3 | 9/14 | 1/4 | 6 | 5.163713 | 13.94% |
| 8 | 1/3 | 31/48 | 13/48 | 6 | 5.044652 | 15.92% |
| 9 | 1/4 | 2/3 | 13/48 | 11.313708 | 9.748321 | 13.84% |
| 10 | 1/4 | 107/160 | 13/48 | 11.313708 | 9.729513 | 14.00% |
| 11 | 1/4 | 163/240 | 13/48 | 11.313708 | 9.634695 | 14.84% |
| 12 | 1/4 | 491/720 | 53/192 | 11.313708 | 9.573959 | 15.38% |
| 13 | 1/4 | 199/288 | 53/192 | 11.313708 | 9.490649 | 16.11% |
| 14 | 1/4 | 1001/1440 | 53/192 | 11.313708 | 9.451822 | 16.46% |
| 15 | 1/4 | 67/96 | 53/192 | 11.313708 | 9.425801 | 16.69% |
| 16 | 1/4 | 57/80 | 19/64 | 11.313708 | 9.153163 | 19.10% |

For reproduction, put a_D = log₂(1/ρ_D) for each used density ρ_D. The P11 formula is C = s · (2^(s−1) · ∏ a_D)^(1/s). The percentage is 100 · (1 − C/C_baseline). The equal k = 5 and k = 6 numbers come from different justifications. The later five-term construction also implies the six-term bound by inclusion. The change to power 1/4 at k = 9 explains why comparing raw C across that boundary is misleading.

The largest listed decrease, 19.10% at k = 16, concerns one **coefficient** in a computer-assisted construction. The k = 6–16 table relies on exact window checks, finite enumeration of active labels and mathematical arguments extending the construction. P11's five-term Lean modules do not check the entire longer-length table. Neither the 19.10% nor the 9.67% measures a percentage increase in the size of a set at a specified N. The constants and lower-order factors in the lower bounds affect finite comparisons.

### Testing the power law on data

P11 fits D ≈ c L^p without an intercept. The exponent in its proposed family is p = 1/⌈log₂ k⌉. The [construction estimates](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/bounds.csv) already incorporate that recursion. The [finite interval sample](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/finite.csv) comes from separate optimization. A fit to one source cannot validate the other.

| Data with k = 3–16 | Training and holdout | Separate c per k | Shared c per step | p = 1, separate c per k |
|---|---|---:|---:|---:|
| 182 construction estimates at L = 2ʲ | j = 8–16 then 17–20 | 1.19% | 2.52% | 483.17% |
| 686 reported finite optima | N = 16–48 then 49–64 | 17.58% | 27.84% | 12.41% |

The percentages are root mean squared relative errors on held-out **deficits**, after ordinary least squares on the training deficits. There are 56 and 224 held-out points, respectively. On small intervals the simple linear exponent fits better. Neither fit distinguishes asymptotic behavior. The windows are short, nearby lengths share constraints, and the construction sample predates the constant-weight update. The review checked every stored mask for size, range and forbidden progressions and recomputed these errors directly from the two input files. Those checks establish feasible sizes. The project reports two solvers on the same encoding and no retained infeasibility traces for this experiment.

## Adjacent lengths and counting

**Adjacent ratios.** Erdős credits Szemerédi with the question about rⱼ(N)/rⱼ₊₁(N) in the [1980 survey](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4). The [Atlas adjacent-window argument](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/adjacent_windows) gets decay for one fixed, unidentified j on a set of upper natural and upper logarithmic densities one. For one fixed j and one constant d > 0 it bounds rⱼ/rⱼ₊₁ by exp(−d Φ(N)) throughout [Y^(1/H),Y] at arbitrarily large Y for every fixed integer H ≥ 2, where Φ is the deficit scale supplied by the corresponding triple estimate. With Kelley–Meka input the range is 3–4096. Bloom–Sisask reduces it to 3–512 and Raghavan to 3–64. These changes reflect the external input. Upper density one leaves room for long exceptional gaps. The conclusion neither identifies j = 3 nor proves the full-sequence limit for a fixed adjacent pair.

**Counting all sets.** In the Cameron–Erdős counting problem let Iₖ(N) count every admissible subset, including the empty set. Subsets of a single maximum give log₂ Iₖ(N) ≥ rₖ(N). [Balogh, Liu and Sharifzadeh](https://arxiv.org/abs/1605.03172) obtained an upper bound of order rₖ on infinitely many lengths. [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) obtain that order at every length, and a leading factor 1 + o(1) on an infinite sequence for k ≥ 5. [Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) report the factor 1 + o(1) for each fixed k ≥ 3 on a set of logarithmic density one.

**An important source update.** [Tianchi Yang's arXiv paper, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) states the counting result explicitly. The detail of its proof is a separate bibliographic question. His [separate twelve-page manuscript, Theorem 1.1](https://github.com/tianchi-yang/tianchi-yang.github.io/blob/ed337de7f734c1159af4c79864a0122cf1dc4fc6/papers/counting-sets-without-arithmetic-progressions.pdf) supplies an argument with relative error Oₖ((ln ln N)²/√ln N) in the exponent on a single set of logarithmic density one common to all fixed k. The companion also gives an all-N comparison involving smaller arguments in Theorem 1.3. This corrects any impression from reading the outline alone that a fuller source is unavailable. Independent verification of that proof remains separate.

**Where the collection adds detail.** The [0thernes coefficient study](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/adjacent_coefficients) examines successive ratios of counts by set size and the location of modes. In the [finite rows](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_shape), all complete triple rows through N = 80 are reported unimodal, even though six of 1,023 neighboring log-concavity tests fail. These failures occur at 58, 59, 63, 64, 65 and 74. Selected larger tails, including 104, are separate evidence. Neither total-count asymptotics nor these finite rows establish universal unimodality. At N = 58 the last three counts are 34,226, 187 and 2. The middle square is 34,969 against a neighboring product of 68,452. A sequence can decrease throughout those final positions while failing the stronger log-concavity test.

## The finite-field comparison belongs on its own scale

For cap sets in the vector space over the three-element field, let Λ be the limiting nth root of the largest cap in dimension n. Here a larger lower endpoint is better. [Lu](https://arxiv.org/abs/2611.30110) reports Λ > 2.22920646813. The [4a catalogue](https://teorth.github.io/optimizationproblems/constants/4a.html) lists starred refinements by LaVerdi and Linge to 2.2296357841 and 2.2296496059, respectively. The [0thernes 32-step package](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32) reports a candidate Λ > 2.22965686417 conditional on Lu's alphabet and grouped filling. This is **0.00000725827**, or about **0.00032553%**, above Linge's displayed lower endpoint. On 21 December 2026 the same live catalogue lists later starred candidates, including Don2026-4a-v2 at 2.2304314751 and Tir2026-4a-v2 at \(> 2.2304323250\). Starred rows are not refereed world records. The last unasterisked independently replayed row at that check is Qian’s 2.229671139787.

The 32-step synchronization and spectral comparisons use [Linge's gadget](https://github.com/Jacklinge12/capset-capacity-bound/tree/9e6632aea4ba76622e99885651350e9079aebe4c/certs). The candidate uses its own five rounds of strict spectral comparisons starting from the elementary base 2. The first round targets 2.229315. Its dependence on Lu concerns the mathematical construction and filling argument. The new calculation starts from its own seed. The two numerical verifiers and the Lean synchronization and spectral statements still leave that transfer to written mathematics. A separate [complete-cap construction](https://arxiv.org/abs/2601.16917) reports 124,928 points in dimension 15, equivalent to a base of about 2.18664 from powers of that example. Completeness refers to the inability to add a further site. It gives no guarantee of maximum size.

The [Ellenberg–Gijswijt upper-bound method](https://arxiv.org/abs/1605.09223) gives an upper base around 2.756 in the catalogue. Neither the new candidate nor a lower bound for a relaxation such as a moment program supplies an interval asymptotic. The finite field, an integer interval and a relaxed optimization problem have different feasible sets.

## Verification record for this comparison

- The original question was checked against Erdős’s surveys. The [12 December registry snapshot, entry 142](https://github.com/teorth/erdosproblems/blob/aa28384f2d466afbbd8b615f5d867517958f97e2/data/problems.yaml#L2622-L2639) lists the problem as open and dates that status to 31 August 2025. A [formal question](https://github.com/google-deepmind/formal-conjectures/blob/26633558c2ae9571bcfbe754c0ec0f0d2f21cb22/FormalConjectures/ErdosProblems/142.lean) exists. The registry date predates the 2026 manuscripts, whose scope was assessed separately.
- At [Atlas revision 58561c07](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e), Python 3.12.10 replayed [windows.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/windows.py), [controls.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/controls.py), [optimal.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/optimal.py) and [check_five.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/check_five.py) with bytecode writing disabled. All four completed successfully.
- The first replay returned the reported linear densities through 16 and grid optima 1/2 and 7/12 over 7,200 windows each at lengths four and five. The second reproduced active-label peaks 2, 4 and 6, and the 36-point example at radius 5 and shift 6. The continuous two-interval calculation returned the same two optima after 132 and 489 branches including the roots. Its restrictions matter because the constant-weight scheme changes the test. The fourth program found eight feasible cases among 512, six ordinary lifts and two positive costs. Its finite tests counted 3,960 and 501 constant-weight progressions in the two sample spaces.
- Separate 52-digit decimal arithmetic recalculated B at the reported rational endpoints, the coefficient table and the percentage changes. Those numerical checks take the mathematical inputs as given. The program replays use the authors' implementations. This chapter does not claim an independent proof of the geometric estimates, the asymptotic constructions, any entire external Lean project, or a global priority search. The companion scholarly review gives the input identifiers, corrections to the older source list, a direct check of the fits and questions for an independent referee.
- On 15 December 2026, external reference audit `F-HOL-08` ran `lake env lean CheckAxiomsFF.lean` directly on `YaelDillies/apap@b401f6e` (Lean `v4.37.0-rc1`) and confirmed verbatim `'ff' depends on axioms: [propext, Classical.choice, Quot.sound]` (zero `sorryAx` inherited into `APAP/FiniteField.lean` from the 14 `sorry`s in `APAP/Prereqs/DummyPositivity.lean`, while `APAP/Integer.lean` remains `:= sorry`).

# What changed in the mathematics

## What doubles, and what stays fixed

Let rₖ(N) be the maximum size of a subset of [0,N) avoiding all positive-step k-term arithmetic progressions. Write δₖ(N) = rₖ(N)/N. Two adjacent N-site intervals contain at most 2rₖ(N) selected sites in total. Can one keep nearly all of both optima when progressions crossing the join are forbidden?

Four comparisons in these studies involve a factor of two. They use different variables. For the first, k stays fixed and the interval doubles. For the second, one takes the worst interval at each k and then lets k grow. For the third, the largest forbidden step doubles. For the fourth, an artificial sequence tests what a collection of inequalities could force.

**Actual growth.** At dilation two the older [uniform dilation study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/uniform_doubling/README.md) gave 15/14. The [54-part comparison](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_growth/README.md) raises this to 160/137 ≈ 1.16788 for every positive N and k ≥ 3. In the latter proof, the difficult feature is rounding an interval into pieces while retaining room for a second optimizer. This audit rebuilt IntervalGrowth.lean and repeated the small-interval enumeration. Both constructions answer the strict-gain question in SP-34. The proposed 5/4 for triples in [Atlas issue 7](https://github.com/0thernes/erdos-142-atlas/issues/7) asks for more.

The [five-block study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/five_blocks/README.md) gives 2rₖ(2N) ≥ 3rₖ(N) for all k ≥ 4. Equality occurs at k = 4, N = 2. The proof packs the second set into the last ⌈N/2⌉ sites. A crossing step is at least N − ⌈N/2⌉ + 1. The third and fourth terms would both have to lie in the short block, where that separation is impossible. Triples lack the necessary fourth term. The same study gives a positive gain for every fixed dilation larger than 55/34 and all k ≥ 3. At m ≥ 809N/500 the gain is at least rₖ(m)/11,296,768. The [five-thirds paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/five_thirds/README.md) gives a larger explicit gain over a longer stretch, with 132rₖ(m) ≥ 133rₖ(N) when 3m ≥ 5N. Lower.lean and the six-length test both passed in this audit.

**What would improve the triple result?** The actual triple lower guarantee 160/137 and the proposed 5/4 are separated by 45/548 ≈ 0.08212 in the ratio. A profile in the [mesh obstruction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/mesh_barrier/README.md) satisfies the tested gluing and cyclic inequalities with ratio only 6/5. Its cyclic digit condition includes nonzero steps of order two. A proof using just those inequalities cannot force 5/4. This explains a plausible failure mode before any larger numerical search. It gives no example of an extremal triple-free interval realizing 6/5.

**Growing progression length.** Fix C > 1. The [density-variation study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_limits/README.md) reports that k times the supremum of δₖ(N)/δₖ(X) − 1 over all positive integers N,X with X ≤ CN tends to 1 as k increases. The companion doubling statement gives infimum 2 − 2/k + o(1/k) for rₖ(2N)/rₖ(N) over N ≥ 1. The source reports formal limits using a prime-interval result. The earlier [Taranchuk digit inequality, Corollary 2.1](https://arxiv.org/pdf/1711.04183#page=4) gives rₚ(pn) ≥ (p−1)rₚ(n) at prime p. The project has to control arbitrary length pairs, including the last incomplete block.

**Distribution inside the interval.** Partition into at most H nonempty arithmetic progressions. Give cell i its uniform mass uᵢ and its fraction vᵢ of a maximizing set. The [prime-window study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_windows/README.md) controls both total variation and Pearson divergence Σ(vᵢ − uᵢ)²/uᵢ. The worst of each across all lengths, maximizers and allowed partitions is asymptotic to 1/k for 2 ≤ H = o(k). Both vanish when ln H = o(k ln k). The finite estimates are formalized. The limiting argument here uses the prime number theorem on paper. The example N = k with one omitted point isolated as a cell gives 1/k and 1/(k−1), respectively.

**Doubling the step cutoff.** Write βₖ(D) for the limiting density when only steps 1 through D are forbidden. The [exceptional-cutoff study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exceptional_cutoffs/README.md) obtains infimum 2/3 for β₃(2D)/β₃(D) over positive integers D. A larger cutoff adds constraints, so this ratio can decrease below one even while the interval maximum increases. Its convergence to one remains a different question.

The [diagonal analysis](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/seats/astra-diagonal-limits.md) identifies a direct check on the earlier “joint fixed point” language. With k fixed, letting N tend to infinity gives density zero by Szemerédi. With N fixed and k > N the density is one. Reversing those limits changes the answer. This rules out exchanging the two operations on raw density. It leaves open more precise comparisons at fixed k.

## The price of cutting an interval

A simple example explains the strength of the split results. Each five-site half can accommodate four points without a triple. Together the two halves only accommodate five. Optimizing them separately overstates the total by 60%. Meanwhile r₃(8) = 4 and r₃(16) = 8. A lossless doubling step can coexist with a large intermediate cut error.

Fix k ≥ 3 and put F(j) = rₖ(2ʲ). For each integer j ≥ 0, let Lⱼ be the maximum of (rₖ(x) + rₖ(y))/rₖ(x+y) − 1 over nonnegative cuts with 2ʲ ≤ x + y ≤ 2^(j+1). The shells include both endpoints. Across H shells starting at a, define Δ = ln(2ᴴ F(a)/F(a+H)). This is the logarithm of the density ratio between the two endpoints of the block.

| Source | Bound for the sum of the H losses |
|---|---|
| [Earlier split estimate](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dyadic_splits/README.md) | Between Δ and 8 + 14Δ |
| [Three-part revision](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/three_part_splits/README.md) | Between Δ and 9/5 + 7Δ, and Lⱼ ≤ 4/5 separately |
| [Necessary additive term](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/three_part_splits/README.md) | At least 3/5, even with coefficient 14, from the ten-site example |

The improvement halves the coefficient multiplying the density drop and cuts the stated additive allowance by 77.5%. Each block estimate controls averages. It allows an infinite thin sequence of exceptional shells. The companion [oscillation theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dyadic_regularity/README.md) controls the largest density ratio change within each shell by a sum at most 16 + 48Δ. That statistic differs from the cut loss.

The [near-extremizer stability theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/Equivalence.lean) replaces the density question by a distribution test. Take B = 2ᵇ, at least B/(B+1) of the optimum, and a union P of at most 2ʰ disjoint progressions. Measure the positive part of the fraction of A in P minus the fraction of interval sites in P, less the shortfall 1 − |A|/rₖ(N). At each fixed pair b,h ≥ 0, vanishing worst excess on successive shells is equivalent to slow variation of δₖ under bounded dilations. The reverse implication needs only prefixes. The finite control N = 5, k = 4, A = {0,1,2,4} gives excess 3/20 on {0,2,4}, despite no dyadic loss from 4 to 8. A proof must remember nearby scales.

## One index for a whole tail

The logical advance in [SP-35](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/README.md) is the order of the quantifiers. There exists a **single fixed** j between 3 and 4096 such that rⱼ₊₁(N) − rⱼ(N) tends to infinity as N tends to infinity. The index does not switch with N. No named j follows from that assertion. An unbounded additive difference can coexist with a ratio tending to one.

The [persistence argument](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/adjacent_persistence/README.md) turns a sufficiently large disparity at a witness length L into a lower bound at every N ≥ 2L. A terminal piece can cost at most its own extremal number. In particular, rⱼ₊₁(N) − rⱼ(N) ≥ rⱼ₊₁(L) − 2rⱼ(L) whenever N ≥ 2L−1. For any prescribed unbounded set of witness lengths, the paper selects one j and arbitrarily late L in that set giving the lower bound ⌊r₄₀₉₇(L)/2⁴⁰⁹⁵⌋ for every N ≥ 2L. Changing the set of witness lengths may change the selected j. The size of that denominator explains why the assertion is structurally useful even when it gives little finite numerical information.

The proof uses two different rates. A Kelley–Meka input forces a deficit of power 1/12 for triples. A Rankin construction gives an upper bound of power 1/13 for the deficit at 4097. The [final declarations](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/Complete.lean) remove the two analytic premises used in the earlier conditional package. The [proof record](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/verification.txt) credits the imported three-term development. Its upstream [Lean source](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos140.lean) and compatibility changes are material dependencies. This report inspected that chain without repeating the full Mathlib build.

A complementary [joint-profile analysis](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/power_profiles/README.md) gives one j in 3–4096 that works for every nonnegative w(t) = o(t). Put s(n) = ln ln n. For a set of centers n of upper double-logarithmic density at least 7/26611, the ratio rⱼ(v)/rⱼ₊₁(v) is at most exp(−(ln v)^(1/13)) at every integer v ≥ 3 with |s(v) − s(n)| ≤ w(s(n)). The center set may depend on w. This is a limsup weighted by 1/(N log N). It can capture a different set of lengths and a different index from the longer power windows. A shorter range through 64 depends on the stronger preprint input. A full limit for a named adjacent pair remains outside these results.

## One infinite set against many finite optimizers

Write the tracking ratio of A at N as |A ∩ [0,N)|/rₖ(N). For triples, [prefix profiles](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prefix_profiles/README.md) distinguish two goals. After any fixed legal prefix and for any countable family of unbounded sets of lengths chosen in advance, one continuation has every number in [0,1] as a subsequential limit along each member of that family. A different construction attains at least one quarter of the optimum at every positive length, with liminf exactly one quarter. Its guarantee is a lower bound on the best possible liminf.

A separate [conditional consequence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/persistent_gap/README.md) gives liminf at least one half if the 3-to-4 additive gap stays bounded along a subsequence. The existential SP-35 theorem does not decide that premise for j = 3.

For longer progressions the [complete dyadic blocks](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/short_blocks/README.md) result at the latest pin adds a matching lower-limit statement under a prescribed pattern of gaps. It is newer than the prose in the 0.26.0 export. The criterion is 2(n + 2) ≤ (k − 1)(n − 2), with k ≥ 5 and n ≥ 3.

| Minimum k | Chosen n | Guaranteed fraction at every length |
|---:|---:|---:|
| 5 | 6 | 1/3 |
| 6 | 5 | 2/5 |
| 7 | 4 | 1/2 |
| 11 | 3 | 2/3 |

Take the first four sites and, for each w = 1,2,4,…, place an optimizer of length 4w starting at 2nw. Leave the rest empty. The constructed set’s liminf is exactly 2/n. For each positive integer t there are arbitrarily large common endpoints at which **every** competitor respecting those gaps has ratio at most 2/n + 1/(tn). That uniformity is stronger than a separate bad sequence for each competitor. It is weaker than an unrestricted optimum. At Mⱼ = 2n · 2ʲ, convergence of this construction’s ratio to 2/n is equivalent to rₖ(2Lⱼ)/rₖ(Lⱼ) → 2 for Lⱼ = 4 · 2ʲ. Both convergence statements remain open here.

A different [prime-based construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/uniform_prefix/README.md) for k ≥ 6 uses one set for all primes 5 ≤ p < k. Its all-length loss is at most 4/(p−1) + 8/(p−1)². At k = 102 and p = 101 the guarantee is **95.92% at every length**. There is also an exact finite obstruction at k = 9. The maximum at 17 is 16, yet retaining all 16 allows only 22 at 26, where a fresh start permits 23. These statements concern consistency between prefixes. They do not evaluate the unknown maximum itself at large lengths.

## Two questions explicitly left by Elsholtz and Roth

**Strictness in finite dimension over an odd prime field.** [Remark 7.4](https://arxiv.org/pdf/2611.40206v1#page=26) asks whether a reducible set can attain the asymptotic capacity at a finite dimension. The earlier [Hametner–Tyrrell result](https://arxiv.org/abs/2606.12194) concerns progression-free inputs. Reducibility allows a progression provided every nonempty subset has a point that can be removed because it is no midpoint of two distinct members. For example, {0,1,2} modulo five contains a progression, yet its endpoints are removable.

In the [strict cube study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/strict_cube/README.md), H is a nontrivial finite abelian group with injective doubling. For an integer d ≥ 1, a reducible subset of Hᵈ of size m gives a reducible set of size m³ + 1 in dimension 3d. Taking powers and extracting a layer overcomes the linear loss and yields a genuine progression-free set beating m³ⁿ in dimension 3dn for some n. Consequently m^(1/d) is strictly smaller than the capacity sup r₃(Hⁿ)^(1/n) over n ≥ 1. The study also supplies an obstruction over the three-element field to replacing the universal dimension multiplier three by two in the enlargement step. The [recorded kernel rechecks](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/strict_cube/verification.txt) include the real supremum comparison. The source records a kernel replay with the usual three Lean axioms. This comparison reads that transcript. The proposed extension from progression-free inputs to reducible inputs is a precise claim suitable for outside review.

**Unthinned potentials.** [Remark 6.7](https://arxiv.org/pdf/2611.40206v1#page=25) records an unresolved pointwise-potential question. The [four-site study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/remark67/README.md) reports an obstruction on both exact domains Rβ and T ∪ M∗. The pointwise inequality requires f(x) + f(z) − 2f(y) ≥ ‖x−z‖² whenever x+z−2y is an integer vector, including x = z. The norm uses representatives in the unit cube. The obstruction allows even unbounded real-valued f. For 1/4 ≤ γ ≤ 1/2, the related first-floor estimate for a nonnegative potential bounded by M puts the infimum of removed area between 1/[2048(6M + 1)] and 1/[8(M − 5/4)] for M ≥ 9/4. The main gain is the order 1/M. Uniform control as depth grows is a separate question. The recorded proof used Lean Web 4.37.0-rc2 without a captured Mathlib revision. That is an important replication weakness.

## Three geometric quantities that must stay separate

**Torus area.** Let M(m,2) be the largest reducible subset size of the square grid modulo m. [The three-fibre paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/torus7/README.md) gives M(7,2) = 19 and proposes M(21,2) ≤ 163. The first exclusion uses a compiled LRAT certificate check, adding the Lean compiler to the trusted base. For the second, each fibre contains at most 19 points. A full fibre leaves four pairs with total at most 36 each, giving 19 + 4 × 36. With no full fibre, the upper count is 162. Two C++ searches exclude sizes 18,19,19 on a line using the same affine reduction. Lean checks the quotient argument subject to the finite hypotheses.

The passage to measurable sets averages translates of the finite grid, as in [Elsholtz and Roth, Proposition 7.5](https://arxiv.org/pdf/2611.40206v1#page=26). The proposed area ceiling 163/441 improves 2/5 by 67/2205. The averaging step and the exhaustive searches remain outside the formal proof. Both profiles attaining 163 would require a line of sizes 19,18,18, leaving a specific test for further work.

**Affine volume.** In the [affine recurrence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/affine_ceiling/README.md) with legal changing cuts and a fixed finite seed family, the mass is at most a seed-dependent constant times (1151/2000)ⁿ. The [signed-data comparison](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_signed_radius/README.md) gives exponential sensitivity rate 1/2 and a sharp weight 5/4 in the specified weight family. For unit signed input the worst effect after n ≥ 1 cuts lies between 2^(−n) and (7/2)2^(−n). This describes sensitivity to the initial data. A [separate calculation](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth_limit/README.md) bounds the gap between the depth-K and all-depth optima for its clipped score by (125/84)(25/28)^K. Lean checks the scalar implication, while the paper connects its hypotheses to that model.

**Two-state volume.** The [displacement construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/README.md) permits different successor states. Its per-coordinate bracket starts above 0.5805, so reading the affine ceiling 0.5755 as universal would create an artificial contradiction. This edition compiled the certificate table. Its conclusions have explicit operator hypotheses. The 4,227,201-node integration and the integer transfer are additional parts of the argument. The upper edge limits improvement of that chosen construction, and supplies no upper bound on r₃.

## When an optimization bound can and cannot help

A relaxation replaces actual 0–1 sets with a larger set of consistent moments. A feasible relaxation solution is useful evidence of what the algorithm fails to rule out. It need not correspond to a selectable set. In particular, a linear lower bound on a fixed level of the hierarchy can establish a strong limitation of that proof method even when the actual maximum is sublinear. The linear Sherali–Adams hierarchy and the positive semidefinite Lasserre hierarchy impose different conditions even when their level numbers match.

* **Which relaxation?** For triples on N sites, a [formal order-two construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/Lasserre2LinearBarrier10.lean) gives at least N/10 with nonnegative moments. The [computer-assisted interval study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_l2_13/README.md) gives at least 384N/2687 even with edge localizers and an upper bound below 0.27624251 for the limiting ordinary density. The latter need not hold at finite N. At N = 17 the same study gives the exact ordinary optimum 8.
* **Which orders?** The [critical-diagonal source](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/LasserreCriticalDiagonalAllR.lean) treats (r+1)-uniform hypergraphs with its stated codegree controls. At order three this refers to edges of size four. The [Fourier draft](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/lasserre_fourier/README.md) seeks a lower bound N exp(−O(r log(2r))) at every fixed order r. It covers triple edges at order three with a proposed coefficient about 2.54 × 10^(−109), independent of N. Formal checks of parts leave the operator comparison in the paper. The AP instance, moment normalization and absence of a cardinality equation must follow the source.
* **Exact size matters.** The [size-transfer theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exact_cardinality/README.md) starts from normalized signed weights on allowed sets, integers r ≥ 1 and m ≥ 2r, positivity on squares through order 2r and E[(X−m−2r)g²] ≥ 0 for deg g < 2r, with X the cardinality. It produces order-r moments with exact size equations. A constraint on expected size alone would allow variance. The general asymptotic equivalence uses a further block argument in prose.
* **The localizing convention matters.** The [edge transfer](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_transfer/README.md) gives sharp row degree t + ⌈k/2⌉ on long enough intervals for testing a degree-t polynomial against the edge slack. [A companion functional](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_moments/README.md) isolates positivity through the preceding degree. Doubling a row degree to get the degree of a square before comparison avoids a factor-of-two error.
* **The permitted steps matter.** For triples, the [budget theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa2_step_budget/README.md) shows that a single set S of positive steps with at most b(N) members up through N can attain limiting mean singleton occupancy 6/13 precisely if b(N) tends to infinity. The model is pure linear round two, with sites 0 through N inclusive and all translates of each chosen step. Even choosing up to m steps separately at each cutoff leaves a positive uniform penalty. The existential direction does not make every sparse selection successful. We recompiled the theorem and checked the finite examples.
* **The boundary matters.** In [round three for triples](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa3-angle14/README.md) the interval lower value 952/2475 exceeds 8/21 by 64/17325. This rules out 8/21 as the interval limit while leaving the small cyclic cases intact. The two programs repeat 1,920,784 lifted rows using different arithmetic. Their common symbolic reduction needs mathematical review. The upper endpoint 7776/20165 comes from a 35-row dual and a transfer argument, leaving width 9704/9981675 ≈ 0.00097218 (an 88.66% narrowing against the December 8 roadmap bracket [8/21, 848/2177] of width 0.00857449, and a 50.87% narrowing against the project's immediately preceding Atlas bracket [53/138, 188/487] of width 133/67206 ≈ 0.00197899).

An example of caution with older proofs is the claim that three blocks of length 19 always absorb the excess on the remainder. At remainder five the legal set {1,2,4,5} already gives excess 4 − 5/2 = 3/2. The quoted three-block saving is only 1.1051124. The [later certificate proof](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SA2FullCerts.lean) treats lengths through 26 directly and uses a different covering argument. The conclusion about crossing below half at 17 survives the failure of that earlier proof.

## Counting versus finding the largest set

If an interval has an independent set of size r it has at least 2ʳ independent subsets. The sharp counting question asks if the excess in the base-two logarithm is o(r) at every large length. There are three instructive finite checks.

For {0,1,2,3,6}, the [overlap correction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_e1/README.md) takes 24.5 down to exactly 23 independent subsets by multiplying by 46/49. For triples on v vertices, let m be the number of edges, τ the minimum number of vertices meeting all edges, and I the count of independent subsets. A different [deletion-distance estimate](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_distance/README.md) gives I ≤ 2ᵛ(7/8)^τ (47789/50000)ᵗ, where t counts the fewest vertex deletions needed to leave disjoint edges. The corresponding [avoidance lower bound](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_stability/README.md) gives I ≥ 2ᵛ(7/8)^m (50/49)ᵗ. The difference between m and τ is essential.

In an [eight-point exchange](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_exchange/README.md) start with {1,2,3,4,6,7,8,10} and replace 10 with 9. The triple count falls from nine to eight and the number of free subsets from 125 to 124. Both maxima remain five. The number of largest sets falls from seven to four. Translated copies can amplify the top-coefficient ratio while still leaving the original all-interval question open.

The [degree-cap manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_transfer/README.md) improves the proposed cost exponent from −1/k + ε to −1/(k−1) + ε for approximating the log count by a bounded-degree induced host. The comparison controls the loss in log₂ count by a constant depending on k, ε times rₖ(N) D^(−1/(k−1)+ε) for degree cap D. The authors credit Yang’s Proposition 5.3 for the qualitative reduction. Their random-host analysis tests a different conjecture about transference. A random subset, an optimizing induced host and the full deterministic interval have different quantifiers.

## What a proposed formula must survive

The [rounded ramp sequence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle28/README.md) has a stable square-root leading loss and a whole interval of subsequential limits [2^(−1/100),1] for U(2n)/(2U(n)). It uses a ceiling, as does page 19 of the supplied older paper. Replacing it with a floor would break subadditivity at 2 + 2. The actual construction maintains monotonicity, increments of zero or one, subadditivity and a product inequality with a fixed loss. The model therefore rules out a style of argument. No evidence identifies it with the actual interval extremum.

A more discriminating [two-power criterion](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/order_criterion/README.md) fixes d ≥ 0 and B, and writes f(n) = ln(n/rₖ(n)) + d ln ln n − B. At p = 2 and 3 compare f(n^(p²)) with f(nᵖ)²/f(n). The approximation rₖ(n) ∼ n(ln n)^d exp(−C(ln n)^t − B) for some C,t > 0 holds exactly when both differences vanish, f(n) → +∞, and for some fixed c > 1 the inequality f(n²) ≥ c f(n) holds at arbitrarily large n. Equivalently, replace the two pointwise error limits by limits of their signed arithmetic means. For triples a published lower bound on the deficit supplies growth, leaving two unproved signed means for this family. This is narrower than the full space of possible equivalents. It tells a referee exactly which limiting errors remain unaccounted for.

A candidate equivalent has to predict the size at every sufficiently large length with relative error tending to zero. These case studies identify specific obstacles. Exceptional shells can survive an average estimate, a local optimum can obstruct a larger one, and two functions with the same leading loss can behave differently on doubling. Each obstacle calls for information about actual interval extremizers.

# Finite frontiers and what actually moved

**Comparative audit · Edition 1.4.0 · 15 December 2026 · AI-assisted, unrefereed**

The strongest direct comparison in this audit is a problem on **125 points**. In three-dimensional affine space over the field with five elements, the project reports a maximum line-free set of **70**. The published interval was 70–73. A December preprint had lowered the ceiling to 72. The new upper argument would eliminate the remaining two possibilities. The numerical witness of size 70 was already known. A separate prime-length result addresses a published conjecture, and a separate family of bounded-step problems admits an unusually broad numerical comparison. These results have different definitions and require different proofs.

## Seventy points in affine space

An affine line in AG(3,5) consists of the five points a + td as t runs over the field and d is nonzero. A set that omits at least one point of every line has a complement meeting every line. Such a complement is called a blocker. There are 125 points, 31 possible directions and 25 lines per direction, for **775 distinct lines**.

| Evidence | Largest line-free set | Smallest blocker |
|---|---:|---:|
| Elsholtz, Führer, Füredi, Kovács, Pach, Simon and Velich, [published paper](https://link.springer.com/article/10.1007/s10998-024-00617-x) and [Figure 4](https://arxiv.org/pdf/2310.03382v2#page=15) | 70–73 | 52–55 |
| Gemini Carbon directed by Justin Bronder, [7 December preprint](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd) | 70–72 | 53–55 |
| Donahue, with Codex assistance, [11 December paper and computation](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five) | 70 | 55 |

**Where the advance lies.** A 71-point line-free set would yield a blocker of size 54. A smaller blocker could be enlarged to 54. Exclusion of this single size therefore proves the upper bound, with the previously published witness supplying equality. Relative to the two sources, the upper endpoint falls by three and two points respectively. Calling this a gain in the construction would misattribute the result. The project explicitly builds on the December preprint's line–plane counting idea. The [independent tracking page](https://aiproofwatch.com/problems/line-free-sets-in-three-dimensional-space-over-five-elements) still listed 72 in the search for this audit. A targeted search using both blocking and line-free terminology did not locate an external exact 70. Independent discovery, scholarly priority and peer review remain unverified.

### What can a reader verify now?

| Question | What was checked | What the check establishes |
|---|---|---|
| Can the 70 points be used? | Direct test of all 775 lines | The published example works |
| Why must a large plane exist? | Incidence, exhaustive plane counts and class weights | A putative size-54 blocker has one of four section profiles |
| Could normalization have discarded many cases? | Independent translation classes and two Burnside counts | The predicted case totals agree with the search logs |
| Could one more point fit? | Both project programs rerun, two types of controls | Neither search found a surviving completion |
| Is the exclusion formally certified? | The completion searches still depend on executable code | An independent proof trace remains desirable |

### An independent check of the reduction

For a hypothetical 54-point blocker, let s be its intersection size with a given plane, and hᵢ the number of lines of that plane meeting it in i points. The study weights the plane by the sum over i = 1,…,5 of cᵢ hᵢ (6s − 54 − 5i), where c = (6, 9, 7, 0, −7). Each line belongs to six planes. Those planes count every point outside the line once and each point on it six times. The sum of the six plane sizes is therefore 54 + 5i. Summing the weights across all 155 planes gives **exactly zero**. The check constructs all 155 planes from their normals and recovers each line by intersecting the six planes common to two distinct points. It verifies all 96,875 point multiplicities across the 775 families of six planes.

The accompanying checker took a separate route to the plane bounds. It generated the 30 lines of the plane from point pairs and scanned all 33,554,432 binary masks, skipping sizes above 15. No blocker had fewer than nine points. At size 15 a line meeting the blocker once would give a pencil of six planes whose sizes sum to at least 15 + 5·9 = 60, exceeding 54 + 5 = 59. This rules out such a line in the hypothetical configuration. The computation bypasses the finer parity estimates in the paper and gives these same minima.

| Plane size | All planar blockers | Retained | Minimum weight |
|---:|---:|---:|---:|
| 9 | 28,375 | 28,375 | −1,650 |
| 10 | 252,600 | 252,600 | −705 |
| 11 | 961,500 | 961,500 | 261 |
| 12 | 2,103,000 | 2,103,000 | 1,233 |
| 13 | 3,089,000 | 3,089,000 | 2,121 |
| 14 | 3,340,500 | 3,340,500 | 2,835 |
| 15 | 2,809,700 | 96,600 | 3,770 |

The five planes of a parallel class partition the space. The smallest total weight for sizes summing to 54 and individually at most 15 is **+5**, attained at (9,10,10,10,15). The 31 classes would contribute at least +155 in total, contradicting zero. Some plane therefore has at least 16 points. At least nine points lie in each parallel plane, so only four sorted profiles survive.

| Section sizes | Primary triples tested | Surviving candidates |
|---|---:|---:|
| 9, 9, 9, 9, 18 | 78,286,625 | 0 |
| 9, 9, 9, 10, 17 | 78,286,625 | 0 |
| 9, 9, 9, 11, 16 | 78,286,625 | 0 |
| 9, 9, 10, 10, 16 | 1,393,846,800 | 0 |

**Why the last number is large.** An affine map can translate the first two parallel sections independently while applying the same linear coordinate change to both. This leaves 2,759 ordered pairs of nine-point sections. The third section still runs over all candidates of its size. Two placements are needed for the last profile, giving 2 × 2,759 × 252,600 = 1,393,846,800. For every triple, join points in the two remaining planes if their line misses the first three sections. Every neighbor of a hole in one plane must be occupied in the other. If the union of those neighbors exceeds the available occupancy budget, that branch is impossible.

**A second count without the search programs.** Translate each nine-point blocker until it contains zero, enumerate all eight other positions, and identify translates. The 28,375 blockers fall into 1,135 classes. No nonzero translation fixes a set of nine points, since a translation orbit has length five. The same invertible linear map acts on both classes of a pair. For each of the 480 maps g, let F(g) count fixed classes. Burnside’s lemma gives the ordered-pair count by averaging F(g)². With interchange of the sections allowed, the extra fixed-pair count for g is F(g²), since the second class is determined by the first.

| Symmetry | Fixed-pair sum | Divisor | Orbits |
|---|---:|---:|---:|
| Ordered | 1,324,320 | 480 | 2,759 |
| With interchange | 1,324,320 + 43,680 | 960 | 1,425 |

These counts reproduce the five case totals of each search. They test the enumeration sizes. Equal sizes alone cannot prove that the chosen representatives cover each orbit exactly once.

The full primary replay returned **1,628,706,675 triples and zero candidates**. A planted example retained two leaves encoding the same completion. The second implementation uses a different normalization and relaxes the last two planes' internal conditions. The second replay also finished, with **1,291,738,275 triples and zero relaxed hits**. Its coverage overlaps the primary run. The second program agreed with brute force on 128 controls, including 63 feasible and 65 infeasible cases. The [search programs and original logs](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five) expose what the result depends on. Both algorithms use the same mathematical reduction. Machine-checked components cover the lower witness, the group transformation and specified arithmetic implications. An end-to-end formal proof or independently checkable refutation trace for the completion search would materially strengthen the case.

### Why 42 and 70 are both plausible

The mapping (x,y,z) ↦ (x,y,z − 3xy) modulo five carries the order-125 Heisenberg group's right progressions to affine progressions. The new audit checked bijectivity and all 15,500 ordered nonconstant progressions. The 70-point witness has 35, 40, 225, 220 and 255 lines containing respectively zero through four points, and no full line. Its 255 four-point lines disqualify it from the [separate four-term problem](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/heisenberg_h5). There the reported maximum is 42. This audit checked the 42-point example against every line, finding maximum occupancy three. It did not rerun the 43-point exclusion. The affine and group formulations transfer through a bijection. Counting them as two independent discoveries would double-count one result.

## An exact prime threshold attached to an explicit conjecture

Maran, Reddy, Sharma and Tripathi's [2018 paper, Table 1](https://web.iitd.ac.in/~atripath/publications/mixed_van_der_Waerden.pdf#page=3) put a mixed van der Waerden number between m + 3 and m + 5 for m = p(p − 1). Their [Conjecture 4.2 on page 900](https://web.iitd.ac.in/~atripath/publications/mixed_van_der_Waerden.pdf#page=16) selects the lower endpoint for every prime p > 3. The [new project paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds/Grid.pdf) gives a computer-assisted argument for precisely that statement.

**Claim under review.** For p > 3 prime, w₂(p; p + 2) = p(p − 1) + 3. Equivalently the two maxima rₚ(m + 2) and rₚ(m + 3) both equal (p − 1)². In the coloring definition one color must avoid a p-term progression and each of the other p + 1 colors can occur only once. The exceptional positions must hit every p-term progression. Thus the transition occurs when p + 1 hits no longer suffice. Sim, Tan and Wong's [2021 work](https://doi.org/10.4134/BKMS.b200718) addresses r ≤ k, outside this specific choice r = k + 2. The paper credits [Korsky's square-scale argument](https://arxiv.org/abs/2606.01780v2) for related use of consecutive singly occupied blocks.

| Prime p | Claimed threshold | Progressions in the threshold test | SAT replay | Project search nodes |
|---:|---:|---:|---|---:|
| 5 | 23 | 55 | Infeasible | 854 |
| 7 | 45 | 147 | Infeasible | 4,906 |
| 11 | 113 | 583 | Infeasible | 47,029 |
| 13 | 159 | 975 | Infeasible | 119,232 |
| 17 | 275 | 2,227 | Infeasible | 497,442 |
| 19 | 345 | 3,135 | Infeasible | 907,844 |
| 23 | 509 | 5,635 | Infeasible | 2,474,409 |
| 29 | 815 | 11,455 | Outside SAT panel | 8,327,553 |

For the lower side take every point congruent to 1 modulo p and also the point 2, through length m + 2. A step below p visits every residue, and a step equal to p can only start at 1 or 2. The independent arithmetic checker tested this construction against 24,088 progressions for the seven primes and an overlapping p = 29 check. The seven upper verdicts came from rerunning the [project's second SAT encoding](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds/SecondCheck.py). The solver produced no proof traces in this replay.

A separate run of the [project’s finite search](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds) excluded a cover of size p + 1 in all eight rows. This search assigns at least one hit per full block of p sites. It distributes the two remaining hits among those blocks and a three-site tail, using all p(p + 1)/2 patterns. The p = 29 result overlaps the argument for large primes.

For p = 5 and 7 the audit used a third method. Choose any progression still uncovered. Every feasible cover contains one of its points, so branch on each. Stop a branch if a collection of disjoint uncovered progressions exceeds the hit budget. At the claimed thresholds this took 7,336 and 204,471 visits, respectively. The same algorithm found a cover one site earlier in both cases. At p = 5 a full subset census also found exactly 24, 112 and 619 maximum sets on 21, 22 and 23 sites. All have size 16.

For p ≥ 29 the argument uses p − 1 disjoint blocks of length p. A budget of p + 1 hits leaves at most two extra hits. A long run of singly occupied blocks forces a common offset. The first missing point in that residue class would require at most three distances whose divisors covered a long initial interval. A least common multiple bound rules this out. The audit recomputed 365 small arithmetic cases and found precisely the two cases needing the extra argument, p = 29 with jumps 4 and 6. There, the pairwise coprime numbers 5, 7, 8, 9, 11, 13 cannot fit across the three allowed distances. The first distance is below 29 and so takes at most one. Each other distance is below 174 and takes at most two since 5·7·8 = 280. That leaves capacity for five of six.

**What remains to assess.** The [eleven Lean modules and scope notes](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds) separate the formalized components from the written global argument. The SAT tests and arithmetic loop are meaningful opportunities to falsify the claim. They cannot certify the full rigidity argument. The formula concerns lengths growing roughly as the square root of the interval, while #142 fixes the progression length and lets the interval grow.

## How much larger is the bounded-step table?

Write f(k,D,n) for the maximum number of ones in a length-n word avoiding an occupied k-term progression of step from 1 through D. The limit βₖ(D) of f(k,D,n)/n exists by subadditivity. Here D is held fixed before n goes to infinity. Every fixed D admits a positive periodic construction. For unrestricted steps, rₖ(n)/n tends to zero for fixed k. A larger bounded-step table is a measurable computational advance on a related problem.

The comparison below uses the same eight columns in [Raff and Zeilberger’s 2009 preprint table, page 2, published in 2010](https://arxiv.org/pdf/0907.2831v2#page=2) and the [Atlas register](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv), reconciled with the individual lab results. The [authors' online supplement](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/szemeredi.html) includes a separate collection of periodic constructions. A construction alone supplies a lower bound. The comparison uses printed exact entries and makes no claim that everyone else's work stopped at that table.

| k | Printed last D | Project last D | Added cells | Prefix pass | Additional upper checks |
|---:|---:|---:|---:|---:|---:|
| 3 | 17 | 84 | 67 | 51 | 33 |
| 4 | 8 | 34 | 26 | 21 | 13 |
| 5 | 5 | 24 | 19 | 24 | 0 |
| 6 | 5 | 11 | 6 | 11 | 0 |
| 7 | 5 | 48 | 43 | 47 | 1 |
| 8 | 4 | 10 | 6 | 10 | 0 |
| 9 | 4 | 9 | 5 | 9 | 0 |
| 10 | 4 | 6 | 2 | 6 | 0 |
| Total | 52 | 226 | 174 | 179 | 47 |

**The panel is 4.35 times the size of the printed baseline.** Its 226 pairs compress to 59 consecutive constant runs. The increase of 174 cells would be misleading as a count of new theorems. For example, a single upper bound at D = 9 and a periodic lower construction through D = 48 settle 40 seven-term entries. The six-term column of the printed paper actually includes 22/30 at D = 5, and the seven-term column also reaches 5. Older summaries ending those columns at 4 would inflate the gain. The 2009 table also has columns beyond k = 10, outside both sides of this comparison.

For the narrower historical comparison k = 3 through 6, the printed baseline has 35 entries. Endpoints 84, 34, 24 and 10 give 152 entries, a gain of 117. With the subsequent six-term result at D = 11 this becomes 153 entries, a gain of 118. The distinction resolves an off-by-one discrepancy in earlier summaries.

### What the independent checker found

For each of the 59 runs the audit checked a periodic lower construction at the largest D, including every wraparound start and step. This took **46,829 start–step tests**. Repeated residues count because the forbidden progression lives on the integers. All 52 printed values agreed after reducing fractions. The original 52 prefix searches used 549,576,548 visits and supplied matching upper bounds for 179 cells. Edition 1.1.0 supplies the remaining **47 upper checks**, bringing computational coverage to **226 of 226**. Six more ranges use an independent reader of project certificates. The seventh uses a new computation from scratch.

**How an upper test reaches every length.** For slope p/q the code gives a word of length n and weight m the score qm − pn. Removing a nonpositive prefix preserves legality and weakly increases the score. A shortest counterexample to a proposed score ceiling must therefore have strictly positive score at every nonempty prefix. Future admissibility depends on only the last (k − 1)D bits. On reaching the same suffix with less or equal score, the search can rely on a previously explored higher score. Equality of suffixes is checked bit for bit. An unresolved depth or node limit makes the run fail. Each completed run emits its largest score and an actual word reaching it.

**How the additional 47 checks work.** In a positive-prefix word it suffices to consider gaps between occupied positions. A current score s permits a next gap g only if p(g − 1) < s. The new score is s + q − pg. A larger score at the same state permits all the same continuations. A file of checkpoint states and score ceilings can therefore bound every continuation. The reader checks the initial block from the first one, every stored state through another block, and every intermediate score. Each block endpoint must occur in the file with a score allowance at least as high as the incoming score. Induction covers arbitrarily many blocks. Trailing zeros can only lower the score.

| k | D range | Density p/q | Sharp C in q f ≤ pn + C | Sites / length attaining C | Upper check |
|---:|---:|---:|---:|---:|---|
| 3 | 52–64 | 14/65 | 466 | 16 / 41 | [D = 52](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff52-64) |
| 3 | 65–68 | 14/69 | 530 | 16 / 41 | [D = 65](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/neon4-dossier/tsotchke-bridge/results) |
| 3 | 69–84 | 1/5 | 39 | 16 / 41 | [D = 69](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/neon4-dossier/tsotchke-bridge/results) |
| 4 | 22 | 16/39 | 236 | 20 / 34 | [D = 22](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff22-future) |
| 4 | 23–26 | 11/27 | 166 | 20 / 34 | [All four files](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff23-26) |
| 4 | 27–34 | 2/5 | 32 | 20 / 34 | [D = 27](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff27-34) |
| 7 | 8 | 31/42 | 241 | 36 / 41 | [Independent state search for CP20B3](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/v023_frontier_chain) |

The nine certificate files contain 1,617,219 checkpoint rows. This audit visited 16,297,928,166 nodes, including repeats, with 2,256,738 successful endpoint lookups. Three of the files supply redundant checks at D = 24, 25 and 26. Since f decreases weakly with D, the check at 23 already gives the needed upper bound through 26. Each displayed finite witness reaches its stated ceiling and remains legal through the last D in its row. Note on scope: in the companion Atlas (`v0.27.0`), `lab/cutoff22-future/ReplayBlocks.lean` and `lab/cutoff27-34/ReplayBlocks27.lean` are explicitly documented as **executable verifiers (`partial def`)** rather than kernel-proved theorems, while the pure-kernel `AG(3,5)/H_5` affine-realization lemmas (`lab/h5_five/AffineRealization.lean`) and reflected-`Bool` `Witness70.lean` are verified strictly in Lean's kernel.

For seven terms and step at most eight, the oldest relevant position lies 48 places behind a prospective endpoint. For a given step, any past site separated from the present by a missing site along its progression cannot participate in a new forbidden progression of that step. Retain a past site if some step still needs it. The independent program reached 11,645,908 states. A separate scan of all 14,672,373 permitted outgoing transitions confirmed that no successor required a larger allowance. The word consisting of five copies of 1111110 followed by 111111 has score 42·36 − 31·41 = 241.

### Exact comparisons at doubled cutoffs

For each D through 42 the table supplies both β₃(D) and β₃(2D). The last 17 ratios are therefore exact. The recorded divisions use rational arithmetic.

| D | β₃(2D)/β₃(D) | D | β₃(2D)/β₃(D) |
|---|---:|---|---:|
| 26 | 189/260 | 33–34 | 259/345 |
| 27 | 49/65 | 35–36 | 37/50 |
| 28 | 203/260 | 37–38 | 39/50 |
| 29–32 | 259/325 | 39–42 | 13/15 |

The climb from 37/50 to 13/15 occurs entirely within the upper plateau β₃(70–84) = 1/5. The denominator β₃(D) falls. No uniform claim about large D follows.

### Where the exact coverage ends

At **k = 6, D = 11**, the audit recovered the sharp inequality 89 f(6,11,n) ≤ 58n + 464 in 97,431,846 visits. A length-81 word with 58 occupied sites attains the offset 464, and a repeating length-89 word with 58 occupied sites proves the matching density. The [Dossier study](https://github.com/0thernes/erdos-142-frontier-dossier/tree/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/dflow17) also argues uniqueness up to translation and eventual periodicity of the maximum. The new check proves the density and offset only. The surviving word fails at step 12, where the project has a strictly smaller upper bound of 154/237.

| Remaining bounded-step target | Best bracket in the pinned study | Width | First period beyond the search |
|---|---|---:|---:|
| k = 3, D = 85–90 | 17/91 to 5/26 | 1/182 | 106 |
| k = 4, D = 35–54 | 21/55 to 5/13 | 2/715 | 74 |
| k = 5, D = 25–26 | 5/9 to 11/19 | 4/171 | 56 |

These period cutoffs come from the [three- and four-term search](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k34) and [five-term search](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k5). Excluding an improvement through period 105 still leaves every larger period. The bracket widths quantify the unknown density, with no estimate of the time or effort needed to determine it.

## The unrestricted interval benchmark

The four OEIS numerical tables retrieved for this audit end at [r₃(211) = 43](https://oeis.org/A003002/b003002.txt), [r₄(142) = 58](https://oeis.org/A003003/b003003.txt), [r₅(115) = 67](https://oeis.org/A003004/b003004.txt) and [r₆(147) = 95](https://oeis.org/A003005/b003005.txt). These are tabulation endpoints. I found no certified extension past them in the pinned project sources for these lengths. The archived hashes support checking for later revisions.

**Construction credit.** [Fausto A. C. Cariboni’s 2018 list](https://oeis.org/A003002/a003002.txt) already gives 43 sites on 209 positions. Any longer interval can contain this example. The later campaign supplies a particular witness and investigates an upper exclusion.

**At 212 the gap is one point.** Mehmet Ergezer's [paper](https://arxiv.org/abs/2606.04016) and [later campaign archive](https://zenodo.org/records/21413746) support 43 ≤ r₃(212) ≤ 44. The later archive reports certificates for all 20 of the earlier difficult subproblems, yet also records 26 unresolved cases in another residual set and lacks a fully certified cover. Repeating only the original paper's two remaining hard cases would give a stale account. The [project witness replay](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/witness211) credits Ergezer. The fresh check tested 11,025 progressions of length three in the 211-site interval and all 12,341 triples of his 43 sites. The coordinates span 3 through 211, so translation also fits them into 209 sites. The upper bound 44 follows from the tabulated value at 211 by deleting one endpoint.

**At 365 the exclusion is local.** The 64-site seed consists of 1 plus all six-digit ternary numbers using digits 0 and 1. The audit verified the seed and recomputed histogram totals from the [seven-deletion census](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/szekeres365-neighborhood). The archived search covered 704,494,193 deletion choices. Of these 560,940 left enough individually eligible outsiders for a complete 65-site candidate. All 4,893,284 combinations tested failed. Thus any solution can share at most 56 points with this seed. A fresh run of the project’s deletion program reproduced all 50 histogram bins. An independent check through four deletions reversed the search. For each outsider, list all seed pairs forming a triple with it. A deletion set permits that outsider exactly when it hits every listed pair. This recovered the distribution for 679,121 deletion sets and independently rejected all 136 complete candidates at those depths. The later [Attack 18 study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/attack18/README.md) reports exclusion through twelve deletions, hence overlap at most 51. Budgets 11 and 12 rely on one C++ implementation. This audit did not repeat that search. Existence elsewhere remains open.

**A convention worth fixing.** In zero-based notation, the three-digit seed is {0, 1, 3, 4, 9, 10, 12, 13}. Each of 14 through 26 would complete a triple. The next addable point is 27, since twice the current maximum is only 26. In one-based notation the blocked interval becomes 15 through 27 and the next point becomes 28.

**A maximal set can be small.** Saturation asks for the smallest set to which no point can be added while preserving avoidance. The checker verified all 65 triple witnesses and 54 four-term witnesses for avoidance and blocking of every omitted site. These give upper bounds on minimum saturation. Matching lower bounds need exclusions, and the [proof record](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/saturation4_certificates) distinguishes formally checked traces, solver outcomes and search results. For example the reported four-term minimum at 54 is 16. The witness alone says nothing about whether 15 could suffice.

The new check enumerates every subset for k = 3 through 6 on 1 through 20 sites, plus the three five-term cases on 21 through 23 sites. Across 83 tables it tests 23,068,664 subsets. The 80 small maxima match the OEIS extracts, and the 40 small saturation minima for k = 3 and 4 agree with the recorded witnesses. For the remaining 79 this audit checks only avoidance and maximality.

At N = 6 the census finds four maximal triple-free sets, each of size four. This gives s₃(6)²/6 = 8/3. The [Atlas interval saturation proof](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SharpIntervalSaturation.lean) states that this is the unique global maximum of s₃(N)²/N and that 17 s₃(N)² < 36N for N ≥ 8. Its construction, drawing on Csajbók and Nagy, gives s₃(4ⁿ) ≤ 2ⁿ. The construction supplies an upper bound. The small census corroborates the equality case at six. This audit did not independently compile that Lean source.

**The game threshold has different quantifiers.** In the unbiased five-term game with Breaker moving first, the [Atlas threshold and later refinement](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/mb5_boundary) report 32. Older intervals from 31–37 through 31–34 describe intermediate searches. At 31, one winning Breaker opening suffices. At 32, Maker must win against every opening. That calculation was outside the rerun. It concerns alternating choices, whereas the interval maximum lets a single party choose the entire set.

Finally, [Ten Frontiers](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd) compares six declarations drawn from four external papers. Its additional [32-step capacity construction](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32) has separate assumptions and verification scope. In particular, a growth constant for cap sets over the field of three elements cannot be placed on the interval-density or AG(3,5) scales. Treating these contributions separately preserves both the mathematical meaning and the authorship of the results.

## Reproduction record

The finite-check directory contains the original receipt and a separate edition 1.1.0 supplement. The offline command `python -B finite-check/audit.py` recomputes the small censuses, the orbit and incidence counts, arithmetic and witness tests. It rejects eight deliberately damaged inputs. It reads the large-search logs and compares their hashes. To repeat the longer computations, follow the separate build, repository and extra replay commands in the finite-check README. The extra replay tests a valid miniature certificate and 11 corrupted variants. These checks give readers a way to test both the positive results and the verifier’s behavior on failures.

# The wider 0thernes mathematics portfolio

**Edition 1.4.0 · 15 December 2026**

Public repositories of Alexander Stephen Donahue and collaborators. Comparisons, the new crosswalk and computational spot checks were prepared with AI assistance. The public repository sample predates publication of this review. The original catalogues, ledger extracts and reference positions are frozen. An archive verdict is the research team's assessment unless a separate check is described.

## Three different measures of scale

**Two lower bounds beat a published comparison, and two fall short.** For the 29-cycle, a four-coordinate code has 42,050 words, 33 more than the 2003 construction. For the 25-cycle the four-coordinate counts tie, yet a construction in 144 coordinates raises the rate by about 0.102%. This edition checks both gains using integer arithmetic and retains the negative comparisons on the 27- and 31-cycles. In a different field, two searches now agree on every one of 1,115 labeled order-three pentagon solutions. The resulting 198 classes challenge a published count of 202.

| Unit | Count | What was measured |
|---|---:|---|
| Public GitHub repositories | 119 | 30 forks excluded from the authored-project inventory. The 89 remaining partition disjointly into 4 archived predecessors, 55 research/reference projects (grouped below), and 30 nonresearch projects; counts across rows below measure distinct units and are not additive. |
| Frozen research archive | 71 | 42 preprint, 17 build and 12 discovery or reference entries across 64 source repositories. Seven repositories have two archive IDs. |
| Archive ledger | 127 | Result records across 51 archive IDs. A record can contain several assertions. |
| Curated mathematics dossiers | 120 | 38 fields, 2,782 paper entries and 1,200 mathematician entries. Repeated appearances count separately. |
| Multidisciplinary Mega-Atlas | 2,006 | 597 pure mathematics entries and 1,409 in seven other pillars. Several rows ask more than one question. |
| Historical retirement check | 0 of 2,000 | The archive's own comparison against v2.11.0. The denominator belongs to that historical release. |

Sources include the [archive mirror](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/registry/LIVE_ECOSYSTEM_MIRROR.json), [result ledger](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/registry/RESULTS_LEDGER.json), [retirement crosswalk](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/registry/SOLVED_AND_ATLAS_BRIDGE.json), [mathematics dossiers](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/dossier-status.json) and [Mega-Atlas CSV](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/outputs/MegaAtlas_Unsolved_Problems_V2.csv). The accompanying portfolio.json covers all 89 public non-forks in the GitHub sample and all 127 ledger entries. Fork status alone cannot establish authorship. The 25 sources outside the archive mirror include the archive itself, the dedicated Collatz project, four Dales–Żelazko projects, Ten Frontiers and unrelated applications.

The archive's [theory index](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/THEORY.md) names **22** primary mathematics, theoretical computing, quantum or mathematical physics repositories. Those 22 account for 87 of the ledger records. This review separately groups 13 further mathematics and quantum research sources, the three Erdős repositories, four reference collections, nine mixed studies, four verification projects, four historical predecessors and 30 other public projects. These are reading groups for this edition. The counts do not measure independent discoveries. In particular, the two quantum Latin square projects study overlapping spectra and the four archived Pauli repositories feed the unified lab.

## How much survives progressively stricter questions?

The archive reports successful internal rebuilds for all 127 entries. Its statement and literature assessments are more selective. Recomputing the following counts from the underlying JSON brings the qualifications into the same table as the headline numbers.

| Archive label | Records | Match | Narrower | Unaudited | Prior overlap |
|---|---:|---:|---:|---:|---:|
| Response to a literature question | 4 | 2 | 2 | 0 | 1 |
| Proposed new theorem | 38 | 34 | 4 | 0 | 6 |
| Bounded or partial result | 16 | 9 | 4 | 3 | 6 |
| Existing result formalized | 55 | 23 | 32 | 0 | 9 |
| Engineering model | 14 | 0 | 14 | 0 | 0 |
| **Total** | **127** | **68** | **56** | **3** | **22** |

The first three assessment columns partition each row. Prior overlap is an independent attribute. Across all labels, 55 entries say the mathematics was known, 22 report overlap, 43 found no prior result in the search performed and seven record no search. Within the 38 proposed new theorems, **30** have both a statement match and no prior work found. Of those 30, only 12 have an audit commit equal to the sampled repository head. Use those 12 to start a review without reconciling revisions. The other 18 require checking the change history if quoting the later version. Both lists are recorded in portfolio-check/analysis.json. Neither filter certifies priority. The label “response” also includes an erratum and bundled work.

The archive labels 124 records kernel-checked and three certificate-checked. The latter are R8–R10 on restricted Kochen–Specker pools, whose statement reviews are marked unaudited. R10 explicitly lacks third-party proof checking. Inspect [R7–R10](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r7) before comparing ray counts across dimensions, coefficient sets or roots of unity.

**From a citation to a proof.** All 711 Lean references were fetched at the ledger's audited commits, spanning 189 distinct files. There are 709 distinct file-and-declaration combinations because R6 and R40 share two references. In 707 instances a declaration header with the cited final name appears at the stated line. Four [R102 pointers](https://github.com/0thernes/fuglede-spectral-tiling-frontier/blob/36078ecb4c2707ea04b0736091eb09300eaf5b74/lean/Solution.lean#L18-L34) point three lines early. The supplied portfolio-check/pointers.json retains both line numbers and each file's SHA-256 digest. The companion declaration-roles.json records **694 theorem references and 17 definition references**. The definition references occur in 11 ledger records, including six references to declarations in Challenge.lean. Reading 711 as a theorem count would count both repeated references and definitions as additional proofs.

R2 illustrates the distinction. The definition T1_DigitSumDichotomy states a proposition about prime p, at least one access and coefficients of degree at least two. The theorem t1_digit_sum_dichotomy supplies the solution. In R45 the definition completionMat constructs a real matrix. The conjecture is a separate theorem. The audit matches a declaration header within three lines in the pinned file. It does not resolve namespaces, certify that a particular definition is used by a proof, inspect the complete axiom closure or run Lean. An independent reviewer still needs to compare the proposition with the informal target and replay the pinned proof.

Only 33 records, belonging to 12 of the 51 source entries, pointed to the sampled default-branch head. The other 94 had different commits. That difference may be documentation alone. A point-in-time GitHub check rollup across the 89 non-forks gave 71 success, six failure, two pending and ten without a rollup. The six failures concerned alife-singularity-omega-package, chiral-group-tiling-frontier, right2solve, right2solve-adversarial-chain, yang-baxter-equational-frontier and ybe-shelf-cycloid-atlas. The two pending were the main Erdős repositories. These statuses are observations from the portfolio sample, independent of any later workflow checks elsewhere in this edition.

## A direct competitive comparison in zero-error communication

A graph code for the cycle Cₙ is a set of length-p words over the residues modulo n. Two different words must differ by circular distance at least two at some coordinate. If a code has M words then M raised to the power 1/p is a lower bound on the Shannon capacity. Comparing raw word counts across different powers would exaggerate the result.

I read the four p = 4 values directly from [Codenotti, Gerace and Resta, Table 1, p. 253](https://combinatorialpress.com/article/ars/Volume%20066/volume-66-paper-19.pdf#page=11). The project follows the substitution work of [Buys, Polak and Zuiddam](https://arxiv.org/abs/2607.29681) and earlier authors. Its [current comparison and caveats](https://github.com/0thernes/zero-error-torus-frontier/blob/0474bb0f092f75f8da3b93a4406f42ffc393cb90/README.md#L26-L37) correct an earlier baseline error.

| Cycle | 2003 words | 2003 fourth root | Project power | Project lower bound | Change |
|---|---:|---:|---:|---:|---:|
| C₂₅ | 23,125 | 12.331629 | 144 | 12.344196 | +0.10191% |
| C₂₇ | 31,522 | 13.324577 | 2,048 | 13.319391 | −0.03892% |
| C₂₉ | 42,017 | 14.317140 | 4 | 14.319950 | +0.01963% |
| C₃₁ | 54,934 | 15.309475 | 2,048 | 15.308776 | −0.00457% |

The displayed decimals are rounded for comparison. On C₂₅ the four-coordinate base only matches the old count. The gain comes from the 144-coordinate construction. On C₂₉ the comparison is direct. The audit script expands the [50 quotient points](https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/WorldRecords.lean#L474-L480) by taking all pairs u,v modulo 29 and forming (u,v,2v+y,2u+z) for each point (y,z). It obtains 42,050 distinct words and tests all 80 nonzero offsets in {−1,0,1}⁴ for each word. **3,364,000 directed neighbor checks, zero conflicts.** Integer fourth powers confirm the lower decimal 14.319949949077991 and that the next unit in the fifteenth decimal exceeds this code's fourth root. A second check compares the 1,225 unordered pairs of quotient points. The smallest maximum circular distance over their two coordinates is four. A conflict between two lifted words would force both distances to be at most three.

**How the larger C₂₅ construction was checked.** The [four-coordinate families and target](https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/WorldRecords.lean#L310-L458) assign sets of vertices to seven letters. These sets overlap. In particular, O and V represent the same set. The checker builds their union of 46,875 distinct vertices, tests 3,750,000 directed neighbors and accounts separately for coincident vertices. It verifies independence within each family and the 11 required separations between families. B together with O gives the 23,125-word base.

The [substitution tables](https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/SeparationCalculus.lean#L961-L1013) use words of lengths three, three and four. Each word represents a Cartesian product. If two words have separated letters in any one position, their products are disjoint and no pair across those products can conflict. The checker tests this condition inside each new family and across the required pairs for the next stage. It multiplies the sizes along each word and adds the sizes within a family. Overlap between arbitrary letter sets therefore causes no double counting.

| Stage | Coordinates per new word | Within-family tests | Between-family tests |
|---|---:|---:|---:|
| T3c | 12 | 214 | 489 |
| T3e | 36 | 213 | 688 |
| C4b | 144 | 1,596 | 0 |
| **Total** | | **2,023** | **1,177** |

These 3,200 comparisons recover the exact 158-digit cardinality M in portfolio-check/receipt.json without listing the final code. Integer powers check M > 23,125³⁶ and place its 144th root between 12.344196091426841 inclusive and 12.344196091426842 exclusive. The repository's Lean statements concern independent sets and integer inequalities. Converting them to capacity bounds uses the definition above. The C₂₇ and C₃₁ constructions were left to their source reports.

[Wolfram MathWorld](https://mathworld.wolfram.com/ShannonCapacity.html) explicitly credits Donahue with the C₂₅ and C₂₉ bounds. This is external acknowledgment. It establishes neither an exhaustive contemporary record search nor the exact capacities. Two maintenance findings matter for readers. Some theorem names still say “world record” for weaker results, as the [errata](https://github.com/0thernes/zero-error-torus-frontier/blob/0474bb0f092f75f8da3b93a4406f42ffc393cb90/ERRATA.md) explain. Also, all four lovasz_upper_bound fields in [witnesses.json](https://github.com/0thernes/zero-error-torus-frontier/blob/0474bb0f092f75f8da3b93a4406f42ffc393cb90/data/witnesses.json) differ from the Lovász column in Table 1 and the corrected README. For C₂₉ the file gives 14.3769007725 while the standard odd-cycle expression n cos(π/n)/(1+cos(π/n)) gives approximately 14.4573753. Use the published comparison column when measuring the remaining gap. This discrepancy leaves the conflict check intact. *(Edition 1.4.0 remediation note: `zero-error-torus-frontier` subsequently repaired all four `lovasz_upper_bound` entries in `data/witnesses.json` at commit `5985170`, 32/32 tests passing; the frozen v1.3.0 observation above is retained as historical audit provenance.)*

## What the four literature-response labels actually prove or propose

### R100 • A discrepancy in the order-three pentagon count

[Mazzotta's 2025 survey, §1](https://cm.episciences.org/13549/pdf#page=3) prints 202 non-isomorphic solutions on three points. Its [publisher DOI](https://cm.episciences.org/13549/pdf#page=1) is `10.46298/cm.12763` (verified live HTTP 200 on Crossref; both `cm.13199` and the arXiv-suffix typo `cm.16958` return HTTP 404). [The repository's certificate instantiation](https://github.com/0thernes/simplex-laver-frontier/blob/1fd37317dbeaa53033acdec8bcc0d0efc5259405/lean/SimplexLaver/PentagonOrder3Cert.lean#L203-L247) is the stronger reference to use alongside the generic completeness theorem.

The first independent Python pass treats every function from nine ordered pairs to nine ordered pairs, including nonbijective maps. Write its two coordinates as binary operations. The first coordinate must be associative, which leaves 113 of the 19,683 first-coordinate tables. Pairing those with every second coordinate leaves **2,224,179** possibilities out of 387,420,489. All survivors of the coordinate conditions were checked again by direct composition on the 27 triples. Simultaneous relabeling of both coordinates by all six permutations gives the following census.

| Orbit size | Classes | Labeled maps |
|---|---:|---:|
| 1 | 2 | 2 |
| 3 | 21 | 63 |
| 6 | 175 | 1,050 |
| **Total** | **198** | **1,115** |

**A second search tests completeness.** It starts with nine blank cells for the outputs of s. For each triple it follows the two compositions, first s₁₂ then s₁₃ then s₂₃ on the left, and first s₂₃ then s₁₂ on the right. A branch is rejected only when known coordinates disagree. The search selects a missing cell and tries every possible output. It assumes neither associativity nor a preferred representative. Across 37,477 visits, including the empty table and pruned branches, it returns exactly the same set of 1,115 maps as the first pass. On two points it agrees with a direct test of all 256 functions, yielding 24 solutions. Both algorithms use the same equation and relabeling convention, so a shared interpretation error remains possible.

The Burnside count agrees, with 1,115 fixed by identity, 23 by each transposition and two by each three-cycle. Only three classes are bijective. The [classification of finite bijective solutions](https://doi.org/10.1007/s00029-026-01197-z) answers a different counting question. This reproducible discrepancy of four classes warrants an erratum inquiry. It does not locate four particular duplicate entries in the thesis, establish priority, or validate R100's additional entanglement and gate assertions.

### R1 • A specific probabilistic constant

[Banić and Elezović, Conjecture 7.7](https://arxiv.org/pdf/2610.17046#page=60) propose a△ = 1/32 − 4√3/243. The [formal targets](https://github.com/0thernes/multinomial-tv-conjecture/blob/e5c248d038e58f49859d27f7ae01bd05d65c4070/lean/Solution.lean#L82-L142) include the three asymptotic limits and the resulting constant. The object is h(ℓ) = E[|X₂−X₁||X₃−X₂|] for three equally likely multinomial bins. For c = 2√3/(3π)+1/9 and a = −2√3/(9π), the check compares ℓ(h(ℓ)−cℓ−a) with 32√3/(81π) on residue zero and −22√3/(81π) on residues one and two.

| ℓ modulo 3 | First sample | Middle sample | Last sample | Predicted limit |
|---|---:|---:|---:|---:|
| 0 | 60 → 0.221621 | 300 → 0.218566 | 1,200 → 0.217998 | 0.217809 |
| 1 | 61 → −0.152098 | 301 → −0.150213 | 1,201 → −0.149861 | −0.149744 |
| 2 | 62 → −0.151990 | 302 → −0.150209 | 1,202 → −0.149861 | −0.149744 |

The audit computes each numerator by exact integer summation and checks the mass against 3^ℓ before evaluating the residual numerically. A second method counts bins directly for all 9,840 words of lengths one through eight over the three outcomes. Its integer numerators and masses agree with the summation at each length. The authors' own numerical work extended to ℓ = 2,100. The contribution claimed in R1 is an analytic proof of the constants. Finite agreement here is a check on the normalization. The link from those constants to the full variance expansion still relies on the source paper.

### R44 • A limit for disjoint contextual configurations

[Muller and Saniga, §6](https://arxiv.org/pdf/2609.19862#page=17) report normalized scores of about 0.707 for three pentagrams and 0.637 for three squares and ask about growth in the number of copies. In the product-sign model with all nonempty unions and at most one line per copy, the [reported solution](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r44) gives minimum violated contexts (7^k−5^k)/2 for squares and (6^k−4^k)/2 for pentagrams. Dividing twice these counts by 7^k−1 or 6^k−1 reproduces the two observations at k = 3. Both limits are one.

Read the [current proof file](https://github.com/0thernes/pauli-contextuality-lab/blob/5fb558b37419dae00513e2d1421b0faeb81f7837/lean/ContextualityTensor/GeneralTheory.lean#L287-L450) alongside the archive's scope note. The file also treats mixed square and pentagram copies and a general contextual signed-seed limit. The [Pauli realizations](https://github.com/0thernes/pauli-contextuality-lab/blob/5fb558b37419dae00513e2d1421b0faeb81f7837/lean/ContextualityTensor/GeneralTheory.lean#L941) go beyond the older ledger note. The audit script checked every line sign twice, by tensor Pauli multiplication and by acting on each computational basis vector. It exhaustively enumerated the 512 square, 1,024 pentagram and 32,768 doily assignments. The minimum violations are one, one and three respectively. These finite checks test the inputs to a model. They do not replay the infinite theorem or establish an experimental tolerance threshold.

### R45 • The difference between one representative and every case member

[Jonah, Conjecture E, p. 8](https://zenodo.org/records/23524332) concerns strict-law failure for sign carriers in nine vertex cases for all n ≥ 4. The source already treats C1 and C6 for all relevant n and gives several other small cases. It explicitly leaves C3 open for n ≥ 4. The [formal statement](https://github.com/0thernes/pauli-contextuality-lab/blob/5fb558b37419dae00513e2d1421b0faeb81f7837/lean/HoggarBound/ConjectureECases.lean#L77-L87) supplies an existential witness in each of the nine named cases, including C3, with geometric membership predicates. The archive note understates that membership check. Extending this to every representative uses the source's symmetry classification, Theorem B4. That last transfer should remain visible whenever the broader conjecture is credited.

## Reconcile the three Erdős narratives before comparing them

| Source | Observable scope | Attribution and limitation |
|---|---|---|
| [Mathematics Atlas, rank 22](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/problems/erdos-szemeredi-asymptotic-bounds/status.md) | Asymptotic growth for fixed lengths, including three | A survey with historical cutoffs. Use the current specialist chapters for finite frontiers. |
| [Mega-Atlas, COMB-039](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/outputs/MegaAtlas_Unsolved_Problems_V2.md#L3282) | Sharp density for k ≥ 4 | Its editorial progress text predates later reports. The problem is narrower than the rank-22 entry. |
| [Mega-Atlas local probe](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/research/runs/COMB-039_erdos142_local_density/README.md) | Maximum density with bounded common differences | Credits MiniMax Code. At D = 12 the reported optimum 56/177 exceeds 6/19 by 2/3363. Short-period heuristics miss that gap. |
| [Dossier](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/README.md) | R114 in the archive, plus later finite, structural and analytic studies | The archive pin 000051c7 is historical. Individual study packages provide the more recent evidence. |
| [Specialist Atlas](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/README.md) | R126 and R127 in the archive, plus the much larger research register | The archive pin 2011171b predates this edition. Its three-species tower estimate is conditional as an integer result. |
| [Ten Frontiers](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/README.md) | Six comparator targets from four preprints, six companion modules and a separate capacity study | Credit the original authors for imported theorems. The capacity experiment depends on Lu's input. |

The two general catalogues both associate the topic with the same upstream problem. They use different quantifiers and their editorial rankings have no common unit. The Mega-Atlas research directories COMB-040 through COMB-045 are run names. Matching them by number to the problem catalogue would silently assign a progression-free variant probe to the Hadamard matrix conjecture, for example. Use the [research directory](https://github.com/0thernes/unsolved-problems-mega-atlas/tree/cea169cd7018c753dbc31280a23c4531c3bc7786/research/runs) and the full problem title. The studies include ten restricted variants, a Heisenberg versus torus test, quantum-walk defects, a size-controlled group comparison, a cocycle ladder and a language or formalization pass. Repeated appearances of the same calculation across repositories count as one contribution.

The archive's [R127](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r127) reports an earlier tower enclosure. Its historical 0.559472 endpoint concerns a specific model. [The specialist transfer audit](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/BEHREND_TRANSFER_STATEMENT_FIDELITY.md) records where further hypotheses enter the integer interpretation. Later constructions and checks of 555tery's displacement model address a different object. A comparison of decimal endpoints alone cannot certify improved integer sets. R126 and R127 also discuss cap-set relaxations, which cannot directly estimate interval density.

**Correction to the archived R127 statement.** The [specialist erratum E35](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/docs/ERRATA.md#L43) separates two degree-six results. After division by 3ⁿ, the lower point 1/6 belongs to FeasibleL3PlusF3. The ceiling 47/200 + 99/(200·3ⁿ⁻²) for n ≥ 4 concerns ShearFourierFeasible. The lower witness was linked to the second predicate at n = 4. For n ≥ 5 the required inclusion remains unformalized. The selected comparison target checks arithmetic. A gap against the actual cap number also uses the external Ellenberg–Gijswijt theorem and separate numerical checks. Keep the two bounds separate when quoting the archived row, which reproduces the earlier wording.

## What the broader catalogues contain

The attached catalog.json indexes **2,126 source records** with problem-level links and original status labels. This edition adds an editorial topic crosswalk, guided by title, source identifiers and selected statement checks. It associates 114 of the 120 mathematics dossiers with 111 distinct Mega entries across 116 links. Both directions are stored. No direct link was selected for Beck–Fiala, Černý, Kelvin, Connes embedding, the telescope conjecture or moving sofa. These are limits of the mapping. A missing link does not prove absence.

* Some many-to-one links are intentional. NT-080 combines odd perfect numbers and infinitely many Mersenne primes. NT-004 combines twin primes and Polignac. NT-021, NT-082 and GEOM-048 also each collect two of the ranked dossiers.
* A common name can hide a strict scope restriction. The [Jacobian dossier](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/problems/jacobian-conjecture/README.md) covers general dimension, while ALG-002 focuses on dimension two. COMB-056 and STAT-003 overlap on planar self-avoiding walks. GEOM-047 and ALG-023 both concern Andrews–Curtis but describe their target presentations differently.
* The mathematics labels include 58 open, 57 active-progress, three recently-resolved, one independent and one disputed-claim record. The three recently-resolved entries concern unit distances, Connes embedding and the telescope conjecture. Those status labels are inherited from the catalogue and carry no attribution to this program.
* The Mega export has 2,006 distinct IDs and 2,006 distinct titles. It includes three additional materials challenges and three owner-proposed Hodge or catalytic research questions beyond the 2,000-row baseline. Distinct titles do not guarantee distinct mathematical targets. The directly reconstructed undirected graph has 6,136 edges. Every stored degree agrees with the reconstructed graph. Deleting each vertex in turn leaves a connected graph in all 2,006 trials. The edges encode editorial relations. They do not certify reductions.

**How the two indexes overlap.** The editorial crosswalk links the two Donahue catalogues. The external crosswalk in each catalogue links to a historical LeftToSolve mirror. Count a row once in the table even when it has several links. A link is a way to find related work. Its presence gives no assurance of problem equivalence or a solution.

| Catalogue | Both links | Editorial only | External only | Neither | Total |
|---|---:|---:|---:|---:|---:|
| Mathematics | 105 | 9 | 5 | 1 | 120 |
| Mega | 101 | 10 | 181 | 1,714 | 2,006 |

**Where an Erdős reader can lose the trail.** Of the Mega graph’s 8,515 directed references, 2,379 pairs point both ways and 3,757 go one way. Ignoring direction gives the 6,136 edges above. From COMB-039 there are five immediate neighbors covering van der Waerden numbers, cap sets, polynomial Freiman–Ruzsa over the integers, density Hales–Jewett and the Erdős–Turán progression conjecture. Neither the starting node nor any of those five has a surviving link in the archive’s historical bridge. The nearest entries with links are COMB-002, CS-001 and CS-004, all two steps away. For research specifically on #142, start with R114, R126 and R127 and the three specialist repository links above. Graph distance is a measure of editorial navigation and says nothing about mathematical dependence.

The [December 9 mathematics snapshot](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/external/lefttosolve/snapshot.json) reports 62,731 metadata items across 32 programs. Its [crosswalk](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/external/lefttosolve/crosswalk.json) links 110 dossiers, with 102 having a primary match. The [December 12 Mega snapshot](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/data/external/lefttosolve/snapshot.json) reports 62,748 items across 32 programs. The [actual Mega crosswalk](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/data/external/lefttosolve/atlas_crosswalk.json) contains 282 matched Atlas rows and 367 links. The raw links contain 62 solved flags on 41 rows. The published signal list retains 27 primary and 30 variant links, or 57 signals on 36 rows. The five omitted links are classified as related. A solved variant can generate a signal while the parent remains open. The README figures of 26 programs, 62,790 targets and 291 Mega matches describe another snapshot. Never add these mirrors together.

The [Mathematics Atlas citation log](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/citation-verification-log.json) records 537 verified metadata matches, 86 mismatches and 23 not found across 646 checks. These counts are distinct from the 2,782 dossier paper entries. DOI or title matching alone cannot establish a paper supports a mathematical claim. The [mathematics formal core](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/README.md) now reports 38 headline theorems plus 23 witnesses or refutations in seven domains. The [Mega-Atlas's 103 audited theorems](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/lean/README.md) concern its software model. Neither count is a tally of grand problems solved.

## Other research routes that change the interpretation

**Collatz.** The [standalone project](https://github.com/0thernes/collatz-conjecture/blob/f750e5f18e32703c4df71f73a9f71e61864a8db5/README.md) contains 125 audited declarations including 74 headline theorems. It reports an unconditional finite descent check through 2¹⁸ and at least 971 odd steps in any nontrivial positive cycle. With convergence through 2⁷¹ assumed, the corresponding lower bound becomes 72,057,431,991 odd steps and period 114,208,327,604. [Barina's external project](https://pcbarina.fit.vutbr.cz/) reports convergence below 2⁷¹. The endpoint itself halves to one. This is a clear example of a formal implication using an external computation. It does not rule out divergent orbits. Earlier Collatz text in the mathematics catalogue describes a prior organization of this work.

**Dales–Żelazko.** [The upstream submission by faddat and collaborators](https://github.com/lefttosolve2/open-math-agents/pull/227766) is merged. It is the source of the exterior-tower construction. The 0thernes projects contribute [an audit and positive criterion](https://github.com/0thernes/dales-zelazko-teardown/blob/b960784de1697cbf4ebec21b9524abe8fa1b8a2c/README.md), [generator-radius analysis](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/3eb89e395db9301042559d5c21ca12bf64263559/README.md), [finite tests, spectra and relations](https://github.com/0thernes/dales-zelazko-spectral-lab/blob/e9c3c38e861718c1fa22f4007ef301a4164e37d5/README.md), and [persistent products and division bounds](https://github.com/0thernes/Dales-Zelazko-Persistent-Products/blob/fc93ade5e0d97c1cb70401f56dbb39c5a53125c0/README.md). Count the original counterexample once and credit the submitting team. The local follow-up distinguishes finite executable paths from existence of an infinite branch. A merged submission alone cannot supply expert review.

**Catalytic registers and complexity.** [R2–R4](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r2) concern passive register models over specified fields. R2 gives a digit-sum criterion for two registers under a restricted instruction set. R4 gives an input-access bound below (104/3) times N raised to log base 13 of 8 using four registers. The exponent is about 0.8107. Changing the number of registers or permitting stronger operations changes the problem. These results create no implied separation of P and NP.

**Prior credit and restricted universes.** The [theory index](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/THEORY.md) flags prior public results on SIC stabilizers, Singer codes, early state exclusion and parts of the quantum Latin square program. A large finite implication matrix, many generated SAT lemmas, or a complete finite enumeration can all be valuable. Each must specify its universe. In the catalogue the term “formalized” preserves credit for known mathematics. Engineering-model entries retain their own category, including when the projects also contain mathematical lemmas.

## Corrections and replication priorities

1. Update the historical bridge before quoting a current denominator. Its 36 bridge entries reference 99 distinct Mega IDs. QIT-001 and ANA-001 have no matching current row, affecting four entries. Two build entries started with empty lists. The surviving 150 pairs connect the other 34 archive IDs to 97 Mega entries. Through their archive IDs, 107 ledger records inherit at least one link. These are project-level links and can encompass several separate claims. The bridge has no dedicated 030 or 042 preprint entry and no COMB-039 link. The three numbered Erdős records and the current specialist repositories fill that navigation gap in this review.
2. Reconcile machine-readable and reader-facing numbers. Correct the C₂₅–C₃₁ Lovász fields, Mazzotta DOI, R102 line offsets and the R44–R45 scope notes. Keep prior versions immutable and publish corrections as separate revisions.
3. Prioritize external review of the 198-class census, both cycle codes, the analytic residue proof behind R1 and the geometric transfer in R45. Each has a source question, a precise test and an identifiable failure mode.
4. Reproduce this chapter's independent finite checks with Python 3.10 or later using `python portfolio-check/verify.py --check`. The saved receipt covers both pentagon enumerations, both cycle codes, three single-seed assignment censuses and the multinomial checks. Run `python portfolio-check/catalog_audit.py` for the counts, graph and crosswalk. Together the scripts exercise 18 deliberately invalid controls, including a cyclic boundary collision, a duplicated product word, an ambiguous declaration and a damaged digest.

For full data reconstruction, add `--sources` to the catalogue command. This edition compared the original bytes of portfolio.json, catalog.json and pointers.json with a rebuild from 202 pinned public files and the saved editorial observations. The inputs include 189 Lean files. Source retrieval checks hashes and extracts data without running any downloaded code. The observations include the historical repository sample, GitHub rollups and editorial judgments that a later live query cannot recover. For field definitions, control cases and the exact scope of each check, see portfolio-check/README.md.

### Data and credit

Alexander Stephen Donahue, [ORCID 0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648), authored or curated the [archive registry](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/LICENSE), [Unsolved Mathematics Atlas](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/LICENSE) and [Unsolved Problems Mega-Atlas](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/LICENSE). Selected statements, limitations, problem descriptions and classifications from those sources are reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include field selection, normalized labels, the editorial topic links, per-entry review notes and calculated totals. The separate third-party problem mirrors are excluded from these exports. The C₂₅ substitution data credit Buys, Polak and Zuiddam, using Donahue’s formalization. The C₂₉ representatives are taken from Donahue’s numerical witness. Individual linked papers and software retain their own licenses. The independent checks here are AI-assisted replications for this report, without an external referee.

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
2. **Total executable verifiers, `sorry` allowlist & 404 Zenodo cleanup:** `ReplayBlocks.lean` and `ReplayBlocks27.lean` were refactored to structurally-terminating total defs (zero `partial def`, closing `F-CON-04`), and `SORRY_ALLOWLIST.json` + `scripts/check_sorry_allowlist.py` enforce 0 unauthorized `sorry`/`admit` and 0 `partial def` across all 1,154 `.lean` files in `erdos-142-atlas` (closing `F-ISS-05`); all four unpublished draft Zenodo IDs (`25120419`, `25120443`, `25120511`, `25120734`) were scrubbed from the Atlas/Dossier lab PDFs and the rebuilt Atlas `v0.27.0` 10-format white paper; Kıral's withdrawn Zenodo record (`24643030`, HTTP 410) was tombstoned in `FINDINGS.tsv` (`B27`) and `FRONTIER.md`; and baseline disclosures were recorded for Row 10 (`50.87%` vs `88.66%` bases), Rows 11–12 scope split, Deldor14 DRAT credit for $p \le 31$, `G04` HTTP 404, `mangeshraut712` (4 custom axioms), and `G32–G58` (including `Igor Silva`, `Prove2Me`, and `ProjectForty2`).
3. **December 14–15 beyond-frontier additions & 4 newly closed Lean 4 transfer bridges:** Recorded in [DEC14_2026_FRONTIER_UPDATE.md](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/DEC14_2026_FRONTIER_UPDATE.md). The published report pins that file at the v1.4.0 tag, which is a historical snapshot; the working copy carries the 21 December reading note. The dated list includes: (i) the **100% unconditional** all-$q$ asymptotic comparison for line-free sets in $\mathrm{AG}(3,q)$ ($r_q \le q^3 - 2q^2 - (\alpha^* - o(1))q$, quartic $\alpha^* = 0.595901\dots$, 3 Lean 4.35.0 all-$q$ Bernstein theorems up to `0.595 q` + 9 Lean-checked finite bounds `r_5 ≤ 72`, `r_7 ≤ 241` .. `r_25 ≤ 14361` + exact DP `r_19 ≤ 6125`, with first-principles `JamisonBrouwerSchrijver.lean` + concrete $\mathbb{F}_q^3$ `FiniteFieldBridge.lean` discharging every finite-geometry hypothesis, 47/47 theorems `leanchecker --fresh` PASS, `lab/ag3q_farkas_records/`); (ii) the ternary cap-set `4a` 15 December candidate $C_4 > 2.2297163214$ (1D Lean 4.36.0 kernel) / $C_4 > 2.2297163382$ (2D exact) plus `CapSetTransfer.lean` proving `cap3` supermultiplicativity, $z_0 = 2$ seed, exact unrounded soundness of `powUp`/`powDown`/all 12 `rateTest` inequalities, exact unscaled 1,072-digit walk-matrix exponential growth, and `capset_world_record_1d_end_to_end` (46/46 theorems `leanchecker --fresh` PASS, `lab/capset_world_record/`). That Lean name is a historical identifier. The live [4a table](https://teorth.github.io/optimizationproblems/constants/4a.html) on 21 December lists later starred candidates, including Tir2026-4a-v2 at \(> 2.2304323250\). Starred table entries are not refereed world records; (iii) multi-band higher-$k$ lifts $C_5 = 5.3774170$ (`17/28`) and $C_7 = C_8 = 5.1456556$ (`31/48`) plus end-to-end Behrend–Rankin asymptotic specialization `MultibandAsymptotic.lean` (`C_5 = C_6 ≤ 5.37744`, `C_7 = C_8 ≤ 5.145666`, `leanchecker --fresh` PASS, `lab/multiband_lifts/`); (iv) Behrend `4c` two-state ceiling breach `0.58050965917` plus `IntegerTransfer.lean` (`F-HOL-02` / Attack `#19` closure: 45-step exact squaring `log2` verifier certifying $B(\lambda_-) < 2.50536707478$ and $\sqrt{8\ln(1/\lambda_-)} < 2.08585491075$, unconditional concrete Behrend embedding on `r3 N`, and AM–GM `tower_4c_asymptotic_250536707478`, `leanchecker --fresh` PASS, `lab/tower_envelope_record/`). The live [4c table](https://teorth.github.io/optimizationproblems/constants/4c.html) on 21 December lists later starred smaller candidates. The 4c v3 integer transfer remains conditional; (v) zero-Mathlib `OrderedField` planar notch blow-up closing Attack `#45` (`StrictMidpointPotential`, `lab/planar_notch_blowup/`); and (vi) Breakthrough Suites 1 & 2 (`erdos-142-uniform-doubling-k` and `erdos-142-planar-notch-obstruction`). Erdős #142 remains open and all preprints are unrefereed.
4. **Additional forensic closures & Software Heritage preservation:** `F-HOL-04` (five-term finite-to-asymptotic parameter optimization) was closed in zero-Mathlib Lean 4.35.0 via `lab/scale_stability/FiveAsymptotic.lean` (`five_asymptotic_general` and `five_asymptotic_541986`, strictly `[propext, Classical.choice, Quot.sound]`); Attack `#8` (`lab/persistent_rank/PersistentRank.lean`) was packaged and verified via `leanchecker --fresh` exit `0`; `F-BLD-04` (`mb5_boundary = 32`) was cross-verified via C++20 `check32.cpp`/`test_replay.py` (both replays + 9/9 corruption controls PASS), `check31.cpp --test` (1,024/1,024 PASS), independent Rust replay (`rust-replay.txt`), and Lean 4.35.0 `BreakerFirst`, `Pairing`, and `Menu` (`[propext, Classical.choice, Quot.sound]`); and all seven live Erdős #142 / companion GitHub repositories were archived in Software Heritage (`accepted` / `succeeded` / `full`): `erdos-142-state-of-the-frontier` (`swh:1:snp:124aeb07f9d0a3d58009f6edbae0ae9d192faa92`, req `2763761`), `erdos-142-atlas` (`swh:1:snp:547465f69732c3613748872cde8c32151f455b42`, req `2763894`), `erdos-142-frontier-dossier` (`swh:1:snp:845501edb872640e0e558bdba407df83b429c939`, req `2763758`), `erdos-142-ten-frontiers` (`swh:1:snp:f9c5813f2f2f175a05b469cbb55b4d29409fa40a`, req `2763759`), `zero-error-torus-frontier` (`swh:1:snp:3c81503d89c17559cde8b375679e1eb12337575b`, req `2763895`), `simplex-laver-frontier` (`swh:1:snp:a55eda4af8de0fea4637127b1da3deda19a2cde5`, req `2763892`), and `0thernes-research-archive` (`swh:1:snp:ca7048c5105dc62e6a49864ccc21044fe383bbc0`, req `2763893`).

## Contributions, competing interests and deviations

Alexander Stephen Donahue directed the project. This review evaluates the collaboration’s own output, which creates a selection risk. Research choices, author-specific results, prior constructions and external objections are distinguished in the source chapters. OpenAI Codex assisted with literature retrieval, independent implementations, verification, drafting, typesetting and review. This publication has no external referee decision. No personal financial declaration is inferred.

The design was retrospective. There was no prospectively registered sample, blind grading or statistical hypothesis test. No empirical speedup is inferred from different node counts. The first edition checked 179 upper cells. The supplement expanded the scope to all 226, using the same panel. The new analyses on the 25-cycle, the 29-cycle and the pentagon classification are separate from the original archive ratings. A later verification cannot establish earlier priority. The dated repository and issue samples have been retained. The 13 source workflow observations now all report success.

## What would change these verdicts?

The strongest challenges are concrete. A 71-point affine witness would immediately defeat the finite upper claim. A missed orbit in the reduction would reopen its proof even without such a witness. A transversal with too few points at the claimed prime threshold would defeat the mixed conjecture argument. An earlier dated paper with the same hypotheses would change priority without changing the proof. A successful reconstruction of the two-state integer lift and the full cap-set filling argument would strengthen those two comparisons. A competing construction on a different displacement might move the record without invalidating any fixed-operator calculation.

For the main problem the required evidence is an independently specified asymptotic with ratio tending to one and a proof uniform over the required tail of lengths. A table of additional optima cannot supply that proof. The direct results of greatest relevance identify where global information is needed. They isolate exceptional scales, restrict adjacent behavior and quantify which comparisons an explicit formula must survive.

# Reading the earlier paper critically

**Historical review · 12 December 2026**. This register compares all 23 allegations in the supplied mathematical audit with the actual 112-page rendering of *The Joint Fixed Point*, version 0.24.3, input revision 5217a6a. Numbers in parentheses refer to that rendering. A disagreement may concern another export. The [current findings](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/FINDINGS.tsv) and [bounds](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv) are separate records. Source hashes distinguish editions with similar names.

## The five mathematical objections

**H01 · A genuine gap (77).** The interval {1,2,4,5} is triple-free. Its integral assignment lifts to the linear relaxation U(5). Thus U(5) − 5/2 ≥ 3/2. This alone contradicts an asserted maximum excess of one. Even granting U(5) = 4, the printed block certificate U(19) ≤ 9.1316292 yields 31.3948876 at 62 and 40.5265168 at 81, both above half. Failure of this upper estimate leaves the underlying strict inequality undecided by that method. The [later certificate route](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/atlas_review_20261130/SA_BLOCKS.md) and its successors supply a different justification.

**H02 · Rejected against this copy (19).** The displayed glyphs in the supplied PDF are ceilings. The suggested floor counterexample is still a good regression test. For the stated parameters a = b = 0.3 and γ = 1/2, flooring gives U(2) = 1, U(4) = 3, which fails subadditivity. For the ceiling version use ⌈x+y⌉ ≤ ⌈x⌉ + ⌈y⌉. This last inequality transfers subadditivity only once it holds for the real-valued model.

**H03 · Separate the quantifiers (9, 67, 89, 108).** The displayed 0.102015 on page 89 refers to the optimal integer, while pages 9 and 108 give an order estimate for the nearest integer. For x = √(2 ln N / ln 2), compare (ln 2)(d−x)²/d at the two neighboring positive integers. At N = 69, nearest rounding picks three, and the scaled loss exceeds 0.102015. Optimal rounding picks four. The sharp uniform estimate cannot be transferred between these rules. State the choice explicitly on page 67.

**H04 · Scope correction (68, 92).** Relative entropy against the uniform measure already explains the minimum along the exponential tilt. The second derivative at zero is the variance of (X−7.5)² for X uniform on 0 through 15, exactly 357. Page 92 acknowledges this. The calculation checks the implementation and gives no global improvement for Behrend constructions.

**H05 · Interpretation (7–8, 12–13).** The three limits are useful comparisons. They do not exhibit a proved common fixed point. For fixed length the interval density vanishes, whereas for fixed N it becomes one when k exceeds N. A witness for cutoff 12 can contain a step-13 triple. Both examples defeat an unjustified interchange of limits.

## Six conflicts within the older edition

| ID | Earlier passage | Disposition in this review |
|---|---|---|
| H06 | Q7, abstract and appendices B, Q, U | State the order, positivity, degree, size equation and relation between r and k. A lower bound at level two, a half-plane theorem and the later Fourier manuscript have different scopes. Item 12 remains a draft assessment. |
| H07 | 118 versus 117 additional cells (1, 10, 27, 30, 86, 102–104) | The printed six-term column includes D = 5 with 22/30. The old ranges add 67 + 26 + 19 + 5 = 117. Extending k = 6 to D = 11 restores 118 for k = 3–6. The wider eight-length panel adds 174. |
| H08 | Order of magnitude (E, I) | A known deficit power would still leave room for large multiplicative changes in cardinality. The independent order comparison for the principal problem remains open. |
| H09 | 193, 5,619 and 6,300 formal declarations | Distinct snapshots and denominator conventions cannot be pooled. This edition indexes paths and exact Git contents, with individual dependency records for selected declarations. |
| H10 | Breaker-first threshold for k = 5 (39, 107) | The historical upper endpoints 37 and 36 have both been superseded by a reported exact 32 (CP20B2). Item 19 separates computation from the larger requested formal guarantee. |
| H11 | Yang (15, A, S58) | [Theorem 5.2](https://arxiv.org/abs/2611.39808v1) is a stated result. Review the proof separately. Its logarithmic-density-one qualification leaves the all-length question open. |

## Five obsolete or insufficiently documented comparisons

| ID | Earlier passage | Disposition in this review |
|---|---|---|
| H12 | Doubling enclosures (12, 30, 74, 107) | All D through 42 have both inputs in the triple ladder through 84. Division gives 189/260 at D = 26 and 13/15 at D = 42. D = 43 through 45 require extra inputs. |
| H13 | Stale plateau and relaxation summaries (1, 101–102) | The later bounds in the same issue already narrow the plateaus. Current items 14 and 17 use the later transfer and cutoff results. The round-three upper endpoint is now 7776/20165. |
| H14 | Closed examples retained as open (21, 34, 52, 55, 75, 82) | The cutoff-19 value is 8/27, cutoff 52 is 14/65 and the four-term group maximum is reported as 42. The five-term study has a distinct predicate. |
| H15 | Withdrawn result (3, 14, 24, 29, 32, 52, 55, 58) | The withdrawal controls. Keep B002 as a provenance record and omit its loss-free rate from the active comparison. |
| H16 | Unexplained natural coefficient 2.15549 (65) | MS23B1 locates the historical 0.559472 spectral bound and names the transfer assumptions. The missing context is material. A conditional historical value cannot displace a proved result. |

## Seven checks on arithmetic, naming and indexing

| ID | Earlier passage | Disposition in this review |
|---|---|---|
| H17 | Classification of 102,942 inputs (101) | Count central-extension models. Use the stated equivalence relation for the 16 orbits. Calling each input a distinct abstract group is unjustified. |
| H18 | Missing digit (77) | Rejected against the supplied copy. It already prints 20,715,833/2,500,000 ≈ 8.2863332. The nearby numerical optimum is a different quantity. |
| H19 | Natural coefficient (15) | 2√(2 ln 2) = 2.354820… rounds to 2.355 at three decimal places. The tabulated 2.354 truncates it. |
| H20 | Missing zero (88) | Rejected against the supplied copy. The printed denominator is 125,000. The fraction 1,198,211/125,000 equals 9.585688. |
| H21 | Ternary support (16) | With digits 0 or 1 the zero-based support blocks 14–26 and admits 27. Translating by one gives 15–27 and 28. |
| H22 | Implication order (50) | Keep only the corrected direction for a fixed diverging scale and matched coefficient conventions. Ratio one implies bounded factor, then leading coefficient, then power. |
| H23 | Restriction on the little-o target (19, 42) | For k = 2 the maximum is one and 1 = o(N/log N). The k > 1 restriction is compatible with that variant. The substantive fixed-length formula question starts at three. |

The [review of the literature](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/Literature.md) distinguishes authorship of an existing question from a project's formulation of a research target. Corrections to the historical text here leave the original supplied files intact. The numerical examples can be varied in the verification lab.

# Dossier · 28 decisions against the original plan

**Edition 1.4.0 · 15 December 2026.** The first seven items concern verification and dissemination. Items 8–28 are the 21 research targets in the December 8 plan. Status refers to the stated target. Each entry distinguishes the strongest located result from what would still have to be established. The thresholds are intentionally strict. A conjunction needs both parts. For alternatives, a single demonstrated branch can suffice. A preprint with a claimed proof receives a draft label if its central argument is still at manuscript level.

**How to read the decisions.** Met means the specified milestone has supporting evidence at the level described. Partial means the work established a component or reached a weaker scope. Conditional means a comparison depends on a transfer beyond the demonstrated checks. Draft identifies an affirmative argument in a paper. Refuted target records negative evidence against the proposed answer. Open means the central choice remains undecided. Unconfirmed denotes a missing external confirmation.

| Item | Question | Assessment |
|---:|---|---|
| 1 | Palomar registration | Unconfirmed |
| 2 | Upstream formal statement | Open |
| 3 | Standalone dissemination | Partial |
| 4 | Prior work on hierarchies | Partial |
| 5 | Worldwide priority | Unconfirmed |
| 6 | Edition and archival integrity | Partial |
| 7 | Specification and parser chain | Partial |
| 8 | End-to-end Behrend transfer | Partial |
| 9 | Three-term coefficient | Conditional |
| 10 | Ternary cap-set capacity | Conditional |
| 11 | Higher-length staircase | Partial |
| 12 | Fixed-order Lasserre | Draft |
| 13 | Interval level two | Partial |
| 14 | Round-three Sherali–Adams | Refuted target |
| 15 | Round two at every length | Draft |
| 16 | First strict separation | Partial |
| 17 | Four bounded-step brackets | Partial |
| 18 | The 212 and 365 barriers | Open |
| 19 | Breaker-first threshold | Partial |
| 20 | Saturation power gain | Met |
| 21 | Five-term group cap | Met |
| 22 | Rank-sequence shape | Open |
| 23 | Doubling table and interval proof | Met |
| 24 | Explicit upper-bound audit | Partial |
| 25 | Exceptional scales | Open |
| 26 | Sharp entropy | Open |
| 27 | Adjacent lengths | Partial |
| 28 | Countermodels and tests | Partial |

## 01 · Palomar registration

**Unconfirmed** · Registry

*Original test* — Two or more external registry IDs for Lasserre results.

The Atlas has a challenge, solution, nonvacuity file, adversarial tests and a six-kernel receipt. Palomar lists Ten Frontiers at e7743b1 as PALOMAR-2026-12-07-000031, covering six statements from four prior preprints. The exact Atlas and Dossier repository filters both returned zero entries at revision 2552.

**Boundary** — No two matching public registry identifiers were established here. Local comparator success and a public registry entry are different events.

[palomar-package/STATEMENT FIDELITY.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/palomar-package/STATEMENT_FIDELITY.md) · [README.md](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/README.md) · [External](https://data.palomar-registry.org/entries/PALOMAR-2026-12-07-000031-v1.json)

## 02 · Upstream formal statement

**Open** · Registry

*Original test* — Merge a repair to the formal-conjectures interface.

The Dossier includes an issue proposal and patch. The Google DeepMind source still carries unconstrained k in the principal and Θ targets, answer placeholders, and a separate 1 < k hypothesis on the little-o variant.

**Boundary** — No corresponding merged fix was established. A corrected interface still needs an explicit, independently defined answer and a proof.

[upstream-proposal/UPSTREAM ISSUE PROPOSAL.md](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/upstream-proposal/UPSTREAM_ISSUE_PROPOSAL.md) · [upstream-proposal/FormalConjectures142Patch.lean](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/upstream-proposal/FormalConjectures142Patch.lean) · [External](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean)

## 03 · Standalone dissemination

**Partial** · Registry

*Original test* — Extract and submit focused papers and establish external review.

The Atlas now has 23 directories under papers/journal and many separate lab manuscripts. Deposits include the thinning paper and adjacent profiles. The Dossier index groups the latest studies by mathematical question.

**Boundary** — A directory, preprint DOI or automated check does not document referee acceptance. No journal acceptance for these campaign results was established.

[papers/journal](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/papers/journal) · [docs/STUDY INDEX.md](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/docs/STUDY_INDEX.md) · [External](https://doi.org/10.5281/zenodo.25116121)

## 04 · Prior work on hierarchies

**Partial** · Registry

*Original test* — Distinguish progression-specific results from general SoS and CSP barriers.

The Fourier manuscript discusses Lasserre, Schoenebeck, Tulsiani, Sjöland and the cap-set line. The forbidden progression hypergraph is deterministic. A random constraint lower bound alone would leave this family untreated.

**Boundary** — Structured instance, degree convention, nonnegativity, localizers and size equations all matter. Coverage of every requested reference and an external priority review remain unconfirmed.

[lasserre fourier/FourierLasserre.tex](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/lasserre_fourier/FourierLasserre.tex) · [edge transfer](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_transfer/README.md) · [exact cardinality](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exact_cardinality/README.md)

## 05 · Worldwide priority

**Unconfirmed** · Registry

*Original test* — Find an equal or stronger previous result for each flagship.

This edition compares the affine and two-state constructions, cap growth, five-term constants, the finite line problem, saturation, cutoff densities and prime thresholds with identifiable earlier authors.

**Boundary** — Claim-by-claim searches cannot certify a global first. Close candidates may be absent from indexes or share a witness. Preserve dated proof files and solicit replication of the strongest cases.

[SOURCES.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/SOURCES.md) · [tower envelope/Review.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Review.md) · [h5 five](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/h5_five/README.md)

## 06 · Edition and archival integrity

**Partial** · Registry

*Original test* — Correct the baseline export and verify permanent identifiers.

The named 0.26.0 export now carries 873 findings and 321 bounds at the snapshot. Its 18-entry manifest matched. The Dossier and several studies have resolvable records. One withdrawn source has a correction in the register.

**Boundary** — Several cited record endpoints returned 404 in the metadata sweep. An intrinsic content identifier alone cannot demonstrate archival custody. Recheck each release and its exact version before representing it as deposited.

[white-paper/INDEX.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/white-paper/INDEX.md) · [short blocks/IDENTIFIERS.md](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/short_blocks/IDENTIFIERS.md) · [External](https://zenodo.org/records/24851292)

## 07 · Specification and parser chain

**Partial** · Registry

*Original test* — Align counts, models, proof statements and actual input bytes.

The audit distinguishes central extension presentations from abstract isomorphism classes. The register includes a typed counter-extension theorem and historical caveats on DIMACS. The live coefficient comparison follows the new tower proofs.

**Boundary** — A typed encoding lemma cannot by itself validate serialization, parsing, solver transformations or replay of a file. No complete end-to-end bridge was established for every certificate here.

[docs/STATEMENT FIDELITY.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/docs/STATEMENT_FIDELITY.md) · [CLAIMS.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/CLAIMS.md) · [BOUND ZOO.csv](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv)

## 08 · End-to-end Behrend transfer

**Partial** · Construction

*Original test* — Formalize the full lift from a tower to an integer bound.

The continuous Green–Wolf transfer, floor obstructions and signed kernel estimates address distinct links. The exact-domain obstruction in Remark 6.7 covers pointwise potentials. Bounded thinning cost on the first floor has order 1/M.

**Boundary** — Check the hypotheses on the exact candidate geometry, its measure and its integer transfer together. The two-state scalar proof alone cannot close that chain.

[behrend 4c/GreenWolfAsymptotic.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c/GreenWolfAsymptotic.lean) · [remark67](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/remark67/README.md) · [behrend signed radius](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_signed_radius/README.md) · [reflection transfer](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/reflection_transfer/README.md)

## 09 · Three-term coefficient

**Conditional** · Construction

*Original test* — Beat the 2.5857265253 base-two benchmark in the supplied plan.

The six-stage proposal reached 2.585685086003. The two-state comparison gives a candidate below 2.50536707966 for a different family. The fixed-displacement volume bracket has width 7.9 × 10⁻¹⁰. Deldor14 had already proposed 2.5053671669 in that family.

**Boundary** — The closest comparison saves about 0.0000000872 in the coefficient. The original witness and geometry are external. Full transfer and global optimality remain distinct.

[behrend depth5](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth5/README.md) · [tower envelope](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/README.md) · [affine ceiling](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/affine_ceiling/README.md) · [External](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111)

## 10 · Ternary cap-set capacity

**Conditional** · Construction

*Original test* — Improve the Lu, LaVerdi and Linge rates.

The 32-step project certificate yields a candidate Λ > 2.22965686417. The margin over Linge’s displayed endpoint is 0.00000725827. The finite walk checker passed again here.

**Boundary** — The alphabet, program-to-walk interpretation, filling hypotheses and asymptotic transfer are additional steps. Λ measures powers of a finite field.

[capacity32](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32/README.md) · [capacity32](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/capacity32/README.md) · [External](https://teorth.github.io/optimizationproblems/constants/4a.html)

## 11 · Higher-length staircase

**Partial** · Construction

*Original test* — Test k = 3 through 16 and improve the four- and five-term constructions.

P11 supplies a finite comparison and the earlier 5.51744584. The later two-band construction keeps 3/5 of the alphabet and gives a written coefficient 5.4195969 for five terms. The finite inequality is formalized.

**Boundary** — The exponent remains 1/3. The optimization and concentration require the paper. Four-term improvement from the same digit argument was not established. Hunter already announced a saving.

[p11 staircase](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/README.md) · [scale stability](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/README.md) · [scale stability/Bound.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/Bound.lean) · [External](https://github.com/0thernes/erdos-142-frontier-dossier/issues/6)

## 12 · Fixed-order Lasserre

**Draft** · Relaxations

*Original test* — Decide linear versus sublinear growth at order three for triples.

A Fourier-mixture draft proposes Lᵣ⁺ ≥ N exp(−O(r log(2r))) for the Boolean union model without a size equation. Its order-three constant is about 2.54 × 10⁻¹⁰⁹. A later size-transfer study formalizes a finite implication from stronger positivity.

**Boundary** — Audit the masked positive form and its uniformity in N. The all-order equivalence with exact size still uses written arguments. Positive pseudomoments need not come from sets.

[lasserre fourier](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/lasserre_fourier/README.md) · [exact cardinality](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/exact_cardinality/README.md)

## 13 · Interval level two

**Partial** · Relaxations

*Original test* — Certify the 17-site value and determine the limiting normalized optimum.

Exact arithmetic gives L₂(H₃(17)) = 8. The 43 optimal eight-sets span a 42-simplex. The limiting ordinary density lies between 384/2687 and 0.27624251, strictly below the latter. This edition replayed the two 59-site expansions and corruption tests.

**Boundary** — Equality at one length does not determine the limiting value. The interval has no wraparound.

[interval l2 13](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/interval_l2_13/README.md) · [interval l2 13/replay.py](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/interval_l2_13/replay.py)

## 14 · Round-three Sherali–Adams

**Refuted target** · Relaxations

*Original test* — Test the conjectured limit 8/21 for intervals.

Two lower checks give 952/2475, exceeding 8/21 by 64/17325. A 35-row dual and transfer give the upper 7776/20165. The width fell to 9704/9981675, about 0.00097218. The limit exists by block restriction.

**Boundary** — The desired equality is false in this interval model. The sharp value remains open. Cyclic optima and extra shape constraints describe different problems.

[sa3-angle14](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/sa3-angle14/README.md) · [sa3-angle14/Angle14.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa3-angle14/Angle14.lean)

## 15 · Round two at every length

**Draft** · Relaxations

*Original test* — Settle k = 7 and give a general closed law.

The 7-term interval value 186/229 already had a formal proof. The general manuscript gives (k−1)(k²−3k+3)/(k³−3k²+5k−2). For triples there exists a step set achieving limit 6/13 under budget b(N) exactly when b(N) tends to infinity.

**Boundary** — The full all-k proof is written. Checks at 99 lengths test arithmetic and shape. The necessity of unbounded budget at larger k needs its own argument.

[lean/SA2PrimeResonanceClosure.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SA2PrimeResonanceClosure.lean) · [sa2 sparse steps](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa2_sparse_steps/README.md) · [sa2 step budget](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa2_step_budget/README.md)

## 16 · First strict separation

**Partial** · Relaxations

*Original test* — Establish interval separation and discharge cyclic orders 23 and 29 in the kernel.

The first strict interval separation occurs at eight sites. Level three gives 4 and positive level two reaches at least 4.00304. At cyclic orders 23 and 29 executable certificates separate the levels. A related study finds sharp localizing row degree t + ⌈k/2⌉ for sufficiently long intervals.

**Boundary** — The cyclic formal checker still needs the concrete acceptance facts in the kernel. Keep the real-moment passage separate from integer identities.

[angle16](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/angle16/README.md) · [edge transfer](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_transfer/README.md) · [edge moments](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_moments/README.md)

## 17 · Four bounded-step brackets

**Partial** · Finite

*Original test* — Close all four listed cutoff ranges.

For six terms and D = 11 the density is 58/89, with a unique maximizing periodic word up to translation. The old interval had width 1/460. At k = 3, 4, 5 there is no improvement up to periods 105, 73 and 55 respectively.

**Boundary** — D = 85–90 for triples, 35–54 for fours and 25–26 for fives still require all-period exclusions or improvements. One of four brackets closed.

[dflow17](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/README.md) · [dflow17/k34](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k34/README.md) · [dflow17/k5](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k5/README.md)

## 18 · The 212 and 365 barriers

**Open** · Finite

*Original test* — Exclude or exhibit 44 sites at length 212 and 65 sites at length 365.

At 212 a 44-set could have at most 19 unordered distinct pairs at each sum. At 365 a 65-set could keep at most 51 ternary-seed sites. The latter requires at least 13 deletions and 14 additions.

**Boundary** — A search outside the restricted families remains necessary. A finite witness of 43 at 212 is a lower bound.

[attack18](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/attack18/README.md) · [szekeres365-neighborhood](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/szekeres365-neighborhood)

## 19 · Breaker-first threshold

**Partial** · Finite

*Original test* — Pin the five-term threshold with a formal proof and executable search.

The earlier CP20B2 computation already reports 32. For Breaker opening at 16 on 31 sites the later search gives the minimum second-move menu {13,15,17}. Maker-first 28 concerns the opposite turn order.

**Boundary** — Separate the prior computed threshold from the later menu theorem. A complete kernel proof of the requested threshold was not established in this audit.

[mb5 boundary](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/mb5_boundary/README.md) · [maker breaker](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/maker_breaker) · [BOUND ZOO.csv](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv)

## 20 · Saturation power gain

**Met** · Finite

*Original test* — Improve the lower exponent beyond one half for the minimum maximal size.

Lean proves exponents 12/23 for k ≥ 4, 10/19 for k = 5 and 4/7 for k ≥ 6. The six modules and dependency checks passed here. These are explicit gains of 1/46, 1/38 and 1/14 over the square-root exponent.

**Boundary** — The optimal exponents and matching upper constructions remain open. Prior projection results matter to novelty. The smallest inclusion-maximal set differs from the largest set.

[saturation powers](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/saturation_powers/README.md) · [saturation powers/Saturation.tex](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/saturation_powers/Saturation.tex)

## 21 · Five-term group cap

**Met** · Finite

*Original test* — Close the finite interval 70–73 for the specified five-term right progressions.

The project gives 70 in AG(3,5) and in the order-125 Heisenberg model. A known 70-point set supplies the lower endpoint. The upper computation rules out a 54-site blocking set by a plane reduction and two searches.

**Boundary** — This is a computer-assisted closure in the stated model. Both searches depend on the reduction. Credit the earlier example and flag method. External review and priority remain open.

[h5 five](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/h5_five/README.md) · [h5 five/paper.pdf](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/h5_five/paper.pdf) · [External](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd)

## 22 · Rank-sequence shape

**Open** · Finite

*Original test* — Prove infinitely many log-concavity failures or settle universal unimodality.

Complete rows through 80 are reported unimodal. Top-end failures include 104. A later analysis bounds exceptional centers for all chord tests on a logarithmic-density-one set of lengths, and a local curvature result treats smaller ranks.

**Boundary** — A single failed log-concavity inequality can coexist with unimodality. Neither a density statement nor the finite tail gives an infinite unit-stride family.

[logconcavity zig](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/logconcavity_zig/README.md) · [stride centers](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/stride_centers/README.md) · [local curvature](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/local_curvature/README.md)

## 23 · Doubling table and interval proof

**Met** · Finite

*Original test* — Replace 26–42 by exact ratios and extend formal maxima past 51.

The table now has 42 exact ratios. The 17 added entries use the existing cutoff ladder. Lean verifies r₃ = 17 at 51–53, 18 at 54–57 and 19 at 58–59. This edition reran the interval proof with leanchecker.

**Boundary** — Q(43) through Q(45) are enclosures. Formal verification of known values and first numerical discovery carry different credit.

[angle23](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/angle23/README.md) · [angle23/doubling.csv](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle23/doubling.csv) · [angle23/RothInterval59.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle23/RothInterval59.lean)

## 24 · Explicit upper-bound audit

**Partial** · Asymptotic

*Original test* — Audit the triple theorem and longer-length transfer.

For G = ℤ/3, A = M = L = {0}, S = {1}, the project checks that the only nonempty X ⊆ S shifts a value at zero from 1 to 0, violating the 1/2 tolerance of Raghavan v3 Theorem 4.9 as printed. A repair draft proposes coefficient 2⁻²² for n ≥ 16 at the same sixth-root scale. The higher-length note distinguishes OpenAI’s paper, Lean theorem and comparator.

**Boundary** — The repair is unrefereed. The auxiliary defect alone does not disprove the main bound. The same sixth-root scale is incompatible with known constructions at k ≥ 65.

[p9](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/README.md) · [p9/AlmostPeriod.lean](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/AlmostPeriod.lean) · [p9/HigherLengths.md](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/HigherLengths.md)

## 25 · Exceptional scales

**Open** · Asymptotic

*Original test* — Prove pointwise cutoff slow variation or exhibit persistent losses.

The derived triple infimum for cutoff doubling is 2/3. The lift to 3D+2 is sharp at D = 2. Shell counts bound exceptional scales and the later stability paper relates near-optimizer discrepancy to interval regularity.

**Boundary** — Infinitely many isolated exceptions can survive a vanishing average. The pointwise cutoff and interval limits and the full transfer remain unresolved.

[exceptional cutoffs](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exceptional_cutoffs/README.md) · [scale stability](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/README.md) · [three part splits](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/three_part_splits/README.md)

## 26 · Sharp entropy

**Open** · Asymptotic

*Original test* — Prove log₂ of the family size is asymptotic to rₖ at every length.

The project gives finite dependence corrections and a host exchange that drops the number of triples from 9 to 8 while reducing the number of free subsets from 125 to 124. A lower-bound score can move in the opposite direction from the true count.

**Boundary** — Global logarithmic-density-one results allow exceptions. This finite example cannot supply a countersequence for the full interval count.

[entropy exchange](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_exchange/README.md) · [entropy distance](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_distance/README.md) · [entropy stability](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_stability/README.md)

## 27 · Adjacent lengths

**Partial** · Asymptotic

*Original test* — Remove the preprint dependence, name an index or prove a full limit.

Published inputs give one fixed but unnamed j in 3–4096 with arbitrarily long power windows of small rⱼ/rⱼ₊₁. A distinct formal theorem obtains divergence of the additive gap for some fixed index in that range at all sufficiently large lengths.

**Boundary** — The shorter 3–64 range uses a preprint. Neither an explicit index nor all-length decay of the ratio follows. The two existential indices can differ.

[adjacent windows](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/adjacent_windows/README.md) · [power profiles](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/power_profiles/README.md) · [persistent gap km/Complete.lean](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/Complete.lean)

## 28 · Countermodels and tests

**Partial** · Asymptotic

*Original test* — Formalize the ramp obstruction and isolate a condition excluding it.

The rounded comparison sequence has normalized doubling cluster interval [2^(−1/100),1]. Given growth hypotheses the criterion tests limsup f(n)f(4n)/f(2n)² ≤ 1. A separate two-power study asks for vanishing signed means.

**Boundary** — The ramp is an abstract comparison. No failure for actual progressions or universally minimal extra axiom follows. A formula for the true maximum remains open.

[angle28](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle28/README.md) · [order criterion](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/order_criterion/README.md) · [mesh barrier](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/mesh_barrier/README.md)

### What the verdict totals mean

The 21 research items yielded three met milestones (20, 21, 23), one refuted target (14), two conditional comparisons (9, 10), two draft arguments (12, 15), four open targets (18, 22, 25, 26) and nine partial results (8, 11, 13, 16, 17, 19, 24, 27, 28). The first seven items concern dissemination and verification and stay outside that denominator.

A target can have a meaningful negative result. The 8/21 guess fails for intervals. A target can also combine an exact answer with an open component. At 17 sites the order-two result is exact, but its asymptotic value is unknown. The assessment therefore keeps item 13 partial.

### What the quantities count

| Symbol | Meaning |
|---|---|
| rₖ(N) | Largest subset of an interval of N integers without k-term progressions of positive step |
| βₖ(D) | Limiting density when only positive steps at most D are forbidden |
| sₖ(N) | Size of the smallest inclusion-maximal progression-free subset |
| L and SA | Moment and linear relaxations under the conventions of the linked proofs |
| Λ | Exponential growth rate for cap sets in powers of the field of three elements |

This dossier accompanies the comparative review by the 0thernes research program, directed by Alexander Stephen Donahue. AI assistance was used to collate, check and write the review. The evidence links identify the individual authors and prior contributions. Unrefereed, 12 December 2026.


# Public questions and source runs

These are time-stamped observations of the pinned repositories. A closed issue is a workflow state. It can record a handoff, a bounded result, or a resolved question. An open issue can contain stronger information than a completed build.

## erdos-142-atlas

- [Open · 13](https://github.com/0thernes/erdos-142-atlas/issues/13) — RC74F2 · When can two missing fibres contribute to the same product?
- [Open · 12](https://github.com/0thernes/erdos-142-atlas/issues/12) — Prime transversals · Independently verify the exceptional extremizer counts
- [Open · 11](https://github.com/0thernes/erdos-142-atlas/issues/11) — Five-term construction · Can correlated prefixes retain more than three fifths?
- [Open · 10](https://github.com/0thernes/erdos-142-atlas/issues/10) — ET16F2 · Does the inverse-density error of the triple cutoff tend to zero?
- [Open · 9](https://github.com/0thernes/erdos-142-atlas/issues/9) — Angle 28 · Can the three-scale ratio exceed 1 by a fixed amount infinitely often?
- [Open · 8](https://github.com/0thernes/erdos-142-atlas/issues/8) — SP-46 · Can a single infinite 3-AP-free set beat the quarter bound in liminf?
- [Open · 7](https://github.com/0thernes/erdos-142-atlas/issues/7) — SP-34 · Does every interval satisfy 4r₃(2N) ≥ 5r₃(N)?
- [Closed · 6](https://github.com/0thernes/erdos-142-atlas/issues/6) — Erdős 142 / Behrend constant: reflection-doubling bounds and a rational two-state tower refinement
- [Closed · 5](https://github.com/0thernes/erdos-142-atlas/pull/5) — Lean: sorry-free proved modules, Szekeres bound for every n, text hygiene scan
- [Closed · 4](https://github.com/0thernes/erdos-142-atlas/pull/4) — Correct the paper series and add Elsholtz-Roth to its frontier tables
- [Closed · 3](https://github.com/0thernes/erdos-142-atlas/pull/3) — Register the Elsholtz-Roth lower bound and bring the registers up to 1 December
- [Closed · 2](https://github.com/0thernes/erdos-142-atlas/pull/2) — Publish the multi-system research dossier on GitHub Pages
- [Closed · 1](https://github.com/0thernes/erdos-142-atlas/pull/1) — Record the Linux Lean replay and the 1 December literature delta

## erdos-142-frontier-dossier

- [Open · 8](https://github.com/0thernes/erdos-142-frontier-dossier/issues/8) — WD12F3 · Connect finite-prefix attainment to the real limsup in Lean
- [Open · 7](https://github.com/0thernes/erdos-142-frontier-dossier/issues/7) — Prime-length mixed thresholds · Connect the Lean lemmas to the full upper bound
- [Open · 6](https://github.com/0thernes/erdos-142-frontier-dossier/issues/6) — Five.five_bound · Formalize the optimization of the five-term inequality
- [Open · 5](https://github.com/0thernes/erdos-142-frontier-dossier/issues/5) — Relative asymptotics for triples · Can both signed power errors have mean zero?
- [Open · 4](https://github.com/0thernes/erdos-142-frontier-dossier/issues/4) — Torus grid · Can a reducible line have fibre sizes 19, 18, 18?
- [Closed · 3](https://github.com/0thernes/erdos-142-frontier-dossier/issues/3) — SP-34 · Verify the three interval extremum definitions agree in Lean
- [Open · 2](https://github.com/0thernes/erdos-142-frontier-dossier/issues/2) — Interval splits · Determine the smallest additive constant when the density-drop coefficient is 14
- [Closed · 1](https://github.com/0thernes/erdos-142-frontier-dossier/issues/1) — SP-35 · Formalize the remaining Kelley–Meka upper bound for triples

## Workflow observations

The rows below use only the three commits in the corpus index. Multiple triggers may run the same workflow.

| Repository | Run | Observed state |
|---|---|---|
| atlas | [grok-novelty-gate · 48973990065](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973990065) | success |
| atlas | [grok-papers-check · 48973989948](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973989948) | success |
| atlas | [grok-lean-core · 48973989976](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973989976) | success |
| atlas | [grok-lean-mathlib (optional) · 48973989972](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973989972) | success |
| atlas | [grok-novelty-gate · 48973780306](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780306) | success |
| atlas | [grok-papers-check · 48973780365](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780365) | success |
| atlas | [grok-lean-core · 48973780370](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780370) | success |
| atlas | [pages · 48973780329](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780329) | success |
| atlas | [Complete dyadic blocks · 48973780332](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780332) | success |
| atlas | [ci · 48973780352](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780352) | success |
| dossier | [Complete dyadic blocks · 48973785493](https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/48973785493) | success |
| dossier | [CI — Lean 4.35.0, Zero-Unsafe Rust, Cross-Platform Parity & Provenance · 48973785521](https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/48973785521) | success |
| ten | [CI · 48939822565](https://github.com/0thernes/erdos-142-ten-frontiers/actions/runs/48939822565) | success |

# Interval bounds and priority audit

**12 December 2026 · Fixed k ≥ 3 · Integer intervals · Follow-up to the literature chapter**

**Verdict.** The search found no stronger directly comparable calculation than the project’s proposed fixed-tower threshold, and no independent certification of the entire argument. Using the rate reported for the same witness, the difference in the binary coefficient is about **0.00000008724**. The five-term gain of **1.77345%** compares two constructions in the same project. No worldwide ranking follows from either comparison.

The [12 December registry snapshot, entry 142](https://github.com/teorth/erdosproblems/blob/aa28384f2d466afbbd8b615f5d867517958f97e2/data/problems.yaml#L2622-L2639) lists the problem as open. The entry’s status date is 31 August 2025. A snapshot taken today need not reflect a fresh assessment of every 2026 manuscript. The database also records a [formal question](https://github.com/google-deepmind/formal-conjectures/blob/26633558c2ae9571bcfbe754c0ec0f0d2f21cb22/FormalConjectures/ErdosProblems/142.lean). That template leaves the answer to be supplied.

## Comparison rules

Let rₖ(N) be the largest size of a subset of [1,N] containing no k-term arithmetic progression with positive difference. Write L = log₂ N and D = log₂(N/rₖ(N)). An eventual construction with density at least 2^(−(C+o(1)) L^β) gives an upper estimate on D. Its natural-log coefficient is C(ln 2)^(1−β). A smaller coefficient improves this lower bound at fixed β. The [4c definition and benchmark table](https://github.com/teorth/optimizationproblems/blob/b722cb9a4c2be0b59fc336291be9da67b2c5f676/constants/4c.md#L3-L27) use limsup D/√L for triples. They give zero as the only known lower bound on that optimum. The upper bounds on density below point in the opposite direction.

## Upper bounds on density

| Population | Source check | Decision |
|---|---|---|
| Three terms | [Kelley–Meka](https://arxiv.org/abs/2302.05537v6) and [Bloom–Sisask, Theorem 1](https://arxiv.org/pdf/2309.02353#page=1) give powers 1/12 and 1/9 in exp(−c(ln N)^β). [Raghavan v3, Theorem 1.4](https://arxiv.org/pdf/2603.27045v3#page=2) states exp(−c(ln N/ln ln N)^(1/6)). | Use Raghavan as a manuscript benchmark with the auxiliary-lemma warning below. Its sharper theorem statement governs the comparison. |
| Four and longer | [Green–Tao](https://arxiv.org/abs/1705.01703v3) give O((ln N)^(−c)) for four terms. [Leng–Sah–Sawhney on five terms](https://doi.org/10.1017/S0305004124000264) appeared in 2024. Their [general paper](https://arxiv.org/abs/2402.17995v2) gives Oₖ(exp(−(ln ln N)^cₖ)) for fixed k ≥ 5. | Keep these baselines separate from the stronger 2026 manuscript claim. |
| Every fixed k ≥ 3 | [OpenAI’s September paper](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf) states Cₖ exp(−cₖ(ln N)^εₖ) with positive constants. At the [5 December repository revision](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/README.md), the [Lean definition](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L42) and [conclusions](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L26-L39) still have C exp(−c(ln ln N)^(1+η)). | The [selected comparison](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/159.md) concerns the reciprocal-sum consequence. The repository attributes the work to an unnamed internal model. The stronger quantitative claim remains a separate proof obligation. |

**A second text for the sixth-root estimate.** Rushil Raghavan’s [UCLA dissertation, 27 May 2026](https://escholarship.org/uc/item/3f10x5g1) repeats the stronger exponent in [Theorem 3.1.4](https://escholarship.org/content/qt3f10x5g1/qt3f10x5g1.pdf#page=52). It also repeats the disputed convolution formulation in [Theorem 3.4.9](https://escholarship.org/content/qt3f10x5g1/qt3f10x5g1.pdf#page=74), corresponding to [v3, Theorem 4.9](https://arxiv.org/pdf/2603.27045v3#page=19). The source [Schoen–Sisask, Theorem 5.1](https://arxiv.org/pdf/1408.2568#page=12) controls differences in kT−kT. These versions share the same argument. The thesis therefore supplies no independent repair. The [project’s P9 proposal](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/README.md) needs review of the downstream applications.

**Two leads excluded.** The [Zenodo tombstone](https://zenodo.org/api/records/24643030) returned HTTP 410 with a retraction dated 2 December. The surviving [aiXiv index](https://aixiv.online/abs/2611.03316) for Berke Can Kıral’s proposed removal of the logarithmic loss cannot reinstate that bound. A [separate transverse-energy investigation](https://github.com/thatnealpatel/proofs/issues/62) explicitly leaves its needed estimate open. Its conditional reduction supplies no new unconditional upper exponent.

## Construction benchmarks and who did what

1. **Published catalogue versus active research.** The [12 December 4c snapshot](https://github.com/teorth/optimizationproblems/blob/b722cb9a4c2be0b59fc336291be9da67b2c5f676/constants/4c.md#L15-L21) ends with Kawane’s starred 2.5856858564, following [Elsholtz–Roth’s tower](https://arxiv.org/abs/2611.40206) and later refinements. Several public repositories contain smaller proposed thresholds. The catalogue alone would substantially exaggerate the project’s incremental advantage.
2. **An additional verification record.** Danil Pokulevskii’s [11 December C-96 port](https://github.com/555tery/palomar-formalization/blob/8ec30758cead60a42d72e5df17a99152e5d128c9/README.md) identifies his AI-assisted 73/250 construction and links a [successful Palomar verification run](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/48825081218). This checks the older threshold 2√log₂(250/73) ≈ 2.665303. The author distinguishes the prior run from the corrected submission and reports no independent human review. Its scope excludes the later two-state result.
3. **A direct four-term comparator.** [Dylan Strijker’s manuscript](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L126-L154) reports C₃ < 2.50735 in Lean. Its separate four-term construction uses a rate of 0.580036 to give C₄ < 2.50725. The [verification notes](https://github.com/dhrstrijker/roth-cone-tower-diamond/tree/3eafa7520bcba2c56e42603ef81edb311c1f1283) also claim C₃ < 2.50725 using the same operator. The sharper estimates depend on the written argument and exact rational Python checks. [Strijker’s disclosure](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L478-L480) credits AI assistance with exploration, checking, writing and Lean.
4. **The closest shared construction.** [Deldor14’s geometry](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md) underlies [Pokulevskii’s displacement and witness](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367). [Pokulevskii’s request](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586043826) discloses substantial AI participation. [Deldor14’s authorized AI assistant](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) reports reducing the interpolation allowance from 20 to 18 on 10 December. The comment gives the exact rate 679229575/1170057365 and the strict bound C < 2.505367167. For that rate, the [project’s separate calculation](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/report.txt#L16-L18) places B(λ) = √(8 log₂(1/λ)) between 2.50536716689681740 and 2.50536716689681741. Rounding to 2.50536716690 gives the same-witness benchmark in the paper. The extra decimal places come from evaluating the earlier rate.
5. **The project’s narrower claim.** [Donahue’s study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/README.md) uses corrections to that witness to bound the supremum of the untrimmed volume roots at the fixed displacement between 0.58050965794 and 0.58050965873. The smaller rate gives B ≈ 2.50536707966. The larger rate limits further improvement within this model. The [Lean file](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Certificate.lean) requires operator hypotheses. The [AI-assisted manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Envelope.tex) supplies the continuous estimates, geometry and integer passage. Numerical replication shares those assumptions.

## Five through sixteen terms

[O’Bryant, Corollary 1](https://arxiv.org/pdf/0811.3057v3#page=2) gives s · 2^((s−1)/2) at β = 1/s, where s = ⌈log₂ k⌉, with a power of L in the prefactor. [Hunter, §5.2](https://arxiv.org/pdf/2401.16106v3#page=11) already describes a fractional improvement for general lengths. No explicit competing coefficient for each row was located there. Consequently the [project’s table](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/paper.tex) measures gains against a named formula. It does not establish first improvement or best possible constants.

For k = 5 the [constant-weight manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/FiveTerms.tex) reduces the binary coefficient at β = 1/3 from 6(log₂(12/7))^(1/3) ≈ 5.51744584 to 6(log₂(5/3))^(1/3) ≈ 5.41959693. The comparison with O’Bryant’s 6 yields 9.67338%. Both percentages refer to the leading coefficient. The [acknowledgments](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/FiveTerms.tex#L377-L381) name Donahue’s use of Codex agents in the search, argument, formalization, checks and writing. Finite formal results leave the asymptotic optimization to the paper.

## Counting all valid subsets

Write Iₖ(N) for the number of progression-free subsets of an interval of length N. [Balogh, Liu and Sharifzadeh](https://arxiv.org/abs/1605.03172) bound log₂ Iₖ(N) by O(rₖ(N)) along an infinite sequence. [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) give that order bound at every length for k ≥ 3 and obtain the sharper equivalent log₂ Iₖ(N) ∼ rₖ(N) along an infinite sequence for k ≥ 5.

The [27 November preprint credited to Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) claims this equivalent for each fixed k ≥ 3 on a set of lengths of logarithmic density one. Pollard directed the project. The disclosure credits Codex and collaborating AI agents with developing the proof and drafting the paper. [Tianchi Yang’s manuscript](https://github.com/tianchi-yang/tianchi-yang.github.io/blob/ed337de7f734c1159af4c79864a0122cf1dc4fc6/papers/counting-sets-without-arithmetic-progressions.pdf) states the equivalent on one such set of lengths common to all k ≥ 3. Logarithmic density weights each length by its reciprocal. Exceptional lengths may remain, and the formula still contains the unknown rₖ(N).

**Search limits.** This pass revisited primary papers and repository revisions, searched the web and public GitHub issues and commits for Roth, Raghavan, Behrend 4c, two-state towers, the numerical thresholds, Rankin, Hunter and five-term improvements, and reread the public discussion through the 10 December allowance refinement. The live registry webpage remained inaccessible, so the status check used its repository. Search omissions, unindexed work and subsequent changes remain possible. This is a comparison of source statements and proof scope. It adds no mathematical result, fresh kernel replay or priority certification.

# Finite extremal results against outside evidence

**12 December 2026 · Source and statement audit** of the [short paper](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/paper/Frontier.tex) and [finite chapter](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/Finite.md). This assessment checks attribution, scope and supporting records. No new theorem, native search or independent referee report is claimed here.

**The strongest candidate advance is the upper bound of 70 in affine three-space over five elements.** The lower construction was public years earlier. The closest later external submission located gives 72. The project reports an exhaustive exclusion at 71. Acceptance of that computation would close the remaining two-point interval. The narrower bounded-step comparison also holds against its stated baseline. For ordinary intervals the endpoint records below belong to earlier contributors.

## What changed in affine space?

A line here contains all five points of a nonconstant affine progression. Its complement condition requires a blocker to meet every line. The translation between maximum and minimum uses the same 125 points throughout.

| Dated record | Line-free maximum | Minimum blocker | Verification boundary |
|---|---:|---:|---|
| Elsholtz, Führer, Füredi, Kovács, Pach, Simon and Velich, [Theorem 1.5](https://link.springer.com/article/10.1007/s10998-024-00617-x), 4 January 2025 | 70–73 | 52–55 | [Figure 4](https://arxiv.org/pdf/2310.03382v2#page=15) supplies the example. The authors exclude 74. |
| Gemini Carbon directed by Justin Bronder, [ProofXiv submission](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd), 7 December 2026 | 70–72 | 53–55 | The manuscript reports a parity argument and weighted line–plane incidences excluding 73. The platform showed C1, accepted for checks, at inspection. |
| Alexander Stephen Donahue, [project manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five/paper.tex), 11 December 2026 | 70 claimed | 55 claimed | Different weights and two computational searches exclude a 54-point blocker, conditional on complete coverage and correct execution. |

**Citation details.** The [companion repository](https://github.com/Aargau/r5-f5-3-upper-bound) dates *An Elementary Proof of r₅(𝔽₅³) ≤ 72* to 6 December. The 7 December date refers to submission. The later manuscript is *The maximum size of a line-free set in affine three-space over five elements*. It lists Donahue as author and explicitly credits assistance by OpenAI Codex agents with the reduction, implementation, formal checks and writing.

**What could change the conclusion?** The [formal record](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/formal/README.md) covers a lower witness, a coordinate transformation and arithmetic implications. The [two](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/search.txt) [searches](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/cross.txt) have different counts and overlapping coverage. Both rely on the same geometric reduction. Orbit counts test the sizes of the lists. They cannot establish by themselves that every equivalence class was represented. The [positive control](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/positive.txt) prints the same completion twice. Its two surviving leaves describe one example. A missed class would undermine the exclusion. A valid set of 71 would refute it. An earlier proof of 70 would change the credit assessment.

**Other groups are pursuing different targets.** [Kovács](https://arxiv.org/abs/2605.23437v2) improves a construction as the prime varies. A [November submission by the operator bay](https://proofxiv.org/papers/a227998f-c32d-4ead-b321-9aadc1762dd1) reported examples of 227 and 1,010 points for primes 7 and 11. Its machine checks and the platform’s negative review of that version are separate outcomes. A [December submission by Gemini operated by go6602](https://proofxiv.org/papers/73f03902-2c09-4925-9572-57ea8d6b67bf) reports 228, 1,020 and 1,752 points for primes 7, 11 and 13, with platform verification dated 10 December. These supply lower bounds in larger spaces. None excludes a 71-point example at prime 5.

## Ordinary intervals and the attribution of 43 points

On 12 December all four live OEIS numerical files matched the SHA-256 values in the [stored extract](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/oeis.json). A separate read of the linked construction files checked each final listed support by scanning every positive step and admissible start. Each had its stated size and zero forbidden progressions. These checks verify the lower examples. The upper endpoints below are tabulated values.

| Progression length | Last numerical entry | Last explicit set in the separate construction file |
|---:|---|---|
| 3 | [43 at 211](https://oeis.org/A003002/b003002.txt) | [43 at 209](https://oeis.org/A003002/a003002.txt), also usable at 211 and 212 |
| 4 | [58 at 142](https://oeis.org/A003003/b003003.txt) | [58 at 142](https://oeis.org/A003003/a003003_1.txt) |
| 5 | [67 at 115](https://oeis.org/A003004/b003004.txt) | [67 at 115](https://oeis.org/A003004/a003004.txt) |
| 6 | [95 at 147](https://oeis.org/A003005/b003005.txt) | [95 at 147](https://oeis.org/A003005/a003005.txt) |

The files credit these final examples to **Fausto A. C. Cariboni in 2018**. For the longer progressions they also credit earlier ranges to Wagstaff and [Shao, Deng, Liang and Xu](https://www.sciencedirect.com/science/article/pii/S0022000011001024). Subtracting two from every coordinate in the [retained Ergezer example](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/evidence.json) puts it in the same 209-site interval as Cariboni’s. They share 42 points. Cariboni has 142 where Ergezer has 154. Credit the earlier lower bound and the later specific example separately.

**At 212 the evidence still supports 43–44.** [Ergezer’s paper](https://arxiv.org/abs/2606.04016) describes a difficult residual search. The [later campaign archive](https://zenodo.org/records/21413746) reports proof chains for 20 audited cases. A different collection has 6,045 solver closures without proof logs out of 6,071, with 26 unknown. The archive explicitly disclaims a complete proof. Closing all 26 alone would still leave a verification obligation for the other cases. At 365, the [neighborhood exclusions](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/attack18/README.md) concern overlap with a designated seed. The full interval problem permits unrelated sets.

## Bounded steps and the denominator of the comparison

[Raff and Zeilberger, pages 1–2](https://arxiv.org/pdf/0907.2831v2#page=2) fix the maximum step D before taking the interval length to infinity. Their α is the chapter’s β. The table is in the **2009 preprint**, published in **2010** according to the [authors’ page](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/szemeredi.html). That page also describes an August 2024 supplement of repeating words for three terms through D = 13, skipping 12. Such words give lower constructions.

For k from 3 through 10, the respective last printed cutoffs are 17, 8, 5, 5, 5, 4, 4 and 4. In particular, the six-term entry at D = 5 is 22/30. The [original receipt](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/receipt.json) and [supplement](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/finite-check/supplement.json) together document 226 pairs against 52 printed pairs, an increase of 174. The figure 4.35 compares table sizes. The 226 cells share 59 constant ranges, so this multiplier measures neither distinct discoveries nor progress toward an asymptotic for unrestricted intervals.

**Search limits.** The public search used line-free and blocking-set formulations, affine and field notation, the competing authors and platform records, arithmetic-progression sequence numbers, the 212-site campaign, bounded differences and repeating words. It located no outside exact 70 or complete 212-site closure. The [public problem listing](https://proofxiv.org/problems/large-line-free-sets-in-f-p-3-for-small-primes-p) and [independent tracker](https://aiproofwatch.com/problems/line-free-sets-in-three-dimensional-space-over-five-elements) are discovery aids. Their inclusion criteria and update timing differ. Unindexed work, unpublished manuscripts and future revisions could alter the comparison. Worldwide priority remains unverified.

# What the public Lean and AI records establish for Erdős #142

**Public evidence review · 12 December 2026**

**The main problem remains open in the records reviewed.** The most instructive apparent solution passed a Lean check. Its author disclosed that it enumerated the original search space. The platform then separated formal acceptance from mathematical resolution. A second finding goes in the other direction. Two files from the 0thernes Ten Frontiers project still match their registered digests even though the project has since changed its Lean version.

## What would settle the question?

[Erdős in 1980, pp. 91–92](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=3) used the smallest cardinality forcing a progression. That threshold is one above the largest progression-free cardinality used here. [His 1981 account, §II.1](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4) asks first about triples and then about general length. For fixed k ≥ 3 the modern target is an independently informative function fₖ(N) with rₖ(N)/fₖ(N) tending to one. The set consists of N consecutive integers and the progression has positive step. A constant-factor estimate, a vanishing density or a finite maximum answers a different question.

[Google DeepMind’s Formal Conjectures file at 2f313cb](https://github.com/google-deepmind/formal-conjectures/blob/2f313cb05af25fe66b01b2e665291b4dd89dd345/FormalConjectures/ErdosProblems/142.lean) contains four challenges. The general equivalent, the equivalent for triples and the order-of-magnitude variant all have blank answers. The fourth target, `variants.lower`, specifies the upper estimate rₖ(N) = o(N/log N) for k > 1. All four proof bodies contain placeholders. The main Lean declaration quantifies over every natural k, broader than the nontrivial range above. The [12 September correction](https://github.com/google-deepmind/formal-conjectures/commit/7f64240c3d8ba56697f5f4f0f73b411982e0ac55) explains why older descriptions using Θ for the main question can mislead.

## How an accepted proof left the question open

On 28 November, [richardsondx’s submission](https://github.com/lefttosolve2/open-math-agents/pull/14031) used a logarithm of a weighted sum over all progression-free subsets. The contributor disclosed that taking the floor recovers the exact maximum. [Left to Solve’s review](https://lefttosolve.com/p/Erdos142.erdos_142) records a successful Lean check and classifies the formal target as mis-stated. It credits the contributor and lists Codex, OpenAI and Google model assistance. The submission provides an exhaustive encoding. It gives no independent prediction of growth.

Three records show the danger of copying a site’s status label. [Prove2Me’s September listing by Zexuan Liu](https://prove2.me/theorems/69f669e4-4854-4e52-b36a-667049c5b82b) displays the little-o target with a proof placeholder. [Left to Solve’s variant page](https://lefttosolve.com/p/Erdos142.erdos_142.variants.lower) now treats it as an existing result awaiting formalization on that platform. The [separate three-term question](https://lefttosolve.com/p/Erdos142.erdos_142.variants.three) still seeks a relative equivalent. These labels concern different dates, declarations and acceptance procedures.

## Compare like with like

| Contributor or library | Evidence inspected | Scope |
|---|---|---|
| Mathlib contributors | [Roth number definition](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/Additive/AP/Three/Defs.html), [Roth’s theorem](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/Additive/Corner/Roth.html) and [Behrend’s bound](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Combinatorics/Additive/AP/Three/Behrend.html) | The interval starts at zero. For triples the library proves density tending to zero and a lower bound N exp(−4√ln N). The 4 is an explicit library constant, unsuitable as today’s best construction benchmark. |
| Gabriel Dahia | [Palomar record for density Hales–Jewett and Szemerédi](https://data.palomar-registry.org/entries/PALOMAR-2026-09-06-000005-v1.json) and [random differences](https://data.palomar-registry.org/entries/PALOMAR-2026-10-22-000029-v1.json) | The first formalization gives eventual progression containment for every fixed positive density and k ≥ 3, using the proof of Dodos, Kanellopoulos and Tyros. The second restricts allowed differences randomly. Neither supplies the requested equivalent. |
| OpenAI | [Manuscript, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf), [Lean model](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L42), [conclusions](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L26-L39) and [comparator scope](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/159.md) | The manuscript’s exponential saving uses a positive power of ln N. The library theorem uses a power greater than one of ln ln N. The selected comparator checks the divergent reciprocal-sum consequence. A citation to the comparator alone establishes neither displayed rate. |
| 555tery | [Cairn Commons C-58](https://cairn-commons.com/claims/C-58), [later Lean target](https://github.com/555tery/quandle-orbit-series/blob/b5741cbf519bfdd39a075be5c543ffe9eed05ffa/lean/QuandleResearch/Proofs/Erdos142/Geometry.lean#L1754) and [Optimization Problems 4c](https://teorth.github.io/optimizationproblems/constants/4c.html) | The earlier 73/250 construction gives an eventual lower bound for triples. Cairn’s live page attributes verification to review and retains a failed machine run set aside for a toolchain mismatch. These are different forms of evidence for the same contribution. The 4c label concerns triples. |

## A finite result missing from a search confined to interval tables

[Igor Silva’s manuscript dated 1 December](https://hexagonmath.org/pdf/2612.00512v1#page=1) reports a maximum of **31** for four-term progression avoidance modulo 101, with 16 affine classes of maximizers. [Hexagon posted version 1 on 5 December](https://hexagonmath.org/2612.00512v1). Its provenance statement credits Silva with initiating the work during the Left to Solve marathon and identifies Codex assistance in the arguments, implementation, computations and writing. The [aiXiv listing](https://aixiv.online/abs/2612.02282) indexes the same work. See the [reproduction section](https://hexagonmath.org/pdf/2612.00512v1#page=6) for the checks. Lean covers representative checks and an implication from a complete register. A C++ checker handled the full register. The paper explicitly leaves full kernel replay open.

One representative fits inside [0,75]. The modular condition also rules out progressions that wrap around modulo 101. The [OEIS interval sequence](https://oeis.org/A003003) lists **35** at N = 76 in its [data table](https://oeis.org/A003003/b003003.txt). The four-point difference reflects the choice of comparison. The 31-point construction attains the claimed modular optimum and falls short of the listed interval value.

## How far the 0thernes registration travels

At Palomar revision 2558, the exact-repository queries for [Ten Frontiers](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-ten-frontiers), [Atlas](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-atlas) and [Dossier](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-frontier-dossier) returned one, zero and zero entries respectively. These are dated search observations. [Palomar’s documentation](https://palomar-registry.org/about) separates mechanical proof checks from automated editorial assessment.

[PALOMAR-2026-12-07-000031 v1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-07-000031-v1.json) credits Alexander Stephen Donahue with formalizing six statements drawn from work by Sabatini, Csajbók and Nagy, Karingula and Lovett, and Elsholtz and Roth. It records Lean 4.35.0 at e7743b1, with con-ron and nanoda named in the verification record. The [later toolchain](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/lean-toolchain) is Lean 4.36.0.

For both later files below, restoring LF line endings reproduced the recorded Git blob IDs. Their SHA-256 values match the registry’s challenge and solution digests in full.

| Later file at 3052834 | Bytes | SHA-256 prefix |
|---|---:|---|
| [PalomarChallenge.lean](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/PalomarChallenge.lean) | 9,726 | `27752537b1a59076` |
| [PalomarSolution.lean](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/PalomarSolution.lean) | 19,980 | `75927481eff2e9aa` |

That comparison establishes continuity of these two files. The registration applies to the earlier project revision and excludes the later capacity study. No new Lean builds or source searches over mathematical objects were run for this note. This was a targeted public-source review, without a claim to exhaustive coverage or priority.

# Which public repositories change the comparison?

**GitHub sample · 12 December 2026** · [Search the records](https://0thernes.github.io/erdos-142-state-of-the-frontier/#publicmap) · [Download the data](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/v1.4.0/data/publicmap.json)

Five public repository searches used “erdos-142”, “Erdos 142”, “Erdős” with “142”, erdos142, and “progression-free” with “Behrend”. The searches returned 21, 20, 16, 7 and 0 results respectively. Deduplicating by repository left G01–G24. Seven further sources came from the literature and project references. The index keeps false matches, forks and our own work visible so that readers can audit the denominator. The dates below belong to commits in UTC. The selections are a snapshot, not a count of mathematicians or independent results.

Read the two halves of each finding together. A repository can advance a proof technique without changing a numerical record. For example, G02 reaches further than our project on formal triple upper estimates. G04 asks a narrower analytic question. Neither gives the unknown asymptotic equivalent.

## Screened projects · 01–06

| Source and date | Finding and limit |
|---|---|
| [G01 · jmullings/ERDOS_142](https://github.com/jmullings/ERDOS_142) · No commit | **No tip** · No default-branch commit was available. No proof or negative result inferred from an empty listing. |
| [G02 · chaplinkyle/erdos142-lean](https://github.com/chaplinkyle/erdos142-lean/blob/9a479135173f2a5ca7362db35bcd73635e5c2220/README.md) · 2026-12-08 | **Upper bounds** · Reports a Lean route to the triple upper exponents 1/12, 1/9, 1/7 and 1/6 with a log-log loss at the last step. A stronger upper-bound program than the project’s interval growth comparisons. The underlying rates belong to the cited authors. |
| [G03 · dhrstrijker/erdos-142-d4-block](https://github.com/dhrstrijker/erdos-142-d4-block/blob/ee2f77f47e4a74830e7e43e2b83f66dc86581ffa/README.md) · 2026-11-30 | **Construction** · An 18-cell torus block in dimension four and a Lean lower bound for triples. Dimension four does not mean a progression of length four. See G21 for the later tower. |
| [G04 · Zamirk/density-threshold-lean](https://github.com/Zamirk/density-threshold-lean/blob/3dc77e09d74bd546519416d63269efd980892eb8/README.md) · 2026-12-12 | **Reduction** · Formalizes a sharp threshold for a real-variable implication in the lower variant. A combinatorial count hypothesis is still needed before the density estimate applies. |
| [G05 · jaredwilder/erdos-close-campaigns](https://github.com/jaredwilder/erdos-close-campaigns/blob/20d694d31953ed2c5de1174cf0efcdf5cae6700c/README.md) · 2026-09-18 | **Finite computation** · Reports exact Roth numbers at 14 and 15 and a product lemma in Lean. Credit the formalization separately from discovery of these finite values. |
| [G06 · 0thernes/erdos-142-state-of-the-frontier](https://github.com/0thernes/erdos-142-state-of-the-frontier/blob/23e022e8dcaf09fef3ccd245447282ae5c0a9c30/README.md) · 2026-12-12 | **Project** · The previous comparison edition, 1.2.0, is the baseline for these corrections. Self-reference supplies no outside validation. |

## Reductions, proofs and finite work · 07–14

| Source and date | Finding and limit |
|---|---|
| [G07 · mangeshraut712/erdos142](https://github.com/mangeshraut712/erdos142/blob/67f997e1dbe4513f34f4f9f7a5782de130f6d6ae/README.md) · 2026-12-11 | **Correction** · The November correction retains residual identities and withdraws several stronger claims. P12 and the claimed target stay open there. Read the correction before earlier notebook entries. |
| [G08 · csz-2301/erdos142-proof](https://github.com/csz-2301/erdos142-proof/blob/6c4285c596514a7af14504992a4f222ebacb4f6c/erdos142.lean) · 2026-12-08 | **Reduction** · A ProofMesh theorem handles length two on a subsequence and packages a supplied bound into an integer witness for general k. The general estimate appears as an antecedent. This node alone gives no general upper bound. |
| [G09 · mucoucah/erdos142-lower-palomar](https://github.com/mucoucah/erdos142-lower-palomar/blob/0c197dc24d89d414b0843516820da2d273835ba8/Solution.lean) · 2026-11-30 | **Formal bridge** · Thiago Campos connects an OpenAI quantitative theorem to the little-o variant for a logarithmic denominator. A creditable target conversion. It depends on the upstream result and gives no ratio-one equivalent. |
| [G10 · Bush-turkey-labs/erdos142-lean-certificate](https://github.com/Bush-turkey-labs/erdos142-lean-certificate/blob/f544f26b30fc8478bd6f936a73ca6a9344491a72/README.md) · 2026-11-28 | **Construction** · Reports density 38/125 for an unshifted block on a sufficiently fine grid, using CubeJerry interfaces. An explicit discretization threshold can be valuable even when a continuous construction has a better coefficient. |
| [G11 · jaredwilder/erdos142-progression-free](https://github.com/jaredwilder/erdos142-progression-free/blob/5f2849592d7bfaf0fc96eac73e9affabb319dca6/README.md) · 2026-09-18 | **Construction** · Jared Wilder studies mixed-radix transfer, exact levels and finite envelopes. The optimization obstructions concern the chosen architecture. They leave other constructions available. |
| [G12 · 0thernes/erdos-142-frontier-dossier](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/README.md) · 2026-12-12 | **Project** · The companion dossier tracks goals 8–28, including the persistent-gap work. Read together with the Atlas. Shared proofs count once. |
| [G13 · failediea/erdos142-n117-search](https://github.com/failediea/erdos142-n117-search/blob/8ab8fe9cfd8dcef5219e9c571a6466f0e846ec41/README.md) · 2026-11-30 | **Finite computation** · Reports exclusion of 69 points for five-term avoidance on 1–117. Credits the 68-point example to SHIN09-git. The author requests independent checking. Empty final frontiers alone do not establish completeness. |
| [G14 · 0thernes/erdos-142-atlas](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/README.md) · 2026-12-12 | **Project** · The primary Atlas contains the two-state checks, affine search and five-term analysis. A common evidence source for several comparisons. Separate searches can still share a reduction. |

## Constructions, teaching and tools · 15–23

| Source and date | Finding and limit |
|---|---|
| [G15 · oneor11/erdos-142](https://github.com/oneor11/erdos-142/blob/52774d8fc02405727b96866b5fff803b56c6a546/introduction.md) · 2026-09-12 | **Exposition** · An introduction and small-parameter exploration with a subset notebook. Useful for orientation. The introductory aims establish no asymptotic claim. |
| [G16 · 0thernes/erdos-142-ten-frontiers](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/README.md) · 2026-12-12 | **Project** · Ten Frontiers separates comparator theorems from companion modules. An earlier registered revision cannot validate every later file. |
| [G17 · vibemathing/problem-erdosproblems-142](https://github.com/vibemathing/problem-erdosproblems-142/blob/4bce5b6703b5caf95559158e13eb2d9f9a0dd05c/README.md) · 2026-09-08 | **Harness** · A Vibe Mathing research harness packages a problem contract and attempt workflow. The landing document describes tooling. No result credit follows from the repository name. |
| [G18 · vynet-ai/erdos-142-lower-bound](https://github.com/vynet-ai/erdos-142-lower-bound/blob/8bbf4e1b22b171cdcaff902c5b16a23ad574ac8e/README.md) · 2026-11-30 | **Construction** · Vynet’s memory-two tower gives a natural-log coefficient near 2.1550205164, with AI roles disclosed. Equivalent to about 2.5884 in binary units. Compare after conversion, with the same progression length. |
| [G19 · lluiseriksson/erdos-142-ap-free-behrend-barriers](https://github.com/lluiseriksson/erdos-142-ap-free-behrend-barriers/blob/a2dd06b9b2eb44a02b44f56695eedca5195cb76e/README.md) · 2026-12-04 | **Reduction** · Reports Lean proofs for sphere identities, carry-free digits and modular embedding. The embedding has a no-wrap hypothesis. Check the modulus before transferring a witness. |
| [G20 · PalomarArchive/0thernes--erdos-142-ten-frontiers--69a653e0f850](https://github.com/PalomarArchive/0thernes--erdos-142-ten-frontiers--69a653e0f850/blob/e7743b1411dc194a021fafdba294d45f6f43f677/README.md) · 2026-12-07 | **Mirror** · An archive fork of an earlier Ten Frontiers snapshot. Count the snapshot once and preserve its older toolchain in comparisons. |
| [G21 · dhrstrijker/roth-cone-tower-diamond](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/README.md) · 2026-12-02 | **Construction** · The cone-tower project reports C₃ below 2.50735 in Lean and C₄ below 2.50725 by a written and computational argument. The author also applies the sharper operator to triples. The proof methods differ. |
| [G22 · vibemathing/problem-um-ep-142-erd-s-problem-142-c2a5cdac](https://github.com/vibemathing/problem-um-ep-142-erd-s-problem-142-c2a5cdac/blob/70b969443f046c9761649c83006795bf2a66810e/README.md) · 2026-09-06 | **Harness** · A second Vibe Mathing contract for the same numbered problem. A distinct slug is not evidence of a distinct result. |
| [G23 · Pantoria/problem-um-ep-142-erd-s-problem-142-c2a5cdac](https://github.com/Pantoria/problem-um-ep-142-erd-s-problem-142-c2a5cdac/blob/19265ea02171593bef5fa6fe1d7ffa937278e957/README.md) · 2026-09-10 | **Mirror** · A fork carrying the problem harness. No independent theorem inferred from a second copy of introductory material. |

## One exclusion and seven targeted checks · 24–31

| Source and date | Finding and limit |
|---|---|
| [G24 · wilsonwu-ai/sundai-erdos-3](https://github.com/wilsonwu-ai/sundai-erdos-3/blob/ca3cd75e1bc8a62226efdeae41de39de61571931/README.md) · 2026-11-08 | **Excluded** · Sundai Hack 142 is the event label. The mathematics concerns Erdős problem 3. Discard the numeric collision from comparisons of problem 142. |
| [G25 · 555tery/quandle-orbit-series](https://github.com/555tery/quandle-orbit-series/blob/862d518b88cbc6eaad431762b797532d8ace5d12/EXTERNAL_MENTIONS.md) · 2026-12-12 | **Attribution** · Danil Pokulevskii’s external-mentions index links work on prime rows, planar sets and the project’s earlier replay. A route to primary sources. Acknowledgment of a replay establishes neither independence of the construction nor priority for later changes. |
| [G26 · Deldor14/open-math-agents](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md) · 2026-11-29 | **Construction** · Deldor14 supplies the displaced two-state construction at a specific research commit. Use the linked commit. The later default branch sampled here lacks that path. Distinguish the printed coefficient from the rate in the table. |
| [G27 · openai/math](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/159.md) · 2026-12-05 | **Upper bounds** · OpenAI’s family 159 gives the scope of its progression formalization and its designated comparison. Check the manuscript rate, Lean rate and reciprocal-sum target separately. General upper bounds exceed the reach of finite computations here. |
| [G28 · google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9bc65daced6ad17f08f3fada894af359ce75c38b/FormalConjectures/ErdosProblems/142.lean) · 2026-12-12 | **Statement** · Google DeepMind’s formal conjecture file distinguishes the main equivalent from its lower, order and triple variants. Statement placeholders identify obligations. They supply no proof of a solution. |
| [G29 · Aargau/r5-f5-3-upper-bound](https://github.com/Aargau/r5-f5-3-upper-bound/blob/cfe4f2fa250f9c355ac55451b7df5f0675b75b61/README.md) · 2026-12-09 | **Finite computation** · Justin Bronder’s companion repository reports an upper bound of 72 for line-free sets in affine three-space over the field of five elements. The proposed project maximum of 70 would narrow this upper endpoint by two. The lower example was known. |
| [G30 · teorth/optimizationproblems](https://github.com/teorth/optimizationproblems/blob/b722cb9a4c2be0b59fc336291be9da67b2c5f676/constants/4c.md) · 2026-12-12 | **Catalogue** · The 4c table tracks three-term leading coefficients, including LaVerdi and Kawane. A dated catalogue can trail research discussions. Entries and markers must be read with the cited source. |
| [G31 · alexanderlvdi/verified-results](https://github.com/alexanderlvdi/verified-results/blob/43d4da9349df48172f8e8ee591d86e3e241bc62e/README.md) · 2026-12-08 | **Construction** · Alexander LaVerdi reports side-tower and apex-notch certificates, including 2.5857265253. Consult the specific certificate and its claimed coverage. Later related refinements reuse parts of the construction. |

## How to challenge the sample

For a missing result, specify the progression length, ambient group, limiting regime, direction of inequality, logarithm convention and exact source revision. Compare the theorem and its hypotheses with the cited entry. For example, a lower coefficient in natural units can be larger once both coefficients are expressed in base two. A proof harness can also check an implication whose antecedent contains the hard estimate.

Only public metadata and selected documents were inspected for this index. No repository was executed for this comparison. Search ranking, unindexed branches, language, title choice and inaccessible or private sources all affect recall. The linked manuscripts, proof declarations, issue discussions and public platforms in the preceding three chapters are essential additional sources.
