# RUN35_MANUSCRIPT_NOTES.md — IRH run 35 (2026-12-08)

Adjudicated run-35 rulings: `swarm/run35/adj/ADJUDICATION.md`
(sha256 `9c09cc1dbcc18dbbe1e1c85164065d3b06088ceefab16f06cf9690411959331b`).
Record verification: `swarm/run35/w-rec35/Vrec35_REPORT.md`
(self-sha, verifier-stated:
`1ccae674727416b615cca850eaf8093f56d7e7c836b6bb621fb8fd000d404a4a`)
(CONDITIONAL GO — three parent-side record fixes R1–R3, no blocking
finding, no verdict changes; merge proceeds on the fixed record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — twenty-second consecutive run unmoved;
runs 14–35 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only. **Run 35 was closed by a
single coordinator** (single operator, depth 2; no rescue needed).
LOST: no lane verdict depends on lost material (a restart fell ~13:54 UTC
during the run and killed the D-35b control mid-eigsh — relaunched as the
same frozen control, no partial result filed). **Single-operator caveat
(every grade):** the run-35 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-35 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-35 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r35
- D-3501a (D-35a, per-doublet separation $C = \log((w_A/b_A)/(w_B/b_B))$
  on s36_j3): NOTDONE, no grade (split). "$C$ = 1.7610/0.3392, ratio
  5.191 — direction-stable, strength-unstable — so the frozen rule
  reads NOTDONE (split)." Control PASS (filed D-33b values reproduce
  within 1e-9 relative, max rel diff 2.02e-16). PS-R35-2 REFUTED: the
  EXP's PS-R24-9 reachability claim does not hold for this lane —
  neither MET nor KILL could fire in-run and the control gate
  predetermined NOTDONE, so the lane is a confirmation, not a branch
  test. $C - (dW + dB)$ = 2.2e-16/1.1e-16 (the PS-R35-3 identity
  holds: "direction-stable, strength-unstable" is the identity
  restated, not a mechanism). Next attack: a null-seed-invariant
  signature (per-null separation, or the $a_q$-channel separation with
  a non-circularity control).
- D-3502a (D-35b, `eigsh`/ARPACK on the same operators): NOTDONE, no
  grade (control failed). "One `eigsh` call (k=4, which='SA', tol
  $10^{-10}$, maxiter 400, $v_0$ = `default_rng(14041)` + $P$
  projection) raised ArpackNoConvergence with ZERO partial
  eigenvalues after 6421 counted matvecs / 2995.2 s eigsh wall — the
  near-zero cluster (gaps ~1e-9) defeats ARPACK at tol $10^{-10}$
  within maxiter 400." The target was NOT launched; D-31c KILL stands;
  PS-R32-8 stays PARKED. This is NOT a stagnation finding — the
  control observation is a single-mode control observation, and no
  verdict is drawn from it. **Record correction 34:** EXP-3502's
  "$v_0$ exactly as the LOBPCG $X_0$" is false — the LOBPCG singles
  ran at seeds 14141/14142 (si=1) with the projection, and the desk's
  $v_0$ used seed 14041 with mean-subtraction only and no projection;
  the staged $v_0$ matches the EXP's stated construction (seed 14041
  + $P$ projection) and is NOT the LOBPCG singles' start. The price
  gate was never exercised (control failed); the verified prose
  projection is 8985.6 s (per-iteration wall 7.488 s × 1200), which
  would fail the 7200 s cap. Next attack: a LOBPCG variant with a
  different initial subspace, or shift-invert `eigsh` with sigma near
  0.02 (priced separately).

## 2. G-E5 (exact placement of the extremal pair) — adj-r35
- D-3503a (E-35b, precision ladder — acb prec 512 + mpmath dps 120):
  **MET (C/F3/I1, precision verdict only; G-E5 stays open).** "The acb
  ladder gives $N$ = 126 at prec 128 and $N$ = 128 at prec 512 (> 54),
  both extremals matched $\le 10^{-6}$ unique at the top rung (y135
  1.14e-26, y221 3.87e-31; full-precision errors 3.91e-10/4.25e-10;
  second dist 3.51e+05); 74 recovered args (max arg 276), 149 still
  nonfinite; the mpmath dps-120 second route agrees." The frozen rule
  fires MET: precision recovers the match; the E-34b NOTDONE resolves.
  Prec-512 errors equal prec-128 errors, so the "margin" reading is
  dropped and the MET rests on the 128 rung for the extremal match
  (512 adds 2 points to $N$). The control PASSES (filed-precision
  reproduction: 54 finite points, y135 1.03e-05 at arg 19, y221
  4.6e-06 at arg 20) and the reference gate PASSES. **Record
  correction 35:** the Q1 135 radii range is 2.65e-10–2.61e-05 (not
  1.5e-8–2.6e-5) and $|w'|$ ~3.5e2098 is the 221 root (1.8e2093 is the
  135 root only). Next attack: the full 277-count placement.

## 3. Cut lanes (record only)
- D-34a: NONE frozen — mechanism question stays open.
- A-35a ($B = 10^5$ CF test), E-29a probe execution, D-30b
  gate/threshold re-freeze: CUT as record — queued loosenings needing
  Brandon's word. $H$ 1% gate removal stays a queued loosening
  question. PS-R27-12b stays CLOSED-unaffordable; PS-R18-4 stays
  blocked-by-closure; AM-PENDING-R23-1 stays QUEUED.
