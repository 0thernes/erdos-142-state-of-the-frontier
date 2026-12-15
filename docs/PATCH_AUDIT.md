# What changed after the first field comparison

**Edition 1.4.0 · 15 December 2026** (incorporating 1.3.0 patch audit) · [Earlier edition](https://github.com/0thernes/erdos-142-state-of-the-frontier/tree/23e022e8dcaf09fef3ccd245447282ae5c0a9c30) · [Previous audit](RECHECK.md) · [Research index](PUBLIC_MAP.md)

## Who is ahead?

A single ranking would count the wrong things. This review asks which result changes the bound, what proof supports it, and which part remains conditional. It rechecks the public record without extending the mathematical searches.

| Question | Evidence that decides the comparison | What would change the verdict |
|---|---|---|
| Has anyone produced the requested asymptotic? | No qualifying equivalent surfaced. The [formal comparison](FORMAL_LANDSCAPE.md) documents a checked target that allowed re-enumeration. The public conjecture file separates several different goals. | An explicit formula with ratio tending to one for the intended lengths and an argument that survives checking. |
| Who leads on upper estimates? | Kelley and Meka, Bloom and Sisask, Raghavan and the OpenAI team are relevant to different strengths and lengths. [Interval audit](INTERVAL_AUDIT.md) distinguishes the preprint, the auxiliary statement under challenge and the Lean conclusion. G02 reports a substantially developed triple formalization. | A repaired or invalidated argument, a stronger uniform estimate, or a replay that changes which full theorem is known to be formalized. |
| How much of the closest construction is ours? | The [coefficient table](../Literature.md) follows the common geometry and numerical witness. Most of the gain against a distant baseline belongs to earlier contributors. The claimed increment over the nearest matched calculation is about 0.00000348%. | A sharper earlier witness or a failure of the transfer from the operator to integer sets. |
| What could be strictly ahead? | [Affine case](FINITE_AUDIT.md). The existing 70-point example sets the floor. A public submission reports 72 as an upper bound. The candidate exclusion in this project removes the last two possibilities under the stated reduction. | A missed orbit, a 71-point example, a defect in the common reduction or evidence of an earlier matching upper result. |
| Who contributed software or an intermediate step? | G04 isolates a real-variable implication. G08 packages a supplied estimate. G09 bridges an upstream theorem. G17 and G22 document workflows. A harness, lemma, bridge and end theorem have separate credits. | An exact declaration, proof log or paper that discharges the missing premise or demonstrates an independent result. |

## Corrections that affect quotation

- **F08** had assigned the Lean threshold to the wrong length. The [manuscript](https://github.com/dhrstrijker/roth-cone-tower-diamond/blob/3eafa7520bcba2c56e42603ef81edb311c1f1283/paper/main.tex#L126-L154) reports C₃ below 2.50735 in Lean. The argument below 2.50725 for C₄ has a written and computational basis and also applies to triples according to the author.
- **F09** distinguishes the author's approved AI comment from the calculation of additional digits. The earlier Deldor14 displacement paper also contains three precision levels. The exact input to the logarithm matters. The [Kawane review](https://www.erdosproblemaday.com/submission/rcdd3p) checks a numerical certificate with one AI reviewer. It leaves parts of the transfer unchecked.
- **F11 and F17** now link the actual manuscripts. A reachable directory is weak evidence for a specific statement. Repeating its URL made the earlier record appear better supported than it was.
- **F16, F18 and F22** distinguish the status of the 72 submission, the date printed on Silva’s paper versus its posting, and the meaning of logarithmic density one. The counting comparison includes the Pollard and OpenAI Codex credit. The [short paper](../WhitePaper.pdf) corrects the original Erdős title.
- **Source coverage** includes 24 unique public search returns and seven purposive checks, with dates and 30 commit links. The empty result remains visible. Four project records, forks, research tools and a false match are included. This is a search log with scope judgments. No count of independent labs follows.

## Engineering findings and remaining gaps

| Failure the old checks could miss | Check in this edition |
|---|---|
| A version number appearing only in an old section or a schema field | Compare the current release fields, latest numbered heading, publication URLs, TeX edition, badges and rendered headings. Check the tag when available. |
| A workbook dropped a column or encoded a Boolean as a number | Derive the headers from the input records, enforce their order, and compare the cell type as well as the value. Test missing and duplicated headers, substituted data types and formulas. |
| A derived checklist and its own summary drift together | Compare the original five columns in order with the derived table, then compare the inventory and the rendered review. |
| The same source appears twice in a comparison | Reject repeated URLs within each F record. Two different links can still share the same intellectual dependency. |
| A query or exclusion disappears from the public interface | Test direct links, repeated navigation, evidence URLs, a single proof node, and the excluded event on both desktop and phone widths. |

The [30 review groups](../REVIEW.md) contain **7 done, 18 partial, 3 todo and 2 outside scope**. The [90 underlying controls](../data/checklist.csv) contain **38 done, 36 partial, 6 todo and 10 outside scope**. Two earlier full marks were too strong. A20 uses different filename capitalization and A44 has a [glossary](glossary.md) without proof of complete vocabulary coverage. Outstanding controls concern runtime instrumentation, strict typing, concurrent execution, design model checking, verified implementation languages and bounded model checking of code. These statuses apply to the software edition.

Readers can [repeat the checks](../REPLICATION.md) and inspect the [frozen HTTP observations](../data/citations.json). A matching hash authenticates bytes only relative to a trusted reference. Workflow provenance identifies the build source. Neither establishes the truth of a mathematical argument. Further checks would need independent proof review, examination of shared reductions, wider browser and assistive technology testing, and a broader multilingual search. This edition makes no worldwide-priority or completeness certification.
