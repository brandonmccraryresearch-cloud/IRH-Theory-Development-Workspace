# METHODOLOGIST_R47 — IRH run-47 close, methodologist pass (2026-12-12)

- **Role/boundaries:** `agents/methodologist.md` (Brandon 2026-12-11 delegation). Nothing here touches verdicts, grades, the recount (90/45/27/14/4, unchanged), frozen EXPs, papers, repos, grade definitions, carve-outs, or identity/safety rules. No heavy compute run.
- **Inputs read:** methodologist agent file; `SHARED_BOARD.md` COORD-R47-1..4 (ll.111–114) and METH-W57 processing note (ll.116–122); `coord/fp/FP_REVIEW.md` §5 held method items + §6 programme measurement; `ADOPTED_2026-12-11.md`; `LOCAL_COMPUTE_RULES.md`; `dragon_swarm/SKILL.md` (incl. METH-W57 note); plugin rules `AGENTS.md` (grep: no METH-W57 edit there — W57 landed in PRIORITY_SCORE rev 15, LOCAL_COMPUTE_RULES addendum, dragon_swarm note; deflate named in LOCAL_COMPUTE_RULES only).
- **Direction check:** NOT RUN — this pass ran at depth 2 and cannot spawn a grader-adjudicator child (same limitation as METH-W57). Parent to route; adoption stands under Brandon's delegation, the check records direction only. All edits below are tighten/neutral; none loosens a gate.

## Per-item dispositions

### COORD-R47-1 (deflate script unknown to builder) — ALREADY ADOPTED, verified, not double-adopted
Adopted cross-programme at METH-W57; verified present in `LOCAL_COMPUTE_RULES.md` addendum 2026-12-12 ("Deflate script named"). One defect found on verification: the recorded path `legs/W57-COORD/code/deflate_balloon.py` does not resolve from the rules file's tree; the script is at `~/workspace/research/theorem-r-campaign/legs/W57-COORD/code/deflate_balloon.py` (existence checked). Path clarified in place — a correction of the adopted text, not a second adoption.

### COORD-R47-2 (pricing 2.5× under measured) + B-09 first-chunk sub-rule — ADOPT (merged, one failure mode)
B-09 as stated was killed in FP_REVIEW (misdiagnosis; retrospective test circular) except its search first-chunk extrapolation sub-rule, forwarded with the 16-vs-5 sector-count correction. That sub-rule and COORD-R47-2 are the same failure mode — price not built from measured unit costs — so one rule, in `LOCAL_COMPUTE_RULES.md` METH-R47 addendum: price = most recent measured per-unit cost × explicit unit count (sectors/classes/pairs named in the freeze) + explicit cost-uncertainty factor in the score template; measured first chunk re-prices the remainder before the next chunk; >50% first-chunk/pair overrun (F3-2 trigger) forces a recorded re-pricing decision before further chunks. Evidence: e4 pair priced 1445 s, measured 3622 s; certificate 16 sectors run vs 5-sector price basis. Direction: tighten.

### COORD-R47-4 (fixed-seed retry vacuous) + B-06 (method-ladder retry) — ADOPT (merged)
Same failure mode. Rule in `dragon_swarm` METH-R47 note (i) + plugin §13.9 pointer: every bounded retry freezes a named-method ladder; each rung varies something that can change the outcome; identical-input/seed-only rerun is a determinism check, labelled and priced as itself; stop rules count distinct methods failed, not attempts. Evidence: chunk 2b bit-identical on 16/16 subsectors, 517 s, predicted in advance (D-FP2-3). B-06's decidable experiment (one seed-varied single-o sector, cap 200 s) is **not** a method rule — it is run-48 lane input (folds into lane 5's slot); recorded here so it is not lost, not adopted as method. Direction: tighten (it removes a vacuous compliance path; it does not loosen any bar — a determinism check may still be frozen, honestly labelled).

### B-07 (plateau abort) — ADOPT
In `LOCAL_COMPUTE_RULES.md` METH-R47 addendum: residual improvement <5% over 50 iterations with eigenvalue stable to frozen digits → abort, record `plateau` + floor + onset iteration (this emits B-12's fields; B-12 stays killed as a candidate). Thresholds frozen per EXP, these are defaults; desk-replay on existing logs before first live use; one false abort re-freezes thresholds once, a second kills the rule. Evidence: res0 $2.15\times10^{-5}$ at iteration 26 → $2.12\times10^{-5}$ at 400, eig0 stable to 9 digits by iteration 26 — larger maxiter against that floor is futile spend. Direction: tighten (spend discipline); it changes no verdict criterion — an aborted solve is NOTDONE/plateau-recorded, never a result.

### Q4 (distance-to-bar packet field) — ADOPT as reporting field; REJECT checker enforcement (no gate slot)
Every banded result reports distance to its band/bar and carries its enumerated-universe scope (`dragon_swarm` METH-R47 note (iv)). Checker enforcement is rejected for now: a checker can verify presence, not correctness, so enforcement would spend a counted gate slot (cap 10) on a presence check — poor burden/value while 4 slots are free but finite. Instead it is spot-checked under existing check 4 (separated hands / verifier spot-check). Reopen condition: if the field is omitted or empty in two consecutive closes, admit it as a checker-enforced check (one-in-one-out accounting then applies). **Gate consequence: Q4 consumes no slot.** Direction: tighten (reporting), neutral (gate budget).

### FP4 (independent falsifiers serially gated on stalling instrument) — ADOPT (scheduling rule)
`dragon_swarm` METH-R47 note (ii): at freeze each chunk names its interpretation dependencies; a falsifier whose reading does not need the stalling instrument's result is scheduled first or in a parallel window. Evidence: bond certificate, PS-R47-2 free falsifier, and FP3 all gated on the hole certificate; none ran. This is a freeze-time scheduling rule administered inside existing check 1 (preregistration freeze), not a new counted check. Direction: tighten.

### FP7 (decision-value scoring) — ADOPT (scoring field)
`dragon_swarm` METH-R47 note (iii): decision-changing lanes are scored on decision value (freeze states whether each outcome changes an option ranking); fork-conditionality carried in the score. Evidence: every named run-48 candidate was T1-internal; a fork has no gap, so subcondition scoring systematically misprices decision work. Scoring practice inside the existing freeze, not a new check. Direction: neutral/tighten (adds a required score input).

### COORD-R47-3 + FP8 (heartbeat ≠ liveness) — ADOPT rule; PARK implementation with owner
Rule adopted (`dragon_swarm` METH-R47 note (v), plugin §13.9): a claimed heavy window with no lock holder and no live coordinator session is stale regardless of heartbeat age; watchdog checks session liveness or a shortened threshold inside a claimed window. Evidence: 22:55Z healthy reading (57-min heartbeat, 2 h threshold) while coordinator was killed ~22:54Z mid-chunk; stale flag would have come ~00:25Z, after the window. Implementation in `tooling/swarm-ops` watchdog is **parked with that owner** — reopen condition: watchdog owner implements session-liveness (or window-scoped threshold) and its test passes; until then the lead applies the rule manually at window claim. Editing watchdog code+tests inside this close pass was judged non-minimal; the rule, not the code, is the method change. Direction: tighten.

### FP_REVIEW §6 programme measurement (subcondition delta alongside recount) — ADOPT (reporting practice)
`dragon_swarm` METH-R47 note (vi): close reports and scoring carry subcondition / critical-path delta alongside the recount. The recount itself is untouched and never replaced (boundary respected — this adds a column, changes no count). Evidence: run 47 closed a competitor set, killed a mechanism law, narrowed G-E5, delivered the fork brief; recount flat at 90/45 for 34 runs. Not a counted check. Direction: neutral.

### Nothing rejected outright
No item was rejected on substance; the only rejection is Q4's checker-enforced form (above), with a reopen condition. No gate was loosened or removed this pass; no sunset demotion triggered (below).

## Gate budget — verified 6 of 10, 4 free
Active counted checks (cap 10, Brandon 2026-12-11 14:25 CST; FP and pattern-seeker separate; sunset 2 waves no catch; one-in-one-out by burden):
1. Preregistration freeze — catches current (G5 plant catch W57; FP4/FP7/retry-ladder fields now administered inside it).
2. Computation gate — current.
3. Witness rule — current (D5 witness W57).
4. Separated hands for load-bearing verdicts — current (VER-W57 findings); Q4 field spot-checked here.
5. First-principles close review — exempt from demotion (Brandon).
6. Pattern-seeker disposition gate — exempt in form (Brandon).
§0.3 remains a close-time tally, not a gate (METH-W57 rev 15 split; waste detector (i) = 0 in W57). No new counted check admitted this pass; Q4 explicitly not checker-enforced. **6 of 10 active, 4 slots free** — W57's count verified, unchanged.

## Edits made (sha256 before → after)
| File | Change | sha256 before | sha256 after |
|---|---|---|---|
| `~/workspace/research/vertex-ai-run/agy-config/LOCAL_COMPUTE_RULES.md` | COORD-R47-1 path clarification; METH-R47 addendum (pricing rule COORD-R47-2+B-09; plateau abort B-07) | `6333c1bb6c45316f306363fab32f017df3cee42b793e43f5cc96f3579c805914` | `a9f94a844ae0e1d56c93a5e0ea6c9077a2299c675d09c37a562ebc25966b8293` |
| `~/workspace/custom-skills/dragon_swarm/SKILL.md` | METH-R47 note (retry ladder, FP4, FP7, Q4, heartbeat rule, programme measurement, gate count) | `82014defaaca352b72da94c554a9e64208820e9baee3055b9356dcb0bc58bb08` | `8b7a5b9df0b08a5d346de4f311405ced365a5bf5a297be2774d0deedae4dcc7b` |
| `~/workspace/research/vertex-ai-run/agy-config/dragon-research-discipline/rules/AGENTS.md` | §13.9 freeze-template fields (pointer + brief; no METH-W57 text existed here to duplicate) | `89b79df7795671f1a39db0cc2cb1fba1dadc4dd88461cacbae0122921038a63f` | `ae640a5886d2b00febdc2a88e1a82d364466862ed331a106f73f34e064dc7074` |
| `~/workspace/research/vertex-ai-run/agy-config/lessons/SHARED_BOARD.md` | METH-R47 processing summary appended | `ea9fd0ebe646b9b10d309e508535b2b42014d768fe3b54dd7d2e6913059f655d` | `aa2deb89af654cd2733b829f278d7141377967ce2bc23becc1fbf8e614e31750` |

Single-home discipline: each rule's full text lives in exactly one file (compute/pricing/plateau in LOCAL_COMPUTE_RULES; freeze/scheduling/scoring/reporting in dragon_swarm); plugin §13.9 is a pointer with a one-paragraph brief so agy-side agents see the fields exist. Installed-copy sync is Dragon's close step, verified by the shas above.

## Component priority for run 48 (order the lead freezes in)
Input: FP_REVIEW §5 ranking (decisive value per measured cost, one lane per duplicate slot). Desk before heavy; independent falsifiers not gated on the stalling hole certificate (FP4, now rule). Scoring ($P$, threshold, graph $w$) remains the run-48 agenda's work — this is the component order into that scoring, with fork §0 conditionality carried in every T1 score (FP7). No lane below closes a gap or moves the recount by itself; each moves a named subcondition.

0. **Freeze-gating desk audits (before the freeze closes):** lane 7's dependency/cost audit and lane 8's decision audit — they determine scheduling (FP4) and whether decision-value work enters at all (FP7), so they precede the freeze they shape.
1. **Desk certificate pair, parallel:** lane 1 (interval/completeness lemma + `complete_all` audit, margin-10 freeze folded in) and lane 2 (sector-equivalence group, corrected reps 1,4,2,4,4,1). Both precede any certificate re-freeze; together they decide whether FP2's reopen is record completion or a method build, at ~3× cheaper certificate cost.
2. **Decision-value desk branch, parallel:** lane 8 K-B4a (if the step-0 audit shows ranking change) — scored on decision value, no heavy window, decides nothing for Brandon but sharpens the fork.
3. **Cheap object-changing falsifiers (desk/small, ungated):** lane 3 wetting inequality (≤30 CPU-min; can re-aim G-D3 before certificate spend), lane 6 interface $\Delta F$ (≤30 CPU-min; non-droplet slot before the one-sided search), lane 9 fluctuation desk estimate (parallel to lane 4). Micro-checks ride here: A-05 salvage (norm-normalised ratio vs census 3, minutes); A-04 only re-scoped to the diagonal path, never as written.
4. **Competitor bulk slack:** lane 4 (A-07 narrowed, both-crystals-exist points only, ≤1 CPU-h measured chunk) — prices H3's equilibrium half.
5. **Floor-cause pair (first solver spend, one sector):** lane 5 B-03+B-05 (caps 600 s / 900 s, measured first chunk, plateau-abort rule live; B-06's seed-varied sector folds in here). A-02/A-06 held behind it; B-02 threshold-count held as fallback if lane 1's lemma fails.
6. **Independent falsifier, parallel window:** lane 7 bond-only lane at measured e4-pair rates (~3622 s), certificate-method condition explicit in the freeze — scheduled in parallel, **not** gated on the hole certificate. FP3 rung likewise un-gated, after its desk pitchfork-sign test.
7. **Carried heavy candidates, re-priced, sequenced by their cheap predecessors:** lane 10 $A_2\oplus A_2$ barrier at e4 (>$1 CPU-h; after lane 3 — object changes if wetting holds), lane 11 two-centre search (≥42 CPU-min search-only; after lane 6; frozen one-sided).
8. **Priced-out / last:** lane 12 conserved-dynamics census (1–2 CPU-h), lane 13 finite-size $\lambda_p$ (2–4 CPU-h) — freeze only if measured caps allow after 0–7; otherwise PARKED with reopen conditions, not carried by default.

Parked below threshold: B-02/A-01 (fallback only), A-02/A-06 (behind lane 5), edge barrier lane (struck, FP6 kill — no barrier lane near $|\eta|=0.69$), H1 as a new item (already dispositioned via PS-R47-1; lane 11 is its carried test, no double-count).

## Open items for parent/lead
- Direction check NOT RUN (depth 2) — route to grader-adjudicator for the record.
- Watchdog heartbeat implementation parked with `tooling/swarm-ops` owner (rule adopted above).
- Installed-copy sync of the three edited operating files, verified against the after-shas.
