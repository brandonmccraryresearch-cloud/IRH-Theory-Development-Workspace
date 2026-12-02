# IRH Gap Inventory — 2026-11-12

**Date:** 2026-11-12
**Baseline for:** the joint Muse + Academia Co-scientist programme to close all gaps in IRH
**Manuscript under audit:** IRH v93.1 (McCrary), source rebuild
`IRH_v93_1_source_rebuilt.txt` (34 pp., 1,638 lines)
**Companion document:** `CONSOLIDATED_SUMMARY_2026-11-12.md` (per-task
verdicts with HLRE v5.1 grades; cited here as "Summary §n")
**Sources:** the 15 task reports, `SUMMARY_AND_REPLICATION_GUIDE.md`
(§8 cross-cutting, §9 register, §12 open questions), `HARK_REPLICATION_AUDIT_REVIEW.md`,
`~/workspace/research/IRH-Theory-Development-Workspace/OPEN_PROBLEMS.md`
(repo open-problems register, Part IX), and the torus-node comparison
§7.3 (`~/workspace/research/irh/torus-node-comparison/TORUS_NODE_VS_IRH_COMPARISON.md`).
Nothing in this inventory is filed, committed, or written into the
manuscript. No simulations were run and no GCP spend was incurred to write it.

## 0. What "closed" means

A gap is **closed** when it has a **graded verdict** — verified /
corrected / refuted / ABSTAIN with the reason nailed down — **not** when
the manuscript is vindicated. Several gaps close by showing the manuscript
claim is wrong: the closure is the verdict, and the manuscript text that
needs changing is then a separate, Brandon-owned item (filing an erratum
or a correction is not the same as closing the gap). Conversely, a gap
stays **open** while its verdict is missing, even if the manuscript's
claim happens to be right — an unverified true claim is still an open gap.

**Owners.** Each entry names who owns the next step:

- **Co-scientist task** — a task for Academia Co-scientist (new, running,
  or candidate). New tasks need Brandon's launch decision where stated;
  running tasks need no action until they land, when they are audited
  locally.
- **Local Muse verification** — work Muse does locally (reading, small
  exact checks in the conda env, fetching a public file). No GCP spend
  without a named cap; no heavy simulation without costing first.
- **Brandon's call** — only Brandon can decide it (a manuscript wording,
  a canonical value, a decision between mutually exclusive readings, a
  script fix that changes delivered artifacts, an author-contact or
  launch decision). These are **not closable by the programme alone** and
  are never presented as if they were.
- **Literature / external** — the next step is a literature retrieval or
  an external result, not a computation.

**Grades.** Status/grade per entry is the grade of the *verdict about the
gap* (usually from the task that examined it), not a grade of the gap's
underlying physics. Caps: Track E **C** at I1; Track F **F2** two-route /
**F3** single-route. ABSTAIN and INCOMPLETE-EVIDENCE carry no grade.

**Counts (recounted by script at the run-16 end-of-run record commit, 2026-12-02, branch `run16/record-end`; same frozen `recount.py`, sha256 `17ff88cd6849…`, and rule as EXP-1200 R-INV item 6).** 90 entries in total, unchanged from the run-15 end-of-run count below (no entry filed or removed in run 16; the run-16 CLOSED_SCOPED finding — label-level F2 for "selects $D_4$" in G-D3 at P2, $L=5\pi$, $N=48$ — is a scoped sub-item inside G-D3, not a new gap id; the run-16 pattern-seeker propositions are grade D, steering only, and never enter the inventory as gaps). **45 open gaps**, **27 closed-as-verdict**, **14 closed-scoped**, **4 recorded non-gaps**. By group: A — 35 entries (15 open, 10 closed, 10 closed-scoped); B — 9 (4 open, 3 closed, 2 closed-scoped); C — 23 (13 open, 7 closed, 1 closed-scoped, 2 recorded non-gaps); D — 12 (10 open, 1 closed-scoped, 1 recorded non-gap); E — 11 (3 open, 7 closed, 1 record guard). The run-15 end-of-run paragraph that follows is kept as the earlier count.

**Earlier count (run-15 end) —** **Counts (recounted by script at the run-15 end-of-run record commit, 2026-11-29, branch `run15/record-end`; same frozen `recount.py`, sha256 `17ff88cd6849…`, and rule as EXP-1200 R-INV item 6).** 90 entries in total, unchanged from the run-14 end-of-run count below (no entry filed or removed in run 15; the run-15 CLOSED_SCOPED findings CS-1, CS-2 (G-A12) and the $N=48$ member-degeneracy item (G-D3) are scoped sub-items inside their entries, not new gap ids). **45 open gaps**, **27 closed-as-verdict**, **14 closed-scoped**, **4 recorded non-gaps**. By group: A — 35 entries (15 open, 10 closed, 10 closed-scoped); B — 9 (4 open, 3 closed, 2 closed-scoped); C — 23 (13 open, 7 closed, 1 closed-scoped, 2 recorded non-gaps); D — 12 (10 open, 1 closed-scoped, 1 recorded non-gap); E — 11 (3 open, 7 closed, 1 record guard). The run-14 end-of-run paragraph that follows is kept as the earlier count.

**Earlier count (run-14 end) —** **Counts (recounted by script at the run-14 end-of-run record commit, 2026-11-28, branch `run14/record-end`; same frozen `recount.py`, sha256 `17ff88cd6849…`, and rule as EXP-1200 R-INV item 6).** 90 entries in total: the 87 of the run-13 end-of-run count below plus G-A33, G-A34 and G-A35 (filed run 14 from the K-B4 re-scope, a-kbc). **45 open gaps**, **27 closed-as-verdict**, **14 closed-scoped**, **4 recorded non-gaps**. By group: A — 35 entries (15 open, 10 closed, 10 closed-scoped); B — 9 (4 open, 3 closed, 2 closed-scoped); C — 23 (13 open, 7 closed, 1 closed-scoped, 2 recorded non-gaps); D — 12 (10 open, 1 closed-scoped, 1 recorded non-gap); E — 11 (3 open, 7 closed, 1 record guard). The run-13 end-of-run paragraph that follows is kept as the earlier count.

**Earlier count (run-13 end) —** **Counts (recounted by script at the run-13 end-of-run record commit, 2026-11-26, branch `run13/record-end`; same frozen `recount.py`, sha256 `17ff88cd6849…`, and rule as EXP-1200 R-INV item 6).** 87 entries in total: the 86 of the EXP-1300 count below plus G-A32 (filed run 13 from G-A27 / K-A). **42 open gaps**, **27 closed-as-verdict**, **14 closed-scoped**, **4 recorded non-gaps**. By group: A — 32 entries (12 open, 10 closed, 10 closed-scoped); B — 9 (4 open, 3 closed, 2 closed-scoped); C — 23 (13 open, 7 closed, 1 closed-scoped, 2 recorded non-gaps); D — 12 (10 open, 1 closed-scoped, 1 recorded non-gap); E — 11 (3 open, 7 closed, 1 record guard). The EXP-1300 paragraph that follows is kept as the earlier count.

**Earlier count —** **Counts (recounted by script at the run-13 record commit, 2026-11-24, EXP-1300; same script and rule as EXP-1200 R-INV item 6).** 86 entries in total: the 82 of the run-12 end-of-run record commit plus G-A27–G-A30 (filed 2026-11-18; folded in by run 13 from branch `local/g-a27-a31-filing-2026-11-17` @ 6043c9c). **48 open gaps**, **24 closed-as-verdict**, **10 closed-scoped**, **4 recorded non-gaps** (a boundary, a standing rule, a gated non-item, a record guard). By group: A — 31 entries (15 open, 9 closed, 7 closed-scoped); B — 9 (6 open, 2 closed, 1 closed-scoped); C — 23 (14 open, 6 closed, 1 closed-scoped, 2 recorded non-gaps); D — 12 (10 open, 1 closed-scoped, 1 recorded non-gap); E — 11 (3 open, 7 closed, 1 record guard). Method: `recount.py` (run-12 w-p0inv) classifies each `### G-` entry by its first Status/grade line only (non-gap if it says "Not counted", "Record guard", "acknowledged boundary" or "standing rule"; closed-scoped if it starts CLOSED with "scoped" in its first 60 characters; closed if it starts CLOSED or RESOLVED, or LOCATED + "Closed as"; otherwise open). Phase-0 merged count (same script): 81 / 53 open / 19 closed / 5 closed-scoped / 4 non-gaps. Run-12 end-of-run count (same script, at 782a555): 82 / 45 / 23 / 10 / 4; after the run-13 fold-in alone: 86 / 49 / 23 / 10 / 4.
- **Reconciliation:** the earlier §0 text ("80 entries … 68 open, 8 closed-as-verdict") omitted G-A6, which closed as a mapping task in the 2026-11-12 Batch 2 audit. The same script run on 64bd065 gives 80 / 67 open / 9 closed / 4 non-gaps. The Appendix's "75 / 64 / 7" predated the filing of G-A22–G-A26 and the 2026-11-17 G-C20 resolution.
- The run-12 Phase-0 record commit applied 14 open-to-closed moves (closures applied in the run-12 Phase-0 record commit; most were made in run 11): G-A2, G-A4, G-A13, G-A15, G-B1, G-C12, G-C13, G-E8, G-E9 and G-E10 (closed-as-verdict); G-A7, G-A11, G-A12 and G-D6 (closed-scoped). It also split G-C21 into G-C21-IRH (closed-scoped) and G-C21-CDT (open). G-A22 stays open: route (c) is closed by scope decision, with the patch merged in Phase 0, and it carries no grade.
- Run-12 end-of-run record commit (adjudicated run-12 verdicts): G-A3, G-C21-CDT, G-E2 and G-E3 moved open → closed-as-verdict; G-A14, G-A19, G-A21 and G-B8 moved open → closed-scoped; G-A31 added as closed-scoped (run 11). G-A1, G-C16 and G-E5 stay open (G-A1 PENDING-BRANDON, G-C16 and G-E5 OPEN-narrowed).
- Run-13 record commit (EXP-1300; coordinator decisions D1–D6 under Brandon's 2026-11-22 full delegation): G-A27–G-A30 folded in (all open); G-A1 moved open → closed-as-verdict (D1, canonical $11.5531\%$ = 758/6561); G-A2 stays closed with its canonical value revised (D1); G-B7 stays open with its correction drafted on `run13/tex-errata` (D4; CLOSED on merge after the deepest-research gate); E-A19a (D1), E-B8a (D2) and E-A4a (D3) drafted on the same branch, unmerged; G-C13 unchanged (CLOSED by Brandon's 2026-11-22 15:19 CST decision; D5, verified only). See `RECORD_FIXES_run13.md`.
- Run-13 end-of-run record commit (branch `run13/record-end`; adjudicated run-13 rulings in `swarm/run13/adj/`, each cited with its sha256 in the entry it changes; see `RECORD_FIXES_run13.md` §run-13 end-of-run): G-A16 (a-b1 §3), G-B7 (a-b1 §3, merged on main b8a496a) and G-C19 (a-abst §4, stale ABSTAIN record corrected) moved open → closed-as-verdict; G-B6 (a-n7 §5, EXP-1304 + EXP-1313), G-A27 (a-ka §A, not reflection positive), G-A28 and G-A29 (a-kb1 §7, negative) moved open → closed-scoped; G-A32 (continuum crystal-phase reflection positivity, a-ka row 3(iii)) added as open. Open-status updates without a class change: G-A4 mechanism and G-A9, G-A10, G-A12 (S2 part), G-A30, G-C5, G-C8 (decided, then reversed), G-C11, G-D1–G-D5, G-E5 ($p=5$) and G-E10 (closed; Q5 closed). Count change: 86 / 48 / 24 / 10 / 4 → 87 / 42 / 27 / 14 / 4 (logs `swarm/run13/w-rec13e/logs/recount_before_1ea6c14.log`, `recount_after_*.log`).
- Run-14 end-of-run record commit (branch `run14/record-end`; adjudicated run-14 rulings in `swarm/run14/adj/`, each cited with its sha256 in the entry it changes; see `RECORD_FIXES_run14.md`): no class move. New open entries G-A33, G-A34, G-A35 (K-B4a/b/c, a-kbc §7). Open-status updates without a class change: G-A12 (S2 part; a-ga12s2d §3, B-1401 not met, V-C1 OPEN-narrowed; the entry stays closed-scoped), G-A30 (re-scoped into G-A30a/b, a-kbc §7), G-C8 (K-B2/K-B3 moot, K-B4 re-scoped, R1/R3/R5 notes; a-kbc), G-D3 ($L=5\pi$ merged OPEN-narrowed status under prior U\*, a-gd3c §4), G-E5 ($p=5$ degree OPEN, interval unchanged, a-ge5 §5). Count change: 87 / 42 / 27 / 14 / 4 → 90 / 45 / 27 / 14 / 4 (logs `swarm/run14/w-rec14e/logs/recount_before_374a510.log`, `recount_after_*.log`).
- Run-15 end-of-run record commit (branch `run15/record-end`; adjudicated run-15 rulings in `swarm/run15/adj/`, each cited with its sha256 in the entry it changes; see `RECORD_FIXES_run15.md`): no class move, no new entry. Open-status updates without a class change: G-A12 (S2 part OPEN; a-ga12s3 §R6, CS-1 and CS-2 recorded as CLOSED_SCOPED sub-items; the entry stays closed-scoped by its first Status line), G-D3 ($L=5\pi$, $N=48$ P2 "selects $D_4$" at realized $n=72$, C/F3/I1, merged into the OPEN-narrowed status under prior U\* (Dragon's delegated choice, swappable); a-gd3d §R7), G-E5 ($p=5$ degree OPEN, interval $[9171,40959]$ not narrowed; a-ge5f §R6). Count change: none, 90 / 45 / 27 / 14 / 4 → 90 / 45 / 27 / 14 / 4 (logs `swarm/run15/w-rec15e/logs/recount_before_b7a20b2.log`, `recount_after_*.log`).
- Run-16 end-of-run record commit (branch `run16/record-end`; adjudicated run-16 rulings in `swarm/run16/adj/`, each cited with its sha256 in the entry it changes; see `RECORD_FIXES_run16.md`): no class move, no new entry. Open-status updates without a class change: G-A12 (S2 part OPEN; a-ga12 §R10: route B2a certifies 990 of 1003 run-13 main gap nodes at node level, C/I1/F3, not integrated; coverage 93.769% ±0.054% stands; ball residual unchanged; no new CLOSED_SCOPED item; the entry stays closed-scoped by its first Status line), G-D3 (OPEN-narrowed; run-16 ruling a-gd3 §R8: at P2, $L=5\pi$, $N=48$, under prior U\* (Dragon's delegated choice, swappable), noise drawn per grid node, σ=1e-3 (before mean subtraction), label-level F2 B/F2/I1 recorded as a CLOSED_SCOPED sub-item with the shared-initial-conditions disclosure; "dt-stable" 10/10 C/F3/I1; Hessian: no negative eigenvalue in the computed low spectrum, C/F3/I1, multiplicities not certified), G-E5 ($p=5$ degree OPEN, interval $[9171,40959]$ unchanged, C/I1; run-16 ruling a-ge5 §R11). Count change: none, 90 / 45 / 27 / 14 / 4 → 90 / 45 / 27 / 14 / 4 (logs `swarm/run16/w-rec16/logs/recount_before_54167d4.log`, `recount_after_*.log`).
- **ABSTAIN entries (run 12, 2026-11-23): to be resolved under no-abstain rule, run 13.** 10 open entries still carry ABSTAIN in their Status/grade text (status unchanged here): whole-entry ABSTAIN — G-C11, G-C19, G-D1, G-D2, G-D3, G-D4, G-D5 (7); an ABSTAIN sub-item inside an open status — G-A9 (infinite-volume $R_c$), G-A10, G-C5 (relic density) (3). Under the no-abstain rule each needs its sharpest reduced problem and next attack named, not a fake closure. **Resolved at the run-13 end-of-run record commit (a-abst §4, with a-ga10 and a-gd3/a-gd3b where they supersede it):** G-C19 is CLOSED (stale record); G-C11, G-D1, G-D2, G-D3, G-D4, G-D5, G-A9 (infinite-volume $R_c$), G-A10 (rate) and G-C5 (relic density) are OPEN-narrowed with their reduced problems named. None of the ten listed entries keeps ABSTAIN as its status; the word survives only in "was ABSTAIN" history clauses. (G-A6's closed status still names an ABSTAIN follow-on, and G-D6's closed-scoped status keeps an ABSTAIN universal negative; neither was on this list.)

A further list of verdict-closures that are not gaps at all (§6) is given separately and is not counted in the 90.

**Standing guard (not a gap).** WS-A task 5 ran **14 runs** (6000 steps
each), STATUS VERIFIED for the 14-run protocol. The "143 basin runs"
figure in Academia's 2026-11-12 email is **Academia's count, NOT ours**
— never cite 143 as our run count. (See also entry E11.)

---

## Group A — $D_{4}$ selection, band, basin, and truncation

Manuscript sections: §II.6–II.9 (band, nucleation), §VI.1–VI.2
(predictions), §IX.1 (tractable computation). Tasks: WS-A 1–5, WS-C 7+13,
WS-E 11 (band fraction). Cross-cutting: guide §8.1 (the band
discrepancy), §8.2 (Model B artifact).

### G-A1 — The 11.85% band fraction is not independently reproducible

- **Status/grade:** CLOSED (record decision D1, run 13, 2026-11-24: Option A, decided by the Dragon coordinator under Brandon's 2026-11-22 full delegation; EXP-1300). **Canonical band value $11.5531\%$ = 758/6561**, defined as: relaxed full field (v94 l.149), $N=16$, $L=\pi$, $q_0^2=8$, $u=v=1$, $\delta=0$, $w_6=0$, fixed $\bar\psi$, W1 rows 81×81, the frozen competitor set (G-A19, run 12, EXP-1201). $11.85\%$ and $11.90\%$ stay recorded as NOT REPRODUCIBLE under any recorded definition (run 12, EXP-1201). Tried: relaxed and one-mode; competitor sets {all}, {hex6,fcc12}, {hex6}; normalisations W1 81×81, 82×81, rectangle 82×47, W1 161×161 — values 11.38–13.14% and 19.6–22.4% (rectangle); none gives 11.85% (at 81×81 no integer count can). Other defined values: one-mode 11.60% (161×161), coexistence-aware 11.42% (G-B8). Tex erratum E-A19a (v94 l.349, 364, 367, 368, 1006; same lines in `v94-external`) drafted on branch `run13/tex-errata`, merged on main at b8a496a after the EXP-1310 gate PASS (EXP-1310). Option B (Brandon supplies the original scan script/window) is no longer needed for closure; if he supplies it, recomputing against it is a new item. A window search aimed at 11.85% would be post-hoc fitting. (Was: NOT REPRODUCIBLE under any recorded definition (record verdict, run 12, EXP-1201); resolution PENDING-BRANDON.)
- **What we know:** WS-A task 3 (W1 window) gives 11.60% (full family)
  and 12.94% (hex-only) at $(\delta = 0, w_{6} = 0)$; the manuscript's 11.85%
  lies between them — bracketed, not reproduced. WS-C task 7's measured
  slice at $r = -0.35$ is $\bar{\psi} \in (-0.235, -0.125)$, narrower than the quoted
  $(-0.33, +0.03)$. WS-E task 11: no scan code in repo `verification/`;
  scan definition absent.
- **What would close it:** the manuscript stating its scan window and
  scan definition, plus the sub-pattern free energies that set the band
  edges — then a recomputation against exactly that definition. (A
  canonical-value decision alone, G-A2, does not reproduce the scan.)
- **Owner:** Brandon's call (state the window/definition$) \to$ then
  Co-scientist task (recompute).

### G-A2 — 11.85% vs 11.90%: which band value is canonical?

- **Status/grade:** CLOSED (record decision; canonical value REVISED in run 13, decision D1, 2026-11-24): **$11.5531\%$ = 758/6561 is canonical**, under the definition printed in G-A1; $11.85\%$ and $11.90\%$ are NOT REPRODUCIBLE under any recorded definition and are no longer canonical. Superseded 2026-11-17 decision, kept for the record: **$11.85\%$ was canonical** (v94 tex l.349, headline PREDICTION). $11.90\%$ (v94 tex l.368) is the $w_6=0$ cross-check from different code; the manuscript already frames it as reproducing $11.85\%$ ("The $w_6=0$ value independently reproduces the 11.85\% obtained by different code"), so the 0.05 pp is a cross-code difference, not a competing claim. No tex change. Decided by Dragon under Brandon's 2026-11-17 06:53 CST authorization ("All decisions are yours and authorized", MAIN_TRANSCRIPT l.8865–8867; decision l.8873); record fix confirmed under the 2026-11-22 delegation. No grade (bookkeeping). (Was: Genuine source inconsistency, unresolved; no grade.)
- **Note (run 12, 2026-11-23, EXP-1201):** the rationale's v94 l.368 claim that the $w_6=0$ value 'independently reproduces' 11.85% is UNSUPPORTED — no recorded run gives 11.90% or 11.85%. The canonical-figure bookkeeping stood until E-A19a was decided (run 13, D1: Option A, $11.5531\%$); see G-A1.
- **Separate, still open (not part of this decision):** $11.85\%$ is **not reproduced** by part 7c: 11.553% on the W1 rows (every second r, $N=16$, Track E C) and 12.971% for the literal WS competitor set; v94's window is unrecorded, so 11.85% is not replaced on that basis (RUN10_PART7C_REPORT l.52; 7c G-A7 trace D-3). That revision belongs to G-A1/G-A19. Side finding routed to G-A1/G-A3: with fcc12 in the competitor set the upper edge at $r=-0.35$ is −0.14, not −0.125 (7c D-4).
- **What we know:** the band is stated as both **11.85%** (headline
  PREDICTION, §II.7) and **11.90%** $(w_{6} = 0$ value, §II.7 sixth-order
  paragraph; Appendix A item 8 calls 11.9% "the correct" value). Three
  workstreams bracket but do not reproduce 11.85%. The no-note IRH
  recompile (33 pp., 2026-11-10) no longer flags the inconsistency up
  front.
- **What would close it:** Brandon's decision on the canonical value
  (and whether the other figure is a rounding, a different window, or an
  error). Met: decided 2026-11-17 under his authorization (above).
- **Owner:** Was Brandon's call alone; decided under his 2026-11-17 authorization and the 2026-11-22 delegation.

### G-A3 — Measured band slice vs the manuscript's quoted union; the +0.03 edge is UNVERIFIED

- **Status/grade:** CLOSED (run 12, EXP-1201), F3/I1. Full relaxed $(\bar\psi,r)$ map on W1: every $r$ row's band is contiguous and drifts upward with $r$ ($r=-0.6$: $[-0.33,-0.22]$; $r=-0.35$: $[-0.23,-0.14]$; $r=0.1$: $[0.00,0.05]$); **union over $r\le0.1$ is $\bar\psi\in[-0.33,0.05]$** (resolution 0.01 × 0.00875; endpoints Wolfram-checked, F2/I1). The manuscript's lower edge −0.33 is the union edge; **+0.03 is reached** (rows $r\ge0.0475$) **but is not the union edge** — $(-0.33,+0.03)$ is the union only for an unrecorded window cut near $r\approx0.065$. The WS-C slice $(-0.235,-0.125)$ at $r=-0.35$ is superseded by $[-0.23,-0.14]$ once fcc12 is a competitor. Manuscript wording → E-A19a. (Was: Open discrepancy; +0.03 UNVERIFIED.)
- **What we know:** measured 24-mode global-minimum band at $r = -0.35$ is
  $\bar{\psi} \in (-0.235, -0.125) (0.01$ grid). The manuscript'$s (-0.33, +0.03)$ is
  the union over quench depths in the full $(\bar{\psi}, r)$ phase diagram. The
  +0.03 edge is UNVERIFIED against the measured slice; the band's
  r-dependence is unmapped beyond the slice.
- **What would close it:** a full $(\bar{\psi}, r)$ phase-diagram recomputation —
  WS-A task 3's map is the tool for it (guide §12 Q7) — deciding whether
  the quoted union is the union of the measured slices or a different
  construction.
- **Owner:** Co-scientist task (new).

### G-A4 — The 24/24-from-noise rate — CLOSED as a bounded rate (run 11: 0/240 at $T=50$; run 12: 0/60 and 0/30 at $T=500$, all settled)

- **Status/grade:** CLOSED as a bounded rate (run 11, EXP-1114; F3 / Track E C, I1). 0/240 noise seeds are in the full 24-mode pattern at $T=50$ under the WS-C quench protocol ($N=16$, $L=\pi$, $r=-0.35$, $q_0^2=8$, $u=v=\gamma=1$, dt 0.02, noise $10^{-2}$, $\bar\psi_0=0$). CP 95% two-sided upper bound 1.53%, one-sided 1.24%. Outcomes: 6-mode 203, 2-mode 33, 8-mode 1, other 3. The verifier found 0/12 full24 on fresh seeds and agreed with R1 on 10/10 reruns. Scope: a $T=50$ snapshot; the class is not settled at $T=50$ for many seeds (219/240 differ from $T=30$, 68/240 from $T=40$). This is not a long-time-attractor rate. $\gamma=1.0$ follows the code; the WS-C task1 report l.363 says 1.2. (Was: Open; 0/5 is an upper bound, not a zero (WS-C task 7, grade C).)
- **Run 12 (EXP-1209; F3 / Track E C, I1).** Long-time rate under the same WS-C protocol, $T=500$:
  - $\gamma=1.0$ (code value): 0/60 full24, CP 95% two-sided $[0,\ 0.0596]$.
  - $\gamma=1.2$ (WS-C report value): 0/30, $[0,\ 0.1157]$.
  - No full24 at any checkpoint except one pre-saturation snapshot (b008, $t=30$, $F_{exc}=-0.01627$).
  - 0/90 unsettled. Every run ends in one of two stationary families: 6-mode $F_{exc}=-0.04177187933591782$ (44 + 25) or 2-mode $-0.03653987282038074$ (16 + 5).
  - An independent ETDRK4 code reproduces the per-seed classes on 18/18 shared seeds and both family energies to $7\times10^{-16}$ relative. It runs on the same CPython/numpy binary, so the grade stays F3.
  - The run-11 caveat "not a long-time-attractor rate" is superseded for $T=500$.
  - Scope: $\bar\psi_0=0$ and noise $10^{-2}$ only. The bound is a rate, not a no-go.
  - **Mechanism (run 12, EXP-1216; F2 / Track E C, I1).** The symmetric in-phase full24 stationary state ($|a_n|=0.08584967008$, $F_{exc}=-0.025597066778294$) is a saddle of **index exactly 9** (Haynsworth inertia on the 24×24 Schur complement with $H_{QQ}\ge15.317$, plus Wolfram 15 and ARPACK spectra): one 9-fold $W(F_4)$-irrep cluster at $\lambda=-0.0645739498943$, 4 translation zero modes, next $+0.2337852427790$ ×8. It is the v94 §II.8 Model A end state (l.401; repo sim6 T=30, rel $F_{exc}$ 1.4e-16; F3/I1). $10^{-4}$ perturbations leave it in 9/9 seeds (two codes) for the 6-mode family $F_{exc}=-0.041772001070148$ (F3/I1). The 6-mode end state has inertia (0, 2, 22) (two routes, F2/I1, run 13). This supersedes the earlier "index 6 within lowest-16" observation (a partial resolution of the 9-fold level). It does not exclude a stable non-symmetric full24 state. Trace `run12/adj/M-A4_trace.md`; manuscript item E-A4a (l.406), code item R-A4c.
  - Trace `run12/adj/G-A4L_trace.md`.
- **Status:** CLOSED as a bounded rate (runs 11–12; F3 / Track E C, I1). Mechanism OPEN, narrowed: the symmetric full24 state is an index-9 saddle under Model A (F2/I1), while under Model B at the l.406 parameters ($N=16$, $L=\pi$, $r=-0.35$, $q_0^2=8$, $u=v=1$, $\bar\psi=-0.18$) its zero-mean Hessian has 0 negative and exactly 4 zero eigenvalues (the translations), shell inertia $(0,4,20)$ and gap $0.3423$, so it is a strict constrained local minimum modulo translations (run 13, EXP-1303, F2/I1; M-A4b DISMISSED, no erratum), and the 6-mode end state has inertia $(0,2,22)$ (F2/I1). Open: the non-symmetric full24 branch, the Model B basin, and other $\bar\psi_0$ and noise amplitudes; R-A4c is resolved SPLIT (see the R-A4c note) and G-A16 is CLOSED. (source: `swarm/run13/adj/a-b1_RULING.md` §1, sha256 `00f02ffaa5ef…`) (Run-12 wording, superseded: "Mechanism OPEN, now narrowed: the symmetric branch is settled as an index-9 saddle, and the non-symmetric branch is unexplored. (M-A4 trace §6.)") Manuscript items: E-A4a (v94 l.406 "metastability" clause, erratum candidate) and M-A4b (l.406 bold claim / l.867 Model B "attractor" rests on the same symmetric-seed survival inference; candidate tension, not an erratum); code-record item R-A4c (shipped stepper). E-A4a: decision D3 (run 13, Option A, the scoped wording of `run12/adj/M-A4_trace.md` §5.1), drafted on `run13/tex-errata`, merged on main at b8a496a after the EXP-1310 gate PASS; M-A4b DISMISSED (EXP-1303, F2/I1); R-A4c SPLIT (EXP-1303). See `RECORD_FIXES_run12.md` §10 and `RECORD_FIXES_run13.md`.
- **R-A4c (run 13, EXP-1303): SPLIT.** **WITHDRAWN as worded.** The shipped `verification/sim6_units.py` at 773cc02/0b7cb04/782a555/b8a496a (blob 3ecd63e0512c4c320a337c4e694bec5f1f5d0d2c, sha256 fd18f582f23cc65d58ad9112a04039729df53cc5e72f45589d3d8f195efe08c0) projects by default (`hermitian=True`; `ph = np.fft.fftn(np.fft.ifftn(ph).real)`, l.100–101) and uses full complex `fftn`. The run-12 "NONFINITE step 11000" ($t=220$, simulation time, model units) came from `ma4_repo_antiherm.py` (sha256 9079d697dd521434ed79b19303532c93a1e95000668a890c276978c50d9abedb). That script is a transcribed Model A loop with the projection switched off, not the shipped `test_attractor`. **CONFIRMED** for the pre-773cc02 blob 4708b9bd4f097ab76f6dd72d05a022c2a564e275 (sha256 c0d9dfc26b3870cc81fe3eaa5ff60c3b58669edbf48112aab38ecacd637542bd) and for the opt-in `hermitian=False` path. The "rfft / $k_w=0$ Nyquist planes" text in `run12/adj/M-A4_trace.md` §5.3 describes w-ma4's own `ma4_core.py`, not sim6. No sim6 call site at 782a555 has $T>100$ (the maximum is $T=50$, `test_quench`), so no v94 number rests on such a run. Residue (code hygiene, not an erratum): the shipped file still has no non-finite exit guard (F-128). This is unchanged at b8a496a. The RECORD_FIXES_run12 l.118 item "add projection" is met by 773cc02, and only "add the guard" remains. (source: `swarm/run13/adj/a-b1_RULING.md` §2, sha256 `00f02ffaa5ef…`)
- **Family-energy record note:** the G-A4L text gives the 6-mode family as $-0.04177187933591782$ (EXP-1209 at $\bar\psi_0=0$, noise quench). EXP-1216 gives $-0.04177200107014797$, from perturbations of the full24 state with mean +0.000868. The two come from different protocols and dynamics settings (EXP-1209's WS-C quench vs EXP-1216's noise-free Model A), and they differ by 2.9e-6 relative (adjudicator arithmetic), so they must not be merged as one value. The cause, for example a different conserved or drifted mean or different dynamics, is unchecked; this is a merger note, ungraded.
- **What would close it further (run 12):** Mechanism: a deflated-Newton search for non-symmetric full24 stationary states; an interval certificate of the index-9 inertia (F1-candidate); a second-family outside verifier (I2). F2 on the rate: a second-engine quench on shared seeds. Untested: other $\bar\psi_0$, other noise amplitudes.
- **What we know:** noise quenches never reach the full 24-mode pattern
  in the truncation (WS-C: 5 seeds $\to 6$-mode $\times3, 2$-mode, 8-mode; WS-A
  task 5: 0/6 noise seeds grow at all). Damped-wave quenches drift
  $\bar{\psi} \to +0.0025$, where hex6 is the lower state.
- **What would close it:** 20+ quench seeds to bound the rate (WS-C
  follow-up, costed, not run), plus longer quenches / annealing to test
  whether the 2-/8-mode outcomes are transient (see G-A13).
- **Owner:** Co-scientist task / local Muse verification (small local
  runs; larger seed counts costed first).

### G-A5 — The truncation gap: do the $D_{4}$ basin results survive outside the 24-mode truncation? [FIRST JOINT ITEM — PARTIAL, narrowed, stays OPEN — Batch 2 audit 2026-11-12]

- **Status/grade:** PARTIAL, narrowed, stays OPEN. Patterned recovery with harmonics VERIFIED in two cell constructions plus the 4D field test (Track E B / Track F **F1 (PROPOSED**, was F2 — two-leg evidence: full rerun + independent re-derivation)). General selection from noise NOT established anywhere (0/6 broadband random starts in the field; pooled 0/20 uniform per star, Wilson 95% upper bound $\approx 16\%$; AMS null expected at barrier/noise $\approx 34$). **LANDED and audited 2026-11-14:** noise-nucleation 4D field test (chat 02dfb5cb: 18 runs to $t=200$, meshes $18^{4}$/$28^{4}$; 9/9 patterned + 3/3 bridge recover, 6/6 random decay to uniform) and native-cells (Task 4) — see consolidated comparison. **Nucleation pairing (run-12 record fix, EXP-1200 R-INV item 4):** the noise-nucleation bundle is partial — 128/192 runs tabulated, 0/32 per configuration — and the $8.94\%$ figure ($1-0.05^{1/32}=0.0893681989862648$) is a per-configuration 95% gate-entry bound, not a selection rate and not a pooled 0/192 bound (see G-D3). Broadband: 0/6. Related bounded rate: G-A4, 0/240 full24 at $T=50$ (run 11; CP 95% two-sided upper 1.53%). G-A5 stays OPEN.
- **What we know:** everything in WS-A/WS-C is inside the 24-mode
  truncation $(L = \pi$ box, $16^{4}$ grid, shell modes only). The "Compare $D_{4}$
  Selection Frameworks" gap memo (16th task, finished overnight
  Nov $9\to10$; email Nov 9, 5:31 PM CST) identified this as the sharpest
  open question — the gap between *selecting* the $D_{4}$ shell and
  *spontaneously reaching* its full 24-mode pattern — and the memo is
  now located and audited (see G-E1).
- **What would close it:** a graded verdict on whether the basin results
  persist once off-shell modes are permitted. **LANDED 2026-11-12:** "Run a
  four-dimensional field test of $D_{4}$ formation" (Academia chat
  `02dfb5cb-5423-47eb-9bbe-d8e3d25b6fdc`, COMPLETED) and locally audited
  (`AUDIT_batch2_2026-11-12.md`: 53 claims across the batch — 43 VERIFIED,
  9 UNVERIFIED, 1 REFUTED). The 4D run: 18 trajectories + 6 refinements to
  $t = 200$, meshes to $28^4$; all 9 patterned starts recovered phase-locked
  $D_4$; all 6 random starts decayed to uniform. Progress-update claims
  ($t = 100$ refinements / overlap > 0.999988; $B$ 0.0633–0.0768 ranges;
  rank-15/6/4 truncation on $24^4$) are UNVERIFIED — absent from
  `report.md`, `run.log`, and all data; superseded by the final $t = 200$
  record. What remains: general selection from noise — a real
  noise-selection test, not patterned starts.
- **Owner:** Co-scientist task (LANDED, audited). When it lands: local Muse
  audit claim-by-claim; nothing filed, committed, or written into the
  manuscript.

### G-A6 — Off-shell instabilities of the full $D_{4}$ wave [CLOSED as a mapping task — VERIFIED (Track E B / Track F F2) — Batch 2 audit 2026-11-12]

- **Status/grade:** CLOSED as a mapping task — VERIFIED (Track E B / Track F F2). The frozen-ansatz spectrum is fully verified (audit re-ran `run_offshell.py` at $K = 3, 6, 8$; headline $K = 8$ rate $+0.022877243496718158$ reproduces exactly; all other block rates to $\leq 8\times10^{-14}$). Stability of the harmonically relaxed state is ABSTAIN — a new follow-on gap, not G-A6.
- **Run-13 note (EXP-1320, odd-sector Hessian at $L=2\pi$): VERIFIED, F2/I1 (Track F, scoped); status above unchanged.** At $(r,\bar\psi)=(-0.35,-0.18),(-0.35,-0.22),(-0.35,-0.15)$, with $u=v=1$, $q_0^2=8$, $\delta=0$, $w_6=0$, periodic $L=2\pi$ and pseudo-spectral $N=16$, the Hessian at the relaxed $D_4$ state (sign $+1$ branch at pt2) has 0 eigenvalues below $-10^{-8}$ on the odd sector $k\notin2\mathbb Z^4$ (exact dense inertia in numpy/LAPACK and in Wolfram/MKL, independent code). $\lambda^{\rm odd}_{\min}=1.0417619866$ / $1.0711951433$ / $1.0204460536$ (×8 each); full-sector gap $0.3423000506$ / $0.4305432217$ / $0.2718504312$, a 6+3 cluster of 9. At $N=16$ the 4 translation modes sit at $-6\times10^{-8}$ to $-1.3\times10^{-7}$ (even sector, grid pinning) and go to $\lesssim3\times10^{-11}$ at $N=24$ (pt1, F3/I1, one binary family). Gemini v2 Item 4's claim of 3 subharmonic negative directions is refuted at $L=2\pi$ at these points only. Feeds G-A6/G-A7 as a scoped finite-box stability fact; it does **not** close either gap and does **not** grade infinite-volume stability or $L>2\pi$. Still open: whether a distinct sign $-1$ $D_4$ branch exists at pt2 (seed fate is integrator-dependent). Plant P13-B caught. (source: `swarm/run13/adj/a-1320_RULING.md` §5, sha256 `a4fb837d8010…`)

**Follow-on landed 2026-11-14 (bloch-growth, Task 6):** sampled stability of the relaxed state is supported at grade **C (PROPOSED)** — three routes agree (52 $\Lambda$-sector fiber maxima, 259 $q$, 14,641 $q$ dense GCP map), no positive rate anywhere sampled; Goldstone zeros / mean channel F2 supported; frozen quartet $+0.0228772435$ confirmed as an artefact (F2 supported). Continuum Bloch stability for all $q$: **ABSTAIN** (no interval enclosure). Qualifier: the 52 rates are $\Lambda$-sector fiber maxima, not full-fiber maxima; one open numerical gap ($\Gamma$ first finite rate $-2.73844227$ vs $-2.73813733$, difference $3.05\times10^{-4}$).
- **What we know:** distinct from G-A5 (a field test of formation) and
  from WS-A task 3 (band under detuning within the truncation). The
  linear-stability analysis of the standing wave against off-shell
  perturbations now exists: four positive frozen-ansatz rates
  $\lambda \approx +0.02287724$, translation-like (99.996124% of Fourier
  power on the occupied star); all other sectors' leading rates negative.
  The ansatz is not a full-field equilibrium — the results do not establish
  instability of the relaxed state.
- **What would close it:** the candidate task "Map off-shell
  instabilities of the full $D_{4}$ wave" (Academia 2026-11-12 email) —
  linearize around the standing wave, leading unstable bands on a finite
  Fourier grid — then a local audit of its claims. **LANDED and audited
  2026-11-12** (chat `bf37d817-6646-4041-96f2-2d2e6648d9d0`, COMPLETED;
  `AUDIT_batch2_2026-11-12.md`: 12/12 claims VERIFIED, 0 corrected).
- **Owner:** Co-scientist task (LANDED, audited 2026-11-12). Follow-on:
  relaxed-state stability (ABSTAIN) needs a new scoped task.

### G-A7 — Stripe competitor omitted from the band's competitor set

- **Status/grade:** CLOSED (scoped). $L=\pi$, $N=16$: C-720-S F2/I1, rung 3 (7c + EXP-1102). $L=2\pi$, $N=16$: C-1101∪1111 F3/I1, rung 2, F2 at 6 Wolfram-checked band points (record-bound at $(-0.075,-0.03)$). Traces G-A7_trace (7c), G-A7p2_trace, G-A7_L2pi_trace (adj-D3) and G-A7_L2pi_union_trace (adj-E7). Run 12 (EXP-1211, trace run12/adj/G-A7-ext_trace.md): resolution and box extensions, no winner change at 15/15 points, F3/I1 (two code-independent routes on one binary at 9 points, single route at 6).
- **Run-13 note:** EXP-1320 (odd-sector Hessian at $L=2\pi$, VERIFIED F2/I1 scoped) feeds this entry as a finite-box stability fact; it does not change the status. See the G-A6 run-13 note. (source: `swarm/run13/adj/a-1320_RULING.md` §5, sha256 `a4fb837d8010…`)
- **What we know:** the WS-C band's competitor set {24-mode, 6-mode,
  disordered} omits stripes. A stripe-like state appeared at $\bar{\psi} = +0.10$
  in one Hark transverse run, re-run in run 11 (G-E9): the $-0.048943$ state is the decorated stripe (1+8 pairs); "metastable" for it is SCOPING only (adj-E3 kick probe, 4/4 return; not graded). The audit's claim that "the round-1 review had $\approx$
  $[-0.235, -0.14]$ with stripes/A2/A3 included" could NOT be verified
  (see G-E2).
  **Run 11 scope wording (adj-E7, G-A7_L2pi_union_trace §8):** On the v94 functional ($q_0^2=8$, $u=v=1$) on the $L=2\pi$ periodic 4D cell at $N=16$, a seeded relaxation search finds no stripe-family state below the $D_4$ family at any of the 55 $L=\pi$-band points checked. Those points are the whole $L=\pi$ band at step 0.01, with ±0.02 margins, at $r=-0.6,-0.425,-0.35,-0.25,-0.075,0.1$. The search used 14–18 seeds per point, including on- and off-shell stripes and the Hark transverse state, and a code-independent verifier agrees at 33 of the points. At 52 of the 55 points no stripe-family stationary state survives relaxation. At the 3 points where the exact one-mode coefficient $a_8<0$, the stripe is a stationary but unstable state, at least $4.69\times10^{-3}$ above $D_4$. A binary-independent Wolfram route agrees on winners and energies at 6 band points (F2 there). The band at those $r$ is unchanged by doubling the cell (F3/I1, rung 2). Cells beyond $2\pi$ and states outside the seeded basins are not tested.
  The Hark transverse test was re-run: 3 seeds per point in R1-ext, 2 in V-ext, none ending as a stripe in the band. The 1-run "stripe-like state at $\bar\psi=+0.10$" is off-band and is superseded by the positive controls: stripe1 wins at $\bar\psi\ge0.25$ in three codes. The G-E2 caveat above is unchanged.
  **Run 12 extensions (EXP-1211, F3/I1):** At $N=24$, $L=2\pi$, $D_4$ is the winner at 8 band points (every 7th of the 55; two-route at $(-0.35,-0.23)$, $(-0.6,-0.22)$, $(-0.25,-0.16)$, $(0.1,0.00)$; single route at the other 4), and $F_{D_4}$ moves $\le1.33\times10^{-7}$ relative from $N=16$. A converged stripe exists only at $(-0.6,-0.22)$, $2.39\times10^{-2}$ above $D_4$; elsewhere no stripe-family stationary state was found. In the doubled box $L=4\pi$, $N=32$, at 3 band points ($(-0.35,-0.23)$, $(-0.425,-0.21)$, $(0.1,0.05)$; two-route at $(-0.425,-0.21)$ only), $D_4$ wins, its energy matches $L=2\pi$ to $\le1.1\times10^{-8}$ relative, and no state with off-integer-lattice modes appeared, including from half-integer seeds. Seeded search; no claim that stripes never win.
  **Correction (run 12):** the run-11 N1 note that a `6pair_other` state lies below fcc12 by $\le3.9\times10^{-9}$ at four off-band points described one state twice. The two 6-pair mode sets are related by an element of $W(F_4)$ (order 1152, a triality-type map, not a signed permutation; exact check in two codes, B/I1), and at $N=24$ their energies coincide to $\le1.4\times10^{-16}$ (F3/I1). The $N=16$ splits were a grid-resolution floor, not two phases; the $N=16$ winner persists at $N=24$ to $\le1.4\times10^{-12}$ relative. Off-band; no band effect.
- **What would close it:** a stripe-inclusive band recomputation
  (re-run the transverse runs, then recompute the band with stripes in
  the competitor family), or a demonstration that stripes never win
  anywhere in the band. Met as a scoped demonstration on $L=\pi$ and $L=2\pi$ cells (seeded; see carried K6).
- **Owner:** Local Muse verification, done in run 10 part 7c and run 11.
- **Erratum (part 7c, D-5 / DF-6; record note, CSV not edited):** the column "F_D4" in `~/workspace/swarm/run10p7c/w6/grid_N16_full.csv` holds the **D4-family minimum**, not the uniform in-phase $D_4$ energy everywhere. On the full CSV (3,854 grid points) it is a non-uniform state at **184** points (`D4_amp_spread` ≥ $10^{-6}$; **66** of them with spread ≥ 1.09, max 1.1027), all outside the band and all hex6 winners (run-12 recount `count_fd4.py`, VM log `irh-run12/record/inv-fix/logs/count_fd4.log`, EXIT=0, CSV sha256 9ee75c94…). The verifier v6 found 23 such points (spread ≥ 1.09) among its 241 spot-checked finite pairs, there up to 0.035 below the in-phase $D_4$ (v6 VERIFY_G-A7.md l.75, l.139); the size of the gap below in-phase $D_4$ was not re-measured on the full grid. Not load-bearing: the band uses the winner, and every in-band $D_4$ is uniform. The R2 CSV `w7/grid_N16_R2.csv` has a same-named column that was not adjudicated.
- **Carried:** K6 (narrowed by run 12: seeded search; resolution checked at 8 of 55 band points at $N=24$, box checked at 3 points at $L=4\pi$ only; states outside the seeded basins, other box sizes/shapes, and the remaining 47 points at $N=24$ untested). N1 discharged (run 12). Band-value caveat stays as recorded elsewhere: 11.85% vs part-7c 11.553% (Track E C; see G-A2).

### G-A8 — The $w_{6}$ term form is unstated; $w_{6}$ narrowing not re-derivable; joint (detuning $\times w_{6})$ map open (IX.1.3)

- **Status/grade:** INCOMPLETE-EVIDENCE (WS-E task 11, C8; no grade).
  Repo problem IX.1.3 is explicitly OPEN.
- **What we know:** WS-A task 3 confirms the narrowing trend
  (11.60% $\to 8.36$% in W1 vs manuscript 11.90% $\to 8.47$%) using its own
  $w_{6}$ term, but the manuscript's functional form of the $w_{6}$ term is not
  stated, so neither the 8.47% nor the joint map can be recomputed.
  $H = 911,040 (D_{4}$ shell sixth-order count) is stated, not re-derived.
- **What would close it:** the manuscript stating the $w_{6}$ term form —
  then a recomputation of the 8.47% and the joint map.
- **Owner:** Brandon's call (state the term form$) \to$ Co-scientist task
  (recompute).

### G-A9 — Larger-volume simulation: single-crystal ordering and phase-locking convergence (IX.1.1); larger-box droplet run costed, not run

- **Status/grade:** PARTIAL, narrowed, stays OPEN. Dissolution in the $4\pi$ box supports Track E **B (PROPOSED)**; size bound $L \gtrsim 61$ ($\approx31.5$ GiB per real array at $L=61$, $N=255$, $\Delta x=0.24$, cutoff $\approx6.5$; the earlier "35.11 GiB" is $262^4\times8$ B, i.e. $L\approx5R_c=62.85$) supports Track E **B (PROPOSED)**. Local growth in the $2\pi$ box is now read as finite-box/image-assisted filling, not an isolated-droplet threshold (local shell-fraction scaling predicts the $4\pi$ dissolution). The larger-box droplet run itself is still unrun. Infinite-volume $R_c$: OPEN-narrowed (run 13, EXP-1305; was ABSTAIN), reduced to a finite-size ladder $R_c(L)$ at $L=4\pi,6\pi,8\pi,12\pi$ ($0.06/0.29/0.91/4.64$ GiB per real array at $\Delta x=0.24$), while $L\gtrsim61$ needs an estimated $>150$ GiB (≥5 arrays), beyond lean-build-4 caps (F3/I1, arithmetic F2-eligible; step costs are estimates pending a benchmark). Record note: "35.11 GiB" equals $262^4\times8$ B ($L\approx5R_c=62.85$), not $L=61$ ($255^4$: $31.50$ GiB) or $256^4$ ($32.00$ GiB). (source: `swarm/run13/adj/a-abst_RULING.md` §4–§5, sha256 `6db0a198e48a…`)
- **What we know:** all package simulations are $L = \pi$, N = 16 (1.4
  wavelengths across); periodic images may stabilise sub-patterns that
  would be unstable in a larger box (WS-A task 5 §5). A larger-box
  droplet run $(L = 2\pi, N = 32)$ is costed, not run: $a 32^{4}$ grid is $16\times$ the
  points of $16^{4}$; at ~15 ms/step $(16^{4})$, a 6000-step run is ~25 min
  locally per seed, and the threshold search needs several seeds — a
  GCP-scale job.
- **What would close it:** the larger-box runs, testing whether the box
  threshold moves toward the ODE value $(R_{c} = 12.57)$ and whether
  sub-pattern traps survive without periodic-image stabilisation.
- **Owner:** Co-scientist task, **only with a named budget cap** (GCP
  spend needs Brandon's approval; no spend authorised for this yet).

### G-A10 — Nucleation barrier height and critical droplet size (IX.1.2): full-PDE droplet uncomputed

- **Status/grade:** OPEN-narrowed (run 13, EXP-1307; adjudicated a-ga10). **Barrier settled F2/I1** (two code- and binary-independent routes, numpy vs C/FFTW, agree per box to ≤2.2e-4): the full-field critical droplet of the v94 functional at $r=-0.35$, $\bar\psi=-0.18$, $q_0^2=8$, $u=v=1$ (conserved, periodic $T^4$, $L=12\pi$–$32\pi$, residual ≤4e-11, index 1 certified at $12\pi$ and $16\pi$) has $\Delta F^*_\infty=119.06\pm0.03$, $R_{eq,\infty}\approx10.465$ — ≈4.6× below the restricted-envelope saddle 550.93 and the ODE 555, which are not critical points of the full functional (relative gradient 0.234, seed runs away under full-field flow). The record's "refine by ~1–10%" expectation is refuted. ODE 555 stays B **within the amplitude equation only**. **Rate OPEN-narrowed:** finite-box $\lambda_-$, $\kappa$, $J$, $n_0=4$ at F2/I1; the raw one-loop log-determinant is log-UV-divergent in $d=4$ (mechanism F2/I1); the tadpole-subtracted $\ell_{ren}\approx-41\,\Delta F$ (F3/I1, single route) makes the Gaussian Langer rate uncontrolled at any ε giving an event ($\varepsilon^*\approx0.046$–$0.048$, prescription-conditional, F3/I1). Reduced problem: the rate at a stated ε under a stated UV prescription, beyond Gaussian order (forward-flux/AMS of Model B from the certified saddle). PENDING-BRANDON: ε and the UV/renormalisation prescription. (source: `swarm/run13/adj/a-ga10_RULING.md` §5, sha256 `96c3db44c144…`)
  - Earlier verdicts kept (R1): ODE $R_{c} = 12.57 / \Delta F* = 555$, grade B (exact within the amplitude equation); thin-wall $R_{c} = 7.38 / \Delta F* = 37.2$, grade C (approximation shown to fail — $\xi = 8.64 > R_{c})$. **2026-11-14:** saddle energy alone does not decide full-field fate — supported at Track E **C (PROPOSED)** (single-profile family; interface-tension: tensions $0.0189904$ / $0.0264060$ at coexistence, thin-wall transfers $36.95$ / $138.12$ vs saved saddle $550.93$ (restricted-envelope saddle); transferred tension is path-dependent by 40%).
  - Superseded by a-ga10 F-4: the a-abst (EXP-1305) leading-log line $\varepsilon^*\approx55.1/18.4/9.18/5.51$ used the envelope barrier 550.93; with the full-field barrier 119.06 it scales by 0.2161 to $11.9/3.98/1.98/1.19$ at $\ln=10/30/60/100$ (arithmetic only). (source: `swarm/run13/adj/a-ga10_RULING.md` F-4, sha256 `96c3db44c144…`)
  - Pre-run-13-end status (superseded, kept for the record): OPEN (repo register). Partial verdicts: ODE $R_{c} = 12.57 / \Delta F* = 555$, grade B (exact within the amplitude equation); thin-wall $R_{c} = 7.38 / \Delta F* = 37.2$, grade C (approximation shown to fail — $\xi = 8.64 > R_{c})$. **2026-11-14:** saddle energy alone does not decide full-field fate — supported at Track E **C (PROPOSED)** (single-profile family; interface-tension: tensions $0.0189904$ / $0.0264060$ at coexistence, thin-wall transfers $36.95$ / $138.12$ vs saved saddle $550.93$; transferred tension is path-dependent by 40%). Deterministic saddle/threshold supports B / F2. Any rate stays ABSTAIN.
- **What we know:** the ODE and thin-wall routes use the one-mode
  $F_{mod}$ and the envelope gradient coefficient, ignoring higher harmonics
  and the relaxed free energy (1.2% lower at the operating point). The
  box threshold is a finite-box quantity, not the infinite-volume $R_{c}$
  (see Summary §2, task 4).
- **What would close it:** a full-PDE critical droplet (shooting the PDE,
  not the amplitude equation) — expected to refine $R_{c} / \Delta F$* by ~1–10%;
  the thick-wall character would survive. **Run 13 (EXP-1307): the ~1–10% expectation is refuted — the full-field barrier is 119.06, 78.5% below 555; $R_{eq,\infty}\approx10.47$ (radius definitions comparable only roughly). The thick-wall question was not re-tested.** (source: `swarm/run13/adj/a-ga10_RULING.md` §6 R2, sha256 `96c3db44c144…`) Plus the larger-box runs of
  G-A9.
- **Owner:** Co-scientist task (costed first; GCP-scale if on a big box).

### G-A11 — Defect homotopy beyond elementary Burgers vectors (IX.1.4)

- **Status/grade:** CLOSED-scoped. **Run 10 part 7c (topology, in-phase pattern; F2, I1, [D], rung 3; trace `run10p7c/adj/G-A11_trace.md`):** G-A11 CLOSED per EXP-719, scoped to the in-phase pattern ($\varphi_k=0$), topological classification only. $\Lambda=\pi D_4^*$; $\lvert P\rvert=1152$, $\lvert P^+\rvert=576$; $\Lambda_{P^+}=0$, so $\Gamma^{ab}=\mathbb Z_2$; 54 defect types (Γ-classes). $\pi_2=0$, $\pi_3=\mathbb Z^2$, $\pi_4=\mathbb Z_2^2$ by exact sequence, with trivial $\pi_1$ action on $\pi_3$ (RUN10_PART7C_REPORT l.50); these rest on the cited standard theorems $\pi_2(S^3)=0$, $\pi_3(S^3)=\mathbb Z$, $\pi_4(S^3)=\mathbb Z_2$ (not computed by any tool; accepted as textbook premises, trace l.28). Energetic stability is out of scope. **Run 11 (relaxed pattern; EXP-1103/1112):** G-A11 (D4 relaxed-pattern topology, $L=\pi$): CLOSED-scoped. At P1 $(-0.35,-0.18)$ and P2 $(-0.495,-0.24)$ the relaxed v94 field is a translate of the in-phase 24-mode $D_4$ pattern, with stabiliser point part $W(F_4)$ (1152). Three code-independent routes on two binaries agree: R1/V on Python and W on Wolfram (P1: $F_{exc}=-0.0077276236034134$, agreement $\le7.5\times10^{-16}$; P2: $-0.0099411477857516$, $\le1.8\times10^{-15}$). Grade: Track F F2, I1, [C]. P2 is at rung 3. P1 is at rung 2, F2 record PASS (adjudicator-observed Wolfram replay, adj-E5b); the run-11 coordinator adopted the passing rung-3 variant (`PROBE_E5b_rung3`, RUN11_REPORT §3). Not covered: the stripe seed at P1, $L=2\pi$ (EXP-1111), other in-band points, and the band membership of P1/P2, which rests on the 7c csv. Earlier status (2026-11-14): shortest-shell classification supported at Track E **B / Track F F2 (PROPOSED)**.
- **What we know (2026-11-14, phonon-stiffness, Task 8, 31/31 VERIFIED):** the translation (Burgers) lattice is $\pi D_{4}^{*}$, **not** $\pi D_{4}$ — the local side was wrong and Co-scientist is right (GCP confirms $(\pi/2)(1,1,1,1)$ is the shortest vector, $|b|=\pi$); one $W(F_{4})$ orbit per $D_{4}^{*}$ shell $\|b\|^{2}\le6$ verified (group order 1152 by exact-rational BFS). Stiffness $\lambda=\mu=4A^{2}q_{0}^{4}=1.54058921014457$ agrees exactly with the local value. Equilibrium edge/screw factor is $4/3$, **not** $2$ — the local edge coefficient was a non-equilibrium trial-field value, $3/2$ high; corrected elementary edge $K$ $0.490385\to0.326923$, $E/A(R=20)$ $0.899\to0.666$; screw unchanged. **Local edge leg demoted pending correction C5 (script rerun outstanding).** Defect realisation contradicted in the tested setup (Volterra defect heals under relaxation; GCP Job 3).
- **What would close it:** a computation / classification of the defect
  homotopy, or a stated reason it is out of scope.
- **Owner:** Co-scientist task (new).

### G-A12 — Projection of $D_{4}$ to three dimensions along irrational directions (IX.1.5): approximate icosahedral signature searched (finite window): ABSENT

- **Status/grade:** CLOSED-scoped (run 11, EXP-1117 / C-1117, adj-E4 2026-11-23). A nearest-icosahedral direction search was run in a finite window: $R=5$, $D_4$ root star S1 and diffraction star S2, angular power $l\le10$, metric $D$ = the non-icosahedrally-invariant fraction. The frozen rule ($\tau=0.05$) gives ABSENT. The best values found are $D^*_{S1}=0.5289539681$ at the irrational-looking family $(b,a,a,a)$, $b/a=4.30889\ldots$, and $D_{S2}\le0.4800$ about 0.2° from d110; at best about 47–52% of the anisotropic power is icosahedrally invariant. The $D_4$ star is not more icosahedral than random 4D 12-axis stars (43rd percentile). Track F F3 / Track E C, I1, rung 2; two code-independent routes on one binary. A sampled search, not a theorem.
  K2 (run 11, EXP-1118 / C-1118, adj-E8 2026-11-23): for the root-star signature S1 the ABSENT finding holds in **all** directions. For every unit $n\in S^3$, $D_{S1}(n)\ge LB_8(n)>0.05$ at $L=10$. Here $LB_8=(5T_2+9T_4+17T_8)/\sum_{l=2,4,\dots,10}(2l+1)T_l$; it is a rotation-free lower bound, valid because $I$ has no invariant harmonics at $l=2,4,8$. Method: a certified interval cover of a chart of the $W(F_4)$ chamber, with the d110 blow-up handled separately, done in two code- and binary-independent engines (CPython/numpy and C/gcc directed rounding), which agree; exact tiling check. Track F **F2**, I1, rung 3, [D]. Computer-assisted, not kernel-verified. Scope: S1 only, $L=10$, the EXP-1117 metric, $\tau=0.05$. S2 stays a sampled, window-dependent search (F3), so the overall G-A12 grade stays F3. Descriptive (C): $\inf_n LB_8\approx0.234$. That is not a bound on $D$. The sampled $D^*_{S1}=0.5290$.
  Earlier status (kept): the verified geometric-mapping part supports Track E **B / Track F F1 (PROPOSED)** (peak-ratios, Task 7: 41/41 VERIFIED across two bundles; $A_{1}$–$A_{4}$, $C_{1}$–$C_{4}$, $F_{1}$, $F_{2}$, $D_{1}$ agree to printed precision on both sides). The synthetic-discriminant reading supports B / F1, the measurable-discriminant reading stays C (post-hoc selection, I1, no detector/noise model, one normal).
- **G-A12 S2 — OPEN (run 16, EXP-1603, ruling a-ga12 §R10); S2-part note, the entry's first Status line is unchanged.** Ruled wording (a-ga12 §R10, proposed gap-inventory wording):
  - G-A12 S2 OPEN. Run 16 (EXP-1603):
    - Route B2a now certifies **990 of 1003** run-13 main gap nodes at node level (run 15: 752; run 16: 238 of 251, with 13 timeouts — 526, 716 at 5400 s; 784, 795, 798, 818, 820, 821, 831, 842, 858, 877, 897 at 1800 s — and 0 U). These are node-level certificates under frozen check_partial `sub`, not integrated into the main tiling (C/I1, F3, one route).
    - Coverage 93.769% ±0.054% stands (run-13 measurement; not re-measured). Frozen check_tiling on one gappy region exceeds 600 s, so main-chart integration was not run.
    - Balls: residual unchanged, ball 0 0.4819 ru (21 gaps) and ball 1 0.4649 ru (8 gaps) (C/I1). A two-engine point-sample guard (mpmath dps 50 / Wolfram 15.0 WorkingPrecision 50) found no candidate obstruction ($F\le0$ or fewer than 3 kept peaks) at any of 2117 sampled points; two engines agree to ≤2.3e-41 relative on 1923 shared points; engine 1 aborted on 3 of 8 ball-1 boxes, so the frozen guard (A-1603) is NOT MET. Reading: the residual is enclosure-limited (C/I1, sample only).
    - Both ball vertices are ray discontinuities of the route's functional (hypothesis, grade D): the vertex treatment needs a stated definition at $V$ and a polar route.
    - 0 U anywhere.
  - **Scoped findings (a-ga12 §R10):** no new CLOSED_SCOPED item in run 16. The run-15 CLOSED_SCOPED sub-items CS-1 (B/I1, F2) and CS-2 (B/I1) stand unchanged (see the run-15 note below).
  - **Pass conditions (a-ga12 §R1–§R5):** A-1603 NOT MET (26 of 29 boxes sampled on both frozen engines; engine 1 aborted on ball 1, `ABORT z norm`, b1q22 point index 25; the frozen all-29 compare ended EXIT=4). The guard reading "no candidate real obstruction at any sampled point" is C/I1, Track E, sample only (the cap EXP-1603 sets for itself; a sample is not a certificate). B-1603 NOT MET (251 nodes: 238 certified, 13 timeouts, 0 U; frozen check_partial EXIT 0 on all 251; "fully certified at node level" does not follow); "990/1003 run-13 main-queue nodes certified at node level by route B2a under frozen check_partial `sub`" is C/I1, Track E, F3. Coverage not re-measured: 93.769% ±0.054% (run 13) stands at its run-13 grade; the 238 new node certificates are not integrated and must not be read as a coverage change. C-1501 NOT MET, unchanged (ball 0 21 gaps, 0.4818878 ru; ball 1 8 gaps, 0.4648523 ru; residual measurement C/I1). (c) B2b-ball pricing NOT RUN (excluded by the countersigned addendum §4; carried to run 17). (d) main-chart integration NOT RUN with the timing (frozen check_tiling on run-15 timeout node 393's partial leaf file > 600 s, EXIT=124).
  - **Propositions (grade D, steering only; never change G-A12's class; a-ga12 §R7–§R8):** PS-R16-6 — ball-1 half ("smooth forced critical point, scalar Hessian") killed; ball-0 half (projection singularity) survives as D; the "split the B2b-ball addendum" conclusion killed; revised statement (both vertices are projection singularities; polar route for both) registered as D; the approach to the direction-dependent limits is $O(\rho^2)$ (the verifier's "linear in ρ" wording is corrected). PS-R16-8 (G-A12 part) — ball part killed (no excess over a matched dyadic null; the verifier's "excess, p≈0.01" is an artefact of a continuous-position null); main part survives as HEURISTIC D with the null-construction caveat; 13/13 timeouts on walls retained as D. Which value S2 takes at $V$ ($f(V)$ with the parallel group dropped, or the polar limit) is an open definition call for the run-17 addendum.
  - **Sharpest reduced problem (a-ga12 §R11).** Certify, for each ball vertex $V$, that $\min_{\omega\in S^2/\mathrm{Stab}(V)} g_V(\omega)>0$ — a 2-D interval problem on a spherical triangle of the parallel-group-kept functional — then add an $O(\rho^2)$ radial remainder in the existing polar chart; before that, freeze in the addendum which value S2 takes at $V$. This removes the 6 vertex boxes (b0q13, b0q15, b1q14, b1q16, b1q19, b1q22), which hold 0.375 ru of ball 0's 0.4819 ru and 0.3945 ru of ball 1's 0.4649 ru. The 23 boxes at $\rho>0$ are then a pure second-order-enclosure (B2b) problem with sampled margins $F\ge5363$ and $|I-0.1|\ge0.098$.
  - **Next attack (a-ga12 §R11; each item needs its own countersigned addendum):** (1) guard completion — E1 on the 146 missing points (b1q22 idx 25–72, b1q27, b1q29) with the conditioning-scaled tolerance or dps ≥ 62, re-evaluate b1q22 idx 25 at dps 70, then the frozen-style compare on all 29; (2) vertex route for both balls (PS-R16-6 revised); (3) B2b-ball addendum for the 23 $\rho>0$ boxes, priced on q39/q40 per ball with KB1–KB3-type controls; (4) the 13 main timeouts — a per-node cap above 5400 s or a wall-adapted split, plus an independent leaf re-probe on a stratified sample (S-329) to move F3 toward F2; (5) main-chart integration — a restore plan for the run-13 main leaves and a check_tiling time budget above 600 s per region, or a faster checker; (6) PS-R16-8 main part re-run with a dyadic, root-aware null before it steers item 4.
  - Record facts confirmed this run (a-ga12 §R6): run-15 ball 1 left **8** residual gaps ("9" refuted); run-15 P2 = **752 certified, 10 timeouts, 0 U of 762 run** ("725" corrected); engine 1 wrote **390** ball-1 points (not 389); while the gate was closed, `/` sat **0.145–1.771 GB** below the floor (not 0.12–0.46 GB); the gate was open before every chunk (confirmed). Record fixes (lane files not edited) in `RECORD_FIXES_run16.md`.
  - (source: `swarm/run16/adj/a-ga12_RULING.md`, sha256 `885fd272698ff061c9935c9afce239e8529fdd2a7db5766d536d74f3d2800984` §R1–§R11)
- **G-A12 S2 — run-15 note (superseded as the current S2 note at the run-16 end-of-run record commit, kept for the record; its CS-1 and CS-2 stand): OPEN (run 15, EXP-1501, ruling a-ga12s3 §R6); S2-part note, the entry's first Status line is unchanged.** Ruled wording (a-ga12s3 §R6):
  - The 15 run-14 `sing` nodes do not meet the zero set ($q_2\ge0$ by Lagrange; B/I1, F2; CLOSED_SCOPED).
  - Route B2a certifies 20/20 sampled main nodes and 752 of 762 run-13 main gap nodes run (10 timeouts, 0 U; 241 NOT RUN, disk gate). These are node-level certificates (check_partial sub), not yet integrated into the main tiling (C/I1, F3).
  - Coverage 93.769% ±0.054% stands (run-13 measurement). Main chart: 1003 gap regions in the record.
  - Balls: 11/13 tiled. Residual ball 0 is 0.4819 ru (21 gaps) and ball 1 is 0.4649 ru (8 gaps), down from 0.6467 / 0.5354 (C/I1). Vertex fold factor 1 (B/I1, CLOSED_SCOPED).
  - 0 U anywhere.
  - **Scoped findings inside this entry (CLOSED_SCOPED sub-items; recorded here, not new gap ids; a-ga12s3 §R6):**
    - **CS-1** (B / I1, Track E, F2): "The 15 run-14 D-1401 `sing` node boxes contain no point of {$|K|^2=u^2$}. The `sing` failures there were interval overestimation, not real crossings." Basis: the identity $(1+|y|^2)q_2=\sum_{a<b}(K_av_b-K_bv_a)^2$; author E1 (Fractions) and E2b (Wolfram 15.0.0) and verifier v1 (SymPy 1.14.0 + Fractions) agree, 0/15 boxes contain a zero; adjudicator third route (eigenvalue bound $\lambda_{\min}=K_0^2$) agrees. The run-14 reading "q2 straddles 0 on interior surfaces" (UNVERIFIED) is REFUTED for these 15 boxes.
    - **CS-2** (B / I1, Track E): "The vertex-stabiliser fold for ball 0 q3 / ball 1 q7 has factor 1 (no reduction)." $|G|=1152=|W(F_4)|$, Stab(±V) = 96; only ±I map the surviving cone into itself (author 200, verifier 400 exact rational witness points). A negative finding: the fold route is dead.
  - **Pass conditions (a-ga12s3 R1–R4):** A-1501 MET (B/I1, F2). B-1501 MET, 20/20 by route B2a, **C / I1, F3** (the verifier's B/I1 for V2 is rejected: the independent evaluator re-probed 47 of 11,082 leaves — 44 RECERT, 3 UNDECIDED_AMB, 0 refuted — supporting evidence, not cover). P2 counts confirmed (C/I1 at node level; no independent re-probe of P2 leaves). C-1501 NOT MET (frozen check_partial gives nonzero gaps on both balls). G0 200/200 PASS (run-14 leaves, C/I1); G0-mp on the new Phase C leaves INCOMPLETE (ball 0 5/5; ball 1 cut at the wall after 1 leaf; balls 3, 6 NOT RUN) and must be finished before the ball reduction is used above C.
  - **NOT RUN (disk gate):** 241 P2 nodes (job IDs 781–1049 = author queue index 762–1002, the same set) and 29 Phase C queue entries (= the 21 + 8 residual ball gap nodes). The 10 P2 timeout nodes (393, 394, 500, 526, 713, 716, 719, 732, 734, 780; rc 124, no U) are partial, not refuted.
  - **Sharpest reduced problem.** (a) Main chart: integrate the B2a node certificates into the main tiling (frozen check_partial `main` on the union, then coverage.py) and certify the 251 nodes without certificates (10 partial, 241 not run). (b) Balls 0/1: a remainder whose width shrinks quadratically (Taylor model in $(\rho,a,b)$ with an enclosed Hessian, or a centred form on $B_i=\sum_jw_jg_{ij}$) for the 29 residual gap boxes, where the first-order mean-value remainder gives Flo between −1.5e3 and −7.2e7 on tiles with $F\approx O(10^{-2}\text{–}10^{3})$.
  - **Next attack (a-ga12s3 §R7; recommendations, nothing frozen):** (1) cheap guard first: two-engine point values of $F$ on a seeded grid in each of the 29 residual ball gap boxes — any $F\le0$ is a refutation candidate for S2 on that region and is posted at once; (2) B2b-ball under its own ADDENDUM (intersect with the frozen first-order enclosure, selftest identical on non-B2b paths, KB1/KB2-type controls on a ball tile, frozen leafcheck13 spot check, probe-price on q39/q40, production gated by G0 after finishing G0-mp for balls 1, 3, 6); (3) the 241 NOT-RUN P2 nodes under ADDENDUM B unchanged in ≤0.5 GB chunks (#75 gate: `df -B1 / ≥ 21,474,836,480`, MemAvailable ≥ 25 GB; first batch measured and posted); (4) the 10 timeout nodes at a larger timeout only under a one-line ADDENDUM, reported apart from the 1800 s tally; (5) main-chart integration (re-emit B2a leaves at each node's own lev or a frozen-checker-compatible splice; time check_tiling `main` on a gappy sub-region first; stream from compressed parts, never uncompress the 26.86 M-line union onto /); (6) small Phase C nodes on the frozen drive13 route one per chunk, q36/q39/q40-size nodes held for B2b-ball; (7) towards F2 on B-1501/P2: extend vleaf.py past 5 ambiguous peaks and run it on a full node; until then the grade stays C.
  - Record facts confirmed this run (a-ga12s3 R5): the run-14 main chart had **1003** open gap regions in 29 roots (run-13 partial_main_A2.log:1200 `gaps 1003`; "1103" appears in no record and is refuted); run-14 D-1401 split 15 sing / 5 gradient / 0 degenerate (TRUE). Record fixes (lane files not edited) in `RECORD_FIXES_run15.md`.
  - (source: `swarm/run15/adj/a-ga12s3_RULING.md`, sha256 `c5622571a68d2ba8bd7d6e010a284adcf57f4b6dce81ad3e86dcffbfa8700e59` §R1–§R7)
- **G-A12 S2 — run-14 note (superseded at the run-15 end-of-run record commit, kept for the record): OPEN-narrowed (run 14, EXP-1401, ruling a-ga12s2d); S2-part note, the entry's first Status line is unchanged.** Author route unchanged: F3/I1, conditional on P-cos. Independent V route (verifier binary `ga12s2v13` af9a107a…, frozen check_partial aefed528 / check_tiling ba7005ff):
  - **Established:**
    - Ball charts 2–12 (11 of 13) are fully tiled. Balls 3 and 6 are new in run 14 (141,289 and 188,626 leaves; 0 gaps, duplicates, unmatched or tag failures; check_tiling EXIT=0). F3/I1.
    - 28 of the 47 run-13 ball gap nodes are certified.
    - 223,162 new leaves, 0 U. Nothing refuted.
    - Coverage stays at the run-13 measurement, 93.769% ±0.054% (1 s.e.) of chart volume (94.123% of $S^3$ measure; frozen coverage.py, 200,000 samples). It was not re-measured; the frozen bound for run 14 is [0.93769, 0.93771]. Track E C/I1.
  - **Remaining (OPEN):**
    - Ball 0 quadrant 3: 0.6467 of a root in ball-0 chart units, 14 gap boxes.
    - Ball 1 quadrant 7: 0.5354 of a root in ball-1 chart units, 41 gap boxes.
    - Main chart: 1003 gap nodes in 29 roots (≈6.23% of chart volume, near $n_2=n_3$, $n_3\to0$), unchanged.
    - Root units are not comparable across charts.
  - **D-1401 (diagnostic, C/I1):** MIXED on 20 seeded main nodes.
    - 15/20 fail because the tile bound's q2 = $|K|^2-u^2$ enclosure reaches ≤ 1e-12 (`sing`).
    - 5/20 fail because the first-order gradient enclosure overestimates (low0 > 0, −G₀ > low0).
    - 0/20 are degenerate (min low0 140.45 over the corner nests).
    - Shrunken centre and corner sub-boxes meet the C condition by nesting level ≤ 7.
  - **V-C1 NOT VERIFIED, OPEN-narrowed; B-1401 NOT MET** (28/47 ball nodes; ball 0 q3 and ball 1 q7 open).
  - **Sharpest reduced problem:**
    - (a) Main: does the true zero set {$|K|^2=u^2$} of some non-G0 peak meet the 15 sing nodes, or is `sing` interval overestimation? Then, a tile bound that survives that set (or the 5 gradient-dominated nodes) within the remaining cap of 16–43 splits.
    - (b) Balls 0 and 1: the vertex-centred quadrants (V = (1,0,0,0), (1,1,0,0)) produce leaves too slowly for the 2 h job and 20 h wall.
  - **Next attack:** Phase 3 under a countersigned ADDENDUM 2 (a new sub-route, G0-gated: re-certify a frozen sample of existing C leaves, K-planted/K-true agreement, main-check rule per prereg §2b).
    1. A cheap exact-rational test of q2 = 0 against each of the 15 sing node boxes.
    2. Then a q2-zero-set split or a Taylor-model/Hessian remainder, priced on the 20 sampled nodes before production.
    3. For balls 0 and 1, fold by the vertex stabiliser symmetry, under the same G0 gate.
    4. Ask the coordinator again for one ≥16 GB serial slot for coverage.py.
  - (source: `swarm/run14/adj/a-ga12s2d_RULING.md` §3, sha256 `b9b422d9fc19…`); disk-gate deviation D-1401-disk (22 GB, below EXP-1401 Phase 0(a)'s frozen 25 GB floor; observed root free ≥ 26 GB) recorded in `RECORD_FIXES_run14.md`.
- **G-A12 S2 — run-13 note (superseded at the run-14 end-of-run record commit, kept for the record): OPEN-narrowed (run 13, EXP-1301, ruling a-ga12s2c); S2-part note, the entry's first Status line is unchanged.** Author route complete: F3/I1, conditional on P-cos (unchanged). Independent V route (run-12 verifier's own C directed-rounding binary `ga12s2v` 1db4c148… with a replay-gated driver-only node entry `ga12s2v13` af9a107a…):
  - **V-C1 NOT VERIFIED** at the 30 h wall.
  - **Certified coverage 93.769% ±0.054% (1 s.e.) of chart volume, 94.123% of $S^3$ measure** (run 12: 87.000% / 86.661%). Definition: frozen coverage.py; 200,000 uniform points in the chamber $1\ge y_1\ge y_2\ge y_3\ge0$, $\sum y_i\le1$, $y=(n_2,n_3,n_4)/n_1$, seed `v-ga12s2/coverage`; a point counts iff it lies in a C (interval-certified) leaf. Grade: Track E C/I1; the leaves themselves F3/I1.
  - Union of 28,678,014 leaves: 0 U, 0 duplicates, 0 unmatched, 0 tag failures (F3/I1). Nothing is refuted.
  - **Remaining:** 1050 listed gap nodes (state/queue.txt 69adc7e5…). main: 1003 nodes in 29 roots, 18.103 root-box units ≈ 6.23% of chart volume, at depth 22–29 near $n_2=n_3$ and $n_3\to0$, min certified $F_{lo}=1.06\times10^{-6}$; balls 0/1/3/6: 47 nodes, never scheduled (A1 starvation), ≈0.0015% of chart volume.
  - **Sharpest reduced problem:** certify $F_{lo}>0$ (hence $LB_8>0.05$) on the 1050 listed nodes; the hard core is the deep main lineages near the chamber facets.
  - **Next attack:** in the order of the ruling's §3a list. (source: `swarm/run13/adj/a-ga12s2c_RULING.md` §3, sha256 `bca60410b981…`)
- **What we know:** an *approximate* or finite-window icosahedral-like
  pattern is a separate, uncomputed question. Window counts (485/339/
  485/819 distinct positions; lattice fraction 249/1465 for irrational
  directions) are window-dependent (R = 5). Approximate/finite-window question now searched (above); exact icosahedral projection impossible ($5\nmid1152$, Task 1).
- **What would close it:** a nearest-icosahedral direction search in a
  finite window, or a stated reason it is not pursued.
- **Closed by:** EXP-1117 search (first option).
- **K2:** all-directions S1 bound certified (EXP-1118).
- **Owner:** Co-scientist task (new, small, local-cost).

### G-A13 — Are the 2-/8-mode quench outcomes transient?

- **Status/grade:** CLOSED (run 11, EXP-1114; F3 / Track E C, I1). The seed-4 2-mode state persists to $t=550$, deterministically and under annealing with $\Theta_0\in\{10^{-4},10^{-3},10^{-2}\}$, ramp 400, 3/3 replicas each. The seed-5 8-mode state is transient: it relaxes to a 2-mode state by $t=10$ (10/10 R1; verifier confirms) and never to the 6-mode. Both settle at $F_{exc}=-0.036540$, and the two end states are equivalent under a lattice symmetry plus a translation (adj-E6, residual $1.6\times10^{-15}$, ungraded). Energy ordering: 6-mode $-0.041772$ < 2-mode $-0.036540$ < 8-mode $-0.035767$, so the 2-mode is metastable at these noise levels. "2-mode" = half-max ndom 2 (a dominant pair plus 16 shell modes at 41.6%). The 6-mode half (run 12, EXP-1209, F3 / Track E C, I1; independent ETDRK4 verifier on the same binary agrees seed by seed): Of 10 independently seeded states labelled 6-mode at $T=50$, 9 keep their occupied pairs to $t=550$ and settle in the single family $F_{exc}=-0.04177187933591782$. The tenth (c005) had a 2-mode-level energy at $T=50$ ($-0.03626$). It changes at $t=70$ (20 into the continuation) and settles in the 2-mode family $-0.03653987282038073$. Every settled 6-mode state found (9 + 69 in R1, 28 in V) stays in that family to $T\ge500$. The 6-mode is persistent. A $T=50$ 6-mode label is not an end state: 6/60 and 1/30 of the noise quenches labelled 6-mode at $T=50$ end 2-mode. Scope: noise-free damped-wave continuation; annealing of the 6-mode state is untested. Record note: the run-11 '$t=10$' is continuation-relative. The first-pass (v1) continuations are void because of an anti-Hermitian roundoff defect. (Was: Open; no grade (untested).)
- **What we know:** quench seeds 4–5 (WS-C) reach 2-mode (Fexc
  $-0.036477)$ and 8-mode $(-0.035767)$ states; whether they anneal to the
  6-mode on longer runs is untested. Same question for the 6-mode
  quenches under the damped-wave dynamics (which drifts $\bar{\psi} \to +0.0025)$.
- **What would close it:** longer quenches / annealing runs from the
  2-/8-mode states.
- **Owner:** Co-scientist task / local Muse verification (small local
  runs).

### G-A14 — Barenblatt classification of the band edge: first kind at $w_6=0$ — CLOSED-scoped

- **Status/grade:** CLOSED-scoped (run 12, EXP-1204): Barenblatt **first kind** (complete similarity) for the v94 one-mode functional (l.335), $w_6=0$, any detuning, fixed-$\bar\psi$ edges. The edges are exactly $\bar\psi_{\rm edge}=\bar\psi_c-a_i(r_c-r)^{1/2}$, with onset $\bar\psi_c=u/3v$, $r_c=u^2/3v-\delta^2$, and the exponent $1/2$ is set by the scaling group $(A,u_{\rm eff},r_{\rm eff})\sim(\lambda,\lambda,\lambda^2)$. Coexistence $\rho=128/1269$, $a=\sqrt{41595}/295$; upper edge set by fcc12, $a=0.567159902448$ ($u=v=1$). Derivation [D] rung 4D grade B, I2 (outside re-derivation); U-edge constants F2/I2 (exact B/I2); fcc12 upper-edge $a=0.567159902448$ F2/I1 (AGY1 rows 3–4, run-12 x-agy1, Gemini 4 Neon). **OPEN-narrowed:** $w_6>0$ (frozen M1 bootstrap failed on the fcc12 edge, $\beta=0.501427$, CI95 $[0.500223,0.502223]$; local slopes $\to1/2$; next: derived $O(\epsilon)$ correction); Maxwell (conserved-mean) edges not classified; equal-amplitude 24-shell ansatz and mean field assumed. Trace `run12/adj/G-A14_trace.md`. (Was: ABSTAIN.)
- **What we know:** the classification was attempted as part of the
  cross-domain synthesis (S5) and could not be established from the
  available material.
- **What would close it:** a Barenblatt-type analysis of the band edge,
  or a stated reason the classification does not apply.
- **Owner:** Co-scientist task / local Muse verification (analysis, no
  simulation needed).

### G-A15 — N = 24 grid point: run in run 11 (EXP-1116) — CLOSED (weak falsifier)

- **Status/grade:** CLOSED (run 11, EXP-1116 / C-1116). The falsification check passed, and it is a weak falsifier. Track F **F3**, I1, rung 2, [C], outcome confirmed. At $N=24$ the seeded in-phase $D_4$ attractor of the WS-C task-13 model gives $\langle A\rangle=0.0776817484$, $F_{exc}=-0.0077276236$ at dt $\in\{0.02,0.01,0.005,0.0025\}$. The model is sim6 Model B with $L=\pi$, $q_0^2=8$, $r=-0.35$, $u=v=1$, $\bar\psi=-0.18$, filter $K^2<200$, $T=30$. These values are within $10^{-6}$ of $0.077682/-0.007728$ in two code-independent routes on one binary (F3, I1), so the falsification check of G-A15 passed. Why it is a weak falsifier (SCOPING, not a theorem): $K^2=4|n|^2<200$ means $|n_i|\le7$; that ball lies wholly on every grid with $N\ge16$, so $N=16\to24$ changes only aliasing and roundoff, and the check tests the code and the fixed point, not continuum resolution-independence. Not shown: noise-started dynamics, other parameters, the transient order, or any manuscript claim. (Was: NOT RUN (WS-C task 13; choice ledger: cost/benefit; N = 20 already identical to N = 8).)
- **What we know:** the attractor fixed point is identical to 6 decimals over 8 ladder runs (7 distinct points): $N\in\{8,12,16,20\}$ at dt = 0.005 and dt $\in\{0.02,0.01,0.005,0.0025\}$ at $N=16$, + 4 runs at $N=24$ (all 4 dt): 12 runs, 11 distinct points, none beyond $10^{-6}$. (The earlier notation "$N \in \{8, 12, 16, 20\} \times$ dt $\in \{0.02, 0.01, 0.005, 0.0025\}$" was wrong: two 4-point ladders, not a product grid.)
- **What would close it:** running it (a falsification check only: a
  ladder point differing from $\langle A\rangle = 0.077682$ / Fexc = $-0.007728$ by more
  than 1e-6 would falsify resolution-independence; none found in 8
  points). Met in run 11 (none found in 12 runs).
- **Source location:** the task-13 code is NOT in the repo at 64bd065: `~/workspace/research/irh/co-scientist-tasks-2026-11-10/ws-c-substrate-convergence/code/irh_models.py` sha256 `f3755b6f710053c0938e717816dbdb256097ec88f37816900a3ce45a8c2fb0f3`, plus `task2a_attractor_ladder.py` sha256 `f412e9e9d88278b097c9b4da612bd476fca0b6dddbea1f849a803b50c3f5a7c9` (local Co-scientist package files, outside the repo).
- **Owner:** Local Muse verification; done in run 11 (VM run folder `/home/hatch/workspace/vertex-ai-run/session-2026-11-22/irh-run11`, bundle `bundles/G-A15_C-1116/`). Next check for F2 (not needed for closure): one $N=24$ point on a different binary or FFT library.

### G-A16 — Model B Hermitian artifact — CLOSED (fix shipped 773cc02; §I.2 corrected on main b8a496a)

- **Status/grade:** CLOSED (run 13). The diagnosis was already closed. Closure item (a) is met by 773cc02: shipped `verification/sim6_units.py` (sha256 fd18f582…, unchanged through b8a496a) projects by default. Item (b) is met by the G-B7 §I.2 correction merged on main at b8a496a (v94 l.145, l.151: Model A and Model B first-order forms stated, damped wave for the §II.6 quenches, conserved MPFC labelled not simulated). The older "shipped sim6 file is unmodified / was NOT modified" text has been stale since 773cc02 and is superseded. This is a code/manuscript-record closure with no grade; the missing non-finite guard is tracked under R-A4c. (source: `swarm/run13/adj/a-b1_RULING.md` §3, sha256 `00f02ffaa5ef…`) Former heading (superseded): "Model B Hermitian artifact: fix verified, but the shipped sim6 file is unmodified and the manuscript's §I.2 equation still states the non-conserved form".
  - Pre-run-13-end status (superseded, kept for the record): Diagnosis CLOSED (fix verified: stable to t = 30, $\langle A\rangle = 0.077682$, $D_{4} = 1.0000$, 24/24); the file/manuscript residue is OPEN.
- **What we know:** the shipped-style Model B update grows an
  anti-Hermitian roundoff component $\times1.0142$/step to NaN by ~6000 steps
  (found independently by WS-A and WS-C). Fix: per-step Hermitian
  symmetrisation/projection, an exact no-op in exact arithmetic. All
  package Model B results use the fixed stepper. The shipped sim6 file
  was NOT modified [superseded, stale since 773cc02: see Status]. The manuscript's §I.2 equation is the non-conserved
  form (see G-B7).
- **What would close it:** (a) the shipped sim6 file carrying the fix
  (a repo change — needs Brandon's approval, it changes delivered
  artifacts); (b) the manuscript's §I.2 equation corrected (G-B7).
- **Owner:** None (closed, run 13). Was: Brandon's call (file + manuscript text).

### G-A17 — "$\delta = 0.5$ kills the ordered branch" as a plane-wide claim — CLOSED (refuted as written, corrected)

- **Status/grade:** CLOSED. Corrected statement verified, grade C
  (WS-A task 3).
- **What we know:** TRUE at the operating point $(\bar{\psi}, r) = (-0.18, -0.35)$
  — discriminant < 0, matching the manuscript'$s q_{0}^{2} = 7.5$ result — but
  FALSE plane-wide: the band persists in-window at $\delta = 0.5 (8.18$% in
  W1), shifted to deeper r. The correct statement is the shift:
  detuning shifts the band by exactly $\delta^{2}$ in r (coexistence $-0.218 \to$
  $-0.468)$.
- **What closed it:** the exact root-finding + the in-window band
  measurement. Nothing further is needed except the manuscript (if ever
  revised) stating the shift rather than the plane-wide kill.
- **Owner:** None (closed). Manuscript wording, if revised, is
  Brandon's call.

### G-A18 — Thin-wall droplet estimate as the answer — CLOSED (shown to fail; ODE value stands)

- **Status/grade:** CLOSED. Thin-wall $R_{c} = 7.38 / \Delta F* = 37.2$, grade C
  (approximation shown to fail); ODE $R_{c} = 12.57 / \Delta F* = 555$, grade B
  (Summary §2, task 4).
- **What we know:** the correlation length $\xi = 8.64$ exceeds the
  thin-wall radius, so the thin-wall separation of volume gain and
  surface cost breaks down; the amplitude-equation barrier is ~$15\times$ the thin-wall
  value; the full-field barrier (run 13) is ≈$3.2\times$ (source: `swarm/run13/adj/a-ga10_RULING.md` §6 R3, sha256 `96c3db44c144…`). The thin-wall numbers are retained as the (failed)
  approximation, not the answer.
- **What closed it:** the $\xi > R_{c}$ comparison + the exact radial-ODE
  computation. The remaining open item is the full-PDE refinement
  (G-A10), not the thin-wall question itself.
- **Owner:** None (closed).

### G-A19 — Relaxed full-field band computed: edges move ≤1 grid step, band +0.26% — CLOSED-scoped

- **Status/grade:** CLOSED-scoped (run 12, EXP-1201), F3/I1 (Track E C); F2/I1 on the decisive energies at 16 Wolfram-checked edge points (incl. both union endpoints and 2 of the 10 flip points). Relaxed full-field (v94 l.149) band, fixed $\bar\psi$, $L=\pi$, $N=16$, $q_0^2=8$, $u=v=1$, $\delta=0$, $w_6=0$, part-7c grid (82 $r$ rows × 47 $\bar\psi$ on W1), seeded competitor set (WS-A set + stripes, decorated stripe, 20-mode proxies; $A_4^*$ 20-mode not representable at $L=\pi$): **768 points, W1 rows 758/6561 = 11.5531%** (hex6-only 851/6561 = 12.9706%), vs one-mode on the same grid 756/6561 = 11.5226% (12.8639%). Two code-independent solvers (same Python binary) agree at 1209 points (all 328 edge-adjacent + 25% random) with 0 winner disagreements, max $|\Delta F|=1.94\times10^{-15}$; reproduces part 7c exactly. **The '~1%' prediction is not borne out:** relaxed and one-mode bands differ at 10 points in 10 of 82 rows, each by one 0.01 step (6 lower edges and 4 upper edges move down), band +0.26% relative. Caveats: grid choice moves the 4th digit more than relaxation does (one-mode 161×161 11.5968% vs 81×81 11.5226%); `candidates_R1.csv` column F_D4 is a metastable branch off-band (F-29). Not covered: $N=32$, $L\ne\pi$ cells, coexistence-aware relaxed band, $w_6>0$. Manuscript wording → erratum E-A19a, decision D1 (run 13, Option A): drafted on `run13/tex-errata`, merged on main at b8a496a after the EXP-1310 gate PASS (`RECORD_FIXES_run13.md`). Trace `run12/adj/G-A19_trace.md`. (Was: Open; no grade.)
- **Band record table (run 12, `run12/adj/G-A19_trace.md` §6):**

| # | definition (model; dynamics; window/grid; competitor set) | value | source | grade / status |
|---|---|---|---|---|
| 1 | v94 headline; model, window, set, grid **not stated** ("scanned plane") | 11.85% | `IRH_v94.tex` l.349 @0b7cb04 | NOT reproducible under any recorded definition; no grade |
| 2 | v94 Landau + $w_6$ term at $w_6=0$; window/set not stated | 11.90% | l.368 | NOT reproducible; no grade |
| 3 | v94 App. A "the correct 11.9%" | 11.9% | l.1006 | same as #2 |
| 4 | one-mode; fixed $\bar\psi$; W1 $\bar\psi\in[-0.6,0.2]\times r\in[-0.6,0.1]$, 161×161; {hex6,fcc12,sq4,sq8}; $\delta=0,w_6=0$ | 11.5968% (3006/25921) | WS-A `task3_report.md:43`; run 12 R1+V `onemode.log`; G-B8 | F2/I1 (G-B8, three engines); F3/I1 here |
| 5 | as #4, hex6 only | 12.9393% (3354/25921) | WS-A; R1+V `onemode.log` | F3/I1 |
| 6 | one-mode; fixed $\bar\psi$; W1 at 81×81 (part-7c grid, $\bar\psi$ computed on $[-0.38,0.08]$, 0 band points at its edges); frozen/WS-A set | 11.5226% (756/6561) | `agg_final.log` l.12; V `onemode.log` | F3/I1 |
| 7 | as #6, hex6 only | 12.8639% (844/6561) | same | F3/I1 |
| 8 | **relaxed full field (l.149)**, $N=16$, $L=\pi$; fixed $\bar\psi$; W1 81×81; frozen set (= {hex6,fcc12,0}) | **11.5531% (758/6561)** | `agg_final.log` l.9; V hybrid `compare.log`; = part 7c | **F3/I1, Track E C**; F2/I1 at 16 W edge points |
| 9 | as #8, hex6 only | 12.9706% (851/6561) | same | F3/I1 |
| 10 | one-mode; **coexistence-aware** (Maxwell, conserved $\bar\psi$, literal $k=0$ term $\tfrac12q_0^4\bar\psi^2$); W1 161×161; {full24,hex6,fcc12,sq4,sq8,U} | 11.4232% (2961/25921) | G-B8 trace §3 | F2/I1 (G-B8); depends on the $k=0$ term (E-B8a) |
| 11 | G-B8 continuous-width measures (aware / fixed) | 11.5211% / 11.6647% | G-B8 trace §2 | labelled refinement, not registered measure |
| 12 | one-mode, WS-A $w_6$ term, $w_6=0.2$, W1 | 8.36% | inventory l.202 (WS-A) | carried; v94's 8.47% not recomputable (form of $w_6$ term unstated) |
| — | relaxed **and** coexistence-aware | not computed | G-B8 next attack | OPEN |

  **Reconciliation (adjudicator arithmetic on the table):**
  - Grid effect (one-mode, 161×161 vs 81×81): $11.5968-11.5226=0.0742$ pp.
  - Relaxation effect (same 81×81 grid): $11.5531-11.5226=+0.0305$ pp.
  - Coexistence effect (one-mode, 161×161): $11.4232-11.5968=-0.1736$ pp.
  - So the grid effect is about **2.4× the relaxation effect**, and the coexistence effect is the largest of the three. Every defined band value lies in $[11.42\%,11.60\%]$ for the full competitor set; 11.85% sits 0.25 pp above the top of that range and 11.90% 0.30 pp above it. The hex-only set gives 12.86–12.97%. Four-digit band percentages are grid-defined; the robust statement is "≈11.4–11.6% depending on grid and on fixed vs conserved $\bar\psi$".
  **Which value goes in the inventory:** the like-for-like replacement of the l.349 claim ("global minimum … of the scanned plane", a fixed-$\bar\psi$ statement) is **#8, 11.55% (relaxed, fixed $\bar\psi$, W1 81×81)**, the highest-fidelity computed fixed-$\bar\psi$ value; recorded together with #4 (11.60%, one-mode, 161×161) and #10 (11.42%, coexistence-aware, which is the physically mandated construction under v94 l.163's conserved dynamics). 11.85% stays in the inventory only as the manuscript's unreproduced figure.
- **What we know:** the one-mode ansatz is 1.2% above the relaxed free
  energy at the operating point $(-0.0076323$ vs $-0.0077276)$; the band
  edges in WS-A task 3 and WS-C task 7 rest on the one-mode functional.
  The qualitative picture (detuning shift $\delta^{2}, w_{6}$ narrowing) would not
  change.
- **What would close it:** a band recomputation against relaxed
  (fully nonlinear) free energies.
- **Owner:** Co-scientist task (costed first; heavier than the one-mode
  map).

### G-A20 — No $A_{4}$* control simulated; no preregistered competitor set, no $\geq10$ seeds, no commensurate cells (Hark R4) [PARTIAL — exact-combinatorics + matched-pure-branch part VERIFIED (Track E B / Track F F1) — Batch 2 audit 2026-11-12]

- **Status/grade:** PARTIAL. The exact-combinatorics and matched-pure-branch part is VERIFIED (Track E B / Track F F1). The dynamical-competition, nucleation, and unbiased-emergence parts stay OPEN. No grade on the scope gap itself (a scope gap, not a failed claim).
- **What we know:** every simulation box is $L = \pi$ hypercubic; no $A_{4}$*
  (or 600-cell / 2O) control was simulated; no preregistered competitor
  set, no $\geq10$ seeds, no commensurate cells. $A_{4}$* is the manuscript's
  closest analytic rival (S = 12/31 vs $D_{4}$'s 64/141, margin $73/423 \approx$
  17.26%). The "Step 1.2 remains needed" citation is unlocated (see
  G-E3) — the need itself is real, the citation is not verifiable.
  **LANDED and audited 2026-11-12** (chat `e4600980-420b-41dc-8dda-67596411cec5`,
  COMPLETED; `AUDIT_batch2_2026-11-12.md`: 23 claims — 16 VERIFIED, 6
  UNVERIFIED, 1 REFUTED). The `methods.md` record is clean and fully
  verified (audit re-ran `reproduce.py`, exit 0; the 90,024-row scan table
  reproduces exactly, max abs diff 0.0). But the chat's final message
  overstates the record (D-A20-1–D-A20-7): six claims UNVERIFIED — onset
  range 0.0301–0.0434, "240 relevant wave states", fitted onset
  $0.0399 \pm 0.0003$, observed critical point $0.0329 \pm 0.0017$ / max
  0.0355, "only stable endpoint / every perturbation relaxed", "coplanar
  triplet branch to $r = -0.35$" — and one REFUTED as phrased: "the $A_4^*$
  branch does not exist on $24^4$/$28^4$ grids" (no such grids in the
  record; the branch exists in the scan, 7,765 rows). **Those final-message
  numbers must be struck from any summary of A20.** (Spot-check note:
  the onset digits do occur as raw data values in the scan/boundaries
  tables; the audit's "appear nowhere" means nowhere as stated results.)
  **2026-11-14 identity finding (material):** `matched-branches/` is **byte-identical to the Batch 2 `a20-onset/` record** — every data file matches (scan-table sha256 `da415b0c…`, same reproduction zip); `methods.md` differs only in LaTeX-delimiter style. This is a re-audit of the same record under a new task name, **not** a second independent delivery; it adds no new evidence beyond Batch 2. New in the 2026-11-14 audit: the rebuild-2 vs original-PDF check (unchanged — VERIFIED) and a fresh independent re-derivation + rerun (exit 0; 90,024-row scan max diff $0.0$). The chat-final-message numbers (onset $0.0301$–$0.0434$, $0.0399 \pm 0.0003$, $0.0329 \pm 0.0017$ / $0.0355$) remain UNVERIFIED and must be struck from any summary; the '$A_{4}^{*}$ branch does not exist on $24^{4}$/$28^{4}$ grids' phrasing remains REFUTED as phrased (branch exists in 7,765 scan rows).
- **What would close it (in part):** the candidate task "Calculate
  matched $D_{4}$ and $A_{4}$* onset branches" (Academia 2026-11-12 email) — both
  candidates on the same normalized amplitude / shell-penalty footing.
  **LANDED and audited 2026-11-12** (exact part VERIFIED; dynamical parts
  open). A full fair test (preregistered competitor set, $\geq10$ seeds,
  commensurate cells, $A_{4}$* control in a box that can hold it) is a larger
  programme item.
- **Owner:** Co-scientist task (LANDED, audited 2026-11-12) for the onset branches; the full fair test is a
  programme-scale item to be scoped and costed.

### G-A21 — F-LOCAL-1: the old '$K=6$ full study' never widened the $A_{4}^{*}$ band; genuine wider-band rerun at $|k|^2\le144$ done — CLOSED-scoped

- **Status/grade:** CLOSED-scoped (run 12, EXP-1205): the $A_4^*$ twelve-mode trap **persists** in a genuinely wider band. F2/I2 on the decisive replicate (twelve_00, full25_00; FFT solver, direct lattice sums and Wolfram 15.0 quadrature agree to ≤5.03e-17). Trap persistence was independently re-derived by an outside verifier's own relaxation: Gemini 4 Neon, run-12 x-agy2; own SBDF2/ETD1 integrators and own noise seeds; 3/3 + 1 trapped at $t=200$ (stationarity ≤1.4e-13); $E_{12}=-0.0054704400006650375$; changed-input control $\alpha=0.15$ escapes to 20 modes. Replicate count 3/3 is F3/I2 (all persistence routes on the same CPython binary). $\Delta$ vs $K=4$, new-shell power, outcome classes and Hessian are unchanged (I1). Scope: the truncated functional on the $A_4^*$ native cell with physical cap $|k|^2\le144$ ($=4K^2$ at $K=6$; shells $|k|^2=8m$, $m=1..18$; 3000 real DOF vs 660 at cap 64), $N=28$, tensor cutoff 6, $\alpha=0.1072,\beta=1.54,v=1,q_0^2=8$, solver seeds, 3 replicates/family, $t=200$.
- **What we know:** **Record correction:** the GCP '$K=6$' $A_4^*$ study kept the solver's hard-coded cap $|k|^2\le64$ (`run_native_cells.py` l.138; `run_k6.py` patches only $n=28$, `cutoff=6`); re-running it at cap 64 reproduces its trap energy to $7\times10^{-18}$, so its $A_4^*$ results are a grid/tensor-resolution check, not a band widening. With the cap genuinely raised to 144 (one-line patch at l.138): 3/3 twelve-mode runs end stationary (rhs ≤8.8e-14) with 12 occupied star modes at equal amplitude 0.1167637796922646; $E_{12}=-0.0054704400006650375$ ($\Delta$ vs $K=4$ $=-3.79091446\times10^{-9}$); the 20-mode state $E_{20}=-0.00587748806788972$ ($\Delta=-9.8924922\times10^{-10}$) stays lower by $4.0704807\times10^{-4}$; all 18 (family, replicate) outcome classes equal $K=4$ (scoped: the 'full' label was checked by occupancy, stationarity and energy); newly admitted power $1.85\times10^{-12}$ (12-mode) / $4.83\times10^{-13}$ (20-mode), almost all on shell $|k|^2=72$. Hessian at the cap-144 trap (one route, F3/I1): 3 numerical zero modes (not yet shown to be translations), then smallest positive eigenvalue 0.0118437 (×2), none below $-10^{-8}$ — numerically a strict local minimum of the truncated functional modulo 3 neutral directions, not a saddle. Not covered: caps above 144, the continuum limit, other cells, selection from noise (G-A5). Trace `run12/adj/G-A21_trace.md`. (Was: Open, no grade; trap robustness to a wider band UNVERIFIED.)
- **Outside-verifier lifts (run 12; AGY1 rows 12–13, AGY2 row 3):** DOF/shell count (3000 real DOF, 18 shells) B, I2; $E_{12}=-0.0054704400006650375$ and $E_{20}=-0.0058774880678897$ at cap 144 F2/I2 (re-evaluation on author states, x-agy1); $E_{12}$ also F2/I2 from self-built states (x-agy2). Traces `run12/adj/AGY1_GRADE_LIFTS_trace.md` §4, `run12/adj/AGY2_GRADE_LIFTS_trace.md` §4.
- **What would close it further:** see `run12/adj/G-A21_trace.md` §11 (higher cap, translation test, binary-independent stationarity).
- **Owner:** Local Muse verification (small local runs) / Co-scientist task.

### G-A22 (proposed 2026-11-17, filed) — McKay gauge-dynamics gap: v94 never derives a Yang–Mills kinetic term for $E_6$ from the tension–relaxation Lagrangian, nor Higgs representations for $E_6 \to SU(3)_C \times SU(2)_L \times U(1)_Y$ without light exotic relics

- **Status/grade:** Route (a) SCOPING (run 11, EXP-1107: mechanisms M1–M5 tested against the v94 Lagrangian, no $E_6$ $F^2$ term found; §12.7 not met, not a no-go). Route (c) **CLOSED by scope decision, patch merged**: branch `run11/g-a22-gauge-label` @08c57cd, merged into main in run-12 Phase 0 via R-TEX `run12/tex-record-fixes` (merge commit `cda11ec8929b6c6990dfe64d845f17282e1dcfca`, m-p0; `git merge-base --is-ancestor 08c57cd` true on main); no grade (a wording decision). The Higgs/exotics clause is carried as a scope note (B/I2 literature fact, unchanged). Trace `run11/adj/G-A22_trace.md`. (Was: Open; no grade.)
- **What we know:** v94 identifies $E_6$ as "the gauge algebra" by McKay identification (2T ↔ affine $E_6$) but never derives a Yang–Mills kinetic term $\frac14 F^a_{\mu\nu}F^{a\mu\nu}$ for $E_6$ from the Lagrangian. The deepest-research cross-domain synthesis (2026-11-17) finds the bridge does not exist anywhere in the literature either (scoped absence, C/I1): McKay gives a label; Kronheimer/quiver constructions give $\prod_i U(n_i)$; every $E_6$ dynamics route imports the kinetic term from elsewhere (DBI action, 11D supergravity, dilaton VEV). $E_6 \to$ SM breaking always costs Higgs representations plus light exotics or fine-tuning (B/I2).
- **What would close it:** (a) a construction of the kinetic term inside IRH's own Lagrangian, (b) an Ali-style root-sum postulate labelled as such (grade D, post-hoc), or (c) downgrading "the gauge algebra" to "the gauge-algebra label" in the manuscript.
- **Owner:** Brandon's call (construction vs scope decision); Local Muse verification (literature).

### G-A23 (proposed 2026-11-17, filed) — §III.4 $d = 4$ marginality wording + Model B label + Derrick wording

- **Status/grade:** Open; wording corrections, no grade moves follow from the fixes alone.
- **What we know:** the RG gloss ("exactly marginal," "RG-irrelevant") is contradicted by the isotropic-Lifshitz literature ($d_u = 8$, not 4; fluctuations relevant at $d = 4$, Brazovskii 1975); only tree-level scaling $\lambda^{4-d}$ survives (B/I1). The headline damped-wave equation is not Model B; "Kerr solitons" is nonstandard for Derrick.
- **What would close it:** reword §III.4 to tree-level Derrick scaling; restrict "Model B" to the conserved variant; correct the Derrick wording.
- **Owner:** Local Muse verification (manuscript edit).

### G-A24 (proposed 2026-11-17, filed) — §IX.3 Greensite misattribution + classical-substrate sentence + G-C20 overstatement

- **Status/grade:** Open; corrections + grade challenge. The §IX.3 sentence corrections are FILED in the v94 2026-11-17 patch (see G-C20); the G-C20 grade challenge is adjudicated there (B/F2 kept for the calculation recovery, D = 4 uniqueness qualified).
- **What we know:** the one-loop $n_F > n_B$ condition was attributed to [17][18] (classical clock-field papers) instead of [41][42]; "no purely classical Euclidean substrate is known…" was false as stated (Mukohyama–Uzan 2013); G-C20 "verified, $D = 4$ uniqueness" (B/F2) was overstated — at most C/I1 for the calculation as reported, with the $D = 6$ broken-SUSY qualifier (synthesis challenge; adjudication under G-C20).
- **What would close it:** the citation fix and sentence narrowing (done in the patch); the remaining wording (D = 6 qualifier) is filed in the patch.
- **Owner:** Local Muse verification (manuscript edit — done 2026-11-17).

### G-A25 (proposed 2026-11-17, filed) — §II.5 Elitzur gloss + missing citations

- **Status/grade:** Open; corrections, no grade moves follow from the fixes alone.
- **What we know:** the $(\pm1,\pm1,\pm1,\pm1)$ / $D_4$ gloss misstates Elitzur 2011 (needs the isoduality step $D_4^* \cong D_4$ and the correct vectors); Lifshitz–Petrich 1997 and Klein 2001 are uncited though directly relevant.
- **What would close it:** correct §II.5; add both citations with the Klein scope note.
- **Owner:** Local Muse verification (manuscript edit).

### G-A26 (proposed 2026-11-17, filed) — Bell disjunction incompleteness (v94:962)

- **Status/grade:** Open; wording, no grade moves follow from the fix alone.
- **What we know:** "nonlocality or superdeterminism" omits giving up realism/single outcomes (many-worlds, QBism) and retrocausality; superdeterminism is a programme proposal (Hossenfelder–Palmer 2020), not a constructed model.
- **What would close it:** complete the disjunction or justify the restriction.
- **Owner:** Local Muse verification (manuscript edit).

### G-A27 (proposed 2026-11-18, filed) — Reflection positivity of the Swift–Hohenberg propagator unanalyzed

- **Status/grade:** CLOSED-scoped (run 13, EXP-1314 / K-A, adj a-ka 2026-11-25): **not reflection positive.** (i) Disordered phase ($r>0$, $q_0^2>0$), Gaussian SH measure on $\mathbb R^4$, every reflection direction (O(4) invariance): the $n=m=1$ Osterwalder–Schrader condition $\langle\theta f,Cf\rangle\ge0$ fails. No positive Källén–Lehmann/Stieltjes form $G(s)=\int\rho(dm^2)/(s+m^2)$ exists, since $G'(s)>0$ on $[0,q_0^2)$ (`KA.no_KL`), and the reflected kernel $\hat G(k_\perp,x)=\pi e^{-\beta x}(\alpha\cos\alpha x+\beta\sin\alpha x)/(2\alpha\beta(\alpha^2+\beta^2))$, $(\alpha+i\beta)^2=q_0^2-|k_\perp|^2+i\sqrt r$, is negative at $x=\pi/\alpha$ for every $k_\perp$. Core lemmas B [MV]4K F1/I1 (Lean 4.34.0 / Mathlib 5ed2965, `verification/lean-ka/`); Fourier/residue identity and the $\epsilon,\delta$ assembly B [MV]4D F1/I1 (SymPy 1.14, Wolfram 15.0, PARI/GP 2.15.2). (ii) Relaxed $D_4$ crystal at $(r,\bar\psi)=(-0.35,-0.18)$, $u=v=1$, $q_0^2=8$, $L=\pi$: the Gaussian fluctuation measure of the lattice-regularised $F_h$ (nearest-neighbour time Laplacian) is not RP under site reflection along $e_4$ and $(1,1,0,0)/\sqrt2$ (and link reflection along $e_4$) at every tested Bloch point, with single test functions giving $\langle\theta f,Cf\rangle<0$; stable under $M$, $h\to h/2$ and cutoff. F2/I1 (two code- and binary-independent routes; the $q_\perp=0$ sector F3/I1). No continuum crystal RP claim is made either way. Consequence: reading (A) of G-C8 has no Gaussian-level OS route; the G-C8 reversal rule (K-A) did not fire. Open residue: continuum crystal RP for $H=r+(q_0^2+\Delta)^2+w$, $w$ periodic bounded; other directions and points (new gap G-A32). Traces `run13/adj/a-ka_RULING.md`, `a-ka_trace.md`.
  - Record wording (a-ka row 2a): K-A.md l.95's closing clause is to be read as "… about the disordered phase on $\mathbb R^4$, and about the crystal for the lattice-regularised $F_h$, in the tested directions" (the deliverable is not edited). (source: `swarm/run13/adj/a-ka_RULING.md` row 2a, sha256 `986b7de9c377…`)
  - Pre-run-13-end status (superseded, kept for the record): Open; no grade (unverified, not a failed claim).
- **What we know:** v94 never analyzes the pole structure of the $(q_0^2+\nabla^2)^2$ propagator for Osterwalder–Schrader reflection positivity. Higher-derivative propagators generically violate it (Arici 2018), but higher derivatives alone do not establish failure — positivity is tied to pole structure, so the gap is OPEN, not "violated". Source: Consensus IRH thread audit 2026-11-18 (verified absent by zero-hit grep of v94 and this inventory).
- **What would close it:** a pole-structure analysis of the Swift–Hohenberg propagator establishing reflection positivity, or a demonstration that it fails (with the consequence stated).
- **Owner:** Local Muse verification / Literature.

### G-A28 (proposed 2026-11-18, filed) — Lorentz-violation naturalness / percolation unaddressed

- **Status/grade:** CLOSED-scoped (negative; run 13, EXP-1315/K-B1, adj a-kb1 2026-11-25). The percolation question is overtaken. In the phonon sector of the relaxed $D_4$ crystal of the v94 $F$, Lorentz violation is not a small, suppressed effect. It is $O(1)$ at leading order: species-dependent speeds $c_L/c_T=1.731985$ (F2/I1), exactly $\sqrt3$ at one-mode order (B [MV]4D/I1), with an exactly isotropic $O(q^2)$ tensor (W(F4) invariant count equal to O(4), GAP + SymPy, B [MV]4D/I1). Direction-dependent LV enters first at $O(q^4)$ in $\omega^2$ through the single W(F4) harmonic $P_6$, with $\xi_{6,L}=-81.78\pm0.02$ and $\xi_{6,T}=27.260\pm0.008$ at p1 in lattice units (F2/I1; operating-point dependent, p2 −73.69 / 24.56). No scale separation can remove a leading-order cone mismatch. A percolation analysis of the higher LV operators was not done and is moot while the leading-order mismatch stands. Trace `run13/adj/a-kb1_RULING.md`.
  - Pre-run-13-end status (superseded, kept for the record): Open; no grade (unverified, not a failed claim).
- **What we know:** v94 never addresses whether Planck-scale Lorentz violation in the substrate percolates to low-energy observables (Collins 2004: percolates to percent level without fine-tuning) nor invokes a scale separation between the LV scale and the EFT cutoff (Belenchia 2016). Source: Consensus IRH thread audit 2026-11-18.
- **What would close it:** a percolation analysis for the substrate's LV operators, or a stated scale-separation argument with its protection quantified.
- **Owner:** Literature / Local Muse verification.

### G-A29 (proposed 2026-11-18, filed) — Emergent speed of light not derived; no RG flow for the substrate

- **Status/grade:** CLOSED-scoped (negative; run 13, EXP-1315/K-B1, adj a-kb1 2026-11-25). No common emergent speed exists for the v94 substrate as specified. The relaxed $D_4$ crystal ($L=\pi$, record point $(-0.35,-0.18)$, $u=v=1$, $q_0^2=8$, $w_6=0$) has 4 gapless γ→0 phonon branches with $z=1$ and two speeds, $c_T^2=5.332526$ (×3) and $c_L^2=15.996363$, $c_L/c_T=1.731985$ (F2/I1, Python/OpenBLAS vs Wolfram 15.0, agreement ≤2e-8). The same holds after compactifying $x_4$ on any lattice circle (F2/I1). At one-mode order $c_L^2/c_T^2=3$ exactly, independent of amplitude (B [MV]4D/I1, SymPy + Wolfram). For any stable isotropic 4D solid, $c_L^2/c_T^2=K/\mu+3/2>3/2$ (B [MV]4D/I1), so no parameter of $F$ and no RG flow that remains in the stable isotropic-solid phase reaches a common $c$. At the record damping $\gamma=1.2$ the long-wave dynamics is diffusive ($z=2$, overdamped for $q<0.15$ L / $0.26$ T). Still open (new reduced problem, not this gap): a flow out of the solid phase, a new field, or a new term in $F$. These are theory changes. Trace `run13/adj/a-kb1_RULING.md`.
  - Pre-run-13-end status (superseded, kept for the record): Open; no grade (unverified, not a failed claim).
- **What we know:** v94 derives no common emergent propagation speed from the substrate and constructs no renormalization-group flow for it (Hořava 2009; Bednik 2013 give the external mechanism, not a transfer). Distinct from G-C21 (CDT continuum UV endpoint). Source: Consensus IRH thread audit 2026-11-18.
- **What would close it:** an RG flow for the substrate with the dynamical exponent flowing to $z=1$ in the infrared and a derived common speed, or a stated replacement.
- **Owner:** Literature / Local Muse verification.

### G-A30 (proposed 2026-11-18, filed) — Causality of dispersive modes: no lightcone-support demonstration

- **Status/grade:** Open, re-scoped (run 14 EXP-1404, adj a-kbc): (a) **G-A30a** — substrate-level infinite propagation speed of the linearised v94 laws (damped plate-type, Model A, Model B; $w$ bounded periodic): reading-independent mathematics, Track F target, pass = retarded $G(t,\cdot)$ not compactly supported for every $t>0$ by two routes; a verified proof closes this half in the negative; the run-13 author demonstration stays UNVERIFIED. (b) **G-A30b** — causal support in the emergent spacetime: reading-dependent, waits on a (C) construction (H1–H3) or a substrate change (Brandon's direction); current constraint: carriers cannot be phonons of a 3D-homogeneous scalar-inertia solid stable against homogeneous strain (lemma B/F2/I1). Cutoff value is Brandon's input. (source: `swarm/run14/adj/a-kbc_RULING.md` §7, sha256 `7322cc937267…`)
  - Pass/kill (a-kbc §2 X8): Pass = "for every $t>0$, $G(t,\cdot)$ is not compactly supported (two routes)"; Kill = "$G(t_*,\cdot)$ compactly supported for some $t_*>0$"; optional strengthening = "no nonzero solution is compactly supported at two distinct times". Model A is parabolic and its ISP is expected to be the easy case; the damped plate-type law is the substantive case.
  - **G-A30a (OPEN) — sharpest reduced problem (a-kbc §6.4):** ISP for $\partial_t^2\phi+\gamma\partial_t\phi+(r+(q_0^2+\Delta)^2+w)\phi=0$, $w$ bounded periodic θ-even, γ≥0. Next attack: (i) $w=0$ by Paley–Wiener on the symbol branches $\omega_\pm(k)$; (ii) the bounded-$w$ step through a Schrödinger-type factorisation at γ=0 plus unique-continuation results for Schrödinger with bounded potentials (candidate literature to be opened, CANNOT CHECK so far).
  - **G-A30b (OPEN) — sharpest reduced problem (a-kbc §6.5):** the H3-class exclusion (lemma B/F2/I1 + X3 corollary C/F3/I1, X7 scope). Next attack is conditional and runs only if Brandon chooses to build (C): the low-energy transverse-mode dispersion of a codimension-1 $D_4$ interface at γ→0 with the cutoff kept symbolic. If Brandon chooses to change the substrate instead, G-A30b is re-posed against the new substrate.
  - Pre-run-14-end status (superseded, kept for the record): Open (run 13, EXP-1315/K-B1: author demonstration of failure, UNVERIFIED, INCOMPLETE-EVIDENCE; adj a-kb1 2026-11-25). Author claim (K-B1.md l.234–238): the Hessian symbol grows as $(q_0^2-|q|^2)^2\sim q^4$, so the v94 damped-wave operator is plate-type (principal symbol $\tau^2-|\xi|^4$, not hyperbolic). Then $\omega\sim q^2$ in the UV, group velocity is unbounded, and the full retarded response has no light-cone support at the substrate level. IR slopes $s_L=+0.91$ (e1) and $+0.956$ (T2, (1,1,1,0)) are author-only, F3/I1. The uniform-state symbol is verified only as the author's positive control. What would settle it: a verifier route for the UV statement (an analytic re-derivation or a citation of infinite propagation speed for $u_{tt}+\Delta^2u$-type operators, plus the bounded-potential perturbation), after which "fails at substrate level" can be graded. A low-energy causal-EFT statement with a cutoff stays open. Under reading (C) its relevance is undetermined.
  - Pre-run-13-end status (superseded, kept for the record): Open; no grade (unverified, not a failed claim).
- **What we know:** v94 never demonstrates that the complete retarded response of the substrate has causal (lightcone) support. A single dispersive branch always exits the lightcone (Gavassino 2024); no cancellation across branches is shown. Source: Consensus IRH thread audit 2026-11-18.
- **What would close it:** a proof that the full retarded response has causal support (e.g. via complex-momentum analyticity with all branches and residues), or a demonstration that it fails.
- **Owner:** Literature / Local Muse verification.

### G-A31 (proposed 2026-11-18, filed) — Dissipative-substrate unitarity: no account of commutator preservation

- **Status/grade:** CLOSED-scoped (run 11, 2026-11-22): UV-regulated finite periodic 4D lattice, CK quantization; quadratic sector F2/I1 [D] (two engines); $v>0$ propagator F3/I1 via Simon II.27 (secondhand restatement); gap grade F3/I1; scope limits: continuum/renormalization, cubic-only truncation, $v>0$ vacuum. Trace `run11/adj/G-A31_trace.md` (sha256 `27955cb850339fc5f152e397e56ec33f360a8da2206a4a6b092f542646bcaddd`). (Was: Open; no grade.)
- **What we know:** v94 never addresses how quantization of the dissipative substrate preserves unitarity. Naive quantum Langevin equations make canonical commutators decay exponentially (Araújo 2019).
- **What would close it:** a quantization of the substrate with preserved canonical commutators / unitarity, or a stated replacement (e.g. a non-dissipative quantization route). (Met in scope by run 11; the named scope limits stay open.)
- **Owner:** Literature / Local Muse verification.

### G-A32 (filed run 13, 2026-11-25, from G-A27 / K-A) — Continuum crystal-phase reflection positivity

- **Status/grade:** Open (filed at the run-13 end-of-run record commit from the a-ka ruling row 3(iii); no grade). (source: `swarm/run13/adj/a-ka_RULING.md` row 3(iii), sha256 `986b7de9c377…`)
- **What we know:** G-A27 is CLOSED-scoped: the disordered SH measure on $\mathbb R^4$ is not RP (grade B), and around the relaxed $D_4$ crystal the lattice-regularised $F_h$ is not RP under site reflection along $e_4$ and $(1,1,0,0)/\sqrt2$ (and link reflection along $e_4$) at the record point $(r,\bar\psi)=(-0.35,-0.18)$, $L=\pi$ (F2/I1). Nothing is inferred about the continuum crystal or untested directions such as $(1,1,1,1)/2$ and other points. The structural argument K-A.md l.92 is labelled an argument, not a theorem, and stays so.
- **Sharpest problem (adopted from author open problem 1, K-A.md l.99):** for $H=r+(q_0^2+\Delta)^2+w$ on $\mathbb R^4$, with $w\in L^\infty$ periodic and θ-even ($D_4$ crystal), prove that (RP1) fails in the continuum.
- **Proposed attack:** take transverse frequency $\lvert G\rvert\to\infty$ at fixed $t_0\approx\pi/(2\alpha)$, so that $w$ is a relative perturbation of size $O(\lVert w\rVert_\infty/\lvert G\rvert^4)$ and the free negative value of Lemma 3 survives. Also: other reflection directions and other operating points.
- **Relevance:** it matters only if reading (A) or (C) of G-C8 needs a Euclidean route (a-ka §B).
- **Owner:** Local Muse verification.

### G-A33 (filed run 14, 2026-11-28, from K-B4a / EXP-1404) — No local gauge redundancy in the v94 primitive

- **Status/grade:** Open (filed run 14 from EXP-1404 / adj a-kbc; no grade). Pass/kill per a-kbc §2 X2 (Noether second-theorem identities; global invariances incl. superposition / $\ker H$ shifts are not a kill). Reading-independent; not a no-go for emergent gauge fields. (source: `swarm/run14/adj/a-kbc_RULING.md` §7, §2 X2, sha256 `7322cc937267…`)
- **What we know:** K-B4 (G-C8 memo, run-14 agenda) was re-scoped in run 14 into K-B4a/b/c (this entry, G-A34, G-A35). Statement (a-kbc X2): under H6a, the Euler–Lagrange expression $E[\psi]=\delta F/\delta\psi$ of the v94 functional, and each of the three v94 evolution laws (damped wave, Model A, Model B) regarded as a single scalar PDE $P[\psi]=0$, satisfy no nontrivial Noether identity (no total differential operator $\mathcal D\ne0$ with $\mathcal D(E[\psi])\equiv0$, respectively $\mathcal D(P[\psi])\equiv0$, off-shell). Cover $v\neq0$ (record $v=1$) and state the linear case $u=v=0$ separately. The author's point-symmetry-algebra criterion was rejected as neither sufficient nor necessary (X2).
- **What would close it:** Pass — (P1) a written proof of the no-identity statement for $E$ and each $P$ (expected route: normal/Kovalevskaya form, principal symbol $|\xi|^4\ne0$, highest $t$-derivative solvable, so the leading jet is free and $\mathcal D=0$), plus (P2) a second, code- and binary-independent route for F2. Kill — an explicit $\mathcal D\ne0$ with $\mathcal D(E)\equiv0$ (or $\mathcal D(P)\equiv0$) verified symbolically. Global invariances (Euclidean motions, field-space symmetries, superposition / $\ker H$ shifts) are explicitly not a kill. The Noether-second-theorem source must be opened before use (theorem number CANNOT CHECK).
- **Next attack (a-kbc §6.1):** normal-form / free-leading-jet proof, then a jet-space CAS check in two binary-independent engines; ≤1 core, minutes.
- **Owner:** Local Muse verification.

### G-A34 (filed run 14, 2026-11-28, from K-B4b / EXP-1404) — Elasticity ↔ tensor-gauge (fracton) dual of the relaxed $D_4$ crystal in $d=4$

- **Status/grade:** Open (filed run 14; no grade). Type (abelian, noncompact) reading-independent where the dual applies; applicability needs inertial physical time and γ→0 (H2a). $d=4$ source CANNOT CHECK; next attack a-kbc §6.2. (source: `swarm/run14/adj/a-kbc_RULING.md` §7, sha256 `7322cc937267…`)
- **What we know:** a-kbc §2 X4: the type of an elasticity (fracton) dual — abelian, noncompact — is reading-independent wherever the duality applies (Pretko–Radzihovsky 2018 2D, quoted; 3D per the Pai–Pretko abstract; $d=4$ CANNOT CHECK). Its applicability (inertial physical time, γ→0, crystal elasticity in the low-energy sector) is reading-dependent (H2). Against the ToE-bar wording ("no local non-abelian gauge invariance … beyond the elasticity sector"), an abelian dual is no counterexample.
- **What would close it:** the general solution of $\partial_i\sigma_{ij}=0$ for symmetric $\sigma$ in $d=4$ via the elasticity incompatibility complex (a rank-4 potential with Riemann-type symmetries, 20 components in $d=4$), the dual gauge transformation and Gauss law, and a count of gapless dual modes against K-B1's four phonons, by exact index algebra in two engines.
- **Next attack (a-kbc §6.2):** open the Pai–Pretko 1804.01536 body (3D) first, then the $d=4$ index algebra in two engines.
- **Owner:** Literature / Local Muse verification.

### G-A35 (filed run 14, 2026-11-28, from K-B4c / EXP-1404) — Emergent compact non-abelian gauge field (T2.1) under the working reading

- **Status/grade:** Open (filed run 14; no grade). Reduced problem: continuous vs finite holonomy of the $D_4$-crystal defect sectors under H6a (a-kbc §6.3). Any new-field escape (H6b) is Brandon's call. (source: `swarm/run14/adj/a-kbc_RULING.md` §7, sha256 `7322cc937267…`)
- **What we know:** the emergent non-abelian gauge question is reading-dependent (H1–H3; a-kbc §4). Under H6a the primitive has no fermion or gauge field; any carrier is emergent or an H6b theory change.
- **Sharpest reduced problem (a-kbc §6.3):** classify the holonomy carried by the defects of the relaxed $D_4$ crystal under H6a — translational dislocations ($\pi_1=\mathbb Z^4$, abelian; v94 l.709) and rotational/disclination holonomy (a finite subgroup of the point group, W(F4)-related, non-abelian but discrete), per phase (v94 l.709 sheets vs l.766 point solitons). Does any low-energy defect sector carry a continuous non-abelian holonomy group? A finite holonomy group gives discrete gauge structure, not a gapless Yang–Mills field.
- **What would close it:** a Track F classification with hypotheses, proof and counterexample search (SCOPING until then); the Weinberg–Witten body to be opened before any spin-1 claim.
- **Owner:** Local Muse verification (Track F classification); any H6b escape is Brandon's call.

## Group B — Substrate models and dynamics convergence

Manuscript sections: §I.1–I.3 (substrate, dynamics, conserved Model B),
§II (selection). Tasks: WS-C 7+13. Cross-cutting: Hark F1/F2/F4, guide
§8.2, §8.3 (B1).

### G-B1 — The reference $\bar{\psi}$-drift value 8.3e-17 is not re-measured at full precision

- **Status/grade:** CLOSED (part 7c, F3/I1): full-precision re-measurement of the unprojected shipped sim6 run (Model B, dt=0.005, t=7.5): exact rational drift $-1463/2^{70}\approx-1.24\times10^{-18}$ (ifftn roundoff); fsum/np.mean drift 0.0; Fourier $\bar\psi$ exact. The reference 8.3e-17 is **not reproduced**. Its origin ($3$ ulp of 0.18) is a hypothesis. Preregistered claim 'exact drift = 0' FAILED (exact value above). The part-7 record's "CLOSED F2" claim is retired (superseded; see the part-7b note). Audited rung 2. Trace `run10p7c/adj/G-B1_trace.md`. (Was: PARTIAL, grade C (WS-C task 13, C2.5 conservation leg).)
- **What we know:** best measurement 1.1e-15 at t = 7.5 (projection on),
  one order coarser than the reference 8.3e-17; P5 (< 1e-12) PASS with
  drift 1.58e-15 at t = 30. The unprojected run's drift is 0.0 even at
  t = 27 (k = 0 mode exactly conserved; blow-up is in the anti-Hermitian
  sector). [Part-7c check owed: the shipped Model B run overflows to NaN by t=30 (v3); this "t = 27" note has not been checked against the NaN onset.] Projection costs ~1e-15 of conservation and buys stability
  to t = 30.
- **What would close it:** a full-precision re-measurement of the
  *unprojected* shipped sim6 run'$s \bar{\psi}$ drift at t = 7.5, to settle whether
  the reference 8.3e-17 is reproduced (guide §12 Q5).
- **Owner:** Local Muse verification (small local run).

### G-B2 — F4 provenance gap: task2d / make_figures (T = 0.5/1.0 rows not regenerable)

- **Status/grade:** PROVENANCE GAP (numbers stand). Hark F4 VERIFIED by
  the reviewer's own re-run.
- **Record note (run 13 end-of-run record commit; Status line unchanged, since no adjudicated ruling closes this entry):** the Owner text "Brandon's call (offered in the Hark review; not done)" is stale. The artifact fix landed in run 12 (EXP-1200 R-CODE): 1baf0ea (task2d_transient.py loops over T=(5,0.5,1.0)), b5bfbeb and 3c4e08c (err_vs_Astar / err_vs_ref for T≠5). v-art (run 13, R-3) re-ran `task2d_transient.py` at 782a555 cleanly (12 data rows, 0 diffs excluding seconds against the shipped CSV) and `make_figures.py` (EXIT=0); that re-run is the repo's own script, so it is F3. Closing the entry is for a later adjudication. (sources: `swarm/run13/v-art/V_REPORT.md` sha256 `47ec60cee714…`, `swarm/run13/w-art/REPORT.md` sha256 `07824dccd93b…`; commits verified in main with `git merge-base --is-ancestor`)
- **What we know:** `task2d_transient.py` runs T = 5 only and overwrites
  the CSV with mode `'w'`; the shipped CSV's T = 0.5/1.0 rows carry
  `seconds=0` (not produced by this script); `make_figures.py` line 85
  filters `r["T"] == "0.5"` and line 88 indexes `err[-1]` — after a clean
  task2d re-run it crashes (`IndexError` at line 88). The numbers stand
  (shipped T = 0.5 rows match Hark's regenerated values exactly;
  $p \approx 0.95$ stands). This breaks guide §9 as written (the guide is
  corrected; the scripts are not).
- **What would close it:** ship the T = 0.5/1.0 rows or regenerate them
  in-script — a fix to the workstream artifacts.
- **Owner:** **Brandon's call** (offered in the Hark review; not done).
  Not closable by the programme alone.

### G-B3 — F2 lock-metric defect (ill-defined for partial patterns)

- **Status/grade:** DEFECT, minor (Hark F2 VERIFIED by code reading).
  Numbers stand; no load-bearing conclusion rests on the sub-pattern
  lock value.
- **Record note (run 13 end-of-run record commit; Status line unchanged, since no adjudicated ruling closes this entry):** the Owner text "Brandon's call (offered; not done)" is stale. The fix to `d4model.analyze` (lock over active triads only) landed in run 12 as 9dfe0b5 (EXP-1200 R-CODE item 2), and run 13 merged ef5f2ee (T-B3 docstring) and eadeb42 (T-L167: `make_analyzer` active-triad lock) on main via e03fe00 after v-art VERIFIED. Open tooling items (v-art R-6, R-7): `verification/sim6_units.py` `analyze` l.62–63 still averages over all triads with no active restriction and no empty/zero-state guard (same defect, unfixed); an absolute floor `mag > max(0.5·max, c·A*)`, $c=10^{-3}$, is recommended and needs coordinator countersign before any run; the shipped ws-c `results/*.csv` `lock` columns remain the old metric (the README says so). (sources: `swarm/run13/v-art/V_REPORT.md` sha256 `47ec60cee714…`, `swarm/run13/w-art/REPORT.md` sha256 `07824dccd93b…`; commits verified in main with `git merge-base --is-ancestor`)
- **What we know:** `d4model.analyze` averages cos S over all 32 triads
  including roundoff modes, so the metric is platform-dependent for
  partial patterns (hex6 0.304 / 0.455 vs shipped 1.000). The fix
  (restrict to triads with all three modes active; `active_lock` gives
  1.000 for hex6/fcc12/full) is correct.
- **What would close it:** applying the fix to `d4model.analyze` — a
  change to the workstream code.
- **Owner:** **Brandon's call** (offered; not done).

### G-B4 — WS-A task-1 JSON provenance gap (extra fields from another script revision)

- **Status/grade:** PROVENANCE GAP, minor (numbers stand). Hark §1
  VERIFIED by the reviewer's own re-run.
- **Record note (run 13 end-of-run record commit; Status line unchanged, since no adjudicated ruling closes this entry):** the Owner text "Brandon's call (offered; not done)" is stale. The re-ship landed in run 12 as ea2c452 (task1_projections.json from the current script; shipped file kept with a revision note), and run 13 merged d0bdac2 (T-B4 README) on main via e03fe00. v-art R-4: JSON byte-identity is CONFIRMED on the VM env (numpy 2.4.6) but NOT byte-identical in a local numpy 1.26.4 env (gauge-only diffs); the 14 fields are CONFIRMED exactly. Byte-identity is therefore env-specific (compare gauge-invariant fields instead). (sources: `swarm/run13/v-art/V_REPORT.md` sha256 `47ec60cee714…`, `swarm/run13/w-art/REPORT.md` sha256 `07824dccd93b…`; commits verified in main with `git merge-base --is-ancestor`)
- **What we know:** the shipped JSON carries `n_distinct_positions` /
  `max_multiplicity`, which the shipped script does not write — it came
  from another script revision. Hark's "different lattice basis" did NOT
  reproduce in the reviewer's env (NumPy 2.4.6 vs 2.5.4) —
  environment-dependent, no number changes.
- **What would close it:** re-ship the JSON from the current script or
  record the revision.
- **Owner:** **Brandon's call** (offered; not done).

### G-B5 — Hoy [40] Lennard-Jones MD leg of C1.6: NOT RUN

- **Status/grade:** NOT RUN (abstention A5, WS-C task 7).
- **What we know:** C1.6 ("Landau + LJ corroborate the winner") rests on
  the manuscript-reported Hoy result for its LJ leg; the re-simulation
  was not attempted. The S4 split verdict (combinatorial PASS, scope
  FAIL) stands without it.
- **What would close it:** a re-simulation of the Hoy LJ-MD result, or
  a stated decision to take it as manuscript-reported.
- **Owner:** Co-scientist task / local Muse verification (costed first).

### G-B6 — Lean re-verification of the new WS-C claims — CLOSED-scoped (run 13, EXP-1304 + EXP-1313)

- **Status/grade:** CLOSED-scoped (run 13, EXP-1304 + EXP-1313): all 23 Lean-able WS-C/v94 shell-combinatorics and $a_0$/CFL claims C01–C23 are Lean 4.34.0 kernel theorems (Mathlib 5ed2965, axioms ⊆ {propext, Classical.choice, Quot.sound}), fresh-rebuilt and leanchecker-replayed by a separate verifier, with $N=24$, $T=192$, $Q=3384$, $H=911040$, $S=64/141$ and $S_{D_4}/S_{A_4^*}=496/423$ matched by two independent Python enumerations; no printed value is false. Grade B [MV]4K F1/I1 per claim (same model family), with C11 closed via the verifier's dual-shell supplement, C17 under the unprinted reading of $H$ as ordered zero-sum 6-tuples, C21 conditional only on the l.505 reading of the eq. (7) prefactor $\Delta t^2\,2J/(4M_*a_0^2)$ — its former condition (i) is settled by N7: the printed bracket's supremum is kernel-proved to be 32 ($\sum_{\alpha\in\Phi_{D_4}}(1-\cos(k\cdot\alpha))\le32$ for all $k\in\mathbb R^4$, attained at $k=(0,0,\pi,\pi)$; `N7.hbr_discharged`, `N7.C21_sin2_unconditional`; B [MV]4K F1/I1, EXP-1313, matching the "exactly 32" sentence at v94 l.478 and the l.505 bracket) — and C23 under an unprinted $D_4/\Psi$ convention. N1–N6 and N9 are simulation, float or interpretive (not Lean-able), and N8 is out of scope; N7 is CLOSED. Files: `verification/lean-gb6/` (incl. the run-13 N7 files; `MANIFEST.sha256`, `sha256sum -c` OK). (source: `swarm/run13/adj/a-n7_RULING.md` §5, sha256 `858c24211984…`); supersedes the a-gb6 draft (source: `swarm/run13/adj/a-gb6_RULING.md`, sha256 `ecb6b4db2333…`)
  - Recorded follow-up (a-gb6): there is no failing perturbed control for the C16 analytic part (`C16_Psi_max_iff`), for C23, or for the C11 dual supplement; adding these three controls is a follow-up, not a grade change.
  - Pre-run-13-end status (superseded, kept for the record): NOT RUN (abstention, WS-C task 7).
- **What we know:** no Lean work was done in this programme; the WS-C
  claims are simulation/exact-computation claims (Track E C / Track F
  F2–F3), not kernel claims.
- **What would close it:** a Lean formalization of the WS-C claims that
  admit one (e.g. the shell combinatorics, the $a_{0}$/CFL identities).
  Note: this is GGHV-programme-adjacent work, not IRH work; it competes
  for the same Lean capacity.
- **Owner:** Local Muse verification (Lean; scoped and costed first).

### G-B7 — Manuscript §I.2 is internally inconsistent (non-conserved RHS vs conserved requirement)

- **Status/grade:** CLOSED (run 13, D4; merged on main b8a496a after EXP-1310 gate PASS). SUBSTANTIATED on the manuscript text (Hark B1). No grade (a manuscript-text finding, not a computation). (source: `swarm/run13/adj/a-b1_RULING.md` §3, consequential record fix, sha256 `00f02ffaa5ef…`)
  - Pre-run-13-end status (superseded, kept for the record): correction DRAFTED on `run13/tex-errata` (decision D4, run 13, 2026-11-24); CLOSED on merge after the deepest-research gate. SUBSTANTIATED on the manuscript text (Hark B1). No grade (a manuscript-text finding, not a computation).
- **What we know:** §I.2 (lines 185–191) states the dynamical equation
  as $\partial^{2}_{t}\psi + \gamma\partial_{t}\psi = **-\delta F/\delta\psi$** — a damped wave equation with a
  NON-conserved right-hand side — and §I.3 (lines 215–219) then derives
  that conserved dynamics is a requirement, citing Model B
  $\partial_{t}\psi = \nabla^{2}(\delta F/\delta\psi)$ preserving the mean to 8.3e-17. The manuscript's own
  §I.2 is therefore internally inconsistent: its stated equation is not
  the conserved dynamics its simulations use. The conserved-MPFC form
  $\partial^{2}_{t}\psi + \gamma\partial_{t}\psi = \nabla^{2}\delta F/\delta\psi$ appears in NEITHER the manuscript nor the
  package. Hark's citation "REVISION_PLAN 1.1" is unlocated (see G-E3)
  — the substance stands on the manuscript text; the citation does not.
- **What would close it:** a manuscript correction stating the
  conserved-MPFC form (or the Model B form actually simulated).
- **Run 13 (decision D4, EXP-1300):** Record fact: run 12 left **no adjudicator-recommended option set** for G-B7. No G-B7 trace exists; `grep -rl G-B7 ~/workspace/swarm/run12` lists 23 files, none an adjudication of G-B7, and the only option/recommend lines are `STATE.md:19` ("G-B7 (manuscript §I.2 — prepare options)", a run-13 queue candidate) and `w-lit/SEARCH_G-E2_E3.md:35` (G-E3 citations). The VM run-12 folder (10 files) has one such line, `RUN12_REPORT.md:147` "7. G-B7: the prepared options.", but no options were written. Coordinator decision: take this entry's own "Model B form actually simulated" branch. Package code at 782a555 (git grep, `record/rec13/logs/grep_dyn.log`): conserved Model B $\partial_t\psi=\nabla^2(\delta F/\delta\psi)$, semi-implicit, `verification/sim6_units.py:88,97` (also `verification/ws-a/d4model.py:233,241`, `verification/ws-c/code/irh_models.py:204,221`); non-conserved Model A $\partial_t\psi=-\delta F/\delta\psi$, `sim6_units.py:89,99` (both in `test_attractor`, l.73, called l.135–138: the §II.8 tests); and the **non-conserved** damped wave $\partial^{2}_{t}\psi+\gamma\partial_{t}\psi=-\delta F/\delta\psi$ for the §II.6 quenches, `sim6_units.py:120` (RK4 `test_quench`, l.107, called l.140–141) and `verification/sim7_fairtest.py:69–70` (semi-implicit). The conserved-MPFC form has 0 `mpfc` hits in `verification/`. The drafted §I.2 text (v94 l.145 and l.151; same lines in `v94-external`) states the three simulated forms and gives the conserved MPFC only as the inertial generalisation, labelled not simulated. Line note: at 782a555 v94 §I.2 is l.141–151 and the conserved requirement is l.163; the "lines 185–191" / "215–219" above do not match v94.
- **Owner:** decided by the Dragon coordinator (D4) under Brandon's 2026-11-22 full delegation; next step is the deepest-research gate, then the merge (Local Muse verification). Was: **Brandon's call** (manuscript text), not closable by the programme.

### G-B8 — Common-tangent diagram constructed (one-mode, literal $k=0$ term) — CLOSED-scoped

- **Status/grade:** CLOSED-scoped (run 12, EXP-1203), F2/I1. Common-tangent (conserved-$\bar\psi$) construction for the v94 one-mode functional (l.335) with the uniform part taken literally from l.149, incl. the $k=0$ term $\tfrac12q_0^4\bar\psi^2$ ($q_0^4=64$); $\delta=0$, $w_6=0$, $u=v=1$, mean field. The known point $r_{coex}=-0.217984$ is the **fixed-$\bar\psi$** equal-energy point, exactly $-138311/634500$ (I2: outside re-derivation, Gemini 4 Neon, run-12 x-agy1); at that $r$, $\bar\psi=-0.18$ lies inside the U|$D_4$ two-phase interval $[-0.180683,-0.179314]$, and pure $D_4$ at $\bar\psi=-0.18$ requires $r<r_M=-0.219465523$. At $r=-0.35$: U|$D_4$ $[-0.239107,-0.237217]$ (I2, x-agy1), $D_4$|fcc12 $[-0.135948,-0.135058]$, fcc12|hex6 $[-0.112820,-0.111808]$, hex6|sq4 $[0.290574,0.292614]$. Coexistence-aware W1 band 2961/25921 = 11.4232% vs fixed-$\bar\psi$ 3006/25921 = 11.5968% (aware ⊂ fixed; 644 edges agree across two engines to $10^{-16}$; a third algorithm verifies 13/13). **Convention dependence:** the coexistence-aware band relies on the $k=0$ $q_0^4$ term; without it the uniform state (locally convex, $f_U''=+0.107$ at $\bar\psi=-0.18$) loses to a common tangent and the band is empty. Not covered: relaxed functional, grid-tolerance sensitivity of the count. Related erratum: l.374 baseline E-B8a, decision D2 (run 13, Option A record fix: the literal l.149 value $1.0333364$ at $r=-0.35$, $\bar\psi=-0.18$, $u=v=1$, $q_0^2=8$), drafted on `run13/tex-errata` at v94 l.374, 393, 794, 797 (both texts), merged on main at b8a496a after the EXP-1310 gate PASS; see `RECORD_FIXES_run13.md`. Trace `run12/adj/G-B8_trace.md`. (Was: fixed-$\bar\psi$ only.)
- **What we know:** the package does fixed-$\bar{\psi}$ minimisation everywhere
  (WS-A task 3, WS-C task 7); no coexistence-aware common-tangent
  construction was done.
- **What would close it:** a common-tangent construction at coexistence
  $(r_{coex} = -0.217984$ at $\bar{\psi} = -0.18$ is known from two independent routes).
- **Owner:** Co-scientist task (new, analysis + small computation).

### G-B9 — Near-melting scope transfer (S4): combinatorial transfer PASSES, scope transfer FAILS — CLOSED as a split verdict

- **Status/grade:** CLOSED. Split verdict, grade C (WS-C task 7, C1.6).
- **What we know:** the S-criterion's combinatorial selection transfer
  $(3D\to4D)$ PASSES; the near-melting equilibrium scope transfer FAILS — a
  scope restriction, not a defect. The LJ$\to$field transportability audit
  likewise finds NOT transport (LJ carries an irreducible sC-component:
  particle identity, pair potential); independent corroboration only.
- **What closed it:** the split verdict itself, recorded with its scope.
  Nothing further is needed; the restriction must be cited whenever the
  transfer is invoked.
- **Owner:** None (closed).

---

## Group C — Frameworks, rivals, constants, and gravity

Manuscript sections: §V (3D validation, defects), §VII (retractions),
§VIII (selection principle), §IX.2–IX.4 (modelling decisions, external
structure, restarts). Tasks: WS-D 8, 9, 10, 12; WS-E 14 (map). Also the
torus-node comparison §7.3.

### G-C1 — No framework derives signature + Einstein + diffeomorphism invariance + SM gauge + a confirmed prediction together

- **Status/grade:** Survey COMPLETE as a draft (WS-D task 8, grade C);
  the physics gap itself is OPEN.
- **What we know:** each framework derives/postulates a different subset
  and fails, is silent, or is untested on at least one other. CDT has
  the strongest *derived* emergence result; causal sets have the only
  prediction-in-advance (Sorkin $1997 \Lambda \sim 10^{-120}$, pre-1998); LQG's
  sharpest derived result is kinematic; AdS/CFT is unproved; asymptotic
  safety's fixed point is truncation-only evidence; GFT's
  condensate-as-GR-geometry step is unestablished. IRH is narrowest and
  most checked at the geometric level (Grade A carried) while its gravity
  side is open or retracted by its own Part IX.
- **What would close it:** a derivation (by any framework, IRH included)
  of all four at once. The survey being complete does not close the
  physics gap — it only records exactly where every framework stands.
- **Owner:** Literature / external (a derivation, not a computation).
  The torus-node paper is a new candidate for the comparison (see G-C14).

### G-C2 — Lorentzian signature mechanism (IX.3.1)

- **Status/grade:** OPEN (repo register). Transfers FAIL (WS-D tasks 8,
  9, 12, Bartha S4).
- **What we know:** published routes [17][18] need a 1-loop effective
  potential with more fermionic than bosonic DOF (Greensite [41],
  Carlini–Greensite [42]). No purely classical Euclidean substrate is
  known to work. Greensite transfer into IRH FAILS (quantised phase
  field, one-loop potential, fermion dominance all in the Negative
  Analogy); Mukohyama–Uzan/Kehayias clock-field transfer FAILS (clock
  field, fine-tuned coupling, Galileon-not-GR gravity). "Dynamical
  signature $\Rightarrow$ IRH reading (A)" FAILS for v93.1 (fermion-dominant loop
  absent from a single real scalar).
- **What would close it:** a signature mechanism stated for IRH's single
  classical scalar substrate, or a stated replacement; deciding §IX.2
  (G-C8) is a prerequisite for any signature comparison (task 12, D7).
- **Owner:** Co-scientist task (new) / literature / external.

### G-C3 — Einstein field equations (IX.3.2)

- **Status/grade:** OPEN (repo register). Transfers FAIL (WS-D tasks 8,
  9, 12, Bartha S4).
- **What we know:** beyond analog gravity [16]: diffeomorphism
  invariance, Bianchi identity, universal coupling to conserved
  stress-energy, two transverse-traceless graviton polarizations. Analog
  models give effective curvature, not GR [19]. "Jacobson $\Rightarrow$ IRH
  transport" FAILS / NOT ESTABLISHED (thermodynamic premises $S \propto A$,
  $\delta Q = T$ dS, local equilibrium have no positive analogue in IRH).
  IRH v93.1's own Part VII retraction stands, confirmed against
  Barceló–Liberati–Visser 2011 and Sindoni 2012.
- **What would close it:** a derivation of the Einstein equations (with
  diffeomorphism invariance and the two TT polarizations) from the IRH
  substrate, or a stated replacement.
- **Owner:** Co-scientist task (new) / literature / external. This is
  also task 15's blocker B3 (see G-D4).

### G-C4 — QM beyond single-particle envelopes (IX.3.3): a boundary, not a gap — RECORDED

- **Status/grade:** OPEN in the register as an acknowledged boundary.
  Not counted as a closable gap.
- **What we know:** entanglement / Bell-violating correlations from a
  classical substrate require nonlocality or superdeterminism [38].
  The manuscript itself frames it as a boundary.
- **What would close it:** nothing within the programme — a boundary is
  recorded, not closed. Any future claim to cross it needs a stated
  mechanism (nonlocality or superdeterminism) and is a programme-scale
  decision.
- **Owner:** None (recorded boundary).

### G-C5 — Monopole resolution (IX.3.4 / §V.3)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; relic-density ABSTAIN replaced); derived (F3/I1; Track E C/I1): for compact semisimple $G$, $\pi_2(G/H)\cong\ker(\pi_1H\to\pi_1G)\supseteq\mathbb Z$ whenever $H$ keeps a $U(1)$, so v94 l.748's "breaking pattern avoiding the relevant topology" is excluded for every SM-final $E_6$ chain (consistent with v94 l.746; not valid for non-semisimple $G$, e.g. $SU(2)\times U(1)_Y\to U(1)_{\rm em}$). Remaining remedies: inflationary dilution, suppression by a strongly first-order transition (Preskill 1979), transient $U(1)_{\rm em}$ breaking (Langacker–Pi 1980); identifying v94's substrate transition with $E_6$ breaking is HYPOTHESIS, not stated. Relic number reduced to ($T_c$ in physical units via G-C8, remedy), target MACRO $<1.4\times10^{-16}\,\mathrm{cm^{-2}s^{-1}sr^{-1}}$ (90% CL); author input needed for $T_c$ and the remedy. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): OPEN (repo register); ABSTAIN on any relic-density number (WS-E task 15, C5).
- **What we know:** §V.3 (lines 1086–1090) names the standard
  resolution — "inflationary dilution, or a breaking pattern avoiding
  the relevant topology" — but derives neither. VI.7 predicts monopoles,
  not their absence. No photon/baryon coupling is stated, so no
  relic-density number can be derived.
- **What would close it:** a stated dilution factor or breaking pattern
  turning the named resolution into a relic-density prediction (task 15
  requirements list, item 9).
- **Owner:** Brandon's call (manuscript: state the mechanism$) \to$
  Co-scientist task (forward-model it once stated).

### G-C6 — $E_{6}$ breaking pattern and Higgs sector (IX.4.1): not derived at all

- **Status/grade:** OPEN (repo register). No grade (unattempted).
- **What we know:** the $E_{6}$ identification via 2T/McKay is mathematics
  grade A (carried); the physical reading is grade D (Hark F6 — see
  Summary §0.1). "IRH'$s E_{6}$ identification derives coupling values / $\alpha$"
  FAILED (WS-D task 9, F4): no breaking pattern, no RG running (§IX.4).
- **What would close it:** a breaking pattern and Higgs sector derived
  (or a stated reason they are out of scope for v93.1).
- **Owner:** Co-scientist task (new, programme-scale) / literature.

### G-C7 — Higgs VEV, $A_{3}$ resonance mass and widths, CKM mixing (IX.4.2): clean restart

- **Status/grade:** OPEN (repo register). No grade (unattempted).
- **What we know:** "Nothing from the prior calculations is carried
  forward (computed in an excluded framework, with independent arithmetic
  errors)."
- **What would close it:** a clean-restart computation of the VEV, $A_{3}$
  mass/widths, and CKM mixing in the v93.1 framework.
- **Owner:** Co-scientist task (new, programme-scale).

### G-C8 — The dimensional assignment (IX.2.1): reading (B) DECIDED 2026-11-25 by delegation, REVERSED the same day; (C) is the working reading, no construction

- **Status/grade:** OPEN — decided, then reversed (run 13). DECIDED 2026-11-25 ~05:45 CST by Dragon under Brandon's explicit delegation: reading (B) (four spatial dimensions, $t$ physical, one direction compactified, Lorentz invariance from $D_4$-crystal phonons); memo `programme/G-C8_DECISION_2026-11-25.md`, copied verbatim from `swarm/run14/G-C8_DECISION.md`, sha256 `6073322da2cc27b883b064005e029754ba4bc5b7385ef0ba7da6ac1e7c45f7d3`. REVERSED the same day: the memo's pre-registered K-B1 trigger FIRES (run 13 EXP-1315, ruling a-kb1, board #182; B / Track F F2 / I1, scoped): after compactification the $m=0$ sector keeps four Goldstones at two speeds, $c_L/c_T=1.731985$ (exactly $\sqrt3$ at one-mode order), not gapped and not decoupled, and for any stable isotropic 4D solid $c_L^2/c_T^2=K/\mu+3/2$, so no common $c$ without a mechanical instability. Consequence per the memo: (B) dropped; (C) ("spacetime emergent from defect dynamics", v94 l.947; run-14 record fix R3, a-kbc X1: l.948 is `\end{itemize}`) is the working reading, with no construction; (A) not reinstated (K-A did not fire: G-A27 CLOSED-scoped, not reflection positive, ruling a-ka). Programme direction (build (C) or change the substrate), any theory change, and the fate of run-14 items K-B2–K-B4 are pending Brandon [run-14 update: K-B2–K-B4 were ruled in EXP-1404 by a-kbc, see the run-14 sub-bullets below; programme direction stays Brandon's]. v94 §IX.2 is not edited (deepest-research gate); status-note candidates are in `programme/RUN13_MANUSCRIPT_NOTES.md`. (source: `swarm/run13/adj/a-kb1_RULING.md` §5, sha256 `f8df06b8dfdd…`); (source: `swarm/run13/adj/a-ka_RULING.md` row 4, sha256 `986b7de9c377…`)
  - Scope as fired (a-kb1 §5): (a) the v94 $F$ as frozen, $u=v=1$, $q_0^2=8$, $w_6=0$ computed; the stable $D_4$-crystal regime through the exact inequality, three points numerically; $w_6\ne0$ argued, not computed. (b) Linearised Hessian dynamics in the γ→0 limit; non-conserved on both sides, conserved/MPFC verifier-only (F3/I1). (c) Lattice-translation circles ($e_4$, root, $n=1..4$) and the $S^1/\mathbb Z_2$ mirror orbifold (verifier-only). Escapes, all outside the frozen theory or the K-B1 scope: a mechanically unstable crystal ($K<0$); twist groups and non-lattice radii (K-B2 territory); new fields or terms in $F$; a non-solid 3D phase. See G-A28, G-A29 (CLOSED-scoped, negative) and G-A30 (open).
  - 2026-11-28 — Run 14 (EXP-1404, a-kbc): K-B2/K-B3 moot under (C); K-B4 re-scoped as G-A33–35 (OPEN). Programme direction (build (C) or change the substrate) remains Brandon's.
  - Run-14 items (EXP-1404, adj a-kbc `run14/adj/a-kbc_RULING.md` sha256 `7322cc93726c2e51a979c439bcc2da94f1471f6be5edeb04d900086383520bda`): **K-B2 MOOT** under (C) (written for (B)'s compactification and as a (B) trigger; (B) dropped). Optional K-B2′ escape-(ii) audit: common-speed lemma B [MV]4D / F2 / I1 (SymPy 1.14.0 vs Wolfram 15.0.0; flint third), corollary 'all gapless $m=0$ modes share $c$ ⇒ 3D bulk modulus $<0$, unstable against homogeneous dilation' C/F3/I1; not scheduled. **K-B3 MOOT** under (C); its T6-falsifier role passes to requirement R6.1 for any (C) construction; KK table stays scoped substrate numbers; internal-$S^3$ towers out of scope, not filed. **K-B4 RE-SCOPED** into K-B4a/b/c (see G-A33–G-A35); the run-13 'independent of the reading' holds only in the split sense of a-kbc §4. Also: (C) is v94 l.947 (not l.948).
  - K-B4 reading-dependence (record fix R1, a-kbc §4): "K-B4 (re-scoped, run 14 EXP-1404, adj a-kbc): K-B4a — no local (gauge) redundancy in the v94 $F$ or its evolution laws, tested by Noether second-theorem identities — is reading-independent. The type of an elasticity (fracton) dual, abelian and noncompact, is reading-independent wherever the duality applies; its applicability (inertial physical time, γ→0, crystal elasticity in the low-energy sector; H2a) and the emergent non-abelian gauge question K-B4c (H1–H3) are reading-dependent. The run-13 statement 'K-B4 is independent of the reading' (RUN13_REPORT l.77) holds only in this split sense; the memo label 'Gauge route under (B)' (G-C8 memo l.53) records where the item was planned, not a dependence on (B)." The frozen memo and RUN13_REPORT are not edited.
  - Escape (ii) lemma (record fix R5, a-kbc §3, X3, X7, X9): the a-kb1 adjudicator lemma (a-kb1 l.126, recorded C/I1 unverified) is now **B [MV]4D / Track F F2 / I1 as a lemma**: minor-symmetric $C_{ijkl}$ in $d$ dimensions with $\Gamma_{ik}(n)=c^2|n|^2\delta_{ik}$ for all $n$ ⇒ the isotropic tensor with $\lambda=-\mu=-c^2$; $C_{iijj}=d(2-d)c^2$, $C_{ijij}=d^2c^2$ (SymPy 1.14.0 vs Wolfram 15.0.0 for $d=2,3,4$, flint third; hand uniqueness for all $d$). Bulk modulus $K=(2-d)c^2/d<0$ for $d\ge3$: unstable against homogeneous dilation (not against finite-wavelength phonons under clamped boundaries), contradicting the measured $K>0$ of the relaxed crystal. Its application (all gapless $m=0$ modes share one speed, hypothesis K6) is C/F3/I1. (source: `swarm/run14/adj/a-kbc_RULING.md` §3, §9 R5, sha256 `7322cc937267…`)
  - Pre-run-13-end status (superseded, kept for the record): OPEN — decision required (repo register). "Must be decided; not resolvable by further calculation."
- **What we know:** (A) base is Euclidean spacetime with dynamical
  signature; (B) four spatial dimensions with one compactified; (C)
  auxiliary base with spacetime from defect dynamics. WS-D task 9 (C3,
  grade C) and task 12 (D7) both record it as undecided; it gates every
  signature comparison and task 15's blockers B2/B3.
- **What would close it:** Brandon's decision between (A), (B), (C).
- **Owner:** **Brandon's call alone.** Not closable by the programme.

### G-C9 — Generation count as acknowledged input wherever fermion content is discussed (IX.2.2): standing rule — RECORDED

- **Status/grade:** OPEN in the register as a standing rule. Not counted
  as a closable gap.
- **What we know:** three generations are INPUT, not derived (also in the
  torus comparison: three generations = vacuum data on BOTH sides).
  The rule is to state it as an input wherever fermion content is
  discussed.
- **What would close it:** nothing within the programme — a derivation of
  the generation count would be a programme-scale result, not a gap
  closure. The rule is recorded, not closed.
- **Owner:** None (standing rule).

### G-C10 — The $\alpha$ ansatz ($137 + 1/(28 - \pi/14))$: arithmetic exact, derivation absent

- **Status/grade:** Grade D (ansatz only; WS-D tasks 9, 10, 12).
  Arithmetic verified exactly; derivation absent.
- **What we know:** $\alpha^{-1}$ ansatz = 137.036002821941; CODATA $2022 \alpha^{-1}$ =
  137.035999177(21); difference +$3.64\times10^{-6} (\approx 27$ ppb; ~$174\sigma$; rel
  $2.660\times10^{-8}$; flint.arb $3.6449411\times10^{-6})$. Downgraded numerical ansatz in
  the Eddington class. "No surveyed rival derives $\alpha$" (task 9, C7) is C
  scoped / UNVERIFIED as a universal negative (see G-C18). Eddington's
  own derivation of $\alpha$ FAILED by measurement (historical control; $\alpha^{-1}$ is
  not an integer).
- **What would close it:** a derivation of $\alpha ($or of the ansatz's
  $1/(28 - \pi/14)$ term) from the IRH substrate, or a stated replacement /
  withdrawal of the ansatz.
- **Owner:** Co-scientist task (new) / Brandon's call (keep, replace, or
  withdraw the ansatz).

### G-C11 — R = 2589: OPEN-narrowed (run 13; was ABSTAIN — no derivation inputs in the source)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; was ABSTAIN); record verdict: $R=2589$ is NOT DERIVED in any recorded source version (v94 l.835/841, v93.1 tex l.715 and PDF ledger row only), with $2589=2592-3=2^5 3^4-3=3\cdot863$ (F3/I1; several $a\cdot b-3$ readings over v94 integers exist, SCOPING only). Reduced problem: state (i) what $R$ is, (ii) what quantity equals $2592$, (iii) what removes exactly $3$, or withdraw the row; author input needed. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-D task 10, D18; no grade). The manuscript itself already downgrades it.
- **What we know:** no derivation inputs in the source; "the subtraction
  of 3 is not forced by any displayed symmetry"; arithmetic
  unverifiable-from-source, carried as downgraded, not re-derived
  (WS-D task 9).
- **What would close it:** the manuscript stating the derivation inputs,
  or dropping the number.
- **Owner:** Brandon's call (manuscript text).

### G-C12 — Printed dispersion relation (7): WITHDRAWN — the "wrong as printed" finding was a misreading; no erratum needed

- **Status/grade:** CLOSED (run 11, 2026-11-22) — no erratum needed. WS-D task 10 D5 REFUTED as a pdftotext misreading (superscript of $a_0^2$ read as a factor 2). Printed (7) equals the EOM-derived dispersion (Singular + Wolfram, F2/I1). v94 (7) is byte-identical to v93.1 (7). Source: run-11 adjudication `G-C12_trace.md` (and G-E8, T10-11 refuted). Downstream WS-D items T10-12, T10-14, T10-16, T10-39 hold only as algebra on the misread form. (Was: FAILED as printed (WS-D task 10, D5, grade C); the gap that remained was the erratum.)
- **What we know (WITHDRAWN as a finding; kept as history — this text rests on the misreading):** EOM-derived formula:
  $\sin^{2}(\omega\Delta t/2) = (\Delta t^{2}\cdot2J/(4M$\*$a_{0}^{2}))\cdot\Sigma_{\alpha}(1-\cos(a_{0}k\cdot\alpha))$ +
  $(\Delta t^{2}\mu^{2})/(4M$\*); printed (7) has $[2\Sigma_{\alpha}(1-\cos(a_{0}k\cdot\alpha)) + \mu^{2}]$ inside one
  bracket — factor of 2 too many in the $\Sigma$ term, $\mu^{2}$ misplaced. Three
  internal checks favour the derived formula (J = M\*$c^{2}/12$, the k = 0
  limit, the CFL table), and the manuscript's own §III.2 expansion uses
  the derived formula. The CFL bound computed from it is VERIFIED.
  Erratum: replace $[2\Sigma(1-\cos) + \mu^{2}]$ by $[\Sigma(1-\cos)]$ with the $\mu^{2}$ term
  outside the bracket at coefficient $\Delta t^{2}/(4M$\*).
- **What would close it:** filing the erratum. (Moot: no erratum is needed.) Withdrawal notes, not silent patches, are owed in the six documents that repeat the misread statement (listed in `programme/RECORD_FIXES_run12.md`).
- **Owner:** Brandon informed, not deciding (it reverses an item he was told was an erratum). Was: Brandon's call (guide §12 Q8).

### G-C13 — §III.3 envelope validity table does not reproduce: CLOSED as CORRECTED (run 11)

- **Status/grade:** CLOSED as CORRECTED (restated with stated parameters; F2/I1; θ-dependent; reproducibility, not physical relevance). Run 11, EXP-1110: Fig. 6 and the table rebuilt from the v94 text alone (Brandon 2026-11-22 15:19 CST) at θ=π/2, Δt=√(3/8), $k\parallel e_1$, error/ω_exact. The 1% crossing is at $a_0|k|=1.057$ (band 0.346–1.908 over θ∈[π/6,5π/6]). The old "<1% for ≲0.3" fails for θ<0.4538 rad. Verified commit 1e6973a; branch `run11/g-c13-fig6-rebuild` tip bd07c93, merged on main via run-12 R-TEX (899efb8 → cda11ec) [record cleanup, run 13]. The original table's parameters remain unknown (question dropped by Brandon, 15:19 CST); the rebuild sits alongside the original, not as a silent replacement. Trace `run11/adj/G-C13r_trace.md`. (Was: UNVERIFIED, not FAILED (WS-D task 10, D17).) Closed by Brandon 2026-11-22 15:19 CST (the chosen-θ rebuild, kept alongside the original figure/table, is the correction; not to be reopened by a coordinator).
- **What we know:** table $(4\times10^{-5}, 0.1$%, 1.0%, 11%, 133%) NOT
  REPRODUCIBLE; under the natural reading computed errors are $1.67\times10^{-5}$,
  $4.17\times10^{-4}$, $3.75\times10^{-3}$, 4.11%, 36.3% $(\Delta t\to0)$ — smaller by factors
  2.4–3.7; zone-edge 133% unreachable under that reading. The VI.3
  summary boundary (<1% for $a_{0}$|k| ≲ 0.3) survives the recomputation
  (0.042% at 0.10, 0.375% at 0.30). The table'$s \Delta t$, carrier $\theta ($or $\mu)$,
  direction, and error definition are unstated.
- (superseded — closed 2026-11-22) **What would close it:** the author stating $\Delta t$, $\theta ($or $\mu)$, direction,
  and error definition for the table (guide §12 Q9).
- (superseded — closed 2026-11-22) **Owner:** **Brandon's call** (he is the manuscript's author).

### G-C14 — The torus-node paper as a task-8 ledger entry

- **Status/grade:** Open; proposed entry grade $\leq C ($conditional chain,
  I1) if added (torus comparison §7.3 Q4).
- **What we know:** Youngik (Tom) Lee, "A Torus-Node Model for Emergent
  Spacetime, Gravity, and Gauge Structure", 190 pp., dated 2026-11-06.
  It is the first $D_{4}$-based emergent-spacetime rival not retrieved by
  task 14 (its 73 papers contain no torus-node mention; the paper never
  cites IRH, grep-verified). Headline: same $D_{4}$ mathematics (24 roots,
  24-cell 5-design, |$W(D_{4})$| = 192, |$W(F_{4})$| = 1152, $S_{4}$ fibre —
  checker-verified), opposite method: torus DECLARES $D_{4}$ + weights
  $(\beta = 1) + a 49$-mark completion package and derives a conditional
  downstream chain; IRH SELECTS $D_{4}$ dynamically (S = 64/141) and derives
  nothing downstream. No IRH grade changes. Checker (5 scripts, exit 0;
  123 PASS / 7 FAIL): F2 most consequential — eq. (5.5) gives
  $c_{2}^{b}(1) = 1.8446\times10^{-5}$, $54\times$ below stated ~$10^{-3}$, breaking the entropy
  ratio R = 1.05 (would be $\approx59.4)$; headline top-mass bound 173.0–173.9
  GeV UNVERIFIED (pipeline not reproducible from text). Three generations
  = vacuum data on BOTH sides; torus No-go 7.11 (triality gives no spinor
  law) corroborates IRH's Axiom-D independence.
- **What would close it:** recording the paper as a new candidate in the
  task-8 comparison ("no framework derives signature + Einstein +
  diffeomorphism invariance + SM gauge + a confirmed prediction
  together") — conditional, finite-model, couplings unfixed.
- **Owner:** **Brandon's call** (whether to add it).

### G-C15 — The $D_{4}$ bridge (torus §7.3 Q1): derive the torus weights from IRH triad interference, or IRH's S from a Poisson node source

- **Status/grade:** Open; the single most valuable follow-up in the
  torus comparison — **the only question whose answer could change a
  grade on either side**.
- **What we know:** torus declares $D_{4}$ + weights w(r) = 2^$(-t(r))$,
  $\beta = 1 ($Remark 3.8, declared inputs) and derives consequences (4D, one
  time axis, $S_{4})$; IRH derives $D_{4}$ selection from a criterion $(S = \tau^{2}/q_{4})$
  and declares only the $q_{0}$ tuning. Neither derives the other'$s D_{4}$.
  The torus paper is the first rival in this programme to use $D_{4}$ as a
  *declared* source rather than a *selected* outcome; it sharpens what
  IRH's selection claim actually buys.
- **What would close it:** a derivation either way — torus weights from
  IRH's triad-interference criterion, or IRH's S from a Poisson node
  source — graded on arrival.
- **Owner:** Co-scientist task / local Muse verification (research task;
  Brandon's call on whether to pursue it).

### G-C16 — Torus App. H files and the F2 fork (torus §7.3 Q2/Q3)

- **Status/grade:** OPEN-narrowed (run 12: main-context G-C16 + EXP-1213/G-C16b, I1). (1) App. H reruns reproduce the shipped outputs; eq. (5.5) not misprinted; $\hat c_2(0)$ is the internal-torus quantity, not Num. 5.6's $c_2$. (2) $R=1.05$ holds only under the text's normalisation $c_2=1/(16\pi G)$, $R=\kappa_S/(4\pi c_2)$: $1.047\pm0.049$; the archive header ($S_{TT}=\tfrac12c_2p^2h{:}h$, $R=\kappa_S/(8\pi c_2)$) gives $0.523\pm0.024$ — factor-2 text/archive disagreement confirmed; the text's ±0.08 is not reproducible. (3) An independent $D_4$-lattice computation shows the induced TT coefficient depends on the link coupling, TT polarisation and direction: the literal link weight $\tfrac12g^{\mu\nu}r_\mu r_\nu$ (summed over the 12 links) is not covariant (grade B, I2); covariant coupling gives $c_2^{(A)}$ = 9× literal, exactly (derivation B/I2; numbers F2/I2); the literal P1 600-cell mean is $c_2^{(A)}=2.986469\times10^{-5}$ ($m^2=0.5$) and $2.569781\times10^{-5}$ ($m^2=1$), **F2/I2**: author CPython vs outside-verifier Wolfram 15.0 (x-agy2) agree to $2\times10^{-8}$ relative, under EXP-1213's conventions, not a test that they are C3's; a continuum vertex (P2) is sign-indefinite (F3/I1). No prescription reproduces Num. 5.6's $1.0\times10^{-3}$ robustly: only the covariant coupling, per site, in the $\sqrt gR$ normalisation is of that size (0.86–$1.15\times10^{-3}$ over direction and mass; Track E C). $\Pi_0\neq0$ ($-3.72\times10^{-3}$ per volume, literal, $m^2=0.5$). (4) Prop. 5.8: $\mu^2$ is undefined; the text's $I_g=1.6475\times10^{-7}$ is closest to the lattice-$\mu^2$ BZ mean $1.65256\times10^{-7}$ (0.31%, not to printed digits; text internally consistent with its $k_g=4.14\times10^{-5}$); the script `gravity_gauge_selection.cjs` uses a different form ~36.5× smaller. `C3_d4_induced_gravity.cjs` is absent from repo and Zenodo zip. **Reduced problem:** C3's coupling, per-site vs per-volume normalisation, polarisation/direction average and convention. **Next:** C3 source or an author statement (contact is Brandon's call); else the $W(F_4)$-invariant decomposition of $\Pi_2$. Erratum candidate drafted, not sent: `~/workspace/swarm/run12/w-gc16b/ERRATUM_CANDIDATE_G-C16.md` (sha256 e10a5045…; DRAFT, fit to reference only after the E4/E5 corrections of `run12/adj/G-C16b_trace.md` §7; issuing it is Brandon's decision; see `RECORD_FIXES_run12.md` §10). Traces `run12/G-C16_main_report.md`, `run12/adj/G-C16b_trace.md`.
- **What we know:** the paper's reproducibility package lists
  `top_mass_bound.py`, `exact_gauge_matching.cjs`, `higgs_stability.py`
  and logs (App. H, Table 24). Checking those files against the text
  would resolve U1/U2 (the unverified top-mass bound and related items)
  without author contact. The F2 fork: is (5.5) misprinted, or is $c_{2}$ in
  Num. result 5.6 a different normalisation? The answer decides whether
  R = 1.05 stands. A one-equation clarification from the text's own terms
  (or the App. H `black_hole_entropy.py` log) would settle it. The files
  are in the paper's public repo/archive (github.com/s6ygleee/torus-node-lean4,
  Zenodo doi:10.5281/zenodo.23863514) — recorded, NOT fetched. Nanoda
  batch count (21 vs 11) is a minor provenance inconsistency, not
  load-bearing.
- **What would close it:** fetch and check the App. H files against the
  text.
- **Owner:** Local Muse verification (fetch public repo/archive; read
  only, no contact).

### G-C17 — WS-$D F3\to F2$ question: should the Hark two-route logic lift task-12 G1/G5/G8/G12 to F2? — CLOSED (regraded F2, 2026-11-12)

- **Status/grade:** CLOSED. G1/G5/G8/G12 are **F2** (was F3).
- **What we know:** the Hark regrade table covers only WS-A/WS-C/WS-E
  claims; task 12 is not in it (WS-D was not in the audited package).
  Task 12's own grading (§7) already notes the two-tool basis ("2
  independent tools $\to F2$; ceiling F3 cap applies (human gates not run$) \to$
  min(F2, F3) = F3"). The only thing holding them at F3 was the §6.5
  human-gate ceiling. Brandon repealed the §6.5 human-gate requirement
  on 2026-11-12 14:07 CST, in conversation, from his assessment and all
  future assessments (amendment note
  `HLRE-6-5-HUMAN-GATE-REPEAL-2026-11-12.md`). The repeal extends the
  Hark amendment's scope to WS-D, so the ceiling is gone and the
  two-tool basis carries them to F2. The amendment's provenance caveat
  (G-E4) is closed by the same act.
- **What would close it:** done — repeal + regrade, 2026-11-12.
- **Owner:** closed.

### G-C18 — "No rival derives $\alpha$" as a universal negative: C scoped / UNVERIFIED as universal

- **Status/grade:** C scoped / UNVERIFIED as a universal negative (WS-D
  task 9, C7).
- **What we know:** verified for surveyed sources only; a universal
  negative cannot be proved over all literature. No surveyed rival
  derives $\alpha$; neither does IRH (see G-C10).
- **What would close it:** it cannot be closed by a finite survey — only
  bounded. A retrieved counterexample (a framework deriving $\alpha)$ would
  overturn it; otherwise it stays scoped.
- **Owner:** Literature (retrieval watch).

### G-C19 — Ġ/G bound — CLOSED (RESOLVED at G8/F1, 2026-11-12; the ABSTAIN text was a stale record, corrected run 13)

- **Status/grade:** CLOSED — RESOLVED at G8/F1 (decided 2026-11-12, `AUDIT_gemini-sweep-g-c19_2026-11-12.md` l.236; v94 l.958); the ABSTAIN text was a stale record, corrected in run 13 (EXP-1305). Dirac's $\dot G/G=-1/t_0=-7.25\times10^{-11}\,\mathrm{yr}^{-1}$ is excluded by lunar laser ranging at $7548\sigma$ (Biskupek et al., arXiv:2012.12032, $(-5.0\pm9.6)\times10^{-15}\,\mathrm{yr}^{-1}$), $954\sigma$ (Hofmann & Müller 2018, $(7.1\pm7.6)\times10^{-14}$, abstract per OpenAlex record) and $81\sigma$ (Williams et al. 2004, $(4\pm9)\times10^{-13}$); run-13 re-check Track E C/I1. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-D task 12, D3; no grade). No verdict on Dirac varying-G.
- **What we know:** no verified primary-source Ġ/G constraint was found
  in the run (lunar laser ranging not verified from a primary source).
  Dirac's arithmetic (Ġ/$G = -1/t; -7.25\times10^{-11}$/yr at $t_{0} = 13.8$ Gyr) is
  verified as arithmetic (G8, F3); |Dirac Ġ/G| is ~$3\times10^{6}\times$ the Rosenband
  $\alpha$ scale — different observables, not a falsification of Dirac.
- **What would close it:** a verified primary-source Ġ/G constraint
  (e.g. lunar laser ranging from the primary source).
- **Owner:** Literature (retrieval).

### G-C20 — Full Greensite one-loop mechanism — RESOLVED at B / F2 (decided; adjudicated 2026-11-17)

- **Status/grade:** RESOLVED at Track E B / Track F F2 (decided). Calculation recovery: the exact one-loop potential $V(\theta)$ recovered and re-derived locally (SymPy, exact; sweep-4 audit 2026-11-12); D = 4 uniqueness Cases I–V verified; §5 mass effects and the D = 6 broken-SUSY exception verified; heat-kernel regularization premise ledgered (argued, not proved).
- **Adjudication 2026-11-17 (Brandon: all decisions authorized):** the deepest-research cross-domain synthesis (2026-11-17) challenged B/F2 to at most C/I1, citing Greensite's own hedges and no independent replication. DECLINED for the calculation as reported: the sweep-4 audit's exact local re-derivation IS the second derivation. The challenge stands where it is right: "$D=4$ uniqueness" unqualified is withdrawn — it holds for massless non-SUSY fields only ($D=6$ also possible in broken SUSY, C&G §5) — and the §IX.3 sentences were grade D as written; they are corrected in the v94 2026-11-17 patch (one-loop requirement reattributed to [41][42]; classical-substrate sentence narrowed to the scoped reading: no classical mechanism known that selects signature for a single-scalar Swift–Hohenberg $D_4$ substrate without a tuned clock field).
- **What we know:** the Greensite calculation as stated is correctly reported; the mechanism's conclusion stays conditional on the heat-kernel regularization premise and the massless non-SUSY scope; neither the Greensite (quantum) nor the Mukohyama (classical clock-field) route is instantiated by IRH's substrate (no fermions, no loops, no clock field).
- **Owner:** Closed as a calculation-recovery verdict; the §IX.3 wording correction is filed in v94.

### G-C21-CDT — CDT small-scale endpoint (~2 vs ~3/2): literature tension unresolved [split from G-C21 in run 12; the IRH-side half is G-C21-IRH below]

- **Status/grade:** CLOSED as a literature verdict (run 12, EXP-1212): **tension persists, not settled.** The post-2014 4D CDT values that differ from 2 are Coumbe–Jurkiewicz 2015's $1.534$–$1.576$ at off-canonical points ('for sufficiently fine lattice spacings'), while the canonical point gives $1.970\pm0.266$ (AJL 2005: $1.80\pm0.25$). Their comparability needs a constant-physics RG trajectory, which Loll 2019 calls 'not meaningful a priori' without, and which Cooperman 2016 says was not demonstrated. No later 4D re-measurement was found, and Ambjørn–Loll 2026 says 'near 2' on the 2005 data. The CDT UV endpoint stays an interval, $[3/2,2]$, with the sharp value open in the field. Track E C/I1 (bounded search, not a census). Grade B on the interval stays PROPOSED and is not endorsed by this leg. Trace `run12/adj/G-C21-CDT_trace.md`. (Was: OPEN, owner Literature.)
- **What we know:** CDT $D_{s}(\sigma) = 4.02 - 119/(54+\sigma)$ evaluates 1.816 at
  $\sigma\to0 ($paper $1.80 \pm 0.25)$ and 4.02 at $\sigma\to\infty ($paper $4.02 \pm 0.10)$. IRH's v94 site-field operator (D4 Laplacian l.466; l.468 dispersion, $\mu=0$) has heat-kernel spectral dimension $d_s\to4$ for $\sigma\gg a_0^2$ (in units $2J/a_0^2=1$; $d_s-4\simeq1/(6\sigma)$), and 5 with the time direction (reading B / l.468 spacetime symbol). It shows no UV dimensional reduction. $d_s$ overshoots to $5.731$ at $\sigma\approx0.213$ and falls to 0 below the lattice scale (lattice artefact; 1 with continuum time). Hence IRH (site-field operator) does not reproduce CDT's UV reduction. The CDT-vs-IRH 'divergence at $\sigma\to0$' is not a like-for-like comparison: the σ units differ and the IRH UV is lattice-dominated. EXP-1115, F2/I1, rung 3. The small-scale endpoint is
  disputed in the literature (~2 vs ~3/2 — Coumbe & Jurkiewicz 2015).
- **What would close it:** resolution of the literature tension (a
  retrieved consensus or a new computation). Next test: post-2016 CDT literature on $D_S(0)$ along a constant-physics trajectory (not accessed in run 11, hard stop).
- **Owner:** Literature (retrieval).

### G-C21-IRH — IRH-side spectral dimension of the v94 site-field operator — CLOSED-scoped (run 11, negative result) [split from G-C21 in run 12]

- **Status/grade:** CLOSED-scoped (site-field operator). The v94 site-field operator (l.458–468, $\mu=0$, readings A and B) has no UV dimensional reduction. Its heat-kernel spectral dimension runs from the lattice fall-off ($\to0$; or $\to1$ for O2 with continuum time), through an overshoot (max $5.731226$ at $\sigma=0.213384$), to $4^+$ (O1) / $5^+$ (O2), with $z_{\rm eff}\to1$. The operator therefore produces no value in $[3/2,2]$. C-1115a ($d_s=1+d/z$): [D], rung 4D, F2, I1. C-1115b (O1/O2 endpoints + no plateau): [C], rung 3, F2, I1; F2 record passes (RUN11_REPORT §1). EXP-1115, trace `run11/adj/G-C21_trace.md`.
- **ψ operator (run 12, EXP-1208): CLOSED-scoped.** The v94 Swift–Hohenberg ψ operator (l.149, $r+(q_0^2-k^2)^2$) has continuum $d_s$ strictly decreasing (kernel-checked in Lean, F1, grade B, I2) from 2 (UV limit, $z=2$) to 1 (IR shell). It reaches 2 only asymptotically at sub-lattice σ ($d_s\ge1.99$ needs $\sigma^{1/4}\lesssim0.012a_0$), with no plateau in $[3/2,2]$. On v94's $16^4$ grid, $d_s\to0$ in the UV (box-dependent below $\sigma\sim10^{-3}$), shows two transient bumps (max $1.604$ at $\sigma\approx7.8\times10^{-4}$; max $1.976$ at $\sigma\approx1.87$, shell discreteness), and goes $\to0$ in the IR (24 zero modes). Mass term exactly $+2r\sigma$. With time, +1. Neither IRH operator (site-field nor ψ) produces a plateau in $[3/2,2]$. F2/I1, derivations 4D (B). Trace `run12/adj/G-C21-IRH-psi_trace.md`. Scope: the $D_4$ finite-difference ψ is not representable at spacing $a_0$ (scoping only); γ term not treated.
- **Continuum ψ leg kernel-checked (run 12, EXP-1214).** For the continuum operator $\mathcal L=(q_0^2-k^2)^2$ on $\mathbb R^4$, the following are kernel-checked in Lean 4.34.0 / Mathlib 5ed29652 (axioms only propext, Classical.choice, Quot.sound): $P(\sigma)=\int_{\mathbb R^4}e^{-\sigma\mathcal L}d^4k=\tfrac{\pi^2}{2}\sigma^{-1}\big(e^{-a^2}+2aG(a)\big)$; $-2\sigma P'/P=1+1/(1+h(a))$ with $a=q_0^2\sqrt\sigma$, $h=2ae^{a^2}\int_{-a}^\infty e^{-t^2}dt$; $h$ strictly increasing and $1+1/(1+h)$ strictly decreasing on $(0,\infty)$ with limits 2 ($a\to0^+$) and 1 ($a\to\infty$), hence strictly decreasing in σ for $q_0^2>0$; and the mass identity $d_s^{(r)}=d_s^{(0)}+2r\sigma$. [MV] 4K, Track F F1, grade B. The mathematical statement is I2 (outside re-derivation, Gemini 4 Neon); the Lean-statement fidelity is I1 (same-family audit). Continuum only: the $16^4$ grid results (bumps 1.604 / 1.976, UV and IR $\to0$) remain numerical, F2/F3 at I1. Trace `run12/adj/G-C21-lean_trace.md`.
- **What we know:** v94 l.958 already scopes the $[3/2,2]$ interval to CDT ("the causal-dynamical-triangulation continuum UV endpoint … no IRH grade changes"); it does not claim that IRH produces the interval, so this is not an erratum. Recommended (manuscript, not applied here) addition after "no IRH grade changes": "IRH's own site-field operator (§III.1, l.458–468) has no UV dimensional reduction: its heat-kernel $d_s$ runs from the lattice fall-off through a maximum $\approx5.73$ to 4 (5 with time), so the $[3/2,2]$ interval is not an IRH prediction (EXP-1115, run 11, F2/I1). The ψ operator likewise gives no plateau (EXP-1208)." Optional further addition: "continuum $d_s$ monotonicity kernel-checked in Lean (EXP-1214)". (Text call updated run 12 per `run12/adj/G-C21-IRH-psi_trace.md` §7 and `run12/adj/G-C21-lean_trace.md` §7; deferred to the deepest-research gate, not applied.)
- **Scope limit (run 12):** superseded by the ψ bullet above (ψ operator now tested, EXP-1208; Lean leg continuum only, EXP-1214). Also carried: σ = 3000 Wolfram value; mass term $\mu\neq0$.
- **Owner:** Local Muse verification (carried: ψ-operator EXP).

### G-C22 — Triad relations "derive" c, $\hbar$, G: NOT A DERIVATION — CLOSED as a verdict (the physics gap stays open)

- **Status/grade:** CLOSED as a verdict. No grade — NOT A DERIVATION
  (WS-D tasks 9, 10, 12; definitional identities, F3 as identities).
- **What we know:** the triad relations are definitional re-expressions
  of measured Planck quantities (a change of variables); the triad
  closes iff $L_{P}^{2} = \hbar G/c^{3}$, the definition of $L_{P}$. The manuscript itself
  states the circle. Task 10 (D1, grade C) and task 12 (G3) agree.
- **What closed it:** the verdict itself — the claim *as a derivation*
  is refuted. The underlying physics gap (no derivation of the constants
  from the substrate) stays open and is carried by $G-C10 (\alpha)$ and G-C2/G-C3.
- **Owner:** None (closed as a verdict).

## Group D — Cosmology and the early universe

Manuscript sections: §VI (predictions VI.1–VI.7), §IX.5 (genuinely open
physical questions). Tasks: WS-E 11, 14, 15. The manuscript's own
assessment: "The joint early-universe narrative is missing in its
entirety" (programme brief).

### G-D1 — Cosmic expansion drives the parameters (r, $\bar{\psi}, q_{0})$: OPEN-narrowed (run 13; was ABSTAIN — no coupling stated)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; was ABSTAIN); record verdict: v94 states no expansion→parameter coupling (grep: Hubble / scale factor / Friedmann / universe / cosmic / epoch 0; all 34 "expansion" hits non-cosmological). Derived (F3/I1): under the Model B dynamics v94 requires (l.163), $\frac{d}{dt}\int\psi=0$ on a fixed periodic domain, so expansion can drive $\bar\psi$ only through a domain/measure coupling or a source term; the printed l.147 damped-wave equation does not conserve $\bar\psi$ (G-B7). Reduced problem: specification S0 (dynamics, G-B7), S1 (substrate↔cosmic time), S2 ($a(t)$ or $H(t)$ law), S3 (how $a$ enters $F$; $q_0$ comoving or physical), S4 ($r(t)$, $q_0(t)$ laws); author input needed. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-E task 11, C9; no grade).
- **What we know:** "The manuscript states no coupling between cosmic
  expansion and any model parameter. There is no scale factor, no Hubble
  parameter, no Friedmann equation, no expansion-driven parameter law
  anywhere in the text (grep-verified over the full 1,638-line source
  rebuild)." This is task 15's blocker B1 as well.
- **What would close it:** a stated expansion$\to$parameter coupling (a
  scale factor a(t) or Hubble H(t), or what plays that role) in the
  manuscript.
- **Owner:** Brandon's call (manuscript: state the coupling$) \to$
  Co-scientist task (simulate the bifurcation cascade once stated).

### G-D2 — What fixes $\bar{\psi}? ($IX.5.1) — the sharpest open question

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; was ABSTAIN); record verdict: v94 states no mechanism and no prior over $\bar\psi$ (l.892, l.974), so "prediction or tuning" reduces to a stated measure $\mu(r,\bar\psi)$ or a selecting mechanism, with $P(\text{band})=\mu(\text{band})$ then computable (uniform on W1: $11.5531\%$ as defined in run-12 G-A19, inherited). New (F3/I1, F2-eligible; counts on the run-12 G-A19 map): the band upper edge tracks the linear spinodal $\bar\psi_s=(1-\sqrt{1-3r})/3$ within one grid step ($\max|\bar\psi_{\rm hi}-\bar\psi_s|=0.0085<0.01$) in all 82 rows, and $\bar\psi=0$ is a band point only for $r\in[-0.005,0.1]$. Next: sub-grid edge refinement on an independent binary, plus the author's choice of $\mu$. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-E task 11, C10; task 15, B6; no grade). Stated open in the manuscript.
- **What we know:** under conserved dynamics $\bar{\psi}$ is an initial datum,
  reclassifying the fine-tuning objection as a cosmological
  initial-condition question — but no mechanism sets its value. Whether
  occupying the $D_{4}$ band is a prediction or a tuning "remains
  undetermined" (task 15, B6). A mechanistic account of what fixes $\bar{\psi}$
  would change D4 from "conditional on basin IC" to "selected" (WS-C
  task 7).
- **What would close it:** a mechanism fixing $\bar{\psi}$, or a stated prior over
  $\bar{\psi} ($task 15 requirements list, item 6).
- **Owner:** Co-scientist task (new, theory) / Brandon's call (if the
  answer is a manuscript-level decision about priors).

### G-D3 — What supplies the nucleation event? (IX.5.2)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305 → EXP-1309 → EXP-1312, rulings a-abst, a-gd3, a-gd3b; run 14, EXP-1403, ruling a-gd3c; run 15, EXP-1503, ruling a-gd3d; run 16, EXP-1601, run-16 ruling a-gd3; merged at the run-16 end-of-run record commit). v94 states no nucleation mechanism, noise temperature or rate (l.317 is simulation noise only). Of the run-12 G-A19 band, $706/768$ points are metastable ($r_{\rm eff}>0$) and 62 barrier-free points form a $\le0.0085$-wide sliver at the spinodal (F3/I1, counts F2-eligible). Sub-question (iii), barrier-free selection, box-scoped: CLOSED at F2/I1 at $L=\pi$; at $L=3\pi$ $D_4$ is the majority attractor but $\ge0.9$ selection is not shown at P2; at $L=5\pi$, $N=32$ (run 14) P1 **selects $D_4$** (80/80 over two routes), P2 is **"mixed" under the frozen 40-seed rule** (39/40 per route, fraction ≈0.975), and the sliver label is **"selects $D_4$ under U\*" under prior U\* (Dragon's choice, swappable)** (F2/I1, box- and point-scoped); at $L=5\pi$, $N=48$ (runs 15–16), under prior U\* (Dragon's delegated choice, swappable; U\* does not enter this single-point label), at P2 $(r,\bar\psi)=(-0.5475,-0.2)$ with noise drawn per grid node, σ=1e-3 (before mean subtraction), "selects $D_4$" is reproduced on two code- and binary-independent integrators (run 16: C/FFTW ETDRK4 route 80/80 $D_4$, Wilson95 [0.954, 1.0]; Python semi-implicit route 72/72, Wilson95 [0.949, 1.0], run 15; the 72 paired keys agree in end class and member type, $|\Delta F|\le2.1\times10^{-14}$; both routes share one initial-data draw by design): **B/F2/I1** (label-level F2, a CLOSED_SCOPED sub-item); "dt-stable" 10/10 (**C/F3/I1**); at the $D_4$ end state t01 the congruent Hessian operator has no negative eigenvalue in its computed low spectrum, with ≥4 zero modes identified as translations (**C/F3/I1**; multiplicities not certified, no local-minimum claim); the $N=32$ "mixed" stands; and the pooled sliver label "selects $D_4$" stays **under prior U\* (Dragon's delegated choice, swappable)**, unchanged and not re-weighted in runs 15–16 (details below). Box- and point-scoped; not established at any other $L$ or $N$ or in infinite volume; T1.1 stays PARTIAL. (ii) the nucleation barrier $\Delta F^*/\varepsilon$ and (i) the seed source stay open and need Brandon's physical noise strength $\varepsilon$; the $\bar\psi$ prior over the sliver was delegated by Brandon to Dragon (2026-11-27 02:23 CST) and set to U\* (D-1403-prior, swappable). (source: `swarm/run14/adj/a-gd3c_RULING.md` §4, sha256 `ca0aebed68bd…`; `swarm/run15/adj/a-gd3d_RULING.md`, sha256 `2ae876b00d686b0cf720e302860a12c496fdb81f88632a43a97f1273b77c4297` §R7; `swarm/run16/adj/a-gd3_RULING.md`, sha256 `b23e4b8d48e0f85bd62e300a7d2b005361dea4a1c211e931fcba9af11b644b96` §R8)
  - **(iii) at $L=5\pi$, $N=48$ (run 16, EXP-1601, run-16 ruling a-gd3 §R8): OPEN-narrowed.** Scope of every grade in this bullet (a-gd3 binding scope rule): under prior U\* (Dragon's delegated choice, swappable); P2 $(r,\bar\psi)=(-0.5475,-0.2)$; $L=5\pi$; $N=48$; noise drawn per grid node, σ=1e-3 (before mean subtraction). Ruled wording (a-gd3 §R8, proposed gap-inventory wording):
    - G-D3 at $L=5\pi$ — OPEN-narrowed. Run 16 (EXP-1601, ruling a-gd3), under prior U\* (Dragon's delegated choice, swappable; U\* does not enter this single-point label), at P2 $(r,\bar\psi)=(-0.5475,-0.2)$, $L=5\pi$, $N=48$, noise drawn per grid node, σ=1e-3 (before mean subtraction), keys `EXP-1503|P2|tNN`:
      - "selects $D_4$" is reproduced on two code- and binary-independent integrators. The C/FFTW ETDRK4 route gives 80/80 $D_4$ (Wilson95 [0.954, 1.0]) and the Python semi-implicit route 72/72 (Wilson95 [0.949, 1.0]). The 72 paired keys agree in end class and member type, $|\Delta F|\le2.1\times10^{-14}$. Both routes share one initial-data draw by design. **B/F2/I1** (label-level F2, CLOSED_SCOPED).
      - "dt-stable": 10/10 dt=0.005 pairs agree, $|\Delta F_{\rm exc}|\le6.3\times10^{-14}$. **C/F3/I1.**
      - At the $D_4$ end state t01, the congruent Hessian operator has no negative eigenvalue in its computed low spectrum (two Lanczos solves plus a code-independent block solve on shared binaries), with ≥4 zero modes identified as translations. **C/F3/I1.** Multiplicities are not certified (the 0.447 level has ≥24 copies; neither Lanczos list is the true lowest 40), and no local-minimum claim is made.
      - No non-$D_4$ end; T1.1 not triggered, PARTIAL.
      - Run-15 CLOSED_SCOPED member-type degeneracy unchanged.
      - Open: exact or certified inertia with multiplicities; an F2 Hessian; grid vs initial amplitude (all record generators use per-node σ, so per-mode amplitude at $N=48$ is $(32/48)^2$ of $N=32$; the observed $N=32\to48$ differences are not significant, Fisher p 0.28–0.40); star over-representation; U\* re-weighting at $N=48$; other $L$ and $N$.
      - Box- and point-scoped; no infinite-volume claim.
    - **Scoped finding inside this entry (CLOSED_SCOPED sub-item, not a new gap id; a-gd3 §R8 item 1):** label-level F2 for "selects $D_4$" at the scope above, B/F2/I1. **Shared-initial-conditions disclosure (a-gd3 §R1):** the two integrators share one draw of the initial-condition ensemble by design (same keys, same numpy generator; route V's `mkic.py` rebuilds the route-A initial data bit for bit, checked 64/64 in the aggregator and 72/72 keys by the verifier). Label-level F2 therefore certifies that the label does not depend on the integrator; it does not certify that the label is independent of IC sampling. EXP-1601 froze this paired design, so this is a disclosure, not a downgrade.
    - **Graded items (a-gd3 grades table):** D-1601a MET, B/F2/I1 (route V $n_V=80$, 80/80 $D_4$, Wilson95 [0.95418, 1.0]; route A's 72/72 "selects $D_4$" stands); per-key agreement 72/72 in class and member type, max $|\Delta F|$ = 2.102e-14, B/F2/I1. D-1601b MET, "dt-stable" (10/10), max $|\Delta F_{\rm exc}|$ = 6.328e-14, C/F3/I1 (single route: only route A's semi-implicit map is dt-tested). D-1601c MET as worded — #neg = 0 in both eigsh solves (k=40, ncv 81/61; inertia (0, 4, 36) among the 40 computed values), 4 near-zero modes, matching the expected 4 — C/F3/I1 (the verifier's Chebyshev-filtered block solve is code- and algorithm-independent but runs on the same CPython/NumPy/SciPy binaries, so not F2); multiplicity facts (0.447 level ≥24 copies; ≥48 eigenvalues ≤0.5232458; neither eigsh list is the true lowest 40) C/F3/I1; multiplicities, exact inertia and strict local minimum OPEN. T1.1 not triggered (0 non-$D_4$ route-V ends), stays PARTIAL, sample-scoped (C count, F3, I1).
    - **Hessian wording (a-gd3 §R3.3–§R3.4).** Allowed: "At P2, $L=5\pi$, $N=48$ [scope], the congruent Hessian operator $B$ at the $D_4$ end state t01 has no negative eigenvalue among its computed low spectrum (two ARPACK Lanczos solves, k=40, ncv 81/61; plus a code-independent Chebyshev-filtered block solve, m=48, on shared Python binaries); 4 zero modes are found and residual-certified as ≥4, identified with the 4 translations; level multiplicities are not certified — the 0.447 level has ≥24 copies, $B$ has ≥48 eigenvalues ≤0.5232458, the 0.5232 multiplicity is unresolved, and neither eigsh list is the true lowest 40. C/F3/I1." Not allowed: "local minimum" or "strict local minimum"; "inertia (0, 4, n−4)"; "exactly 4 zero modes" as a certified count; any multiplicity from an eigsh list; "≥20 copies at 0.5232"; the index residual 7.625e-2 as a value discrepancy. The frozen index-wise residual (7.625e-2 at 9 indices) is reported as frozen and is void as a value residual wherever eigenvalues repeat; it must not be cited as accuracy or as a disagreement.
    - **Proposition PS-R16-4 (grade D, steering only; a-gd3 §R6):** KILL-TEST RUN, valid; the premise holds — every G-D3 generator draws noise per grid node with fixed σ, so the per-mode amplitude at $N=48$ is $(32/48)^2=0.444$ of that at $N=32$; the $N=32\to48$ differences it would confound are not statistically established (Fisher two-sided p 0.28–0.40); the "mechanism size" paragraph is hand-level, grade D. Record consequence (additive, not a class change): every G-D3 label states the IC measure (carried in the scope above). The run-17 2×2 arm (≈13.5 core-h, an estimate) is designed, not run.
    - **Sharpest reduced problem (a-gd3 §R8).** Is the P2 $N=48$ $D_4$ end state t01 a strict local minimum modulo translations? Equivalently: on the mean-zero subspace, is $\lambda_1(B)\ge0$, with exactly four zero eigenvalues and a certified lower bound $\lambda_5(B)>0$? Every computation so far gives only upper bounds on the $\lambda_i$ (Courant–Fischer) and residual-based lower bounds on cluster multiplicities.
    - **Next attack (a-gd3 §R9; recommendations only, nothing frozen):** (1) symmetry-adapted Hessian — block-diagonalise $B$ by the irreps of the stabiliser of the t01 member (5500_24), with dense or exact inertia or Lehmann/Temple lower bounds per block to certify $\lambda_5>0$ and the zero count, the residual frozen as a multiset comparison; (2) F2 Hessian — an independent matrix-free block solver (LOBPCG or CheFSI) in C on FFTW sharing no CPython/NumPy/SciPy binary, block ≥48, printing block orthonormality and per-vector residuals; (3) grid vs amplitude — freeze the pre-registered 2×2 arm as a new EXP with an addendum for the `mkic.py` variant, plus a numeric check on one key that the `vgd3c` pad preserves the continuum coefficients; (4) optional unpaired route-V block with a C RNG at $N=48$ to separate IC-sampling dependence from integrator dependence; (5) an H3-type star test across $N$ under the named μ_IC before any pooling.
    - Record facts confirmed this run (a-gd3 §R5): run-15 route V = **16/16** $D_4$ ("15/16" refuted), keys t73–t80, t20, t32, t40, t60, t61, t63, t65, t72 (the verifier's "t65–t80" misstates the key range); run-15 dt max $|\Delta F|$ = **6.33e-14** (6.328271240363392e-14; "6.33e-12" is wrong); the `drv/done/` single-marker incident: no result depends on it. Record fixes in `RECORD_FIXES_run16.md`.
    - (source: `swarm/run16/adj/a-gd3_RULING.md`, sha256 `b23e4b8d48e0f85bd62e300a7d2b005361dea4a1c211e931fcba9af11b644b96` §R1–§R9)
  - **(iii) at $L=5\pi$, $N=48$ (run 15, EXP-1503, a-gd3d §R7): OPEN-narrowed (superseded as the current $N=48$ note at the run-16 end-of-run record commit, kept for the record; its open items label-level F2, dt pairs t09–t10 and the $N=48$ Hessian were run in run 16, see the run-16 bullet above).** Ruled wording (a-gd3d §R7):
    - G-D3 at $L=5\pi$ — OPEN-narrowed. Run 15 (EXP-1503, ruling a-gd3d): at P2 $(r,\bar\psi)=(-0.5475,-0.2)$ on grid $N=48$, 72/72 seeds end in $D_4$ (Wilson95 [0.949, 1.0]), so the frozen rule reads "selects $D_4$" at the realized $n=72$ (8 of 80 planned seeds not run, wall and disk gate). Grade C/F3/I1, single route. An independent ETDRK4 route reproduces end class and $D_4$ member type on 8/8 paired seeds (B/F2/I1) and ends 8/8 unrun keys in $D_4$. A combined 80/80 is data, not a label. The $N=32$ result (P2 "mixed", 39/40 per route) stands. dt=0.005: "dt-stable (partial, 8/10)" (C/F3/I1). No non-$D_4$ end at $N=48$; T1.1 not triggered, PARTIAL. CLOSED_SCOPED: $D_4$ member types are energetically degenerate at $N=48$ to ≤5e−14 on both routes, and the $N=32$ offset is gone (B/F2/I1). Open: $N=48$ Hessian inertia (not run, memory), label-level F2, dt pairs t09–t10, star over-representation. Pooled sliver label "selects $D_4$ under prior U\*" (Dragon's choice, swappable) unchanged. Box- and point-scoped; no infinite-volume claim.
    - **Scoped finding inside this entry (CLOSED_SCOPED sub-item, not a new gap id; a-gd3d §R7 item 2):** the $D_4$ member-type energy degeneracy at $N=48$ — every $D_4$ end within $10^{-13}$ of the run-14 $L=\pi$ P2 reference $F_{D4}=-0.0220841063141115$ (author spread 4.17e−14, verifier 3.50e−14; the $N=32$ in-grid offset ≈ −1.05e−7 is gone) — is **B / F2 / I1 for the 4 member types seen on both routes**; the 5th type, $(4,4,3,3)_{16}(7,1,0,0)_8$, appears only on the author route (C / F3 / I1). No member ordering is claimed.
    - **Graded items (a-gd3d grades table):** label "selects $D_4$", $n=72$ author route: C/F3/I1 (the realized-$n$ Wilson rule and its table were frozen and countersigned, #23 12:47:38Z, before the first production launch 12:48:47Z); per-seed class + member type + $F$ on 8 paired seeds (t20, t32, t40, t60, t61, t63, t65, t72; $|\Delta F|\le1.79\times10^{-14}$): B/F2/I1; verifier first runs t73–t80, 8/8 $D_4$: C/F3/I1, data; label-level F2: NOT MET (the verifier route's own $n=16$ cannot output "selects"); dt "dt-stable (partial, 8/10)" under A1: C/F3/I1, the EXP's full "dt-stable" (≥9/10) still open; lowest end $D_4$ (t69, $F_{\rm exc}=-0.022084106314183227$), no non-$D_4$ end on either route, T1.1 not triggered (sample-scoped): B (paired energies) / C (count); Hessian inertia at $N=48$: NOT RUN (MemoryError under the 4.7 GB cap), ungraded, no substitution. Sensitivity (data, no relabel): if t73–t80 had all ended non-$D_4$ on the author route the $n=80$ count would read "mixed" (72/80, [0.8149, 0.9485]).
    - **NOT RUN:** author-route seeds t73–t80 and dt pairs t09–t10 (wall and disk gate; 10 jobs); $N=48$ Hessian (memory, not disk).
    - **Unchanged:** $N=48$ stability ungraded; star over-representation unexplained (24/72 at $N=48$, Wilson [0.235, 0.448], against 9/40 and 10/40 at $N=32$ and 1/97 flat; data only, H3 not re-graded); P1 / S0–S3 / U\* labels as in run 14; the per-point re-weighting table is still the run-14 one at $N=32$ (P2 0.975).
    - **Sharpest reduced problem.** Does the $N=48$ P2 label survive a second, code- and binary-independent route on the same population (label-level F2), and does $N$ change the end state seed by seed ($N=32$ versus $N=48$), given that the competitor exists as a stationary state at $N=48$ (+2.1431e−3) and only its basin size is open?
    - **Next attack (a-gd3d §R8; recommendations, nothing frozen; ≤0.5 GB chunks under the #75 gate):** (1) label-level F2: verifier route on the same keys t01–t72 (with its t73–t80, an own-route paired $n=80$; "selects" needs ≥78), pre-registered with the population, the meaning of "reproduces the label" and the shared IC generator disclosed; (2) author dt pairs t09–t10 as completion of A1; (3) author-route t73–t80 only under a new ADDENDUM reporting the $n=72$ and $n=80$ labels side by side; (4) Hessian at $N=48$ one end per member type (`return_eigenvectors=False`, then stabiliser-irrep blocks; lift the constant mode; for F2 an own matrix-free Lanczos in C); (5) zero-pad the 40 run-14 P2 $N=32$ initial data (keys `EXP-1403|P2|s01..s40`) to $N=48$ and relax on the author route, and report the `K2<200` kept-mode share (90.84% at $N=48$); (6) pre-register an H3-type test across both $N$ before pooling new counts.
    - Record facts confirmed this run (a-gd3d R6): run-14 P2 $N=32$ author route = **39/40** (run14/w-gd3c/logs/agg_final.log line 12); the $D_4$ member-type split of the 72 author ends is 24/10/14/5/19 (histogram order); the verifier matched the author's member type on **8/8** sampled seeds ("7/8" is false). Record fixes in `RECORD_FIXES_run15.md`.
    - (source: `swarm/run15/adj/a-gd3d_RULING.md`, sha256 `2ae876b00d686b0cf720e302860a12c496fdb81f88632a43a97f1273b77c4297` §R1–§R8)
  - **(iii) at $L=5\pi$ (run 14, EXP-1403, a-gd3c §4): OPEN-narrowed.**
    - **Established at $L=5\pi$, $N=32$, $q_0^2=8$, $u=v=1$, noise $10^{-3}$ in the initial datum only (B/F2/I1; two code- and binary-independent routes: numpy semi-implicit $dt=0.02$ and C/FFTW ETDRK4 $h=0.05$; box- and point-scoped):**
      - P1 $(-0.35,-0.14)$ **selects $D_4$**: 40/40 in each route, Wilson [0.912, 1] each; pooled 80/80, [0.954, 1].
      - P2 $(-0.5475,-0.2)$ is **"mixed" under the frozen 40-seed rule**: 39/40 in each route, [0.871, 0.996]. The fraction is ≈0.975; pooled primaries 78/80, [0.913, 0.993]. "Mixed" here is a sample-size outcome, not a measured fraction below 0.9.
      - **Under prior U\* (Dragon's choice, swappable)** — uniform over the 62-point barrier-free sliver, estimated from 4 $\bar\psi$-stratified medoids at 10 seeds each — the frozen label is **"selects $D_4$ under U\*"**: pooled 40/40 in each route, [0.912, 1], and no sampled point has a Wilson upper bound below 0.9. This is **not** a prior-free selection rate. Per-point table for re-weighting: P1 1.0, P2 0.975, S0–S3 1.0 each; worst case P2.
      - Every $D_4$ end is one of the 97 $D_4$ root subsystems of the $n^2=50$ shell (exact census, B/F2). Most are rotated, not the axis star.
      - $D_4$ is the lowest-$F_{\rm exc}$ class found in both routes. The only competitor class (18 non-root vectors on $n^2=50$ plus 6 harmonics on $n^2=52$) was reached once per route (1/40 each). It sits $+2.14\times10^{-3}$ above $D_4$, unchanged at $N=48$. **Kill T1.1 did not fire.** Its stability (no negative eigenvalue among the lowest 24) is C/I1.
    - **C/I1 (single route):**
      - The five $D_4$ member types are degenerate in the resolved limit: split $1.23\times10^{-7}\to3.5\times10^{-14}$ at $N=32\to48$. The $N=32$ ordering, including "star highest", is grid aliasing.
      - The P0 off-sliver control is uniform 3/3.
      - At P2, halving the step moves no seed's end type (20/20), and the secondary block gives 60/60.
    - **Not established:** selection at any $L$ other than $\pi,3\pi,5\pi$; any infinite-volume statement; the P2 label at the 0.9 level; the sliver rate under any other prior; selection outside $N=32$ basins; why the axis star is over-occupied.
    - **Sharpest reduced problem (run 14; partly answered at $N=48$ in run 15, see the run-15 bullet above; kept for the record).** Does the $5\pi$ result survive resolution and step of the *basin dynamics*, not just of the end states? Concretely: are the P2 fraction and the member-type histogram the same at $N=48$, and under the semi-implicit map at $dt=0.005$?
    - **Next attack (run 14; run 15 ran (1) and (3) as P2 at $N=48$ on the author route, realized $n=72$, and 8 of 10 $dt=0.005$ pairs on the author route's semi-implicit map; (4) not started; kept for the record)** (pre-register first; all box-scoped): (1) P2 at $N=48$, ≥40 fresh seeds per route, with a frozen rule that can reach "selects" (e.g. n=80 per route: "selects" needs ≥78/80 by Wilson; 78/80 → lower 0.9134; 77/80 → 0.8955); (2) 20 paired P2 seeds with an independent semi-implicit $dt=0.005$ implementation; (3) re-label the P2 point under a pre-registered larger n, so "mixed" either resolves or stands; (4) census-first look at $L=6\pi/7\pi$ for the second competitor-box size.
    - Trend line (data): P1 22/22 (π) → 29/30 (3π) → 80/80 (5π); P2 41/50 (3π) → 78/80 (5π), Fisher p=0.003. The trend is not attributed to $L$.
    - Grade movement: G-D3 at $L=5\pi$ goes from not measured to **F2/I1** (P1 label; P2 label and fraction; U\* label; competitor existence and gap; lowest-F class). **F3/I1** for member degeneracy, P0, and the extra P2 blocks. **C/I1** for stability. T1.1 stays **PARTIAL**. Classifier scope (a-gd3c F7): validated on $n^2=18$ fields; at $n^2=50$ the cross-check rests on agreement of independent labels on different runs plus 6 shared fields.
  - **Decision record ($\bar\psi$ prior).** Brandon delegated the G-D3 $\bar\psi$ prior to Dragon on 2026-11-27 02:23 CST. Dragon chose **U\***, the uniform measure over the 62-point barrier-free sliver, estimated by a stratified design (decision `swarm/run14/coord/D-1403-prior.md`, sha256 `a6f9be78abaf600342bd9ef9a3b5bd7d926a6ca62abb988e39c7af55a264a365`), recorded before any $L=5\pi$ production compute. The choice changes no grade, is reversible, and every pooled rate carries "under prior U\* (Dragon's choice, swappable)".
  - **Coordinator side analysis (add-on F2/H3; C/I1, a note, not a gap change).** `swarm/run14/addon_f2h3/RESULT.md` (sha256 `300d6dd760bd1f4ce18c7ce58993d806deda4520b10730afb25b7e717f0e3965`; prereg `coord/ADDON_F2_H3_PREREG.md` 484071ed…, registered after production, disclosed), on the 123 existing EXP-1403 JSONs, no new runs: prediction **F2** ($\bar\psi$ as pump) **UNTESTED** (premise mismatch: the run-14 functional has $u=1$, so $u_{\rm eff}=1+3|\bar\psi|$ never reaches 0); hunch **H3** (flat occupation over the 97 copies) **KILLED**: orientation-type counts T1:T24:T12a:T48:T12b = 38:38:13:19:11 against flat 1:24:12:48:12 copies, exact multinomial $p=2.4\times10^{-49}$. The over-occupied axis copy T1 has the highest $F_{\rm exc}$ at $N=32$ (an $N=32$ fact, a-gd3c C5), so the preference is kinetic/grid, not energetic. a-gd3c §6 notes the H3 kill conditions also fire on the verifier's independent counts (31:36:16:28:8, χ²=743); raising the add-on above C needs its own pre-registered ruling.
  - **(iii) at $L=\pi$ (EXP-1309, a-gd3 §(4)): CLOSED at F2/I1, box-scoped.** At the sliver point $(r,\bar\psi)=(-0.35,-0.14)$, $r_{\rm eff}=-0.0112$, conserved Model B from $10^{-3}$ white-noise starts ends in the full 24-mode $D_4$ state in 22/22 runs (Wilson $[0.851,1]$). Two routes, independent in code and binary, agree: numpy semi-implicit (repo step) and Wolfram ETDRK2. $F_{\rm exc}$ equals run-12 $F_{D4}$ to $10^{-15}$. The $r_{\rm eff}>0$ control stays uniform, 0/15. Scope: in $L=\pi$, $N=16$ the 24 $D_4$ roots are the only unstable modes, so this shows full-shell beats subset states (hex6/fcc12/stripes), not selection against other lattices. Do not cite it as "$D_4$ dynamically selected". (source: `swarm/run13/adj/a-gd3_RULING.md` §(4), sha256 `ba2dbcc2e3b0…`)
  - **(iii) at $L=3\pi$ (EXP-1312, a-gd3b Q2).** $N=24$ (N32 checks), with the $n^2=18$ unstable shell carrying 312 modes: $(3,3,0,0)\times24$, $(4,1,1,0)\times96$, $(3,2,2,1)\times192$; repo Model B from $10^{-3}$ mean-free white noise. Established (F2/I1, two code- and binary-independent routes): at sliver point P1 $(-0.35,-0.14)$ the end state is a $D_4$ root system in 29/30 pooled runs, $[0.833,0.994]$; these $D_4$s are predominantly *rotated* (among the 41 $D_4$ subsystems of the shell, mixing orbits) and are degenerate with the $(3,3,0,0)$ star and $F_{D4}(L=\pi)$ to $3\times10^{-16}$ at N32. At P2 $(-0.5475,-0.2)$, which has the largest $|r_{\rm eff}|=0.0275$, the $D_4$ fraction is $41/50=0.82$, $[0.692,0.902]$. The remainder ends in a 42-mode rank-4 non-$D_4$ state, which contains 2 $D_4$ subsystems; it lies $7.714\times10^{-4}$ above $D_4$ and is a strict local minimum (F3/I1: N32 Hessian with 0 negative eigenvalues, gap $+0.0445$); the same competitor class also appears at P1, in 1/20 runs. Control P0 is uniform, 0/15 $D_4$. The frozen 10-seed label at P2 is seed-dependent (author "selects", verifier "mixed") and not established; the fraction is the record. The ToE-bar T1.1 kill criterion is not triggered. (source: `swarm/run13/adj/a-gd3b_RULING.md` Q2, sha256 `c42524f43311…`)
  - **Reduced problem (a-gd3b Q2; superseded by the run-14 reduced problem above, kept for the record).** Is $D_4$ the dominant attractor among the competing minima on multi-orbit shells as the box grows and over the sliver? How does the basin fraction $p_{D4}(r,\bar\psi,L)$ behave (about 0.97 at P1 and 0.82 at P2 at $L=3\pi$): does it trend to 1, stay below 1, or fall? And is $D_4$ always the lowest-$F$ state found (so far yes)?
  - **Next attack (a-gd3b Q2; done in run 14 at $L=5\pi$ (EXP-1403), kept for the record).** $L=5\pi$ is the first new competitor box (at P1 the $n^2=50$ shell has 744 modes in 5 orbits; at P2 three shells are unstable, 1776 modes). $L=4\pi$ carries only the 24-vector $(4,4,0,0)$ star and has **no competitors**, so "extend to $L=4\pi$" is refuted as a competitor test; $L=6\pi$ at P1 is the $L=3\pi$ shell scaled by 2. Pre-register $\ge40$ seeds per point with a Wilson interval against the 0.9 threshold; N with the cubic harmonics below Nyquist; save full end-state fields; a lattice-aware classifier and Hessian inertia on every non-$D_4$ end. The $\bar\psi$ prior over the sliver is load-bearing for T1.1 as well as T1.2 (author input).
  - **(ii) barrier input (a-ga10 F-4).** With the full-field barrier $\Delta F^*_\infty\approx119.06$ (G-A10, F2/I1) the one-event leading-log noise strength is $\varepsilon^*\approx\Delta F^*/\ln(\Gamma_0Vt)=11.9/3.98/1.98/1.19$ at $\ln=10/30/60/100$ (arithmetic only; supersedes the a-abst $55.1/18.4/9.18/5.51$ based on 550.93), and the Gaussian Langer prefactor is uncontrolled (G-A10). (source: `swarm/run13/adj/a-ga10_RULING.md` F-4, sha256 `96c3db44c144…`)
  - **Tooling item (a-gd3b Q4.5, open):** the repo analyzer `verification/sim6_units.py` l.30–35, 55–61 scores only the hard-coded $(\pm a,\pm a,0,0)$ star, so any shell with more than one $D_4$ subsystem ($L=3\pi,5\pi,6\pi,\dots$) is mislabelled `other`; a rotation-invariant label (occupied set $\ge0.1\cdot\max$, Gram rank 4, inner products $\{\pm n^2,\pm n^2/2,0\}$, symmetric and reflection-closed) is the proposed fix (branch only, merger's decision); results that relied on the repo label at $L>\pi$ with multi-$D_4$ shells must be re-read. Record fixes for `G-D3b.md` are in `RECORD_FIXES_run13.md`.
  - Pre-run-16-end status (superseded, kept for the record): OPEN-narrowed (run 13, EXP-1305 → EXP-1309 → EXP-1312, rulings a-abst, a-gd3, a-gd3b; run 14, EXP-1403, ruling a-gd3c; run 15, EXP-1503, ruling a-gd3d; merged at the run-15 end-of-run record commit). v94 states no nucleation mechanism, noise temperature or rate (l.317 is simulation noise only). Of the run-12 G-A19 band, $706/768$ points are metastable ($r_{\rm eff}>0$) and 62 barrier-free points form a $\le0.0085$-wide sliver at the spinodal (F3/I1, counts F2-eligible). Sub-question (iii), barrier-free selection, box-scoped: CLOSED at F2/I1 at $L=\pi$; at $L=3\pi$ $D_4$ is the majority attractor but $\ge0.9$ selection is not shown at P2; at $L=5\pi$, $N=32$ (run 14) P1 **selects $D_4$** (80/80 over two routes), P2 is **"mixed" under the frozen 40-seed rule** (39/40 per route, fraction ≈0.975), and the sliver label is **"selects $D_4$ under U\*" under prior U\* (Dragon's choice, swappable)** (F2/I1, box- and point-scoped); at $L=5\pi$, $N=48$ (run 15) P2 reads **"selects $D_4$" at the realized $n=72$** (72/72, Wilson95 [0.949, 1.0]; **C/F3/I1, single route**; per-seed end class and $D_4$ member type reproduced by an independent ETDRK4 route on 8/8 paired seeds, B/F2/I1; label-level F2 not met; the combined 80/80 is data, not a label; the $N=32$ "mixed" stands), and the pooled sliver label "selects $D_4$" stays **under prior U\* (Dragon's delegated choice, swappable)**, unchanged and not re-weighted in run 15 (details below). Box- and point-scoped; not established at any other $L$ or $N$ or in infinite volume; T1.1 stays PARTIAL. (ii) the nucleation barrier $\Delta F^*/\varepsilon$ and (i) the seed source stay open and need Brandon's physical noise strength $\varepsilon$; the $\bar\psi$ prior over the sliver was delegated by Brandon to Dragon (2026-11-27 02:23 CST) and set to U\* (D-1403-prior, swappable). (source: `swarm/run14/adj/a-gd3c_RULING.md` §4, sha256 `ca0aebed68bd…`; `swarm/run15/adj/a-gd3d_RULING.md`, sha256 `2ae876b00d686b0cf720e302860a12c496fdb81f88632a43a97f1273b77c4297` §R7)
  - Pre-run-15-end status (superseded, kept for the record): OPEN-narrowed (run 13, EXP-1305 → EXP-1309 → EXP-1312, rulings a-abst, a-gd3, a-gd3b; run 14, EXP-1403, ruling a-gd3c; merged at the run-14 end-of-run record commit). v94 states no nucleation mechanism, noise temperature or rate (l.317 is simulation noise only). Of the run-12 G-A19 band, $706/768$ points are metastable ($r_{\rm eff}>0$) and 62 barrier-free points form a $\le0.0085$-wide sliver at the spinodal (F3/I1, counts F2-eligible). Sub-question (iii), barrier-free selection, box-scoped: CLOSED at F2/I1 at $L=\pi$; at $L=3\pi$ $D_4$ is the majority attractor but $\ge0.9$ selection is not shown at P2; at $L=5\pi$ (run 14) P1 **selects $D_4$** (80/80 over two routes), P2 is **"mixed" under the frozen 40-seed rule** (39/40 per route, fraction ≈0.975), and the sliver label is **"selects $D_4$ under U\*" under prior U\* (Dragon's choice, swappable)** (F2/I1, box- and point-scoped; details below). Not established at any other $L$ or in infinite volume; T1.1 stays PARTIAL. (ii) the nucleation barrier $\Delta F^*/\varepsilon$ and (i) the seed source stay open and need Brandon's physical noise strength $\varepsilon$; the $\bar\psi$ prior over the sliver was delegated by Brandon to Dragon (2026-11-27 02:23 CST) and set to U\* (D-1403-prior, swappable). (source: `swarm/run14/adj/a-gd3c_RULING.md` §4, sha256 `ca0aebed68bd…`)
  - Pre-run-14-end status (superseded, kept for the record): OPEN-narrowed (run 13, EXP-1305 → EXP-1309 → EXP-1312; rulings a-abst, a-gd3, a-gd3b; merged at the run-13 end-of-run record commit). v94 states no nucleation mechanism, noise temperature or rate (l.317 is simulation noise only). Of the run-12 G-A19 band, $706/768$ points are metastable ($r_{\rm eff}>0$) and 62 barrier-free points form a $\le0.0085$-wide sliver at the spinodal (F3/I1, counts F2-eligible). Sub-question (iii), barrier-free selection: CLOSED at F2/I1, box-scoped, at $L=\pi$; moved to $L=3\pi$, where $D_4$ is the majority attractor but $\ge0.9$ selection is not shown at P2 (details below). (ii) the nucleation barrier $\Delta F^*/\varepsilon$ and (i) the seed source stay open and need Brandon's physical noise strength $\varepsilon$ and the $\bar\psi$ prior / measure on $(r,\bar\psi)$ (author inputs).
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-E task 11, C10; task 15, B4; no grade). Stated open in the manuscript.
- **What we know:** first-order transition (§II.9); the $D_{4}$ phase must be
  nucleated across a barrier at $\bar{\psi} = -0.18 ($barrier top $A_{small} = 0.0098$,
  F = +0.000039 at the operating point; homogeneous barrier
  $3.8585\times10^{-5}$ at $A_{max} = 0.00980059)$. No nucleation mechanism or rate is
  stated (§II.9 line 641: "Any cosmological account within this
  framework must supply a nucleation mechanism").
  **2026-11-14 (noise-nucleation chat 923db040, partial bundle):** negative result — no transition-gate crossings in the tabulated ordinary runs (**128/192 tabulated**, 0/32 per configuration) or the bounded adaptive-splitting search; per-configuration 95% upper bound on gate entry by model time 40 is $8.94\%$ (Clopper–Pearson $0/32$: $1-0.05^{1/32}=0.0893681989862648$), a **per-configuration gate-entry bound, NOT a selection rate**. [Run-12 record fix (EXP-1200 R-INV item 4): the earlier text paired "192 ordinary runs" / "pooled $0/192$ would be $1.55\%$" with the $n=32$ bound; only 128 of 192 runs are tabulated, so no pooled 0/192 figure is supported and it is withdrawn.] The null coheres with the local radial-envelope saddle ($550.930573$ at $dr=0.5$): at barrier/noise $\approx 34$ the Kramers factor $\exp(551/16) \approx 9.0\times10^{14}$ predicts $\sim 10^{-13}$ expected hits per run, so the null is expected, not evidence against nucleation. Open item: re-run the audit when the chat's 7 files land, checking the 192-vs-160 count discrepancy first (192 = code's 6-config default $\times 32$; bundle has 160 in `ensemble.log`, 128 tabulated).
- **What would close it:** a nucleation mechanism and rate — what
  nucleates the $D_{4}$ phase, at what temperature T\*, with what strength $\alpha$
  and duration $\beta/H ($task 15 requirements list, item 5). "These three
  numbers are the entire input to a first-order phase-transition GW
  spectrum."
- **Owner:** Co-scientist task (new, theory) / Brandon's call.

### G-D4 — Gravitational-wave forward model: OPEN-narrowed (run 13; was ABSTAIN — no stated model)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; was ABSTAIN); record verdict: v94 states no GW model ("gravitational wave" 0; graviton/tensor only at l.960), and within v94 the radiation sector (for $\alpha$) and $H$ (for $\beta/H_*$) are absent while $T_*$ needs the unit map G-C8. Template lookup only (Caprini et al., arXiv:1512.06239v2 eq. (15) = JCAP 04 (2016) 001 eq. (2.10); sound-wave peak, $v_w=1$, $g_*=100$; Track E C/I1, not an IRH prediction): $25$ Hz ↔ $T_*\approx1.3\times10^{5}$–$1.3\times10^{7}$ GeV, $3$ mHz ↔ $16$–$1600$ GeV, $10^{-8}$ Hz ↔ $5\times10^{-5}$–$5\times10^{-3}$ GeV for $\beta/H_*=10^3$–$10$. Observational target: LVK O3 $\Omega_{\rm pt}<5.0\times10^{-9}$ (bubbles) / $5.8\times10^{-9}$ (sound waves) at 25 Hz (Romero et al. 2021), stated only for $T_*>10^8$ GeV, so it is outside the lookup's range. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-E task 15; the ABSTAIN is the report's central result, not a failure of effort). All 11 observable rows UNSTATED.
- **What we know:** "gravitational wave" occurs 0 times in the manuscript
  text; "graviton" 1 (line 1383 only); "tensor" 1 (line 1376 only).
  VI.1–VI.7 contain no GW prediction. Blockers B1–B6 (task 15 §4) all
  stand: B1 no expansion history; B2 dimensional assignment undecided
  (§IX.2 A/B/C); B3 Einstein equations not recovered / tensor sector
  unrecovered (effective metric "obeys the substrate's own equation of
  motion, not $G\mu\nu = 8\pi T\mu\nu$"; "the two transverse-traceless graviton
  polarizations is a separate and substantially harder [problem]"); B4 no
  nucleation mechanism, no $\bar{\psi}$ mechanism (§IX.5); B5 no photon or baryon
  coupling; B6 no stated cosmological initial conditions. Any
  phase-transition GW estimate from the Task 11 barrier numbers FAILED
  as a derivation (the barrier is substrate energetics at fixed (r, $\bar{\psi})$,
  not (T\*, $\alpha, \beta/H))$.
- **What would close it:** the 9-item requirements list (task 15 §5), in
  order: (1) expansion history; (2) dimensional assignment (G-C8);
  (3) tensor sector — recover the two TT graviton polarizations and
  state the equation they obey ("Until then, every GW row stays
  ABSTAIN"); (4) Einstein recovery or a stated replacement; (5)
  nucleation mechanism and rate (T\*, $\alpha, \beta/H)$; (6) mechanism fixing $\bar{\psi}$
  or a stated prior; (7) photon and baryon couplings; (8) initial
  perturbations (scalar spectrum amplitude/tilt $n_{s}$, tensor spectrum
  amplitude/ratio r, or a derivation from substrate dynamics); (9) a
  monopole number (dilution factor or breaking pattern). "Items 3 and 5
  are the binding constraints for GW; items 7 and 8 for CMB. Items 1–2
  gate everything." One partial bridge (§6): the transition is first
  order and VI.6 states a defect spectrum, so "the *shape* of a future
  IRH GW prediction is visible: it would be a phase-transition spectrum,
  not an inflationary one" — but it does not reach the grid, because a
  phase-transition spectrum is fixed by (T\*, $\alpha, \beta/H, v_{w})$ and the
  manuscript supplies none of the four. A stated nucleation rate with
  T\*, $\alpha$, $\beta/H$ would make G4 computable with a standard template, and the
  LVK O1–O4a first-order-phase-transition constraints would then bite.
- **Owner:** Brandon's call (future manuscript work — guide §12 Q4:
  attempt the requirements list in a future IRH version?$) \to$ Co-scientist
  task (forward-model once the inputs exist). A newer manuscript version
  (v94+) would need a fresh extraction.

### G-D5 — CMB forward model: OPEN-narrowed (run 13; was ABSTAIN — no stated model)

- **Status/grade:** OPEN-narrowed (run 13, EXP-1305; was ABSTAIN); record verdict: v94 states no CMB model (CMB / microwave / photon / baryon 0; "inflation" only as a monopole remedy, l.748), and item 7 (photon/baryon couplings, inv l.1042–1043) has no sector. Reduced problem (item 8): does IRH contain a superhorizon adiabatic mechanism (Planck 2018: $n_s=0.9649\pm0.0042$, adiabaticity stringently tested)? If not, any IRH defect contribution must be subdominant: for string-type defects Planck 2013 XXV gives $f_{10}<0.015$ (NG) / $<0.028$ (AH) at 95%, and other defect classes need their own bound (Track E C/I1); author input needed. (source: `swarm/run13/adj/a-abst_RULING.md` §4, sha256 `6db0a198e48a…`)
  - Pre-run-13-end status (superseded, kept for the record): ABSTAIN (WS-E task 15; same requirements list as G-D4). All CMB rows UNSTATED.
- **What we know:** "CMB" / "cosmic microwave" occur 0 times; "photon"
  0; "baryon" 0. Instrument responses are verified and on record for
  when a model exists (Planck \$2018 $n_{s} = 0.9649 \pm 0.0042$$; BK\$18 r_{0}.05$ <
  0.036, $\sigma(r) = 0.009$; newer combination r < 0.032; CMB-S4 design
  $\sigma(r) < 5\times10^{-4})$. Items 7 and 8 of the requirements list are the binding
  constraints for CMB.
- **What would close it:** the same 9-item requirements list as G-D4,
  with photon/baryon couplings and initial perturbations (items 7–8) as
  the binding constraints.
- **Owner:** As G-D4.

### G-D6 — No independent work citing or discussing IRH was found

- **Status/grade:** CLOSED as a strengthened scoped bound (run 11, EXP-1109): 103 logged queries, 0 independent works (R1); the verifier's own >30 requests across 7 sources find 0; the planted citation was rejected. The universal negative stays **ABSTAIN**. Track E C, I1, label [C], rung 1. The standing G-D6.2 B (scoped bound) record from the 2026-11-13 sweep-6 audit, below, is untouched. Trace `run11/adj/G-D6_trace.md`. Earlier status: INCOMPLETE-EVIDENCE. Gemini Sweep 6 (Task mode, 2026-11-13) audited 2026-11-13: **MISS** confirmed — zero independent works citing or discussing IRH; G-D6.1 (final) B CONFIRMED; G-D6.2 B (scoped bound) / ABSTAIN (universal negative) CONFIRMED, re-anchored on the Argon run. **Model-label correction:** the follow-up run was **Gemini 4 Hydrogen, not Argon** — cite it as Hydrogen; the two runs are one artificial pipeline ($\to$ I1), not two independent verifications. **Independence correction: G-D6.2 $I2 \to I1$** (the initial report's I2 is refuted as an overclaim; grade impact none — the $I1 \to C$ bound was repealed 2026-11-12). G-D6.3 F2 CONFIRMED and STRENGTHENED (Chaudhary 88-page full-text check closes the pp. 65–88 gap).
- **What we know:** no independent work citing/discussing IRH was found
  in the 63-query / 73-paper retrieval. "A different query set could
  find something."
- **What would close it:** a retrieved independent work engaging IRH
  (which would change M8), or a wider retrieval that still finds none
  (which strengthens the bound without proving the negative).
- **Owner:** Literature (retrieval watch).

### G-D7 — No findable Wise Journal revision record

- **Status/grade:** INCOMPLETE-EVIDENCE (WS-E task 14, M9;
  search-bounded absence).
- **What we know:** the IRH manuscript is under revision with the Wise
  Journal of Astrophysics and Astronomy (Gmail record), with a
  processing-charges invoice outstanding; no findable revision record
  was retrieved.
- **What would close it:** a located revision record, or Brandon's
  statement of the revision's status.
- **Owner:** Brandon's call (he holds the correspondence) / literature
  (retrieval watch).

### G-D8 — Klein (2001) caveat on the 3D validation

- **Status/grade:** Open question for Brandon (WS-E task 14, F1, grade C).
- **What we know:** Klein (arXiv:cond-mat/0104342, 2001) argues AM's BCC
  solutions are *unstable* — "the cubic term that selects BCC also
  destabilises it, and the stable 3D solution may be different." IRH
  v93.1 §V validates its selection principle in 3D by recovering BCC
  (the AM result). The finding "does **not** touch the structural
  affinity (Gate $2\dots)$, but it does bear on the *evidence* for IRH's
  mechanism: the manuscript's 3D check should be read as 'recovers the AM
  prediction', not 'recovers an established fact'." A stability analysis
  of the IRH \$4$D D_{4}$\$ solution is the direct analogue of the missing check.
- **What would close it:** acknowledging the caveat in a future revision
  (Brandon's call), and/or a stability proof for the IRH $D_{4}$ solution
  (which would retire F1's analogue) or a demonstration that AM's BCC is
  stable (which would retire F1).
- **Owner:** **Brandon's call** (acknowledge in the manuscript?$) \to$
  Co-scientist task (stability analysis of the \$4$D D_{4}$\$ solution).

### G-D9 — Selection-principle change SSRN $\to v93.1$: acknowledge it?

- **Status/grade:** Open question for Brandon (WS-E task 14, F2, grade C).
- **What we know:** the same-author SSRN predecessor selected by
  *maximal cymatic complexity* and obtained **dimension 8**; v93.1
  selects by **$S = \tau^{2}/q_{4}$** and obtains **$D_{4}$**. "The selection principle
  is therefore **version-dependent**." It currently is not acknowledged
  in the manuscript's history, as far as the retrieved record shows; the
  reason for abandoning maximal cymatic complexity is a question for the
  author.
- **What would close it:** acknowledging the change in the manuscript's
  history (Brandon's call), with the reason for the change stated.
- **Owner:** **Brandon's call alone.**

### G-D10 — IRH alone in the (2,2) corner: a structural fact, not evidence; no independent corroboration

- **Status/grade:** Open (narrowed); grade C — strengthened bound (WS-E task 14, M6, C/I1/F1). DECIDED 2026-11-12 ~19:11 CST by the assistant under Brandon's standing decision autonomy ("act as I would"); his widget tap for this option was withdrawn by his "disregard last message" instruction immediately after, so the call is the assistant's, on the audit's evidence. The broad claim stays overturned (audit grade B); the gap continues in narrowed form. **Audit landed 2026-11-12 (Gemini Sweep 1 audit):** the overturn stands under the stated three-criteria definition (IRH is not alone in the (2,2) corner; SSM (2,2,2)); the conditional sub-verdict is preserved at grade C — narrowed to spectral/Turing-only selection, no retrieved approach occupies the spectral-only (2,2) corner (SSM sits at (2,1,2), Lee at (2,1,1), Four Null at (2,1,1) under that reading). What would close the narrowed form: a retrieved approach with emergent spectral/Turing selection in the (2,2) corner, or a wider retrieval that still finds none.
- **Record note (run 12, EXP-1200 R-INV; record fix only, status above unchanged):** the heading's "IRH alone in the (2,2) corner" and "What we know" below ("IRH is alone in the (substrate 2, selection 2) corner") are contradicted for the literal (2,2) corner by **G-E10** (CLOSED, run 11; FoR rescored run 12: 3 non-IRH LITERAL (2,2) entries plus FoR $(2,1)$ on full text v2, run 13 [was: "FoR contested"; a-b1 Q4], SSM and quantum graphity robust). Read them as the narrowed spectral/Turing-only form; see G-E10.
- **What we know:** on the three structural criteria, no retrieved
  approach is close to IRH on all three at once; IRH is alone in the
  (substrate 2, selection 2) corner. GFT is closest on ontology
  (Gate 1 passes ontology, mechanism fails); AM/LP is closest on
  selection (Gate 2 passes mechanism, ontology fails — "the only gate in
  this report that passes at the mechanism level"); AS is furthest on
  ontology and strongest on stated quantitative predictions. Retrieval is
  bounded by 63 queries / 73 papers — "an approach not retrieved is not
  scored"; most likely miss is a small emergence programme at (2,2).
  Contestable scores (Verlinde substrate 1 vs 0; causal sets selection 1
  vs 0) do not change M3/M4/M6; GFT substrate ambiguity (quanta *of*
  geometry vs substrate *under* geometry) could drop GFT to 1 and make
  Volovik the ontology leader — reason M3 is grade C, not higher.
  Narrowed 2026-11-12: selection means emergent spectral/Turing
  bifurcation specifically, not free-energy/kinematic lattice
  crystallization — under that reading SSM sits at (2,1,2), Lee at
  (2,1,1), Four Null at (2,1,1), and no retrieved approach occupies the
  corner.
- **What would close it:** the broad claim ("IRH alone in the (2,2) corner") is already overturned — SSM (2,2,2), audit grade B; that overturn stands and is recorded, not re-litigated. In the narrowed form (spectral/Turing-only selection), what would close it: a retrieved approach with emergent spectral/Turing selection in the (2,2) corner; or a wider retrieval that still finds none (strengthening the bound at C).
- **Owner:** Literature (retrieval watch; the torus-node paper, G-C14,
  is the first candidate to check against the map).

### G-D11 — Full-field (beyond one-mode) bifurcation computation: blocked on missing inputs, not compute

- **Status/grade:** Open; costed, not run (WS-E task 11 §8).
- **What we know:** a full-field bifurcation computation would shift the
  curves by ~1%. It is blocked on missing inputs (the band-scan code with
  sub-pattern free energies; the $w_{6}$ term form — see G-A1, G-A8), not on
  compute. No GCP spend was proposed for it.
- **What would close it:** the missing inputs stated (G-A1, $G-A8) \to$
  then the computation.
- **Owner:** Brandon's call (state the inputs$) \to$ Co-scientist task
  (compute; costed first).

### G-D12 — Task 14 S5 blending / S6 tournament / S7 formal verification: NOT RUN by design — RECORDED

- **Status/grade:** NOT RUN by design (WS-E task 14). Not counted as a
  closable gap.
- **What we know:** S5 blending NOT RUN (gated affinities partial and
  mutually incompatible); S6 tournament NOT RUN (no candidates to
  evolve); S7 formal verification NOT RUN (claims comparative/historical,
  not formal).
- **What would close it:** nothing — these stages are gated on candidates
  that do not exist. If a (2,2) approach is ever retrieved (G-D10), S5/S6
  become runnable.
- **Owner:** None (recorded; gated).

---

## Group E — Programme-level, provenance, and audit-scope gaps

### G-E1 — The "Compare $D_{4}$ Selection Frameworks" gap memo — LOCATED and AUDITED (2026-11-12)

- **Status/grade:** LOCATED. Closed as a provenance gap by the pull + audit of 2026-11-12 (it was recorded NOT LOCATED in the first issue of this inventory; see the correction note below).
- **What we know:** the 16th task, finished overnight Nov $9\to10$ by Academia Co-scientist; source email "Co-scientist finished: Compare $D_{4}$ Selection Frameworks", sent Mon, 9 Nov 2026, 5:31 PM CST (Gmail message `1a1c2a6dead2cefa`, verified by direct lookup — NOT Nov 10 as first recorded). Excluded from the 15-task programme by the brief ("DONE already$\dots$ audit of its three files is a separate item (needs Academia login) and is NOT part of this programme"). Its three files were pulled from the task chat (https://www.academia.edu/co-scientist/chats/8bb74cc0-be71-462b-b925-7103744be2d3) on Brandon's "Do both" (2026-11-12 13:48 CST) and audited claim-by-claim the same day:
  - `compare-d4-frameworks/framework-matrix.md` — 15,059 B, md5 `1b4c5388db42f831ee24ccb2e5aea070`
  - `compare-d4-frameworks/gap-memo.md` — 11,495 B, md5 `6b5a91a08038a1f7af997847809c815a`
  - `compare-d4-frameworks/verification-audit.md` — 4,877 B, md5 `726a851d1887f8330e1499294ea80d75`
  - Audit: `compare-d4-frameworks/AUDIT_compare-d4-frameworks_2026-11-12.md` (591 lines) — 189 claims: 166 VERIFIED, 7 CORRECTED, 0 REFUTED, 16 ABSTAIN; no IRH grade moves. Its headline finding — the gap between *selecting* the $D_{4}$ shell and *spontaneously reaching* its full 24-mode pattern — is the gap the running 4D field test attacks (G-A5).
- **What would close it:** done — pulled and audited 2026-11-12. The memo's gaps (G1–G5) restate/sharpen gaps already in this inventory and close none of them.
- **Owner:** closed. **Correction note:** the first issue of this inventory dated the task/email "2026-11-10"; the email is Nov 9, 5:31 PM CST (verified by Gmail lookup). Nov 10 was the day the task was flagged to Brandon, not the email's date.

### G-E2 — Hark §3: "the round-1 review had $\approx [-0.235, -0.14]$ with stripes/A2/A3 included" — source NOT LOCATED

- **Status/grade:** CLOSED as a record verdict (run 12, EXP-1212): source **not located**, so the **attribution is dropped**. Local workspace, VM (read-only) and Drive were searched (grep lists in `run12/w-lit/grep/`, `run12/v-lit/grep/`). The only primary $-0.235$ is WS-C task 1's band $(-0.235,-0.125)$ (l.219), computed under the one-mode ansatz **without** stripes. The record therefore cites WS-C task 1 l.219 for the band and drops 'round-1 review … with stripes/A2/A3'. Track E C/I1, with absence scoped to the searched corpora; reopen if Hark's round-1 review is produced. Trace `run12/adj/G-E2_trace.md`. (Was: UNVERIFIED.)
- **What we know:** searched the 2026-10-30 deepest-research report, the
  v5 test report, the repo CORE.md, the task-14 report, and the
  manuscript text — no $[-0.235, -0.14]$ band and no "stripe" competitor
  set appears in any of them (the manuscript's band is "$-0.33$ ≲ $\bar{\psi}$ ≲ 0.03
  depending on quench depth", line 528; the manuscript contains no
  "stripe"). The $-0.235$ lower edge coincides with WS-C's measured edge,
  which makes the attribution suspicious. It may come from a review
  document Hark holds that is not in this workspace; from this side it
  cannot be cited.
- **What would close it:** locating Hark's source document, or dropping
  the attribution.
- **Owner:** Local Muse verification (search) / Hark (produce the source).

### G-E3 — REVISION_PLAN citations (B1/R4/R6/Step 1.2): no such document in the workspace

- **Status/grade:** CLOSED as a record verdict (run 12, EXP-1212). The citations are **not located** and are **dropped**. No REVISION_PLAN / 'Step 1.2' / B1–R4–R6-numbered plan exists in the local workspace, on the VM (read-only) or in Drive before Hark's audit (2026-11-10). Every hit is Hark's audit or a later derivative. B1 is cited to the manuscript text (G-B7), and the R4 need to the package (G-A20). Track E C/I1, with absence scoped to the searched corpora. Reopen if Hark's REVISION_PLAN is produced. Trace `run12/adj/G-E3_trace.md`. (Was: UNVERIFIED.)
- **What we know:** Hark cites "REVISION_PLAN 1.1" (for B1) and
  "Step 1.2" (for R4). Full-tree grep for REVISION_PLAN/UNDERDETERMINED
  found only the skill prompt files and a WS-D table entry using
  UNDERDETERMINED as a grade word. No REVISION_PLAN document exists
  anywhere in the workspace. The B1 substance stands on the manuscript
  text (G-B7); the R4 need is real (G-A20); the citations do not verify.
- **What would close it:** locating the document, or dropping the
  citations and citing the manuscript text / package directly.
- **Owner:** Local Muse verification (search) / Hark (produce the source).

### G-E4 — Hark §6.5 human-gate repeal: provenance — RESOLVED (2026-11-12)

- **Status/grade:** CLOSED. Provenance caveat resolved.
- **What we know:** the audited Hark document opens with an amendment
  dated 2026-11-10 22:33 CST stating Brandon repealed the HLRE §6.5
  human-gate requirement *for this assessment*. That repeal was recorded
  in Hark's document, **NOT in the reviewer's own conversation record
  with Brandon** — until 2026-11-12 14:07 CST, when Brandon stated the
  repeal himself, in conversation, in wider scope ("from your assesment
  and all future assesments"). The repeal is now in the conversation
  record. Amendment note: `HLRE-6-5-HUMAN-GATE-REPEAL-2026-11-12.md`.
  Nothing in the review depends on the repeal for its Track E conclusions
  (WS-A's A/B grades fall to C on the independence bound alone), but the
  Track F two-route $F3\to F2$ regrades DO rest on the amendment's terms —
  and their extension to WS-D is now decided (G-C17 closed, G1/G5/$G8/G12 \to F2)$.
- **What would close it:** done — Brandon's in-conversation repeal, 2026-11-12.
- **Owner:** closed.

### G-E5 — WS-B characteristic-p Gröbner dim/degree of the chart system: 101, 3, 7 DONE; p = 5 OPEN (narrowed run 13: pure dimension 3, CI; degree undetermined)

- **Status/grade:** OPEN-narrowed (run 12, EXP-1206 + EXP-1206-m; run 13, EXP-1302, rulings a-ge5p5 and a-ge5a1; run 14, EXP-1402, ruling a-ge5: $p=5$ degree OPEN, no further narrowing, interval unchanged; run 15, EXP-1502, ruling a-ge5f: $p=5$ degree OPEN, interval $[9171,40959]$ not narrowed (C/I1); run 16, EXP-1602, run-16 ruling a-ge5: $p=5$ degree OPEN, interval $[9171,40959]$ unchanged (C/I1)). Three of four characteristics are closed at F2/I1: Singular 4.4.1 and msolve 0.9.5 agree. $p=5$ is OPEN, narrowed in run 13: $V(I_5)$ is pure of dimension 3 and $I_5$ is a complete intersection ($\operatorname{ht}=\mu=14$), but the degree is undetermined (see the G-E5 ($p=5$) run-16, run-15, run-14 and run-13 bullets). This is Jacobian-conjecture work, not IRH physics.
  - **G-E5 (p=5 degree): OPEN (run 16, EXP-1602, run-16 ruling a-ge5 §R11).** Ruled wording (a-ge5 §R11, verbatim): **G-E5 (p=5 degree): OPEN.** $V(I_5)\subset\mathbb A^{17}_{\overline{\mathbb F}_5}$ pure dim 3, CI, CM (run 13, B/I1). $9171\le\deg\bar V\le40959$ (C/I1), not narrowed in runs 14–16. Run 16 (EXP-1602; I1; Singular 4.4.1 + msolve 0.9.5, same binaries in both lanes, shared FLINT): with the tops added by the degBound-13/14 std of $I_5$, stratum $(2,0)$ of $V(\text{tops})\cap H_\infty$ drops from affine dim 3 to 2 (B/I1, F2 with caveats; no witness element named), so all 14 strata and hence all 68 mixed charts are ≤2 via the strata lemma (B/I1). $\{\alpha=0\}\cap V(\text{tops})$ stays projective dim 3 at degBound 14 on two engines (B/I1, F2 with caveats, negative and scoped to these element sets). A 9-piece facstd cover of it (not a prime decomposition; degrees are ideal multiplicities; dims on three engines incl. Wolfram, B/I1) has two proj-dim-3 pieces, comp 2 ($b_8=b_9=0$, mult 126) and comp 8 ($b_7=b_8=b_9=0$, mult 84), primality undecided. By purity these are uncut pieces of $V(\text{tops})$, not of $\bar V$. D-1602a/b not met; the section-certification step (C-1502) stays blocked.
    - **Record corrections to carry (a-ge5 §R11):** "#G 480" (not 840) for run-15 stratum (2,0); "E6 12012" (not 12102); "tops added by degBound 13/14" (not "degree-13/14 tops"); "facstd pieces" (not "components").
    - **D-1602a: NOT MET as worded (a-ge5 §R1).** "Components" means irreducible components; the nine pieces are a Singular `facstd` cover (pieces 3, 6, 7 and 9 split into 2–3 primes; piece 7 has mixed dimension; pieces 3–9 are non-reduced; pieces 2 and 8 are undecided). Established: **F-1602a′** — the 9 facstd piece ideals of $\{\alpha=0\}\cap V(T'\cup T5(10..12)\cup K'_{14})$ have cone Krull dims 3,4,2,2,2,3,3,4,3 (proj 2,3,1,1,1,2,2,3,2) and ideal multiplicities 4,126,13,16,12,20,8,84,58 (B/I1, Track F F2 with caveats: the Wolfram leg is binary-independent and covered only these dims and Hilbert degrees; every route read the Singular-written generator files; Singular and msolve share FLINT). The cover property rests on Singular `facstd` alone (C/I1, F3). Prime splits of pieces 1, 3–7, 9 and non-reducedness of pieces 3–9: C/I1, F3 (verifier minAssGTZ plus the adjudicator's multiplicity arithmetic). Allowed wording: "{α=0}∩V(T′∪T5(10..12)∪K′14) has a 9-piece facstd cover (not a prime decomposition) with proj dims 2,3,1,1,1,2,2,3,2 (three engines incl. Wolfram); listed degrees are ideal multiplicities of the piece ideals, not degrees of reduced components; the two proj-dim-3 pieces (comps 2, 8) are of undecided primality." Forbidden: "the 9 components", "degree 126/84 components", "D-1602a met".
    - **D-1602b: NOT MET (a-ge5 §R2), for every piece:** no witness element is named, and the frozen family route (c5) never ran validly. Established: **F-1602b′** — stratum $(2,0)=\{a_1=0,\ a_2b_0\ne0\}$ of $V(T'\cup T5(10..14)\cup K'_{14})$ has affine dim **2** (B/I1, F2 with caveats: shared FLINT; same Singular and msolve binaries in both lanes, so cross-lane routes are code-independent only; the forms added by degBound 13/14 come from one Singular std; $V(\text{tops})$ is an upper-bound object). Corollary (B/I1): $\overline{F_{02}},\overline{F_{11}}\not\subseteq V(\text{tops})$ — "cut by the run-16 element set (no witness named)", never "D-1602b met for F02/F11". The drop is attributed to the tops added by the degBound-13/14 std (B/I1, a corollary of set inclusion plus two graded dims, not a separate measurement). Naming: every T5 top has degree ≤11, so write "tops added by the degBound-13/14 std", never "T5(13)/T5(14) forms" or "degree-13/14 elements".
    - **No-cut outcome: APPLIES (a-ge5 §R3).** $\{\alpha=0\}\cap V(T'\cup T5(10..14)\cup K'_{14})$ has projective dim 3 on two engines (B/I1, F2 with caveats). Comps 2 and 8 survive individually (Singular compchk, C/I1, F3). The adjudicator's degree-336 observation (the dB13/14 additions cut none of the 3-dim cycle) is ungraded, a run-17 verifier re-check item. Reported with generators (exactly $b_8=b_9=0$ on comp 2 and $b_7=b_8=b_9=0$ on comp 8 among the short generators), not a parametrisation; primality undecided. Purity reading (binding): these are uncut pieces of $V(\text{tops})$, not pieces of $\bar V\cap H_\infty$, which has projective dim 2.
    - **D-1502 and C-1502 (a-ge5 §R4–§R7):** "If ALL pieces drop" not triggered; D-1502 half 1 NOT MET (B/I1, F2 with caveats, negative, scoped to the element set). **F-1602-68** (B/I1, F2 with caveats; strata lemma B [MV]4D/I1): "with T′∪T5(10..14)∪K′14, all 14 strata, and hence all 68 mixed charts, have affine dim ≤2 via the strata lemma" — recorded as "all 68 charts ≤2 via the strata lemma (B/I1)", not as "D-1502 half 2 met (run 16)" and never as "68 per-chart runs"; a run-17 EXP may freeze it as a pass condition before any new result. C-1502 not reached, step 4 correctly not authorised, no narrowing. Kill not triggered. Step 2(ii) slices: no data (caps), SCOPING only. c0 measuring chunk PASS, no halt (`S_union_S2b14.ms` rebuilt with sha `52b47e60…` = run 15; record grade B, I1).
    - **c3/c5 incident (a-ge5 §R9):** everything c5 printed is invalid (fam images, first witness, compchk counts, the msolve comp+U legs, the restated `COMP … mult` lines); the c3 msolve leg gave no value (memcg OOM, rc 143); the `c3.done` and `c5.done` markers are not evidence of completion. The c3 Singular part is a valid single-engine datum, reproduced by c4 and by the verifier's U14. **No graded item depends on c3 files or c5 outputs.**
    - **Propositions (grade D, steering only; a-ge5 §R10):** PS-R16-7 (i) KILL-TEST RUN, not killed; PS-R16-7 (iii) KILL-TEST RUN, not killed — recorded only as "hypothesis (D) 'generic degree of $W\to D$ is 1/small' survived one kill test: fibre count 1 at one random point of $W(\mathbb F_{65521})$; 1144 is the $\mu_{17}$-special value", never "generic degree = 1"; PS-R16-7 (ii) ADOPT-AND-TEST as a run-17 draft (not frozen, not run), any bound from it conditional and capped at C/I1, and $\deg\bar W_{\mathbb Q}$ is never "the char-0 degree"; PS-R16-8 (G-E5 part) ADOPT-AND-TEST. None was rechecked by the verifier.
    - **Sharpest reduced problem (a-ge5 §R12).** Find, for each proj-dim-3 component of $\{\alpha=0\}\cap V(T'\cup T5(10..14)\cup K'_{14})\subset\mathbb P^9_b$ (all inside facstd comps 2 and 8, which lie in $\{b_8=b_9=0\}$ and $\{b_7=b_8=b_9=0\}$), an element of $I_5$ (or of $I_5^h:h^\infty$) whose top does not vanish on it. Purity guarantees such elements exist. Also name one witness each for $\overline{F_{02}}$ and $\overline{F_{11}}$. Everything else at $H_\infty$ is now ≤2 (68 charts via the strata lemma; $\{\beta=0\}$ proj dim 2 from run 14).
    - **Next attack (ruled order, a-ge5 §R12):** (1) rerun c3/c5 under an addendum with the verifier's presentation — msolve on the α=0-restricted 10-variable union, archive per engine before the msolve step — then c5 unchanged for named witnesses on F02/F11 on both engines and compchk on comps 1–9 on both engines (this can meet D-1602b for F02/F11; it cannot cut comps 2/8); (2) primality and parametrisation of comps 2 and 8 after eliminating the linear generators (addendum needed); (3) witnesses beyond degBound 14 on comps 2/8 — price a degBound 15/16 std first, or a weighted homogenised std localised near comps 2/8 with seed and field frozen; (4) PS-R16-7 (ii) as an independent, conditional upper-bound route, never a narrowing until flatness and good reduction are opened; (5) driver fixes (fail markers, per-engine archive, dependency gating) before any driver rerun.
    - Record facts confirmed this run (a-ge5 §R8): run-15 stratum (2,0) **#G = 480** ("840" refuted; run-15 log_S3P1.txt:40); T′ family count **E6 = 12012** ("12102" corrected; the seven family counts sum to the T′ total 18253 only with 12012). Record fixes in `RECORD_FIXES_run16.md`.
    - (source: `swarm/run16/adj/a-ge5_RULING.md`, sha256 `ddceb08ba454e85d2f8189564599656631b7c0a665f148822b8c0a826912b877` §R0–§R12)
  - **Run-15 record (superseded as the current $p=5$ note at the run-16 end-of-run record commit, kept): G-E5 (p=5 degree): OPEN (run 15, EXP-1502, ruling a-ge5f §R6).** Ruled wording (a-ge5f §R6): $V(I_5)\subset\mathbb A^{17}_{\overline{\mathbb F}_5}$ pure dim 3, CI, CM (run 13, B/I1). $9171\le\deg\bar V\le40959$ (C/I1), not narrowed. Run 15 (EXP-1502, B/I1 F2-with-caveats, two engines × two lanes): the tops of T′∪T5(≤12)∪K′(dB≤14) leave two projective-3-dim pieces of $V(\text{tops})\cap H_\infty$: $\{\alpha=0\}$ and stratum $(2,0)=\{a_1=0,a_2b_0\ne0\}$. Every other stratum is ≤2 (strata lemma, B/I1). By purity $\bar V\cap H_\infty$ has dim 2, so these are uncut pieces of $V(\text{tops})$, not of $\bar V$. Stratum (2,0) = two 3-dim primes (recon, ungraded). The section-certification step is blocked on witnesses of higher degree.
    - **D-1502 half 1: NOT MET** — $\{\alpha=0\}\cap V(T'\cup T5(10..12)\cup\mathrm{top}K'_{12,14})$ has affine dim 4 (projective dim 3) on both engines in both lanes; B/I1, F2 with caveats (shared FLINT; T5 and K′ from a single Singular std per lane on one binary; upper-bound objects, $V(\text{tops})\supseteq\bar V\cap H_\infty$); a negative result scoped to these element sets. This answers run-14 open item (e) (T′∪T5 on $\{\alpha=0\}$: computed, not cut).
    - **D-1502 half 2: NOT MET on its literal wording** — chart $(2,0)=\{a_2=1,\ tb_0=1\}$ is one of the 68 charts and contains stratum (2,0), affine dim 3 on two engines in two lanes (pass 2 unchanged); chart (2,0) has affine dim exactly 3 (its other piece $\{a_1\ne0,b_0\ne0\}$ is empty). The other 13 strata are ≤2 on two engines (B/I1, F2 with caveats). **Strata lemma** (on $\{\alpha\ne0\ne\beta\}$ the 14 strata $(i_0,k_0)$ with $i_0+k_0\in\{2,7,12\}$ cover the 68 charts; a chart's dim is at most its largest stratum's dim): **B [MV]4D/I1** (hand + SymPy K1/K2). Ruled recording rule: a strata pass is recorded as "all 68 charts ≤2 via the strata lemma (B/I1)", never as 68 per-chart runs. Ungraded, conditional on the recon identification: the charts reaching dim 3 are $(i,k)$ with $i\in\{2,3,4\}$, $k\in\{0,\dots,8\}$, 27 of the 68.
    - Step 4 correctly not run (D-1502 gate closed); C-1502 not reached; kill rule not triggered (engines agreed on every dimension).
    - **Purity correction (binding for the record, a-ge5f §R6; B/I1, inherits run-13 A-1):** $V(I_5)$ is pure of dim 3, so $\bar V\cap H_\infty$ is pure of projective dim 2. The alternative "$\bar V\cap H_\infty$ really has 3-dimensional pieces there" is **excluded**, and "the codim-3 section route fails as designed" does not follow. The 3-dim pieces are pieces of $V(\text{tops})$ only; the open question is which elements of $I_5$ cut them, and at what degree.
    - **Recon (ungraded, a-ge5f §R7):** on stratum (2,0), E0 forces $\alpha\beta=b_0z^2h^5$ with $h=(1-rz)(1-sz)$; of the 11 families $F_{ij}$ the higher tops keep $F_{02}$ and $F_{11}$ at dim 3, and $V(P_1)=\overline{F_{02}}$, $V(P_2)=\overline{F_{11}}$ (hand step with machine support, SymPy K3–K5). It establishes nothing about $\bar V$. The components of $\{\alpha=0\}$ remain unknown (S2diag timed out; A2 got no result; A2b not run, no countersign).
    - **Sharpest reduced problem.** By purity the elements exist. Find explicit $f\in I_5$, or an element of the saturation $I_5^h:h^\infty$, whose top does not vanish identically on: (i) $\overline{F_{02}}$: $\alpha=z^2(1-sz)^2$, $\beta=w(1-rz)^5(1-sz)^3$; (ii) $\overline{F_{11}}$: $\alpha=z^2(1-rz)(1-sz)$, $\beta=w(1-rz)^4(1-sz)^4$; (iii) each 3-dim component of $V(\text{tops})\cap\{\alpha=0\}$ in $\mathbb P^9_b$ (still to be listed). Equivalently: compute $\bar V\cap H_\infty$, or a dim-≤2 superset, over these loci.
    - **Next attack (ruled, a-ge5f §R7):** (1) components of $\{\alpha=0\}$ first — the A2b reader fix (`ms2sing.py` + `s4r2.sing`, a5c55101…) under a new countersign, or the family trick L15-v-ge5f-3; on $\alpha=0$ E0 is empty, so start from the E1/E3 tops in $b$; (2) upper-bound route only, localised near each explicit 3-dim family: a generic codim-2 affine slice $\Lambda$ (Bertini; tops of a degree-compatible GB of $I_5+\Lambda$), or a weighted/sliced homogenised std on a chart at a random $\mathbb F_{5^k}$-point of each family; pull the witnessing elements back as new tops and rerun steps 1–3 with the union; freeze genericity (seeded $\Lambda$, two seeds) and the field in an ADDENDUM. **Not ruled useful:** arc/Hensel lift tests at generic points of $F_{02}$, $F_{11}$ or $\{\alpha=0\}$ (by purity a lift can only fail, certifying nothing), and the multiplicity-at-infinity route "if (a) holds" (moot, (a) excluded). Scoping note (ungraded): once a section $L$ is chosen, witnesses are needed only at the finitely many points of $\bar L\cap V(\text{tops})$.
    - Record fixes (R4a, R4c, R5, purity) are in `RECORD_FIXES_run15.md`. (source: `swarm/run15/adj/a-ge5f_RULING.md`, sha256 `59ae456859d88620e6331473c6613f9fd544a24f3dc0c3b2d63b677d371b008a` §R1–§R7)
  - **Run-14 record (superseded as the current $p=5$ note at the run-15 end-of-run record commit, kept): G-E5 (p=5 degree): OPEN (run 14, EXP-1402, ruling a-ge5 §5).** $V(I_5)\subset\mathbb A^{17}_{\overline{\mathbb F}_5}$ is pure of dimension 3, a complete intersection, CM (run 13, B [MV]4D/I1, F2). $\deg\bar V$ is undetermined: $9171\le\deg\bar V\le40959$ (C/I1). C-1402 (run 14) is not met. Run 14 established, on $H_\infty$, the following facts about the zero sets of top forms of explicit elements of $I_5$:
    - (a) On $\{a_1b_1\ne0\}$, $V(\mathrm{top}E_0)$ is exactly 13 irreducible projective-3-dim families $\alpha'\beta'=c\,h^5$ (char-5 Frobenius). All E0–E7 tops vanish on them (B [MV]4D/I1, F2).
    - (b) The truncated drl std of $I_5$ at degBound 10 cuts that chart to projective dim 2 on Singular and msolve (B/I1, F2 with shared-FLINT caveat). D=8 does not.
    - (c) $\{\beta=0\}$ is cut to projective dim 2 by the E0–E7 tops (B/I1, two engines).
    - (d) $\{a_1\ne0,b_0\ne0\}$ is empty, by $\mathrm{top}C_1=a_1b_0$.
    - **Open:** (e) $\{\alpha=0\}\subset\mathbb P^9_b$, which the D=10 tops leave at projective dim 3 (two engines); T′∪T5 is uncomputed there. (f) The 68 mixed charts $(a_i=1,\ tb_k=1)$ other than (1,0) and (1,1), never tested with T5. (g) Section certification, then two-engine P3 lengths.
    - Whole-chart saturation exceeded 8 GB / 2 h on msolve, Singular and Wolfram. The curve-section route exceeded 8 GB / 6 h.
    - **Sharpest reduced problem.** Find explicit $f\in I_5$ whose top forms cut $\{\alpha=0\}\cap H_\infty$ from projective dim 3 to ≤ 2, and cover the remaining mixed charts. Structural handle (SCOPING, hand sketch, ungraded): the tops of the elimination ideal $I_5\cap\overline{\mathbb F}_5[b_0..b_9]$ cut $\{\alpha=0\}$ to projective dim ≤ 2 (asymptotic cone); pure-$b$ witnesses such as $N_K^3b_0^2-\Delta_K^3$ have degree around 20 or more, beyond degBound 10.
    - **Next attack (ranked, a-ge5 §6):** (1) dimension of T′∪T5 on $\{\alpha=0\}$, msolve then Singular (inputs already on the VM); (2) pure-$b$ witnesses for $\{\alpha=0\}$, construction frozen in an addendum first; (3) complete the cover (68 mixed charts, or an A1.1-type cover with a section, seeds $s=1..20$); (4) a certified seed goes to P3 exactly as frozen in A1 §2; (5) clean F2 for (b) via an own binary-independent evaluator.
    - Record fixes RF-2..RF-7 (a-ge5 §8) are in `RECORD_FIXES_run14.md`; in particular the route through E0–E7 alone cannot certify, but the certified-at-infinity route does not fail structurally (E5 at D=10 cuts the mixed chart), and the CM section lower bound 9171 is C/I1. (source: `swarm/run14/adj/a-ge5_RULING.md` §5, §8, sha256 `86692787cb0e…`)
  - **Run-13 record (kept): G-E5 ($p=5$): OPEN (run 13, EXP-1302; a-ge5p5, upheld and updated by a-ge5a1 §4).**
    - C-1302 is OPEN under the frozen rule: every $\mathbb F_{5^6}$-section job (A2, msolve and Singular) was OOM-killed at 24 GiB or timed out.
    - **$V(I_5)\subset\mathbb A^{17}_{\overline{\mathbb F}_5}$ is pure of dimension 3** (B [MV]4D/I1, Track F F2). Mod 5, $E_n\equiv(2n+1)[z^n]AB$, so $V$ is the variety of factorisations $AB\in\operatorname{span}\{1,z^2,z^7,z^{12},z^{17}\}$ with $a_7^3b_0^2=1$. The proof has three parts: Krull (14 generators); a finite map to $\{a_7^3b_0^2=1\}\times\mathbb A^3\cong\mathbb G_m\times\mathbb A^3$; one empty fibre over $u=a_7b_0\ne1$, $c=0$, from a hand proof ($u^{34}=u^{35}\Rightarrow u=1$), complete flint root enumeration in $\mathbb F_{5^{16}}$, GB $\{1\}$ on Singular and msolve, and GB $\{1\}$ on Wolfram (uncontrolled). Originated by a-ge5p5, verified by v-ge5a1 and upheld by a-ge5a1.
    - Hence $I_5$ is a complete intersection ($\operatorname{ht}=\mu=14$); $R/I_5$ is Cohen–Macaulay and unmixed. Global regularity of the generator sequence is not claimed.
    - Control: the $u=1$, $c=0$ fibre is reduced, with $\binom{17}{7}/17=1144$ points (Singular, msolve, python-flint, plus a SymPy brute-force count and the orbit argument).
    - The degree is UNDETERMINED (board #145 not met). $\mathbb F_5$ 3-section vdims: 9142, 9171, 9045, 9146, 9019 (msolve, F3/I1). Kept-coordinate draw: 5213 (msolve and Singular, F2-type/I1). Scheme degree in the 17-variable embedding: $9171\le\deg[\bar V]\le40959$ (C/I1): the lower bound is from CM section length $\le$ degree; the upper bound is strict refined Bézout, because the top forms vanish on the 10-dimensional $\{a=0\}$ (B/I1), giving an excess component at infinity; the Fulton steps are cited from memory. The top forms are not a regular sequence, so $40960$ is not the degree. No author–verifier F2 exists on the degree numbers, because the binaries were shared.
    - **Sharpest reduced problem (OPEN):** the scheme degree of the pure-3-dimensional CI $V$, equivalently the degree of $\bar V\subset\mathbb P^{17}$ for the factorisation family. Structural reduction: $\varphi:V\to D\subset W$ is finite onto a hypersurface $D$; sub-problems (a) the equation of $D$ in $(u,c_2,c_7,c_{12})$, (b) the generic degree of $V\to D$ (1144 with reduced points over $(u=1,c=0)$, if that point is generic). Next attacks ranked in a-ge5a1 §4 (1-parameter fibre counts; $D$ as a norm/elimination; planned pull-back of $\mathcal O(1)$; fallback certified-at-infinity section). Record fixes RF-1..RF-6 (a-ge5p5 §7) are in `RECORD_FIXES_run13.md`. (source: `swarm/run13/adj/a-ge5a1_RULING.md` §4, sha256 `2b63f7cf62ce…`); (source: `swarm/run13/adj/a-ge5p5_RULING.md` §7, sha256 `b0901f4d8f70…`)
  - Pre-run-13-end status (superseded, kept for the record): OPEN-narrowed (run 12, EXP-1206 + EXP-1206-m). Three of four characteristics are closed at F2/I1: Singular 4.4.1 and msolve 0.9.5 agree. $p=5$ is OPEN. This is Jacobian-conjecture work, not IRH physics.
- **What we know:** For $I_p=\langle E_1..E_{16},\,a_7^3b_0^2-1\rangle$ (WS-B generators, byte-identical from `wsb_s6charp.sing` l.12–31; 17/17 equal to repo `chart_system_Q.sing` over $\mathbb Z$):
  - $p=101$: dim 0, degree 5, 5 distinct reduced points (F2/I1).
  - $p=3$: empty, $I_3=\langle1\rangle$, with a short hand proof: $b_9,b_8,b_6,b_5,b_3,b_2=0$, then $E_7\equiv a_7b_0$, which contradicts $a_7^3b_0^2=1$ (F2/I1).
  - $p=7$: dim 2, degree 1816 with multiplicity, in the original 17 coordinates (F2/I1). These come from msolve's full grevlex basis (Krull dim 2, Hilbert degree $h(1)=1816$) and from Singular over GF($7^5$) with 2 generic affine sections, where two seeds both give a 0-dimensional cut of length 1816 and 3 sections give the empty set. Whether $V(I_7)$ is reduced was not computed. An $\mathbb F_7$-coefficient 2-cut of degree 1800 is non-generic and not load-bearing.
  - $p=5$: $E_2,E_7,E_{12}\equiv0$ and $E_n\equiv(1+2n)[u^n](\alpha\beta)$ (F2/I1). So $V(I_5)$ = factorisations $\alpha\beta=b_0+c_2u^2+c_7u^7+c_{12}u^{12}+a_7u^{17}$, and dim $\ge3$ if nonempty (F2/I1). dim $\le4$ is an unverified author argument (C). Nonemptiness, dim and degree were **not obtained**: Singular std hit the 8 h timeout on two seeds, and msolve segfaulted on all four jobs under an address-space cap.
  - Bad primes: 3, 5 and 7 are all bad for the char-0/101 answer (0, 5). The run-10 product $1{,}741{,}209{,}542{,}339=101\cdot103\cdot107\cdot109\cdot113\cdot127$ cannot detect them.
  - Char 0: only $I_0\subseteq\langle G_q\rangle$ with $\langle G_q\rangle$ 0-dimensional of vdim 5 (CRT, one route, F3/I1, one-sided). The char-0 derivation does not depend on this check.
  - **Record correction:** the WS-B script comment 'Expect over a good prime: dim 0, degree 35' (`wsb_s6charp.sing` l.5) is wrong. The degree is 5, and 35 = $7\cdot5$ is the $a_7=1$ slice count. It is unrelated to the separate, correct degree-35 eliminant $W(a_6)$.
  - Trace `run12/adj/G-E5_trace.md`. (Was: NOT RUN.)
- **What would close it:** $p=5$ degree (dimension settled in run 13: pure dimension 3; see above). Run-13 frozen EXP as originally planned: exact elimination to the 10-variable system, msolve under a cgroup RSS cap, timeout inside runlog; see `run12/adj/G-E5_trace.md` §12).
- **Owner:** Local Muse verification / Co-scientist task (costed first;
  GCP/VM spend needs a named cap).

### G-E6 — WS-B second a816 certificate (`a816_lift_liftstd.txt`): not committed, not re-verified

- **Status/grade:** NOT RUN (WS-B task 6, U2).
- **What we know:** only the main certificate $(a_{8},{}_{16}^{2} = \Sigma H_{k} e_{k}$ over
  $K_{5}$; 76 cofactors, 3464 terms) was re-verified (VALID by python-flint
  rebuild + Singular over $\mathbb{Q}(w)$; all negative controls rejected). The
  second certificate file is not committed in the repo.
- **What would close it:** producing/committing the second certificate
  first, then re-verifying it.
- **Owner:** Brandon's call (produce/commit$) \to$ local Muse verification
  (re-verify).

### G-E7 — WS-B separate packaging: offered, unanswered

- **Status/grade:** Open; Brandon's call (offered 2026-11-10 19:54 CST).
- **What we know:** task 6 was excluded from the $D_{4}$ package zip
  (`d4-work-2026-11-10.zip`, 142 files, sha256 `e9acec99…`) because it is
  Jacobian-conjecture work, not $D_{4}$ physics. A separate package was
  offered and not answered.
- **What would close it:** Brandon's decision (package separately or
  leave it in the workstream directory).
- **Owner:** **Brandon's call.**

### G-E8 — WS-D was not audited by Hark (audit scope was WS-A/C/E)

- **Status/grade:** CLOSED (run 11, 2026-11-22; U items resolved run 12, EXP-1212): independent replication audit of WS-D, 85 claims, **81V/3C/1R/0U**; F3/I1; literature items Track E C/I1. T10-11 refuted → G-C12 closed (no erratum). T10-46 corrected (envelope column, cf. G-C13). Run-12 citation errata to WS-D (not applied to WS-D files): Rovelli–Smolin NPB **442 593–619** (WS-D task8 l.259/301/929 give 593–622; erratum 456 753 attribution unconfirmed); Gürsey–Ramond–Sikivie DOI **10.1016/0370-2693(76)90417-2** (WS-D task9 l.184/316 give …-6, which does not resolve). GWZ eq. (7) re-quotes AJL 2005 (PRL 95 171301, eq. (15), $1.80\pm0.25$); C&J's $\sim3/2$ holds 'for sufficiently fine lattice spacings'. WS-D's shipped scripts are not in the repo at 64bd065. Traces `run11/adj/G-E8_trace.md`, `run12/adj/G-E8_trace.md`.
- **What we know:** the Hark audit is "an audit of the D4 work package
  (WS-A, WS-C, WS-E)". Its only WS-D content is a section-number note
  and a closing note: "WS-D's deliverables appear to be on disk (task8,
  task9, task10, task12 reports + ws-d_summary.md, written 2026-11-10
  17:05–17:20 CST). I have not verified or delivered them yet — that is
  the next item unless you say otherwise." WS-D was folded into the guide
  as §6 on 2026-11-11 and the parent re-ran its executable checks in a
  scratch copy (task 10: 45 + 33 PASS, 0 FAIL; task 12 driver: 55 PASS,
  0 FAIL; driver output identical to the shipped rerun log) and read the
  four reports — but no independent replication audit of WS-D exists.
  This is also why the $F3\to F2$ question (G-C17) was undecided in the first
  issue of this inventory; it is now decided by the 2026-11-12 repeal
  (G1/G5/$G8/G12 \to F2)$. The replication-audit question is separate.
- **What would close it:** an independent replication audit of WS-D on
  the Hark pattern (or a stated decision that the parent's re-runs
  suffice).
- **Owner:** Co-scientist task (audit) / Brandon's call (commission it).

### G-E9 — Hark'$s \bar{\psi} = 0$ and $\bar{\psi} = +0.10$ transverse runs, and the stripe side-result: re-run in run 11 (EXP-1113) — CLOSED

- **Status/grade:** CLOSED (run 11, EXP-1113): a REPRODUCED; b MIXED (50–70% to a 2-mode decorated stripe, the rest to hex6 or a 12-mode state); c energies REPRODUCED, one-mode stripe metastability REFUTED. F3/I1, rung 2, two code-independent routes on one binary. (Was: REPORTED, NOT RE-RUN (Hark review, F1); the stripe side-result UNVERIFIED (single Hark run).)
- **Decorated stripe stability (run 12, EXP-1210):** CLOSED-scoped — the $F_{exc}=-0.048943266919184325$ decorated stripe at $\bar\psi=+0.10$, $r=-0.35$ is a **local minimum** of the discrete $N=16$, $L=\pi$ v94 functional: lowest non-Goldstone conserved-mean Hessian eigenvalue $\lambda_1=+0.1381561$ (×3; R1 LOBPCG/ARPACK), reproduced by Wolfram Galerkin $0.138198$ (upper bound) and a rigorous arb enclosure $[0.133,0.1388]$; 4 Goldstone modes ($O(10^{-10})$); 120/120 kicks return. Metastable: $+0.0049918109$ above hex6 ($F_{exc}^{hex6}=-0.053935077853883184$). Ordering F2/I2. An outside verifier (Gemini 4 Neon, run-12 x-agy2, EXP-1215) constructed and relaxed hex6 itself from its definition, with the hex6 value withheld, and obtained $F_{exc}^{hex6}=-0.053935077853883129$ and $\Delta=+0.0049918109346986$ (four relaxers). Stripe $F_{exc}$, $\lambda_1=0.13815610$ (×3) and the 4 zero modes are I2 (x-agy1). Goldstone residual $O(10^{-10})$ (Rayleigh quotients $\sim10^{-15}$). Not established: grid refinement, basin size. Trace `run12/adj/G-E9_trace.md`.
- **What we know:** the reviewer's own transverse check covered $\bar{\psi}$ =
  $-0.18$ only (5/5 hex6 + 4/4 fcc$12 \to$ full24). Hark'$s \bar{\psi} = 0$ result
  (24-mode + 2% amplitude / 0.2 rad phase noise $\to 6$-mode) and $\bar{\psi} = +0.10$
  result $(\to 2$-mode stripe-like; '2-mode' means ndom = 2 under the 0.5·max rule of d4model.analyze. The state is one pair at 0.2891 plus 8 pairs at 0.0971, with 3 pairs empty. It is reached in 50–70% of noisy starts, so the claim is MIXED, not reproduced) are consistent with the WS-C numbers
  they quote (A6 6-mode Fexc $-0.041306$ at $\bar{\psi} = 0$ matches the task-1
  report exactly) but are recorded as reported, not independently
  confirmed. The stripe side-result (one run: one-mode stripes Fexc $\approx$
  $-0.0451$ vs hex$6 -0.0539$ at $\bar{\psi} = +0.10$; the one-mode stripe ($F_{exc}=-0.0450935$) is a transverse saddle. It is stationary only in its invariant subspace and left it in 0/40 kicked runs ($\varepsilon=0.002A^*$, 4 codes). The stripe-like state that persists is the decorated stripe at $-0.048943$, which is also above hex6 ($-0.053935$)) was a single run, now re-run in run 11 (EXP-1113). The WS-C
  one-mode competitor set {24-mode, 6-mode, disordered} omitting stripes
  is a real gap either way (see G-A7).
  **Run 11 caveats (G-E9_trace §5):** the 24-mode state at $\bar\psi=0$ is itself unstable. It goes to 6 noise-free (V FF cal24_0, one route), so the noise is not selective. Hark's noise protocol and run length are not in any located source; the run-11 protocols are R1 PLAN §4 (sha `de183c1d…`) and V PLAN (sha `4d37f63e…`). The model file d4model.py is not in the repo at 64bd065; cite `~/workspace/research/irh/co-scientist-tasks-2026-11-10/ws-a-core-computations/d4model.py` sha256 `0015851afe98a14c5ff0e6b18a42e0a5b22fc6ce1b41771ba15e3fdace0b99c1`.
- **What would close it:** re-running Hark'$s \bar{\psi} = 0 / +0.10$ transverse
  tests and the stripe run locally.
- **Owner:** Local Muse verification (small local runs).

### G-E10 — Task 14's most-likely-miss: a small emergence programme at (2,2) not retrieved

- **Status/grade:** CLOSED (run 11, EXP-1105; FoR rescored on full text, run 13, EXP-1311): M6 is refuted as worded, with three non-IRH LITERAL (2,2) entries (SSM, quantum graphity, Kelly–Trugenberger–Biancalana; SSM and quantum graphity robust). Hunter's FoR substrate paper (Zenodo 10.5281/zenodo.19170453, "Vol 3 v2", unrefereed; PDF sha256 b494ffb4…) scores $(S,M)=(2,1)$ on two blind readings, because its FCC ground state is an input constraint (C1, p.4), its 12-vector, 8-triad shell is the BCC reciprocal shell, eq. (13) leaves $k_{\rm FCC}$ stable throughout the printed window ($\omega_G^2(k_{\rm FCC})\approx+19.5$ at $m^2_{\rm adj}\approx-20$), and FCC over HCP rests on Conjecture 5.1 plus C8; this is Track E **C**, I1, [D], bounded by the queries run. v94 l.448 needs no erratum (the broad overturn is grade B via the 2026-11-12 Sweep 1 audit; the narrowed sentence is SUPPORTED with respect to FoR v2), and the second version DOI listed by DataCite, 10.5281/zenodo.19151765 (v1), is a deleted Zenodo record (removed by the owner on 2026-03-22 as a duplicate; API HTTP 410; no files survive; parent check after the run-13 zenodo hard stop), so v2 (PDF sha256 b494ffb4176791a2b6178cf54d8dd623f869179f04d6f760d0137a6c8611c9b4) is the only extant text and Q5 is CLOSED: the score pinned to v2 is the score of the only surviving version. (source: `swarm/run13/adj/a-b1_RULING.md` §5, sha256 `00f02ffaa5ef…`); (source: `swarm/run13/adj/G-E10_Q5_NOTE.md`, sha256 `90ceff7e073c…`)
  - Pre-run-13-end status (superseded, kept for the record): CLOSED (run 11, EXP-1105; FoR rescored run 12, EXP-1212). Outcome: **M6 refuted as worded** (the broad 'IRH alone at (2,2)' is overturned). Three non-IRH LITERAL (2,2) entries: SSM (Kulkarni, refereed, Quantum Rep. 8(4) 121, full text), quantum graphity (full text), Kelly–Trugenberger–Biancalana (arXiv:1901.09870). Plus Hunter's FoR substrate-field paper, scored **contested** on the mechanism criterion: its abstract lists 'the FCC ground state condition' among its eight input constraints and also claims FCC is 'established as unique' (abstract only; full text not obtained, zenodo 403; unrefereed Zenodo deposit). SSM and quantum graphity are robust, and either alone suffices. Track E **C**, I1, [D]. Scope: bounded by the queries run; not a census. Open: the FoR full text (DOI 10.5281/zenodo.19151764) needs a browser fetch. Traces `run11/adj/G-E10_final_trace.md`, `run12/adj/G-E10_trace.md`.
- **Reconciliation with v94 l.448 (run 13, a-b1 §5; replaces the run-12 items (1)–(3), which are kept below as superseded):** **(1) RESOLVED (run 13, EXP-1311):** "OVERTURNED at grade B" is record-correct. It rests on the 2026-11-12 Sweep 1 audit (external Gemini 4 Argon route, locally audited, amended HLRE v5.1, I1). Run 11's C/I1 grades its own re-scoring. No tex erratum. **(2) RESOLVED for FoR v2:** narrowed sentence SUPPORTED (C1 imposition, and no finite-$k$ instability under its own eq. (13)). The v1 check is closed: v1 (10.5281/zenodo.19151765) is a deleted record with no surviving files, so v2 is the only extant text (G-E10 Q5 note). **(3) APPLIED** as a dated correction note beside map l.194 (`programme/workstreams/ws-e-cosmology-map/14-researcher-map-report.md`, run 13).
- **Superseded run-12 reconciliation items (kept for the record):** (1) v94 records "the broad claim OVERTURNED at grade B"; the run-11 record supports only Track E C / I1 and does not endorse B. Unless v94's B rests on evidence not in the run-11 record, the record should read C. (2) The narrowed v94 sentence ("under the narrowed reading no retrieved approach occupies the corner"): CONTESTED, pending the FoR full text (DOI 10.5281/zenodo.19151764 / 19170453). FoR's mechanism score is contested at abstract level (FCC both input and claimed output). (Run 12, EXP-1212; `run12/adj/G-E10_trace.md` §6.) (3) The corrected M6 wording (`G-E10_final_trace.md` §4) is for the map's M6 row and was not applied. Formerly Brandon items; now under the 2026-11-22 delegation.
- **What we know:** retrieval is bounded by 63 queries / 73 papers —
  "an approach not retrieved is not scored". The most likely miss is a
  small emergence programme scoring (2,2) — which would overturn M6
  ("no retrieved approach close on both ontology and mechanism jointly").
  The torus-node paper (G-C14) is the first such candidate found outside
  the retrieval.
- **What would close it:** a wider retrieval, or the torus paper (and
  any further candidates) scored against the map.
- **Owner:** Literature (retrieval watch) / local Muse verification
  (score the torus paper against the map if Brandon approves G-C14).

### G-E11 — Record guard: 143 vs 14 runs — NOT A GAP

- **Status/grade:** Record guard. Not counted as a gap.
- **What we know:** WS-A task 5 ran **14 runs** (6000 steps each),
  STATUS VERIFIED for the 14-run protocol. The "143 basin runs" figure
  in Academia's 2026-11-12 email is **Academia's count, NOT ours**.
- **What would close it:** nothing — it is a standing guard on citation.
  Never cite 143 as our run count.
- **Owner:** None (standing guard).

---

## 6. Closed in this baseline (graded verdicts that are not gaps)

These items are **closed** under the §0 definition — each has a graded
verdict — and are therefore not counted among the 45 open gaps. Several
close by showing the claim as written is wrong; the correction is the
result. (Items marked $\dagger$ are also cross-listed inside their groups with
CLOSED status.)

1. **hex6/fcc12 "stable attractors" (WS-A task 5; WS-C findings 6–7) —
   FAILED as written; corrected.** At $\bar{\psi} = -0.18$ the 24-mode attracts
   perturbed hex6 and fcc12 starts (5/5, 4/4); hex6/fcc12 are saddles.
   At $\bar{\psi} = 0$ hex6 is stable and the 24-mode is not (Hark's result, not
   re-run). Grade C. (Hark F1, VERIFIED by the reviewer's own run.)
2. **WS-C C1.2 (dynamic account predicts full 24-mode ONLY inside the
   band) — FAILED as written; basin-qualified version CONFIRMED** under
   C1.3 (divergence boundary D1–D4, grade C).
3. **WS-C C2.2 / P4 (discretization error decreases with N and dt) —
   FAILED as written; corrected version CONFIRMED** (transient error
   decreases, Richardson $p \approx 0.95$, first order as expected for
   semi-implicit Euler).
4. **"$\delta = 0.5$ kills the ordered branch" plane-wide — FAILED as written;
   corrected to the $\delta^{2}$ shift, VERIFIED** (grade C). $\dagger (G-A17)$
5. **Thin-wall droplet estimate as the answer — shown to fail; ODE value
   stands** $(R_{c} = 12.57 / \Delta F* = 555$, grade B). $\dagger (G-A18)$
6. **Printed dispersion relation (7) — CLOSED (run 11, 2026-11-22) — no erratum needed.** WS-D task 10 D5 REFUTED as a pdftotext misreading (superscript of $a_0^2$ read as a factor 2). Printed (7) equals the EOM-derived dispersion (Singular + Wolfram, F2/I1). v94 (7) is byte-identical to v93.1 (7). (The earlier "FAILED as printed; corrected formula VERIFIED; remaining item the erratum" is withdrawn.) $\dagger (G-C12)$
7. **Triad relations as derivations of c, $\hbar$, G — NOT A DERIVATION**
   (definitional identities). $\dagger (G-C22)$
8. **Near-melting scope transfer — split verdict recorded** (combinatorial
   PASS, scope FAIL). $\dagger (G-B9)$
9. **"No framework derives all four at once" — survey COMPLETE**
   (WS-D task 8, grade C). The physics gap stays open (G-C1); the survey
   question is closed.
10. **Task 15 forward model — ABSTAINED correctly** (no stated GW/CMB
    model; any number would be invented). The forward-model gap stays
    open (G-D4/G-D5); the verdict on v93.1 is closed.
11. **Cosmic-expansion coupling — ABSTAINED correctly** (no coupling
    stated anywhere in the 1,638-line source). The gap stays open (G-D1);
    the verdict is closed.
12. **"29 vs 31 checks" — RESOLVED** (29 check() call sites; the $r_{eff}$
    table loops over 3 rows $\to 31 [$PASS] lines; a counting-convention
    difference, not a package error).
13. **Hark "different lattice basis" — NOT REPRODUCED** in the reviewer's
    env (NumPy 2.4.6 vs 2.5.4); environment-dependent, no number changes.
    The JSON provenance gap itself remains open (G-B4).

## Appendix — Gap counts by group and by owner

| Group | Entries | Open | Closed-as-verdict | Closed-scoped | Recorded non-gaps |
|---|---|---|---|---|---|
| A — $D_{4}$ selection, band, basin, truncation | 35 | 15 | 10 (A1, A2, A3, A4, A6, A13, A15, A16, A17, A18) | 10 (A7, A11, A12, A14, A19, A21, A27, A28, A29, A31) | 0 |
| B — Substrate models, dynamics convergence | 9 | 4 | 3 (B1, B7, B9) | 2 (B6, B8) | 0 |
| C — Frameworks, rivals, constants, gravity | 23 | 13 | 7 (C12, C13, C17, C19, C20, C21-CDT, C22) | 1 (C21-IRH) | 2 (C4 boundary, C9 standing rule) |
| D — Cosmology, early universe | 12 | 10 | 0 | 1 (D6) | 1 (D12 gated) |
| E — Programme, provenance, audit scope | 11 | 3 | 7 (E1, E2, E3, E4, E8, E9, E10) | 0 | 1 (E11 record guard) |
| **Total** | **90** | **45** | **27** | **14** | **4** |

(Recounted by script at the run-16 end-of-run record commit, branch `run16/record-end`, same frozen script as EXP-1200 R-INV item 6, EXP-1300 and the run-13, run-14 and run-15 ends. G-A27–G-A35 are all included; see §0. Run-15 end count: 90 / 45 / 27 / 14 / 4 (unchanged in run 16); run-14 end count: 90 / 45 / 27 / 14 / 4 (unchanged in run 15); run-13 end count: 87 / 42 / 27 / 14 / 4; EXP-1300 count: 86 / 48 / 24 / 10 / 4.)

**By owner (open gaps only, 45; run-16 end-of-run record commit). Each entry is counted under the owner of its *next* step. Run 12 rebuilt this table mechanically: it removed the entries that are now closed from the earlier lists, and added G-A22–G-A26 by their Owner lines. Under the 2026-11-22 full delegation the "Brandon's call" class is decided by Dragon except for the carve-outs (money, sending as him, credentials, deletions); the label is kept for traceability.**

| Owner (next step) | Count | Entries |
|---|---|---|
| Brandon's call (alone or first) | 18 | A8, A22, B2, B3, B4, C5, C8, C11, C14, D1, D4, D5, D7, D8, D9, D11, E6, E7 |
| Co-scientist task (new / running / candidate) | 13 | A5, A9, A10, A20, B5, C2, C3, C6, C7, C10, C15, D2, D3 |
| Local Muse verification | 9 | A23, A24, A25, A26, A32, A33, A35, C16, E5 |
| Literature / external | 5 | A30, A34, C1, C18, D10 |
| **Total** | **45** | |

18 + 13 + 9 + 5 = 45. Run-16 end-of-run record commit: no change (no class move, no new entry; G-D3 stays under Co-scientist task and G-E5 under Local Muse verification by their Owner lines; G-A12 is closed-scoped and not in this table). Earlier, run-15 end-of-run record commit: no change (no class move, no new entry; G-D3 stays under Co-scientist task and G-E5 under Local Muse verification by their Owner lines; G-A12 is closed-scoped and not in this table). Earlier, run-14 end-of-run record commit: A33 and A35 added under Local Muse verification and A34 under Literature / external, each by the first owner on its Owner line (A35's H6b escape is Brandon's call; A34's first step is opening the Pai–Pretko body). No entry removed. Earlier, run-13 end-of-run record commit (18 + 13 + 7 + 4 = 42): A16 (Brandon's call), A27 and B6 and B7 (local), A28, A29 and C19 (literature) removed as closed; A32 added under Local Muse verification by its Owner line. B2, B3 and B4 stay under Brandon's call as listed, although their Owner text is stale (record notes in the entries; closure needs an adjudication). Earlier, run-13 record commit (EXP-1300, 19 + 13 + 9 + 7 = 48): A1 removed as closed (Brandon's call, decided D1); B7 moved from Brandon's call to Local Muse verification (decided D4; next step the deepest-research gate and merge); A27–A30 added by the first owner on their Owner lines (A27 local; A28, A29, A30 literature). Earlier (run 12): Removed as closed at the run-12 end-of-run record commit: A3, A14, A19, B8 (Co-scientist); A21, E2, E3 (local); C21-CDT (literature). Removed as closed in run 12 (or earlier, but still listed): A2, C12, C13 (Brandon); A4, A6, A11, A12, A13, E8 (Co-scientist); A7, A15, B1, E9 (local); C20, D6, E10 (literature). G-C21 is replaced by G-C21-CDT.

*Correction note (2026-11-12, superseded by the run-12 recount above): this appendix counted 66 open with C17, E1,
E4 listed as open Brandon's-call items in its first issue; those three
closed on 2026-11-12 (E1 LOCATED and audited, C17 regraded F2, E4
provenance resolved), and A6/A20 moved from candidate to running. Counts
above are current.*

**Manuscript-section index (where each gap lives in v93.1):** §I.1–I.3 —
B7, A16; §II.6–II.9 — A1–A5, A8–A10, D3; §II.10 — A12; §III.1–III.3 —
C12, C13; §IV — C10, C11, C22; §V — C5, D8; §VI.1–VI.7 — A1, A2, D4, D5;
§VII — C2, C3; §VIII — D9; §IX.1 — A9–A12, A8; §IX.2 — C8, C9, D4, D5;
§IX.3 — C2–C5; §IX.4 — C6, C7; §IX.5 — D2, D3. Cross-cutting (no single
section): A6, A7, A13–A15, A19, A20, B1–B6, B8, B9, C1, C14–C21, D1, D6,
D7, D10, D11, and all of Group E.

---
*Coordinator's note on method.* This inventory was assembled by reading
the source files listed in the companion summary's Appendix B and the five
workstream extractor records (WS-A, WS-B read directly by the coordinator;
WS-C, WS-D, WS-E from dedicated extractor subagents whose full records
were recovered and checked against the source reports), plus
`OPEN_PROBLEMS.md` and the torus-node comparison §7.3. The "Compare $D_{4}$
Selection Frameworks" gap memo was searched for (filename search and
full-tree grep, 2026-11-12) and **not located** at the time of writing;
it is recorded as such in G-E1 as first issued — but the three files
were pulled from Academia later the same day on Brandon's "Do both"
and audited claim-by-claim (`compare-d4-frameworks/`,
AUDIT_compare-d4-frameworks_2026-11-12.md); G-E1 is now LOCATED and
closed, and the inventory counts above reflect that. No new computation was run, no file was
modified, no repo or manuscript state was changed, no GCP spend was
incurred, nothing was launched in Academia, and nobody was contacted.
