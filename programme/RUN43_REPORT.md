# Run 43 report: IRH programme, gap G-D3

- **Coordinator:** closing subagent ff9e7d58 (pre-launch work and freeze by the previous coordinator).
- **Baseline:** IRH main `4ea92f9`.
- **Chain:** launched 2026-12-09 16:27:07 UTC (boot `fbbece77`); D-43 lanes CHAIN DONE 19:46:24 UTC (resume, boot `cde44835`); D-43b CHAIN43B DONE 20:08:45 UTC (boot `cde44835`).
- **Methodology:** UM-1 v3.1 / HLRE v5.1, single local operator, capped at C/F3/I1. Rulings in `adj/ADJUDICATION.md`.

## Verdicts

| Lane | Claim | What it tested | Result | Frozen verdict | Grade |
|---|---|---|---|---|---|
| D-43c (EXP-4303) | D-4303a | Haswell vs SkylakeX OpenBLAS kernel class, same boot, 30-step prefix | all shas differ; max $|\Delta\lambda|=6.31\times10^{-16}$ | **MET** (R1) | C/F3/I1 |
| D-43 c10 (EXP-4301) | D-4301a | stale block, $c_{pre}=1.0$, projected preconditioner $P_YMP_Y$ | $r_1=9.609961\times10^{-8}=n_{in}$; $n_{out}=6.10\times10^{-12}$; TRUE 1200 | **MET** (R1) | C/F3/I1 |
| D-43 c08 (EXP-4301) | D-4301a | same at $c_{pre}=0.8$ (only because c10 MET) | $r_1=9.609961\times10^{-8}$; $n_{out}=1.81\times10^{-11}$ | **MET** (R1) | C/F3/I1 |
| D-43b c10 (EXP-4302) | D-4302a | si-0 block re-converged, $P_YMP_Y$, $c_{pre}=1.0$ | repair $1.09\times10^{-6}\to7.4\times10^{-11}$; $r_1=7.67\times10^{-11}$, converged 91/62 | **MET** (R1) | C/F3/I1 |
| D-43b c08 (EXP-4302) | D-4302a | same at $c_{pre}=0.8$ (only because D-43 c08 MET) | repair $\to6.4\times10^{-11}$; $r_1=7.20\times10^{-11}$, converged 93/66 | **MET** (R1) | C/F3/I1 |

$F_{c10}=2.1999928\times10^{-7}$, $F_{c08}=3.6534790\times10^{-7}$.

**Controls, checkers, packets.** Every control PASS in its target's boot; every price gate frozen before its target; wiring counters non-zero in every projected run; stale source sha unchanged after every solve. Checkers (`chk43.py`, `d43c_chk.py`) PASS under system 3.12.3 / NumPy 1.26.4 and conda 3.11.16 / NumPy 2.4.6 at the frozen bars ($10^{-12}$ absolute; D-43c exact sha + $10^{-15}$); every negative control flips to R2-KILL under both. `check_record.py` rc 0 on all five packets under both Pythons; manifest-only tamper rc 1 on all five.

**What the five METs establish (mechanism, C/F3/I1 per measured statement; not a gap grade).** The run-42 stale floor is fully harness-side. With the preconditioner projected, the residual is pure in-span leakage ($r_1=n_{in}$ to $2\times10^{-16}$ relative) and $c_{pre}$-independent ($r_1(0.8)/r_1(1.0)=1+1.5\times10^{-8}$; the run-42 factor 1.781 vanishes). With the stale si-0 block re-converged, the residual falls to the fresh-block level ($7.7\times10^{-11}$, $7.2\times10^{-11}$; runs 41/42 fresh: $7.65$, $7.35\times10^{-11}$). So the floor is harness-side and not a property of $H$: the stale-block leakage plus an excess removed by projecting the preconditioner. D-43b changed repair and projection together, so the repair alone is not shown; the $o=G(c_{pre})L$ form stays grade D (untested). G-D3's provenance caveat is discharged at C/F3/I1 locally. G-D3 stays OPEN.

## Recount

90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap. UNCHANGED for the thirtieth straight run (`coord/recount43.log`, frozen script sha `17ff88cd…d6d7`, body identical to `recount42.log`). G-D3 OPEN.

## Process items

- Two runtime restarts (boots fbbece77 → 1ab9e37b → cde44835) killed two D-43 c08 attempts: NOTDONE, quarantined under `coord/restart_<boot>/` (never deleted, never read for values), re-run with a fresh control (corrections 83, 84).
- Disk: run 43 is 5.1 GB, above the frozen ~2.5 GB plus four approved pairs, because quarantined attempts are retained (~1.1 GB). 67 GB free. Deletion of quarantine is Brandon's call.
- D-43b driver files staged after the freeze, before any result (correction 80); early G-repair gate in the D-43b control is a tightening (correction 81).
- Run-41 packets repaired additively (correction 79): 6 archived outputs copied in, shas equal to their manifest lines; both now pass the run-43 checker.
- Tightening adopted per EXP-4303 MET: pin `OPENBLAS_CORETYPE` for cross-boot comparisons (LOCAL_COMPUTE_RULES.md addendum 2026-12-09; its sha changes).

## Pattern-seeker

10 propositions, all dispositioned (`adj/ADJUDICATION.md`): register 1, 2, 3, 4 (lean refuted), 6, 9, 10; kill 5 (magnitude: $6.3\times10^{-16}$ below the predicted $[10^{-15},10^{-11}]$); park 7 (one-matvec test, superseded but kept as a cross-check) and 8 (linear-response law untested: D-43b ran projected under the frozen rule).

## Record corrections 78–84

`coord/RECORD_CORRECTIONS_78plus.md`: 78 agenda leakage notation; 79 run-41 packets missing 3 outputs each (repaired); 80 D-43b staged post-freeze; 81 D-43b control repair gate; 82 D-43c difference below PS range; 83, 84 restarts; 85 ruling text price-gate figure; 86 D-43b gate-reading wording; 87 checkers staged post-freeze; 88 v-rec43 carried findings; 89 AM-R42-C72 accepted (interim D-4202a rule lapses).

## Lessons

R40-F-1092 (restarts outpace a two-step cell; resume scripts read the dead boot from the marker), R40-F-1093 (kernel class flips bits not eigenvalues; pin coretype), R40-F-1094 (packet builders must archive every manifest line), R40-S-605 (remove one component per lane). Next: R40-F-1095 / R40-S-606.

## Needs Brandon

- AM-R42-C72 (run-42 correction 72, post-result D-42b checker-bar change): **ACCEPTED by Brandon 2026-12-09 14:19 CST** (recorded in `AMENDMENTS_PENDING_BRANDON.md`). The interim v1-FAIL rule for D-4202a's checker has lapsed and is not carried forward; checker v2 (fresh-pair bar $10^{-3}$ relative) stands. D-4202a's verdict is unchanged: NOTDONE (mixed split). Run 43 made no bar change. Nothing else from this run needs Brandon except the quarantine deletion below.
- Whether to delete the ~1.1 GB of quarantined restart attempts.

## Open

- G-D3 OPEN (selection/nucleation items untouched by run 43).
- PS-R43-8's linear-response law $o=G(c_{pre})L$ is untested; needs an unprojected-$M$ run on a re-converged block with $L_b>10^{-10}$.
- Run 41's cross-boot TRUE-iteration differences: kernel class explains the bits but, at $6\times10^{-16}$, not obviously the iteration counts.

## Independent verification and merge

v-rec43 (`v-rec43/VREC43_REPORT.md`): **CONDITIONAL GO**. It re-derived every partition, recomputed the four D-43/D-43b splits with its own operator under both Pythons (max diff $7.3\times10^{-14}$ against the $10^{-12}$ bar), re-read D-43c, checked boots, wiring, quarantine isolation, 14/14 `check_record.py` runs and its own three tampers (rc 1 each), and the recount. Required fixes R1–R5 (ruling price-gate figure; D-43b gate wording; mechanism wording and grade label; correction-80 times; checker staging disclosure) were applied before the commit as corrections 80 (amended), 85, 86, 87 and the reworded mechanism finding; no verdict, grade or number changed. Non-blocking findings carried as correction 88.

## Close

Run 43 closed 2026-12-09 after CHAIN43B DONE (20:08:45 UTC, boot cde44835) and v-rec43's CONDITIONAL GO with R1–R5 applied. Five verdicts, all MET at C/F3/I1; recount 90/45/27/14/4 unchanged; G-D3 OPEN. Record files merged to IRH main on branch `run43/record-end` (`--no-ff`). Run-44 agenda: `research/innovation-sprint-2026-12-02/RUN44_AGENDA_REFRAMED.md`.
