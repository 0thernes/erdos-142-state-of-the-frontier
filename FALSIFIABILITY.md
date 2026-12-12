# How to challenge a result

Use the [claim table](CLAIMS.md) to choose the smallest test that could settle the disagreement. Record the version, the mathematical convention, the command or proof and the first divergent step. Submit a minimal reproducible example in the [review queue](https://github.com/0thernes/erdos-142-state-of-the-frontier/issues). Keep sensitive issues in the [private reporting channel](SECURITY.md).

## Experiments that should fail

1. **Period versus interval.** In the [lab](Lab.html), allow every residue of the period. A step of one now succeeds as a progression, so the word must be rejected. A one-site word containing 1 is also invalid because repeated residues represent different integers. [Differential tests](tests/contracts.py) compare modular indexing with a repeated word.
2. **One step farther.** Borrow the D = 12 triple word and keep the residues fixed. Change the step cap to 13. The failing step 13 rules out that word at the new cap. It does not rule out other words of the same density.
3. **An upper estimate that is too weak.** With three blocks at 9.1316292 and a tail at four, the bound 31.3948876 exceeds 62/2. This refutes the proposed deduction at 62. Nothing in that calculation constructs a set larger than 31.
4. **Round the optimizer.** At N = 69 test the nearest integer, then compare the exact losses at three and four. Only the latter earns the quoted bound. See [H03](Corrections.md).
5. **Finite search controls.** Inspect the planted cases, perturbations and independent censuses in the [finite verification kit](finite-check/README.md). A program that also rejects its positive control gives no useful exclusion.
6. **Integrity.** In a disposable extraction change one character of a tracked file without refreshing the manifest. Run `python -B verify.py`. A zero exit status is a release defect.

## Why one counterexample can be enough

For F2 a 71-point set meeting the line test is decisive. For priority, one earlier accessible paper with the same definitions and a bound at least as strong can change the credit without changing the calculation. For a count, first freeze the same source revision. A new result in a later revision is a reason to update the review. It may leave the historical observation correct.
