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

8. **Ternary Cap-Set Growth Constant (`4a`) World Records (`erdos-142-ten-frontiers/capacity27_record` & `atlas/lab/capset_world_record/`):**
   - Standalone zero-Mathlib Lean 4.36.0 (`-DwarningAsError=true`, zero `sorry`, zero `native_decide`, all 5 modules verified by `leanchecker --fresh` exit `0`, 29 theorems strictly in `[propext, Classical.choice, Quot.sound]`, independent exact Python oracle `verify_capset_record.py` 6/6 + 3 negative controls, 4-page AMS preprint `CapSetWorldRecord.pdf`).
   - Reclaimed global lead over Alex Gu (`2.229710563`), Wu v4 (`2.22969266`), and Qian (`2.229671139787`): first with an 8-row width-$(2,2,2,2)$ flag table, $S \le 20$ pivot code, and asymmetric $27$-step walk (`t_1 = 13, t_2 = 14`) certifying **$C_4 > 2.2297157343$** (`capacity27_record`), then extended via a 10-row width-$(2,2,2,2,2)$ flag table, an 833-codeword $S \le 28$ distance-4 pivot code, asymmetric $27$-step walk (`t_1 = 13, t_2 = 14`, $D = 964$), and 3-round exact bootstrap to **$C_4 > 2.2297163214$** (1D pure-kernel Lean 4.36.0, `+5.758e-6` over Alex Gu) and **$C_4 > 2.2297163382$** (2D exact inclusion-exclusion + Lean `round2_exact2d_perron`, `+5.775e-6` over Alex Gu; `lab/capset_world_record/`).

9. **Behrend Two-State `4c` Ceiling Breach (`atlas/lab/tower_envelope_record/`) & `k = 5` Asymptotic Closure (`atlas/lab/scale_stability/FiveAsymptotic.lean`):**
   - Standalone zero-Mathlib Lean 4.35.0 (`-DwarningAsError=true`, zero `sorry`, strictly standard axioms).
   - Certifies two-sided spectral bracket `[0.58050965917, 0.58050965990]` (width `7.3e-10`), strictly exceeding the prior two-state ceiling `0.58050965873` by `+4.4e-10` and yielding **$C_{4c} < 2.50536707478$** (base-2; `< 2.08585491075` natural log; independently replayed by `verify.py` and `independent_dual.py`, 5-page preprint `paper.pdf`). Independent 3-state reflected memory and Bellman `p(s, t)` probes confirmed the 2-state reflected operator sits within `2e-9` of the reflected memory ceiling.
   - Closes `F-HOL-04` with `FiveAsymptotic.lean`, proving `five_asymptotic_general` and `five_asymptotic_541986` (`5.41986 < 5.42`, matching `6 (log_2(5/3))^{1/3} = 5.4195969...`).

10. **Subquarter Bridges: Erdős Problem #160 up to `s < 1/4` & Adjacent-Length Ghost Collapse to `[3, 16]` (`atlas/lab/subquarter_bridges/`):**
    - Standalone zero-Mathlib Lean 4.36.0 (`Erdos160Subquarter.lean`, 6/6 axioms; `RankinK17Ghost16.lean`, 10/10 axioms; zero `sorry`, zero `native_decide`; 3-page preprint `paper.pdf`, `verify.py` 5/5 PASS).
    - Pushes the Erdős #160 coloring lower bound past `2/11` all the way to **$s < 1/4$**, proves the all-degree Leibniz rule and Rankin $k = 17$ sphere-constant theorem unconditionally, and collapses the unnamed adjacent-length ghost interval from `[3, 64]` to **`[3, 16]`** (`ghost_collapses_to_3_16`).

11. **Complete Pure-Kernel `AG(3,5) = 70` Orbit Cover & 3rd Independent Rust Verification (`atlas/lab/h5_five/`):**
    - Closes `F-HOL-01` completely in pure Lean kernel: `OrbitCover5Data.lean` + `OrbitCover5.lean` compile cleanly in Lean 4.35.0 (`-DwarningAsError=true`, zero `sorry`, zero `native_decide`, **`leanchecker --fresh OrbitCover5` exit `0`**, strictly `[propext, Classical.choice, Quot.sound]`; `every_blocker9_in_6_orbits`, `every_blocker9_translates_to_S1135`, and `every_pair9_in_2759_orbits`).
    - Paired with an independent 3rd-implementation 24-thread Rust exhaustive verifier (`rust_verify.rs`) checking all 5 placements across `1,628,706,675` triples (`hits = 0` in `33.15` s, `rust_verify_log.txt`).

12. **Distinct-Endpoint Planar Notch Blow-Up & Attack `#45` Kernel Closure (`atlas/lab/planar_notch_blowup/`):**
    - Refutes Attack `#45` (Anomaly `#37` / `NotchReview142.md`'s repeated-endpoint caveat) inside the pure Lean 4.35.0 kernel over an arbitrary `OrderedField R` (`OrderedField.lean`, `NotchGeometry.lean`, `NotchBlowup.lean`; zero Mathlib, `-DwarningAsError=true`, 18/18 theorems strictly `[propext, Classical.choice, Quot.sound]`, **`leanchecker --fresh NotchBlowup` exit `0`**, `verify_notch_blowup.py` exit `0`, 4-page AMS preprint `PlanarNotchBlowup.pdf`), proving $K \ge (2^{2^{L_0-10}} - 1)/36 = \exp(\Omega(\delta^{-1/2}))$ for all $L_0 \ge 14$ and closing Attack `#45` via `StrictMidpointPotential` / `strict_non_repeated_exponential_blowup` (zero repeated endpoints, zero continuity/measurability assumptions).

13. **Breaking Past Baer Correspondence in Step-3 Nilpotent `UT_4(F_2)`: Exact `α_4(UT_4(F_2)) = 34` (`atlas/lab/ut4_f2_nonabelian/`):**
    - Breaks strictly past both the 11-group order-64 abelian spectrum (`{24, 26, 28, 32, 36, 40, 48, 64}`) and Baer's step-2 nilpotent correspondence, landing squarely inside the abelian spectral gap `(32, 36)`.
    - Lower bound & complete group/4-AP algebra (`class = 3`, 28 involutions, 36 order-4 elements, 288 4-APs, witness `0xff9600f03cff60f0` of size 34) proved in standalone zero-Mathlib Lean 4.36.0 (`UT4F2Exact.lean`, 10/13 theorems with **zero axioms**); upper bound `α_4 ≤ 34` certified by a monolithic zero-symmetry-breaking CaDiCaL LRAT refutation (`3,976` clauses, `2,147,250` RUP additions, `0` RAT steps, verified in Rust + tamper control in `verify.py`, 3-page preprint `paper.pdf`).

14. **Exact Infinite All-$m$ Post-Szekeres Perturbation Algebra for `1, 4, 14, 41, 99` (`atlas/lab/post_szekeres_algebra/`):**
    - Resolves structural anomaly `E142-G-1633` unconditionally for **every $m \ge 4$**, proving $\mu(m, j) \ge 1, 4, 14, 41, 99$ for $j = 0, 1, 2, 3, 4$ via 95 universal `(top_2, bot_2)` base-9 zero-carry lifting templates (`1, 4, 14, 41, 95`) and 4 sign-monotone piecewise-constant `top_3` templates at $j = 4$, with full 3-AP-freeness, injectivity, and all-$m$ pairwise set distinctness proved in standalone zero-Mathlib Lean 4.36.0 (`PostSzekeresAlgebra.lean`, 11/11 standard axioms, `verify.py` AllSAT + instantiation through $m = 7$, 3-page preprint `paper.pdf`).

15. **Universal Klein-Bottle Mirror-Symmetry, All-$m$ Szekeres Crystal & Odd-Base Behrend Immunity (`atlas/lab/klein_bottle_immunity/`):**
    - Proves unconditionally in standalone zero-Mathlib Lean 4.36.0 (`KleinBottleImmunity.lean`, `-DwarningAsError=true`, 14/14 standard axioms, zero `sorry`, zero `native_decide`, `verify.py` 5/5 PASS, 3-page preprint `paper.pdf`) that every reflection-symmetric $3$-AP-free set on $\{1,\dots,N\}$ is strongly Klein-bottle-free ($a + c + 2b \ne 2N + 2$ for all $a \ne c$).
    - Derives $3 r_3^{\mathrm{KB}}(3L) \ge 2 r_3(3L)$, universal all-$m$ Szekeres crystal immunity, Behrend-scale odd-base zero-carry immunity, and pure-kernel certification of the first split $r_3^{\mathrm{KB}}(20) = 8 < 9 = r_3(20)$ plus exact healing at $N \in \{25, 30, 41\}$.

16. **Exact-Integer Rényi-2 Quantum Entanglement Splitting Across Order-16 Groups (`atlas/lab/renyi2_entanglement_groups/`):**
    - Proves the universal equal-rectangle purity law ($K \cdot \mathrm{Tr}((MM^T)^2) = |E|^2$) and exhaustively classifies all $2^{16}$ subsets across all seven $\alpha_4 = 10$ order-$16$ group cuts in pure-kernel zero-Mathlib Lean 4.36.0 (`Renyi2EntanglementGroups.lean`, `-DwarningAsError=true`, 13/13 standard axioms, zero floats, zero `native_decide`, `verify.py` 8/8 PASS, 2-page preprint `paper.pdf`), separating iso-hyperedge groups into exact integers $S_2 \in \{5, 3, 2, 0\}$ bits alongside sharp non-integer obstructions.

17. **Unconditional Universal $1/3$ All-$N$ Uniform Prefix Theorem for Every $k \ge 4$ (`atlas/lab/uniform_prefix_k4/`):**
    - Constructs a single infinite $k$-AP-free set $A_k \subseteq \mathbb{N}$ via recursive base-$4$ crossing-free block gluing in zero-Mathlib Lean 4.36.0 (`UniformPrefixK4.lean`, `-DwarningAsError=true`, 7/7 standard axioms, zero `sorry`, zero `native_decide`, `verify.py` 4/4 PASS, 4-page preprint `paper.pdf`), proving $r_k(N) \le 3 |A_k \cap [0, N)|$ for every $N \ge 0$ and $2 r_k(4^j) \le 3 |A_k \cap [0, 4^j)|$ at every power of $4$.

18. **Multi-Band Higher-$k$ Progression-Free Lifts for $r_5, r_6, r_7, r_8$ (`atlas/lab/multiband_lifts/`, mirrored in `dossier/lab/multiband_lifts/`):**
    - Standalone zero-Mathlib Lean 4.35.0 (`ThreeBandFive.lean`, `TwoBandSevenEight.lean`, `MultibandBound.lean`; `-DwarningAsError=true`, `leanchecker --fresh` exit `0`, strictly `[propext, Classical.choice, Quot.sound]`, `check_multiband.py` exit `0`, 4-page AMS preprint `MultiBandLifts.pdf`).
    - 3-band `17/28` lift for $r_5(N), r_6(N)$ proves **$C_5 = 6(\log_2(28/17))^{1/3} = 5.3774169993\dots$** (beating `FiveTerms.tex`'s `5.419596929` by `-0.04218` at unchanged exponent $1/3$); 2-band `31/48` lift for $r_7(N), r_8(N)$ proves **$C_7 = C_8 = 6(\log_2(48/31))^{1/3} = 5.1456556458\dots$**.

19. **Universal $+43.86\%$ All-$q$ Asymptotic World Record & Nine Machine-Checked Finite World Records on $\mathrm{AG}(3, q)$ (`atlas/lab/ag3q_farkas_records/`, mirrored in `dossier/lab/ag3q_farkas_records/`):**
    - Standalone zero-Mathlib Lean 4.35.0 (`Affine3DGeom.lean`, `AsymptoticBound.lean`, `ParityFarkasCerts.lean`, `VerifyAxioms.lean`; `-DwarningAsError=true`, **`leanchecker --fresh` exit `0` on all 3 modules**, all 24 exported theorems strictly `[propext, Classical.choice, Quot.sound]`, `verify_ag3q_records.py` exact-integer oracle exit `0` + 3 negative controls, 6-page AMS preprint `AG3QFarkasRecords.pdf`).
    - Introduces a closed-form cubic-cancelling quadratic-plus-delta 3D line-plane flag weight (`nuCubic`) paired with $(i-4)(i-5) \ge 0$ and low-secant exclusion (zero parity, zero DP, zero search), proving for **all** prime powers $q$ (even and odd) that $r_q(\mathrm{AG}(3,q)) \le q^3 - 2q^2 - (\alpha^* - o(1))q$, where $\alpha^* = 0.595901014827307\dots$ is the unique root in $(0, 1)$ of $\alpha^4 - 8\alpha^3 + 2\alpha^2 + 35\alpha - 20 = 0$ — a **`+43.86%`** improvement over Elsholtz–Führer–Füredi–Kovács–Pach–Simon–Velich (*Period. Math. Hungar.* 2025, `arXiv:2310.03382v2`, Theorem 1.5, $\sqrt{2}-1 \approx 0.41421$).
    - Three explicit all-$q$ Bernstein-certified theorems in Lean 4.35.0: `no_blocker_7_12` ($q \ge 300$, `0.58333 q`), `no_blocker_059` ($q \ge 600$, `0.59000 q`), and **`no_blocker_0595`** ($q \ge 15000$, **`0.59500 q`**, **`+43.65%`** over Theorem 1.5).
    - Nine kernel-verified finite Farkas bounds (`ag3_5_le_72` matching Bronder Dec 2026 via exact `Option Int` DP, plus 8 zero-DP parity-affine world records: **`r_7 ≤ 241`**, **`r_9 ≤ 562`**, **`r_11 ≤ 1083`**, **`r_13 ≤ 1852`**, **`r_17 ≤ 4325`**, **`r_19 ≤ 6126`**, **`r_23 ≤ 11096`**, **`r_25 ≤ 14361`**) plus a tenth exact-integer DP world record **`r_19 ≤ 6125`** (`-6` below Elsholtz et al. Theorem 1.5; `dp_cert_q19_b733.json`).

---

## 2.5. Empirical External Landscape & Forensic Audit Addendum (`G32–G40+`, `F-HOL-08`)

Preserving the immutable 31-row `data/publicmap.json` (`G01–G31`) and 22-row `data/comparisons.json` (`F01–F22`) registers required by `verify.py`, Edition 1.4.0 records the December 12–15 external landscape and forensic audit disclosures:

- **`F-HOL-08` (`LeanAPAP` `DummyPositivity` empirical audit):** Direct inspection of `external-references/leanapap-verify` verified that while `'ff'` prints `[propext, Classical.choice, Quot.sound]`, `APAP/Prereqs/DummyPositivity.lean` defines 14 explicit `sorry` lemmas wired into three `@[positivity]` extensions (`evalConv`, `evalDConv`, `evalIterConv`) in `APAP/Prereqs/Convolution/Order.lean:111–167` imported by `APAP/FiniteField.lean:22`, alongside explicit `sorry`s in `APAP/Integer.lean:12` and `APAP/Prereqs/Bohr/Regular.lean:23`.
- **External December 12–15 benchmarks (`G32–G40+`):** Tracks `c0ldzy17`, `555tery` PR `#1`, Alex Gu (`2.229710563`, now surpassed by `lab/capset_world_record/` at `2.2297163214` 1D Lean / `2.2297163382` 2D exact), Wu v4 (`2.22969266`), Qian (`2.22967114`), `SB2026`, `Aargau/r5-f5-3-upper-bound`, Deldor14's DRAT proof credit for prime thresholds $p \le 31$, `G04` (`Zamirk/density-threshold-lean`, HTTP 404), and `mangeshraut712` (4 custom axioms).
- **Baseline & scope disclosures (`F-ISS-04`):** Explicitly distinguishes Row 10's dual baselines (`50.87%` vs `88.66%`) and separates Rows 11–12 scopes (finite lower-bound witnesses vs asymptotic interval upper bounds).

---

## 2b. Four Sealed Standalone Pure-Kernel Breakthrough Packages (`09_Dec14_Breakthroughs/`)

Four standalone, zero-Mathlib Lean 4 breakthrough packages (`autoImplicit = false`, zero `sorry`, zero `admit`, zero `native_decide`, zero `bv_decide`, zero custom axioms) were built, audited via `VerifyAxioms.lean` and `lake env leanchecker --fresh`, independently verified with adversarial negative-control Python scripts (`--controls`), typeset as AMS-LaTeX white papers (visually audited page-by-page), and sealed as deterministic arXiv `.tar.gz` bundles with SHA-256 checksums (`03_Releases_and_Packages/Dec14_2026_Breakthroughs/SHA256SUMS.txt`), followed by two further zero-Mathlib pure-kernel packages mirrored into both `erdos-142-atlas` (`lab/`) and `erdos-142-frontier-dossier` (`lab/`):

1. **Ternary Cap-Set `4a` World Record (`CapSet4a`, Lean 4.36.0):**
   - Certifies **$C_4 > 2.229715339$** (conditional on Lu's grouped filling, strictly surpassing Alex Gu `2.229710563*`, Wu v4 Lean `2.22969266`, Qian `2.22967114`, Linge `2.229649606`, and Lu `2.229206468`), with 18 zero-axiom kernel certificate theorems, `leanchecker --fresh` PASS, `verify_capset_record.py --controls` (3/3 controls rejected), and 5-page PDF `CapSet4a_Record_2.229715339.pdf` (`SHA-256: a4e132c5d008f3c3...`).
2. **Universal Reducible–Cap-Set Bridge & Pure-Kernel Pellegrino `r_3(F_3^4) = 20` (`TorusCapBridge`, Lean 4.35.0; mirrored in `atlas/lab/torus_cap_bridge/` & `dossier/lab/torus_cap_bridge/`):**
   - Proves the universal Reducible $\leftrightarrow$ Cap-Set equivalence, a pure-kernel proof of Pellegrino's theorem **$r_3(\mathbb{F}_3^4) = M(3,4) = 20$**, and the all-$m$ 4D torus density ceiling **$81\,|E| \le 20\,(3m)^4$** ($v_4 \le 20/81$), with `leanchecker --fresh` PASS, `verify_torus_cap_bridge.py --controls` (2/2 controls rejected), and 4-page PDF `TorusCapBridge_Pellegrino20.pdf` (`SHA-256: b7a82723aa06f111...`).
3. **5-Tier Signed-Displacement Behrend `4c` World Record (`Behrend4c`, Lean 4.35.0):**
   - Certifies a 5-tier signed-displacement Behrend transfer operator ($w = 6779/10000$, $g = -1663/10000$, $N = 50{,}000$, 30 cutoffs) to **$\lambda \ge 232207/400000 = 0.5805175$**, **$C_{4c} < 2.50533597$**, and **$C_{\mathrm{nat}} < 2.08582901$**—strictly beating both Lewis 2026 (`2.50533795`) and the 1-tier theoretical ceiling (`2.505336781`)—with 12/12 standard-axiom Lean theorems (`multitier_corollary3_midpoint_carry`, `multitier_lemma2_mixed_surplus`, `inactive_curvature_exact`, `five_tiers_all_valid`, `all_30_cutoffs_valid`, `taylor_ln_inv_lambda_ub`, `taylor_ln2_lb`, `behrend_record_conversion`), `leanchecker --fresh` PASS, `verify_behrend_4c.py --controls` (`300,047` exact zero-float `Fraction` evaluations, `min_adjusted_ratio = 0.580517507395`, 3/3 controls rejected), and 7-page PDF `Behrend4c_MultiTier_Record.pdf` (`SHA-256: 40b939695ba12cf7...`).
4. **Subquarter Consequences: Rankin-Sharp `[3, 16]` Adjacent-Ratio Window & Erdős #160 `s < 1/4` Chromatic Lift (`SubquarterConsequences`, Lean 4.35.0):**
   - Constructs the concrete computable floor 9th-root scale $L_{2/9}(n) = \lfloor (\lfloor \log_2 n \rfloor^2)^{1/9} \rfloor$, proves `natRoot9_spec`, `L_2_9_grow`, `L_2_9_scale`, `rankin_and_exponent_certificates`, and **`adjacent_ratio_window_3_to_16`** collapsing the adjacent-ratio power window to the Rankin-sharp **`[3, 16]`** ($4\times$ tighter than `[3, 64]`, $256\times$ tighter than `[3, 4096]`).
   - Proves exact Erdős #160 statement fidelity (`hasAtLeast3Colors_iff_countDistinct4`), prefix 3-AP exclusion on $[0, \lfloor 2N/3 \rfloor)$, universal pigeonhole $2N/3 \le c \cdot r_3(\lfloor 2N/3 \rfloor)$, and the chromatic lift **`erdos160_lift_general` / `erdos160_lift_2_9`** lifting $h(N)$ from $s < 2/11$ to **all $s < 1/4$** (concrete $s = 2/9 > 2/11$), verified with 12/12 standard-axiom theorems, `leanchecker --fresh` PASS, `verify_subquarter_consequences.py --controls` (exact $h(N)$ for $N = 4\dots 18$ + 3/3 controls), and 5-page PDF `Subquarter_Consequences_142_160.pdf` (`SHA-256: 8d02bb61a24ce732...`).
5. **Zero-Mathlib Pure-Kernel Ellenberg–Gijswijt Slice-Rank Theorem & Universal All-$d$, All-$m$ Midpoint-Reducible $d$-Torus Volume Decay (`SliceRankTorusDecay`, Lean 4.35.0; `atlas/lab/slice_rank_torus_decay/` & `dossier/lab/slice_rank_torus_decay/`):**
   - Self-contained zero-Mathlib Lean 4.35.0 formalization (`2.1` s build, `-DwarningAsError=true`, `leanchecker --fresh SliceRankTorusDecay` PASS, 13/13 declarations strictly `[propext, Classical.choice, Quot.sound]`, `eg_cap_base_cert` and `eg_torus_base_cert` zero axioms) proving constructive pivoted-basis linear algebra over $\mathbb{F}_3$, Tao's diagonal-tensor slice-rank theorem (`slice_rank_diag`), the full Ellenberg–Gijswijt cap-set theorem (`ellenberg_gijswijt_exact`: $|A| \le 3 M(d)$ and `ellenberg_gijswijt_exp`: $10^{18d}|A|^3 \le 27 \cdot 2755105^{3d}$ for all $d \in \mathbb{N}$), constructive all-$d$ reducible $\leftrightarrow$ cap-set equivalence (`reducible_iff_capSet`, `[Quot.sound]` only), and universal all-$d$, all-$m$ discrete $d$-torus midpoint-reducible exponential volume decay **`torus_reducible_exp_decay_all_d`**: $10^{18d}|E|^3 \le 27 \cdot 918369^{3d}(3m)^{3d}$ ($|E|/(3m)^d \le 3 \cdot 0.918369^d$), paired with `verify_slice_rank_torus.py --controls` (exact $M(0\dots 20)$, 3/3 controls rejected) and 4-page zero-overfull AMS-LaTeX preprint (`paper.pdf`).
6. **Universal All-$m \ge 4$ Post-Szekeres Echo `1, 4, 14, 41, 99, 260 (+2)` & All-$m \ge 6$ Bridge-Termination Obstruction (`PostSzekeresEcho`, Lean 4.35.0; `atlas/lab/post_szekeres_echo/` & `dossier/lab/post_szekeres_echo/`):**
   - Strictly extends `lab/post_szekeres_algebra/` ($\Delta \le 4$, `99`) to $\Delta = 5$ (`260`) unconditionally for every $m \ge 4$ in standalone zero-Mathlib Lean 4.35.0 (`leanchecker --fresh PostSzekeresEcho` PASS, 12/12 declarations strictly standard axioms, `universal260_checks` & `bridges_valid_and_novel` zero axioms) via a canonical $260$-recipe RG algebra (`1 sz + 127 m3 + 126 sp + 3 rn + 3 ln`) with two novel boundary-notched split operators (`rightNotchedSplit_3ap_free`, `leftNotchedSplit_3ap_free`), certifies the exact $+2$ sporadic tri-residue bridge pairs at $N = 46$ and $N = 127$ explaining OEIS `A262347`'s $260 + 2 = 262$, and proves the all-$m \ge 6$ bridge-termination obstruction (`bridge_obstruction_all_m_ge_6`: $12 \in S_{m-3}$ forms the 3-AP $(12, 3^{m-2}+7, 2\cdot 3^{m-2}+2)$) predicting $a(T_6 + 5) = a(370) = 260$, paired with `verify_post_szekeres_echo.py --controls` (3/3 controls rejected) and 4-page zero-overfull AMS-LaTeX preprint (`paper.pdf`).

---

## 2c. Independent Local Kernel Replay of `c0ldzy17/roth-subquarter` (`cc026e0`)

To independently verify the external $s < 1/4$ 3-AP upper bound that feeds downstream subquarter lifts, `c0ldzy17/roth-subquarter` (`cc026e0`, Lean `4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`) was cloned locally and replayed end-to-end on December 15, 2026 (`05:32:27 UTC`) under WSL Ubuntu x86\_64 Linux (`LOCAL_REPLAY_RECEIPT_2026-12-15.json`):

- **Build & Declaration Audit:** `4,066/4,066` Lake build jobs succeeded; `3,139/3,139` project declarations audited with zero `sorry` and zero custom axioms.
- **Independent Kernel Replay:** `221/221` project modules replayed cleanly through `LeanChecker.replayFromImports` (`"status": "passed"`).
- **Cryptographic Input Match:** `proof_inputs_sha256 = b995c774e93a7810a64ee0b0bcc2ee7c108e0ec034bd6485fd88eb0d8b30bc89` (byte-for-byte match with upstream `VERIFICATION.json`).
- **Audited Public Axioms:** Both `R3.CheckedQuarter.all_subquarter` and `R3.CheckedQuarter.sets_subquarter` depend strictly on `["Classical.choice", "Quot.sound", "propext"]`.

---

## 3. Honest Verification Boundaries

- Edition `1.4.0` preserves the locked baseline registers (`findings.json`, `bounds.json`, `roadmap.json`, `zenodo.json`) and immutable Edition 1.0.0/1.1.0 computation kit bytes (`blocks.cpp`, `receipt.json`, `supplement.json`) while rebuilding `Report.{md,html,pdf}`, `Dossier.{html,pdf}`, `Atlas.html`, `Lab.html`, `Evidence.xlsx`, `WhitePaper.pdf`, `data/citations.json`, `data/edition-audit.csv`, `llms-full.txt`, and `SHA256SUMS` at `VERSION = 1.4.0`.
- All December 14–15 preprints and Lean 4 packages are archived in `erdos-142-atlas` (`v0.27.0`), `erdos-142-frontier-dossier` (`v2.7.0`), and `0thernes-research-archive` with SHA-256 digests; no unverified external DOIs, arXiv IDs, or Palomar IDs are claimed, all manuscripts are unrefereed, and Erdős #142 remains open.
