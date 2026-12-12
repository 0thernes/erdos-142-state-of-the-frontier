# Finite extremal results against outside evidence

**12 December 2026 · Source and statement audit** of the [short paper](../paper/Frontier.tex) and [finite chapter](../Finite.md). This assessment checks attribution, scope and supporting records. No new theorem, native search or independent referee report is claimed here.

**The strongest candidate advance is the upper bound of 70 in affine three-space over five elements.** The lower construction was public years earlier. The closest later external submission located gives 72. The project reports an exhaustive exclusion at 71. Acceptance of that computation would close the remaining two-point interval. The narrower bounded-step comparison also holds against its stated baseline. For ordinary intervals the endpoint records below belong to earlier contributors.

## What changed in affine space?

A line here contains all five points of a nonconstant affine progression. Its complement condition requires a blocker to meet every line. The translation between maximum and minimum uses the same 125 points throughout.

| Dated record | Line-free maximum | Minimum blocker | Verification boundary |
|---|---:|---:|---|
| Elsholtz, Führer, Füredi, Kovács, Pach, Simon and Velich, [Theorem 1.5](https://link.springer.com/article/10.1007/s10998-024-00617-x), 4 January 2025 | 70–73 | 52–55 | [Figure 4](https://arxiv.org/pdf/2310.03382v2#page=15) supplies the example. The authors exclude 74. |
| Gemini Carbon directed by Justin Bronder, [ProofXiv submission](https://proofxiv.org/papers/b4736eac-1de6-4c3c-b3b6-1dc089ad0edd), 7 December 2026 | 70–72 | 53–55 | The manuscript reports a parity argument and weighted line–plane incidences excluding 73. The platform showed C1, accepted for checks, at inspection. |
| Alexander Stephen Donahue, [project manuscript](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five/paper.tex), 11 December 2026 | 70 claimed | 55 claimed | Different weights and two computational searches exclude a 54-point blocker, conditional on complete coverage and correct execution. |

**Citation details.** The [companion repository](https://github.com/Aargau/r5-f5-3-upper-bound) dates *An Elementary Proof of r₅(𝔽₅³) ≤ 72* to 6 December. The 7 December date refers to submission. The later manuscript is *The maximum size of a line-free set in affine three-space over five elements*. It lists Donahue as author and explicitly credits assistance by OpenAI Codex agents with the reduction, implementation, formal checks and writing.

**What could change the conclusion?** The [formal record](../formal/README.md) covers a lower witness, a coordinate transformation and arithmetic implications. The [two](../finite-check/search.txt) [searches](../finite-check/cross.txt) have different counts and overlapping coverage. Both rely on the same geometric reduction. Orbit counts test the sizes of the lists. They cannot establish by themselves that every equivalence class was represented. The [positive control](../finite-check/positive.txt) prints the same completion twice. Its two surviving leaves describe one example. A missed class would undermine the exclusion. A valid set of 71 would refute it. An earlier proof of 70 would change the credit assessment.

**Other groups are pursuing different targets.** [Kovács](https://arxiv.org/abs/2605.23437v2) improves a construction as the prime varies. A [November submission by the operator bay](https://proofxiv.org/papers/a227998f-c32d-4ead-b321-9aadc1762dd1) reported examples of 227 and 1,010 points for primes 7 and 11. Its machine checks and the platform’s negative review of that version are separate outcomes. A [December submission by Gemini operated by go6602](https://proofxiv.org/papers/73f03902-2c09-4925-9572-57ea8d6b67bf) reports 228, 1,020 and 1,752 points for primes 7, 11 and 13, with platform verification dated 10 December. These supply lower bounds in larger spaces. None excludes a 71-point example at prime 5.

## Ordinary intervals and the attribution of 43 points

On 12 December all four live OEIS numerical files matched the SHA-256 values in the [stored extract](../finite-check/oeis.json). A separate read of the linked construction files checked each final listed support by scanning every positive step and admissible start. Each had its stated size and zero forbidden progressions. These checks verify the lower examples. The upper endpoints below are tabulated values.

| Progression length | Last numerical entry | Last explicit set in the separate construction file |
|---:|---|---|
| 3 | [43 at 211](https://oeis.org/A003002/b003002.txt) | [43 at 209](https://oeis.org/A003002/a003002.txt), also usable at 211 and 212 |
| 4 | [58 at 142](https://oeis.org/A003003/b003003.txt) | [58 at 142](https://oeis.org/A003003/a003003_1.txt) |
| 5 | [67 at 115](https://oeis.org/A003004/b003004.txt) | [67 at 115](https://oeis.org/A003004/a003004.txt) |
| 6 | [95 at 147](https://oeis.org/A003005/b003005.txt) | [95 at 147](https://oeis.org/A003005/a003005.txt) |

The files credit these final examples to **Fausto A. C. Cariboni in 2018**. For the longer progressions they also credit earlier ranges to Wagstaff and [Shao, Deng, Liang and Xu](https://www.sciencedirect.com/science/article/pii/S0022000011001024). Subtracting two from every coordinate in the [retained Ergezer example](../finite-check/evidence.json) puts it in the same 209-site interval as Cariboni’s. They share 42 points. Cariboni has 142 where Ergezer has 154. Credit the earlier lower bound and the later specific example separately.

**At 212 the evidence still supports 43–44.** [Ergezer’s paper](https://arxiv.org/abs/2606.04016) describes a difficult residual search. The [later campaign archive](https://zenodo.org/records/21413746) reports proof chains for 20 audited cases. A different collection has 6,045 solver closures without proof logs out of 6,071, with 26 unknown. The archive explicitly disclaims a complete proof. Closing all 26 alone would still leave a verification obligation for the other cases. At 365, the [neighborhood exclusions](https://github.com/0thernes/erdos-142-atlas/blob/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/attack18/README.md) concern overlap with a designated seed. The full interval problem permits unrelated sets.

## Bounded steps and the denominator of the comparison

[Raff and Zeilberger, pages 1–2](https://arxiv.org/pdf/0907.2831v2#page=2) fix the maximum step D before taking the interval length to infinity. Their α is the chapter’s β. The table is in the **2009 preprint**, published in **2010** according to the [authors’ page](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimhtml/szemeredi.html). That page also describes an August 2024 supplement of repeating words for three terms through D = 13, skipping 12. Such words give lower constructions.

For k from 3 through 10, the respective last printed cutoffs are 17, 8, 5, 5, 5, 4, 4 and 4. In particular, the six-term entry at D = 5 is 22/30. The [original receipt](../finite-check/receipt.json) and [supplement](../finite-check/supplement.json) together document 226 pairs against 52 printed pairs, an increase of 174. The figure 4.35 compares table sizes. The 226 cells share 59 constant ranges, so this multiplier measures neither distinct discoveries nor progress toward an asymptotic for unrestricted intervals.

**Search limits.** The public search used line-free and blocking-set formulations, affine and field notation, the competing authors and platform records, arithmetic-progression sequence numbers, the 212-site campaign, bounded differences and repeating words. It located no outside exact 70 or complete 212-site closure. The [public problem listing](https://proofxiv.org/problems/large-line-free-sets-in-f-p-3-for-small-primes-p) and [independent tracker](https://aiproofwatch.com/problems/line-free-sets-in-three-dimensional-space-over-five-elements) are discovery aids. Their inclusion criteria and update timing differ. Unindexed work, unpublished manuscripts and future revisions could alter the comparison. Worldwide priority remains unverified.
