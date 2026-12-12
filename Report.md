# The state of Erdős 142

**12 December 2026 · Comparative research audit · Edition 1.0.0**

Research program directed by [Alexander Stephen Donahue](https://orcid.org/0009-0006-8168-9648), Independent Researcher, Spokane, Washington, with the 0thernes collaboration. This comparative edition was prepared with OpenAI Codex. Source papers retain their own authorship and credit. It is an unrefereed assessment of existing work.

## The shortest defensible verdict

**The strongest case for a lead is an exact finite maximum of 70. The strongest evidence of progress on the actual interval sequence is the combination of uniform growth and a persistent adjacent gap. The largest remaining distance is the one Erdős asked about.** Neither side of the asymptotic estimate meets the other, even at the level of the known powers for triples.

A 70-point example was already known for the affine three-space over five elements. Earlier work bounded the maximum by 73, then a recent manuscript reported 72. The project's exclusion of 71 would settle this particular problem. We reran the primary exclusion and checked the planar inequality separately. This is a substantive improvement over the comparison sources, subject to the mathematical reduction and outside review. It answers a finite incidence question. The same number in a Heisenberg group follows by an explicit change of coordinates, so it earns one entry in this assessment.

The 21 research tasks in the December 8 plan all produced evidence. My assessment finds **three milestones met, one proposed value refuted, nine partial results, two conditional comparisons, two draft arguments and four open targets**. This counts the original objectives once each. It gives no extra votes to multiple implementations of the same theorem. Several important results fall outside those 21 boxes.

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

## Reading guide

Read the interval comparison for the best available scales, then the case studies for the proof boundaries. The finite audit includes independent computations and a comparison to published tables. The portfolio chapter distinguishes the 127-entry research ledger from two problem catalogues. The technical audit reports failures as well as successes. The final dossier records the original tests, verdicts and direct paths to evidence. The companion browser atlas supports exact ID lookup, filters, cutoff witnesses and side-by-side comparisons without a server.

# Where the interval bounds stand

**Literature and attribution audit · 12 December 2026**  
Erdős problem 142 · Alexander Stephen Donahue and the 0thernes research collection · AI-assisted comparative analysis

The clearest numerical improvement within the project is the five-term construction. Its binary coefficient falls from 5.51744584 to 5.41959693 at the same cube-root power. A different contribution for triples puts a very narrow ceiling on further gains from one fixed geometric construction. Compared with the closest external refinement examined, its proposed coefficient improves by less than one ten-millionth. **Neither direction determines the growth law for the extremum.** The following comparisons distinguish mathematical statements, computational evidence and claims of priority.

## What would count as an answer

For fixed k ≥ 3, let rₖ(N) be the largest number of sites one can select from N consecutive integers without selecting a full progression of length k and positive step. Translation makes [1,N] and [0,N) equivalent. The threshold guaranteeing a progression is one greater than this maximum. Erdős asks for an asymptotic formula, first for three terms and then for general k. In modern notation one seeks an independently specified fₖ(N) with rₖ(N)/fₖ(N) → 1. See [Erdős, 1980, pp. 91–92](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4) and [Erdős, 1981, section II.1](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4).

Write L = log₂ N and Dₖ(N) = log₂(N/rₖ(N)). A construction bounds Dₖ from above. A theorem forcing progression formation bounds it from below. In a construction of the form rₖ(N) ≥ N · 2^(−(C + o(1))L^β), a smaller C helps at fixed β. When converting to N · exp(−(c + o(1))(ln N)^β), use c = C(ln 2)^(1−β). The square-root and cube-root conversions differ.

The precision needed for an equivalent is easy to underestimate. An additive error of 1 in Dₖ changes the predicted cardinality by a factor of 2. An additive error growing as log₂ L changes it by a factor of L, even though this error is negligible beside any fixed positive power of L. A relative equivalent for the cardinality demands additive error o(1) in the deficit.

## Upper bounds on the number of selected sites

| Length | Benchmark for rₖ(N)/N | Source and status |
|---|---|---|
| 3 | exp(−c(ln N)^(1/12)), then exp(−c(ln N)^(1/9)) | [Kelley and Meka](https://arxiv.org/abs/2302.05537v6) and [Bloom and Sisask](https://arxiv.org/abs/2309.02353), respectively |
| 3 | exp(−c(ln N / ln ln N)^(1/6)) | [Raghavan, v3, Theorem 1.4](https://arxiv.org/pdf/2603.27045v3#page=2), preprint. This uses the theorem statement, which is sharper than its abstract. Dossier item 24 details the objection to auxiliary Theorem 4.9 and the proposed repair. |
| 4 | O((ln N)^(−c)) | [Green and Tao](https://arxiv.org/abs/1705.01703), a published benchmark for four terms |
| Every fixed k ≥ 5 | Oₖ(exp(−(ln ln N)^cₖ)) | [Leng, Sah and Sawhney](https://arxiv.org/abs/2402.17995v2) |
| Every fixed k ≥ 3 | Cₖ exp(−cₖ(ln N)^εₖ), with positive length-dependent constants | [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf), September 2026 manuscript. The quantitative statement requires separate evaluation. |

**Two source checks change how to read that table.** The [OpenAI formalization scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) identifies the selected theorem as the reciprocal-sum consequence. It concerns infinite sets whose reciprocals have divergent sum. The stronger quantitative inequality in the paper sits outside that selected theorem. Its unspecified εₖ supplies no numerical head-to-head improvement on Raghavan for k = 3.

The [Zenodo withdrawal record for Kıral](https://zenodo.org/records/24643030) identifies 2 December 2026 as the owner's withdrawal date. Both the landing page and its [metadata endpoint](https://zenodo.org/api/records/24643030) returned HTTP 410 with that information. The [aiXiv entry](https://aixiv.online/abs/2611.03316) can still appear in searches. The loss-free 1/6 claim is excluded here. In the [Atlas register](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/BOUND_ZOO.csv), B002 correctly marks it retracted. The older [frontier essay](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/FRONTIER.md) still discusses verification as pending.

For triples the resulting comparison is between a deficit at least of order (ln N / ln ln N)^(1/6), taking Raghavan's preprint as input, and at most of order √ln N from constructions. The gap is in the power itself. In particular, no positive lower bound on the normalized limsup D₃(N)/√L follows from these upper bounds on r₃. A percentage of the conjecture solved cannot be assigned.

## Three terms and the fixed tower

The [Optimization Constants 4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html) takes C₄c = limsup D₃(N)/√L. The catalogue label 4c refers to the **three-term** problem. Reported construction endpoints are upper bounds or proposed upper bounds for C₄c. The table includes distinct levels of verification. Decimals marked approximately are rounded comparisons, with exact expressions or strict thresholds in the sources.

| Source | Binary coefficient | What is being compared |
|---|---|---|
| [Behrend](https://pmc.ncbi.nlm.nih.gov/articles/PMC1078964/) | 2√2 ≈ 2.828427125 | Classical sphere construction |
| [Elsholtz, Hunter, Proske and Sauermann](https://arxiv.org/abs/2406.12290) | 2√log₂(24/7) ≈ 2.666539014 | Two-dimensional blocks |
| [555tery's earlier geometric theorem](https://github.com/555tery/quandle-orbit-series/blob/b5741cbf519bfdd39a075be5c543ffe9eed05ffa/lean/QuandleResearch/Proofs/Erdos142/Geometry.lean#L1754) | ≈ 2.665302779 | Area 73/250. The Lean statement covers every natural-log coefficient strictly above 2√ln(250/73). |
| [Matt Van Horn](https://github.com/mvanhorn/beat-alphaevolve/blob/dbb6979f2f8b2b7424c89ee51ee9296e32f93aa3/c4c_behrend_optimal/BehrendOptimal.lean#L1824) | ≈ 2.650989344 | Optimized two-band family. The linked Lean statement gives eventual bounds for every coefficient above its exact threshold. |
| [Elsholtz and Roth](https://arxiv.org/abs/2611.40206) | < 2.60685 | November 2026 tower preprint |
| [LaVerdi](https://github.com/alexanderlvdi/baku-verified-results/blob/c46e51b3626e2715a30a9e473239b3e1e921883b/17-behrend-apex-notch-25857/PROOF_COMPLETE.md) and [Kawane, v4](https://doi.org/10.5281/zenodo.25081227) | 2.5857265253 and 2.5856858564 | Both starred in the catalogue snapshot, awaiting outside verification |
| [0thernes six-stage affine calculation](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/behrend_4c) | < 2.585685086003 | Different family from the two-state construction, conditional on realization and transfer |
| [Strijker](https://github.com/dhrstrijker/roth-cone-tower-diamond/tree/3eafa7520bcba2c56e42603ef81edb311c1f1283) | 2.50735 and 2.50725 | The first is the reported Lean threshold. The second uses the companion numerical certificate. |
| [Deldor14](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md) | < 2.505367578 | Two-state geometry and earlier displacement, expressed in binary units |
| [Danil Pokulevskii, 555tery](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367) | ≈ 2.505367190516408 | Refined displacement and deterministic witness with rate 0.58050963 |
| [Deldor14's refinement of that witness](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) | ≈ 2.505367166896817 | Replaced the uniform allowance 20 by 18. The reported rate is 679229575/1170057365. |
| [Donahue and collaborators, volume enclosure](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/tower_envelope) | ≈ 2.505367079655070 | Same displacement, corrected witness functions and an upper comparison covering every depth. The integer conclusion remains subject to the written analysis. |

The affine comparison illustrates when a claim of improvement is stronger than a comparison of decimals. The [six-stage study](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/behrend_4c/README.md) reports a lower rate of 0.5603029834 for its schedule and an upper rate of 0.560302961 for Kawane's specific five cuts. Those opposite bounds separate the two recursions by at least 0.0000000224. Comparing only the project five-stage lower certificate of 0.5603029833 with its six-stage lower certificate leaves their actual ordering undetermined. The later [five-stage upper witness](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth5/COMPARISON.md) gives 0.560302983399, so the six-stage rate is higher by at least 10⁻¹². The separation concerns those fixed cuts. Other choices remain possible.

The project presents several checks on the same underlying object. The [symmetric comparison](https://github.com/0thernes/erdos-142-frontier-dossier/tree/f6ebefd506990d4609cb132e982e07fbc30498af/lab/two_state_audit), [one-sided interpolation](https://github.com/0thernes/erdos-142-frontier-dossier/tree/c77eb95f1116bd04d7af00825ad428daea97a708/lab/one_sided), [blockwise bounds](https://github.com/0thernes/erdos-142-atlas/tree/24afb98f3206b024753fc018ef7c3d942b089547/lab/two_sided_tower) and [constant shift](https://github.com/0thernes/erdos-142-atlas/blob/1a2aa3e7d4b928eff0d1d847d4de7de9c08740e2/lab/behrend_issue6_exact/SHIFT.md) document progress on the verification and precision of the operator estimate. They share construction ancestry. The Atlas rows POK61 and TSD4C describe the same external 0.58050963 input.

### Which comparison measures the project contribution

For a per-coordinate volume rate λ the expression is B(λ) = √(8 log₂(1/λ)). Larger rates mean smaller losses. The [volume paper](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/tower_envelope/Envelope.tex) encloses the supremum of V_d(0)^(1/d) over all positive depths between 0.58050965794 and 0.58050965873. The lower endpoint corresponds to 2.08585491481 in the natural-log convention.

| Comparison against B(0.58050965794) | Difference between the displayed expressions | Relative decrease |
|---|---|---|
| Elsholtz and Roth's printed threshold | 0.10148292034 | 3.89293% |
| Kawane's catalogue threshold | 0.08031877674 | 3.10629% |
| Pokulevskii's stated rate | 0.00000011086134 | 0.000004425% |
| Deldor14's improved rate on that witness | 0.00000008724175 | 0.000003482% |

The first two differences include substantial contributions from other researchers and compare printed thresholds. The last two isolate the scale of the numerical refinement. In the same model the full range of B across the reported volume bracket has width about 0.000000003135. Even a perfect calculation of this fixed volume could buy at most that much more through B. Changing the displacement, geometry or transfer could change the comparison.

The [Lean source](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/tower_envelope/Certificate.lean) checks integer data, coverage and induction given the stated operator hypotheses. The paper separately supplies integration estimates, interpolation control, the geometric argument, height construction and passage to integers. Independent scrutiny should start at those interfaces. The upper volume endpoint applies only to this fixed construction. It places no corresponding upper bound on r₃(N).

## Four terms and the change of question

Every four-term progression contains a triple. Thus r₄(N) ≥ r₃(N), and a valid triple construction gives the same lower bound for four terms, with the same conditions attached. Counting this inheritance as a second improvement would exaggerate the contribution. A four-term-specific obstruction in [P11](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/p11_staircase/paper.tex) concerns one choice of digit bands and scalar score. It does not prevent stronger four-term constructions.

The [five-block study](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/five_blocks) instead compares two interval lengths. It gives rₖ(2n) ≥ 3rₖ(n)/2 for every k ≥ 4 and n ≥ 1. Equality at k = 4, n = 2 proves sharpness of this uniform factor over the indicated range. A finite case of equality says nothing about whether the ratio tends to 2. The study leaves a proposed 5/4 factor for triples open.

## Five through sixteen terms

For s = ⌈log₂ k⌉, [O'Bryant's refinement of Rankin](https://arxiv.org/abs/0811.3057v3) gives the coefficient s · 2^((s−1)/2) at power β = 1/s, with an additional factor L^(1/(2s)) and a multiplicative constant in the lower bound. This supplies an explicit numerical baseline. [Hunter, section 5.2](https://arxiv.org/pdf/2401.16106v3#page=11) already announced a positive fractional saving for every k ≥ 3 without specifying its numerical size there. Priority over all prior work cannot be inferred by comparing against O'Bryant alone.

### Why the five-term calculation is substantive

The [earlier digit construction](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/p11_staircase) retains density 7/12 in an outer alphabet and requires every allowed progression to lift coordinate by coordinate. The [constant-weight construction](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/scale_stability/FiveTerms.tex) retains 3/5. Two exceptional wrap patterns have the same positive label cost. Fixing the total label across prefixes forces both to disappear. The price is polynomial in the number of digits. The gain from a denser alphabet is exponential in that dimension.

The precise [Lean declaration Five.five_bound](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/scale_stability/Bound.lean) is a finite inequality. With a positive odd integer u, q = 15u, integers m ≥ 2 and d,t ≥ 0, and q^d ≤ N, it gives

**(9u)^d ⌈m/4⌉^t ≤ (d+1)(tm²+1)(dq²+m^t+1) r₅(N).**

The manuscript optimizes the digit dimensions to obtain a lower bound proportional to N L^(−2/3) · 2^(−C L^(1/3)). A separate concentration argument improves the prefactor to L^(−1/3). Here C = 6(log₂(5/3))^(1/3) ≈ 5.41959692926. The earlier C = 6(log₂(12/7))^(1/3) ≈ 5.51744583787 drops by 0.09784890861, or **1.77345%**. Against 6 the reduction is **9.67338%**. The asymptotic optimization and concentration reasoning are outside the finite Lean theorem.

### Comparison at the same power

The following values were recalculated from the rational densities in [P11's table and iteration](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/p11_staircase/paper.tex). Only the k = 5 row uses the newer constant-weight construction. The two densities govern linear and quadratic lifting. For k ≥ 9 within this table the next density is 1/16. Entries are rounded to six decimal places, so the formulas control any strict comparison.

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

## Adjacent lengths and counting

**Adjacent ratios.** Erdős credits Szemerédi with the question about rⱼ(N)/rⱼ₊₁(N) in the [1980 survey](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4). The [Atlas adjacent-window argument](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/adjacent_windows) gets decay for one fixed, unidentified j on a set of upper natural and upper logarithmic densities one. With Kelley–Meka input the range is 3–4096. Bloom–Sisask reduces it to 3–512 and Raghavan to 3–64. These changes reflect the external input. Upper density one leaves room for long exceptional gaps. The conclusion neither identifies j = 3 nor proves the full-sequence limit for a fixed adjacent pair.

**Counting all sets.** Let Iₖ(N) count every admissible subset. Subsets of a single maximum give log₂ Iₖ(N) ≥ rₖ(N). [Balogh, Liu and Sharifzadeh](https://arxiv.org/abs/1605.03172) obtained an upper bound of order rₖ on infinitely many lengths. [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) obtain that order at every length, and a leading factor 1 + o(1) on an infinite sequence for k ≥ 5. [Jordan Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) report the factor 1 + o(1) for each fixed k ≥ 3 on a set of logarithmic density one.

**An important source update.** [Tianchi Yang's arXiv paper, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) announces the counting result. His [separate twelve-page manuscript, Theorem 1.1](https://github.com/tianchi-yang/tianchi-yang.github.io/blob/ed337de7f734c1159af4c79864a0122cf1dc4fc6/papers/counting-sets-without-arithmetic-progressions.pdf) supplies an argument with relative error Oₖ((ln ln N)²/√ln N) in the exponent on a single set of logarithmic density one common to all fixed k. The companion also gives an all-N comparison involving smaller arguments in Theorem 1.3. This corrects any impression from reading the outline alone that a fuller source is unavailable. Independent verification of that proof remains separate.

**Where the collection adds detail.** The [0thernes coefficient study](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/adjacent_coefficients) examines successive ratios of counts by set size and the location of modes. In the [finite rows](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/interval_shape), all complete triple rows through N = 80 are reported unimodal, even though six of 1,023 neighboring log-concavity tests fail. These failures occur at 58, 59, 63, 64, 65 and 74. Selected larger tails, including 104, are separate evidence. Neither total-count asymptotics nor these finite rows establish universal unimodality.

## The finite-field comparison belongs on its own scale

For cap sets in the vector space over the three-element field, let Λ be the limiting nth root of the largest cap in dimension n. Here a larger lower endpoint is better. [Lu](https://arxiv.org/abs/2611.30110) reports Λ > 2.22920646813. The [4a catalogue](https://teorth.github.io/optimizationproblems/constants/4a.html) lists starred refinements by LaVerdi and Linge to 2.2296357841 and 2.2296496059, respectively. The [0thernes 32-step package](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32) reports a candidate Λ > 2.22965686417 conditional on Lu's alphabet and grouped filling. This is **0.00000725827**, or about **0.00032553%**, above Linge's displayed lower endpoint.

The 32-step synchronization and spectral comparisons use [Linge's gadget](https://github.com/Jacklinge12/capset-capacity-bound/tree/9e6632aea4ba76622e99885651350e9079aebe4c/certs). The [Ellenberg–Gijswijt upper-bound method](https://arxiv.org/abs/1605.09223) gives an upper base around 2.756 in the catalogue. Neither the new candidate nor a lower bound for a relaxation such as a moment program supplies an interval asymptotic. The finite field, an integer interval and a relaxed optimization problem have different feasible sets.

## Verification record for this comparison

- The source audit checked the original problem in Erdős's surveys. The current problem-registry page was inaccessible during this pass. The assessment that the asymptotic remains open reflects the primary literature and project evidence examined. It is not certification by the registry.
- At [Atlas revision 040233e8](https://github.com/0thernes/erdos-142-atlas/tree/040233e8226314ef4a6c9590ff99333e1ed53d73), Python 3.12 replayed [windows.py](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/p11_staircase/windows.py), [controls.py](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/p11_staircase/controls.py) and [check_five.py](https://github.com/0thernes/erdos-142-atlas/blob/040233e8226314ef4a6c9590ff99333e1ed53d73/lab/scale_stability/check_five.py) with bytecode writing disabled. All three completed successfully.
- The first replay returned the reported linear densities through 16 and grid optima 1/2 and 7/12 over 7,200 windows each at lengths four and five. The second reproduced active-label peaks 2, 4 and 6, and the 36-point example at radius 5 and shift 6. The third found eight feasible cases among 512, six ordinary lifts and two positive costs. Its finite tests counted 3,960 and 501 constant-weight progressions in the two sample spaces.
- Separate 52-digit decimal arithmetic recalculated B at the reported rational endpoints, the coefficient table and the percentage changes. Those numerical checks take the mathematical inputs as given. The program replays use the authors' implementations. This chapter does not claim an independent proof of the geometric estimates, the asymptotic constructions, any entire external Lean project, or a global priority search.

# What changed in the mathematics

## The direct interval results deserve their own column

Four statements that sound like “doubling” have different variables. The first compares two actual maxima at the same fixed forbidden length. The second takes an infimum over interval sizes as the forbidden length grows. The third compares bounded-step densities. The fourth concerns a comparison sequence designed to test a proof. Substituting one into another can manufacture a false resolution of the problem.

**Actual growth.** The older [uniform dilation study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/uniform_doubling/README.md) gave 15/14. The [54-part comparison](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_growth/README.md) raises this to 160/137 ≈ 1.16788 for every positive N and k ≥ 3. In the latter proof, the difficult feature is rounding an interval into pieces while retaining room for a second optimizer. This audit rebuilt IntervalGrowth.lean and repeated the small-interval enumeration. The result answers the strict-gain question in SP-34. The proposed 5/4 for triples in [Atlas issue 7](https://github.com/0thernes/erdos-142-atlas/issues/7) asks for more.

The [five-block study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/five_blocks/README.md) gives 2rₖ(2N) ≥ 3rₖ(N) for all k ≥ 4. Equality occurs at k = 4, N = 2. The proof packs the second set into the last ⌈N/2⌉ sites. Any crossing would force two late terms into a block too short for their separation. Triples lack the necessary fourth term. A separate implication gives uniform positive gain at every fixed dilation larger than 55/34. Lower.lean and the six-length test both passed in this audit.

**How close is this to 2?** The actual triple lower guarantee 160/137 and the proposed 5/4 are separated by 45/548 ≈ 0.08212 in the ratio. A profile in the [mesh obstruction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/mesh_barrier/README.md) satisfies the tested gluing and cyclic inequalities with ratio only 6/5. A proof using just those inequalities cannot force 5/4. This explains a plausible failure mode before any larger numerical search. It gives no example of an extremal triple-free interval realizing 6/5.

**Growing progression length.** For any fixed C > 1, the [density-variation study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_limits/README.md) reports that k times the supremum of δₖ(N)/δₖ(X) − 1 for positive X ≤ CN converges to 1 as k grows. Consequently the worst doubling ratio at length k is 2 − 2/k + o(1/k). A separate [prime-window study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_windows/README.md) treats how a maximizer distributes among H arithmetic cells. The worst total variation and Pearson divergence are each asymptotic to 1/k for 2 ≤ H = o(k), with vanishing divergence in a wider range. The finite inequalities are checked in Lean and the limiting comparison invokes the paper. Neither permits fixing k = 3 in the limit.

## The price of cutting an interval

A simple example explains the strength of the split results. Each five-site half can accommodate four points without a triple. Together the two halves only accommodate five. Optimizing them separately overstates the total by 60%. Meanwhile r₃(8) = 4 and r₃(16) = 8. A lossless doubling step can coexist with a large intermediate cut error.

Let Fⱼ = rₖ(2ʲ). Within the jth dyadic shell let Lⱼ be the largest relative excess (rₖ(x) + rₖ(y))/rₖ(x+y) − 1 over cuts whose total is in that shell. For a block of H shells starting at a, write Δ = ln(2ᴴ Fₐ/F(a + H)), with the final index a + H. Δ measures the total logarithmic density drop.

| Source | Bound for the sum of the H losses |
|---|---|
| [Earlier split estimate](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dyadic_splits/README.md) | Between Δ and 8 + 14Δ |
| [Three-part revision](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/three_part_splits/README.md) | Between Δ and 9/5 + 7Δ, and Lⱼ ≤ 4/5 separately |
| [Necessary additive term](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/three_part_splits/README.md) | At least 3/5, even with coefficient 14, from the ten-site example |

The improvement halves the coefficient multiplying the density drop and cuts the stated additive allowance by 77.5%. Each block estimate controls averages. It allows an infinite thin sequence of exceptional shells. The companion [oscillation theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dyadic_regularity/README.md) controls the largest density ratio change within each shell by a sum at most 16 + 48Δ. That statistic differs from the cut loss.

The [near-extremizer stability theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/Equivalence.lean) replaces the density question by a distribution test. Compare the fraction of a near-maximal set in a union of progressions with the fraction of the interval covered, and subtract the fractional shortfall from optimality. For fixed approximation and cell budgets, uniform disappearance of positive excess is equivalent to slow variation. The reverse implication needs only prefixes. The finite control N = 5, k = 4, A = {0,1,2,4} gives excess 3/20 on {0,2,4}, despite no dyadic loss from 4 to 8. A proof must remember nearby scales.

## One index for a whole tail

The logical advance in [SP-35](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/README.md) is the order of the quantifiers. There exists a **single fixed** j between 3 and 4096 such that rⱼ₊₁(N) − rⱼ(N) tends to infinity as N tends to infinity. The index does not switch with N. No named j follows from that assertion. An unbounded additive difference can coexist with a ratio tending to one.

The [persistence argument](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/adjacent_persistence/README.md) turns a sufficiently large disparity at a witness length L into a lower bound at every N ≥ 2L. A terminal piece can cost at most its own extremal number. The quantitative lower certificate is ⌊r₄₀₉₇(L)/2⁴⁰⁹⁵⌋. The size of that denominator explains why the assertion is structurally useful even when it gives little finite numerical information.

The proof uses two different rates. A Kelley–Meka input forces a deficit of power 1/12 for triples. A Rankin construction gives an upper bound of power 1/13 for the deficit at 4097. The [final declarations](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/Complete.lean) remove the two analytic premises used in the earlier conditional package. The [proof record](https://github.com/0thernes/erdos-142-frontier-dossier/blob/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/persistent_gap_km/verification.txt) credits the imported three-term development. Its upstream [Lean source](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos140.lean) and compatibility changes are material dependencies. This report inspected that chain without repeating the full Mathlib build.

A complementary [joint-profile analysis](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/power_profiles/README.md) gives one index with small ratios on windows in log log length, at a set of centers of upper double-logarithmic density at least 7/26611. This is a limsup weighted by 1/(N log N). It can capture a different set of lengths and a different index from the longer power windows. A shorter range through 64 depends on the stronger preprint input. A full limit for a named adjacent pair remains outside these results.

## One infinite set against many finite optimizers

For triples, [prefix profiles](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prefix_profiles/README.md) give one set achieving at least a quarter of the optimum at every positive length, with liminf exactly a quarter for that construction. A separate [conditional consequence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/persistent_gap/README.md) reaches a half in liminf if the 3-to-4 additive gap stays bounded along a subsequence. The existential SP-35 theorem does not decide that premise for j = 3.

For longer progressions the [complete dyadic blocks](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/short_blocks/README.md) result at the latest pin adds a matching lower-limit statement under a prescribed pattern of gaps. It is newer than the prose in the 0.26.0 export. The criterion is 2(n + 2) ≤ (k − 1)(n − 2), with k ≥ 5 and n ≥ 3.

| Minimum k | Chosen n | Guaranteed fraction at every length |
|---:|---:|---:|
| 5 | 6 | 1/3 |
| 6 | 5 | 2/5 |
| 7 | 4 | 1/2 |
| 11 | 3 | 2/3 |

For each positive integer t there are arbitrarily large common endpoints at which **every** competitor respecting those gaps has ratio at most 2/n + 1/(tn). That uniformity is stronger than a separate bad sequence for each competitor. It is weaker than an unrestricted optimum. The theorem on convergence at the block endpoints is equivalent to dyadic doubling approaching a factor of two. It does not prove that convergence.

## Two questions explicitly left by Elsholtz and Roth

**Strictness in finite dimension.** [Remark 7.4](https://arxiv.org/pdf/2611.40206v1#page=26) asks whether a reducible set can attain the asymptotic capacity at a finite dimension. The earlier [Hametner–Tyrrell result](https://arxiv.org/abs/2606.12194) concerns progression-free inputs. Reducibility allows a progression provided every nonempty subset has a point that can be removed because it is no midpoint of two distinct members.

In the [strict cube study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/strict_cube/README.md), H is a nontrivial finite abelian group with injective doubling. For an integer d ≥ 1, a reducible subset of Hᵈ of size m gives a reducible set of size m³ + 1 in dimension 3d. Taking powers and extracting a layer overcomes the linear loss and yields a genuine progression-free set beating m³ⁿ in dimension 3dn for some n. Consequently m^(1/d) is strictly smaller than the capacity. The [recorded kernel rechecks](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/strict_cube/verification.txt) include the real supremum comparison. The external antecedent is concrete, which makes this a particularly good statement for third-party review.

**Unthinned potentials.** [Remark 6.7](https://arxiv.org/pdf/2611.40206v1#page=25) records an unresolved pointwise-potential question. The [four-site study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/remark67/README.md) reports an obstruction on both exact domains, allowing unbounded real-valued potentials under the paper’s endpoint convention. The related first-floor estimate for a nonnegative potential bounded by M puts the infimum of removed area between 1/[2048(6M + 1)] and 1/[8(M − 5/4)] for M ≥ 9/4. The main gain is the order 1/M. Uniform control as depth grows is a separate question. The recorded proof used Lean Web 4.37.0-rc2 without a captured Mathlib revision. That is an important replication weakness.

## Three geometric quantities that must stay separate

**Torus area.** [The three-fibre paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/torus7/README.md) gives M(7,2) = 19 and proposes M(21,2) ≤ 163. A full fibre leaves four other pairs with total at most 36 each, yielding 19 + 4 × 36. With no full fibre the upper count is 162. The computational exclusion of 18,19,19 on a line and the written averaging step are essential. The area upper bound 163/441 improves the two-dimensional 2/5 comparison. A 19,18,18 line is a remaining test. This is an upper bound on a reducible set’s area.

**Affine volume.** In the [affine recurrence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/affine_ceiling/README.md) with legal changing cuts and a fixed finite seed family, the mass is at most a seed-dependent constant times (1151/2000)ⁿ. The [signed-data comparison](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_signed_radius/README.md) gives exponential sensitivity rate 1/2 and a sharp weight 5/4 in the specified weight family.

**Two-state volume.** The [displacement construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/README.md) permits different successor states. Its per-coordinate bracket starts above 0.5805, so reading the affine ceiling 0.5755 as universal would create an artificial contradiction. This edition compiled the certificate table with its analytic premises. The 4,227,201-node integration and the integer transfer are additional parts of the argument. The upper edge limits improvement of that chosen construction, and supplies no upper bound on r₃.

## When an optimization bound can and cannot help

A relaxation replaces actual 0–1 sets with a larger set of consistent moments. A feasible relaxation solution is useful evidence of what the algorithm fails to rule out. It need not correspond to a selectable set. In particular, a linear lower bound on a fixed level of the hierarchy can establish a strong limitation of that proof method even when the actual maximum is sublinear.

* **Order matters.** The [Fourier draft](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/lasserre_fourier/README.md) seeks a lower bound N exp(−O(r log(2r))) at every fixed order r. Its order-three constant is tiny but independent of N. Formal checks of parts leave the operator comparison in the paper. The AP instance, moment normalization and absence of a cardinality equation must follow the source.
* **Exact size matters.** The [size-transfer theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/exact_cardinality/README.md) uses positivity through order 2r and a shifted cardinality inequality. It produces order-r moments with exact size equations. A constraint on expected size alone would allow variance. The general asymptotic equivalence uses a further block argument in prose.
* **The localizing convention matters.** The [edge transfer](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_transfer/README.md) gives sharp row degree t + ⌈k/2⌉ on long enough intervals for testing a degree-t polynomial against the edge slack. [A companion functional](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/edge_moments/README.md) isolates positivity through the preceding degree. Doubling a row degree to get the degree of a square before comparison avoids a factor-of-two error.
* **The permitted steps matter.** For triples, the [budget theorem](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/sa2_step_budget/README.md) shows that some set of steps reaches limit 6/13 under budget b precisely if b(N) tends to infinity. Even choosing up to m steps separately at each cutoff leaves a positive uniform penalty. The existential direction does not make every sparse selection successful. We recompiled the theorem and checked the finite examples.
* **The boundary matters.** Cyclic wraparound introduces edges. The interval lower value 952/2475 exceeds the proposed cyclic benchmark 8/21 despite agreement on small cyclic cases. The two programs repeat 1,920,784 lifted rows using different arithmetic. Their common symbolic reduction still needs mathematical review.

## Counting versus finding the largest set

If an interval has an independent set of size r it has at least 2ʳ independent subsets. The sharp counting question asks if the excess in the base-two logarithm is o(r) at every large length. There are three instructive finite checks.

For {0,1,2,3,6}, the [overlap correction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_e1/README.md) takes 24.5 down to exactly 23 independent subsets by multiplying by 46/49. A different [deletion-distance estimate](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_distance/README.md) gives an upper correction (47789/50000)ᵗ for triples, where t counts the fewest vertex deletions needed to leave disjoint edges. The corresponding [avoidance lower bound](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_stability/README.md) uses (50/49)ᵗ with a different baseline. Applying the factors to the same baseline would reverse the inference.

In an [eight-point exchange](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_exchange/README.md) replacing 10 with 9 reduces the number of triples and also the number of free subsets. Both maxima remain five. The number of largest sets falls from seven to four. Translated copies can amplify the top-coefficient ratio while still leaving the original all-interval question open.

The [degree-cap manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/entropy_transfer/README.md) improves the proposed cost exponent from −1/k + ε to −1/(k−1) + ε for approximating the log count by a bounded-degree induced host. Its random-host analysis tests a different conjecture about transference. A random subset, an optimizing induced host and the full deterministic interval have different quantifiers.

## What a proposed formula must survive

The [rounded ramp sequence](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle28/README.md) has a stable square-root leading loss and a whole interval of subsequential normalized doubling ratios. The model therefore rules out a style of argument. No evidence identifies it with the actual interval extremum.

A more discriminating [two-power criterion](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/order_criterion/README.md) fixes d ≥ 0 and B, and writes f(n) = ln(n/rₖ(n)) + d ln ln n − B. At p = 2 and 3 compare f(n^(p²)) with f(nᵖ)²/f(n). The approximation rₖ(n) ∼ n(ln n)^d exp(−C(ln n)^t − B) for some C,t > 0 holds exactly when both differences vanish, f(n) → +∞, and for some fixed c > 1 the inequality f(n²) ≥ c f(n) holds at arbitrarily large n. It also has a signed-mean version. For triples a published lower bound on the deficit supplies growth, leaving two unproved signed means for this family. This is narrower than the full space of possible equivalents. It tells a referee exactly which limiting errors remain unaccounted for.

The tests together explain the allocation of credit. Uniform positive growth, sparse-step obstructions and exact finite maxima are durable mathematical statements. The chief missing inference is an all-length estimate with the precision needed for relative error tending to zero.

# Finite frontiers and what actually moved

**Comparative audit · 12 December 2026 · AI-assisted, unrefereed**

The strongest direct comparison in this audit is a problem on **125 points**. In three-dimensional affine space over the field with five elements, the project reports a maximum line-free set of **70**. The published interval was 70–73. A December preprint had lowered the ceiling to 72. The new upper argument would eliminate the remaining two possibilities. The numerical witness of size 70 was already known. A separate prime-length result addresses a published conjecture, and a separate family of bounded-step problems admits an unusually broad numerical comparison. These results have different definitions and require different proofs.

## Seventy points in affine space

An affine line in AG(3,5) consists of the five points a + td as t runs over the field and d is nonzero. A set that omits at least one point of every line has a complement meeting every line. Such a complement is called a blocker. There are 125 points, 31 possible directions and 25 lines per direction, for **775 distinct lines**.

| Evidence | Largest line-free set | Smallest blocker |
|---|---:|---:|
| Elsholtz, Führer, Füredi, Kovács, Pach, Simon and Velich, [published paper](https://link.springer.com/article/10.1007/s10998-024-00617-x) and [Figure 4](https://arxiv.org/pdf/2310.03382v2#page=15) | 70–73 | 52–55 |
| Gemini Carbon directed by Justin Bronder, [7 December preprint](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd) | 70–72 | 53–55 |
| Donahue and Codex collaborators, [11 December paper and computation](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five) | 70 | 55 |

**Where the advance lies.** A 71-point line-free set would yield a blocker of size 54. A smaller blocker could be enlarged to 54. Exclusion of this single size therefore proves the upper bound, with the previously published witness supplying equality. Relative to the two sources, the upper endpoint falls by three and two points respectively. Calling this a gain in the construction would misattribute the result. The project explicitly builds on the December preprint's line–plane counting idea. The [independent tracking page](https://aiproofwatch.com/problems/line-free-sets-in-three-dimensional-space-over-five-elements) still listed 72 in the search for this audit. A targeted search using both blocking and line-free terminology did not locate an external exact 70. Independent discovery, scholarly priority and peer review remain unverified.

### An independent check of the reduction

For a hypothetical 54-point blocker, let s be its intersection size with a given plane, and hᵢ the number of lines of that plane meeting it in i points. The study weights the plane by the sum over i = 1,…,5 of cᵢ hᵢ (6s − 54 − 5i), where c = (6, 9, 7, 0, −7). Each line belongs to six planes. Those planes count every point outside the line once and each point on it six times. The sum of the six plane sizes is therefore 54 + 5i. Summing the weights across all 155 planes gives **exactly zero**.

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

The full primary replay returned **1,628,706,675 triples and zero candidates**. A planted example retained two leaves. The second implementation uses a different normalization and relaxes the last two planes' internal conditions. The second replay also finished, with **1,291,738,275 triples and zero relaxed hits**. Its coverage overlaps the primary run. The second program agreed with brute force on 128 controls, including 63 feasible and 65 infeasible cases. The [search programs and original logs](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five) expose what the result depends on. Both algorithms use the same mathematical reduction. Machine-checked components cover the lower witness, the group transformation and specified arithmetic implications. An end-to-end formal proof or independently checkable refutation trace for the completion search would materially strengthen the case.

### Why 42 and 70 are both plausible

The mapping (x,y,z) ↦ (x,y,z − 3xy) modulo five carries the order-125 Heisenberg group's right progressions to affine progressions. The new audit checked bijectivity and all 15,500 ordered nonconstant progressions. The 70-point witness has 35, 40, 225, 220 and 255 lines containing respectively zero through four points, and no full line. Its 255 four-point lines disqualify it from the [separate four-term problem](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/heisenberg_h5). There the reported maximum is 42. This audit checked the 42-point example against every line, finding maximum occupancy three. It did not rerun the 43-point exclusion. The affine and group formulations transfer through a bijection. Counting them as two independent discoveries would double-count one result.

## An exact prime threshold attached to an explicit conjecture

Maran, Reddy, Sharma and Tripathi's [2018 paper, Table 1](https://web.iitd.ac.in/~atripath/publications/mixed_van_der_Waerden.pdf#page=3) put a mixed van der Waerden number between m + 3 and m + 5 for m = p(p − 1). Their [Conjecture 4.2 on page 900](https://web.iitd.ac.in/~atripath/publications/mixed_van_der_Waerden.pdf#page=16) selects the lower endpoint for every prime p > 3. The [new project paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds/Grid.pdf) gives a computer-assisted argument for precisely that statement.

**Claim under review.** For p > 3 prime, w₂(p; p + 2) = p(p − 1) + 3. Equivalently the two maxima rₚ(m + 2) and rₚ(m + 3) both equal (p − 1)². In the coloring definition one color must avoid a p-term progression and each of the other p + 1 colors can occur only once. The exceptional positions must hit every p-term progression. Thus the transition occurs when p + 1 hits no longer suffice. Sim, Tan and Wong's [2021 work](https://doi.org/10.4134/BKMS.b200718) addresses r ≤ k, outside this specific choice r = k + 2. The paper credits [Korsky's square-scale argument](https://arxiv.org/abs/2606.01780v2) for related use of consecutive singly occupied blocks.

| Prime p | Claimed threshold | Progressions in the threshold test | SAT replay at p + 1 hits |
|---:|---:|---:|---|
| 5 | 23 | 55 | Infeasible |
| 7 | 45 | 147 | Infeasible |
| 11 | 113 | 583 | Infeasible |
| 13 | 159 | 975 | Infeasible |
| 17 | 275 | 2,227 | Infeasible |
| 19 | 345 | 3,135 | Infeasible |
| 23 | 509 | 5,635 | Infeasible |

For the lower side take every point congruent to 1 modulo p and also the point 2, through length m + 2. A step below p visits every residue, and a step equal to p can only start at 1 or 2. The independent arithmetic checker tested this construction against 24,088 progressions for the seven primes and an overlapping p = 29 check. The seven upper verdicts came from rerunning the [project's second SAT encoding](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds/SecondCheck.py). The solver produced no proof traces in this replay.

For p ≥ 29 the argument uses p − 1 disjoint blocks of length p. A budget of p + 1 hits leaves at most two extra hits. A long run of singly occupied blocks forces a common offset. The first missing point in that residue class would require at most three distances whose divisors covered a long initial interval. A least common multiple bound rules this out. The audit recomputed 365 small arithmetic cases and found precisely the two cases needing the extra argument, p = 29 with jumps 4 and 6. There, the pairwise coprime numbers 5, 7, 8, 9, 11, 13 cannot fit across the three allowed distances. The first distance is below 29 and so takes at most one. Each other distance is below 174 and takes at most two since 5·7·8 = 280. That leaves capacity for five of six.

**What remains to assess.** The [eleven Lean modules and scope notes](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/prime_thresholds) separate the formalized components from the written global argument. The SAT tests and arithmetic loop are meaningful opportunities to falsify the claim. They cannot certify the full rigidity argument. The formula concerns lengths growing roughly as the square root of the interval, while #142 fixes the progression length and lets the interval grow.

## How much larger is the bounded-step table?

Write f(k,D,n) for the maximum number of ones in a length-n word avoiding an occupied k-term progression of step from 1 through D. The limit βₖ(D) of f(k,D,n)/n exists by subadditivity. Here D is held fixed before n goes to infinity. Every fixed D admits a positive periodic construction. In contrast, unrestricted rₖ(n)/n tends to zero for fixed k. A larger bounded-step table is a measurable computational advance on a related problem.

The comparison below uses the same eight columns in [Raff and Zeilberger's printed 2009 table, page 2](https://arxiv.org/pdf/0907.2831v2#page=2) and the [Atlas register](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv), reconciled with the individual lab results. The [authors' online supplement](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/szemeredi.html) includes a separate collection of periodic constructions. A construction alone supplies a lower bound. The comparison uses printed exact entries and makes no claim that everyone else's work stopped at that table.

| k | Printed last D | Project last consecutive D | Additional cells | Both sides recomputed here |
|---:|---:|---:|---:|---:|
| 3 | 17 | 84 | 67 | 51 |
| 4 | 8 | 34 | 26 | 21 |
| 5 | 5 | 24 | 19 | 24 |
| 6 | 5 | 11 | 6 | 11 |
| 7 | 5 | 48 | 43 | 47 |
| 8 | 4 | 10 | 6 | 10 |
| 9 | 4 | 9 | 5 | 9 |
| 10 | 4 | 6 | 2 | 6 |
| Total | 52 | 226 | 174 | 179 |

**The panel is 4.35 times the size of the printed baseline.** Its 226 pairs compress to 59 consecutive constant runs. The increase of 174 cells would be misleading as a count of new theorems. For example, a single upper bound at D = 9 and a periodic lower construction through D = 48 settle 40 seven-term entries. The six-term column of the printed paper actually includes 22/30 at D = 5, and the seven-term column also reaches 5. Older summaries ending those columns at 4 would inflate the gain. The 2009 table also has columns beyond k = 10, outside both sides of this comparison.

### What the independent checker found

For each of the 59 runs the audit checked a periodic lower construction at the largest D, including every wraparound start and step. This took **46,829 start–step tests**. Repeated residues count because the forbidden progression lives on the integers. A second computation used 549,576,548 prefix visits in 52 searches to establish matching upper bounds for **179 of 226 cells**, including **127 of the 174** beyond the printed table. All 52 printed values agreed after reducing fractions. The other 47 upper bounds rely on project evidence. They comprise the [three-term tail beginning at 52](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff52-64), [four-term cutoffs 22–34](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/cutoff22-future), and [seven-term cutoff 8](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/v023_frontier_chain). Resource-limited exploratory searches on some of these runs were inconclusive.

**How an upper test reaches every length.** For slope p/q the code gives a word of length n and weight m the score qm − pn. Removing a nonpositive prefix preserves legality and weakly increases the score. A shortest counterexample to a proposed score ceiling must therefore have strictly positive score at every nonempty prefix. Future admissibility depends on only the last (k − 1)D bits. On reaching the same suffix with less or equal score, the search can rely on a previously explored higher score. Equality of suffixes is checked bit for bit. An unresolved depth or node limit makes the run fail. Each completed run emits its largest score and an actual word reaching it.

At **k = 6, D = 11**, the audit recovered the sharp inequality 89 f(6,11,n) ≤ 58n + 464 in 97,431,846 visits. A length-81 word with 58 occupied sites attains the offset 464, and a repeating length-89 word with 58 occupied sites proves the matching density. The [Dossier study](https://github.com/0thernes/erdos-142-frontier-dossier/tree/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce/lab/dflow17) also argues uniqueness up to translation and eventual periodicity of the maximum. The new check proves the density and offset only. The surviving word fails at step 12, where the project has a strictly smaller upper bound of 154/237.

| Remaining bounded-step target | Best bracket in the pinned study | Width | First period beyond the search |
|---|---|---:|---:|
| k = 3, D = 85–90 | 17/91 to 5/26 | 1/182 | 106 |
| k = 4, D = 35–54 | 21/55 to 5/13 | 2/715 | 74 |
| k = 5, D = 25–26 | 5/9 to 11/19 | 4/171 | 56 |

These period cutoffs come from the [three- and four-term search](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k34) and [five-term search](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/dflow17/k5). Excluding an improvement through period 105 still leaves every larger period. The bracket widths quantify the unknown density, with no estimate of the time or effort needed to determine it.

## The unrestricted interval benchmark

The four OEIS numerical tables retrieved for this audit end at [r₃(211) = 43](https://oeis.org/A003002/b003002.txt), [r₄(142) = 58](https://oeis.org/A003003/b003003.txt), [r₅(115) = 67](https://oeis.org/A003004/b003004.txt) and [r₆(147) = 95](https://oeis.org/A003005/b003005.txt). These are tabulation endpoints. I found no certified extension past them in the pinned project sources for these lengths. The archived hashes support checking for later revisions.

**At 212 the gap is one point.** Mehmet Ergezer's [paper](https://arxiv.org/abs/2606.04016) and [later campaign archive](https://zenodo.org/records/21413746) support 43 ≤ r₃(212) ≤ 44. The later archive reports certificates for all 20 of the earlier difficult subproblems, yet also records 26 unresolved cases in another residual set and lacks a fully certified cover. Repeating only the original paper's two remaining hard cases would give a stale account. The [project witness replay](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/witness211) credits Ergezer. The fresh check tested 11,025 progressions of length three in the 211-site interval and all 12,341 triples of his 43 sites. The coordinates span 3 through 211, so translation also fits them into 209 sites. The upper bound 44 follows from the tabulated value at 211 by deleting one endpoint.

**At 365 the exclusion is local.** The 64-site seed consists of 1 plus all six-digit ternary numbers using digits 0 and 1. The audit verified the seed and recomputed histogram totals from the [seven-deletion census](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/szekeres365-neighborhood). The archived search covered 704,494,193 deletion choices. Of these 560,940 left enough individually eligible outsiders for a complete 65-site candidate. All 4,893,284 combinations tested failed. Thus any solution can share at most 56 points with this seed. The fresh check covers bin counts and combinatorial arithmetic, leaving the full search to the two archived implementations. The later [Attack 18 study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/attack18/README.md) reports exclusion through twelve deletions, hence overlap at most 51. Budgets 11 and 12 rely on one C++ implementation. This audit did not repeat that search. Existence elsewhere remains open.

**A maximal set can be small.** Saturation asks for the smallest set to which no point can be added while preserving avoidance. The checker verified all 65 triple witnesses and 54 four-term witnesses for avoidance and blocking of every omitted site. These give upper bounds on minimum saturation. Matching lower bounds need exclusions, and the [proof record](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/saturation4_certificates) distinguishes formally checked traces, solver outcomes and search results. For example the reported four-term minimum at 54 is 16. The witness alone says nothing about whether 15 could suffice.

Finally, [Ten Frontiers](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd) compares six declarations drawn from four external papers. Its additional [32-step capacity construction](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32) has separate assumptions and verification scope. In particular, a growth constant for cap sets over the field of three elements cannot be placed on the interval-density or AG(3,5) scales. Treating these contributions separately preserves both the mathematical meaning and the authorship of the results.

## Reproduction record

The accompanying finite-check directory contains the pinned source extractor, original verification code for this audit, full numerical panel, periodic witnesses, upper-search transcripts, geometry counts, SAT verdicts, OEIS hashes and a machine-readable receipt. The short offline pass validates recorded data. The build pass recomputes the independent enumerations. The repository pass replays the original finite geometry and prime solver code. The distinction matters most for a reader deciding which computations to trust and which to repeat.

# The wider 0thernes mathematics portfolio

**Evidence review · 12 December 2026**  
Public repositories of Alexander Stephen Donahue and collaborators. Comparisons, the new crosswalk and computational spot checks were prepared with AI assistance. All counts below are tied to specific snapshots. An archive verdict is the research team's assessment unless a separate check is described.

## Three different measures of scale

**The strongest directly reproduced comparison outside Erdős #142 is a 42,050-word code.** It beats a published fourth-power construction for the 29-cycle by 33 words. A second exact enumeration supports a correction from 202 to 198 isomorphism classes of order-three pentagon solutions. Both have external comparators with the same mathematical target. Neither needs a portfolio-wide score to communicate its significance.

| Unit | Count | What was measured |
|---|---:|---|
| Public GitHub repositories | 119 | 30 forks excluded from the authored-project inventory. The 89 remaining include four archived predecessors and many nonresearch projects. |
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

The first three assessment columns partition each row. Prior overlap is an independent attribute. Across all labels, 55 entries say the mathematics was known, 22 report overlap, 43 found no prior result in the search performed and seven record no search. Within the 38 proposed new theorems, **30** have both a statement match and no prior work found. This is a useful shortlist for specialist review. It cannot certify priority. The label “response” also includes an erratum and bundled work.

The archive labels 124 records kernel-checked and three certificate-checked. The latter are R8–R10 on restricted Kochen–Specker pools, whose statement reviews are marked unaudited. R10 explicitly lacks third-party proof checking. Inspect [R7–R10](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r7) before comparing ray counts across dimensions, coefficient sets or roots of unity.

**Pointer audit.** All 711 Lean references were fetched at the ledger's audited commits, spanning 189 distinct files. There are 709 distinct file-and-declaration combinations because R6 and R40 share two references. In 707 instances the final component of the declaration name appears at the cited line. Four [R102 pointers](https://github.com/0thernes/fuglede-spectral-tiling-frontier/blob/36078ecb4c2707ea04b0736091eb09300eaf5b74/lean/Solution.lean#L18-L34) point three lines early. The supplied portfolio-check/pointers.json retains both line numbers and each file's SHA-256 digest. Token presence tests navigation only. A kernel replay and comparison of definitions with the intended question require separate work.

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

The displayed decimals are rounded for comparison. On C₂₅ the four-coordinate base only matches the old count. The gain comes from the 144-coordinate construction. On C₂₉ the comparison is direct. The audit script expands the [50 quotient points](https://github.com/0thernes/zero-error-torus-frontier/blob/af343aaa1701637e23733ac0abd7a8f9b2e22b60/lean/ZeroErrorFrontier/WorldRecords.lean#L474-L480) by taking all pairs u,v modulo 29 and forming (u,v,2v+y,2u+z) for each point (y,z). It obtains 42,050 distinct words and tests all 80 nonzero offsets in {−1,0,1}⁴ for each word. **3,364,000 directed neighbor checks, zero conflicts.** Integer fourth powers confirm the lower decimal 14.319949949077991 and that the next unit in the fifteenth decimal exceeds this code's fourth root. The other three constructions were not independently expanded.

[Wolfram MathWorld](https://mathworld.wolfram.com/ShannonCapacity.html) explicitly credits Donahue with the C₂₅ and C₂₉ bounds. This is external acknowledgment. It establishes neither an exhaustive contemporary record search nor the exact capacities. Two maintenance findings matter for readers. Some theorem names still say “world record” for weaker results, as the [errata](https://github.com/0thernes/zero-error-torus-frontier/blob/0474bb0f092f75f8da3b93a4406f42ffc393cb90/ERRATA.md) explain. Also, all four lovasz_upper_bound fields in [witnesses.json](https://github.com/0thernes/zero-error-torus-frontier/blob/0474bb0f092f75f8da3b93a4406f42ffc393cb90/data/witnesses.json) differ from the Lovász column in Table 1 and the corrected README. For C₂₉ the file gives 14.3769007725 while the standard odd-cycle expression n cos(π/n)/(1+cos(π/n)) gives approximately 14.4573753. Use the published comparison column when measuring the remaining gap. This discrepancy leaves the conflict check intact.

## What the four literature-response labels actually prove or propose

### R100 • A discrepancy in the order-three pentagon count

[Mazzotta's 2025 survey, §1](https://cm.episciences.org/13549/pdf#page=3) prints 202 non-isomorphic solutions on three points. Its [publisher DOI](https://cm.episciences.org/13549/pdf#page=1) ends in 16958. The archive's R100 citation uses an incorrect DOI. [The repository's certificate instantiation](https://github.com/0thernes/simplex-laver-frontier/blob/1fd37317dbeaa53033acdec8bcc0d0efc5259405/lean/SimplexLaver/PentagonOrder3Cert.lean#L203-L247) is the stronger reference to use alongside the generic completeness theorem.

The independent Python pass treats every function from nine ordered pairs to nine ordered pairs, including nonbijective maps. Write its two coordinates as binary operations. The first coordinate must be associative, which leaves 113 of the 19,683 first-coordinate tables. Pairing those with every second coordinate leaves **2,224,179** possibilities out of 387,420,489. All survivors of the coordinate conditions were checked again by direct composition on the 27 triples. Simultaneous relabeling of both coordinates by all six permutations gives the following census.

| Orbit size | Classes | Labeled maps |
|---|---:|---:|
| 1 | 2 | 2 |
| 3 | 21 | 63 |
| 6 | 175 | 1,050 |
| **Total** | **198** | **1,115** |

The Burnside count agrees, with 1,115 fixed by identity, 23 by each transposition and two by each three-cycle. Only three classes are bijective. The [classification of finite bijective solutions](https://doi.org/10.1007/s00029-026-01197-z) answers a different counting question. This reproducible discrepancy of four classes warrants an erratum inquiry. It does not locate four particular duplicate entries in the thesis, establish priority, or validate R100's additional entanglement and gate assertions.

### R1 • A specific probabilistic constant

[Banić and Elezović, Conjecture 7.7](https://arxiv.org/pdf/2610.17046#page=60) propose a△ = 1/32 − 4√3/243. The [formal targets](https://github.com/0thernes/multinomial-tv-conjecture/blob/e5c248d038e58f49859d27f7ae01bd05d65c4070/lean/Solution.lean#L82-L142) include the three asymptotic limits and the resulting constant. The object is h(ℓ) = E[|X₂−X₁||X₃−X₂|] for three equally likely multinomial bins. For c = 2√3/(3π)+1/9 and a = −2√3/(9π), the check compares ℓ(h(ℓ)−cℓ−a) with 32√3/(81π) on residue zero and −22√3/(81π) on residues one and two.

| ℓ modulo 3 | First sample | Middle sample | Last sample | Predicted limit |
|---|---:|---:|---:|---:|
| 0 | 60 → 0.221621 | 300 → 0.218566 | 1,200 → 0.217998 | 0.217809 |
| 1 | 61 → −0.152098 | 301 → −0.150213 | 1,201 → −0.149861 | −0.149744 |
| 2 | 62 → −0.151990 | 302 → −0.150209 | 1,202 → −0.149861 | −0.149744 |

The audit computes each numerator by exact integer summation and checks the mass against 3^ℓ before evaluating the residual numerically. The authors' own numerical work extended to ℓ = 2,100. The contribution claimed in R1 is an analytic proof of the constants. Finite agreement here is a check on the normalization. The link from those constants to the full variance expansion still relies on the source paper.

### R44 • A limit for disjoint contextual configurations

[Muller and Saniga, §6](https://arxiv.org/pdf/2609.19862#page=17) report normalized scores of about 0.707 for three pentagrams and 0.637 for three squares and ask about growth in the number of copies. In the product-sign model with all nonempty unions and at most one line per copy, the [reported solution](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r44) gives minimum violated contexts (7^k−5^k)/2 for squares and (6^k−4^k)/2 for pentagrams. Dividing twice these counts by 7^k−1 or 6^k−1 reproduces the two observations at k = 3. Both limits are one.

Read the [current proof file](https://github.com/0thernes/pauli-contextuality-lab/blob/5fb558b37419dae00513e2d1421b0faeb81f7837/lean/ContextualityTensor/GeneralTheory.lean#L287-L450) alongside the archive's scope note. The file also treats mixed square and pentagram copies and a general contextual signed-seed limit. The [Pauli realizations](https://github.com/0thernes/pauli-contextuality-lab/blob/5fb558b37419dae00513e2d1421b0faeb81f7837/lean/ContextualityTensor/GeneralTheory.lean#L941) go beyond the older ledger note. The audit script checked the signs by tensor Pauli multiplication and exhaustively enumerated the 512 square, 1,024 pentagram and 32,768 doily assignments. The minimum violations are one, one and three respectively. These finite checks test the inputs to a model. They do not replay the infinite theorem or establish an experimental tolerance threshold.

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

The archive's [R127](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r127) reports an earlier tower enclosure. Its historical 0.559472 endpoint concerns a specific model. [The specialist transfer audit](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/BEHREND_TRANSFER_STATEMENT_FIDELITY.md) records where further hypotheses enter the integer interpretation. Later constructions and checks of 555tery's displacement model address a different object. A comparison of decimal endpoints alone cannot certify improved integer sets. Likewise, R126 and R127 use distinct relaxation conventions. Neither is a direct estimate of interval density.

## What the broader catalogues contain

The attached catalog.json indexes **2,126 source records** with problem-level links and original status labels. This edition adds an editorial topic crosswalk, guided by title, source identifiers and selected statement checks. It associates 114 of the 120 mathematics dossiers with 111 distinct Mega entries across 116 links. Both directions are stored. No direct link was selected for Beck–Fiala, Černý, Kelvin, Connes embedding, the telescope conjecture or moving sofa. These are limits of the mapping. A missing link does not prove absence.

* Some many-to-one links are intentional. NT-080 combines odd perfect numbers and infinitely many Mersenne primes. NT-004 combines twin primes and Polignac. NT-021, NT-082 and GEOM-048 also each collect two of the ranked dossiers.
* A common name can hide a strict scope restriction. The [Jacobian dossier](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/problems/jacobian-conjecture/README.md) covers general dimension, while ALG-002 focuses on dimension two. COMB-056 and STAT-003 overlap on planar self-avoiding walks. GEOM-047 and ALG-023 both concern Andrews–Curtis but describe their target presentations differently.
* The mathematics labels include 58 open, 57 active-progress, three recently-resolved, one independent and one disputed-claim record. The three recently-resolved entries concern unit distances, Connes embedding and the telescope conjecture. Those status labels are inherited from the catalogue and carry no attribution to this program.
* The Mega export has 2,006 distinct IDs and 2,006 distinct titles. It includes three additional materials challenges and three owner-proposed Hodge or catalytic research questions beyond the 2,000-row baseline. Distinct titles do not guarantee distinct mathematical targets. The directly reconstructed undirected graph has 6,136 edges. Every stored degree agrees with the reconstructed graph. Deleting each vertex in turn leaves a connected graph in all 2,006 trials. The edges encode editorial relations. They do not certify reductions.

The [December 9 mathematics snapshot](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/external/lefttosolve/snapshot.json) reports 62,731 metadata items across 32 programs. Its [crosswalk](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/external/lefttosolve/crosswalk.json) links 110 dossiers, with 102 having a primary match. The [December 12 Mega snapshot](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/data/external/lefttosolve/snapshot.json) reports 62,748 items across 32 programs. The [actual Mega crosswalk](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/data/external/lefttosolve/atlas_crosswalk.json) contains 282 matched Atlas rows and 367 links. It has 57 external solved signals on 36 rows. A solved variant can generate a signal while the parent remains open. The README figures of 26 programs, 62,790 targets and 291 Mega matches describe another snapshot. Never add these mirrors together.

The [Mathematics Atlas citation log](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/data/citation-verification-log.json) records 537 verified metadata matches, 86 mismatches and 23 not found across 646 checks. These counts are distinct from the 2,782 dossier paper entries. DOI or title matching alone cannot establish a paper supports a mathematical claim. The [mathematics formal core](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/README.md) now reports 38 headline theorems plus 23 witnesses or refutations in seven domains. The [Mega-Atlas's 103 audited theorems](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/lean/README.md) concern its software model. Neither count is a tally of grand problems solved.

## Other research routes that change the interpretation

**Collatz.** The [standalone project](https://github.com/0thernes/collatz-conjecture/blob/f750e5f18e32703c4df71f73a9f71e61864a8db5/README.md) contains 125 audited declarations including 74 headline theorems. It reports an unconditional finite descent check through 2¹⁸ and at least 971 odd steps in any nontrivial positive cycle. With convergence through 2⁷¹ assumed, the corresponding lower bound becomes 72,057,431,991 odd steps and period 114,208,327,604. [Barina's external project](https://pcbarina.fit.vutbr.cz/) reports convergence below 2⁷¹. The endpoint itself halves to one. This is a clear example of a formal implication using an external computation. It does not rule out divergent orbits. Earlier Collatz text in the mathematics catalogue describes a prior organization of this work.

**Dales–Żelazko.** [The upstream submission by faddat and collaborators](https://github.com/lefttosolve2/open-math-agents/pull/227766) is merged. It is the source of the exterior-tower construction. The 0thernes projects contribute [an audit and positive criterion](https://github.com/0thernes/dales-zelazko-teardown/blob/b960784de1697cbf4ebec21b9524abe8fa1b8a2c/README.md), [generator-radius analysis](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/3eb89e395db9301042559d5c21ca12bf64263559/README.md), [finite tests, spectra and relations](https://github.com/0thernes/dales-zelazko-spectral-lab/blob/e9c3c38e861718c1fa22f4007ef301a4164e37d5/README.md), and [persistent products and division bounds](https://github.com/0thernes/Dales-Zelazko-Persistent-Products/blob/fc93ade5e0d97c1cb70401f56dbb39c5a53125c0/README.md). Count the original counterexample once and credit the submitting team. The local follow-up distinguishes finite executable paths from existence of an infinite branch. A merged submission alone cannot supply expert review.

**Catalytic registers and complexity.** [R2–R4](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/RESULTS.md#r2) concern passive register models over specified fields. R2 gives a digit-sum criterion for two registers under a restricted instruction set. R4 gives an input-access bound below (104/3) times N raised to log base 13 of 8 using four registers. The exponent is about 0.8107. Changing the number of registers or permitting stronger operations changes the problem. These results create no implied separation of P and NP.

**Prior credit and restricted universes.** The [theory index](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/THEORY.md) flags prior public results on SIC stabilizers, Singer codes, early state exclusion and parts of the quantum Latin square program. A large finite implication matrix, many generated SAT lemmas, or a complete finite enumeration can all be valuable. Each must specify its universe. In the catalogue the term “formalized” preserves credit for known mathematics. Engineering-model entries retain their own category, including when the projects also contain mathematical lemmas.

## Corrections and replication priorities

1. Update the historical bridge before quoting a current denominator. Its 36 bridge entries reference 99 distinct Mega IDs. QIT-001 and ANA-001 have no matching current row, affecting four entries. The bridge has no dedicated 030 or 042 preprint entry and no COMB-039 link. The three numbered Erdős records and the current specialist repositories fill that navigation gap in this review.
2. Reconcile machine-readable and reader-facing numbers. Correct the C₂₅–C₃₁ Lovász fields, Mazzotta DOI, R102 line offsets and the R44–R45 scope notes. Keep prior versions immutable and publish corrections as separate revisions.
3. Prioritize external review of the 198-class census, the C₂₉ code, the analytic residue proof behind R1 and the geometric transfer in R45. Each has a source question, a precise test and an identifiable failure mode.
4. Reproduce this chapter's independent finite checks with Python 3.10 or later using `python portfolio-check/verify.py --check`. The saved receipt covers the pentagon enumeration, C₂₉ construction, three single-seed assignment censuses and nine multinomial samples. The separate catalogue check recomputes counts, graph structure and crosswalk consistency. Neither executes external proof code.

### Data and credit

Alexander Stephen Donahue, [ORCID 0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648), authored or curated the [archive registry](https://github.com/0thernes/0thernes-research-archive/blob/9e5f9c3f462814bde6e85daf834aeb9eb44a2563/LICENSE), [Unsolved Mathematics Atlas](https://github.com/0thernes/unsolved-mathematics/blob/1f3669f35e1a3f1a99afff784d5196c59b3c6519/LICENSE) and [Unsolved Problems Mega-Atlas](https://github.com/0thernes/unsolved-problems-mega-atlas/blob/cea169cd7018c753dbc31280a23c4531c3bc7786/LICENSE). Selected statements, limitations, problem descriptions and classifications from those sources are reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include field selection, normalized labels, the editorial topic links, per-entry review notes and calculated totals. The separate third-party problem mirrors are excluded from these exports. Individual linked papers and software retain their own licenses. The independent checks here are AI-assisted replications for this report, without an external referee.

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

## What would change these verdicts?

The strongest challenges are concrete. A 71-point affine witness would immediately defeat the finite upper claim. A missed orbit in the reduction would reopen its proof even without such a witness. A transversal with too few points at the claimed prime threshold would defeat the mixed conjecture argument. An earlier dated paper with the same hypotheses would change priority without changing the proof. A successful reconstruction of the two-state integer lift and the full cap-set filling argument would strengthen those two comparisons. A competing construction on a different displacement might move the record without invalidating any fixed-operator calculation.

For the main problem the required evidence is an independently specified asymptotic with ratio tending to one and a proof uniform over the required tail of lengths. A table of additional optima cannot supply that proof. The direct results of greatest relevance identify where global information is needed. They isolate exceptional scales, restrict adjacent behavior and quantify which comparisons an explicit formula must survive.

# Dossier · 28 decisions against the original plan

**Assessment date 12 December 2026.** The first seven items concern verification and dissemination. Items 8–28 are the 21 research targets in the December 8 plan. Status refers to the stated target. Each entry distinguishes the strongest located result from what would still have to be established. The thresholds are intentionally strict. A conjunction needs both parts. For alternatives, a single demonstrated branch can suffice. A preprint with a claimed proof receives a draft label if its central argument is still at manuscript level.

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
| atlas | [ci · 48973780352](https://github.com/0thernes/erdos-142-atlas/actions/runs/48973780352) | in_progress |
| dossier | [Complete dyadic blocks · 48973785493](https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/48973785493) | success |
| dossier | [CI — Lean 4.35.0, Zero-Unsafe Rust, Cross-Platform Parity & Provenance · 48973785521](https://github.com/0thernes/erdos-142-frontier-dossier/actions/runs/48973785521) | success |
| ten | [CI · 48939822565](https://github.com/0thernes/erdos-142-ten-frontiers/actions/runs/48939822565) | success |
