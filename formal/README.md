# What the Lean proofs say

These three files are unchanged Git blobs from the [five-term study](https://github.com/0thernes/erdos-142-atlas/tree/58561c07aa30982ed1fe9545a3eb8e961358403e/lab/h5_five) and retain the [original license](../data/atlas-LICENSE). Each imports only Std. No Mathlib checkout is needed. The use of Lean 4.35.0 here is independent of the separate Ten Frontiers toolchain.

| Source | Positive claim | Remaining dependency |
|---|---|---|
| [Witness70](Witness70.lean) | An explicit Boolean function on 125 points selects 70, and every line of nonzero direction has an omitted site. | This is the known lower example. No upper exclusion follows from existence. |
| [Chart5](Chart5.lean) | The coordinate change transfers the full right-progression test to the affine line test. | This concerns the specified multiplication and the five-term predicate. |
| [Pencil54](Pencil54.lean) | Arithmetic implications from plane, pencil and parallel-class data, including the four allowed profiles. | Deriving those data from the geometry and completing the search are separate obligations. |

Run `python -B formal/replay.py` with the pinned toolchain installed through elan. It checks the source identities against the corpus, runs one file at a time, treats warnings as errors and compares all six printed dependency lines with the saved text. The optional `--records` mode uses the stored results and needs no Lean installation. The commands do not invoke an independent kernel or a comparator.

The [five-term workflow](../.github/workflows/formal.yml) runs fresh proofs when this kit or its source catalogue changes. The portable edition check uses only the saved reports. Both modes require one Atlas catalogue row per proof, the pinned source bytes, the exact theorem names in order and the expected axioms for each theorem. Nine negative controls exercise repeated, missing, permuted and substituted declarations, changed dependencies and incorrect catalogue entries. For example, swapping the two single-line reports used to pass the offline count check. It now fails before Lean starts. The fresh run also checks the installed Lean version.

The initial Witness70 replay used a memory limit of 1500 MiB and stopped during kernel reduction. That attempt produced an error and an unusable dependency line. All three files subsequently passed with `-j1 -M8300 -s65536`. Only the successful output is in the three transcripts. The budget is a ceiling, with no implication that all of it was needed. The exact lower theorem, two controls and geometric enumeration are covered in [the finite audit](../Finite.md).

The distinction is testable. A 71-point example would leave every one of these six Lean declarations intact. It would defeat the claimed exclusion and require a new review of the computational argument.
