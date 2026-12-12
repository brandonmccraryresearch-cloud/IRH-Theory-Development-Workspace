# IRH run 47 — adjudication (coordinator, 2026-12-12)

- **Launched:** 2026-12-11 20:02Z. **Heavy windows used:** 22:00–00:00Z, 02:00–04:00Z (remainder released 02:10Z). **Coordinators:** four sessions (two watchdog-era re-dispatches, one cron-timeout death); sole coordinator at all times after each re-dispatch.
- **Recount entering:** 90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap. **Recount leaving: unchanged.** No gap closes. G-D3 OPEN. G-E5 OPEN-narrowed (C169).
- **Grades:** all I1. Nothing in this run is called proven; no $\Phi$, no barrier value, no $\varepsilon_r$-law is stated.

## Lane verdicts

| # | Lane | Verdict | Grade | Basis |
|---|---|---|---|---|
| 0 | FORK BRIEF (desk) | DONE — brief delivered, no decision made | desk | `coord/FORK_BRIEF.md` (sha 62b7b4f8…); EXP-4700 frozen. Goes to Brandon at close; T2–T5 remain conditionally blocked on his fork/U(1) calls |
| 1 | FP46-P4 $A_2\oplus A_2$ competitor | **RUNNER-UP** | C/F3/I1 | Packet verified (check_packet conda+sys PASS, tamper FAIL as expected); two tools agree $5.6\times10^{-17}$ over 159 points; min gap vs $D_4$ $+0.000290$, never below; below fcc12 on 47-point run $|\eta|\in[0.584,0.676]$; 680.0 s CPU. Competitor set complete; T1.1 stands as stated |
| 2 | Cheap FP checks (7) | ALL DECIDED before 21:30Z gate | per-check, I1 | P1 SIGNATURE-PASS (e2 0.99635, e4 0.97330); K-O1 NEITHER (triad-load law killed, dynamical reading open); K-R1 HOLDS; K-C1 HOLDS (44/44); K-L1 HOLDS; P6 FORCED; FP4 GENERIC-S5. No run-46 reading invalidated. Disclosed defects (K-R1 run-1 DEMOTE withdrawn, step-cap exceedances, K-C1 retries, FP4 run-1 bug) recorded in STATE.md 21:13Z |
| 3 | L47-FP2 alt. carrier phases / hole seed | **NOTDONE, PARKED** | — (no band) | See below |
| 4 | L47-FP3 rung saddle (conditional) | NOT TRIGGERED | — | Trigger was FP2 = PHASE-NONE or PHASE-ONE; FP2 is NOTDONE. Stop rule 5 route review does not fire on NOTDONE |
| 5 | L47-A law bands (conditional) | NOTDONE-DEFERRED | — | No certified saddle; a law needs two certified points |
| — | L47-FP1 e2 at 8 ppp | PARK (unchanged) | — | Re-enter iff FP2 = PHASE-ONE at e2 — did not occur |
| — | L47-B barrier exponent | PARK (unchanged) | — | Blocked on open G-D3a |
| — | L47-FP5 $N=48$ axis preference | PARK (unchanged) | — | Not scheduled (ADOPTED ruling; hand-2 re-score confirms $P<0.01$) |

## L47-FP2 — why NOTDONE (coordinator decision, named decider)

- Chunk 1 (hole search e4) DONE and verified: methods (i)/(ii) $\Delta F$ 87.61641959266794 vs 87.61641959266792 (reldiff $1.6\times10^{-16}$), string full-segment check passes (imax=1 interior), $\Delta F_{hole}=87.6164 < \Delta F_{site}=88.0838$ same box. RETURNS test belongs to the decide step and was not reached.
- Chunk 2 (hole certificate e4) attempt 1 rc 0: total_negative 1 (eeee exactly 1), complete_all True, **converged_all False** — four single-o subsectors hit maxiter 400, eig0 $\approx +0.0021637$, res0 $\sim2.1\times10^{-5}$ vs the $10^{-5}$ bar. Guard PASS (CRYSTAL-D4 / UNIFORM).
- Chunk 2b (frozen retry, D-FP2-3 mechanism) 02:00:24–02:09:06Z, cert rc 0: **bit-identical** to attempt 1 on all 16 subsectors (fixed seed 4605, as predicted and recorded before the run). Same signature.
- **Ruling:** second failure → hole-e4 certificate NOTDONE (EXP-4703 §2 step 5); POINT-NOTDONE at e4 → lane NOTDONE, no PHASE band (§4); second same-signature failure → lane stops, PARKED with the signature as reopen condition (stop rule 2). No bond chunks, no e2 chunks, controls not run (recorded not-run in the packet, never as passes).
- **What this does not say:** the hole point is not a certified saddle (converged_all False) and is never called one; G-D3a ("certified off-op index-1 saddle at some centring") is not met; the droplet route is not dead (PS-R47-1's warning applies a fortiori to NOTDONE — nothing was killed, the certificate method stalled). The descriptive reading — total_negative 1, complete, guard passes, $\Delta F$ below site — is consistent with the pinning census prediction (index 1 at the hole) but certifies nothing.
- **Reopen condition:** a certificate method that converges the single-o near-zero mode (eig0 $\approx +0.00216$, res $\sim2.1\times10^{-5}$ at 400 iters; same signature as the run-46 e4 site certificate). Candidates for run 48 to price: larger maxiter with a frozen bar, a shifted/preconditioned eigensolver, or deflation of the known near-zero mode — each is a method change needing its own freeze, not a silent retry.
- **Resources:** counted CPU 4142.45/14400 s; peak RSS 402.59 MB; disk free 67.35 GB at window end. Deviations D-FP2-1 (GNU time absent), D-FP2-2 (`a46lib.py` omitted from freeze table), D-FP2-3 (retry checkpoint mechanism) — all logged, none changes a frozen number.

## Re-pricing flag (pre-mortem F3-2) — recorded, not acted on

Measured e4 pair cost 3622 s vs priced 1445 s (2.5×); chunk 1 search alone 2499.57 s vs 930 s priced. At actual rates the remaining frozen chunks (bond e4 pair, e2 pairs, controls) could not all have fit the 14400 s cap. The lane stopped on stop rule 2 before the cap bit, so no cap amendment was made and no over-cap work exists. The measured costs are the pricing basis for any run-48 re-freeze of FP2 chunks; pricing from L46-A measured times understated this lane by 2.5× and the score template should carry measured-cost uncertainty (noted for the methodologist; cf. C167).

## Loop detector (fix 15) — run-47 watch conditions

- **Failure-signature repeat: FIRED and acted on.** Chunk 2 / 2b same signature → stop rule 2 stop. The detector's purpose was served; the lane was not re-frozen.
- Artefact-hash cycle: no (new artefacts every window: done markers, cert records, packets).
- NOTDONE-carry: L47-B carried parked, not re-frozen; FP2 is new, now parked with signature.
- Re-pricing churn: one re-pricing flag recorded (above), no re-freeze.
- Coordinator stall: two coordinator deaths (cron timeout 22:54Z; session end 23:27Z); watchdog re-dispatch worked at 21:54Z but read a dead coordinator as healthy at 22:55Z because the heartbeat was 57 min old (2 h threshold) — heartbeat age alone does not prove liveness; logged to the shared board for the methodologist/watchdog owner.
- `loopcheck.py` on the historical record (191 lanes): 8/10 known loops flagged, misses ge5-p7 and gd3-barrier (documented in the ops test report). Run-47 lanes are not yet in `history.json`; adding them is a close bookkeeping item.

## Corrections

C165–C169 in `coord/RECORD_FIXES_run47.md` (stale run-46 sha file; hand-2 score corrections; best-outcome habit; coordinator estimated timestamps; G-E5 closure claim refuted). C170–C171 appended at close (deflate mechanism existed before the memwait block; FP2 measured costs 2.5× priced).

## Close pipeline status

- Packet: FP2 packet `w-fp2/packet/review_E-4703a/review.json` (sha256 `44d421cf…`, 3 rows: run + 2 controls recorded not-run; 11 evidence pointers digest-match). `check_record.py` sha `b9d8b09d…` (differs from run-46 baseline `de92cc60…`: includes AM-W54-CR2/CR3 plus AM-W56 tightenings) rc 0 under conda 3.11.16 and system 3.12.3; `--self-test` rc 0 both (21 tests); tamper rc 1 (exitCode flip, outcome flip). **Missing fields named, not invented:** translation Rayleigh quotients $R(\partial_a Q)$ (F-1122) and per-subsector boot ids (F-1114) are absent from both cert records — per EXP §5.4 no verdict is claimed, consistent with NOTDONE; the unconstrained reading is not derivable from the record.
- Verifier spot-check: **PASS on all four items** (`adj/VERIFIER_REPORT.md`, 02:13Z). FP2 packet re-checked rc 0 both Pythons, tamper rc 1, 11/11 pointers digest-match, all chunk numbers recomputed from raw records (counted CPU 4142.45/14400 confirmed by summation); P4 RUNNER-UP recomputed (worst tool diff $5.551\times10^{-17}$, min interior gap $+0.00028979$); cheap checks P1/K-O1/K-C1 recomputed and correct, frozen sha matches; decision chain verified against EXP text; no PHASE band or certified-saddle claim anywhere. Nothing withdrawn under §5.5. Caveat: F-1122/F-1114 fields must be present in any future certificate record before a PHASE claim.
- Propositions: 7/7 dispositioned (`adj/DISPOSITIONS.md`).
- **First-principles review: handed to Dragon in the main chat** (Brandon 2026-12-11 16:05 CST — never a depth-2 coordinator under the lead). Run paused until its findings return; no close, merge, or run-48 agenda finalisation before then. FP lanes from the review feed the run-48 agenda.
- Merge to IRH main + push, run-48 agenda under the full restructure (graph, team, methodologist first close): after the FP review returns.
