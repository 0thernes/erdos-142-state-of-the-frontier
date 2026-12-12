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

[Igor Silva’s 5 December preprint](https://hexagonmath.org/pdf/2612.00512v1#page=1), also [indexed by aiXiv](https://aixiv.online/abs/2612.02282), reports a maximum of **31** for four-term progression avoidance modulo 101, with 16 affine classes. The [reproduction section](https://hexagonmath.org/pdf/2612.00512v1#page=6) credits the Left to Solve marathon and OpenAI Codex assistance. Lean covers representative checks and an implication from a complete register. A C++ checker handled the full register. The paper explicitly leaves full kernel replay open.

One representative fits inside [0,75]. The [OEIS interval sequence](https://oeis.org/A003003) lists **35** at N = 76 in its [data table](https://oeis.org/A003003/b003003.txt). The four-point difference reflects the choice of comparison. The 31-point construction attains the claimed modular optimum and falls short of the listed interval value. Count the preprint and its index entry once.

## How far the 0thernes registration travels

At Palomar revision 2558, the exact-repository queries for [Ten Frontiers](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-ten-frontiers), [Atlas](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-atlas) and [Dossier](https://data.palomar-registry.org/api/v1/results?repo=0thernes/erdos-142-frontier-dossier) returned one, zero and zero entries respectively. These are dated search observations. [Palomar’s documentation](https://palomar-registry.org/about) separates mechanical proof checks from automated editorial assessment.

[PALOMAR-2026-12-07-000031 v1](https://data.palomar-registry.org/entries/PALOMAR-2026-12-07-000031-v1.json) credits Alexander Stephen Donahue with formalizing six statements drawn from work by Sabatini, Csajbók and Nagy, Karingula and Lovett, and Elsholtz and Roth. It records Lean 4.35.0 at e7743b1, with con-ron and nanoda named in the verification record. The [later toolchain](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/lean-toolchain) is Lean 4.36.0.

For both later files below, restoring LF line endings reproduced the recorded Git blob IDs. Their SHA-256 values match the registry’s challenge and solution digests in full.

| Later file at 3052834 | Bytes | SHA-256 prefix |
|---|---:|---|
| [PalomarChallenge.lean](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/PalomarChallenge.lean) | 9,726 | `27752537b1a59076` |
| [PalomarSolution.lean](https://github.com/0thernes/erdos-142-ten-frontiers/blob/30528345af76f4597fff1fab317832fef6ad5cdd/PalomarSolution.lean) | 19,980 | `75927481eff2e9aa` |

That comparison establishes continuity of these two files. The registration applies to the earlier project revision and excludes the later capacity study. No new Lean builds or source searches over mathematical objects were run for this note. This was a targeted public-source review, without a claim to exhaustive coverage or priority.
