# RUN22_MANUSCRIPT_NOTES.md — IRH run 22 (2026-12-06/07)

Adjudicated run-22 rulings: `swarm/run22/adj/ADJUDICATION.md`
(sha256 `30e01e621d49da1a5178c482b1b94afd10d6d2bf6ec5351e1feeaca3eada19bc`).
Record verification: `swarm/run22/w-rec22/Vrec22_REPORT.md` (NO-GO on
one blocking finding — the five graded packets were still pre-run
skeletons — plus two text-only findings and one record-fix item; all
fixed; merge proceeds on the fixed record).
All three gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — ninth consecutive run unmoved;
runs 14–22 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: the D-22b control's first
attempt, the s36 priced piece's first launch, /tmp launchers, /usr/local/bin
symlinks, the crashed priced-piece log — all recovered / re-run / not
depended on (see `programme/RECORD_FIXES_run22.md`). **Single-operator
caveat (every grade):** the run-22 coordinator ran the lanes, the
checkers, the verifier re-runs, the adjudication and the packet fill —
every run-22 grade is same-operator (I1) and caps at F3; F2 is
unreachable in a passing packet this run. How to cite each run-22 result
if the IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r22
- D-2201a (D-22a even sector, s13): MET (C/F3/I1). "24 eigenvalues;
  count_negative $= 0$; $\lambda_{\min} = 0.02033004084373079$;
  first-positive cluster mean_off73 $= 0.0$, mean_w_occ42 $=
  0.9996221620051067$." Checker AGREE (34 PASS first pass; 56 PASS
  combined; packet-fill fresh re-run 55 PASS + 1 SKIP, exit 0). The
  close condition is read as the RELATIVE residual ($1.09\times
  10^{-11}$); the absolute reading ($3.31\times 10^{-5}$) is
  unattainable under tol $= 10^{-6}$ and cannot be the intended reading
  (R22-F-962; both numbers recorded). The D-22a singles' tolerance
  blemish stands (modes 21–23 did not reach 1e-6).
- D-2202a (D-22b odd sector + s36, C/F3/I1). Odd: KILL-leak — "12
  eigenvalues, 0 negative; lowest cluster mean_off73 $=
  0.573227019622 > 1/2$, mean_w_occ42 $= 0.0$ — the leak test fires
  for the first time." s36: MET — "re-derivation VERIFIED
  ($F_{exc} = -0.021312673488095957$ exactly the census value,
  $t_{\mathrm{stop}} = 111.0$); 24 eigvals, 0 negative,
  $\lambda_{\min} = 0.020330050199344574$; cross-seed match
  $|\Delta\lambda_{\min}| = 9.36\times 10^{-9} \le 10^{-3}$."
  Checker AGREE (33 PASS s36; packet-fill fresh re-runs exit 0). The
  odd control is DEGENERATE (fails the frozen band, $|\Delta| = 0 <
  10^{-5}$ — the statistic is structurally 0); the s36 odd block was
  not run (the EXP's s36 component is the even block only).
  Correction: the D-20a vs run-21 discrepancy is a SEED DIFFERENCE
  (s02 vs s13), not floating-point non-determinism — R21-F-948's
  attribution is corrected (R22-F-949; see
  `programme/RECORD_FIXES_run22.md`).
- G-D3 stays OPEN-narrowed.

## 2. G-E5 ($p=5$) — adj-r22
- D-2203a (E-22a degree-bounded decomposition): KILL, no grade.
  "minAssGTZ on $I_{\le 7}$ (25 elements) did not finish within the
  300 s priced prefix (timeout EXIT $= 124$). Per EXP-2203 K1: the
  minAssGTZ route is out of reach on this GB at this scale." The
  component list stays unmeasured; the question carries to run 23
  with the 300 s price recorded. Checker confirms (EXIT $= 0$; Ib sha
  matches, element count 25, kill reason recorded). The dimension
  result dim($I_{\le 7}$) $= 6$ stands as a desk check only.
- D-2204a (E-22b re-chunk chunk02): MET (C/F3/I1). "All 4 sub-chunks
  built cleanly (02d 62.7 s, 02c 57.1 s, 02b 36.3 s, 02a 41.5 s); no
  crash at the run-21 phase/signature in any sub-chunk — the
  size-driven reading stands and the re-chunk is validated.
  Full-system maxes (7169/7169): eval 58.201653059820096, fd
  2.966113845522535e-08 — reproduced exactly (rel diff 0)." Checker
  AGREE (12 PASS). The stage-2 price stays a carry to run 23 per the
  PS-R20-8/PS-R19-7 clause. Caveat: single-operator — this is method
  evidence for a future second-operator F2, not F2 itself.
- G-E5 stays OPEN; the interval $[9171, 40959]$ is unchanged. No
  component list exists.

## 3. G-A12 S2 (icosahedral signature) — adj-r22
- D-2205a (A-22a non-interval kernel evaluation): CERTIFIES-WRAP
  (C/F3/I1). "The non-interval kernel evaluation separates the same
  way on both cells: easiest cell num_true_min $= 25391.8$, control
  cell num_true_min $= 11218.6$, dps-50 sign agrees — ROUTE-VERDICT
  CERTIFIES-WRAP at route level." Checker AGREE (10 PASS). Next attack
  named: smoothed-weight num (run 23).
- D-2206a (A-22b exact-locus test): OFF-LOCUS (C/F3/I1). "716, 784,
  shared 795/798, and 821 are all OFF-LOCUS ($I(K) = 1$ at every hit,
  num $10^5$–$10^6$ positive at every $\delta$). 716 drops from the
  parallel-point residual (ARC-ABSENT); the 3 boundary points are
  ARC-CONFIRMED and reclassified as arc-mechanism." Checker AGREE
  (53 PASS). A finer enclosure for 716 and the s36 odd block are
  run-23 registrations.
- Residual restated: 1 interior (716) + 4 boundary-only (784/795/798/
  821, one shared point) at run-21 close; 716 now drops from the
  parallel-point residual, but stays in the S2 residual as
  uncertified unless a finer enclosure certifies it. G-A12 S2 stays
  OPEN-narrowed.

## Record corrections filed with this run

- R21-F-948 is wrong on attribution: the D-20a vs run-21 discrepancy
  is a seed difference (s02 vs s13), not floating-point
  non-determinism (R22-F-949). See `programme/RECORD_FIXES_run22.md`.
- D-22a close-condition residual reading is RELATIVE, not absolute
  (R22-F-962). See `programme/RECORD_FIXES_run22.md`.
