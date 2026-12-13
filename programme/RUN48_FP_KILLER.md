# KILL_REPORT — IRH run 48 first-principles close review (killer round)

Grade **I1** throughout. Method: four checker children spawned from the
killer (depth-1 from main), one per round-1 file, doing record search
(`grep` over `~/workspace/swarm/run47/` + `run48/`, excluding
`coord/fp/`) plus cheapest quick checks (Python 3, threads pinned 1,
exit 0 where cited; no heavy lock, no Lean). Killer re-ran
load-bearing arithmetic (Euler sum of the $T^4$ Morse census $=0$;
$\Theta/\lambda_p = 115.5$; exit 0) and verified the census line in
`run47/exp/EXP-4703.md:30`.

**No planted control was in the round-1 outputs, so these verdicts are
not plant-validated.** SURVIVE means "not killed by record or quick
check", nothing more; many survivors' full kill tests remain NOT-RUN
and are the run-49 work. **No verdict, grade or recount changed:**
recount **90/45/27/14/4**; G-D3a SATISFIES-SCOPED C/I1 at the e4 hole
under margin-10 + probabilistic threshold-count; G-D3 OPEN; FP2
NOTDONE PARKED; the hole point is never quoted as a certified saddle
without that scope.

## Counts — 40 items: SURVIVE 24 · KILL 16 · NOT-RUN 0

| File | Items | SURVIVE | KILL |
|---|---|---|---|
| ASSUMPTIONS (H1–H3, §6.1–6.6) | 9 | 6 | 3 |
| CANDIDATES_A (A48-01…10) | 10 | 6 | 4 |
| CANDIDATES_B (B-01…12) | 12 | 5 | 7 |
| PS_REVIEW (PS-R48-FP1…9) | 9 | 7 | 2 |

Most survivals are narrowed/scoped as noted. No H proposition blocks
any run-48 MET already awarded; FP1/FP3/FP4/FP5 survive as time-boxed
gates on named future freezes (below).

## Three sharpest survivals

1. **Competitor identity — one merged lane (H3 + A48-04 narrowed +
   B-05 + PS-R48-FP3 H).** The quoted $A_2\oplus A_2$ gap is for a
   tier-constrained object; unconstrained it collapsed to a rotated
   $D_4$ star at $|\eta|=0.660$ (ADJUDICATION L48-04), and whether the
   constrained minimiser is a phase, a full-space saddle, or not even
   stationary transversely is unexamined. Deciding test is cheap and
   ordered: transverse **gradient** first (B-05 narrowing — nonzero
   gradient means neither minimum nor saddle), Hessian index only if
   stationary; plus the un-run centre point $|\eta|=0.62926$ (A48-04 —
   do not re-buy the 0.660 answer). A48-04's ghost-phase re-posing of
   wetting is the part the duplicates do not carry. **Gate (FP3):**
   no wetting-v2 freeze/MET and no P4 scope wording until identity is
   typed.
2. **Certificate-standard inheritance (H1 narrowed + §6.1), sharpened
   by B-01's kill.** Every component of H1 is already in the record;
   what survives is the licensing gap: no forward-looking inheritance
   criterion exists, yet ADJUDICATION §6 already inherits the standard
   wholesale for bond $Q_{ii}$. B-01's own kill line fires
   ($P(\hat c<0.35\mid\text{missed mode})\approx0.104$ at $s=32$,
   $\varepsilon\gtrsim10^{-2}$ in the dangerous band; model also omits
   stage-1 Lanczos), so the probabilistic count cannot currently be
   bounded into respectability — the inheritance criterion (§6.1,
   numerical, frozen before run-49 use) is the honest instrument.
   A48-06 (margin tiers) survives narrowed as the alternative form;
   B-03 (perturbation budget) is killed as duplicate + recalibration.
   Compiler/methodologist must pick **one** form, not adopt both.
3. **Extraction identifiability gate (A48-10 + B-09 merged + §6.6).**
   Extraction failure is the repeated lane-killer (L48-03 NOTDONE,
   L48-06 ABSTAIN, MPFC scope, L48-09 gap; ADJUDICATION §3.14) and no
   constructor/witness requirement exists in the record. B-09's
   executable object constructor is the stronger form; retrospective
   flag-03/06 test is concrete and desk-cheap; sits inside gate 1, so
   the gate budget stays 6/10. Near-verbatim duplicates — run one.

Runners-up: **PS-R48-FP1** composition debt (scoped satisfactions do
not yet compose into G-D3; gate on run-49 agenda construction);
**A48-03** $d=4$ marginal-dimension exponent-0 freeze for G-D3b
(verify $\sigma$/$\Delta f$ scalings and box dependence first);
**A48-01** Langer prefactor budget, narrowed to index-1 candidates
only (site is index 5, not a rate term; pinning scale
$\Theta\ln\sqrt3 = 0.137 \gg 0.02$ kill line); **PS-R48-FP4/FP5**
gates (dividing-surface lever $\delta z\approx0.086$ reaches the
$\sigma$ threshold — any $\sigma$ lane must answer coexistence in
the freeze; thermally soft hole $\Theta/\lambda_p=115.5$ — no G-D3b
freeze posing the law as $\Delta F_{hole}(\varepsilon_r)$ alone);
**A48-07 + PS-R48-FP7** renormalised-$\eta$ prescription before any
fluctuation compute; **§6.5** scope-carrying mechanical audit;
**B-07** wetting-v2 unit-class pricing (sequential elimination only
with a coarse→fine bias bound); **B-08** $\sigma_\infty$ desk gate
(park with reopen condition, not "permanent"; must address
dividing-surface dependence); **B-10** pin-fingerprint tooling
(replay kill test; partial fingerprints may kill the automation,
manual re-pins stand); **PS-R48-FP8/FP9** sign-bias and
precision/provenance audits (D/I1 coding, selected-sample caveats).

## Agenda-changing kills

- **A48-02 + PS-R48-FP6 (Morse census): already in record, kill
  condition met.** Leading-harmonic census $1/12/32/24/3$ on $T^4$
  (EXP-4703:30) already saturates the Morse inequalities; index-1/2
  centrings are predicted, not missing. The live falsifier remains
  the bond count (ADJUDICATION §6 rank 1), not a new census lane.
- **B-01 (failure-probability bound): kill line fires** (above). A
  successor must model stage-1 Lanczos + quadrature jointly.
- **A48-05 + B-02 (deterministic completeness pricing): duplicate /
  circular.** Rigorous upgrade already named (count uncounted reps +
  controlled-inner-solve inertia, ADJUDICATION §2.2(6), priced
  contingency $\approx1649$ s); spectral-flow route needs the
  infeasible deterministic count at every sample. Retain B-02's
  shell–Schur dead-route arithmetic as input, not a lane. §6.2
  killed on the same ground; its miss-probability fragment folds
  into §6.1.
- **A48-08 (fit finite-size law): vacuous.** REPORT_4806 already
  extrapolated unstably; three distorted points give
  $\xi\approx270\pi$, $\Delta F_\infty\approx-4\times10^4$. B-08's
  desk gate is the surviving opposite prescription — compiler picks
  B-08, not the fit.
- **B-04 / B-12 / §6.3 / §6.4: duplicates of ADJUDICATION §6 ranks
  1–3 and PS-R48-3/7.** Bond count, off-centring seed, cross term
  are already ranked/dispositioned; fold B-04's price assembly
  ($\approx4768$ s, verified) and B-12's warm-start/drop order into
  those freezes. B-04 also omits the parked bond signature's reopen
  condition (waive/repair method-(i) acceptance) — any bond freeze
  must state it.
- **B-06 (Bloch log-det compute): duplicate core, unpriced design
  point** ($\approx8.3\times10^{10}$ $m^3$ scaling vs 2 CPU-h cap).
  A48-07's desk prescription comes first regardless.
- **A48-09 (defect-charge audit): already K-B4c** in FORK_BRIEF,
  answer largely stated (abelian dislocations, finite holonomy).
  Revival must be frozen as K-B4c naming what it adds.
- **B-11 (K-B4a machine certificate): already done / mis-aimed.**
  P3 source already opened and closed; second engine already exists;
  syzygy export does not certify the main step.
- **PS-R48-FP2 (discrete closes, continuum doesn't): killed as
  stated** — bond index completion failed on methods disagreement,
  not capacity, meeting its own kill condition. Weaker association
  claim needs pre-registered coding to be testable.
- **B-03**: see survival 2 (duplicate + recalibration).

## Duplicate slots for the compiler (lane only one per slot)

- Certificate standard: H1/§6.1 vs A48-06 (pick one form); B-01/B-02/
  B-03/§6.2 dead, fragments folded in.
- Competitor identity: H3 + A48-04 + B-05 + PS-FP3 (one lane; ghost
  re-posing from A48-04).
- Rate governance: H2 + A48-01 + PS-FP5 (distinct mechanisms —
  prefactor vs thermal smearing; do not merge silently); bond/
  off-centring already §6 ranks 1–2.
- Fluctuation: A48-07 + PS-FP7 (desk prescription) before any compute;
  B-06 dead as designed.
- Interface/wetting $\sigma$: B-07 (pricing, narrowed) + B-08 (desk
  gate) + PS-FP4 (coexistence gate); A48-08 dead.
- Extraction gate: A48-10 + B-09 + §6.6 (one, B-09 form).
- Method/provenance: §6.5 scope audit, B-10 pin tooling, PS-FP1
  composition audit, PS-FP8/FP9 — desk items, no gate slot consumed
  beyond existing checks.
- G-D3b: A48-03 exponent-0 freeze, gated by PS-FP5 and H2 sequencing
  (governance tests §6 ranks 1–2 first).

## Per-item verdicts

### ASSUMPTIONS — 6 SURVIVE / 3 KILL
- **H1 SURVIVE (narrowed):** components in record; licensing/
  inheritance gap is new and already being spent (§6 bond inheritance).
- **H2 SURVIVE (narrowed):** droplet-scope warning dispositioned
  (run-47 H1 killed as hidden; PS-R48-7 registered); run-48 sequencing
  claim survives — three object routes, zero decided tests, G-D3b now
  unblocked on $\Delta F_{hole}$.
- **H3 SURVIVE:** collapse at 0.660 is new evidence no disposition
  absorbs; three-caveats-one-question synthesis not in record.
- **§6.1 SURVIVE** (inheritance criterion; only the negative ban exists).
- **§6.2 KILL** (upgrade already named + priced; fragment → §6.1).
- **§6.3 KILL** (ADJUDICATION §6 ranks 1–2 verbatim; sequencing note
  for methodologist only).
- **§6.4 KILL** (REPORT_4804's own sharpest question + PS-R48-3).
- **§6.5 SURVIVE** (no scope-carrying audit in record; ≥4 verbal scope
  obligations created this run).
- **§6.6 SURVIVE** (no identifiability gate / $p_v$ split in record).

### CANDIDATES_A — 6 SURVIVE / 4 KILL
- **A48-01 SURVIVE (narrowed):** no prefactor treatment in record;
  freeze over index-1 candidates, site as spectral scale only.
- **A48-02 KILL:** census in record, inequalities saturated.
- **A48-03 SURVIVE:** exponent-0 prediction absent from record;
  verify scalings/box first.
- **A48-04 SURVIVE (narrowed):** 0.660 half answered; centre point +
  ghost re-posing survive.
- **A48-05 KILL:** already priced; route (iii) circular.
- **A48-06 SURVIVE (narrowed):** retrospective test is consistency,
  not validation; convention frozen before next point.
- **A48-07 SURVIVE:** counterterm decomposition new, decidable desk
  test before compute.
- **A48-08 KILL:** already attempted; three-point fit unidentifiable.
- **A48-09 KILL:** K-B4c already framed, answer largely stated.
- **A48-10 SURVIVE:** witness gate new; merge with B-09.

### CANDIDATES_B — 5 SURVIVE / 7 KILL
- **B-01 KILL:** own kill line fires ($\varepsilon\approx0.104$);
  stage-1 omission.
- **B-02 KILL:** duplicate; dead-route arithmetic retained as input.
- **B-03 KILL:** duplicate + recalibrated constant, safety term
  unspecified.
- **B-04 KILL:** §6 rank 1 duplicate, reopen condition omitted; price
  retained.
- **B-05 SURVIVE (narrowed):** gradient before index.
- **B-06 KILL:** §6 rank 5 duplicate core, design point unpriced.
- **B-07 SURVIVE (narrowed):** unit-class pricing new; elimination
  needs bias bound.
- **B-08 SURVIVE (desk-only, narrowed):** series cannot decide
  $\sigma_\infty$; park-with-reopen, answer dividing surface.
- **B-09 SURVIVE:** constructor requirement new, inside gate 1.
- **B-10 SURVIVE (tooling, narrowed):** automation new; replay test
  may kill it on partial fingerprints.
- **B-11 KILL:** P3 already closed; second engine exists; mis-aimed.
- **B-12 KILL:** §6 rank 2 duplicate; fold design details into freeze.

### PS_REVIEW — 7 SURVIVE / 2 KILL
- **PS-R48-FP1 (H) SURVIVE:** scopes do not compose; gate on run-49
  agenda construction.
- **PS-R48-FP2 (H) KILL as stated:** bond failure meets its own kill
  condition; weaker form needs pre-registered coding.
- **PS-R48-FP3 (H) SURVIVE:** deciding gradient/Hessian check not in
  record; gate on wetting v2 / P4 wording. Duplicate of A48-04/B-05.
- **PS-R48-FP4 (H) SURVIVE:** dividing-surface lever new, arithmetic
  verified; gate on any $\sigma$ freeze.
- **PS-R48-FP5 (H) SURVIVE:** thermal-softness extension verified;
  gate on G-D3b freeze form.
- **PS-R48-FP6 (M) KILL:** census already in record, stronger.
  Duplicate of A48-02.
- **PS-R48-FP7 (M) SURVIVE:** $\Lambda^4$ band construction verified;
  renormalisation reinterpretation new. Duplicate claim with A48-07.
- **PS-R48-FP8 (M) SURVIVE:** sign audit 80–86% favourable vs ≤60%
  kill threshold; D/I1 coding, selected-sample caveat.
- **PS-R48-FP9 (M) SURVIVE (scoped):** bimodality holds for
  load-bearing verdicts; provenance claim scoped to
  quotability-threatening corrections; leg (b) future, not run.
