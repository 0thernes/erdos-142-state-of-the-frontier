# Reading the evidence

[Frequently asked questions](faq.md) · [Source guide](PUBLIC_MAP.md) · [Verification instructions](../REPLICATION.md)

## Mathematical objects

| Term | Meaning in this edition |
|---|---|
| AP | An arithmetic progression. In an interval take k successive terms starting at a with a fixed positive difference d. |
| rₖ(N) | The largest number of elements one can keep among the first N positive integers while avoiding a k-term AP. |
| Asymptotic equivalent | A formula fₖ(N) for which rₖ(N)/fₖ(N) tends to one at fixed k. Computing rₖ(N) again under another name fails the intended request. |
| Lower variant | The named formal target asking for rₖ(N) = o(N/log N). Despite the label it asks for an upper estimate, with the ratio tending to zero. |
| Construction | A family of admissible examples. Its size supplies a lower bound on the maximum. A smaller loss in the exponent produces a stronger lower estimate when the exponent scale is fixed. |
| Base and exponent | The three-term comparison writes loss in base two against √log₂ N. Changing logarithm bases changes the coefficient. A fifth-term comparison on a cube-root scale answers a different question. |
| Doubling | Comparison between rₖ(2N) and rₖ(N). A lower bound on this ratio is a uniform growth guarantee. It need not imply the ratio converges. |
| Witness and certificate | A witness is an example. A certificate is evidence a checker can validate for a specific assertion, such as excluding a larger example under an encoding. |
| Blocker | A set meeting every affine line. Its complement contains no entire line. In AG(3,5), the 125 triples of residues modulo five, each line has five points. |
| Bounded step and cutoff | A restriction to differences d from 1 through D. Each table cell fixes k and D. An infinite periodic word repeats a finite list of choices. |
| Cyclic set | A set of residues where addition wraps modulo the period. Arithmetic progressions there can cross the boundary of an interval. |
| Strong power and capacity | Vertices of a graph power are words. Distinct words are adjacent when each coordinate is equal or adjacent. An independent set supplies a lower bound on Shannon capacity after taking the corresponding root. |
| Operator and transfer | An operator describes an update rule in a construction. A transfer is the separate argument connecting a property of that model to the claimed sets of integers. |

## Verification and records

A **Lean declaration** states a theorem with its assumptions. **Mathlib** supplies libraries used by many Lean proofs. A **comparator** checks a selected target. A **replay** reruns a specified calculation or build. A **receipt** records the outcome. **Exhaustive** refers to the stated search domain. A **reduction** must justify why that domain covers the claim.

A **pin** is a fixed source revision. A **fork** inherits project history and may diverge. An **attestation** ties particular bytes to a workflow identity. A **crosswalk** connects related entries in different catalogues. A **decision** records a research or dissemination target and its status. Each review **tier** combines three source criteria. A green status only has the scope of the underlying check.

The **Atlas** explores records. The **Lab** presents bounded verification tasks. The **dossier** follows the 28 decisions. The **report** includes that dossier plus the comparison and its source audits. The **Mega Atlas** is a separate catalogue summarized in the [portfolio](../Portfolio.md).
