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
