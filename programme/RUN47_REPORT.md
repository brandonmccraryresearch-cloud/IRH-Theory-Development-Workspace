# IRH run 47 — report

- **Launched:** 2026-12-11 20:02Z. **Closed:** 2026-12-12, after the
  first-principles close review run through the main chat (Brandon
  2026-12-11 16:05 CST).
- **Recount:** 90 total / 45 open / 27 closed / 14 closed-scoped /
  4 non-gap, **unchanged**. No gap closes. G-D3 OPEN. G-E5
  OPEN-narrowed. All grades I1; nothing is called proven; no barrier
  value, $\Phi$, or $\varepsilon_r$-law is stated.

## 1. Lanes and verdicts

| Lane | Verdict | Grade |
|---|---|---|
| Fork brief (desk) | DONE, no decision made; goes to Brandon at close | desk D/I1 |
| FP46-P4 $A_2\oplus A_2$ competitor | **RUNNER-UP**; min gap vs $D_4$ $+0.000290$, never below; below fcc12 on $|\eta|\in[0.584,0.676]$; competitor set complete inside the one-mode star universe (scope per FP review H3); T1.1 stands as stated | C/F3/I1 |
| Cheap FP checks (7) | ALL DECIDED before the 21:30Z gate: P1 SIGNATURE-PASS; K-O1 NEITHER (triad-load law killed); K-R1, K-C1, K-L1 HOLDS; P6 FORCED; FP4 GENERIC-S5 | I1 |
| L47-FP2 hole seed / carrier phases | **NOTDONE, PARKED** (below) | — |
| L47-FP3 rung, L47-A law bands | NOT TRIGGERED / NOTDONE-DEFERRED | — |
| L47-FP1, L47-B, L47-FP5 | PARK (unchanged) | — |
| G-E5 ruling | OPEN-narrowed; run-37 placement condition is not the ledger's $p=5$ closure condition | I1 |

**FP2:** hole search e4 done and verified ($\Delta F_{\mathrm{hole}}
=87.6164<\Delta F_{\mathrm{site}}=88.0838$ same box, methods agree
$1.6\times10^{-16}$). Hole certificate: total_negative 1,
complete_all True, **converged_all False** — four single-o subsectors
stall at maxiter 400, eig0 $\approx+0.0021637$, residual
$\sim2.1\times10^{-5}$ vs the $10^{-5}$ bar; frozen retry bit-identical
(fixed seed). Second same-signature failure → certificate NOTDONE,
lane stops, PARKED. The hole point is **not** a certified saddle;
G-D3a is not met; the droplet route is not dead (NOTDONE kills
nothing). Reopen condition as adjudicated, re-aimed by the FP review
(H2: desk interval/completeness lemma decides record-completion vs
new eigensolver; B-08: frozen symmetry reps are wrong at the hole).

## 2. Recount

90/45/27/14/4 entering and leaving. Subcondition delta (reported
alongside, per FP review §6): competitor set closed inside its stated
universe, triad-load law killed, G-E5 narrowed, fork brief delivered.

## 3. Checks

FP2 packet `check_record.py` rc 0 both Pythons, tamper rc 1, self-test
rc 0; missing F-1122/F-1114 fields named, not invented. Verifier
spot-check PASS on all four items (`adj/VERIFIER_REPORT.md`). No
separate v-rec47 was run; the spot-check is the run's independent
check and is not claimed as a v-rec substitute. Pattern-seeker: 7/7
propositions dispositioned (`adj/DISPOSITIONS.md`); PS-R47-1 H-class
PARK, gate lifts because FP2 closed NOTDONE, not MET.

## 4. Corrections

C165–C171 in `coord/RECORD_FIXES_run47.md` (stale run-46 sha file;
hand-2 score corrections; estimated timestamps; G-E5 closure claim
refuted; deflate mechanism; FP2 measured costs 2.5× priced: e4 pair
3622 s vs 1445 s).

## 5. First-principles close review

Through main, four round-1 agents + killer with four checker children
+ compiler; I1 throughout, C at most; no planted control, so kill
verdicts are not plant-validated. 38 items: SURVIVE 14 / KILL 19 /
NOT-RUN 5. H1 killed as hidden (already PS-R47-1; no double-count).
**H2 survives** (sign settled by existing numbers, completeness is the
open statement). **H3 survives narrowed** (competitor completeness is
one-mode-universe completeness; scope travels with P4). 13 ranked
run-48 lanes in `coord/fp/FP_REVIEW.md` §5; agenda-changing kills:
edge barrier lane struck (melted), pinning-potential lane as written
removed, FP2 reopen repriced (sector count, not convergence; VA
ARPACK route exists in record).

## 6. Disk / resources

FP2 counted CPU 4142.45/14400 s; peak RSS 402.59 MB. Heavy windows
22:00–00:00Z and 02:00–04:00Z (remainder released 02:10Z). Nothing
deleted; checkpoints stay in the swarm archive, not in git.

## 7. Needs Brandon

Fork brief §5 decisions (T1 vs T2–T5 share; reading (C) vs substrate
vs park; $U(1)$ vs non-abelian vs K-B4a first; noise value vs
$\Theta_c(\eta)$ curve vs seed-only) and the A-11 identity question:
name one quantity in the current primitive distinguishing IRH from
generic $D_4$ PFC, or concede none exists until a fork is decided.
Nothing decided by the run.

## 8. Open

G-D3 OPEN (FP2 PARKED, reopen per §1); G-E5 OPEN-narrowed; recount
90/45. Run 48 agenda frozen under the full restructure from FP review
§5 lanes; top: certificate lemma, sector group, wetting, competitor
slack, floor-cause pair.

## 9. Lessons

Shared board COORD-R47-1..4 (deflate script named; measured-cost
pricing with uncertainty; heartbeat ≠ liveness; fixed-seed retry is
a determinism check). Methodologist pass at close:
`coord/METHODOLOGIST_R47.md`.

## Close

Merged to main under Brandon's delegation; run-48 agenda frozen
(`~/workspace/swarm/run48/coord/AGENDA48.md` + `FREEZE48.md`, hand-2
checked, pre-mortem amendments adopted) and desk lanes launched;
heavy from 10:00–12:00Z (wave 58 claimed 08:00–10:00Z). Fork brief
decisions + A-11 identity question to Brandon, nothing decided.
Methodologist METH-R47 direction-checked CORRECT-WITH-NOTES; gate
budget 6 of 10.
