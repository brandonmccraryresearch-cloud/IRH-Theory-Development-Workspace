# RUN21_MANUSCRIPT_NOTES.md — IRH run 21 (2026-12-06)

Adjudicated run-21 rulings: `swarm/run21/adj/ADJUDICATION.md`
(sha256 `a8bdcc465c461bf4dace5cd5ca0c9a1aeb72ee5e4c07fc5d04d938afc41830b5`).
Record verification: `swarm/run21/w-rec21/Vrec21_REPORT.md` (NO-GO on
one blocking finding — wrong grades in the v-ge5 report — plus three
text-only findings; all fixed; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — eighth consecutive run unmoved;
runs 14–21 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none. **Single-operator
caveat (every grade):** the run-21 coordinator ran the lanes, the
checkers, the verifier re-runs and the adjudication — every run-21
grade is same-operator (I1) and caps at F3; F2 is unreachable in a
passing packet this run. How to cite each run-21 result if the IRH
manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r21
- D-2101a (type-24 Hessian, s13): NOTDONE, no grade. "The s13
  re-derivation is VERIFIED (label nonD4, $t_{\mathrm{stop}} = 108.0$,
  $F_{exc} = -0.02131267337794074$ exactly the run-21 census value,
  $n_{occ} = 42$; wall 2272.94 s). The even Hessian reached 7 of 8
  sub-blocks — the 0.02033 eigenvalue from D-20a is reproduced exactly
  in sub-block 1 — then sub-block 7 OOM'd
  (`_ArrayMemoryError`, unable to allocate 40.5 MB, peak RSS
  3,826,332 KB, EXIT=1) at the 4 GiB cap. The odd block, control, and
  checker never ran." Per EXP-2101 an OOM kill is NOTDONE, never a
  result; a plain re-resume would OOM identically (deterministic
  seeds) and was not attempted. Recorded discrepancy: D-20a vs the
  run-21 re-derivation differ in $t_{\mathrm{stop}}$ (114.0 vs 108.0)
  and in the 9th digit of $F_{exc}$ — floating-point non-determinism
  in a chaotic trajectory, not a different seed or command. Next
  attack: a memory-leaner sub-block-7 run, or a larger cap on
  Brandon's word; the checkpoint survives
  (`hess/ckpt_even_nodrop.npz`, 891 MB).
- G-D3 stays OPEN-narrowed.

## 2. G-E5 ($p=5$) — adj-r21
- D-2102a (PS-R19-11 guard, cheapest dim route): KILL, no grade.
  "The `degBound` dim route is INCONCLUSIVE (degBound 9/10/12/14 give
  dim 7/7/7/7, all EXIT=0) and the section-cut tripwire TIMED OUT at
  300 s at degree 19 (EXIT=124, empty .gb)." Checker AGREE (9/9).
  The guard was NOT discharged by this lane's routes.
- D-2102b (HC.jl construction, chunked build): KILL, no grade. "9 of
  10 chunks completed; chunk02 (polys 718–1434) CRASHED (signal 11,
  EXIT=139, peak RSS 3,492,752 KB, 169 s, during fixed_nocse2). The
  9-chunk maxes reproduce the run-19 reference numbers EXACTLY (eval
  58.2016530598201, rel diff 0; FD 2.96611e-08, rel diff 0), but the
  reproduction is incomplete (6452/7169 polys), so the lane does not
  MET." Checker AGREE (11/11). Next attack: re-chunk the heavy region
  (split chunk02; the 358-poly fit cost 800,592 KB). No component list
  comes out of this lane; the PS-R20-8 / PS-R19-7 clause carries to
  run 22.
- D-2102c (p=7 decomposition, reversed block order): "MET (GB) +
  guard NEGATIVE — the reversed block order
  ($(a_1,a_2,a_4,a_5,a_6,a_7,b_0,b_3)$, msolve `-e 6`, seed 20261206)
  COMPLETED the GB (EXIT=0, 19,020,015 B, 1031 elements, max degree
  32) where E-3d's `-e 2` crashed at deg 17; the control (old-order
  prefix, `-e 2`) reproduces the 109-element basis. Singular dim = 6,
  mult 2 (re-confirmed) — the PS-R19-11 guard is discharged
  NEGATIVELY: $J_s \bmod 7$ has a dim-6 part, not dim-4, so the p=7
  decomposition premise is false and that route is dead (C/F3/I1)."
  minAssGTZ timed out at the 1800 s cap (xcheck PARTIAL), so the
  component list is unmeasured. Checker AGREE (8/8). Next attack: the
  degree-bounded decomposition. Caveat: single-operator — this is
  method evidence for a future second-operator F2, not F2 itself.
  Correction: the reframe's "default-order calibration" label has no
  source — E-20a's calibration crash IS the E-3d `-e 2` run; E-21c as
  framed was VOID and was re-scoped by tightening amendment.
- G-E5 stays OPEN; the interval $[9171, 40959]$ is unchanged. No
  component list exists.

## 3. G-A12 S2 (icosahedral signature) — adj-r21
- D-2103a (Dirichlet-kernel bound): "KILL-interval-form — the kernel
  phase-width distribution wraps at 0.9890 (target, max 359.02 rad)
  and 0.9982 (control, max 1056.16 rad), both above 0.5, so the
  interval form is KILLED on both cells (C/F3/I1)." Checker AGREE
  (12/12, double + exact50). Next attack named: non-interval kernel
  evaluation, or a smoothed-weight num.
- D-2103b (parallel-point cells): "CONFIRM + ARTIFACT-boundary — 716
  CONFIRMs as a genuine parallel-point cell (1 interior hit
  $y=(1/3,1/3,1/3)$, $K=(3,1,1,1)$, ARC-ABSENT, kept_grid=[422]);
  784/795/798/821 are ARTIFACT-boundary (1 BOUNDARY hit each,
  ARC-CONFIRMED) — not killed, blocking status OPEN; 526 KILLED
  (NO-PARALLEL-POINT, ARC-CONFIRMED), matching the A-1c record
  (C/F3/I1)." Checker AGREE; fresh-workdir rerun byte-identical. The
  residual sharpens from 11 to 1 interior + 4 boundary-only, with 795
  and 798 sharing $y=(1/2,1/2,0)$ (a double-count).
- Residual restated: 13 gap cells (run-18 figure), 2 closed by
  wall+modulus, 11 open at run-20 close, now sharpened to 1 interior
  (716) + 4 boundary-only (784/795/798/821, one shared point).
  G-A12 S2 stays OPEN-narrowed.

## Record corrections filed with this run

- msolve `--random-seed` DOES exist (refutes the run-20 PS-R20-5
  claim); verified twice by direct run. See
  `programme/RECORD_FIXES_run21.md`.
- The E-3d/E-20a "default-order calibration" label has no source
  (PS-R21-8 CONFIRMED by desk check). See
  `programme/RECORD_FIXES_run21.md`.
