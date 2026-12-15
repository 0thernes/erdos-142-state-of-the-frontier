# December 14, 2026 Frontier Update — Beyond-the-Frontier Breakthroughs

**Author:** Alexander Stephen Donahue (ORCID: [0009-0006-8168-9648](https://orcid.org/0009-0006-8168-9648))  
**Affiliation:** Independent Researcher, Spokane, Washington, USA  
**Date:** December 14–15, 2026  
**Scope:** Edition 1.4.0 frontier update preserving all locked baseline registers (`findings.json`, `bounds.json`, `roadmap.json`, `zenodo.json`), receipts, and 28 historical assessments while recording the December 14–15, 2026 breakthroughs, two new Palomar-packaged Lean 4 breakthrough suites, and forensic TCB remediation.

---

## 1. Repository Integrity & Verification Repairs (Post-v1.3.0)

Following commit `a3124d1` (which upgraded `formal/Witness70.lean` to pure-kernel verification and updated Mazzotta's live Crossref DOI `10.46298/cm.12763` in `Portfolio.md`, `portfolio.json`, and `portfolio-check/observations.json`), this update restores full cryptographic parity across all verification checks:

- Updated `data/paths.csv` blob pin for `lab/h5_five/Witness70.lean` to match the pure-kernel `formal/Witness70.lean` blob (`0a21be60ba8383ea64e35935c0f448ccb30912aa`), restoring `formal/replay.py --records`.
- Rebuilt `portfolio-check/analysis.json` from `portfolio-check/catalog_audit.py --print`, restoring `portfolio-check/catalog_audit.py`.
- Rebuilt `data/edition-audit.csv`, `llms-full.txt`, and `SHA256SUMS` via `edition.py --write`, restoring full green `verify.py`.

---

## 2. December 14, 2026 Mathematical Breakthroughs & Lean 4.35.0 Packages

Five new research preprints and six standalone, zero-Mathlib Lean 4.35.0 formalizations (`autoImplicit = false`, zero `sorry`, zero `admit`, zero `native_decide`, zero custom axioms) were completed and audited sequentially across five operational independent Lean 4 kernels (`lean`, `leanchecker-paranoid --fresh`, `con-leche`, `con-ron`, `nanoda_bin`; note that Windows elan `v4.35.0` `lean4lean.exe` has an upstream header incompatibility even on `Init/Prelude.olean`):

1. **Higher-$k$ ($9 \le k \le 16$) Period-Exclusion & Cyclotomic-Lift World Records (`HigherKRecords`):**
   - Strict improvements over Lewis (`ZachL111`, Dec 13, 2026) at **all 8 lengths** $k = 9\dots 16$:
     - $k = 9$: `8.544244 -> 8.530097` ($\rho_2 = 367/1080$, $\rho_4 = 1/16$)
     - $k = 10$: `7.994873 -> 7.969613` ($\rho_2 = 31/90$, $\rho_4 = 134029487/2113843200$)
     - $k = 11$: `7.523650 -> 7.476636` ($\rho_2 = 377/1080$, $\rho_4 = 12126889/181258560$)
     - $k = 12$: `7.482314 -> 7.417831` ($\rho_2 = 3319/9450$, $\rho_4 = 35317/492800$)
     - $k = 13$: `6.954783 -> 6.896460` ($\rho_2 = 559/1575$, $\rho_4 = 685/9504$)
     - $k = 14$: `6.409916 -> 6.160225` ($\rho_2 = 3659/8800$, $\rho_4 = 14587/131040$)
     - $k = 15$: `5.992833 -> 5.739749` ($\rho_2 = 33311/79200$, $\rho_4 = 43027/386100$)
     - $k = 16$: `5.796077 -> 5.549463` ($\rho_2 = 33311/79200$, $\rho_4 = 6329/56628$)
   - Machine-checked in `HigherKRecords` (all 17,045 residue words, Lagrange degree-4 annihilation, `D=2, p=4` dual-Farkas exclusion, strict rational beats; zero `Classical.choice`, strictly `[propext]`/`∅`).

2. **Multi-Tier ($K = 6$) Signed-Displacement Torus Tower World Record for $r_3(N)$ (`SignedTowerMultiTier`):**
   - Generalizes Lewis's 1-tier signed-displacement torus tower to arbitrary finite $K$-tier staircases.
   - Certified on $N = 64{,}000$ (`448,062` exact pure-stdlib Python `Fraction` evaluations, exact `5L/N^2 = 28773/1280` chord allowance, $w = 339/500$, $g = -1/6$) to $\lambda > 58051753/10^8$, yielding **$C_{\mathrm{nat}} < 2.08582892$** and **$4c = C_2 < 2.50533586$** (breaking both `2.085829` and `2.505336`, surpassing Lewis's certified `2.08583067` / `2.5053380` and uncertified 1-tier exact `2.08582971` / `2.50533681`).
   - Multi-Tier Lemma 2, Corollary 3, all 6 tier scalar margins, and exact Taylor-series log bounds machine-checked in `SignedTowerMultiTier` (strictly `[propext, Classical.choice, Quot.sound]`).

3. **Universal Class-2 Baer Progression Rigidity (`UniversalBaer`) & Complete Concrete $\mathrm{AG}(3,5)$ $54$-Blocker Realization (`AG35Geometry`):**
   - `UniversalBaer` (990 LOC, zero `Classical.choice`, strictly `[propext, Quot.sound]`): extends Sabatini's class-2 transfer to **all $k \ge 3$** and all odd-order class-2 groups, yielding $r_k(H_n) = r_k((\mathbb{Z}/n\mathbb{Z})^3)$ for all odd $n \ge 3, k \ge 3$, plus an explicit $H_2$ counterexample.
   - `AG35Geometry` (2,287 LOC, strictly `[propext, Classical.choice, Quot.sound]`): closes 100% of `Pencil54.lean`'s abstract-incidence gap directly from $B : \mathbb{F}_5^3 \to \mathrm{Bool}$, proving Brouwer–Schrijver $|Q| \ge 9$ in $\mathrm{AG}(2,5)$, the 775-line pencil identity, the 4,650-flag balance identity, and the crown theorem forcing the four parallel-class profiles $(9,9,9,9,18)$, $(9,9,9,10,17)$, $(9,9,9,11,16)$, $(9,9,10,10,16)$.

4. **Q9 Top-Tail Log-Concavity Theory & Constructive Erdős–Selfridge $k$-AP Games (`Q9LogConcavityAndGames`):**
   - Proves unconditional low-rank log-concavity ($r \le 3$), the exact Rigid-Jump + Lower-Rank Bulk failure theorem with an explicit infinite hereditary failure family for every $r \ge 3, m \ge r^2+1$, the full constructive zero-Mathlib Erdős–Selfridge theorem (`argmaxContrib`) certifying Breaker wins for $k=5$ ($N \le 13$), $k=6$ ($N \le 20$), $k=7$ ($N \le 30$), and exact minimax proof of $M_{\mathrm{MF}}(3) = 5$ (zero `Classical.choice`, strictly `[propext, Quot.sound]`).

5. **Raghavan `arXiv:2603.27045v3` Theorem 4.9 Erratum & Balanced Repair (`RaghavanErratum`):**
   - Formalizes the literal counterexample on $\mathbb{Z}/3\mathbb{Z}$ ($A = M = L = \{0\}$, $S = \{1\}$), the exact symmetrized repair $(\mu_X * \mu_{-X})^{*q}$, and cleared-denominator numerical/sharpness budgets ($q=8$ fails vs. $q=9$ succeeds; zero `Classical.choice`, strictly `[propext, Quot.sound]`).

6. **Breakthrough Suite 1 — All-$k$ Uniform Interval Doubling & Exact Integer Binary-Tree Cantor Packing (`erdos-142-uniform-doubling-k`, mirrored in `atlas/lab/uniform_doubling_k/` & `dossier/lab/uniform_doubling_k/`):**
   - Zero-Mathlib Lean 4.35.0 (`autoImplicit = false`, 6 PalomarChallenge theorems + 4 higher Cantor corollaries, `leanchecker` PASS on `PalomarSolution` and `NonVacuity`, 15/15 audited declarations strictly `[propext, Classical.choice, Quot.sound]`, 3 negative `Falsify/*.lean` controls rejected exit 1).
   - Proves for every $k \ge 3$ and $N \ge 1$ an explicit lower bound matching the universal ceiling $2 - 1/\lceil k/2 \rceil$ to leading constant $2/k$ as $k \to \infty$, plus 7 all-$N$ dual-certified rational doubling bounds strictly surpassing $3/2$ for $k \ge 6, 7, 8, 9, 10, 12, 16$ (and Cantor corollaries for $k \ge 20, 32, 64, 128$), accompanied by a 7-page AMS-LaTeX preprint (`Donahue_2026_all_k_uniform_doubling.pdf`).

7. **Breakthrough Suite 2 — All-$\beta \in (1/12, 1/8]$ Planar Notched-Domain Midpoint-Potential Obstruction & Exponential Arbitrary-Deletion Lower Bound (`erdos-142-planar-notch-obstruction`, mirrored in `atlas/lab/planar_notch_obstruction/` & `dossier/lab/planar_notch_obstruction/`):**
   - Lean 4.37.0-rc1 + Mathlib (`c47f9ad906c5ec32a953f99911b446cd26dcc123`, `autoImplicit = false`, 4 PalomarChallenge theorems, `lake build` 5,757/5,757 exit 0, `leanchecker` PASS on `PalomarSolution` and `NonVacuity`, 9/9 audited declarations strictly `[propext, Classical.choice, Quot.sound]`, 3 negative `Falsify/*.lean` controls rejected exit 1, exact zero-float Python `Fraction` verifier across 5 $\beta$ regimes including $\beta = 2503/30000, 9/100, 1/10, 11/100, 1/8$).
   - Proves directly over Mathlib `ℝ × ℝ` and 2D Lebesgue outer measure `MeasureTheory.volume`—with **zero measurability assumption** on $S$ or $f$—that across the entire continuous real regime $\beta \in (1/12, 1/8]$ (including both $\beta = 1/10$ and the exact upper endpoint $\beta = 1/8$), no midpoint-subadditive potential can exist on $R_\beta \setminus S$ for any deleted set $S$ with $\mathrm{volume}(S) < \delta(\beta)$, yielding an explicit exponential arbitrary-deletion lower bound $K \ge \exp(\Omega_\beta(\delta^{-1/2}))$, accompanied by an 8-page AMS-LaTeX preprint (`Donahue_2026_planar_notch_obstruction.pdf`).

---

## 3. Honest Verification Boundaries

- Edition `1.4.0` preserves the locked baseline registers (`findings.json`, `bounds.json`, `roadmap.json`, `zenodo.json`) and immutable Edition 1.0.0/1.1.0 computation kit bytes (`blocks.cpp`, `receipt.json`, `supplement.json`) while rebuilding `Report.{md,html,pdf}`, `Dossier.{html,pdf}`, `Atlas.html`, `Lab.html`, `Evidence.xlsx`, `WhitePaper.pdf`, `data/citations.json`, `data/edition-audit.csv`, `llms-full.txt`, and `SHA256SUMS` at `VERSION = 1.4.0`.
- All December 14–15 preprints and Lean 4 packages are archived in `erdos-142-atlas` (`v0.27.0`), `erdos-142-frontier-dossier` (`v2.7.0`), and `0thernes-research-archive` with SHA-256 digests; no unverified external DOIs, arXiv IDs, or Palomar IDs are claimed, all manuscripts are unrefereed, and Erdős #142 remains open.
