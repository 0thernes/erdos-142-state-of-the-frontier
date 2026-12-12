# Where the interval bounds stand

**Literature and attribution audit · Edition 1.2.0 · 12 December 2026**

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

**A flaw in an auxiliary statement.** In [Raghavan’s Theorem 4.9](https://arxiv.org/pdf/2603.27045v3#page=19) take the group of order three, A = M = L = {0}, S = {1}, K = η = k = 1 and ε = 1/2. The positive size condition forces X = S. The normalized convolution at zero changes from one to zero under the single shift. The [project’s P9 study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/README.md) proposes using differences as in [Schoen and Sisask, Theorem 5.1](https://arxiv.org/pdf/1408.2568#page=12). Its separate manuscript proposes c = 2^(−22) for N ≥ 16 in the sixth-root bound. The singleton example refutes the printed lemma in that generality. It leaves the main conclusion and the proposed analytic repair to be checked separately.

**Three levels of the OpenAI result.** At the same source revision, the [Lean definition](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L42) and [concluding declarations](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L24-L39) include an upper density C exp(−c(ln ln N)^(1+η)) for each fixed k ≥ 3, all N ≥ 3, and some C,c,η > 0 depending on k. The [selected comparator statement](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) concerns the existence of arbitrarily long progressions in any set with divergent reciprocal sum. The paper's power of ln N is stronger than the library's power of ln ln N. The comparator alone supplies neither rate. The paper does not specify an ε₃ that would beat Raghavan. This review read the statements without rebuilding the upstream library.

The [Zenodo withdrawal record for Kıral](https://zenodo.org/records/24643030) identifies 2 December 2026 as the owner's withdrawal date. Both the landing page and its [metadata endpoint](https://zenodo.org/api/records/24643030) returned HTTP 410 with that information. The [aiXiv entry](https://aixiv.online/abs/2611.03316) can still appear in searches. The loss-free 1/6 claim is excluded here. In the [Atlas register](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/BOUND_ZOO.csv), B002 correctly marks it retracted. The older [frontier essay](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/FRONTIER.md) still discusses verification as pending.

For triples, put G₃ = ln(N/r₃(N)). Accepting Raghavan’s conclusion gives 1/6 ≤ liminf ln G₃ / ln ln N ≤ limsup ln G₃ / ln ln N ≤ 1/2. Using Kelley–Meka alone on the upper-bound side replaces 1/6 by 1/12. The gap is in the power itself. Existence of the limit, a two-sided estimate up to constant factors for the size, and a relative equivalent remain separate challenges. A percentage of the conjecture solved cannot be assigned.

## Three terms and the fixed tower

The [Optimization Constants 4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html) takes C₄c = limsup D₃(N)/√L. The catalogue label 4c refers to the **three-term** problem. Reported construction endpoints are upper bounds or proposed upper bounds for C₄c. The table includes distinct levels of verification. Decimals marked approximately are rounded comparisons, with exact expressions or strict thresholds in the sources. The catalogue’s dated list is a reference point. It omits some later public claims in the table, so absence from it is weak evidence about priority. Its stars flag results still awaiting the catalogue’s verification.

| Source | Binary coefficient | What is being compared |
|---|---|---|
| [Behrend](https://pmc.ncbi.nlm.nih.gov/articles/PMC1078964/) | 2√2 ≈ 2.828427125 | Classical sphere construction. Natural coefficient 2√(2 ln 2) ≈ 2.354820045 |
| [Elkin](https://arxiv.org/abs/0801.4310) and [Green and Wolf](https://arxiv.org/abs/0810.0732) | 2√2 | Improve the power of L in the prefactor from −1/4 to +1/4 while retaining the leading coefficient. |
| [Zach Hunter, Theorem 1](https://arxiv.org/pdf/2401.16106v3#page=1) | 2√log₂(32/9) ≈ 2.705605292 | Earlier manuscript. Remark 1.1 already points to the 7/24 block used in the joint work. |
| [Elsholtz, Hunter, Proske and Sauermann](https://arxiv.org/abs/2406.12290) | 2√log₂(24/7) ≈ 2.666539014 | Two-dimensional blocks. This joint manuscript supersedes the separate early papers. |
| [555tery's earlier geometric theorem](https://github.com/555tery/quandle-orbit-series/blob/b5741cbf519bfdd39a075be5c543ffe9eed05ffa/lean/QuandleResearch/Proofs/Erdos142/Geometry.lean#L1754) | ≈ 2.665302779 | Starred in the catalogue. Area 73/250. The Lean statement covers every natural-log coefficient strictly above 2√ln(250/73). |
| [Matt Van Horn](https://github.com/mvanhorn/beat-alphaevolve/blob/dbb6979f2f8b2b7424c89ee51ee9296e32f93aa3/c4c_behrend_optimal/BehrendOptimal.lean#L1824) | ≈ 2.650989344 | Starred in the catalogue. Optimized two-band family. The linked Lean statement gives eventual bounds for every coefficient above its exact threshold. |
| [Elsholtz and Roth](https://arxiv.org/abs/2611.40206) | < 2.65675 and < 2.60685 | Two-dimensional example and tower limit, respectively, in the November 2026 preprint |
| [LaVerdi](https://github.com/alexanderlvdi/baku-verified-results/blob/c46e51b3626e2715a30a9e473239b3e1e921883b/17-behrend-apex-notch-25857/PROOF_COMPLETE.md) and [Kawane, v4](https://doi.org/10.5281/zenodo.25081227) | 2.5857265253 and 2.5856858564 | Both starred in the catalogue snapshot, awaiting outside verification |
| [0thernes six-stage affine calculation](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c) | < 2.585685086003 | Different family from the two-state construction, conditional on realization and transfer |
| [Strijker](https://github.com/dhrstrijker/roth-cone-tower-diamond/tree/3eafa7520bcba2c56e42603ef81edb311c1f1283) | 2.50735 and 2.50725 | The first is the reported Lean threshold. The second uses the companion numerical certificate. |
| [Deldor14](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md) | < 2.505367578 | Two-state geometry and earlier displacement, expressed in binary units |
| [Danil Pokulevskii, 555tery](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367) | ≈ 2.505367190516408 | Refined displacement and deterministic witness with rate 0.58050963 |
| [Deldor14's refinement of that witness](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111) | ≈ 2.505367166896817 | Replaced the uniform allowance 20 by 18. The reported rate is 679229575/1170057365. |
| [Donahue and collaborators, volume enclosure](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope) | ≈ 2.505367079655070 | Same displacement, corrected witness functions and an upper comparison covering every depth. The integer conclusion remains subject to the written analysis. |

The earlier collection’s otherwise unexplained natural-log bound below 2.15549 refers to [Paper 15’s three-species calculation](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c/README.md). At λ = 0.559472 the binary expression is about 2.58899542635 and the natural expression about 2.15548008047. The [transfer audit](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/BEHREND_TRANSFER_STATEMENT_FIDELITY.md) identifies the additional hypotheses. The apparent jump from 2.15549 to 2.50537 comes from mixing units and constructions.

The affine comparison illustrates when a claim of improvement is stronger than a comparison of decimals. The [six-stage study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_4c/README.md) reports a lower rate of 0.5603029834 for its schedule and an upper rate of 0.560302961 for Kawane's specific five cuts. Those opposite bounds separate the two recursions by at least 0.0000000224. Comparing only the project five-stage lower certificate of 0.5603029833 with its six-stage lower certificate leaves their actual ordering undetermined. The later [five-stage upper witness](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth5/COMPARISON.md) gives 0.560302983399, so the six-stage rate is higher by at least 10⁻¹². The separation concerns those fixed cuts. Other choices remain possible. For the newer affine calculation, the formal transfer works from a positive-volume torus block with a suitable bounded measurable potential. Producing the required blocks from the numerical recursions, with the claimed loss under thinning, remains part of the written argument.

The project presents several checks on the same underlying object. The [symmetric comparison](https://github.com/0thernes/erdos-142-frontier-dossier/tree/f6ebefd506990d4609cb132e982e07fbc30498af/lab/two_state_audit), [one-sided interpolation](https://github.com/0thernes/erdos-142-frontier-dossier/tree/c77eb95f1116bd04d7af00825ad428daea97a708/lab/one_sided), [blockwise bounds](https://github.com/0thernes/erdos-142-atlas/tree/24afb98f3206b024753fc018ef7c3d942b089547/lab/two_sided_tower) and [constant shift](https://github.com/0thernes/erdos-142-atlas/blob/1a2aa3e7d4b928eff0d1d847d4de7de9c08740e2/lab/behrend_issue6_exact/SHIFT.md) document progress on the verification and precision of the operator estimate. They share construction ancestry. The Atlas rows POK61 and TSD4C describe the same external 0.58050963 input.

### Which comparison measures the project contribution

For a per-coordinate volume rate λ the expression is B(λ) = √(8 log₂(1/λ)). Larger rates mean smaller losses. The [volume paper](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Envelope.tex) encloses the supremum of V_d(0)^(1/d) over all positive depths between 0.58050965794 and 0.58050965873. The volume interval has width 7.9 × 10⁻¹⁰. The lower endpoint corresponds to 2.08585491481 in the natural-log convention.

| Comparison against B(0.58050965794) | Difference between the displayed expressions | Relative decrease |
|---|---|---|
| Elsholtz and Roth's printed threshold | 0.10148292034 | 3.89293% |
| Kawane's catalogue threshold | 0.08031877674 | 3.10629% |
| Pokulevskii's stated rate | 0.00000011086134 | 0.000004425% |
| Deldor14's improved rate on that witness | 0.00000008724175 | 0.000003482% |

The first two differences include substantial contributions from other researchers and compare printed thresholds. The last two isolate the scale of the numerical refinement. In the same model the full range of B across the reported volume bracket has width about 0.000000003135. Even a perfect calculation of this fixed volume could buy at most that much more through B. Changing the displacement, geometry or transfer could change the comparison.

The [Lean source](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/Certificate.lean) checks integer data, coverage and induction given the stated operator hypotheses. The paper separately supplies integration estimates, interpolation control, the geometric argument, height construction and passage to integers. Independent scrutiny should start at those interfaces. The upper volume endpoint applies only to this fixed construction. It places no corresponding upper bound on r₃(N). The lower endpoint of the volume bracket gives the proposed upper threshold C₄c < 2.50536707966. The upper endpoint places a floor on B for this specific model. Even a positive lower bound on C₄c would require a new argument about arbitrary triple-free sets along a sequence of lengths.

## Four terms and the change of question

Every four-term progression contains a triple. Thus r₄(N) ≥ r₃(N), and a valid triple construction gives the same lower bound for four terms, with the same conditions attached. Counting this inheritance as a second improvement would exaggerate the contribution. A four-term-specific obstruction in [P11](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/paper.tex) concerns one choice of digit bands and scalar score. It does not prevent stronger four-term constructions. A small diagnostic in P11 makes the failure visible. In radix seven the modular progression (5,0,2,4) maps on doubling modulo seven to (3,0,4,1), which lacks a constant ordinary difference. This tests the lift itself.

The [five-block study](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/five_blocks) instead compares two interval lengths. It gives rₖ(2n) ≥ 3rₖ(n)/2 for every k ≥ 4 and n ≥ 1. Equality at k = 4, n = 2 proves sharpness of this uniform factor over the indicated range. A finite case of equality says nothing about whether the ratio tends to 2. The study leaves a proposed 5/4 factor for triples open.

## Five through sixteen terms

For s = ⌈log₂ k⌉, [O'Bryant's refinement of Rankin](https://arxiv.org/abs/0811.3057v3) gives the coefficient s · 2^((s−1)/2) at power β = 1/s, with an additional factor L^(1/(2s)) and a multiplicative constant in the lower bound. This supplies an explicit numerical baseline and explains why the repeated powers are built into this family. [Hunter, section 5.2](https://arxiv.org/pdf/2401.16106v3#page=11) already announced a positive fractional saving for every k ≥ 3 without specifying its numerical size there. Priority over all prior work cannot be inferred by comparing against O'Bryant alone.

### Why the five-term calculation is substantive

The [earlier digit construction](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase) retains density 7/12 in an outer alphabet and requires every allowed progression to lift coordinate by coordinate. The [constant-weight construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/FiveTerms.tex) retains 3/5. Two exceptional wrap patterns have the same positive label cost. Choose words with a fixed number of digits in the high band. Test the entire low prefix at each height, then subtract consecutive prefixes. The weight constraint eliminates both exceptional patterns even though a carry could spoil a test on a single higher digit. The price is polynomial in the number of digits. The gain from a denser alphabet is exponential in that dimension.

The precise [Lean declaration Five.five_bound](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/Bound.lean) is a finite inequality. With a positive odd integer u, q = 15u, integers m ≥ 2 and d,t ≥ 0, and q^d ≤ N, it gives

**(9u)^d ⌈m/4⌉^t ≤ (d+1)(tm²+1)(dq²+m^t+1) r₅(N).**

The manuscript optimizes the digit dimensions to obtain a lower bound proportional to N L^(−2/3) · 2^(−C L^(1/3)). A separate Chebyshev argument narrows the outer weight and inner energy ranges, improving the prefactor to L^(−1/3). Here C = 6(log₂(5/3))^(1/3) ≈ 5.41959692926. The earlier C = 6(log₂(12/7))^(1/3) ≈ 5.51744583787 drops by 0.09784890861, or **1.77345%**. Against 6 the reduction is **9.67338%**. The asymptotic optimization and concentration reasoning are outside the finite Lean theorem.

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

For cap sets in the vector space over the three-element field, let Λ be the limiting nth root of the largest cap in dimension n. Here a larger lower endpoint is better. [Lu](https://arxiv.org/abs/2611.30110) reports Λ > 2.22920646813. The [4a catalogue](https://teorth.github.io/optimizationproblems/constants/4a.html) lists starred refinements by LaVerdi and Linge to 2.2296357841 and 2.2296496059, respectively. The [0thernes 32-step package](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32) reports a candidate Λ > 2.22965686417 conditional on Lu's alphabet and grouped filling. This is **0.00000725827**, or about **0.00032553%**, above Linge's displayed lower endpoint.

The 32-step synchronization and spectral comparisons use [Linge's gadget](https://github.com/Jacklinge12/capset-capacity-bound/tree/9e6632aea4ba76622e99885651350e9079aebe4c/certs). The candidate uses its own five rounds of strict spectral comparisons starting from the elementary base 2. The first round targets 2.229315. Its dependence on Lu concerns the mathematical construction and filling argument. The new calculation starts from its own seed. The two numerical verifiers and the Lean synchronization and spectral statements still leave that transfer to written mathematics. A separate [complete-cap construction](https://arxiv.org/abs/2601.16917) reports 124,928 points in dimension 15, equivalent to a base of about 2.18664 from powers of that example. Completeness refers to the inability to add a further site. It gives no guarantee of maximum size.

The [Ellenberg–Gijswijt upper-bound method](https://arxiv.org/abs/1605.09223) gives an upper base around 2.756 in the catalogue. Neither the new candidate nor a lower bound for a relaxation such as a moment program supplies an interval asymptotic. The finite field, an integer interval and a relaxed optimization problem have different feasible sets.

## Verification record for this comparison

- The source audit checked the original problem in Erdős's surveys. The current problem-registry page was inaccessible during this pass. The assessment that the asymptotic remains open reflects the primary literature and project evidence examined. It is not certification by the registry.
- At [Atlas revision 58561c07](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e), Python 3.12.10 replayed [windows.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/windows.py), [controls.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/controls.py), [optimal.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p11_staircase/optimal.py) and [check_five.py](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/scale_stability/check_five.py) with bytecode writing disabled. All four completed successfully.
- The first replay returned the reported linear densities through 16 and grid optima 1/2 and 7/12 over 7,200 windows each at lengths four and five. The second reproduced active-label peaks 2, 4 and 6, and the 36-point example at radius 5 and shift 6. The continuous two-interval calculation returned the same two optima after 132 and 489 branches including the roots. Its restrictions matter because the constant-weight scheme changes the test. The fourth program found eight feasible cases among 512, six ordinary lifts and two positive costs. Its finite tests counted 3,960 and 501 constant-weight progressions in the two sample spaces.
- Separate 52-digit decimal arithmetic recalculated B at the reported rational endpoints, the coefficient table and the percentage changes. Those numerical checks take the mathematical inputs as given. The program replays use the authors' implementations. This chapter does not claim an independent proof of the geometric estimates, the asymptotic constructions, any entire external Lean project, or a global priority search. The companion scholarly review gives the input identifiers, corrections to the older source list, a direct check of the fits and questions for an independent referee.
