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

The [review of the literature](Literature.md) distinguishes authorship of an existing question from a project's formulation of a research target. Corrections to the historical text here leave the original supplied files intact. The numerical examples can be varied in the verification lab.
