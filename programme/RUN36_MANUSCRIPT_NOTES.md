# Manuscript notes — IRH run 36 (2026-12-08)

**Verdicts:** D-36b NOTDONE (no grade); E-36b MET, C/F3/I1, as a precision
verdict only. **Recount:** 90/45/27/14/4 UNCHANGED (twenty-third straight run
unmoved). G-D3 and G-E5 stay open. No manuscript text changes in this run; the
notes below record what the run establishes for the manuscript record.

## What run 36 establishes

- **Full 277-count placement is done — on the float-cast route only (E-36b
  MET).** mpmath dps-120 places all 277 roots as distinct finite points, both
  extremals matched $\le 10^{-6}$ unique (y135 1.09e-07, y221 9.31e-08). The
  acb ladder is exhausted (prec 2048 still $N=128$). **Qualifier that must
  travel with this result (v-rec36 11h):** the MET is a verdict on the frozen
  float-cast procedure only. The full-precision-midpoint variant reads
  1.90e-06 at arg 20 and would NOT match within $10^{-6}$; the route's
  input-sensitivity noise at the extremals (~2e-6) exceeds the $10^{-6}$ bar.
  Read as a statement about the points themselves, "both extremals match
  within $10^{-6}$" is FALSE at arg 20 at full precision. Never cite the
  E-36b MET without the float-cast qualifier. The next G-E5 gate must freeze
  full-precision-midpoint (or exact rational) evaluation.
- **The block-start LOBPCG variant stalls like the single (D-36b NOTDONE).**
  At maxiter 400 the block trajectory overlays the filed single's to iter 403
  (0.98×) — start-independence of the stall is now demonstrated at full
  length, not just at the 30-iteration probe. Mode 4 is missed by value
  (Ritz 0.708/0.711/0.735). The next attack is the preconditioner
  restoration ($M=Mop$, $c_{\mathrm{pre}}=1.0$, seed 14041), with the caveat
  that it leaves $M$ confounded with $c_{\mathrm{pre}}$.
- **D-36a cut stands with a corrected reason (record correction 38).** There
  is no *separation* signature on the $a_q$ channel, but the doublet members
  ARE the top $a_q$ carriers on s36 (3rd + 1st on j3, 3rd + 2nd on j4; joint
  mass 45.61%/46.88%) while unremarkable on s13 (20th/39th percentile). The
  value-position candidate is case-unstable, not absent. The sharpest reduced
  problem is the case-instability of the $a_q$ top-carrier pattern.
- **PS-R35-7's spectral half is closed.** 0.02033 is the 5th assembled mode on
  the run-31 record, so the D-35b eigsh $k=4$ BY-VALUE criterion was unmeetable
  by construction. The solver half stays open.

## What stays open

- G-D3: the D-36b control failure leaves the operator/preconditioner question
  open; the run-37 lever is the preconditioner restoration.
- G-E5: the placement count is done on the float-cast route; the remaining
  work is the gap-closure condition, gated on full-precision-midpoint (or
  exact rational) evaluation.
- D-34a: no lane frozen; the mechanism question ("what separates the seeds,
  since the tail does not") stays open.

## Record hygiene (for future runs)

- One harness-written result file escaped the freeze-fields requirement
  (`hess_ctrl36b/d26c_tol7_result.json`, record correction 39). Run-37
  staging must write the four fields at first run into every harness-written
  file, and checkers must assert them.
- The tool log's "complete" header overclaimed in two places (missing staging
  rows; a grep exit conflated with a script run). Corrected by dated
  appendix at merge (v-rec36 R2); the 3rd overlap run's process exit code
  remains unrecoverable and is recorded as FAILED (incomplete artifact),
  not as an asserted exit code.
