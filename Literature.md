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
