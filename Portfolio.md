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
