# Scholarly review of the interval bounds and case studies

**Edition 1.4.0 · 15 December 2026 · Erdős problem 142**

This evidence note accompanies [the comparison of interval bounds](../Literature.md) and [the mathematical case studies](../Case-studies.md). It gives the search scope, corrects older statements against the supplied editions, and records additional numerical checks. It distinguishes the mathematics of Alexander Stephen Donahue and collaborators from results credited to other authors. The audit and prose were prepared with AI assistance. Independent expert review and worldwide priority remain outstanding.

**Main conclusion.** The strongest direct gains found here concern explicit constants in particular constructions, comparison inequalities for the true maxima, and exact or conditional results for related functions. No source examined supplies an independently specified equivalent for rₖ(N) at every sufficiently large N. An error tending to zero in the logarithmic deficit would suffice. Merely knowing its power would leave much larger errors possible.

## Evidence and search scope

The research snapshot uses [Atlas 58561c07](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e), [Dossier 9a79fe57](https://github.com/0thernes/erdos-142-frontier-dossier/tree/9a79fe57fe9f820a6bf9f22bde6a8094e817b2ce) and [Ten Frontiers 30528345](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd). Earlier commits remain relevant when identifying an original witness or a correction. A repository pin establishes provenance. A passing test constrains a mathematical claim only to the extent that its definitions and inputs represent that claim.

The historical comparison used the supplied 112-page *Erdős #142 — The Joint Fixed Point*, v0.24.3, dated 8 December 2026, research input 5217a6aa, and its accompanying math-only audit. The review covered the extracted text across all 112 pages, including the full source list S01–S84 on pp. 56–65, and checked disputed wording against the dated text. The rounding symbol on p. 19 was checked against the rendered page. Reading the text does not independently verify every cited proof or embedded calculation. A page reference below means that PDF, even when another file with the same version differs. These are the SHA-256 identifiers of the two inputs.

| Input | SHA-256 |
|---|---|
| Joint Fixed Point PDF | `da38643276e453d31a9e4286f047d80cb3f908cddfb80c57d409847887295fb0` |
| Math-only forensic audit | `4953d6904b0939ee30b2176e9cb1a1410749072be7f987774bc24e9f507b0e42` |

The supplied independent-research playbook informed the checks of statement fidelity, attribution, numerical controls, dependencies and reproducibility. This was a focused desk review. No claims are made for external refereeing, fresh multi-kernel verification of every dependency or completion of every process in that playbook.

### How the literature was tested

| Question | Searches and primary checks | What would change the comparison |
|---|---|---|
| What did Erdős request? | Original surveys under “order of magnitude”, “asymptotic formula”, and the adjacent ratio. Compared the current formal question and its variants. | A more precise original requirement would change the target. A formal proof with a self-referential answer would leave the substantive problem open. |
| Did the upper power change? | Searched Roth, Raghavan, 1/6, logarithmic loss, iteration, Szemerédi, four and five terms, and quasipolynomial bounds. Compared the preprint theorem, its auxiliary result, the cited source and the formal interface. | A repaired or superseding argument could change confidence in the sixth-root benchmark. Removal of the iterated logarithm alone preserves the exponent. |
| Are the construction comparisons current? | Searched Rankin, O’Bryant, Hunter, five-term constructions, Behrend, non-midpoint reducibility, affine and two-state towers, as well as 5.419596 and 2.505367. Read the live [4c table](https://teorth.github.io/optimizationproblems/constants/4c.html) and the later [public witness discussion](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111). | A stronger public witness outside the catalogue could narrow the measured gain. Only matched geometry and an identified transfer support a direct comparison. |
| Which cap-set figure belongs beside the candidate? | Searched Lu, cap-set capacity, 2.22965, Linge and related certificates. Checked [4a](https://teorth.github.io/optimizationproblems/constants/4a.html), Lu’s paper, the gadget record and the project’s verification boundaries. | A higher rate may arise from a different alphabet or walk. A smaller complete cap can answer a different question. |
| Who owns the counting question? | Searched Cameron–Erdős, progression-free subsets, logarithmic density, deferred constraints, Yang and Pollard. Traced the named question through two earlier papers and separated Yang’s announcement from his longer argument. | An all-length theorem with relative error tending to zero would settle that counting question. An equivalent for the maximum would still need an explicit evaluation. |
| What does the nearby literature concern? | Checked short references to saturation, lifted optimization, cap sets, pseudorandom sparse sets, arithmetic configurations, and the distinction between degree and difference cutoff. | Statements about another ambient group, edge convention, degree, averaging measure or asymptotic parameter require a transfer theorem. |

Web and GitHub searches were selective. Search-engine recall, delayed indexing, mutable comments, private manuscripts and work circulated in different terminology limit negative findings. The latest displayed 4c and 4a rows observed were Kawane and Linge, both starred. For 4c several repository claims lay beyond that list. The latest response retrieved on the cited two-state discussion was Deldor14’s 10 December refinement. Failure to find a still stronger comparable result does not establish priority. The live problem page could not be read in this pass. The historical question, formal template, papers and mathematical evidence are the basis for the status assessment.

## Where the older source list needs qualification

Each entry identifies what the cited work supplies. “Source inspected” refers to reading the statement or the indicated proof passage. The independent calculations appear later. Numbers S01–S84 identify the old paper’s bibliography, not a new quality scale.

### Problem, upper bounds and formal scope

| Old entries | Source and locator | Reading used in this edition |
|---|---|---|
| S01–S06, S38 | [Erdős 1980, pp. 91–92](https://www.renyi.hu/~p_erdos/1980-03.pdf#page=4), [1981, II.1](https://www.renyi.hu/~p_erdos/1981-16.pdf#page=4), [formal template at 26633558](https://github.com/google-deepmind/formal-conjectures/blob/26633558c2ae9571bcfbe754c0ec0f0d2f21cb22/FormalConjectures/ErdosProblems/142.lean) | Distinguish an order estimate from a relative equivalent. The template leaves the answer unspecified. Setting the answer to the extremal function itself supplies no estimate. |
| S09 | [Raghavan v3, Theorem 1.4](https://arxiv.org/pdf/2603.27045v3#page=2), [Theorem 4.9](https://arxiv.org/pdf/2603.27045v3#page=19), [Schoen–Sisask, Theorem 5.1](https://arxiv.org/pdf/1408.2568#page=12) | The abstract loses one power of ln ln N and the displayed theorem loses one sixth. The cited almost-period result guarantees shifts in kT−kT. The printed convolution statement changes that condition. The finite objection is reproduced below. |
| S10–S12, S72 | [Earlier logarithmic result](https://arxiv.org/abs/2007.03528), [Kelley–Meka](https://arxiv.org/abs/2302.05537v6), [published Bloom–Sisask account](https://msp.org/ent/2023/2-1/p02.xhtml), [later improvement, Theorem 1](https://arxiv.org/pdf/2309.02353#page=1) | The power 1/12 is enough for the wide adjacent-index range. The later note proves 1/9 and sketches a possible stronger 5/41 choice. These two Bloom–Sisask contributions should have separate entries. |
| S13–S14, S73 | [Green–Tao](https://arxiv.org/abs/1705.01703), [Leng–Sah–Sawhney on five terms](https://arxiv.org/abs/2312.10776v2) and [on all fixed lengths at least five](https://arxiv.org/abs/2402.17995v2) | The four-term published comparison saves a power of ln N in the denominator. The latter two works put a power of ln ln N in a negative exponential. Constants vary with k. |
| S21–S24 | [OpenAI paper, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf), [model](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean#L31-L42), [conclusions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean#L24-L39), [comparator scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) | One revision, three scopes. The manuscript has (ln N)^ε in the exponent, the Lean library has (ln ln N)^(1+η), and the selected comparison asks about divergent reciprocal sums. Secondary summaries confer no extra verification. |
| S28 | [Withdrawal record](https://zenodo.org/records/24643030), [metadata](https://zenodo.org/api/records/24643030), [aiXiv listing](https://aixiv.online/abs/2611.03316), [colliding arXiv number](https://arxiv.org/abs/2611.03316) | The archived response is a withdrawal dated 2 December 2026. The numerical identifier on arXiv refers to graphene. The loss-free 1/6 claim has no place in the active bounds. |
| S64–S67 | [Lewko](https://arxiv.org/abs/2605.19310), [Shao](https://arxiv.org/abs/2611.29676), [complete cap sets](https://arxiv.org/abs/2601.16917), [Zhi](https://arxiv.org/abs/2610.03750) | A different proof of Roth, sparse cyclic sets with few triples, a complete finite cap and a density increment for configurations answer four different questions. None raises the interval construction endpoint here. |

### Constructions, counting and finite models

| Old entries | Source and locator | Reading used in this edition |
|---|---|---|
| S15–S17, S45, S76–S77 | [O’Bryant, Corollary 1 and definition of D-progression](https://arxiv.org/pdf/0811.3057v3#page=2), [Hunter, Theorem 1 and §5.2](https://arxiv.org/pdf/2401.16106v3#page=11), [joint EHPS manuscript](https://arxiv.org/abs/2406.12290), [Elkin](https://arxiv.org/abs/0801.4310), [Green–Wolf](https://arxiv.org/abs/0810.0732) | Hunter’s original manuscript already announces a fractional improvement for general lengths. The joint manuscript supersedes the two early triple papers. Elkin changes a prefactor. P11 compares explicit coefficients against O’Bryant’s formula. |
| S25–S27 | [Balogh–Liu–Sharifzadeh, Question 1.1](https://arxiv.org/pdf/1605.03172#page=2), [Morris–Ortega–Rué, introduction and Theorem 1.3](https://arxiv.org/pdf/2607.17746v1#page=2), [Pollard and OpenAI Codex](https://projectdiderot.com/papers/4d2b4f71-0035-4612-a67e-d0ed7ff74d7d) | Credit Cameron and Erdős for the sharp all-length question. Separate an upper bound up to a constant from relative error o(1), and an infinite subsequence from a set of logarithmic density one. |
| S58 | [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808v1#page=21) and [companion, Theorems 1.1 and 1.3](https://github.com/tianchi-yang/tianchi-yang.github.io/blob/ed337de7f734c1159af4c79864a0122cf1dc4fc6/papers/counting-sets-without-arithmetic-progressions.pdf) | Section 5.2 states the result and moves directly to §5.3. The companion contains the quantitative argument and a comparison involving smaller intervals. The good set can be common to every fixed k. The rate constant can depend on k. |
| S41, S57, S78–S79, S82 | [Elsholtz–Roth](https://arxiv.org/abs/2611.40206), [4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html), [Kawane v4](https://doi.org/10.5281/zenodo.25081227), [three fixed schedules](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/behrend_depth5/COMPARISON.md) | Distinguish 555tery’s two-dimensional area result, Van Horn’s two-band optimization, LaVerdi’s notch, Kawane’s cuts and subsequent two-state work. Preprint statements and self-reported Lean results carry different dependencies. |
| Later witness | [Deldor14](https://github.com/Deldor14/open-math-agents/blob/901dc30a656092214809e79071587d9303dc5f4b/research/erdos142-geometry-dossiers/two-state-window/Displacement.md), [Pokulevskii’s package](https://github.com/555tery/quandle-orbit-series/tree/091d255a21a654eb91e83e3b72af43c7ea3cafca/behrend-constant-2505367), [reduced allowance](https://github.com/555tery/quandle-orbit-series/issues/78#issuecomment-7586641111), [volume enclosure](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/tower_envelope/README.md) | Compare the fixed displacement first against the improved allowance 18, then against the earlier 20. The proposed gain of 8.72417 × 10⁻⁸ over the former is the narrower comparison. An independent arithmetic implementation still shares the geometric argument. |
| S57, related finite questions | [Elsholtz–Roth, Remark 6.7](https://arxiv.org/pdf/2611.40206v1#page=25), [Remark 7.4 and Proposition 7.5](https://arxiv.org/pdf/2611.40206v1#page=26), [Hametner–Tyrrell](https://arxiv.org/abs/2606.12194) | Distinguish attainment for reducible sets from the earlier strictness for progression-free sets. The potential question uses the exact domains before deletion. The grid averaging principle predates the project’s smaller grid cap. |
| S60–S61, S69 | [Csajbók–Nagy, cyclic sets](https://arxiv.org/abs/2606.30186) and [earlier work](https://arxiv.org/abs/2401.06283), [interval construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/CsajbokNagySaturation.lean) | The cited cyclic theorem and R-complete construction are external. Separate their formalization from interval adaptations and claims about the largest possible set. |
| S62–S63, S71, S78, S80–S81, S84 | [Lu](https://arxiv.org/abs/2611.30110), [4a catalogue](https://teorth.github.io/optimizationproblems/constants/4a.html), [Linge](https://github.com/Jacklinge12/capset-capacity-bound/tree/9e6632aea4ba76622e99885651350e9079aebe4c/certs), [32-step project](https://github.com/0thernes/erdos-142-ten-frontiers/tree/30528345af76f4597fff1fab317832fef6ad5cdd/capacity32), [Karingula–Lovett](https://arxiv.org/abs/2609.27044) | Lu supplies the alphabet and filling mechanism. LaVerdi and Linge supply earlier synchronizer improvements. The project’s five numerical rounds begin at 2. The slice-rank obstruction is about specified tensors, and AI search benchmarks are distinct from analytic evidence. |
| S07–S08 and the later triangle | [Size-refined counts](https://oeis.org/A334187), [last-point counts](https://oeis.org/A334892), [reconstruction code](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/interval_shape/check_rows.py) | Distinguish OEIS contributors Alois P. Heinz and Fausto A. C. Cariboni from the later reconstruction and log-concavity tests. Five of the six failures through 80 occur within the direct table’s range through 70. Arithmetic extraction alone does not confer priority for the data. |

The remaining historical references concern finite cutoffs, group variants, games, public registries, old local experiments and community commentary. They were screened for relevance. No social post, poll, search-engine summary, project ranking or claim about model capabilities supplied the mathematical benchmark. The [finite review](../Finite.md), [portfolio comparison](../Portfolio.md) and [audit](../Audit.md) handle the related comparisons. This note does not certify all 84 sources individually.

## Adjudication of the earlier claims and the math-only audit

A criticism of an earlier paper can be valid even if a later proof repairs it. The converse matters here as well. Several accurate mathematical objections in the audit address sentences or symbols different from those printed in the supplied PDF.

### The target of the asymptotic argument

* **Order of magnitude, pp. 25–28, 49–50 and 66.** Use the interpretation on p. 49. A bound rₖ(N) = N^(1−o(1)) allows many incomparable sizes. An explicit equivalent implies a two-sided order estimate with constant factors. A leading term for ln(N/rₖ(N)) may leave an unbounded additive error, which becomes an unbounded factor on exponentiation. For instance adding √t to a deficit t preserves the leading term as t → ∞ but multiplies a proposed size by exp(−√t). Resolve each claimed implication by its error term. The prose on p. 66 overstates what is known.
* **Scale comparison, pp. 7–8 and 26.** For fixed k, the density tends to zero by Szemerédi. For fixed N it is one for k > N. The two iterated limits therefore differ. This observation precludes an unrestricted interchange of limits. The stated fixed-k comparison outside a set of logarithmic density zero concerns another regime. Neither furnishes a single fixed-point equation selecting the answer. Even if slow variation were established everywhere, comparing two unknown functions would still require an independent evaluation of one of them. Remove that condition alone as a falsifier of T4.
* **Polynomial degree, p. 13.** The historical MC09 says two definitions coincide at D = 1. [O’Bryant’s definition](https://arxiv.org/pdf/0811.3057v3#page=3) allows a nonzero linear difference of any size. The set {0,2,4} contains such a progression and avoids every three-term progression of unit step. Thus the historical identification already fails for D = 1. Distinguish the degree parameter throughout from the cutoff on the common difference.
* **Countermodel, p. 19.** The supplied page shows a ceiling. With the audit’s a = b = 0.3 and γ = 0.5 the floor would indeed give U(2) = 1 and U(4) = 3. The displayed ceiling gives 2 and 4. The ceiling preserves subadditivity since rounding a sum upward costs at most rounding both summands upward separately. The specific objection concerns an alternative formula. The [later countermodel notes](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/angle28/README.md) discuss which properties can coexist. A model sequence satisfying selected inequalities never demonstrates that actual extremal sizes oscillate.
* **Formal scope, pp. 19 and 42.** Adding a domain hypothesis k ≥ 3 still permits the trivial choice of the unknown answer. Conversely, the distinct variants.lower statement with k > 1 includes k = 2 legitimately because r₂(N) = 1 and N/ln N tends to infinity. A faithful formal statement must express the intended informational content of the answer as well as its domain.
* **Counting, pp. 28 and 60–61.** Correct the ownership of E1 using Cameron and Erdős via Question 1.1 above. Quote Yang’s actual quantifiers from the companion paper. A density-one result allows infinitely many exceptional lengths. It cannot be substituted for a result covering all sufficiently large N.

### Three-term upper and lower estimates

* **Source S28, pp. 3, 14, 24, 29, 32, 52, 55 and 58.** Retire the claimed loss-free upper bound from the active table. The archival withdrawal takes precedence over copied summary prose. The aiXiv identifier creates a further risk of citing an unrelated paper.
* **The excluded logarithmic candidate, pp. 45 and 47.** M06 on p. 47 understates the obstruction. Already the Kelley–Meka bound gives r₃(N) = o(N/ln N), since c(ln N)^(1/12) grows faster than ln ln N for any fixed c > 0. This rules out r₃(N) ∼ N/ln N. The exclusion does not depend on Raghavan's preprint. Page 45 correctly notes that the same reasoning excludes every fixed power of the logarithm.
* **Raghavan and P9.** In the cyclic group of order three take A = M = L = {0}, S = {1}, K = η = k = 1 and ε = 1/2. The positive lower bound on the size of X ⊆ S forces X = {1}. At zero the stated normalized convolution changes by one under shift 1, exceeding ε. A difference of two elements of this X is zero. The example detects precisely why the set of permitted shifts matters. It does not decide whether all subsequent uses admit the proposed replacement. The [P9 study](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/p9/README.md) still needs an independent review of that dependency, the iterative parameter budget and the proposed constant.
* **Units, pp. 15 and 65.** The classical coefficient 2√(2 ln 2) = 2.354820045… rounds to 2.355 at three places. For the older per-coordinate rate 0.559472, the conditional calculation gives 2.588995426… in binary units and 2.155480080… in natural units. This explains the older threshold 2.15549. It does not validate its transfer. See the [fidelity review](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/BEHREND_TRANSFER_STATEMENT_FIDELITY.md). The current comparison uses the newer fixed tower.
* **Uniform tilt, pp. 68 and 92.** With X uniform on {0,…,15}, the mean and variance of Y = (X − 7.5)² are 85/4 and 357. The derivative at zero of relative entropy along the exponential tilt vanishes and its second derivative equals that variance. Page 92 already identifies the entropy calculation. It supplies a useful test of a local implementation, without an optimized interval construction or global geometric bound.

#### Two distinct rules for integer dimensions

For the leading model g(d) = ad + 2 ln(N)/d with a = ln 2 and x = √(2 ln(N)/a), the exact increase from the real optimum to integer d is a(d−x)²/d. Choosing a nearest positive integer hence gives at most a/[4(x−1/2)] for x ≥ 1. The order O(1/√ln N) in the old summary survives. The claimed uniform coefficient needs the selection rule. The [rounding proof source](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/grok-dossier/lean-ci/proofs/BehrendRounding.lean) and p. 89 concern the better of the two adjacent dimensions. The shorthand on p. 67 should specify this.

| N | d | √ln(N) times the increase | Test |
|---|---|---|---|
| 69 | 3 | 0.116628152 | Nearest to x ≈ 3.49529. Exceeds 0.102015. |
| 69 | 4 | 0.090830349 | Smaller objective than at 3. |
| 2^231 | 21 or 22 | 0.102001008 | Tie. Either option exceeds 0.102. |
| 2^465 | 30 or 31 | 0.102007950 | Tie. Confirms the example on p. 89. |

The limiting coefficient (ln 2)^(3/2)/(4√2) ≈ 0.102014805 explains the numerical sensitivity. The objection to a nearest-integer uniform bound is valid. Applying the objection to the optimized rule on p. 89 would conflate two assertions. This calculation concerns one term of the construction and cannot control its other errors.

### Finite claims and proof dependencies

| Historical issue | Resolution in the current comparison |
|---|---|
| Index shift, p. 16 | With ternary digits 0 and 1 at three positions, the seed in zero-based coordinates ends at 13. Sites 14 through 26 are blocked and 27 is addable. In one-based coordinates the corresponding sites are 15 through 27 and 28. |
| Density versus additive sharpness, pp. 10 and 86 | Over a full period with eight occupied sites out of 28, the score 7 × 8 − 2 × 28 is zero. This proves attainment of the limiting slope 2/7. The sharp surplus 30 comes from a different finite witness, 16 occupied sites among 41, as p. 86 specifies. |
| State count, pp. 12 and 36 | The full history has 2D positions. A forecast of 1.44 per additional position translates to approximately 1.44² per additional cutoff if the same factor holds twice. The measured D = 18 to 19 ratio is 14,273,328/7,207,773 ≈ 1.98027. A forecast for the full graph cannot be transferred to a compressed enumeration. |
| Cutoff count, pp. 1 and 102 | The earlier endpoints 84, 34, 24 and 10 give 152 values for k = 3 through 6. Removing the 35 printed baseline cells leaves 117. The subsequent six-term value at 11 makes this 118. Keep both snapshots dated and separate from the eight-column total in [the finite comparison](../Finite.md). |
| Exact cutoff ratios | Having the exact sequence for triples through 84 supplies both arguments of every doubling ratio through 42. The obsolete distinction between exact and enclosed ratios at 26–32 depended on an earlier endpoint. Doubling beyond 42 needs additional exact information or explicit enclosures. |
| Saturation S1, p. 28 | For triples, the [updated interval proof](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SharpIntervalSaturation.lean#L694-L695) gives 17s₃(N)² < 36N for N ≥ 8. The [global statement](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SharpIntervalSaturation.lean#L872-L875) places the maximum of s₃(N)/√N at √(8/3), attained only at N = 6. The [power-of-four construction](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SharpIntervalSaturation.lean#L172-L176) supplies a saturated witness of size 2^n at N = 4^n. This alone gives an upper bound for the minimum. Credit the R-complete construction separately. |
| Remainders in the second-round relaxation, p. 77 | A feasible integral set {1,2,4,5} at length five already has excess 1.5 over half. Three quoted savings of 0.3683708 total 1.1051124. Even a remainder cost of just 4 yields 31.3948876 for length 62, above 31. This breaks the inference. The [newer proof](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lean/SA2FullCerts.lean#L124-L171) handles base lengths 17 through 33 and then adds 17-site blocks. The threshold survives. |
| Decimal and denominator, pp. 77 and 88 | The supplied pages already give 20,715,833/2,500,000 = 8.2863332 and 1,198,211/125,000 = 9.585688. The proposed typographical corrections in the math-only audit do not apply to this copy. There is a separate directional rounding error at 18 sites on p. 77. Since 8.7076514/18 = 0.4837584111…, the stated rational certificate supports the upper bound 0.4837585 at seven decimal places. A bound of 0.4837584 would require tighter evidence. |
| Fixed levels, pp. 1, 77 and 88 | Keep the linear third-round density bracket [952/2475, 7776/20165] separate from the semidefinite problem Q7. For order two the formal N/10, the stronger computer-assisted 384N/2687 and the manuscript on every fixed order have different proof obligations. See [the relaxation comparison](../Case-studies.md). |
| Degree six, later R127 | [Erratum E35](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/docs/ERRATA.md#L43) corrects a comparison across different feasible sets. The 1/6 point uses FeasibleL3PlusF3. The 47/200 upper estimate with a finite correction uses ShearFourierFeasible for n ≥ 4. The pinned link covers n = 4. An inclusion for n ≥ 5 cannot be presumed. The separate arithmetic crossover does not formalize every required cap-number bound. |

Historical file totals, group-model counts and superseded finite brackets should be read in their own units. A declaration count depends on the source tree and naming rule. Labeled presentations can collapse to the same abstract group. A tighter interval can imply the older wider one. None of these provides an independent confirmation of the asymptotic estimate.

## Reproduction notes for additional checks

These checks supplement the project’s numbered receipts. They create no additional receipt or claim of independent refereeing. At Atlas 58561c07, Python 3.12.10 ran the following commands from `lab/p11_staircase`. The first six use the authors’ verification code. The three code blocks below show separate calculations used for this review. Neither exercise replays the full mathematical chain.

| Command | Result observed |
|---|---|
| `py -3.12 -B -X utf8 windows.py` | 7,200 tested windows for each of k = 4 and 5. Optima 1/2 and 7/12 within that grid. |
| `py -3.12 -B -X utf8 controls.py` | Peaks 2, 4 and 6. The shifted example gives 36 points at radius 5 and shift 6. |
| `py -3.12 -B -X utf8 optimal.py` | Restricted continuous optimization, 132 and 489 branches including roots. |
| `py -3.12 -B -X utf8 ../scale_stability/check_five.py` | 8 feasible cases among 512. The two finite examples have 3,960 and 501 constant-weight progressions. |
| `py -3.12 -B -X utf8 ../p9/verify.py` | 18 checks passed. These test specified steps of the proposed repair. |
| `py -3.12 -B -X utf8 ../interval_shape/check_rows.py --fetch` | Five expected OEIS digests matched. Of 1,023 log-concavity tests, six failed. All 944 tests in the selected interior passed strictly. Network access is needed for this command. |

The six failed tests, as triples (length, size, squared count minus product of neighbors), were (58, 18, −33483), (59, 18, −90448), (63, 19, −40726), (64, 19, −180412), (65, 19, −439048) and (74, 21, −1882). The first five are visible from the size triangle through 70. The last requires the longer reconstruction. The digest checks compare downloaded inputs against the expectations in the program. They do not establish the original counts from first principles.

### Recompute the coefficients

This script rounds displays only after evaluating logarithms. The decimal precision suffices to compare the printed endpoints, without certifying the geometric inequalities or replacing a directed interval calculation.


```python
from decimal import Decimal as D, getcontext
from fractions import Fraction

getcontext().prec = 52
a = D(2).ln()

def value(q):
    f = Fraction(q)
    return D(f.numerator) / f.denominator

def coefficient(q):
    return (-8 * value(q).ln() / a).sqrt()

rates = ('0.559472', '0.5603029834', '0.58050963',
         '679229575/1170057365', '0.58050965794', '0.58050965873')
for q in rates:
    print(q, coefficient(q), coefficient(q) * a.sqrt())
base = coefficient(rates[-2])
for old in [D('2.60685'), D('2.5856858564'), *map(coefficient, rates[2:4])]:
    print(old - base, 100*(1-base/old))
print('width', base - coefficient(rates[-1]))
rho = ('3/5 3/5 9/14 31/48 2/3 107/160 163/240 491/720 '
       '199/288 1001/1440 67/96 57/80').split()
for k, u in enumerate(rho, start=5):
    s = (k-1).bit_length()
    v = '1/4' if k<8 else '13/48' if k<12 else '53/192' if k<16 else '19/64'
    total = D(2)**(s-1)
    for q in [u, v] + (['1/16'] if s == 4 else []):
        total *= -value(q).ln()/a
    c = s * total**(D(1)/s)
    old = s * D(2)**(D(s-1)/2)
    print(k, round(c,6), round(100*(1-c/old),2))
```

### Check the individual masks and refit both samples

Execute from the same P11 directory. These SHA-256 values identify the byte streams tested.

| File | SHA-256 |
|---|---|
| finite.csv | `0812233898bf39496ede950fd8e201b63c15c79dc1541257f2e7f627f5b84119` |
| bounds.csv | `c6c35dc64d7772353174c3dde4b721af178479819997f0f753d580a90d78d2af` |

The validation enumerates all possible positive-step progressions in every supplied finite mask. That checks feasibility, declared size and coverage. Establishing that a feasible mask maximizes size is a separate upper-bound problem. The constructed sample takes the authors’ recorded deficits as inputs. The comparison minimizes ordinary squared residuals on the training portion, then measures the root mean squared relative error on the held-out portion.

| Data | Rows | Held out | Coefficient per k | Pooled by exponent | Linear per k |
|---|---|---|---|---|---|
| Finite | 686 | 224 | 17.58463% | 27.83661% | 12.41368% |
| Constructed | 182 | 56 | 1.19153% | 2.52368% | 483.16893% |


```python
import csv, math
from collections import defaultdict
from pathlib import Path

def rows(name):
    with Path(name + '.csv').open(encoding='ascii') as f:
        return list(csv.DictReader(f))

for which in ('finite', 'bounds'):
    groups = defaultdict(list)
    seen = set()
    for row in rows(which):
        k = int(row['k'])
        if which == 'finite':
            N, r = int(row['N']), int(row['size'])
            mask = int(row['mask_hex'], 16)
            assert mask.bit_length() <= N and mask.bit_count() == r
            S = {i for i in range(N) if mask >> i & 1}
            for a in range(N):
                for d in range(1, (N - 1 - a) // (k - 1) + 1):
                    assert any(a + i*d not in S for i in range(k))
            x, y, train = math.log2(N), math.log2(N/r), N <= 48
        else:
            N = int(row['log2_N'])
            x, y, train = N, float(row['bound_loss_bits']), N <= 2**16
        assert (k,N) not in seen
        seen.add((k,N))
        groups[k].append((x, y, train))
    scales = range(16,65) if which == 'finite' else [2**j for j in range(8,21)]
    assert seen == {(k,t) for k in range(3,17) for t in scales}
    for method in ('each','pool','linear'):
        errors = []
        for k, records in groups.items():
            s = (k-1).bit_length()
            p = 1 if method == 'linear' else 1/s
            target = [j for j in groups if (j-1).bit_length()==s] if method == 'pool' else [k]
            train = [(x**p, y) for j in target for x,y,b in groups[j] if b]
            c = sum(z*y for z,y in train) / sum(z*z for z,y in train)
            errors += [(c*x**p/y - 1)**2 for x,y,b in records if not b]
        print(which, len(seen), method, len(errors), round(100*math.sqrt(sum(errors)/len(errors)), 5))
```

### Verify small finite examples and exact differences

The following controls enumerate subsets directly on small inputs and compare the relevant fractions using exact arithmetic. They deliberately avoid importing the search implementation. They establish only the displayed examples and differences.


```python
from itertools import combinations
from fractions import Fraction

def stats(H,k):
    edges = [set(E) for E in combinations(sorted(H),k)
             if len({b-a for a,b in zip(E,E[1:])}) == 1]
    row = [sum(not any(e.issubset(S) for e in edges)
               for S in combinations(H,j)) for j in range(len(H)+1)]
    r = max(i for i,c in enumerate(row) if c)
    return len(edges),sum(row),r,row[r]

assert stats([0,1,2,3,6],3)[:2] == (3,23)
assert stats([1,2,3,4,6,7,8,10],3) == (9,125,5,7)
assert stats([1,2,3,4,6,7,8,9],3) == (8,124,5,4)
assert [stats(range(n),3)[2] for n in (5,8,10,16)] == [4,4,5,8]
assert [stats(range(n),4)[2] for n in (2,4,5,8)] == [2,3,4,6]
assert Fraction(3,4) - Fraction(3,5) == Fraction(3,20)
assert Fraction(952,2475) - Fraction(8,21) == Fraction(64,17325)
assert Fraction(7776,20165) - Fraction(952,2475) == Fraction(9704,9981675)
assert Fraction(2,5) - Fraction(163,441) == Fraction(67,2205)
print('controls passed')
```

## Questions for an independent reviewer

1. Does the improved height allowance 18 apply over every boundary of the specified tower, with the same displacement and normalization used in the enclosure? Which geometric statements remain shared assumptions of both numerical checks?
2. Does the corrected difference-set version of the almost-period result apply at each invocation in the P9 proof, with enough room for normalization, iteration losses and the claimed range N ≥ 16?
3. In the five-term construction, does centering and subtracting consecutive low prefixes rule out every exceptional carry before the degree-two projection? Does the polynomial cost remain negligible with the chosen dimension?
4. Does the 32-step synchronizer certify the grouped transport and filling maps with the exact endpoint convention used for the capacity claim? Which finite and asymptotic steps would a fresh implementation need to recheck?
5. In the finite examples, are strictness, attainment, cyclic wraparound, deletion order and the choice of a potential all expressed with the same quantifiers as in the external question? Are the sharp cases tested as well as the impossibility claims?
6. For each computer-assisted result, can a reviewer regenerate the instance from the mathematical definition and relate the checked certificate to that instance? Which proof checks rely on native execution, trusted preprocessing, numerical interval libraries or a separate paper argument?

A successful answer to one of these questions updates the corresponding result. An asymptotic formula for problem 142 would still require a single independently specified approximation with relative error tending to zero for the true interval maximum.
