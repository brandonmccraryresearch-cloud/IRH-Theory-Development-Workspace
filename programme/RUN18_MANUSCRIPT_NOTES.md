# RUN18_MANUSCRIPT_NOTES.md — IRH run 18 (2026-12-03/04)

Adjudicated run-18 rulings: `swarm/run18/adj/ADJUDICATION.md`
(sha256 `978a5a760243563823a924fda21932e3014f536719f826dfe14f0027cd34bba3`).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged). How to cite each run-18 result if the
IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r18
- D-1801a (extended Galerkin, s38 + flip): "The shell-Galerkin ODE
  extended with the 6 off-shell harmonics at $|n|^2=52$ that carry s38's
  off-shell power predicts all 40 PDE end labels (40/40), including s38
  as non-$D_4$ with the competitor's exact orbit composition; the same
  ODE with the N=48 inventory predicts s38 as $D_4$ — reproducing the
  N=32/N=48 flip (B/F2/I1)." The independent route is a Wolfram RK4
  integration (5 keys, labels match); NDSolve was attempted first and
  failed. Caveat: the claim is label/orbit-level at $T=200$ — the ODE
  energies have not converged (s38 ODE $F_{exc}=-0.014006$ vs PDE
  $-0.019941$). The generic-coupling reading is killed (PS-R18-1, with
  the degeneracy caveat that all 6 off-shell modes are triad partners);
  the shell-inventory-threshold reading of the flip is killed (PS-R18-2:
  the N=48-minus-N=32 shell set is empty).
- D-1801b (competitor stability): "The saved triad-leak competitor is a
  metastable minimum: 0 negative modes (even-block lowest $7.8\times
  10^{-15}$, a translation zero mode; first positive 0.2255; odd-block
  lowest 0.2538); $\Delta F = 2.143005083280247\times 10^{-3}$
  (B/F2/I1)." The independent route is a Julia dense-Hessian
  computation (Ritz values are one-sided upper bounds, so it
  corroborates the spectrum; the lane's `lobpcg` residuals are the
  sign's primary evidence). The cubic share of $\Delta F$ is 0.8423
  (PS-R18-10 CONFIRM, with the cancellation caveat: quadratic +162%,
  quartic −146% nearly cancel).
- D-1801c ($L=6\pi$ census): "At $L=6\pi$, P2, the census occupancy
  order by per-copy mean is axis $>$ mixed-16 $>$ type-24
  ($10.00 \pm 3.16$ / $1.06 \pm 0.26$ / $0.33 \pm 0.12$), matching the
  frozen PS-R16-5 order; both steps are resolved beyond $2\sigma$
  ($2.82\sigma$, $2.57\sigma$); 35/40 ends $D_4$, 5/40 non-$D_4$ (C/F3/I1,
  sampled census, one route)." The raw-count order contradicts the
  frozen order as raw totals — reported, not hidden; raw totals are
  dominated by orbit size and were never the mechanism's (per-copy)
  reading. Caveat: $N=32$ only; run-17 D-1 showed the grid flips s38 at
  $L=5\pi$, so an $N=48$ re-run is the sharpest follow-on.
- G-D3 stays OPEN-narrowed; "selects $D_4$" is B/F2/I1 for the mechanism
  (D-1801a) and the competitor identification (D-1801b), C/F3/I1 for the
  scaling census — do not quote any of them as a closure.

## 2. G-E5 ($p=5$) — adj-r18
- D-1802a (tops-only lift): KILLED. "A second timeout at 1800 s on the
  tops-only lift (died in `fixed()`/SymEngine CSE, never reached
  tracking)." No grade; next attack is a CSE-bypassing construction via
  HC internals, priced on prefixes first. PS-R18-4 (lift-is-faithful
  tabulation) is UNTESTED — the close carries the flag "scope
  challenged by PS-R18-4, untested".
- D-1802b (vanishing locus mod 5): "The transfer FAILS, recorded as a
  result: the mod-5 vanishing locus has no dimension-4 part (dim 3 on
  both engines, both tops inputs); the named new component is J-comp 1
  $= I_8+(b_2,b_7)$, dim 3 (C/F3/I1)." Its degree is unresolved (cuts
  give 82 vs 84 — the same genericity failure as comp 8 in run 17).
- D-1802c ($p=7$ decomposition): KILLED. "msolve priced at $>300$ s,
  timed out at the hard 1800 s cap (EXIT=124, empty output); the
  weighted order timed out at 300 s." No grade; next attack is a block
  order + re-priced msolve.
- D-1802d (comp 8 over $\mathbb{F}_{25}$): "Comp 8 is degree 84 on two
  independent generic hyperplane sections over $\mathbb{F}_{25}$, on
  two engines (msolve via Weil restriction + Singular direct)
  (B/F2/I1)."
- G-E5 stays OPEN; the interval $[9171, 40959]$ is unchanged.

## 3. G-A12 S2 (icosahedral signature) — adj-r18
- D-1803a ($\min g_V$ both balls): "PASS at REDUCED strength:
  $\min g_V > 0$ on both balls ($7792.937 \pm 0.103$ ball 0;
  $5516.507 \pm 0.055$ ball 1); 6 vertex boxes clear at reduced
  strength (C/F3/I1)." Caveat: the ray-ratio kill as coded fired
  (`ray_ratio_kill: true`, both balls); the report's "kill does not
  fire" rests on a post-hoc redefinition to the small-$\rho$ triple
  (ratios 99.34–99.96, verified genuine) — recorded as AM-VGA12-1,
  adopted for future runs only in freeze-in-advance form. The
  `caveat-ray-ratio-kill` field travels with the claim record.
- D-1803b (interval cover): "FAIL (cover) — a result, not a
  non-result: 0/64 cells of the $4^3$ cover pass; the failure is
  enclosure width, not negativity (all 100 centre point evaluations
  positive, 0.209–0.675); the bisection ladder extrapolates to
  $h\sim0.002$–$0.004$ ($\sim10^7$–$10^8$ cells), infeasible (C/F3/I1)."
- D-1803c (main-chart integration): "PASS branch (i): `check_tiling`
  main EXIT=0 on the full union, 13 gaps, exactly the 13 timeout
  nodes; coverage re-measured by frozen `coverage.py` at 99.755% ±
  0.011% chart volume (C/F3/I1)." The run-13 figure 93.769% ± 0.054%
  is SUPERSEDED by this re-measurement. The v1.0.1 union result
  (gaps=76) is superseded — it had a boundary packing bug (a hi
  coordinate equal to $S=2^B$ overflowed its field, adding 63 spurious
  gaps); the verdict rests on v1.0.2 only. Node393 runs in 1.5 s
  (was 600 s timeout). The sub→main frame problem was solved by
  `sub2main.py` (volume preserved, tags monotone).
- D-1803d (boxes 877/897): "Both candidate boxes are COVERED by
  wall+modulus (877: wall $m_{face}=0.889894386142$,
  $L_{loc}=11.969350$; 897: wall $m_{face}=0.931428512300$,
  $L_{loc}=9.027629$; kept count 1280 constant on both $5\times5\times5$
  grids; modulus headroom $14\times$/$34\times$ the measured $L_{loc}$)
  (C/F3/I1)." This is NOT a revival of A-4: no global modulus is
  claimed. The load-bearing assumption (grid-measured $L_{loc}$ bounds
  true local variation) is mitigated, not discharged.
- Residual restated: 13 gap cells, 2 closed by wall+modulus, 11 open
  (5 parallel-point + 6 $\tilde I$-crossing). G-A12 S2 stays
  OPEN-narrowed. S2 is OPEN (adj-r18); G-A12's first Status line
  (CLOSED-scoped, run 11) is unchanged.
