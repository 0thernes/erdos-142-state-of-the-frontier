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
