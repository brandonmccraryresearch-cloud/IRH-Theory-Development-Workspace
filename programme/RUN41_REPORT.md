# RUN 41 REPORT — IRH programme, gap G-D3

**Coordinator:** resuming coordinator (session ac683fbf), after the first coordinator died at 12:15Z on a model error. **Lanes closed:** 2026-12-09 14:39:56 UTC (CHAIN DONE). **Baseline:** IRH main `ca93dec`.

## Verdicts

| Lane | Claim | Cell | $r_1$ | $r_1/F$ | $j=1$ | Verdict | Grade |
|---|---|---|---|---|---|---|---|
| D-41 (EXP-4101) | D-4101a | $(Mop, 0.9)$, seed 14041, fresh block, maxiter 1200 | 7.902384787096417e-11 | 0.000359 | converged, TRUE 64 | **MET** | C/F3/I1 |
| D-41b (EXP-4102) | D-4102a | $(Mop, 1.0)$, seed 14041, fresh block, maxiter 1600 | 7.648623168689291e-11 | 0.000348 | converged, TRUE 62 (< 1200 → block origin) | **MET** | C/F3/I1 |

$F = 2.199920\times10^{-7}$; MET band $r_1<1.1\times10^{-7}$; KILL band $[1.98, 2.42]\times10^{-7}$. Checker 58/58 PASS twice per lane (conda 3.11.16 / NumPy 2.4.6 and system Python 3.12.3 / NumPy 1.26.4). Negative controls ($F'=r_1$) flip MET → KILL on both. `check_record.py` rc=0 on both packets; tamper controls rc=1 on both. Gate readings frozen before target results (12:33:30 < 12:50:10; 14:20:08 < 14:39:54).

**Meaning (R41-1, R41-2, R41-4):** fresh si-0 blocks are now 7/7 MET across $c_{pre}\in\{0.6,0.8,0.9,1.0\}$; the stale resumed run-31-era block is 3/3 at $F$. In the very cell where D-37 KILLed with the stale block, the fresh block is MET. No $c_{pre}$ turn-on and no maxiter effect is claimed. $F$ is NOT shown to be a harness artifact: the reverse swap (stale block at $c_{pre}=0.8$) is untested and is the run-42 lead.

## Recount

90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap — UNCHANGED (twenty-eighth straight run). `coord/recount41.log`, body identical to run 40's. G-D3 and G-E5 stay open; ledger updates are parent actions.

## Interruptions (all NOTDONE, none a result)

| When (UTC) | Event | Step killed | Preserved in |
|---|---|---|---|
| ~09:55:20 | machine restart (boot 576adce5 → c4322108) | D-41 target launch 1 (its control had PASSED) | `coord/restart1_576adce5/` |
| ~10:15:40 | EDQUOT (checkpoint truncated at 144,138,240 B) | D-41 control launch 2 | `coord/edquot2_c4322108/` |
| 11:48:36 → 12:15Z | coordinator hold, then coordinator death (model error) | none running | — |
| before ~12:15 | machine restart (→ boot 67b860cd) | none running | stale leftovers → `coord/stale_pre_relaunch3/` |
| ~13:58 | machine restart (67b860cd → 50481963) | D-41b target launch 1 (its control had PASSED) | `coord/restart3_67b860cd/` (19 files, incl. the control's `.done`) |

Filed executions: D-41 control + target + checker in boot `67b860cd-bec2-4241-9575-37f0b70c4d3e` (12:16:57–12:50:12); D-41b control + target + checker in boot `50481963-7b54-43a9-b0d6-08311394efa9` (14:00:14–14:39:56).

## Record corrections filed (65–70) — `coord/RECORD_CORRECTIONS_65plus.md`

65 restart/EDQUOT/relaunch history; 66 coordinator death; 67 event 274788 (read-only diagnostic, exitCode 2, no file written, rc-2 source UNVERIFIED); 68 the tool log's "correction 60" re-filed as 68 (numbering collision); 69 stale leftovers moved, not deleted; 70 cross-boot non-reproducibility of the D-41b control (cause UNVERIFIED).

## Pattern-seeker

11 propositions, all **register** (0 park, 0 kill), each confirmed against the outcomes in `adj/ADJUDICATION.md`. PS-R41-1's prediction held 2/2. Leads to run 42: PS-R41-11 reverse swap, PS-R41-5 one-matvec split; PS-R41-4 re-freeze queued.

## Lessons

R40-F-1080 … R40-F-1086 and R40-S-602 filed in `agy-config/LESSONS.md`; next run starts at R40-F-1087 / R40-S-603.

## Independent verification and merge

v-rec41 (independent verifier agent): **CONDITIONAL GO** — both verdicts stand; required fixes R1–R4 (wording/claim-scope only) applied before merge; advisories A1–A5 recorded in the adjudication (A1: tighten `check_record.py` to hash control-row manifests — carried to run 42). Report `swarm/run41/v-rec41/VREC41_REPORT.md` (sha256 `6737f912…9dfa`).

## Open

- G-D3 (open): decisive next test is the reverse swap D-42 (run-42 agenda).
- G-E5 (open in the ledger): ledger update is a parent action.
- Cross-boot determinism (correction 70): cause unverified; run 42 records CPU/BLAS per invocation.
- PS-R41-10 ledger language fixes: parent action.
- Queued loosening questions (Brandon's word): unchanged list, plus PS-R41-4 if its re-freeze widens the window.
