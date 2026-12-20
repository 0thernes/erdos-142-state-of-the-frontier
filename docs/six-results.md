# Six results and the limits of their verification

**20 December 2026.** These are companion studies with their own environments and inputs. The tagged report remains a dated edition. The fixed-length integer asymptotic in Erdős #142 remains open.

| Study | What was established | How to challenge the claim |
|---|---|---|
| [Signed Behrend rows](https://github.com/0thernes/erdos-142-behrend-4c-record-v3/tree/270e310b8a7b397f4ba7473ed8d7ce598562f414/studies/signed-rows) | Lean derives the eventual coefficient 2.505332199 from two inequalities for a bounded pair of functions. | Check the entire ordinary support and the positive marked interval. Sampling the nodes alone cannot prove the hypotheses. |
| [Mixed prime thresholds](https://github.com/0thernes/erdos-142-atlas/tree/d2273bd8be398c83bd2c1a999a2567f35330b38a/lab/prime_thresholds/allprime) | With a progression-free color and $p+1$ singletons the first impossible length is $p(p-1)+3$ for primes $p\ge5$. The combined proof uses four native tests. | Supply a hitting set of at most $p+1$ positions at that length. The replay checks the precise native axiom list. [Kernel-only work](https://github.com/0thernes/erdos-142-frontier-dossier/issues/7) remains at 17, 19 and 23. |
| [Doubling fibres](https://github.com/0thernes/erdos-142-bose-fermi-tensor-frontiers/tree/297d5d3078dbef401d1d7b2925614596373598e4/errata/doubling/proof) | The rank bound includes equal-endpoint solutions with a different midpoint. It is strict when a proper progression exists. | Test the rank formula on groups with two-torsion. The former dense estimate fails by unbounded factors. |
| [Three-term upper estimates](https://github.com/0thernes/erdos-142-atlas/tree/d2273bd8be398c83bd2c1a999a2567f35330b38a/lab/upper_comparison) | Four exact scalar systems pass. The tested 0.27 parameters fail with margin $-0.015493778184273$. | Check each feasible vertex and both recession directions. The failed trial places no ceiling on other parameter choices. |
| [Ternary caps](https://github.com/0thernes/erdos-142-atlas/tree/d2273bd8be398c83bd2c1a999a2567f35330b38a/lab/capset_packing) | A specified matrix root exceeds 2.229716338273918. The Lean growth theorem still assumes two packing propositions. | Recompute the joint walk entries and test the next grid point. That upper comparison applies only to this matrix. |
| [Torus exclusion](https://github.com/0thernes/erdos-142-frontier-dossier/tree/83f49ef9086e2f248847ad813bf66282c1318aea/lab/torus55) | Excluding fibre sizes 19, 18, 18 gives $M(21,2)\le162$ and $v_2\le18/49$ by the preceding restrictions and averaging. | A reducible line with the stated layer sizes would disprove the exclusion. Attainment of 162 is a different question. |

## Comparing the exponents

Let $X=\log N$ and compare savings of the form $\exp(-cX^s)$ in integer upper bounds for $r_3(N)/N$. The mixed variable-order calculation has threshold $250000/928121$. [Lewis, Conditional columns](https://github.com/ZachL111/erdos-142/blob/51801158fdfaca691de9aa423e6a38eec4c5013b/conditional-columns/main.tex) states the larger threshold $10000/37109$. The [checked arithmetic](https://github.com/0thernes/erdos-142-atlas/tree/d2273bd8be398c83bd2c1a999a2567f35330b38a/lab/upper_comparison) verifies their difference $3960000/34441642189$. Both ranges are strict. No endpoint follows. The accompanying scalar verification does not prove the analytic reductions.

## Reproduction

Use the README at each pinned revision. Start with the input hashes and theorem statements, then run the specified checker. A dependency report records the axioms used by that declaration. It cannot tell whether a premise has been proved elsewhere. A successful program run supports the implemented finite test, subject to the stated trust assumptions. These unrefereed studies make no priority claim.
