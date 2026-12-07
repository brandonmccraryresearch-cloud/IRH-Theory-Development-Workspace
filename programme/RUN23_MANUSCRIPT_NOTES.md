# RUN23_MANUSCRIPT_NOTES.md — IRH run 23 (2026-12-07)

Adjudicated run-23 rulings: `swarm/run23/adj/ADJUDICATION.md`
(sha256 `dc7c067ae684002f663f68df68db9d0e094cd5d244647b8ad522486c3be5f60f`).
Record verification: `swarm/run23/w-rec23/Vrec23_REPORT.md` (GO
conditional — no blocking finding; mechanical pre-merge fixes R1–R4
and text-only findings T1–T3, all applied; merge proceeds on the
fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — tenth consecutive run unmoved;
runs 14–23 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: the D-23b first singles
run's in-progress single, the E-23a/E-23b first launcher attempts
(EXIT=127), the A-23b first-run result, the pre-repair decay JSON, the
original coordinator's in-memory context — all recovered / re-run /
not depended on (see `programme/RECORD_FIXES_run23.md`). **Single-operator
caveat (every grade):** the run-23 coordinator ran the lanes, the
checkers, the verifier re-runs and the adjudication (the rescue
coordinator finished the close from the files after the original
coordinator died on context overflow) — every run-23 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-23 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r23
- D-2301a (D-23a, s36 odd sector): KILL-leak GENERALIZES (C/F3/I1).
  "12 eigenvalues, 0 negative; $\lambda_{\min} = 0.234896498451$;
  lowest cluster mean_off73 $= 0.573227019622 > 1/2$, mean_w_occ42 $=
  0.0$." The KILL-leak is a family property of the type-24 odd sector,
  not a seed accident (s13 and s36 agree). The $1/2$ threshold itself
  stays unvalidated by any control (odd control degenerate again,
  $\Delta = 0$ exactly, R23-F-965). Checker AGREE.
- D-2302a (D-23b, convergence audit): MET (C/F3/I1). "$\lambda_{\min}$
  unchanged under the maxiter-400 perturbation; $|dFexc_{last50}| =
  8.37\times10^{-13} \le 10^{-11}$; decay slope $-0.335553 < 0$."
  Singles blemish: modes 21–23 did not reach the $10^{-6}$ absolute
  tolerance (mode 21 resid_abs $3.7001\times10^{-6}$); relative
  residuals $\le 1.1\times10^{-10}$. The tol-$10^{-8}$ kill test
  (PS-R23-2) KILLED the absolute-reading challenge: ratio
  $1.08\times10^{-5}$ still above $10^{-5}$, so the RELATIVE-residual
  reading (R22-F-962) survives — but the close-condition residual
  reading as written demands an absolute residual/$\lambda_{\min} <
  10^{-5}$ the solver cannot reach at tol $10^{-8}$; a defective-
  condition note (AM-PENDING-R23-1) is queued for Brandon's word,
  NOT applied. Checker AGREE.

## 2. G-E5 (decomposition / component list) — adj-r23
- D-2303a (E-23a): KILL priced-infeasible, **no grade**. Singular
  `equidim` on $I_{\le 7}$ timed out at the 300 s priced prefix
  (EXIT=124). The minAssGTZ route is dead; the component list needs
  a new route. Registered next attack: numerical irreducible
  decomposition (PS-R23-12) — a priced pilot witness set for one
  generic linear section of the dim-6 part of $I_{\le 7}$ (HC.jl,
  monodromy), run-24 priority lane.
- D-2304a (E-23b): KILL priced-infeasible, **no grade**. Julia pilot
  timed out at 300 s (EXIT=124); extrapolated full-solve $\ge
  12{,}147$ s $> 7200$ s budget. **Record correction:** the agenda /
  EXP-2304 phrase "(C/F3/I1 as a negative result)" for this lane was
  wrong — a priced-infeasible KILL carries NO grade (run-22 E-22a
  precedent). See `programme/RECORD_FIXES_run23.md` item 1. The
  PS-R20-8 / PS-R19-7 lift-vs-cover clause carries to run 24.

## 3. G-A12 (S2 residual / 716) — adj-r23
- D-2305a (A-23a, smoothed-weight num): CONFIRM (C/F3/I1). "num $=
  13537.5$ / $2703.76$ on the two cells; dps-50 sign agrees with
  double." The A-22a reading is CONFIRMED by a second route.
  PS-R23-6 KILLED by the refinement control (minima unchanged, smooth
  basins). Checker AGREE.
- D-2306a (A-23b, finer enclosure for 716): OFF-LOCUS (C/F3/I1).
  "716 is OFF-LOCUS at a 100x finer enclosure (num $> 0$ at all five
  deltas $10^{-2}, \dots, 10^{-6}$; dps-50 at $10^{-6}$ $=
  597074.73436088336948\ldots$, sign agrees with double). **716 drops
  from the S2 residual (1 distinct point).**" The S2 residual is now
  3 boundary points, all ARC-CONFIRMED. The packet control is
  cross-lane (the A-23a target execution) — the invalidated first
  run's driver script no longer exists, so its inputs cannot be
  attested; the cross-lane control is accepted by v-rec23 (8a) and
  disclosed in the packet, adjudication, close report, LESSONS.md
  (R23-S-526) and the Vga12 report. Checker AGREE.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R23-11 (SUB_K $= 2$ re-solve of modes 21–23) and PS-R23-10 (B)
  (inter-shell coupling computation) are run-24 priorities; both
  mechanisms stay LIVE. PS-R23-5 (chunking-independence check) is a
  run-24 priority. PS-R18-4 still UNTESTED (sixth run running);
  PS-R19-8 disclosed, not resolved.
- Lesson prefix for run 24: R24-F-969 / R24-S-528.
