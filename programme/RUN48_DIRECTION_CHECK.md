# DIRECTION_CHECK_R48 — grader-adjudicator direction-check, IRH run-48 methodologist pass (2026-12-12)

- **Authority/scope:** ADOPTED_2026-12-11 change 5 — methodologist edits are direction-checked for the record; this check does not block adoption. Desk only; no heavy compute.
- **Read in full:** `~/workspace/swarm/run48/coord/METHODOLOGIST_R48.md`; the METH-R48 additions in `~/workspace/custom-skills/dragon_swarm/SKILL.md` (rule 9 clarification + METH-R48 note, line 77), `~/workspace/research/vertex-ai-run/agy-config/LOCAL_COMPUTE_RULES.md` (METH-R48 addendum), plugin rules `~/workspace/research/vertex-ai-run/agy-config/dragon-research-discipline/rules/AGENTS.md` §13.12, and the METH-R48 section of `~/workspace/research/vertex-ai-run/agy-config/lessons/SHARED_BOARD.md`.
- **Overall verdict: PASS.** Every edit is tighten or neutral; no gate was loosened or removed; no boundary breach found. One scope observation (item 4 below) is recorded for the parent/lead; it does not change the direction ruling.

## After-sha verification (`sha256sum`, this check)

| File | Report after-sha | Measured | Result |
|---|---|---|---|
| `~/workspace/custom-skills/dragon_swarm/SKILL.md` | `db1ee62fc5f1c019fa7430f62a9cdf4f73fe2773237297dd73386b50c1bff5f6` | `db1ee62fc5f1c019fa7430f62a9cdf4f73fe2773237297dd73386b50c1bff5f6` | **PASS** (exact match) |
| `~/workspace/research/vertex-ai-run/agy-config/LOCAL_COMPUTE_RULES.md` | `926dda5f4ca68efa41cce99c3be289d4793dc96ccfad044661fda1e063750bdb` | `926dda5f4ca68efa41cce99c3be289d4793dc96ccfad044661fda1e063750bdb` | **PASS** (exact match) |
| `~/workspace/research/vertex-ai-run/agy-config/dragon-research-discipline/rules/AGENTS.md` | `ff2c7202fd32448c8caf386d663e9c14fc7f78b6abbdd9c15efa2fb3a08d9211` | `ff2c7202fd32448c8caf386d663e9c14fc7f78b6abbdd9c15efa2fb3a08d9211` | **PASS** (exact match) |
| `~/workspace/research/vertex-ai-run/agy-config/lessons/SHARED_BOARD.md` | `563337647e270709bf0500aa3cb7db2e5a0d7517f9739c823489004d74396a3b` | `563337647e270709bf0500aa3cb7db2e5a0d7517f9739c823489004d74396a3b` | **PASS** (exact match) |

Before-shas in the report cannot be re-measured after the fact and were not independently verified; the after-shas pin the current text of all four files, which is what was direction-checked.

## Per-edit direction rulings

| # | Edit (home) | Direction | PASS/FAIL | One-line reason |
|---|---|---|---|---|
| 1 | Board sign-off line in lead close checklist (dragon_swarm METH-R48 (vi); board section) | **Tighten** | PASS | Adds a mandatory reporting line (entries filed or explicit nothing-new per role) after the third consecutive empty close; reporting only, no gate slot consumed. |
| 2 | Branch-protecting drop rule, PS-R48-6 codified (dragon_swarm METH-R48 (i)) | **Tighten** | PASS | Constrains reverse-$P$ drop order (branch partition + incidence basis at freeze; last undecided lane of a branch protected); the below-threshold/PARKED exception only prevents protecting dead lanes, it does not widen any permission. |
| 3 | L48-13 reopen condition re-stated with expiry (report; board section) | **Neutral/tighten** | PASS | Replaces a stale condition (lemma KILLED) with a named-input-or-Brandon-direction condition **and** an idle-window requirement, price re-measured, plus an expiry at run-49 close; nothing reopens more easily than before. |
| 4 | Witness-rule sunset clock: applicable-object waves/runs only (dragon_swarm rule 9) | **Neutral** (clarification; effect preserves the gate) | PASS, with observation below | Counting only is clarified and the witness requirement itself is explicitly unchanged; delaying demotion for inapplicability keeps check 3 in force longer, so it cannot loosen rigor. |
| 5 | Certificate-standard inheritance, §6.1 single form; A48-06 tiers not a second standard (dragon_swarm METH-R48 (ii)) | **Tighten** | PASS | Bars any run-49 use of the margin-10 + probabilistic threshold-count standard without a numerical inheritance criterion frozen before use, and refuses a second, weaker alternative standard. |
| 6 | Extraction identifiability gate, B-09 form, inside check 1 (dragon_swarm METH-R48 (iii)) | **Tighten** | PASS | Every EXP freeze must now carry an executable object constructor, degeneracy/lever check, and unit-class price table, with $p_v$ split; its retrospective kill condition governs the rule's future, not any current permission. |
| 7 | Pin/boot fingerprint + mandatory window-entry probe (LOCAL_COMPUTE_RULES METH-R48 addendum) | **Tighten** | PASS | Mandatory recorded probe before the first heavy chunk of any window and after every restart/boot/interpreter change; never unpinned, memwait never lowered, re-pin only by recorded amendment with fresh probe PASS. |
| 7a | B-10 fingerprint automation not adopted as a requirement (same addendum) | **Neutral** | PASS | Declining a new automation requirement loosens nothing existing; manual recorded re-pins stand regardless, and automation is gated on its replay kill test. |
| 7b | Segfault/timeout chunk = NOTDONE, never a failure count (same addendum) | **Neutral** | PASS | Correct classification of infrastructure failure; it changes no verdict standard and cannot convert a scientific failure into a pass. |
| 8 | Provenance fields + scope-carrying audit (dragon_swarm METH-R48 (iv)) | **Tighten** | PASS | Mandatory freeze provenance fields (seeds in the freeze, versions, shas) and mechanical sampled audit of scope tuples under check 4 replace vigilance with a checkable record. |
| 9 | PS-R48-FP1 composition audit gating run-49 agenda construction; standing scoped H-gates PS-R48-FP3/FP4/FP5; qualified IDs (dragon_swarm METH-R48 (v)) | **Tighten** | PASS | Adds a scoped, expiring precondition on the run-49 agenda freeze and binds three named future freezes; administered inside existing checks, no new counted check. |
| 10 | Plugin rules §13.12 pointer + brief | **Neutral** | PASS | Pointer with a faithful brief; no rule text duplicated, so no second home can drift from the dragon_swarm/LOCAL_COMPUTE_RULES text. |
| 11 | Shared-board METH-R48 processing section | **Neutral** | PASS | Record of the pass (including the third board-use gap, not backfilled); it restates the rulings and changes no rule by itself. |
| 12 | Gate budget restated 6 of 10 active, 4 free; no sunset | **Neutral** | PASS | Count, cap, and check list unchanged; all new machinery is administered inside checks 1–2 and 4 or as reporting, so the budget is not gamed by relabelling. |
| 13 | Run-49 component priority (two reorderings, with reasons) | **Neutral** | PASS | Ordering future work is the methodologist's delegated function; no lane's freeze standard, score, or verdict condition is altered. |
| 14 | Rejected forms: A48-06 as second standard; B-10 automation as requirement; extraction/witness merger | **Neutral/tighten** | PASS | Each rejection keeps the stricter single form or keeps both rules standing separately; no protection is retired by merging. |

## Observation (not a direction failure)

- **Item 4 scope wording:** the report, board section, and plugin §13.12 describe the sunset-clock clarification as the **witness rule's** clock, but the edited rule 9 text generalises it: "A check's sunset clock runs only on waves/runs where it had an applicable object," with the witness rule as the parenthetical example. The general form has the same direction (it preserves checks rather than loosening them), so the PASS stands, but the generalisation is broader than the disposition that authorised it and could in principle retain a genuinely inapplicable check indefinitely. Recommend the parent/lead either narrow rule 9 to check 3 or record the general form as adopted deliberately at the next close; no verdict, grade, or recount depends on it either way.

## Boundary check

No edit touches any protected surface:

- **Verdicts:** none changed. The PS-R48-6 substance flip to Y and the 5Y/2N-yet figure are prospective pattern-seeker accounting from codification; the adjudicated 4Y/3N-yet tally is explicitly left standing as recorded, not rewritten.
- **Grades:** none changed or re-awarded; G-D3 remains OPEN as stated in the dragon_swarm note and board section.
- **Recount 90/45/27/14/4:** stated unchanged in the report, the dragon_swarm METH-R48 note, and the board section; no edit alters it.
- **Frozen EXPs:** none modified. The extraction gate's retrospective test reads EXP-4803/4806/4808/4809 objects; provenance fields bind future freezes only.
- **Grade definitions:** untouched. The $p_v$ split is lane scoring, the §6.1 criterion is a prospective inheritance standard, and the witness requirement itself is explicitly unchanged.
- **Carve-outs / identity / safety rules:** untouched; the L48-13 condition's Brandon-direction alternative respects, rather than bypasses, his authority. No paper or repo was edited; the four edited files are exactly the four whose after-shas verify above.

**Direction check result: PASS on all 15 rulings (items 1–14 including 7a/7b), no boundary breach, one scope observation on item 4 for the record.**
