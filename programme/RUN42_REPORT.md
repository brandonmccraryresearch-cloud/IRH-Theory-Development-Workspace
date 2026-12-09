# Run 42 report: IRH programme, gap G-D3

- **Coordinator:** subagent e8656553, launched 14:51Z on 2026-12-09.
- **Baseline:** IRH main `6540ca5`.
- **Lanes closed:** 2026-12-09 15:59:34 UTC, CHAIN DONE, in boot `50481963-7b54-43a9-b0d6-08311394efa9`.
- **Methodology:** UM-1 v3.1 / HLRE v5.1, single operator, capped at C/F3/I1. Full rulings are in `adj/ADJUDICATION.md`.

## Verdicts

| Lane | Claim | What it tested | Result | Frozen verdict | Grade |
|---|---|---|---|---|---|
| D-42 (EXP-4201, sha `8023c078…77bd`) | D-4201a | stale run-31-era block at $c_{pre}=0.8$; the reverse swap completing the four-way table | $r_1=3.6534789638996684\times10^{-7}=1.661F$; $j=1$ maxiter-exit, TRUE 1200 | **NOTDONE**, above the KILL band | none |
| D-42b (EXP-4202, sha `4a7d874c…5e9934`) | D-4202a | one-step in-span/out-of-span split of the stale and fresh residuals | stale in-span 0.4368, $f_{out}=0.89955$ (KILL needs ≥ 0.9); fresh resid $7.65\times10^{-11}$ | **NOTDONE**, mixed split | none |

$F=2.199920\times10^{-7}$. MET band: $r_1<1.1\times10^{-7}$. KILL band: $[1.98,2.42]\times10^{-7}$.

**Controls, checkers and packets:**
- Both controls PASS.
- The D-42 gate was frozen before the target result (15:15:58 < 15:59:34), in the same boot, and the stale source sha was unchanged.
- Checkers PASS under conda 3.11.16 / NumPy 2.4.6 and under system 3.12.3 / NumPy 1.26.4. The D-42b checker needed v2: see correction 72, which is FLAGGED.
- Negative controls flip as staged: D-42 NOTDONE → MET; D-42b NOTDONE → KILL.
- `check_record.py`, tightened this run, gives rc=0 on both packets under both Pythons.
- Manifest-only tamper controls give rc=1 on both.
- The input-digest tamper is caught by the new checker and missed by the old one.

**What the two NOTDONEs establish.** These are measured findings, not grades.
- $F$ is not pure leakage. On the stale pair the residual splits exactly, $F^2=(\lambda_4\|Y^Tx\|)^2+\|P_Yr\|^2$. The leakage $9.61\times10^{-8}$ is about 19% of $\|r\|^2$.
- Lowering $c_{pre}$ from 1.0 to 0.8 leaves the leakage invariant (to $10^{-10}$ relative) and multiplies the excess by 1.781. The on-shell preconditioner amplification $1/(c_{pre}-0.5475)$ predicts 1.79.
- So provenance decides whether a floor exists, and $c_{pre}$ sets its size on stale provenance only.

Four-way table:

| | $c_{pre}=1.0$ | $c_{pre}=0.8$ |
|---|---|---|
| fresh block | MET $7.65\times10^{-11}$ | MET $7.35\times10^{-11}$ |
| stale block | $F$ (×3) | $3.65\times10^{-7}$ |

$\lambda_4$ is unchanged to $5\times10^{-17}$. Whether the floor is harmless for G-D3's closure statement is not yet shown; that is run 43's lead (PS-R42-10, projected preconditioner).

## Recount

90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap. UNCHANGED for the twenty-ninth straight run (`coord/recount42.log`, frozen script sha `17ff88cd…`). G-D3 stays OPEN.

## Process items (task step 2)

1. **CPU/BLAS per invocation:** `coord/sysrec.py`, rows in `coord/sysrec.jsonl`. It records CPU model, flags sha, NumPy/Python, BLAS config, the threadpool (OpenBLAS core) and env. At close it also gained `numpy.show_runtime()` SIMD and an `OPENBLAS_VERBOSE=2` core probe (PS-R42-9). It caught a host change across the restart: EPYC 9D64 → 9D25 (correction 75).
2. **Dead-boot done-marker guard** in `coord/run_lanes42.sh`:
   - a `.done` carries its boot_id;
   - a marker from another boot, or missing, quarantines outputs to `coord/restart_<boot>/` and re-runs the step;
   - the decider exits 4 if the control's boot differs.
   - Tested in `coord/guardtest/` with a fake dead-boot marker: it quarantined and re-ran, then skipped on a same-boot re-run.
3. **`check_record.py` tightened** (`custom-skills/um-1/scripts/`; backup `check_record.py.pre-run42.bak`, sha `62556264…ea8a`):
   - every provenance row, controls and checkers included, has its input and output manifests archive-hashed;
   - every reachable manifest line must hash to its digest.
   - Self-test OK on both Pythons; run-41 packets still pass.

## Pattern-seeker

10 propositions, filed in `ps/PROPOSITIONS.md`: **10 register / 0 park / 0 kill**, each with a reason in the adjudication.
- PS-R42-1 and -2 matched the outcomes; PS-R42-5 matched in direction and region, its stated range missed by 1.5% through an arithmetic slip (v-rec42 R1). Caveat: 1, 2 and 4 are not provably blind (correction 77).
- PS-R42-3 is the live mechanism, grade D.
- PS-R42-9 and -10 become run-43 lanes.

## Record corrections 71–77

`coord/RECORD_CORRECTIONS_71plus.md`:
- **71:** the D-42 result JSON labels an above-band $r_1$ "gap"; the verdict NOTDONE stands.
- **72:** the D-42b checker v1 FAIL and v2 bar change (plus a numerically inert FFT `axes` edit). FLAGGED.
- **73:** the agenda's residual definition, corrected before the freeze.
- **74:** a restart after CHAIN DONE; no step was killed.
- **75:** the host CPU changed.
- **76:** my desk predictions were wrong on both lanes.
- **77:** pattern-seeker timing.

## Lessons

R40-F-1087 … R40-F-1091 and R40-S-603, R40-S-604, in `agy-config/LESSONS.md`. The next run starts at R40-F-1092 / R40-S-605.

## Open

- **G-D3 (open):** run 43 tests whether the stale excess is preconditioner contamination, using $P_YMP_Y$, with predicted $r_1\to9.61\times10^{-8}$. If so, the floor is leakage-bounded and the next question is whether a re-converged stale $Y$ removes it.
- **Correction 72** is a post-result checker-bar loosening and needs Brandon's review. Rejecting it leaves D-4202a NOTDONE regardless.
- **Cross-boot determinism (correction 70):** now has a candidate cause, a host change (correction 75). The bit test is run-43 D-43c.
- **Queued loosening questions:** Brandon's word, unchanged list, plus correction 72.
- **G-E5 ledger update and PS-R41-10 ledger language:** parent actions.

## Independent verification and merge

v-rec42 (independent verifier agent): **CONDITIONAL GO** — both verdicts stand; R1–R3 (wording/disclosure only) applied before merge; advisories A1–A6 in `adj/ADJUDICATION.md` §6 (A4 deleted-input blind spot in check_record → run 43). Report `swarm/run42/v-rec42/VREC42_REPORT.md` (sha256 `c3be73c7…a44a`).

## Close

Merged: branch `run42/record-end` (commit `30b9f9d`) merged --no-ff to IRH main as `d8bb438`, pushed to origin (main in sync). **Close-phase boot identity, checked 2026-12-09 16:12:41 UTC:** boot_id `fbbece77-2dcd-4a2e-9c6d-8c85db739540`, uptime 815.12 s. The filed solves ran in boot `50481963-…`; one restart fell after CHAIN DONE (correction 74) and killed no step. Checkers, packets, verification and merge ran in fbbece77. Run-43 agenda: `research/innovation-sprint-2026-12-02/RUN43_AGENDA_REFRAMED.md`.
