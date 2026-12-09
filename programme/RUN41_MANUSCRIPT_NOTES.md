# Manuscript notes — IRH run 41 (2026-12-09)

**Verdicts:** D-41 MET, C/F3/I1; D-41b MET, C/F3/I1. **Recount:** 90/45/27/14/4 UNCHANGED (twenty-eighth straight run unmoved). G-D3 stays open in the ledger; G-E5 stays open in the ledger (ledger updates are separate parent actions). No manuscript text changes in this run; the notes below record what the run establishes, and which earlier readings it withdraws.

## What run 41 establishes

- **Fresh si-0 block at $(Mop, 0.9)$: no floor (D-41 MET).** Seed 14041, $r_1$ = 7.902384787096417e-11 ($F$ = 2.199920e-07, $r_1/F$ = 0.000359); both singles converged ($j=0$ TRUE 86, $j=1$ TRUE 64).
- **Fresh si-0 block at $(Mop, 1.0, 14041)$: no floor (D-41b MET).** $r_1$ = 7.648623168689291e-11 ($r_1/F$ = 0.000348); $j=1$ converged in TRUE 62 iterations, well below 1200, so the 1600-iteration budget was causally idle and the move is attributed to **block origin**, not to maxiter. This is the same $(Mop, 1.0, 14041)$ cell in which D-37 KILLed with the stale, resumed run-31-era block. The D-37 KILL is block-origin-conditional.
- **Provenance is the only covariate that matches every filed outcome.** Fresh si-0 blocks: 7/7 MET (d38c, d39b, d39c, d40b, d40c, d41b, d41c) across $c_{pre}\in\{0.6, 0.8, 0.9, 1.0\}$ and several seeds. Stale resumed block (`hess_trunc32c`): 3/3 at $F$ (d30c, d31c, d37b). This is one-directional: the stale block has never run at $c_{pre}\neq1.0$. The run-42 reverse swap (stale block at $c_{pre}=0.8$) is the decisive missing cell.

## Readings withdrawn (they were in the run-38–40 notes)

- "The turn-on sits between 0.8 and 1.0" (run-40 notes, correction 58a) — **withdrawn**: the only floored 1.0 points used the stale block; the fresh 1.0 point is MET. No $c_{pre}$ turn-on is supported.
- "The run-37 floor was a non-converged residual in both singles" as a mechanism — **narrowed**: convergence below tol $10^{-10}$ implies $r_1$ inside the MET band ($<1.1\times10^{-7}$) by definition (PS-R41-8); on the 10 filed points convergence and block provenance both line up 10/10 with the verdict, so convergence alone cannot be named the mechanism. A superseded run-41 control (boot 67b860cd, no verdict weight) read a non-converged $j=1$ at 4.19e-10, inside the MET band and far from $F$ — suggestive, not proof, that convergence is a symptom.
- "Seed-dependence is the rule on fresh seeds (3 of 3)" and "KILL seeds" — **replaced** by "fresh-block runs 7/7 MET" and "stale-block runs" (PS-R41-10). No fresh-block run has floored.
- The D-41b frozen readings "MET ⇒ the D-37 stall was maxiter-conditional" / "KILL ⇒ a true stall" — **void** (corrected before launch, PS-R41-2).

## What is not established

- That $F$ is a harness artifact. The constraint-leakage estimate explains $0.437F$ only (PS-R41-5); the one-matvec split and the reverse swap are run-42 leads.
- Cross-boot reproducibility of fresh-block solves (record correction 70): the D-41b control differed between two boots; the cause is unverified. Each filed verdict pairs a control and target from one boot.

## Grades

Both lanes C/F3/I1 (single operator; F2 unreachable). Nothing in this run is kernel-checked or independently re-derived by a second operator.
