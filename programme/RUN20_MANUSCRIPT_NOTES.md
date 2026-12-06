# RUN20_MANUSCRIPT_NOTES.md — IRH run 20 (2026-12-05/06)

Adjudicated run-20 rulings: `swarm/run20/adj/ADJUDICATION.md`
(sha256 `39de26ad6d1f40bd89c4588515aeb98d0a45c44201891122fecf6521e14e00e1`).
Record verification: `swarm/run20/w-rec20/Vrec20_REPORT.md` (NO-GO on two
text-only findings; both fixed; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — seventh consecutive run unmoved).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none. **Single-operator
caveat (every grade):** the rescue coordinator ran the lanes, the
checkers, the verifier re-runs and the adjudication — every run-20
grade is same-operator (I1) and caps at F3; F2 is unreachable in a
passing packet this run. How to cite each run-20 result if the IRH
manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r20
- D-2001a (N=48 Hessian): "The re-derived N=48 s02 state is
  competitor-stable: 0 negative modes in both parity blocks;
  first-positive cluster mean_off73_abs 0.0; $\lambda_{min}$ even
  0.02033, odd 0.14965; close condition holds (residual/$\lambda_{min}$
  4.1e-7 < 1e-5); control differs (mean_w_occ42 0.93477 vs 0.99962)
  (C/F3/I1)." Separate component: the flatness reading is KILLED —
  the odd $\lambda_{min}$ is within factor 2 of N=32's 0.2255. Caveat:
  the N=48 field files are LOST with the VM; s02 was re-derived
  locally and its acceptance passed (label nonD4, $F_{exc}$ diff
  2.2e-16, n_occ 42). Blemishes: the even result dict was reconstructed
  from the log after the odd run overwrote it (AM-D20a-6,
  checker-validated); the gradient guard was recalibrated (AM-D20a-3);
  LOBPCG was sub-blocked twice for the 4 GiB cap; the control was
  checkpointed after three restart kills (AM-D20a-7). The verdict is
  scoped to the s02 family; the type-24 family is untested.
- D-2001b (aggregation re-filing): "The run-19 aggregate reproduces
  exactly on re-filing: 38/38 runlog→summary linkage (label, $F_{exc}$,
  t_stop, copy type); per-copy mean matches the frozen order; control
  (drop one key) differs visibly (0.7838 vs 0.7632) (C/F3/I1)." The
  verifier re-ran the target and the checker in a fresh workdir — both
  byte-identical. The hole reading is KILLED (PS-R20-4). Caveat: the
  packet covers the aggregation only; the weighting (per-key vs
  per-copy, PS-R19-8) is stated in the packet, not resolved.
- G-D3 stays OPEN-narrowed; "selects $D_4$" is C/F3/I1 for the census,
  the energy convergence, and the competitor identification — do not
  quote any of them as a closure.

## 2. G-E5 ($p=5$) — adj-r20
- D-2002a ($p=7$ decomposition re-priced): "MET priced-infeasible —
  the full msolve run is priced out by calibration (VM 8 GiB crash at
  degree 17; 1800 s × 24 threads = 43,200 s vs the 1800 s budget,
  factor 24); the desk extrapolation killed the run before any msolve
  second was spent (C/F3/I1)." Control (log truncated to deg ≤ 12 →
  CANNOT-KILL) proves the verdict comes from the observed tail. Open
  item, not a failure of this lane: the PS-R19-11 guard stays
  undischarged ($\dim J_s \bmod 7$ stays unknown — the Singular
  `dim(std(Js))` probe timed out twice at 300 s).
- D-2002b (HC.jl construction re-run): KILLED, no grade. "The HC.jl
  construction does not reproduce locally: it crashes twice identically
  (`std::bad_alloc`, EXIT=139, ~60 s, peak RSS ~3.30 GB) under the
  local 4 GiB virtual cap; the run-19 construction ran on the VM with
  a 20G MemoryMax scope. The launcher's frozen text '(construction
  reproduction stands as MET)' is VOID." No grade, no graded packet.
  Durable progress: HomotopyContinuation v2.24.1 is now installed
  locally (161 dependencies precompiled), unblocking the install sense
  of E-2d for run 21; the construction itself needs a memory-leaner
  build or a larger cap on Brandon's word.
- D-2002c (degree-84 second local route): "The degree of J-comp 1 is
  84 on a second local route: local msolve legs + Singular staircase;
  cut-2 VDIM $7056 = 84^2$ (degree 84 over F25); the msolve control
  discriminates (pure-power leading monomial missing for x9 and y5,
  DIM not 0, VDIM infinite) (C/F3/I1)." The verifier re-ran the
  checker (AGREE, byte-identical) and the staircase on the saved `.gb`
  files (both identical). Caveat: single-operator — this is method
  evidence for a future second-operator F2, not F2 itself.
- G-E5 stays OPEN; the interval $[9171, 40959]$ is unchanged.

## 3. G-A12 S2 (icosahedral signature) — adj-r20
- D-2003a (enclosure failure mechanism): "CONFIRM-phase-wrap — the
  aggregate enclosure fails intrinsically to the enclosure form, not
  by intrinsic negativity: 50-digit num_lo stays << 0
  (-9263313104.607) with wrapped fraction 0.9890 and phase max
  359.02 rad (C/F3/I1)." Standalone same-binary control differs from
  the target and matches the run-19 record byte-identically. The PRIOR
  plant (num_lo = -9.26331e8, wrong exponent) stays caught. Next
  attack named: the Dirichlet-kernel bound.
- D-2003b (rotated-frame tiling): "CONFIRM frame-independent — all six
  $\tilde I$-crossing cells do not tile in either frame: VERDICT=GAP
  6/6 in the main frame and in the rotated frame R(t,s1,s2) =
  (t,1/2-s2,s1), det +1; whole-root gaps 1023 every cell, both frames;
  in-box gaps never shrink (deltas 0,0,+3,0,+3,0); control node 782
  TILEs both frames (C/F3/I1)." The ps6-rot pre-check kills the
  parallel-point reading (all six NO-PARALLEL-POINT). The verifier's
  fresh-workdir rerun reproduces all outputs byte-identically.
- D-2003c (ball-1 exact verdict): "MET-same-scale — $d_1/d_0 =
  2.07078702656$, same scale (C/F3/I1)." The verdict is
  control-relative (exact d1 and d0 with their ratio; same scale frozen
  as $0.1 \le d_1/d_0 \le 10$). Correction recorded in the lane: the argmin
  coordinates are Fibonacci-formula values, NOT Q(√2) elements; what
  is exact is the plane normals and the formula — the ratio test is
  unaffected.
- Residual restated: 13 gap cells (run-18 figure), 2 closed by
  wall+modulus, 11 open (5 parallel-point + 6 $\tilde I$-crossing).
  G-A12 S2 stays OPEN-narrowed.
