# PS_REVIEW — pattern-seeker within the IRH run-47 first-principles close review

- **Role:** pattern-seeker within the FP close review, run through the main chat
  (Brandon 2026-12-11 16:05 CST), depth-1 from main.
- **Inputs read:** `multi-agent-first-principles/SKILL.md`;
  `ADOPTED_2026-12-11.md`; run-47 `adj/ADJUDICATION.md`,
  `adj/DISPOSITIONS.md`, `adj/VERIFIER_REPORT.md`, `coord/STATE.md`,
  `coord/PROPOSITIONS.md`, `coord/FORK_BRIEF.md`, `w-fp2/STATUS.md`,
  `w-fp2/DEVIATIONS.md`; run-46 `coord/FP_REVIEW.md`.
- **Adjudicated results taken as given, none changed here:** FP2 NOTDONE
  PARKED (certificate stall, second same-signature failure); P4
  $A_2\oplus A_2$ RUNNER-UP (C/F3/I1); cheap checks decided, triad-load law
  killed; G-D3 OPEN; recount 90/45 unchanged for 34 straight runs; fork
  brief done, decisions Brandon's.
- **Grades:** every proposition **D/I1**; the quick-check arithmetic below is
  single-tool, same hand, **C/I1** at most. This file is one hand — I spawned
  no subagent for it — so nothing here is independent evidence. The review's
  independence, if any, comes from the main agent's several agents.
- **IDs:** `PS-R47-FP*`, deliberately distinct from the run's own
  `PS-R47-1…7`, which are already dispositioned and are not re-filed here.
  Where a proposition extends a dispositioned one, it says so.
- **Metric:** substance-changed, not kill rate. Each proposition states
  plainly what it would change if true.

## Quick-check arithmetic (single tool, C/I1)

Python 3, record numbers only, exit 0:

- Single-o hole eig0 $=0.00216371233\ldots$; spread across the four sectors
  $1.80\times10^{-12}$ (relative $8.3\times10^{-10}$).
- eig0$/\tau = 11.44$ with $\tau=1.8921\times10^{-4}$;
  residual $2.12\times10^{-5}$ is $0.112\,\tau$, $0.0098\times$ eig0, and
  $2.12\times$ the frozen $10^{-5}$ bar.
- $\Delta F_{site}-\Delta F_{hole}=0.4674$ same box ($0.53\%$ of
  $\Delta F_{site}$).
- FP2 counted CPU $4142.45/14400$ s $=28.8\%$ of cap; the bit-identical
  retry was $517.39$ s, $12.5\%$ of all counted CPU.
- Measured/priced cost: e4 pair $3622/1445=2.51\times$; chunk-1 search
  $2499.57/930=2.69\times$.

---

## PS-R47-FP1 — The recurring bottleneck is the certificate gate, not the saddle (programme-level)

- **Class:** H. **Target:** G-D3a / FP2 reopen condition; run-48 agenda.
- **Statement:** Across runs 45–47 the off-op saddle question has never
  failed on existence evidence; it has failed, three times, on one
  instrument: resolving the smallest *positive* pinning eigenvalue of the
  single-o sectors to an absolute residual bar. The hidden axiom is that
  certification requires an absolute solver tolerance ($10^{-5}$) that is
  unrelated to the spectral separation the certificate is actually deciding.
  At the hole, eig0 sits $11.44\,\tau$ above zero with residual
  $0.112\,\tau$ — the sign is separated by two orders of magnitude more
  than the residual, yet the certificate fails because the residual is
  $2.12\times$ an absolute bar. The same stall signature occurred at the
  site centring in run 46 (index $1+4$) and at the hole in run 47
  (descriptive index 1): opposite pinning signs, same solver failure. That
  invariance across centrings is the signature of a method property, not a
  physics property.
- **Evidence:** adjudication FP2 section (total_negative 1, complete_all
  True, converged_all False, both attempts); verifier §1 (per-sector
  eig0/residual, identical attempts); DEVIATIONS D-FP2-3 (same signature as
  run-46 e4 site cert); run-46 FP review §2.1 (oeee mode is the relative
  carrier–envelope translation, box-insensitive). Arithmetic above.
- **Kill test:** a certificate variant frozen *before* running — deflation
  or projection of the known relative-translation mode, shift-invert, or a
  relative-residual bar stated as a fraction of $\min(|\mathrm{eig0}|,\tau)$
  with the error bound derived, not asserted — either (a) converges the
  single-o mode inside 400 iterations, supporting the proposition, or
  (b) reveals the sign is *not* in fact separated (eig0 moves across zero
  or by $\gg$ residual under the better method), killing it. A cheaper
  partial kill: exhibit any centring/seed where the *same* solver and bar
  converge the single-o mode easily; then the stall is not a method
  invariant. Time-box: the FP2 reopen lane's freeze in run 48; this
  proposition blocks any re-freeze of FP2 chunks that changes only maxiter.
- **What it would change if true:** the FP2 reopen condition stops being
  "a method that converges" in the abstract and becomes a named instrument
  problem with a derived error bound; G-D3a's critical path is solver
  analysis (desk + one certificate), not more searches. It also retroactively
  reframes runs 45–46: their NOTDONEs were instrument outcomes, and no
  "route dead" reading of any of them was ever licensed.

## PS-R47-FP2 — The recount is an AND-gate quantizer; 34 flat runs do not measure substance (programme-level)

- **Class:** H. **Target:** programme measurement; methodologist's run-48
  component priority.
- **Statement:** The recount (90/45, unchanged 34 straight runs) moves only
  when a whole gap closes, and the open gaps are conjunctions of
  subconditions, several fork-blocked. A run can therefore close a
  competitor set, kill a mechanism law, narrow a gap's scope, and deliver
  the decision brief that unblocks the forks — run 47 did all four — while
  the headline number is exactly flat. The hidden axiom is that the recount
  is the programme's progress meter. It is a quantizer with one bit per
  gap, and at the current gap granularity its expected movement per run is
  near zero even when the work is decisive. Judging runs by it systematically
  misprices exactly the lanes (falsifier-first, competitor closure,
  decision briefs) the overhaul was adopted to favour.
- **Evidence:** adjudication lane table (P4 competitor set complete; K-O1
  triad-load law killed; G-E5 OPEN-narrowed, C169; fork brief DONE) against
  recount leaving unchanged; fork brief §0 (T2–T5 conditionally blocked on
  forks, so no T1-internal lane can move those gaps at any quality).
- **Kill test:** desk audit, no compute: map every lane of runs 41–47 to the
  gap subconditions it changed (closed, narrowed, killed, priced). If most
  lanes changed no subcondition on any gap's critical path, flat recount
  *does* reflect stagnation and this proposition is killed. If a substantial
  fraction changed subconditions while the recount never moved, it stands.
  Time-box: before the run-48 agenda freeze; the audit is the methodologist's
  measurement input, not a lane.
- **What it would change if true:** run scoring and the close report carry a
  subcondition/critical-path delta alongside the recount, and "34 flat runs"
  stops being usable as evidence about pace in either direction. Lane
  priority $P$ gets an auditable denominator: subconditions on a critical
  path, not gaps.

## PS-R47-FP3 — The certificate solves one symmetry multiplet as four independent problems

- **Class:** M. **Target:** FP2 certificate method (run-48 reopen).
- **Statement:** The four single-o sectors are one $B_4$ vector-representation
  multiplet. Their eig0 values agree to $1.8\times10^{-12}$ absolute
  (relative $8.3\times10^{-10}$) while each carries residual
  $2.1\times10^{-5}$ — the eigenvalue is symmetry-exact to nine digits
  beyond the solver's own residual. The certificate nevertheless runs four
  independent LOBPCG solves, each of which must separately beat the bar, and
  all four stall jointly. The hidden axiom is that subsectors are
  independent convergence problems. A symmetry-reduced certificate — solve
  one sector, transport by the group action, and bound the residual of the
  transported vectors — is the same mathematics at a quarter of the solves,
  and a symmetry-projected residual may already be below the bar on the
  saved attempt-1 vectors.
- **Evidence:** verifier §1 per-sector numbers; arithmetic above; run-46 FP
  review (the 4 is the $B_4$ vector representation); PS-R47-2's $3\oplus1$
  restriction argument (dispositioned PARK, untested — this proposition is
  about the solver, not the census).
- **Kill test:** desk/quick check on saved vectors, no heavy window: compute
  the symmetry-projected residual of the four attempt-1 eigenvectors under
  the $B_4$ action. If the projected residual is still $\gg10^{-5}$ and no
  transport bound closes the gap, the cheap version is killed (the
  quarter-cost version survives as a pricing claim only). If it is below
  bar, the run-48 certificate freeze must use it or say why not.
- **What it would change if true:** certificate cost and failure surface both
  drop by the multiplet size; more importantly the convergence criterion
  becomes a statement about one mode with a symmetry error bound, which is
  the object the physics actually contains.

## PS-R47-FP4 — Serial chunk order made independent falsifiers hostages to the hole certificate

- **Class:** M. **Target:** run-48 lane design (FP2 reopen, FP3, bond).
- **Statement:** FP2's chunks were ordered hole → bond → e2, so the bond
  certificate — the free falsifier of the pinning census (PS-R47-2: bond
  index 4, oeee split $3\oplus1$) — and the rung lane FP3 both gated on the
  hole certificate converging. Logically they are independent: the bond
  index decides the census whether or not the hole certifies, and FP3's
  trigger was defined on PHASE bands the hole lane never reached. The hidden
  axiom is that chunk order follows logical dependency; here it followed
  expected-saddle order, creating a single point of failure at the one
  instrument already known to stall (run-46 signature, known before freeze).
  The run therefore bought no census falsification at all, although the
  cheapest decisive test in the lane was priced inside it.
- **Evidence:** STATUS chunk table and window notes (chunks 3–4 never
  started); adjudication (FP3 NOT TRIGGERED because FP2 NOTDONE; PS-R47-2
  PARK because its free test never ran); DEVIATIONS D-FP2-3 (stall signature
  known from run 46).
- **Kill test:** desk dependency audit at run-48 freeze: for each proposed
  chunk sequence, name what each chunk's *interpretation* needs from earlier
  chunks. If the bond certificate's reading genuinely requires the hole
  certificate (not merely the hole search), this proposition is killed for
  that pair. Otherwise run-48 freezes order chunks by information per CPU
  with independent falsifiers first or in parallel windows.
- **What it would change if true:** a NOTDONE on the lead instrument no
  longer voids the whole lane's information; the census gets its falsifier
  in run 48 regardless of the hole certificate's fate.

## PS-R47-FP5 — A frozen retry with a fixed seed is a known-null experiment (programme-level)

- **Class:** M. **Target:** freeze template / EXP design, all programmes.
- **Statement:** Chunk 2b was predicted, in writing before it ran, to
  reproduce the stall bit-identically (fixed seed 4605, threads and coretype
  pinned), and it did — consuming 517 s, $12.5\%$ of the lane's counted CPU
  and most of a heavy window's useful start. It ran because the frozen rule
  mandated one bounded retry. The hidden axiom is that a retry is an
  independent attempt. Under determinism it is the same attempt, and
  preregistration — whose purpose is to stop goalposts moving after results
  — here mandated spending a window to re-derive a known result. The
  protection and the waste come from the same clause.
- **Evidence:** DEVIATIONS D-FP2-3 determinism caveat (recorded before the
  run); STATUS window note 02:10Z (bit-identical, as predicted);
  adjudication loop-detector section (failure-signature repeat fired and was
  acted on — after the retry, not instead of it).
- **Kill test:** record audit: find frozen retries in runs/waves to date
  whose inputs, seed and environment were identical and whose outcome
  *changed*. If such cases are common, determinism cannot be assumed and the
  proposition is killed. If the record shows identical retries are reliably
  identical, every future EXP freeze carries a determinism audit: a retry
  clause must name what varies (seed, preconditioner, tolerance, method) or
  the first failure is terminal for that method.
- **What it would change if true:** stop rule 2 fires one window earlier;
  heavy windows stop being spent on replays; "second same-signature failure"
  becomes a property checked at freeze time, not discovered at close.

## PS-R47-FP6 — $A_2\oplus A_2$ as kinetic intermediate is an $\eta$-dependent question, sharpest at the wedge edge

- **Class:** M. **Target:** PS-R47-6's run-48 candidate lane (extends it;
  does not re-file it).
- **Statement:** PS-R47-6 registered two-step nucleation via
  $A_2\oplus A_2$ as the unregistered alternative. Run 47's P4 numbers add
  structure it did not use: the static gap $f_{A_2\oplus A_2}-f_{D_4}$ is
  smallest ($+0.000290$) at $|\eta|=0.69$, essentially at the upper wedge
  edge $\sqrt{141/295}=0.6914$, and $A_2\oplus A_2$ already beats fcc12 on
  $|\eta|\in[0.584,0.676]$. The competitor is therefore not uniformly
  runner-up; it is nearly degenerate with $D_4$ exactly where $D_4$'s own
  selection margin vanishes. If a droplet barrier ordering ever reverses,
  the edge is where it reverses first — and a barrier test at mid-wedge
  $\eta$ could return "direct route wins" while the physical route at the
  operating edge is two-step. The hidden axiom in the candidate lane as
  priced ("one-mode barrier at e4") is that one $\eta$ represents the wedge.
- **Evidence:** adjudication lane 1 / verifier §2 (min interior gap
  $+0.00028979$ at $|\eta|=0.69$, never below $D_4$; below fcc12 on the
  47-point run); DISPOSITIONS PS-R47-6 REGISTER as run-48 candidate
  ($\le1$ CPU-h at e4).
- **Kill test:** the PS-R47-6 barrier lane run at two $\eta$ values — the
  priced e4 point and one near $|\eta|=0.69$ — with the comparison frozen in
  advance. If the barrier gap tracks the static gap monotonically and stays
  decisively positive at the edge, the $\eta$-dependence claim is killed and
  one point suffices thereafter. If it collapses or reverses at the edge,
  two-step nucleation becomes the lead G-D3 attack near the edge regardless
  of the hole certificate.
- **What it would change if true:** G-D3 splits by $\eta$ regime; "the"
  nucleation route stops being a single question, and T1's selection claim
  near the upper edge needs the two-step rate, not the direct one.

## PS-R47-FP7 — Fork decisions are treated as blockers while decision-unblocking desk tests go unrun (programme-level)

- **Class:** M. **Target:** run-48 agenda; fork brief follow-through.
- **Statement:** The fork brief names two cheapest decisive steps that need
  no decision from Brandon and no heavy window — K-B4a (prove the gauge
  no-go or find the Noether identity; either outcome changes the plan) and a
  reading-(C) construction feasibility sketch against H1–H6 — and neither
  was a run-47 lane, nor is either in the named run-48 candidate list, which
  is again all T1-internal (PS-R47-1 test, PS-R47-6 barrier, FP2 reopen,
  FP3). The pattern across runs is that work whose value is *changing a
  decision* scores below work whose value is *closing a subcondition*,
  because the priority score prices gap movement and a fork has no gap. The
  hidden axiom is that undecided forks are external blockers to wait on;
  in fact their value-of-information is computable and, on the brief's own
  pricing, the highest per CPU-hour in the programme.
- **Evidence:** FORK_BRIEF §5 (cheapest next steps, desk, either outcome
  decides something) and §0 (T2–T5 conditionally blocked on forks);
  adjudication close pipeline (run-48 candidates named, all T1-internal);
  STATE 02:14Z (same list).
- **Kill test:** desk decision audit before run-48 freeze: for each fork
  option, state whether K-B4a's two outcomes or the (C)-sketch's two
  outcomes would change the option ranking. If neither test changes any
  ranking, their value-of-information is zero and this proposition is
  killed. If either changes a ranking, it enters run 48 as a desk lane in
  parallel with the heavy lanes, scored on decision value.
- **What it would change if true:** the programme stops waiting on Brandon
  for questions it can sharpen itself; the fork brief becomes a lane
  generator, not a close-report attachment; T2–T5 feasibility stops being
  purely conditional.

## PS-R47-FP8 — Heartbeat age is not liveness; one run produced both error directions

- **Class:** M. **Target:** watchdog design (methodologist / ops owner).
- **Statement:** Run 47 alone exhibited both watchdog failure directions:
  a false IRRELEVANT (proposition IDs read as lanes, 21:54Z) and a false
  healthy (coordinator dead by cron timeout, heartbeat 57 min old against a
  2 h threshold, 22:55Z), across four coordinator sessions and two
  re-dispatches. The hidden axiom is that heartbeat timestamp age is a
  liveness signal whose threshold can be tuned. The two errors are not on
  one axis: one is a parsing failure, the other is that a dead coordinator
  and a quiet live one produce identical heartbeat records. No threshold
  separates them; the signal itself is insufficient.
- **Evidence:** STATE 21:58Z (false-positive assessment), 22:59Z (cron-timeout
  death), 23:26Z and 01:30Z (session ends, re-dispatches); adjudication
  loop-detector section (heartbeat age alone does not prove liveness,
  logged to the shared board).
- **Kill test:** replay audit: score watchdog verdicts against ground-truth
  coordinator liveness across runs 46–47 and waves 56–57 from the records.
  If some heartbeat-age threshold separates live from dead in that replay,
  this proposition is killed and tuning suffices. If not, liveness must come
  from session/process registry plus artefact delta, with heartbeat age
  demoted to a hint.
- **What it would change if true:** coordinator death stops costing heavy
  windows (FP2's 22:00Z window was partly spent on re-dispatch), and the
  watchdog's re-dispatch rule gains a ground-truth input instead of a proxy.

---

## Tally

8 propositions: **H 2** (FP1, FP2 — both programme-level), **M 6**
(FP3–FP8; FP5 and FP7 also programme-level). No verdict, grade, or recount
is changed by anything above. The two H propositions are the ones I would
have the killer attack first: FP1 because it re-aims the G-D3a critical
path at an instrument, FP2 because it re-aims how the programme measures
itself. If both survive, run 48 looks different from run 47 in kind, not
just in lanes: a certificate-method lane and a decision-value desk lane
lead, and the close report measures subconditions moved, not only gaps
closed.
