# METHODOLOGIST_R50 — IRH run-50 close, methodologist pass (2026-12-16)

- **Role/boundaries:** methodologist under the adopted overhaul
  (Brandon 2026-12-11, `ADOPTED_2026-12-11.md` change 5). Nothing here
  touches verdicts, grades, the recount (**90/45/27/14/4, unchanged**),
  frozen EXPs, papers, repos, grade definitions / I-levels, carve-outs,
  identity/safety rules, or the protected core. **G-D3 OPEN**; G-D3a
  **SATISFIES-SCOPED** C/I1 at the e4 hole exactly as adjudicated —
  never a certified saddle unscoped, never rigorous. **FP2 NOTDONE
  PARKED.** No gap closed in run 50. Identity **not answered, not
  conceded.** Desk only; no heavy lock; the only computation run by
  this pass is a read-only log reconstruction (`meth50_memavail.py`,
  exit 0, threads 1, $<1$ s).
- **Inputs read:** methodologist agent file; `dragon_swarm` SKILL.md
  (rules 7–10, METH notes through METH-R49 and METH-W61);
  `ADOPTED_2026-12-11.md`; `LOCAL_COMPUTE_RULES.md` (all addenda);
  `run49/coord/METHODOLOGIST_R49.md` (form); every file in
  `run50/coord/` (AGENDA50, FREEZE50, PREMORTEM50, SCORE_CHECK50,
  PROPOSITIONS, DISPOSITIONS, EXTRACTION_TRIAL50, BOARD_SIGNOFF50,
  STATE) and `run50/adj/` (ADJUDICATION, VERIFIER);
  `run50/coord/fp/FP_REVIEW.md` in full (1,037 lines; §§0–9) and
  FP_HANDOFF; shared board (agy-config mirror, sole copy on this
  machine); `tooling/swarm-ops/watchdog.py` (paused branch);
  run-47/48/49/50 chunk logs and STATE files for memory readings;
  overhaul REPORT §3 (priority score definition);
  `legs/W62-COORD/close/CLOSE_REPORT_W62.md` §4 (concurrent wave-62
  close, METH-W62 pending — see concurrency note).
- **Direction check:** NOT RUN — this pass ran at depth 2 and cannot
  spawn a grader-adjudicator child (same limitation as every
  methodologist pass since METH-W56). Parent to route; adoption stands
  under Brandon's delegation. Directions are labelled per edit below;
  **one loosening** (retirement of extraction-trial *scoring*, §(a)),
  labelled as such, with its replacement check named.
- **Concurrency note:** the wave-62 close ran concurrently and
  **METH-W62 landed during this pass** (dragon_swarm METH-W62 note,
  plugin §13.16, board IDLE-W62 lesson + METH-W62 processing). My edits
  are append-only on top of it; "before" shas below are the post-W62
  states, re-read immediately before each append. My plugin section is
  therefore **§13.17**. METH-W62-1 had already adopted the idle-close
  watchdog rule; my (d) is a refinement of that rule, not a second one.

## Board processing — R50-B1..B3 (appended to the board at this close from `coord/BOARD_SIGNOFF50.md`)

The depth-2 lead reserved the IDs and deliberately did not append (to
avoid a concurrent-edit collision); appended verbatim here, attributed
to their filers, not rewritten. Board sign-off line was filed: second
consecutive IRH close with entries (runs 49, 50). Sign-off retained,
no escalation.

### R50-B1 (lead: wrong-object RETURNS is the teeth) — ADOPTED, with the extraction decision (a)
Same failure mode as FP §3.2 / FP8. Implied change: object identity
(RETURNS against a frozen invariant vector), not executability, is
the freeze requirement. Adopted as the surviving half of the
extraction gate under decision (a). Direction: tighten.

### R50-B2 (pattern-seeker: H1/2/3/6 substance-changed; freeze the comparator before candidates) — ADOPTED IN PART
Adopted: *comparator frozen before candidates* — every identity
candidate freeze names its comparator family (generic MPFC at matched
$\gamma$, or a stated successor) and the family's axiom list before
any candidate is stated; this is the generalisation of the L50-01
ruling and is the first precondition of FP §3.1(vi). Not adopted:
the substance claim "H1/2/3/6 all substance-changed" — FP7 (§3.3)
shows PS-R50-1/2/6 restate kill conditions already in run-49 FP §7 /
AGENDA50; substance is plausibly 2 (PS-R50-3, PS-R50-4). Recorded as
filed, re-denominated under decision (c). Direction: tighten.

### R50-B3 (verifier/grader: nothing new; same-hands I1, check-4 timing honoured in form only) — ACCEPTED as a defect report
Accepted as filed and treated as evidence for decision (e): check 4
was not operated for the second consecutive IRH run.

## (a) Extraction gate (FP8, FP §3.2/§7.3) — run-50 outcome "unscorable as pre-registered"; **trial scoring RETIRED**, constructor RETURNS kept as a plain freeze requirement

- **Entered:** run-50 extraction-trial outcome = **"unscorable as
  pre-registered"** (13 freezes; flags 04 decisive wrong-object,
  05-bank, 12, 13; desk-scoped rate $1/4=25\%$ strict vs $3/6=50\%$
  with exploratory — verdict flips on taxonomy alone; flagger = freeze
  author; intent self-assigned with no timestamped intent freeze;
  07/11 censored as clean). The gate's evidence label stays WEAK for
  the scoring and is closed there.
- **Decision: option (b), retire scoring.** Reasons, on evidence and
  team realism:
  1. *Pooling runs 50–51 is contaminated.* Run-50 counts were
     classified by self-assigned intent with no intent freeze; a
     closed taxonomy defined now, after the run-50 flags are known,
     would re-classify them post hoc — the exact gaming surface
     PS-R50-9 named. Clean pooling would start at run 51 alone.
  2. *Power.* At $\sim$10–13 freezes per run and $\le 1$ decisive
     catch per run, a $\ge 1/3$ line cannot be given stated error
     rates in fewer than several runs; the trial would stay WEAK
     through run 53 at least while consuming a separated flagger
     (one more depth-2 child per run) and the intent-freeze ceremony.
  3. *What has teeth is not the scoring.* The only catch is L50-04
     (constructor executed in 0.035 s, returned an exact torus
     translation of the hole, norm diff $1.3\times10^{-12}$), and it
     came from executing the constructor and checking RETURNS, not
     from the scoring. The scoring has caught nothing in runs 49–50.
- **What stays (inside check 1, no slot):** every freeze whose lane
  constructs an object files (i) the constructor **execution log**
  (output, not existence; R49-B1), (ii) a **RETURNS invariant vector**
  frozen before execution — for field objects: norm, mean, shell
  structure-factor phases, droplet/defect centroid relative to lattice
  phase, gradient norm, Hessian index where a typing claim is made
  (B50-08 form, R49-B2) — with the reference objects' values printed
  and the target required to differ where it must differ, (iii) the
  lever/degeneracy check and unit prices. A constructor that executes
  but RETURNS the wrong object is a freeze failure (not a "flag").
  The spot-check verifier samples constructor outputs under check 4.
  The lane-intent field stays as descriptive metadata (it informs
  ABSTAIN vs PARKED), **not scored**.
- **Retired:** the flag/no-flag scoring, the $\ge 1/3$ /
  decisive-die decision line, the false-positive taxonomy, and any
  "gate evidence" claim for extraction scoring. Language capped:
  run-50/run-51 extraction results are reported as catches/misses
  counts only, never as gate validation.
- **Direction: LOOSENING** (a pre-registered scoring ceremony and its
  kill line removed). Replacement check: the RETURNS invariant vector
  + verifier sampling of constructor outputs, which is stricter on
  object identity than the retired scoring ever was.
- **Reopen condition (named):** a decisive lane dies at extraction
  (object not what the freeze said) in a lane whose freeze passed the
  RETURNS check — a miss of the plain requirement — reopens a scored
  gate with a separated flagger and a closed taxonomy frozen before
  any counting, starting fresh from that run. **FP8 is discharged by
  this decision.**

## (b) Capacity plan enforcement (FP6/FP7/FP9, FP §3.3/§7.4) — mandatory run-51 agenda section

**Empirical MemAvailable reconstruction (desk, read-only,
`run50/coord/meth50_memavail.py`, sha256
`9525304eb8b52bf36a46e338024758a10cd3cab62bae0253e46ddc9982953ea7`,
exit 0):**

| Reading | Source | n | min | p25 | median | p75 | max | $\ge$2700 MB |
|---|---|---|---|---|---|---|---|---|
| pre-deflate, chunk entry | run-48 chunk logs | 36 | 305 MB | 2288 | 3705 | 4732 | 6391 | 25/36 = 0.69 |
| post-deflate, memwait try 1 | run-48 chunk logs (2026-12-12T10:00:48Z–15:01:02Z) | 63 | 2546 MB | 4239 | 5359 | 6569 | 6851 | **61/63 = 0.97** |

STATE-recorded window-entry readings: run 47 — 3,567 MB at the
22:00Z entry; 2279→1666 MB at 23:25Z when deflate was attempted via
`drop_caches` (read-only, ineffective); 510 MB → 6.55 GiB at 01:56Z
with the wave-57 `deflate_balloon.py`. Run 48 — 922 MB (09:34Z) and
335 MB at a window entry, both pre-deflate. **Runs 49 and 50 chunk
logs carry no MemAvailable records at all.** Run 50's "MemAvailable
$\sim$1.08 GB" was a **pre-deflate** reading taken in the 16–18Z
**wave** window; no deflate was attempted and no run window was
entered before adjudication at $\sim$16:35–16:40Z.

**Reading (D/I1, scoped: one run, one day, one boot family, chunk
entry as proxy for window entry):** after the named deflate script,
the 2,700 MB gate passed on the first check 97% of the time. The
binding constraint in run 50 was the **calendar** — adjudicating
$\sim$1.4 h before the first run window — not memory. This sharpens
FP6 rather than relaxing anything: the memwait gate is **not**
lowered and the deflate rule is unchanged.

**Run-51 agenda section "CAPACITY PLAN" — mandatory, frozen with the
agenda, checked by the hand-2 score check (inside check 1, no slot):**
1. **Window table:** every heavy lane → a named in-run heavy window
   (UTC run windows 02/06/10/14/18/22, 2 h each), or the literal
   status **"queued, not in run"**. A heavy lane without an in-run slot
   is never scored NOTDONE-PARKED inside the run.
2. **Lock caps summed per window** against **usable 1.75 h per 2 h
   window** (0.25 h reserved for deflate + window-entry pin probe +
   flock/handoff margin; the lead may re-measure and re-set this once,
   recorded). Pre-committed **drop order** per window, branch-protecting
   (METH-R48 rule), extended to the full queue.
3. **Window-entry log** `coord/WINDOWS51.md`: at **every** run-window
   entry during the run, whether or not a lane claims it — boot id,
   MemAvailable **pre-deflate** and **post-deflate** (memwait try 1),
   pin-probe result, lock holder. This makes the gate distribution a
   measured series, not an anecdote.
4. **Run length follows the table:** the run spans as many run windows
   as the table claims; **adjudication happens after the last claimed
   heavy window** (or after an explicit recorded drop of its lanes),
   never before the first. Desk lanes run in parallel and do not wait.
5. **Measured first chunks** with done-markers re-price the remainder
   before the next chunk (METH-R47); unit prices banked into the table.
6. **Obstruction age** is carried through splits and absorptions (a
   child lane inherits its parent's age; FP §3.3) and printed in the
   table.
7. **Artefact vs substance MET wording:** a MET that exports a
   number-changing owed field is worded "MET-pending-<field>" (e.g.
   L50-05 convention is "MET-pending-$V$") until the number is printed.

Template for run 51 (lead re-prices from measured chunks; caps are
the frozen run-50 caps where they exist):

| Window | Lane (slot) | Lock cap | Sum vs 1.75 h | Drop order in window |
|---|---|---|---|---|
| W-A (first run window after freeze) | spectra bank chunk 1 (6) 0.625 h; band prerequisite first chunk (5) $\le$0.5 h measured | $\le$1.125 h | fits | 5 before 6 |
| W-B | second-engine first rep eoee (9a, after predicate passes desk plants) 0.938 h; bank remainder priced from chunk 1 (6) $\le$0.8 h | $\le$1.74 h | fits only if chunk-1 price holds; else 6-remainder → W-C | 9a before 6 |
| W-C | mask-constructor warm seed (9b, only if RETURNS passes) 1.05 h; band remainder (5) | $\le$1.75 h | fits | 9b before 5 |
| — | L50-11 connectivity; $\sigma$ slab | — | **queued, not in run** | — |

Frozen run-50 caps $1.05+0.625+0.938+0.625=3.238$ h exceed one window
(as FP found); three windows give $3\times1.75=5.25$ h, so the
three-window run is sized to the queue with margin. **FP6 repetition
test (binding):** if run 51 again adjudicates before its first claimed
heavy window, FP6 is confirmed by repetition and the methodologist
records it as a **structural defect** in the run-51 close, escalated
to Brandon with the agenda-construction step that produced it — not a
scheduling accident.

Direction: tighten (enforcement of F15/METH-R47 discipline already
adopted; no new counted check).

## (c) FP7 — novelty tags and counterfactual substance

- Every run-51 proposition is filed with a **novelty tag**:
  **AR** (agenda-restated — its kill condition is already present in
  the prior FP review §7, the agenda, or a freeze; cite file:§) or
  **NO** (new obstruction — no such citation exists), and a
  **counterfactual line**: what the target lane would have done absent
  the proposition.
- **Tagger:** a hand other than the pattern-seeker and the lead (the
  grader child, at filing, before outcomes). If no such hand exists,
  the tag is filed "same-hand" and substance credit is capped at
  register.
- **Substance** is credited only to NO-tagged propositions whose lane
  outcome or wording differs from the counterfactual; AR propositions
  earn register at most, however their H-gate is discharged. Report
  as: NO-substance / NO-total / AR-total, plus the advance expectation
  restated in the same units. This is the IRH counterpart of METH-W61
  (i) novelty delta.
- **Run-50 re-denomination (reporting only, no ledger rewrite):**
  9/9 acceptance stands as recorded; it is not cited as validation;
  substance in these units is plausibly 2 (PS-R50-3, PS-R50-4), against
  an advance expectation of 2–4.
- Direction: tighten (accounting). No slot; inside check 6.

## (d) Watchdog defect — lesson + rule specified, implementation parked with `tooling/swarm-ops`

- **Lesson (recorded on the board):** "paused" was counted healthy.
  `watchdog.py` (paused branch, ll. 199–217) returns `paused` before any
  staleness test; run 50 sat **59.2 h** (FP_REVIEW.md 2026-12-13T20:15:42Z
  → close dispatched 2026-12-16T07:28:58Z) and wave 62 about **57 h**
  (FP_REVIEW.md 22:31:11Z → close report 2026-12-16T07:29Z) after their
  reviews landed, with no alert. Brandon had to ask again. The chain
  rule ("FP review lands ⇒ dispatch the close the same turn") existed
  and was not machine-watched.
- **Rule:** already adopted by **METH-W62-1** (wave-62 close, same
  day): paused + `fp/FP_REVIEW.md` newer than the PAUSED heading + no
  close report ⇒ close-owed, healthy for `stale_hours` then stale;
  `paused-aged` print for pauses $>24$ h. **METH-R50-4 refines the
  same rule** (one rule, not two): (a) threshold **N = 60 min**
  (`close_owed_minutes`) instead of `stale_hours` = 2 h, because the
  chain rule is "same turn" and one watchdog cycle is 30 min;
  (b) a STATE.md `CLOSE IN PROGRESS` heading counts as a close entry
  (run 50 had one at 07:28:58Z before any close report), so an active
  close is not flagged; (c) secondary **FP-COMPILE-OWED** (round-1 FP
  files idle $>6$ h, no FP_REVIEW.md). Status string
  **STALE-CLOSE-OWED**, stale exit class. Full implementation spec,
  config keys and acceptance replays:
  `~/workspace/tooling/swarm-ops/PARKED_STALE_CLOSE_OWED_SPEC.md`.
- **Implementation:** PARKED tooling item owned by `tooling/swarm-ops`
  (code not written here). Until implemented, Dragon's wake checks
  PAUSED programmes for an existing FP_REVIEW.md by hand.
- Direction: tighten.

## (e) Separated hands — run-51 team requirement (launch condition)

Run 50 was one same-hands lead (lead = proposers = pattern-seeker =
verifier = grader; DISPOSITIONS, ADJUDICATION, VERIFIER headers), the
second consecutive IRH run so (run 49 likewise). The cause is
structural: a depth-2 lead cannot spawn. **Run 51's lead is a depth-1
subagent that can spawn depth-2 children; therefore same-hands is no
longer an excuse, and the team below is a launch condition**, recorded
in FREEZE51:

| Role | Hand | When | Notes |
|---|---|---|---|
| Lead | depth-1 | throughout | briefs, dispatches, judges, steers; never produces, verifies or grades |
| Proposer P1 — identity instrument | depth-2 child | launch | slots 1, 2 (desk) |
| Proposer P2 — reading (C) | depth-2 child | launch | slot 8 (C) leg + REPORT_5012 successor desk leg (signature mechanism; reflection-positivity route open) |
| Proposer P3 — substrate change | depth-2 child | launch | slot 8 substrate leg + slot 7 θ-term audit (gauge sits with the defect/substrate structure) — (C) and substrate never share a proposer (both-paths, neither parks) |
| Proposer P4 — T1 heavy measurement | depth-2 child | launch, works the window table serially | slots 5, 6, 9 (one heavy job at a time anyway); runs its own mechanical checker steps |
| Pattern-seeker | depth-2 child | launch; PROPOSITIONS.md **before** desk freezes | novelty field per (c); H gate power time-boxed |
| Grader / adjudicator | depth-2 child | novelty tags at filing; adjudication after the last heavy window | explicit rubric; never produces or verifies |
| Spot-check verifier | depth-2 child | **spawned after the heavy verdicts land** | re-runs one packet in full + every load-bearing verdict; quotes tool+version+exit; samples constructor RETURNS outputs and exhibition clauses |
| Dissent | pattern-seeker (gate power) + grader rulings on contested directives | — | — |
| Slot 10 calibration check | depth-2 child (may be the grader before adjudication) | desk, any time before adjudication | not the lead, not a proposer whose lanes are scored |
| Methodologist | at close | after FP review | — |

- At most 3 **computing** children at once (LOCAL_COMPUTE_RULES 10);
  desk children are not counted. Children concurrently desk-working
  is expected.
- **Fallback:** if spawning fails, the lead records
  **"SAME-HANDS FALLBACK"** with the error text in STATE.md and FREEZE51,
  and every MET carries I1 plus "check 4 not operated" in its scope; the
  methodologist reports it to Brandon at close. No silent fallback.
- **Outside hands (option, not a requirement):** per Brandon's
  2026-12-16 direction the Claude duet and Co-Scientist are Dragon's to
  task. A load-bearing verdict (e.g. the slot-1 rank exhibit) may be
  sent to one of them for blind re-derivation; that is a different
  model and the only route to above-I1 checking on this machine.
  Their output is outside work, audited claim by claim, moves no grade
  alone. Routing is the parent's, not this pass's.
- Direction: tighten (delivering check 4 as designed).

## (f) Gate budget, catch evidence, H-gates, ABSTAIN/PARKED age outcomes

**Active counted checks — 6 of 10, 4 free. No new check admitted,
none retired.** (The extraction trial lived inside check 1; retiring
its scoring frees no slot and needs none.)

| # | Check | Run-50 status | Catch evidence |
|---|---|---|---|
| 1 | Preregistration freeze | **caught** | Frozen constructor execution caught L50-04 wrong object pre-heavy (REPORT_5004; constructor50.py exit 0, norm diff $1.3\times10^{-12}$); PS-R50-3 H blocked a $4\times0.533\%$ band before any 07M freeze; frozen kill lines fired as written (L50-02, L50-09). Named miss: extraction *scoring* unscorable (→ (a)). |
| 2 | Computation gate | **caught** | Rival-plant estimator series killed the $\sigma$ extrapolation route before real data (REPORT_5008: sign flips lin $-0.0083$, exp-rival $-0.0237$, quad $-0.0134$); all desk numbers capped C/I1, no engine-independence wording (H2). Record correction owed (FP §4.10: log-quad $0.0052<\sigma^*$) — corrections log, not this pass. |
| 3 | Witness rule | **no applicable object** | No conditional Lean theorem considered for 4K; clock does not advance (METH-R48). |
| 4 | Separated hands | **not operated; second consecutive IRH no-catch run** | VERIFIER.md: verifier = lead, "independence NOT claimed". See ruling below. |
| 5 | FP close review | **delivered** | 64 items 32/31/1, not plant-validated; caught codimension leak/mis-denomination, extraction unscorability, capacity over-subscription (3.238 h vs 2 h), REPORT_5008 false inequality. Exempt from demotion. |
| 6 | Pattern-seeker gate | **caught** | PS-R50-3 (band category) and PS-R50-4 (volume factor) changed lane wording/convention; all 9 dispositioned before adjudication; H1/2/3/6 discharged by lane outcomes. Qualified by FP7 (substance plausibly 2/9). |

**Check 4 ruling.** Under the per-programme count, check 4 has now
had two consecutive applicable IRH runs with no catch (49, 50). I do
**not** apply the demotion, and say so openly: (i) separated hands
for load-bearing verdicts is protected core — demoting it is an
amendment only Brandon can make; (ii) the sunset rule measures whether
an *operated* check catches enough to justify its cost; in runs 49–50
the check was never operated (no second hand existed at depth 2), so
the no-catch carries no information about its cost/benefit — the
failure is in staffing, not in the check; (iii) on the joint cross-programme sequence
check 4 caught in wave 61 (METH-W61) and in wave 62 (METH-W62: "all
six checks caught … check 4 weakened by same hand"), so the budget-wide
sunset clock is not at 2/2 in any case. Remedy: decision (e) makes the team a run-51
launch condition. **Reported to Brandon as a decision for him:** if
he wants the sunset rule applied to a non-operated protected check,
that is his call; the methodologist will not make it by default.

**Standing scoped H-gates into run 51 (administered inside checks
1/5/6, not counted checks; one-in-one-out by burden):**

| Gate | Binds | Expiry / discharge |
|---|---|---|
| FP1 + FP10 (one gate pair) | codimension compute freeze, A50-12 compression freeze, ToE-criterion ratification text; identity language capped at "candidate" (absorbs run-49 FP3) | §3.1 freeze gate (i)–(vi) met, or rank exhibit records codimension 0 (scalar sector dead-by-design) |
| FP6 | run-51 agenda: capacity plan per (b); adjudication after heavy window | run-51 close (repetition test decides escalation) |
| FP7 | gate-validation claims from proposition acceptance; novelty tags per (c) | run-51 close if tags filed by a non-lead hand |

Discharged / folded at this close, not carried: **FP8** (decision (a));
**H2** (expired at run-50 close per METH-R49; engine-independence
wording stays barred under check 2 until the engine runs — a wording
rule, not a gate); **FP3** (folded into FP1/FP10's cap); **FP4**
(naming discharged; the bank itself is slot 6 work); **FP2 gate**
(dispositioned by L50-02 kill; raw-$\Theta_c$ cap permanent);
**H3/C5** (expired at mandate map); PS-R50-1/2/3/6 (discharged).
Burden: five gates in at run 50 → three into run 51.

**ABSTAIN/PARKED age outcomes (METH-R49 (vi) rule; obstruction age
carried through splits per (b)6).** The lead must record one of
re-score / park-with-reopen / drop for every item at age $\ge2$, in
the run-51 agenda. Recommendations:

| Item | Carried age | Recommendation | Basis |
|---|---|---|---|
| **L50-04** off-centring (from L49-05) | 2 | **Re-score** into slot 9b: desk constructor per B50-08 RETURNS spec, coarse $\le$60 s execution; warm seed only if RETURNS passes **and** W-C is free. **Hard expiry:** if RETURNS fails at run-51 freeze, the heavy governance probe in this form is **dropped** with the measured signature recorded — no third roll. | Two failures with different signatures (non-constructible; wrong object); the governance question (index-1 point below 87.6164 off-centring?) is upstream of 07M object choice on the G-D3b chain. Desk cost negligible. |
| **L50-08** $\sigma$ (from L49-09) | 2 | **Park-with-reopen** (explicit). Reopen if (i) slot-1 re-split shows the held-out vector saturates and needs a new observable (B50-03 branch), or (ii) the capacity table shows a free run window after slots 5/6/9. Status **"queued, not in run"**. **Expiry:** run-52 close ⇒ drop if not re-entered. | Estimator route killed at design size (zero dof); slab route unpriced; CP low unless it feeds identity. |
| L50-07 second engine | 2 (owed since run 49) | Re-score into slot 9a: predicate + planted disagreement desk first; heavy only in W-B. | B50-06; H2 debt. |
| L50-05 spectra bank | 2 (FP4 since run 49) | Re-score into slot 6, W-A chunk 1. | One bank, three consumers. |
| L50-11 connectivity | 2 (A49-01 residue) | **Park-with-reopen**, "queued, not in run"; reopen when 9b constructor passes and a window is free; expiry run-52 close ⇒ drop. | Not in any FP §6 slot; FP §4.4: reframe buys nothing until the constructor exists. |
| L50-12 (C) / L50-13 substrate | 1 | Re-enter via slot 8 (both branches, separate proposers). Neither parks (Brandon). | Scorecard repaired per AS50-14. |
| FP2 | $\ge3$ | Lead records explicitly: **park-with-reopen** with dated expiry run-52 close (reopen: barrier-law lane or e2 completion freezes, per METH-R48) else drop. | Age rule; silent roll forbidden. |

## (g) Run-51 component priority (order the lead freezes in)

Brandon's fork answers bind (2026-12-13 00:31 CST): T1 **and** T2–T5;
reading (C) **and** substrate change both live, neither parks;
noise value **and** $\Theta_c(\eta)$ curve; $U(1)$ defect-charge first
(delegated); identity critical, the ToE criterion **never ratified
pre-loaded**. Identity-instrument repair first. Per Brandon's
2026-12-16 direction, the agenda may be refined with the Claude duet
and Co-Scientist before freeze (outside work, ~3 h time-box); that is
an input to the lead's freeze, not a change to this order.

§3 score $=\frac{\text{Reach}\times\text{Impact}\times\text{Conf}}{\text{Effort}}\times CP\times Simp$
(overhaul REPORT §3). Reach is **methodologist-estimated** (graph
nodes blocked on the component, counted from AGENDA50's implication
graph + FP §7 chains), not script-computed. Effort is Fibonacci in
heavy-lock hours (desk = 1). The binding admission score remains the
agenda's script $P$ (score51.py + hand-2, threshold 0.01 provisional,
uncalibrated until slot 10 runs); §3 sets order.

| Rank | Slot / component | Reach | Impact | Conf | Effort | CP | Simp | §3 | Kind |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **1 IDENTITY-INSTRUMENT-REPAIR** (FP1/FP10 gate) | 5 | 2 | 0.5 | 1 | 1.0 | 1.4 | **7.0** | desk, P1 |
| 2 | **7 DEFECT-THETA-TERM-AUDIT** | 3 | 2 | 0.5 | 1 | 1.0 | 1.0 | **3.0** | desk, P3 |
| 3 | **2 CANDIDATE-SPACE + ToE TEXT** | 3 | 1 | 0.8 | 1 | 1.0 | 1.0 | **2.4** | desk, P1 (ratification clause after slot 1's rank exhibit) |
| 4 | **8 AMPLITUDE-INTERNAL-SPACE** (both branches) | 4 | 2 | 0.5 | 2 | 1.0 | 1.0 | **2.0** | desk, P2 + P3 separately |
| 5 | **5 BAND-PREREQUISITE** | 3 | 2 | 0.6 | 3 | 1.0 | 1.0 | **1.2** | heavy W-A/W-C, P4 |
| 6 | **6 SPECTRA-BANK + OWED NUMBERS** ($V$, $\Theta_c$ protocol) | 5 | 2 | 0.5 | 5 | 1.0 | 1.0 | **1.0** | heavy W-A/W-B, P4 |
| 7 | **9b MASK-CONSTRUCTOR** (L50-04 re-score) | 2 | 2 | 0.35 | 2 | 1.0 | 1.0 | 0.70 | desk spec, heavy W-C conditional |
| 8 | **9a SECOND-ENGINE PREDICATE** | 2 | 1 | 0.8 | 2 | 0.5 | 1.0 | 0.40 | desk plants, heavy W-B |
| — | **3 EXTRACTION** | — | — | — | — | — | — | unscored | **decided here** ((a)); RETURNS spec applies to every freeze |
| — | **4 CAPACITY PLAN** | — | — | — | — | — | — | unscored | **mandatory agenda section**, gates every heavy freeze ((b)) |
| — | **10 SCORE-CALIBRATION** (AS50-20) | 2 | 0.5 | 0.8 | 1 | 0.5 | 1.0 | 0.4 | unscored method desk check, non-lead child, before adjudication; no $P$ cited as calibrated until filed |
| parked | 9c $\sigma$ slab (L50-08) | 2 | 1 | 0.35 | 3 | 0.1 | 1.0 | 0.02 | park-with-reopen, queued not in run |
| parked | L50-11 connectivity | 1 | 1 | 0.5 | 2 | 0.1 | 1.0 | 0.03 | park-with-reopen, queued not in run |

Notes on the order:
- **Confidence citations:** slot 1 0.5 (untried repair; FP §3.1 desk
  count gives generic codimension 2–3, not a past success); slot 2 0.8
  (desk enumeration lanes have completed when frozen, e.g. L50-01);
  slot 5 0.6 (multi-box runs in the same code family worked in run 48,
  v6/v7 $L_n$=16/24); slot 9b 0.35 (failed twice, different
  signatures); slot 9a 0.8 (predicate + plants is standard machinery).
- **Simp 1.4 on slot 1:** removes two asserted assumptions (scaling
  removal of 2 combinations; $K=4$ with $k_4$ static) from a design
  with 2 direct dependents (codimension compute, compression
  accounting): $1+0.1\times2\times2=1.4$.
- Slots 7 and 8 rank above the heavy T1 lanes because they are desk,
  cheap, and the only routes to an identity candidate outside the
  scalar-codimension class; the heavy lanes still run in their windows
  in parallel — rank orders freeze attention and drop order, not
  wall-clock sequence.
- 9a/9b sit below the advisory §3 1.0 line but are retained as
  explicit age-rule re-scores with hard expiries (above), on desk cost
  only until a window is free; this is a recorded exception, not a
  silent carry.
- **Branch partition for the drop rule (METH-R48):** identity desk
  {1,2}; (C) {8C}; substrate {8S,7}; T1 heavy {5,6,9a,9b}; method
  {10}. Shared inputs: slot 6 bank may feed slot 1's conditional
  branch; constructor machinery shared by 9b and the parked
  connectivity lane. Drop order never deletes the last undecided lane
  of (C) or substrate while the other retains $\ge 2$.
- No lane alone closes a gap or moves the recount; close language
  frozen to that effect.

## Edits made (sha256 before → after, append-only)

"Before" = state re-read immediately before my append (post-METH-W62
where W62 had already written). My edit in each shared file is only
the METH-R50 block.

| File | Change | Direction | sha256 before | sha256 after |
|---|---|---|---|---|
| `~/workspace/research/vertex-ai-run/agy-config/lessons/SHARED_BOARD.md` | R50-B1..B3 appended verbatim from BOARD_SIGNOFF50 + METH-R50 processing section | neutral (ledger) | `9823c5f60ba0a256d3eb8b8ce6207d6a01d6e93ba355f154293af11f640eeb64` | `62d947dd08a6985f249579044b1583ee916c7f48ce5cfd5f7178b1810359b2a6` |
| `~/workspace/custom-skills/dragon_swarm/SKILL.md` | METH-R50 note appended (items i–vii) | (i) loosen (scoring) + tighten (RETURNS); (ii)–(v), (vii) tighten; (vi) neutral (no demotion, reported to Brandon) | `8247f5a09fef5057f84544b87075e28a1d0a1cf1fffb1d315679fb31312331ff` | `575740ac566f18d66393d35ced4d760640933bbf7c6fd456f32cf6883d56dc02` |
| `~/workspace/research/vertex-ai-run/agy-config/LOCAL_COMPUTE_RULES.md` | METH-R50 addendum: window-entry memory log; 1.75 h usable-window arithmetic | tighten | `926dda5f4ca68efa41cce99c3be289d4793dc96ccfad044661fda1e063750bdb` | `283ced8736e0df281cd5fa553373db4f8271c89dc4f53ac7e90407c8247395b1` |
| `~/workspace/research/vertex-ai-run/agy-config/dragon-research-discipline/rules/AGENTS.md` | §13.17 pointer + brief (no rule text duplicated) | pointer | `8d1cdb22f550ac01fb2393a083d2da222dd2e7712d2a9b440b30cf3db778935d` | `dad4680d6271fb5b74f19a572937a01a11c95a5fb7a7a69aa4827244f7b61f3c` |
| `~/workspace/tooling/swarm-ops/PARKED_STALE_CLOSE_OWED_SPEC.md` | new file: parked tooling spec (refines METH-W62-1) | tighten (spec, no code) | — (new) | `96014bc5b1cdaf43dc15ab245df3f1dfcfc353fb6c18f0076df59c4a1ddc3ee1` |
| `~/workspace/swarm/run50/coord/meth50_memavail.py` | new file: read-only MemAvailable reconstruction (methodologist tooling, not a record file) | — | — (new) | `9525304eb8b52bf36a46e338024758a10cd3cab62bae0253e46ddc9982953ea7` |
| `~/workspace/swarm/run50/coord/METHODOLOGIST_R50.md` | this report (new) | — | — (new) | posted on the board by the parent (a file cannot carry its own hash) |

**Not edited:** any record file (AGENDA50, FREEZE50, PROPOSITIONS,
DISPOSITIONS, EXTRACTION_TRIAL50, BOARD_SIGNOFF50, STATE, adj/*, exp/*,
fp/*), `watchdog.py`, PRIORITY_SCORE (Theorem R scoring text; IRH uses
`score50.py`-family scripts, no change needed), agent files, papers,
repos. The REPORT_5008 false inequality (FP §4.10) is a corrections-log
item for the close coordinator, not this pass.

## Open items for parent / close coordinator
- Direction check NOT RUN (depth 2) — route to grader-adjudicator for
  the record; one loosening (extraction scoring retired) to check.
- Installed-copy sync of `dragon_swarm` SKILL.md and plugin AGENTS.md
  against the after-shas (note METH-W62 appends underneath).
- **For Brandon (decision, not urgent):** whether the 2-run sunset
  should ever apply to a protected check that was not operated
  (check 4, runs 49–50). Default here: no demotion.
- Corrections log: REPORT_5008 "(error $>\sigma^*$)" false for the
  log-quad leg ($0.0052<0.005519$); verdict unaffected.
- Run-51 agenda: CAPACITY PLAN section + WINDOWS51.md, team table as a
  launch condition (or SAME-HANDS FALLBACK recorded), novelty tags,
  age-rule decisions as tabled, FP1/FP10 freeze gate before any
  codimension compute, ToE text never ratified pre-loaded.
- tooling/swarm-ops: implement the idle-close rule per the spec.
- Backups/merge per standing policy remain the close pipeline's, not
  this pass's.
- Recount 90/45/27/14/4 unchanged; G-D3 OPEN; G-D3a SATISFIES-SCOPED,
  never a certified saddle unscoped; FP2 NOTDONE PARKED.
