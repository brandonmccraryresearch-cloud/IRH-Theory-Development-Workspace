# RUN17_MANUSCRIPT_NOTES.md — IRH run 17 (2026-12-02/03)

Adjudicated run-17 rulings: `swarm/run17/adj/a-gd3_RULING.md`,
`a-ge5_RULING.md`, `a-ga12_RULING.md`. All three gaps stay OPEN; no
gap changes class. Gap counts 90 / 45 / 27 / 14 / 4 (frozen recount,
unchanged). How to cite each run-17 result if the IRH manuscript is
updated:

## 1. G-D3 ($D_4$ selection at P2) — a-gd3
- D-2 (competitor identified): "The non-$D_4$ competitor at P2 is a
  MIXED / TRIAD-LEAK state (20 of 32 zero-sum triads involve an
  off-shell mode), not a distinct lattice; $D_4$ beats it by
  $\Delta F = 2.143005083280247 \times 10^{-3}$ (B/F2/I1)."
  The distinct-lattice reading is killed; the triad-leak reading
  survives. (97 $D_4$ copies, max overlap 6/24; verifier V2 pure-Python
  and V5 Wolfram agree exactly.)
- D-1 (grid × amplitude): "No amplitude effect detected (C/F3/I1).
  For the s38 key, GRID drives selection: $N=48$ selects $D_4$ at both
  amplitudes, $N=32$ keeps non-$D_4$ at both amplitudes. McNemar
  $p=1.0$ (C1, $n=1$) and no discordant pairs (C2); Fisher $p=0.111$
  (C4)." Do not quote "amplitude drives selection" — that row is
  excluded for s38.
- D-3 (shell-Galerkin predictor): "Shell-Galerkin predicts the PDE end
  label on 39 of 40 keys (C/F3/I1); the single miss is s38, whose
  off-shell power (17%) the shell-only ODE cannot see." The ODE label
  is amplitude-robust (identical on all 40 keys at both scales).
- D-4 ($d=4$ Coulomb test): "No negative mode in the 12-config grid
  (C/F3/I1). The phonon ratio $c_L^2/c_T^2 = 3.000$ (K-B1 Cauchy
  relation, live in $d=4$); the Coulomb term does not gap the four
  translation modes at $B=0.05$ or $B=1$, and lifts only the density
  channel." G-D3 stays OPEN-narrowed; "selects $D_4$" is B/F2/I1
  (D-2) for the competitor identification and C/F3/I1 for the grid
  answer — do not quote either as a closure.

## 2. G-E5 ($p=5$) — a-ge5
- c3 re-run: "The $\alpha=0$-restricted presentation finishes in
  ~14 s (7169 polys, 10 vars), Krull dim 4 (C/F3/I1); the full
  18-var input OOM'd at 8 GB in run 16." E-2/E-3 may use the tops.
- E-2 pilot: "HomotopyContinuation.jl returns exactly 5 isolated
  solutions on the lifted system, matching the exact char-0 degree 5
  (msolve + Singular, C/F3/I1)." The pilot target is the char-0 degree
  5, NOT the mod-7 degree 1816 (which is a msolve/Singular fact, F2/I1,
  and is never a homotopy target). Caveat: the engine is marginal on
  singular, ill-scaled endpoints (one run lost one endpoint). Step (3)
  (residual decomposition) was NOT executed (witness probe timed out).
- E-3: BLOCKED. "No prime decomposition of $I_7$ exists in the record;
  the transfer test cannot run as written." Do not cite a p=7→p=5
  transfer.
- E-4: "Comp 2's degree is 126 on three independent cuts, two engines
  (B/F2/I1). Comp 8's degree is unresolved: cuts give 82 and 83 vs the
  predicted 84 — a genericity failure over $\mathbb{F}_5$, not a
  cover refutation. Witness $b_7$ vanishes on comp 8 but not comp 2
  (B/F2/I1)."
- G-E5 stays OPEN; the interval [9171, 40959] is unchanged.

## 3. G-A12 S2 (icosahedral signature) — a-ga12
- A-2: "The sampled rotation-free bound $\min LB_{16} = 0.030724158066
  > 0$ over the frozen $21^3$ chamber sample (C/F3/I1, sampled bound,
  not chart-wide)." The invariant-degree claim (no invariant harmonics
  at $l=2,4,8,14$) is B/F2/I1 (three engines agree exactly). Do not
  quote the sampled minimum as a chart-wide bound; the bound is weak
  at the $V_0$ vertex ($T_{16}$ dominates the denominator).
- A-1: "Timing test exceeds its cap (600 s, EXIT=124); main-chart
  integration NOT RUN." Coverage 93.769% ±0.054% stands (run-13);
  990/1003 node tally unchanged.
- A-4: "METHOD KILLED. No global Lipschitz constant exists on the main
  chart: $D_{S2}$ is discontinuous at parallel points (jump 0.0044 at
  $n_0 \sim (2,1,1,0)$); 11 of 13 timeout boxes contain a kept-peak
  discontinuity and are not coverable by wall + modulus. 2 candidate
  boxes (877, 897) remain, pending wall-certificate values." The
  continuous-null excess 3.3× is CORRECTED to 2.09× (dyadic null).
- A-3: NOT ATTEMPTED in this run (needs a high-dps mpmath port or a
  Wolfram guard adaptation). The 6 vertex boxes stay open.
- G-A12 S2 stays OPEN. S2 is OPEN (a-ga12 §R10); G-A12's first Status
  line (CLOSED-scoped, run 11) is unchanged.
