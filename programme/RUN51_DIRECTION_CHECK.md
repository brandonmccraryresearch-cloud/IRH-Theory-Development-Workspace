# Direction check — run-51 methodologist edits (METH-R51)

Filed 2026-12-17 by a distinct grader-adjudicator (separated hands:
this hand made none of the edits), per `METHODOLOGIST_R51.md` §8
(sha256 `8af220e3702edd5e656b731092cc06b9a94ed844c05d9b04cdd4cd30c032abde`,
matching the tasked `8af220e3…`) and the `METHODOLOGIST_W65.md` §8
precedent. Same-model I1. This check grades no lane, closes nothing,
and edits no method file. **Overall: PASS** — every item below passes;
no discrepancy found. Recount $90/45/27/14/4$ and gate budget $6/10$
stand as filed; no loosening, no new gate slot.

## 1. Hashes and append-only prefixes — PASS

Recomputed independently (byte-prefix sha256 at the stated original
size vs the filed before-hash; full-file sha256 vs the filed
after-hash). All six edited files are exact appends:

| File | Orig. bytes | Appended | Before = prefix | After matches |
|---|---:|---:|---|---|
| `research/ontology-restructure-2026-12-10/PRIORITY_SCORE.md` | 78087 | 8058 | PASS (`fcb1b2fe…`) | PASS (`c3a04af1…`) |
| `custom-skills/dragon_swarm/SKILL.md` | 52841 | 3417 | PASS (`897cbd90…`) | PASS (`15f2cfde…`) |
| `research/vertex-ai-run/agy-config/dragon-research-discipline/rules/AGENTS.md` | 57026 | 1893 | PASS (`7fa05c18…`) | PASS (`c0a27cb0…`) |
| `research/vertex-ai-run/agy-config/LOCAL_COMPUTE_RULES.md` | 16094 | 1238 | PASS (`283ced87…`) | PASS (`0da99ee1…`) |
| `research/vertex-ai-run/agy-config/lessons/SHARED_BOARD.md` | 96597 | 3655 | PASS (`e11eddef…`) | PASS (`c90aaa89…`) |
| `tooling/verifier-toolkit/README.md` | 3759 | 1197 | PASS (`b6474ff5…`) | PASS (`166a80dc…`) |

New files: `tooling/verifier-toolkit/qualifier_audit.py` sha256
`cc70c322456cd1ab547f64a659105924f16d42cada47d32d8b5bf036e3e54c0c`
(5236 bytes) — PASS; `swarm/run51/coord/meth51_priority.py` sha256
`c0826aa02badfeb6dafd9602bc193d8e691037f1ff804ca073dd30ec56b70d2b`
— PASS; its `.log` sha256
`7e1b468d0aa39dc86c70b92d607f686382f9a786c2e6151dae1d6ac310b02a40`,
matching the filed `7e1b468d…b02a40` — PASS.

## 2. Tool re-runs — PASS

Light only, `ulimit -v 4194304`, threads pinned to 1, no heavy lock:

- `qualifier_audit.py --self-test`: **9/9, exit 0** — PASS (all nine
  lines PASS, including the bare-MET, B-11, unscoped-prefactor and
  independence plants).
- `qualifier_audit.py swarm/run51/coord/STATE.md`: **exactly one
  flag, exit 1** — the Q2 H-discharge flag on the B-11 lead-decision
  sentence ("resolves PS-R51-4 …"), as claimed; STATE.md itself was
  not edited and the parenthetical still stands in it — PASS.
- Planted bare-MET sentence (`L51-99 is MET at C/I1.` in a scratch
  file): flagged Q1, exit 1 — PASS.
- `meth51_priority.py`: **exit 0**, output identical to the filed
  `.log` (52-C $2.700$ > 52-B $2.240$ > 52-A $1.350$ > 52-D $1.200$ >
  52-E $0.385$ > 52-F $0.210$ > 52-G $0.160$; planted $p_v>1$
  rejected) — PASS. Ordinal use only; cardinal $P$ not licensed, as
  filed.

## 3. Direction of METH-R51-1..5 — PASS (all tighten, as claimed)

Read from the appended text itself (rev 25 items 1–5, dragon_swarm
note, rules §13.22, LOCAL_COMPUTE_RULES addendum, board lessons),
not from the report's summary:

- **METH-R51-1 — TIGHTEN (checks 1–2).** Iteration/residual decisive
  caps, measured cpu/it range in pricing, checkpoint-resume frozen in
  advance, terminal-step attractor named with Newton collapse capped
  to scope, substituted-design kill scope stated with the frozen
  method unrun by name, dispatch receipt. The one reclassification
  (missed window = dispatch defect, never lane NOTDONE) records the
  defect and bars reconstructed readings; it relaxes no verdict
  standard. FP51-P1/P2 H-gates block MET (P2) / MET-KILL (P1)
  wording, explicitly not NOTDONE.
- **METH-R51-2 — TIGHTEN (checks 1–2).** Namespace map before joint
  quotation, built-in register with can-fail witness at the decisive
  point or wording capped, definition-change old/new + inheriting
  numbers. Every requirement carries a finite alternative (map *or*
  recorded absence; witness *or* capped wording; strained point *or*
  class-qualified wording), so none is an open-ended block.
- **METH-R51-3 — TIGHTEN (checks 4/6 reporting + tooling).**
  Qualifier+grade in the same sentence/cell including headlines,
  qualified-vs-unqualified MET ledger, audit tool at the next
  agenda/manuscript freeze, only adjudication/disposition discharges
  an H. Flags are review items dispositioned in writing, not
  auto-violations.
- **METH-R51-4 — TIGHTEN (scoring).** Decisive-if-run classification,
  heavy-as-decisive must name its decisive quantity or score as
  measurement/pricing, statement lanes outrank consuming compute,
  M51-10 calibration adopted prospectively (low band $\sim0.30$,
  sub-leg scoring, realised band/decisive/age coded, cardinal $P$
  not licensed, $0.01$ provisional, no retro re-scoring). No $P$
  formula change. Residual note, not a failure: rev 25 item 4 alone
  does not state the statement-lane time-box; the run-52 agenda in
  the report §7 supplies it (unstatable in time-box → ABSTAIN, no
  heavy spend) and the freeze should carry it explicitly.
- **METH-R51-5 — TIGHTEN (checks 1–2).** Both-fallbacks conjunction
  cell stated with any exclusion argument; same-family typing
  certificate per object or the statistic is void by construction
  with spend re-scoped to typing/constructor — again a stated
  alternative path, not a dead end.

Board append: neutral record (five lessons + processing) with
tightening pointers, as claimed. README append: neutral, as claimed.
No item loosens any existing check; the declined-loosening reasoning
in report §5 is consistent with the appended text.

**Indefinite-block test (§8 item 3) — PASS.** METH-R51-1's
checkpoint-resume precondition cannot block a freeze indefinitely:
a lane priced past one window is *queued, not frozen to fail on
cap* — queueing is the named non-silent default, other lanes freeze
around it, and the H-gate bites only on MET wording for a lane
frozen cpu-s-capped without resume. METH-R51-3's audit flags cannot
block indefinitely: each flag is discharged by a written disposition
at the freeze that runs the tool; flags are explicitly not
auto-violations, so the exit is always available to the freezing
hand. Same structure in METH-R51-2/5 (recorded absence / capped
wording / re-scoped spend).

## 4. Boundaries — PASS

No carve-out touched (nothing on money/billing, sending as Brandon,
credentials, deletions, merges); no record touched (verdicts, bands,
grades, recount $90/45/27/14/4$, frozen EXPs/papers/repos restated
unchanged; STATE.md unedited, B-11 parenthetical intact and barred
from quotation); no grade definition touched (grade/I-level travel
is a reporting rule; cardinal-$P$ restriction is scoring, not an
HLRE grade change); no identity/safety rule touched. Append-only
prefixes (§1 above) mechanically confirm nothing pre-existing was
rewritten in any edited file.

## 5. Gate budget and sunset — PASS

Budget $6/10$, 4 free, as filed: checks 1–4 plus 5 (FP review) and
6 (pattern-seeker) counted separately and exempt from demotion;
H-gates sit inside checks 1/5/6; METH-R51-1..5 each sit inside an
existing check or scoring, so no new slot is spent and one-in-one-out
is not triggered. Sunset ruling sound: checks 1, 2, 4 ran with
applicable objects and caught (clocks reset — check 4's operation
repairs the R50-B3 defect); check 3 had no applicable object (no
conditional Lean theorem considered for 4K), so its clock does not
advance under the 2026-12-16 never-run exemption and the METH-R48
clarification; checks 5–6 delivered with catches and are exempt
regardless. No sunset due, none taken. (Catch evidence is as cited
in the adjudication/FP record, spot-confirmed present:
`adj/ADJUDICATION51.md`, `coord/fp/FP_REVIEW.md` + STREAM1–4;
re-auditing lane verdicts is outside this direction check.)

## Discrepancies

None. Every filed hash, size, exit code, flag count, direction
claim, boundary claim and the $6/10$ count reproduced exactly.
The single residual is the METH-R51-4 time-box note in §3 above —
a freeze-carry reminder, not a defect in the edits.

*For the close report:* direction check PASS on all items;
METH-R51-1..5 confirmed tightenings inside existing checks, no new
gate slot, no loosening, gate $6/10$, no sunset; qualifier tool
9/9 exit 0, flags exactly the B-11 sentence in STATE.md (exit 1)
and a planted bare MET; priority arithmetic exit 0, log-identical.
