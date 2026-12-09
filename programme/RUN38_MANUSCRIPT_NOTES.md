# Manuscript notes — IRH run 38 (2026-12-09)

**Verdicts:** D-38 MET, C/F3/I1; D-38b MET, C/F3/I1. **Recount:**
90/45/27/14/4 UNCHANGED (twenty-fifth straight run unmoved). G-D3 stays
open in the ledger; G-E5 stays open in the ledger (its gap-closure
condition was met as frozen by the run-37 E-37 MET — the ledger update is
a separate parent action). No manuscript text changes in this run; the
notes below record what the run establishes for the manuscript record.

## What run 38 establishes

- **The count below 0.02033 is 4 — the $Y$-constraint set is complete
  (D-38 MET).** Mode 5's eigenvalue is 0.07224997847869725, $3.55\times$
  above 0.02033, with residual 3.76e-07 and Gram 1.02e-14. The assembly
  missed no fifth mode below 0.02033. The plateau's remaining explanations
  are the operator/spectrum itself — the next attack is the
  $M$-vs-$c_{\mathrm{pre}}$ separation on the (Mop, 0.6) cell.
- **The floor MOVES with the seed (D-38b MET).** On fresh seed 14051,
  $r_1$ = 7.799437826543726e-11 ($r_1/F$ = 0.0004, far below the 1.1e-07
  band), and $j=1$ CONVERGED in 70 iterations where run-37's maxiter-exited
  at 1200. The D-31c/D-37 KILLs are seed-conditional: the floor is a
  property of the seed/start, not of the solve. **Attribution caveat that
  must travel with this result (PS-R38-5):** the seed change moves three
  streams (block $X_0$, $j=0$ 14151, $j=1$ 14152) — a moved $r_1$ confounds
  the $j=1$ start with block-$Y$ effects. The next attack is the floor's
  seed-dependence curve (a second fresh seed, or the $j=1$ trajectory
  shape as a function of seed).
- **The si-0 block solve is boot-sensitive (R38-F-1072).** With identical
  code, seed, and inputs (`field_sha256` identical), the block runs 119
  iterations (exit 163) on one boot and 149 iterations (exit 148) on
  another, with first eigvals differing at the 8th significant digit
  (−7.547016e-08 vs −7.547025e-08). Bit-identity holds within a boot, not
  across boots. The filed target's block IS bit-identical to the control's,
  and the price gate survives as an upper bound (the anomalous block ran
  fewer TRUE iterations, 148 < 163).

## What stays open

- G-D3: the plateau persists on every lever tried; the next attack is the
  (Mop, 0.6) cell — the $M$-vs-$c_{\mathrm{pre}}$ separation — and the
  floor's seed-dependence curve.
- G-E5: the gap-closure condition is met as frozen (run 37); the ledger
  update (inventory edit + recount) is a separate parent action.
- D-34a: the separating statistic is $r_1$ itself on a fresh seed — now
  partially answered (the floor moves). The mechanism question ("what
  separates the seeds, since the tail does not") stays open in its general
  form.

## Record hygiene (for future runs)

- **True iters were filed as the sliced `len(hist)` in both run-37 (61)
  and run-38 (62) records** — the exact error class record correction 44
  fixed, recurring twice more. Both are now corrected by sidecar files
  (`d37b_trueiters_correction.json`, `d38b_trueiters_correction.json`),
  not edits. The decider now derives TRUE iters from the exit message
  (R38-F-1069); the run-39 decider must carry that fix.
- **In-lane checker stdout was never captured to a log file (R4).** Both
  run-38 packets cite `d38b_chk.log` / `d38c_chk.log` as "filed in the
  lane dir" — no such files exist. The run-39 builder must capture the
  in-lane checker stdout to `d38*_chk.log` or drop the citation.
- **Lane drivers must be frozen at checker pass (R3).** `d38c_ctrl.py`
  was touched at 00:05:36, after the checker final run (00:03:25), with
  no filed hash proving byte-identity with the version the checker
  passed. Any post-checker touch forces a checker re-run + note.
- **Gate-reading ordering must be asserted by the checker (R5).** The
  `d38c` gate reading (23:12:47) postdates the first killed launch
  (22:45); only the filed relaunch (23:40:55) postdates it. The checker
  must assert gate-reading mtime < target-result mtime, write-once.
- **Tool-log rows must carry exact timestamps, and failed-exec accounting
  must enumerate every runtime failed item by session id (R2).** Nine
  run-38 rows carry "x" placeholder timestamps, and 9 of the 10 runtime
  failed items are unaccounted by session id — including a `process.kill`
  on session `proc_2fae305ad53c`, which appears nowhere in the filed
  record.
