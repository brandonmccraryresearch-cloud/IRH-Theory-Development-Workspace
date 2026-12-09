# Manuscript notes — IRH run 39 (2026-12-09)

**Verdicts:** D-39 MET, C/F3/I1; D-39b MET, C/F3/I1. **Recount:**
90/45/27/14/4 UNCHANGED (twenty-sixth straight run unmoved). G-D3 stays
open in the ledger; G-E5 stays open in the ledger (its gap-closure
condition was met as frozen by the run-37 E-37 MET — the ledger update is
a separate parent action). No manuscript text changes in this run; the
notes below record what the run establishes for the manuscript record.

## What run 39 establishes

- **$c_{pre}$ is load-bearing (D-39 MET).** At $c_{pre} = 0.6$, seed fixed
  14041, $r_1$ = 7.609227444221043e-11 ($r_1/F$ = 0.0003, far below the
  1.1e-07 band). Both singles CONVERGED at maxiter 1200 (TRUE iters
  $j=0$ 95 / $j=1$ 79) where run-37's $j=1$ at $c_{pre} = 1.0$
  maxiter-exited at 1200 without converging — and the $j=0$ single also
  converges, where run-38b's fresh-seed $j=0$ maxiter-exited at 400. The
  run-37 "floor" was a non-converged residual in both singles; at 0.6
  both converge past it. The lever is $c_{pre}$ alone (seed fixed), a
  clean single-lever change, unlike the seed lanes' three-stream
  confound. The D-37 KILL does not generalize to $c_{pre} = 0.6$. The
  next attack is the $c_{pre}$-dependence curve — a $c_{pre} = 0.8$ cell
  (monotone move vs threshold effect) — and whether the moved floor is a
  convergence or a stall.
- **The floor moves on 2 of 2 fresh seeds (D-39b MET).** On fresh seed
  14061, $r_1$ = 8.399980186849093e-11 ($r_1/F$ = 0.0004), and $j=1$
  CONVERGED in 64 iterations where run-37's maxiter-exited at 1200 —
  the same convergence mechanism as run 38b (TRUE iters 70 there). The
  D-31c/D-37 KILLs are seed-conditional: the floor is a property of the
  seed/start, not of the solve. **Attribution caveat that must travel
  with this result (PS-R38-5):** the seed change moves three streams
  (block $X_0$, $j=0$ 14161, $j=1$ 14162) — a moved $r_1$ confounds the
  $j=1$ start with block-$Y$ effects. The next attack is the
  trajectory-shape mechanism, or a third fresh seed.
- **The floor is a convergence phenomenon, not a stall — on both levers
  tried.** In both lanes the control at maxiter 400 already reads a
  mode-4 residual below the MET band (7.609e-11 / 8.400e-11), and the
  target at maxiter 1200 reads the identical value to full precision
  (both singles converged, best_iter None). The METs are confirmed
  readings, not extrapolations. What would settle the mechanism is the
  trajectory shape: whether the $j=1$ residual descends smoothly past
  $F$ or drops in a single step.

## What stays open

- G-D3: the plateau persists as a phenomenon, but its reading has
  changed twice in two runs — first the floor moved with the seed
  (run 38b), now with $c_{pre}$ at fixed seed (run 39). The next attack
  is the $c_{pre}$-dependence curve at 0.8 and the trajectory-shape
  mechanism. The D-34a separating statistic is $r_1$ itself on a fresh
  seed — now partially answered (the floor moves); the mechanism
  question ("what separates the seeds, since the tail does not") stays
  open in its general form.
- G-E5: the gap-closure condition is met as frozen (run 37); the ledger
  update (inventory edit + recount) is a separate parent action.

## Record hygiene (for future runs)

- **True-iters discipline held with no sidecar (v-rec39 11h).** Both
  deciders derive TRUE iters via `true_iters()` with per-call
  attribution, asserted by both checkers; drivers frozen at checker
  pass with no mtime postdating it. The run-37/38 sidecar defect does
  not recur — the deciders filed TRUE iters correctly at first run.
  The run-40 decider must carry that fix forward, not re-derive it.
- **In-lane checker stdout was captured this run (v-rec39 11f).**
  `d39b_chk.log` / `d39c_chk.log` exist in the lane dirs and are from
  the FINAL checker runs — the v-rec38 R4 false citation does not
  recur. The run-40 builder must capture in-lane checker stdout the
  same way or drop the citation.
- **Failed-exec accounting must happen as the run executes (R1).**
  Two nonzero coordinator exec exits (one exitCode 1, one exitCode 2)
  are identifiable from no filed record — the runtime record names only
  exit codes and event ids, never commands, so an item not logged when
  it occurs is unrecoverable afterwards. The run-40 coordinator must
  enumerate every runtime failed item by session id in the tool log as
  the run executes.
- **A failed launch's log must be preserved before relaunch (T2).**
  The D-39 control launch-1 assert traceback survives only as prose —
  `d39b_ctrl.log` was overwritten by the relaunch under the same
  filename. Run 40: preserve a failed launch's log under a distinct
  filename first.
- **Block iteration counts must state TRUE iters (R3, correction 57).**
  The D-39b block was called "127 iters" in the adjudication and the
  close report; 127 is `len(hist)`, TRUE is 125. State TRUE iters with
  the `len(hist)` figure alongside where both appear.
