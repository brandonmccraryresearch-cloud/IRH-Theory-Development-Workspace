# Manuscript notes — IRH run 40 (2026-12-09)

**Verdicts:** D-40 MET, C/F3/I1; D-40b MET, C/F3/I1. **Recount:**
90/45/27/14/4 UNCHANGED (twenty-seventh straight run unmoved). G-D3 stays
open in the ledger; G-E5 stays open in the ledger (its gap-closure
condition was met as frozen by the run-37 E-37 MET — the ledger update is
a separate parent action). No manuscript text changes in this run; the
notes below record what the run establishes for the manuscript record.

## What run 40 establishes

- **The floor moves at $c_{pre} = 0.8$ as well as 0.6 (D-40 MET).** At
  $c_{pre} = 0.8$, seed fixed 14041, $r_1$ = 7.348143737470059e-11
  ($r_1/F$ = 0.0003, far below the 1.1e-07 band). Both singles CONVERGED
  at maxiter 1200 (TRUE iters $j=0$ 88 / $j=1$ 66) where run-37's $j=1$
  at $c_{pre} = 1.0$ maxiter-exited at 1200 without converging. The
  run-37 "floor" was a non-converged residual in both singles; at 0.8
  both converge past it. The lever is $c_{pre}$ alone (seed fixed), a
  clean single-lever change, unlike the seed lanes' three-stream
  confound. The D-37 KILL does not generalize to $c_{pre} = 0.8$ either.
  **Turn-on localization, not a monotone effect (correction 58a):** the
  move is present at 0.8 and 0.6, and the turn-on sits between 0.8 and
  1.0 — a step at 0.9 would give identical frozen readings, so no
  monotone-effect claim is made. The next attack is the $c_{pre} = 0.9$
  cell + an in-run $j=1$ convergence flag vs the mechanism table.
- **The floor moves on 3 of 3 fresh seeds (D-40b MET).** On fresh seed
  14071, $r_1$ = 7.296679413814828e-11 ($r_1/F$ = 0.0003), and $j=1$
  CONVERGED in 65 iterations where run-37's maxiter-exited at 1200 —
  the same convergence mechanism as run 38b (TRUE iters 70 there) and
  run 39b (TRUE iters 64). The D-31c/D-37 KILLs are seed-conditional:
  the floor is a property of the seed/start, not of the solve.
  **Attribution caveat that must travel with this result (PS-R38-5):**
  the seed change moves three streams (block $X_0$, $j=0$ 14171, $j=1$
  14172) — a moved $r_1$ confounds the $j=1$ start with block-$Y$
  effects. The next attack is the stall mechanism on the KILL seeds, or
  the $c_{pre}$ curve at 0.9. The mechanism table's sixth point (MET +
  converged) is consistent 6/6, with no grade attached.
- **The floor is a convergence phenomenon, not a stall — on both levers
  tried.** In both lanes the control at maxiter 400 already reads a
  mode-4 residual below the MET band (7.348e-11 / 7.297e-11), and the
  target at maxiter 1200 reads the identical value to full precision
  (both singles converged, best_iter None). The METs are confirmed
  readings, not extrapolations. What would settle the mechanism is the
  trajectory shape: whether the $j=1$ residual descends smoothly past
  $F$ or drops in a single step. Note the D-40 block itself
  MAXITER-EXITED at 159 TRUE iters (unlike the run-39 blocks, which
  converged at 163/164) — filed behaviour, correctly denominated from
  the exit message rather than the sliced history length; the gate
  prices the block at the 400 cap, so no gate impact.

## What stays open

- G-D3: the plateau persists as a phenomenon, but its reading has
  changed three times in three runs — first the floor moved with the
  seed (run 38b), then with $c_{pre}$ at fixed seed (run 39), now the
  turn-on is localized between 0.8 and 1.0 (run 40). The next attack is
  the $c_{pre}$-dependence curve at 0.9 and the trajectory-shape
  mechanism. The D-34a separating statistic is $r_1$ itself on a fresh
  seed — now partially answered (the floor moves); the mechanism
  question ("what separates the seeds, since the tail does not") stays
  open in its general form.
- G-E5: the gap-closure condition is met as frozen (run 37); the ledger
  update (inventory edit + recount) is a separate parent action.

## Record hygiene (for future runs)

- **True-iters discipline held with no sidecar (v-rec40 11h).** Both
  deciders derive TRUE iters via `true_iters()` with per-call
  attribution, asserted by both checkers; the D-40 block's 159 TRUE
  iters are correctly denominated from the exit message, not the sliced
  `len(hist)` of 160. The run-41 decider must carry that fix forward,
  not re-derive it.
- **In-lane checker stdout was captured this run — but the first-run
  checker logs/results were NOT preserved (v-rec40 11f / T6).**
  `d40b_chk.log` / `d40c_chk.log` exist in the lane dirs and are from
  the FINAL checker runs, but the first-run checker logs/results were
  overwritten in place by the re-run checkers and survive only as
  stdout in the tool-log rows (58/58 PASS, 03:07:48 / 03:30:53 UTC).
  The run-41 builder must preserve a first run's checker log/result
  under a distinct filename before any re-run overwrites it — the same
  rule as failed launch logs (v-rec39 T2).
- **A restart can fall during the close phase and go unnoticed
  (correction 60).** The run-40 close record falsely claimed "no restart
  fell in run 40" because boot identity was checked at launch but never
  re-checked at close; a restart fell at ~04:23:27 UTC in the close
  phase (new boot `bcef003f…`). No lane verdict was affected — all eight
  lane invocations ran in the run boot `bce79e95…` and ended by
  04:22:53 — but the record had to be corrected at merge. Run 41: check
  `boot_id` + uptime AT CLOSE, not just at launch; restore
  `/usr/local/bin/` symlinks after any restart before launching, and
  verify each restored symlink executes via its `/usr/local/bin` path
  (`/usr/local/bin/7z` is broken via the symlink — the conda path works,
  7-Zip 26.06).
- **Lane drivers must be launched with the explicit conda Python path
  (correction 59 / R40-F-1077).** Bare `python3` resolved to system
  Python 3.12.3 in this boot while the solves run under conda 3.11.16;
  the first packet fill caught it (`check_record.py` rc=1), but only
  after a full first run. Verify the driver binary at launch, not at
  packet fill.
- **Never normalize mtimes on frozen files (correction 58b).** The
  run-40 reframe ran `touch -d` on the agenda and EXP-4001 to their
  stamp minutes (zero nanoseconds) — disclosed, content freeze survives
  via sha256, but the file-evidenced freeze-stamp claim is broken for
  those files and the original landing mtime is unrecoverable. If it
  happens, disclose it in a dated correction note (do not re-touch).
