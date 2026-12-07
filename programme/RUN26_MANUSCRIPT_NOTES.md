# RUN26_MANUSCRIPT_NOTES.md — IRH run 26 (2026-12-07)

Adjudicated run-26 rulings: `swarm/run26/adj/ADJUDICATION.md`
(sha256 `02a999b33de648cf7651d2cde2f2897c7a4a290881949129f50ce53f7d744a89`).
Record verification: `swarm/run26/w-rec26/Vrec26_REPORT.md`
(CONDITIONAL GO — one mechanical pre-merge record fix R1, no blocking
finding; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — thirteenth consecutive run unmoved;
runs 14–26 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: none unaccounted (one
runtime restart 21:41 UTC; no lane work lost — see
`programme/RECORD_FIXES_run26.md`). **Single-operator caveat (every
grade):** the run-26 coordinator ran the lanes, the checkers, the
verifier re-runs and the adjudication — every run-26 grade is
same-operator (I1) and caps at F3; F2 is unreachable in a passing
packet this run. How to cite each run-26 result if the IRH manuscript
is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r26
- D-2601a (D-26a, odd-mode shell-power seed-stability): MET (C/F3/I1).
  "All 6 odd modes pass (max diffs ≤ $1.12\times10^{-7}$; top-3 sets
  identical); within-seed spread 0.7886 shows the bar discriminates."
  The PS-R25-4 broad-spectrum structure is reproducible across s13/s36,
  not seed noise. No further seed-stability lane is registered.
  Checker 33/33 PASS.
- D-2602a (D-26b, shell-resolved transfer statistic): KILL (C/F3/I1).
  "GATE 1 confirmed PS-R26-1 ($S_{73,69} = S_{69,73}$ to $2.78\times
  10^{-17}$); re-frozen on unordered pairs as a neutral correction.
  0/12 modes pass (min top-$U$ 0.20056, min ratio 1.13, min contrast
  $-0.17$); null spread 0.116 < 0.20, calibrated." The leak's coupling
  does NOT concentrate in one shell pair. The re-freeze is
  verdict-invariant: 0/12 MET under the v1 ordered criterion as well
  (v-rec26 decisive check). Next attack: per-mode variation / the
  (73,73) diagonal channel (top in 4/12 modes).
- D-2603a (D-26c, tol-$10^{-7}$ discriminating point): NOTDONE, **no
  grade**. "Measured resid $2.19988\times10^{-7}$ at tol $10^{-7}$
  falls in the frozen NOTDONE gap (KILL < $1.959\times10^{-7}$; MET ≥
  $2.369\times10^{-7}$)." The residual has **plateaued** at
  ~$2.1999\times10^{-7}$ for tol $10^{-7} / 10^{-8} / 10^{-10}$ — the
  floor model's linear-in-tol form fails, but the floor $F$ itself
  survives, and no run-25 recorded value is falsified (so the run-25
  D-25c MET grade stands). Next attack: re-fit the tol-dependence
  with a saturating / $F + A\cdot\mathrm{tol}^p$ form on the four
  points; the $10^{-7}$ point is now data.

## 2. G-E5 (decomposition / component list) — adj-r26
- D-2604a (E-26a, cheaper-route pricing): MET (C/F3/I1). "Control MV
  865,523 reproduced exactly; probes (i-a) MV 5359 per-path 0.01209 s,
  (i-b) MV 3580 per-path 0.01521 s; prices (i-a) **259.1 s**, (i-b)
  **173.1 s** (both ≤ 7200 s)." The grade covers the PRICE, not a
  solve — no solve was executed. Caveat, recorded: the low
  path-success rates (71.1%, 4.8%) caveat the routes' output. A
  no-transfer sensitivity control (326.1/217.8 s, still MET) bounds
  the transfer assumption. Next attack: whether a cheap route can
  produce the desired output (a solve on (i-a)/(i-b) at the priced
  cost); the (i-b) 4.8% success rate is the sharpest question. A
  larger cap / cheaper-route execution stays Brandon's word.
- D-2605a (E-26b, msolve degree cross-check probe): NOTDONE, **no
  grade**. "msolve degree $D_{ms} = 277 \ne$ HC solution count
  $N_{sol} = 275$ on R (off by 2) → route unvalidated; full section
  not authorized." First msolve routing on $I_{\le 7}$ does not
  validate the route. Desk sensitivity: even on a passing control the
  extrapolation (~6536 s) exceeds the 3600 s cap. Next attack: source
  of the 2 (multiplicity vs the 15 failed HC paths); the full section
  stays unaffordable on extrapolation.

## 3. G-A12 (S2 residual / 716) — adj-r26
- D-2606a (A-26a, argmin-angle rationality desk check): KILL
  (C/F3/I1). "No rational with denominator ≤ $10^4$ at $10^{-12}$
  (best errors $3.57\times10^{-9}$, $3.74\times10^{-8}$)."
  Bound-relative: the $10^4$ bound is recorded as unjustified as a
  feasibility bound (PS-R26-10 RECORDED AS UNJUSTIFIED) — the KILL
  says no rational exists within the tested bound, not that the
  cyclotomic route is closed. Next attack: a certified
  transcendence/irrationality argument (priced), or a larger
  denominator bound with its cost filed first.

## 4. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R18-4 still UNTESTED (ninth run running); PS-R19-8 disclosed,
  not resolved. AM-PENDING-R23-1 still QUEUED for Brandon's word.
  The PS-R20-8/PS-R19-7 clause carries a tenth time — run 27's
  reframe must either register a component-list-producing lane or
  retire the clause.
- Lesson prefix for run 27: R27-F-988 / R27-S-544.
