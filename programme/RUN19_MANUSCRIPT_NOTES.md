# RUN19_MANUSCRIPT_NOTES.md — IRH run 19 (2026-12-04/05)

Adjudicated run-19 rulings: `swarm/run19/adj/ADJUDICATION.md`
(sha256 `c07387f582f9e50925ca20427604edb41aac222a9f46f4d63c57716dff52542c`).
Record verification: `swarm/run19/w-rec19/Vrec19_REPORT.md` (NO-GO on two
text-only findings; both fixed; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — sixth consecutive run unmoved).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; the v-gd3 VM runlogs and checker
outputs are LOST. B/F2 is dead for D-1901b/c. How to cite each run-19
result if the IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r19
- D-1901a (N=48 census re-run): "The N=48 census kills the N=32
  scaling-mechanism reading: the flip is grid-wide, not key-dependent
  (12/38 keys flipped label; s38 flipped to $D_4$ mixed-16 $t=72$;
  per-copy means 4.00/0.75/0.54; separations 1.62σ/0.79σ
  under-resolved; $D_4$ 29/38 = 0.7632, Wilson [0.6079, 0.8701])
  (C/F3/I1, adjudicator ruling on the joint record — launcher log + 38
  per-key runlogs, each EXIT=0, exact recount; packet inconclusive)."
  The five N=32 non-$D_4$ ends split into TWO two-copy states
  (PS-R19-2 killed the one-family reading at both grids); the
  copy-weighted fraction (0.3703) lies outside the Wilson interval in
  both grids while the per-key fraction (0.7632) lies inside — the
  verdict is definition-sensitive and disclosed (PS-R19-8). Caveat: the
  certificate route can never complete as filed (Wolfram checker and
  the 38 `.npy` field files are LOST); the control census record is
  LOST and is not filed.
- D-1901b (D-3c, s38 target): "The converged branch reaches analytic
  energy: $F_{exc} = -0.01979834330795005$, $|\Delta|$ to analytic
  $(-0.02193534)$ = 0.002137 ≤ 1e-2; label nonD4; 24 occupied modes;
  shell_frac 0.8292884531019485 (C/F3/I1)." The local system-Python
  certificate recomputation agrees (|dF| = 4.4e-16) and the patched
  target rerun reproduces the lane outputs byte-identically. PS-R19-1
  killed: the PDE end state projected onto the 750-mode ODE inventory
  gives $F_{exc} = -0.01979823$, within 1.4e-4 of the PDE value — the
  gap is relaxation, not inventory. Caveat: B/F2 is dead (the Wolfram
  independent route is LOST); the negative control as executed drops a
  ± pair, not the single mode the frozen plan described.
- D-1901c (D-2c, Hessian): "The soft-direction reading is killed
  decisively: 0 negative modes; first-positive even mode
  λ = 0.22552915760219452 (j=4,5); cluster-mean off6
  1.5797731220939042e-14, conditional 1.5798160339652143e-14,
  $w$ = 0.9999728374251258; decision threshold 1/2; random baseline
  6/2112 ≈ 0.00284091 (C/F3/I1)." The local certificate recomputation
  agrees (max abs diff 5.6e-16) and the patched full rerun agrees on all
  decision quantities (eigenvalues max |Δ| 1.1e-10 even / 3.0e-13 odd;
  0 negatives both blocks, both runs). PS-R18-3 killed (sharper test);
  PS-R19-3 killed (the $w \approx 1$ guess refuted). Caveat: B/F2 is
  dead (the Julia independent route is LOST); the zero-mode conditional
  is basis-dependent (0.069 this rerun vs 0.345 lane vs 0.191 run 18).
- G-D3 stays OPEN-narrowed; "selects $D_4$" is C/F3/I1 for the census,
  the energy convergence, and the competitor identification — do not
  quote any of them as a closure.

## 2. G-E5 ($p=5$) — adj-r19
- D-1902a (CSE-bypassing HC construction): KILLED. "A timeout at 1800 s
  on the probe (died in the solve call after 984.3 s include + 182.6 s
  system build; EXIT=137; no component list)." No grade. The lane's
  single refinement past the EXP kill clause was ruled within mandate
  (the CSE bypass itself worked — IR built in 4.8 s; the refined route
  skips only optimization passes in the same mechanism; bottleneck
  identified in source and measured — quadratic
  `optimize_instruction_order`, exponent ≈ 1.99). The construction
  finding (full 7169-poly lift, EXIT=0, re-run independently by the
  verifier with exactly the lane's numbers) is ungraded method
  evidence: the construction blocker is gone as a method fact. Next
  attack is a local HC route or a re-scoped construction. PS-R19-10
  killed (union support well-posed, MV > 0).
- D-1902b (tabulation): NOT RUN. "Blocked by E-2c: no component list
  exists." No grade. PS-R18-4 (lift-is-faithful tabulation) is UNTESTED
  for the second run running — the close carries the flag "scope
  challenged by PS-R18-4, untested".
- D-1902c ($p=7$ decomposition): KILLED. "msolve segfaulted at 1093 s
  (EXIT=139; degree-15/16 matrices up to 8,016,672 × 8,249,755); output
  empty; no decomposition file." No grade. PS-R19-11 guard NOT
  discharged ($\dim J_s \bmod 7$ stays unknown — Singular `dim(std(Js))`
  did not finish in 300 s on either attempt; a future decomposition's
  GB gives the dimension exactly). Next attack is a block order +
  re-priced msolve, once msolve is installed locally.
- D-1902d (J-comp 1 degree): "The degree of J-comp 1 is 84, settled on
  two engines via three concordant readings (projective degree 84 on
  both cuts, multiplicity 84, affine section 84 on cut 2); the affine
  83-vs-84 disagreement is a computed geometric fact with a complete
  explanation (cut 1's homogeneous form contains a degree-1 line
  component the affine section misses: 83 = 84 − 1; cut 2 transverse:
  84 = 84 − 0); the common missed set is the origin alone, so no base
  point is missed by both cuts (B/F2/I1)." Caveat: the EXP literal pass
  condition (two affine cuts agreeing on a definite degree) is NOT MET
  as written (83 vs 84); C/F3 is the named fallback if the literal-pass
  reading governs. The verifier re-ran both msolve cuts
  (byte-identical), its own staircase parser, its own Singular direct
  scripts, its own sections checker, and fresh control cuts with its
  own seedkeys.
- D-1902e (missed points): "All three missed points are regular
  (Jacobian rank 6, witness dets −2/−1/1, i.e. 3/4/1 mod 5); control
  point rank 6, origin rank 3 (B/F2/I1)." The verifier re-ran Singular,
  the msolve independent route (`.gb` byte-identical to the lane's),
  its own points checker and solve checker (ALL_CHECKS_PASS). PS-R19-5
  killed; the PS-R18-11 regularity leg is CLOSED (killed as a singular
  reading).
- G-E5 stays OPEN; the interval $[9171, 40959]$ is unchanged.

## 3. G-A12 S2 (icosahedral signature) — adj-r19
- D-1903a (ball-1 order-48 stabiliser): "Ball-1 argmin is ON the fixed
  locus: nearest plane $w_1+w_2-w_3=0$ at 0.672558°; |Stab| = 48/48;
  |W(F4)| = 1152; 9 planes / 13 axes / 9 reflections per ball
  (C/F3/I1, reduced strength)." The verifier reran byte-identically
  and ran its own Wolfram independent route (exact rationals, 50-digit;
  stabilisers 48/48; chart scales from the differential; Wolfram
  rerun byte-identical); ball-0 control reproduces ON (0.324778°).
  Caveat: full-strength B/F2 is EXCLUDED this run (AM-1 parked on
  Brandon's word). ON/OFF uses the 10° operational criterion (half the
  Fibonacci N=96 spacing); any threshold in (0.673°, 18.877°) gives the
  same ball-1 verdict. Record corrections: the run-18 "2.944°
  B3-locus distance" was measured against planes that are not fixed
  planes of the true linearised action, and the run-18 PRIOR "proven
  in run 18" line is false.
- D-1903b (aggregate enclosure): "FAIL (cover) — a result, not a
  non-result: the aggregate enclosure fails on the easiest cell
  [0,0.25]×[0.25,0.5]×[0.75,1.0]: num_lo = −9.26331×10⁹, far below
  the 1e-9 threshold (C/F3/I1)." The verifier's Wolfram interval
  recomputation agrees to relative 2.1e-16 (machine epsilon). PS-R19-9
  REBUTTED → KILL: dual K (2592×4) singular values [83.5703 × 4]
  exactly equal — KᵀK ∝ I by D₄* symmetry, effective rank 4.0000/4;
  pruning cannot collapse width and changes the estimand. Caveat:
  AM-VGA12-2's literal |Δnum_lo| ≤ 1e-9 absolute agreement is
  unmeetable in double precision at magnitude 9.26e9.
- D-1903c (I-tilde-crossing tiling): "GAP 6/6 — the six
  I-tilde-crossing cells (nodes 526, 818, 820, 831, 842, 858) do not
  tile in the main frame; tile 0/6; the residual 11 stands (5
  parallel-point + 6 I-tilde-crossing) (C/F3/I1)." The verifier reran
  all 20 output files byte-identically and ran its own exact-Fraction
  analysis (cert-repro MATCH). PS-R19-6 killed (parallel_hits=0 for all
  six cells). Caveat: the run-18 /dev/shm inputs were deleted
  2026-12-04 08:24:17Z by an unknown process; the rerun used
  sha-verified persistent copies from the run-15/16 packages.
- Residual restated: 13 gap cells (run-18 figure), 2 closed by
  wall+modulus, 11 open (5 parallel-point + 6 I-tilde-crossing).
  G-A12 S2 stays OPEN-narrowed.
