# FP_REVIEW — IRH run 47 first-principles close review (compiled)

- **Status:** compiled close review. Run 47 was paused for this review; no
  close, merge, or run-48 agenda finalisation preceded it
  (`adj/ADJUDICATION.md`, close pipeline).
- **Grades:** **I1 throughout; C at most.** Interpretations and candidate
  proposals are D/I1. Checked desk arithmetic is C/I1 at most (single
  hand/tool per check; cross-agent agreement is same-model, I1). Nothing
  here is independent evidence above I1, and elegance counts for nothing:
  a candidate below survives only in the sense that record search and
  quick checks did not kill it.
- **Nothing adjudicated is changed.** Recount **90 total / 45 open /
  27 closed / 14 closed-scoped / 4 non-gap**, unchanged. FP2 (alternative
  carrier phases / hole seed) **NOTDONE, PARKED** — the hole point is not
  a certified saddle and is never called one below; its descriptive
  reading (total_negative 1, `complete_all` True, `converged_all` False,
  guard PASS, $\Delta F_{\mathrm{hole}}=87.6164<\Delta F_{\mathrm{site}}
  =88.0838$ same box) certifies nothing. P4 $A_2\oplus A_2$ **RUNNER-UP
  C/F3/I1** as stated (one-mode/tier universe; see H3). Cheap checks as
  adjudicated (P1 SIGNATURE-PASS; K-O1 NEITHER, triad-load law killed;
  K-R1, K-C1, K-L1 HOLDS; P6 FORCED; FP4 GENERIC-S5). **G-D3 OPEN;
  G-E5 OPEN-narrowed.** No barrier value, $\Phi$, $\varepsilon_r$-law, or
  physical noise value is stated. No verdict, grade, gap status, or
  recount entry is changed or proposed for change by this review.

## 1. Method — stated honestly, with its limits

This review was run **through the main chat** under Brandon's
2026-12-11 16:05 CST instruction (multi-agent-first-principles SKILL.md,
"Who runs the review"): the main agent spawned the review's agents
directly at depth 1, so each could spawn its own children, rather than
as a depth-2 coordinator under the run lead — the arrangement whose
absence collapsed the wave-56 review to four voices by one hand. It was
conducted as a primary, close-blocking piece, with no time cap and not
off the critical path (Brandon 2026-12-11; the proposed 2-hour cap /
off-path scheduling was rejected and is not in force).

- **Round 1 — four agents spawned directly from the main chat, in
  parallel:** an assumption-stripper (`ASSUMPTIONS.md`, H1–H3 plus a
  result-by-result FACT/CONVENTION/INHERITED strip); two independent
  object-hypothesizers working alone, neither reading the other's list
  (A, theoretical-physics voice, `CANDIDATES_A.md`, A-01…A-15; B,
  formal/computational voice, `CANDIDATES_B.md`, B-01…B-12); and a
  pattern-seeker within the review (`PS_REVIEW.md`, PS-R47-FP1…FP8,
  H 2 / M 6, IDs deliberately distinct from the run's already-
  dispositioned PS-R47-1…7).
- **Round 2 — an adversarial killer** spawned from main, which itself
  spawned **four checker children**, one per round-1 input file, each
  doing record search over run 47, the run-46 FP files, and earlier
  swarm records plus cheapest quick checks; the killer re-ran the
  load-bearing arithmetic (`KILL_REPORT.md`). Quick checks only, threads
  pinned to 1, no heavy lock, nothing above desk/small-solve scale. No
  SURVIVE/NOT-RUN item has had its lane-scale kill test run.
- **Compiler:** this file. The compiler proposed none of the candidates
  and ran none of the kill tests; it compiles, grades, ranks, and states
  what was not decided. It does not re-adjudicate.
- **No planted control.** No known-bad candidate was planted in the
  round-1 outputs, so **the kill verdicts are not plant-validated** and
  the kill rate carries no calibration. Per the skill, a missed plant
  would void a part's kill verdicts; with no plant, KILLs that rest on
  record citations are checkable claims, and SURVIVEs mean exactly
  "not killed by record or quick check," never "confirmed."
- **Same model throughout.** Every agent above is the same model.
  Separation of hands here is separation of context and mandate, not of
  model; all agreement is I1, and correlated error is not excluded.
  Independence above I1 would require an authorized external verifier,
  which this review did not use.
- **Verdict convention (killer's, adopted):** SURVIVE = not in the record
  as stated, kill condition decidable and not already fired, adds content
  beyond H1–H3 / PS-R47-1…7 dispositions (true-but-recorded is KILL).
  KILL = already in record/dispositioned, already killed by adjudicated
  results, circular, vacuous, internally inconsistent, or premise
  refuted by quick check. NOT-RUN = survives the record screen but its
  decisive kill test is lane-scale compute not run here (priced). Several
  B-file survivals are likewise lane-scale; they are marked SURVIVE
  because their kill tests are cheap ($\le\sim$1 CPU-h, one sector) and
  fully specified — the distinction is price, not epistemic status.
- **Inputs taken as given:** `adj/ADJUDICATION.md`,
  `adj/DISPOSITIONS.md` (7/7 propositions dispositioned; PS-R47-1 H-class
  PARK, gate lifts because FP2 closed NOTDONE, not MET — neither H-class
  proposition in this review, PS-R47-FP1/FP2, blocks any MET either, and
  both are killed on record grounds in any case), and
  `coord/FORK_BRIEF.md` (desk D/I1, DONE, no decision made).

## 2. The three hidden assumptions (H1–H3) and what became of them

### H1 — The saddle sought is a symmetric droplet at a carrier centring: **KILLED as hidden (already dispositioned)**

The strip's claim: G-D3a's words ("a certified off-op index-1 saddle
exists at some centring") are broader than every run-47 attack, which
operationalises "centring" inside the radial-envelope droplet family
(FP2 hole/bond carrier phases, FP3 rung slide, pinning census); a
delocalised, interface, multi-droplet, or two-step saddle had no slot in
the conditional lane graph. **Killer verdict: KILL (as a hidden
assumption).** The droplet-family scope is already named verbatim by
**PS-R47-1**, dispositioned PARK with the warning adopted in the
adjudication's close wording (NOTDONE kills nothing; the droplet route
is not dead; no "route dead" statement may be made from this run) and
its two-centre-seed test named a run-48 candidate. The strip itself
concedes PS-R47-1 "names this explicitly." H1 must therefore **not**
enter run 48 as a new FP item — no double-counting. Two corrections to
its carried test do enter (§4): the "~15 CPU-min" price predates
measurement (chunk-1 e4 search alone measured $2499.57\,\mathrm{s}
=41.7$ min; e4 pair 60.4 min — re-price $\ge$42 CPU-min search-only,
$\sim$60–80 with certificate), and the test is one-sided (return to the
hole/site family kills that seed, not H1; a distinct point is a
candidate until certified, certification being exactly what stalled).
The non-droplet slot is meanwhile better served first by A-14 (§5,
lane 6).

### H2 — "Converged" is the certificate: **SURVIVES (the review's sharpest finding, with B-08)**

Two premises were fused in FP2's reopen condition ("a certificate method
that converges the single-o near-zero mode"). First, the frozen
`converged_all` criterion (residual $\le10^{-5}$ at maxiter 400) is
treated as the boundary between certifying and not certifying the
*sign count*. The adjudicated numbers separate the questions: in each
single-o sector $\mathrm{eig}_0\approx+0.0021637$ is $11.4\,\tau$
($\tau=1.892\times10^{-4}$), the residual is $\sim2.12\times10^{-5}$,
$\mathrm{eig}_0-r\approx0.002143$ is still far above $-\tau$, and
$(\mathrm{eig}_0+\tau)/r\approx111$ (killer re-run, EXIT=0:
$\mathrm{eig}_0/\tau=11.435$, $(\mathrm{eig}_0+\tau)/r=111.05$). The
*sign of the located eigenvalue* is not what the residual leaves in
doubt. What remains in doubt is **spectral completeness**: whether
LOBPCG located the lowest mode in each sector and whether any eigenvalue
at or below $-\tau$ escaped the count. `complete_all` True and
`n_below_minus_tau` 0 assert completeness through the certificate
machinery, but no written lemma separates "residual small enough to sign
the located mode" from "search complete enough to exclude an unlocated
negative mode." That separation appears nowhere in the adjudication,
verifier report, or dispositions — hence SURVIVE. Second, the "second
same-signature failure" is not independent evidence about the mode: the
retry used identical frozen inputs and fixed seed 4605, bit-identical
output was predicted before it ran (D-FP2-3), and duly occurred. That
sub-claim is **recorded, not hidden**; stop rule 2 legitimately stopped
the lane as a resource/anti-loop rule, but epistemically the run has one
deterministic stall observed twice, plus the genuinely separate run-46
e4 site-certificate stall with the same signature. The signature should
be quoted as solver-plus-mode, not mode alone. **H2 does not disturb the
verdict:** the frozen rule required convergence, two required record
fields (F-1122 translation Rayleigh quotients, F-1114 per-subsector boot
ids) are absent, controls were not run, and RETURNS was not reached —
any one independently blocks a PHASE claim, and H2/Q2 success would
rewrite the reopen condition, never certify retroactively. Its sharpest
smaller question (§4 Q2, lane 1 below): *from the existing certificate
records alone, can a rigorous interval-and-completeness argument prove
no single-o sector has an eigenvalue $\le-\tau$ — and if not, exactly
which completeness lemma is missing?* If yes, FP2's reopen condition is
record completion (F-1122/F-1114 fields, controls, RETURNS), not a new
eigensolver; if no, the missing lemma names the method to build.

### H3 — "Competitor set complete" is complete inside a one-mode star universe, and equilibrium rank is the competition that matters: **SURVIVES, narrowed**

P4 (RUNNER-UP C/F3/I1), K-L1 (no other enumerated one-mode star below
$D_4$ in the wedge), PS-R47-3 ($A$-type product family closes), and the
adjudication sentence "Competitor set complete; T1.1 stands as stated"
jointly close the competitor question — really, but scoped: stars from
named root/weight shells, negation-closed subsets as symmetry orbits,
one-mode (or few-tier) free energies $f(\eta)$ on an $\eta$ grid inside
$(0.56716,0.69135)$. Outside sit multi-harmonic corrections, strained or
incommensurate lattices, defected crystals, finite-box states, and
kinetic competitors that win by barrier or basin rather than by $f$.
The margin makes the scope matter: minimum interior gap
$+0.00028979$, and the record nowhere states the size of the leading
correction the ansatz omits, so "never below $D_4$" is exact inside the
ansatz and unpriced outside it. **Killer narrowing, adopted:** (i) the
kinetic half is KILL as new content — PS-R47-6 (two-step nucleation via
$A_2\oplus A_2$, 8/8 $6\pi$ non-$D_4$ ends) is already REGISTERed as a
run-48 candidate; (ii) the PS-R47-FP6 kill (§4) moves the test point off
the wedge edge — at $|\eta|=0.68$–$0.69$, $f_{A_2\oplus A_2}=0$
(melted), so the "gap minimum at 0.69" is $|f_{D_4}|$ against uniform,
not a crystal–crystal margin; (iii) K-L1's minimum nonzero margin
$\sim2\times10^{-7}$ means no single-point check can re-scope
"complete" wedge-wide. The surviving equilibrium half is attacked by
A-07 narrowed (lane 4), A-13 narrowed (lane 9), and the kinetic half
sharpened by A-08 (lane 3) — different halves, not duplicates. P4's
verdict stands exactly as stated; what H3 prices is the scope that must
travel with it in every downstream summary. The strip's cross-cutting
form of the same point stands as method guidance: every closure in
run 47 is closure inside an enumerated universe, and **the scope is part
of the result**; likewise distance-to-bar should be reported with every
banded result (§4 Q4).

## 3. Outcomes: 38 items — SURVIVE 14 / KILL 19 / NOT-RUN 5

| File | SURVIVE | KILL | NOT-RUN |
|---|---|---|---|
| ASSUMPTIONS H1–H3 | 2 (H2, H3-narrowed) | 1 (H1) | 0 |
| CANDIDATES_A (A-01…A-15) | 4 | 6 | 5 |
| CANDIDATES_B (B-01…B-12) | 6 | 6 | 0 |
| PS_REVIEW (PS-R47-FP1…FP8) | 2 (FP4, FP7-narrowed) | 6 | 0 |
| **Total** | **14** | **19** | **5** |

Full per-item verdicts, reasons, and prices are in `KILL_REPORT.md`;
this section compiles what changes the agenda. No SURVIVE/NOT-RUN item
is claimed true, and no kill test above desk scale was run.

### The three sharpest survivals

1. **H2 + B-08 — the certificate reopen, re-aimed.** H2 (§2) separates
   sign (settled by existing numbers, factor-$\sim$100 margin) from
   completeness (the actual open statement), and its desk
   interval/completeness lemma (§4 Q2, including an audit of what
   `complete_all=True` actually proves) decides whether FP2's reopen is
   record completion or a new eigensolver. B-08 sharpens from the other
   side: EXP-4703's frozen symmetry reps (1,4,6,4,1) are **demonstrably
   wrong at the hole** — the oo-class splits (eeoo/ooee
   $\mathrm{eig}_0=0.02451288$, killer-verified in
   `w-fp2/logs/chunk2_hole_cert_e4.log:94`, vs cross pairs $0.024601$)
   while single-o spectra agree to $\sim10^{-12}$; plain-permutation
   symmetry of $V$ is only the Klein four $(01),(23)$, yet all four
   single-o spectra agree, so a larger action (signed permutation /
   half-period translation) is at work and unproved in the record;
   correct hole classes look like 1,4,2,4,4,1. Proving the true
   sector-equivalence group (desk, minutes) fixes the reps table, cuts
   certificate cost roughly threefold, and removes three redundant stall
   chances. Together with the B-09/B-10 kills (§4), the cheapest reopen
   is: **desk lemma + corrected reps + the record's existing VA ARPACK
   route applied to the hole sector** — not new threshold-count
   machinery first, and not larger maxiter (B-05's trajectory check:
   res0 $2.15\times10^{-5}$ at iteration 26, $2.12\times10^{-5}$ at 400,
   eig0 stable to 9 digits by iteration 26 — a floor, not slow
   convergence; larger maxiter alone is futile at any plausible cap).
2. **A-07, narrowed — one-mode truncation vs the $2.9\times10^{-4}$
   gap.** One-mode $f$ is a variational upper bound for every competitor
   and the bound's slack differs by star; if the differential slack
   exceeds the gap, full bulk energies reorder and the runner-up wins
   somewhere in the wedge. That decisive method (full-bulk differential
   slack vs the gap) is not in the record. Narrowing forced by the FP6
   kill: test where both crystals exist (e.g. $|\eta|\approx0.66$,
   relative gap 45.6%, and wedge centre), with commensurate boxes per
   crystal or extrapolation, else box bias can exceed the gap. Est.
   $\le$1 CPU-h measured chunk. A-13 (fluctuation correction to the same
   gap) survives only under the same narrowing and with a stated
   cutoff/$\Theta$ prescription frozen up front (one-loop log-det is
   UV-sensitive in $d=4$, run-13 record).
3. **A-08 — the wetting inequality.** PS-R47-6's registered two-step
   alternative sharpened into a decidable statement: does
   $A_2\oplus A_2$ wet the $D_4$ nucleus surface,
   $\sigma_{U,D_4}>\sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$, from three
   1-D planar interface profiles at one wedge point (desk + small
   solves, est. $\le$30 CPU-min; $\sigma_{A_2A_2,D_4}$ needs stated
   orientation/registry)? If wetting holds, the critical nucleus is a
   $D_4$ core in an $A_2\oplus A_2$ shell and the certified droplet
   saddle — when it comes — is the wrong saddle for the rate; G-D3 must
   be re-aimed at a core–shell nucleus before more certificate work is
   priced. This is the cheapest test that can change what G-D3 is
   hunting. If the inequality fails by a clear margin, PS-R47-6's
   droplet-barrier test stands as posed (re-priced, §4).

Runners-up: **PS-R47-FP4** (independent falsifiers must not serially gate
on the known-stalling hole certificate — the bond certificate,
PS-R47-2's free falsifier of the pinning census, and FP3 both gated on
the hole certificate and neither ran; bond priced at measured e4-pair
rates, $\sim$3622 s, certificate-method condition explicit);
**B-03/B-05 as a pair** (floor cause: Gram/block truncation vs $V$-blind
preconditioner, decidable for $\sim$600–900 s on one sector);
**PS-R47-FP7-narrowed** (desk decision audit; K-B4a as parallel desk
lane — the recommendation pre-exists in the fork brief, the survival is
the scoring mechanism: decision-value work scores below subcondition
work because a fork has no gap, and every named run-48 candidate was
T1-internal).

### Agenda-changing kills

- **PS-R47-FP6 — edge barrier lane struck.** The $|\eta|=0.69$
  "near-degeneracy" is $f_{A_2\oplus A_2}=0$ (melted, already at 0.68)
  against $f_{D_4}\to0$ at the wedge edge; there is no
  $A_2\oplus A_2$ crystal there to nucleate into. Do not spend a barrier
  lane near the edge. PS-R47-6's e4-point candidate is unaffected (but
  re-priced below). This kill also narrows A-07/A-13/H3 as noted.
- **A-04 + A-05 — pinning-potential lane as written is removed.**
  A-04's one-axis path $s=(t,0,0,0)$ never reaches the hole offset
  $(\pi/2)(e_i+e_j)$; census $V$ on-axis goes $24\to0$ (bond) $\to24$,
  so "minima at hole" cannot fire — a lane frozen as stated would kill
  the pinning reading by construction. Salvage: diagonal path
  $s=(t,t,0,0)$ reaches the hole ($V=-8$); re-scope before any freeze.
  A-05's premise is false: the leading-harmonic census predicts
  site/hole Hessian ratio $48/16=3$, not 1 (killer re-run EXIT=0:
  observed $\lambda$ ratio 5.79, residual factor $\approx1.93$ before
  norm normalisation). The real question is the norm-normalised ratio
  vs 3 — desk, minutes, a micro-check, not a lane.
- **B-09 + B-10 — FP2 reopen repriced.** The certificate overrun was
  sector count (16 sectors run vs the 5-sector run-46 certificate the
  515 s price came from), not convergence expectation; B-09's pricing
  rules as stated misdiagnose it and its retrospective test is circular
  (only its search first-chunk extrapolation sub-rule is new — to the
  methodologist, with the 16-vs-5 correction). And "no second tool for
  certificates" is false: run-46 VA ran independent-code ARPACK
  shift-invert with enclosures, converging the site oeee mode to residual
  $2.3\times10^{-7}$. With B-08's corrected reps the certificate returns
  to its $\sim$515 s price class, and a converged second-tool route
  already exists in the record. (B-11 exact-rational and B-12
  floor-registry are likewise KILL — vacuous as stated; B-12's fields
  are emitted by B-07, not a candidate.)
- **H1 — no double-counting** (§2), with its test and PS-R47-6's barrier
  both re-priced on measured e4 rates (PS-R47-6 "≤1 CPU-h" $\to$ $>$1
  CPU-h; two-centre $\ge$42 CPU-min search-only). Freezing either at
  inherited prices repeats the FP2 pricing error (C171: measured e4 pair
  3622 s vs priced 1445 s, 2.5×).
- **A-11 — identity question is not a lane.** It restates fork brief
  §0.1/R6.1, and failing to exhibit a discriminating quantity (one whose
  value would differ between "IRH" and "generic $D_4$ PFC") in one desk
  run proves no absence. It goes to Brandon with the fork brief as a
  question (§6), not into run 48 as a desk lane.

Remaining kills, for the record (reasons in `KILL_REPORT.md`): A-03
bound-state ladder (already in record; kill test internally
inconsistent — pinning excluded, reduced $p$-mode is the translation
zero mode); A-09 2+2 anisotropy (already in record, explicitly parked as
Brandon's call; no defined order parameter/threshold/null); A-12
generations "three" (triality already an acknowledged input with
standing rule; no coupling route added); B-01 sign-decision interval
(restates H2; enclosures already in record — fold its margin-10 freeze
into lane 1); B-04 analytic carrier-phase seed (false premise: `sigma`
in `fp2_seed.py` is a discrete $\pm1$ sign pattern, not a continuous
phase — fold carrier-shift $X_0$ into B-03's slot); PS-R47-FP1 (H;
H2 verbatim, "failed three times" counts the bit-identical retry —
surviving form is lane 1; blocks no MET); PS-R47-FP2 (H; recount point
already in ASSUMPTIONS, kill thresholds unfrozen — subcondition-delta
reporting is methodologist practice; blocks no MET); PS-R47-FP3 (false
premise: no single-o eigenvectors saved, projected-residual test cannot
run desk-side; unitary transport preserves residual norm — salvage
subsumed by B-08); PS-R47-FP5 (H2's second premise verbatim; surviving
rule form is B-06); PS-R47-FP8 (heartbeat $\ne$ liveness verbatim in the
adjudication, already logged to the shared board for the
methodologist/watchdog owner).


## 4. Duplicate slots — lane only one per slot (killer's slot map, adopted)

- **Certificate count/completeness:** H2/Q2 (desk, first) $\to$ B-02 /
  A-01 (same test, B-02's freeze sharper; A-01 NOT-RUN) $\to$ VA route
  (record) if the completeness premise is challenged. B-01, FP1 are H2
  restatements, killed.
- **Converge-the-mode:** A-02 (Schur, NOT-RUN) / B-03 (warm restart) /
  B-05 (preconditioner) / A-06 (two-scale, NOT-RUN) — B-03+B-05 pair
  decides floor cause cheapest; A-02 is the physical form if deflation
  works. B-04 killed, salvage folds into B-03.
- **Symmetry:** B-08 survives; FP3 killed as stated, salvage subsumed.
- **Retry-rule:** B-06 survives; FP5 killed as restatement. B-07
  survives, B-12 is its output fields.
- **Competitor:** A-07 (bulk slack) + A-13 (fluctuation) + A-08
  (wetting) attack different halves of H3; all narrowed off the melted
  edge. FP6 killed; PS-R47-6 e4 barrier stands, re-priced.
- **Non-droplet saddle:** A-14 (interface $\Delta F$, cheap, decidable)
  vs PS-R47-1 two-centre search (one-sided, re-priced) — A-14 first.
- **Method/measurement:** FP4, FP7, B-06, B-07, §4 Q4 —
  methodologist/freeze-template items, not research lanes; Q4 consumes
  a gate slot if checker-enforced (cap 10).

## 5. Ranked freeze-ready run-48 lanes

Ranking is by decisive value per measured cost, one lane per duplicate
slot (§4), desk before heavy, independent falsifiers not gated on the
known-stalling instrument (FP4). Every lane states its kill condition
and its implication chain — *this follows from $\to$ which implies* — to
an IRH tier (T0 foundations, T1 $D_4$ selected generally, T2 gauge, T3
matter/generations, T4 gravity/signature, T5 quantum consistency /
reflection positivity, T6 data-facing prediction, T7 formalisation;
fork brief record: no tier met in full, T1 PARTIAL box-scoped, T2 NOT
MET a label only, T3 NOT STARTED, T4 OPEN, T6 NOT MET). Prices are
measured-cost based where the record gives them (C171); each freeze
re-prices from its measured first chunk. Grade cap C/I1 for every
compute lane (single tool unless a second independent tool agrees);
desk lanes D/I1 with checked arithmetic C/I1. **No lane below, on any
outcome, by itself closes a gap or moves the recount** — each moves a
named subcondition, and the chain says which. Scoring ($P$, threshold,
graph $w$) is the run-48 agenda's work, not this review's; the rank
here is the review's recommendation into that scoring, and lanes whose
value is decision-changing rather than subcondition-closing (lane 8)
must be scored on decision value or they will be mispriced again
(FP7-narrowed).

### Lane 1 — Certificate interval/completeness lemma + `complete_all` audit (H2 / §4 Q2; B-01 margin-10 freeze folded in)

- **Freeze:** desk only, from existing FP2 certificate records (run-47
  hole, run-46 e4 site). Prove or refute: no single-o sector has an
  eigenvalue $\le-\tau$, by rigorous residual interval
  ($[\theta_0-r,\theta_0+r]=[0.002143,0.002185]$, entirely above
  $-\tau$) **plus** a stated completeness argument; audit what
  `complete_all=True` actually proves in the certificate machinery.
  Freeze the sign-decision criterion with margin factor 10
  (res$_i\le\tfrac1{10}|\theta_i+\tau|$; run-47 factor $\sim$111)
  retrospectively against both records.
- **Kill condition:** the completeness step cannot be supplied from the
  records — the missing lemma is named exactly, and FP2's reopen stays
  a method build (lanes 5 / B-02 fallback); or any retrospective
  disagreement with the recorded converged counts kills the margin-10
  criterion and the absolute bar stands.
- **Chain:** lemma proved $\to$ FP2 reopen condition rewritten as record
  completion (F-1122/F-1114 fields, controls, RETURNS) $\to$ certified
  off-op index-1 saddle becomes reachable without a new eigensolver
  $\to$ G-D3a (T1 cut-vertex) decidable $\to$ G-D3b law bands and the
  nucleation reading unblocked $\to$ **T1** closable on a visible
  horizon, and **T6**'s $\Theta_c(\eta)$ curve (fork (c2)) computable.
  Lemma refuted $\to$ the missing completeness statement *is* the
  method specification $\to$ same chain, one named build later. Either
  outcome decides the reopen; success does **not** retroactively
  certify the hole point.
- **Price:** desk. Highest value-per-cost in the review.

### Lane 2 — Sector-equivalence group and corrected reps table (B-08)

- **Freeze:** desk group search on saved $V=\mathrm{potential}(Q_{hole})$:
  find and prove the full action (candidate: signed permutations
  composed with half-period translations) mapping sectors to sectors,
  explaining single-o agreement to $\sim10^{-12}$ beyond the Klein four
  $(01),(23)$ and the oo split (eeoo/ooee $0.02451288$ vs cross pairs
  $0.024601$). Output: corrected reps table (classes look like
  1,4,2,4,4,1) cited per class in any certificate re-freeze.
- **Kill condition:** no action beyond the Klein four maps
  oeee$\to$eeoe exactly (rel. diff $<10^{-10}$) $\to$ cross-pair reps
  dead, reps limited to Klein classes (still $\sim$2× saving); the
  $10^{-12}$ agreement is then accidental/approximate and must be
  recorded as such.
- **Chain:** group proved $\to$ certificate runs representatives only
  ($\sim$3× cheaper, back to the $\sim$515 s price class; three
  redundant stall chances removed) $\to$ every future certificate
  (hole, bond, rung, e2) affordable inside measured caps $\to$ G-D3a
  evidence chain (**T1**) no longer priced out by sector count; the
  group itself is a symmetry fact about the droplet the census (PS-R47-2)
  must be consistent with.
- **Price:** desk, minutes. Freeze with lane 1; both precede any
  certificate re-freeze.

### Lane 3 — Wetting inequality for $A_2\oplus A_2$ (A-08)

- **Freeze:** three 1-D planar interface profiles at one wedge point
  where both crystals exist (off the melted edge, FP6 kill):
  $\sigma_{U,D_4}$, $\sigma_{U,A_2A_2}$, $\sigma_{A_2A_2,D_4}$ with
  stated orientation/registry for the last.
- **Kill condition:** $\sigma_{U,D_4}\le\sigma_{U,A_2A_2}
  +\sigma_{A_2A_2,D_4}$ beyond error bars $\to$ wetting dead, PS-R47-6's
  droplet-barrier test stands as posed (lane 10, re-priced).
- **Chain:** inequality holds $\to$ critical nucleus is core–shell, the
  droplet saddle is the wrong saddle for the rate $\to$ G-D3 re-aimed
  before more certificate work is priced $\to$ **T1**'s nucleation
  reading and **T6**'s rate/curve change object, not just value.
  Inequality fails $\to$ direct-droplet route is the right object and
  lanes 1/2/5 are correctly aimed. Cheapest test that can change what
  G-D3 is hunting; run before heavy certificate windows are committed.
- **Price:** desk + 1-D profiles, est. $\le$30 CPU-min.

### Lane 4 — Full-bulk differential slack vs the competitor gap (A-07, narrowed; H3 equilibrium half)

- **Freeze:** full bulk minimisation (spectral, both crystals) at a few
  $\eta$ where both exist — e.g. $|\eta|\approx0.66$ and wedge centre,
  **not** 0.68–0.69 (melted) — commensurate boxes per crystal or
  extrapolation, frozen before running. Compare full gap
  $f_{A_2\oplus A_2}-f_{D_4}$ against the one-mode gap
  ($+0.000290$ minimum interior; relative gap 45.6% at 0.66).
- **Kill condition:** full gap $>0$ at all tested $\eta$ with margin
  $>$ numerical/box error $\to$ truncation threat dead at those points,
  "competitor set complete" gains a priced scope. (K-L1's
  $\sim2\times10^{-7}$ margin means wedge-wide completeness is not
  claimed from this lane.)
- **Chain:** full gap changes sign anywhere tested $\to$ T1.1's
  statement needs re-scoping (a finding, not a verdict change by this
  review; P4 stands as stated) $\to$ wedge edge and **T1** selection
  claim move $\to$ every downstream reading off the wedge (gauge label
  **T2**, defect spectrum) inherits the correction. Gap survives $\to$
  H3's equilibrium half is priced and closed at tested points.
- **Price:** small-box bulk solves, est. $\le$1 CPU-h measured chunk.

### Lane 5 — Floor-cause pair: deflated warm restart + $V$-aware preconditioner (B-03 + B-05 variants i–ii; A-02/A-06 held as the slot's physical form)

- **Freeze:** one single-o sector, hole point. B-03: checkpoint all $k$
  Ritz vectors (currently only negative vectors saved; `X0` exists at
  `a46sad.py:215` and is never passed), lock converged pairs
  (eig1–eig5 already inside bar) into the constraint basis, continue
  $k=1$ from the saved eig0 vector, 200 iterations; align solver `tol`
  ($10^{-6}$) with the certificate bar ($10^{-5}$); carrier-shift $X_0$
  (B-04 salvage) admissible as the seed. B-05: shift-tuning
  ($0.05\to$ smaller frozen values; shift is $\sim23\times$ eig0) and
  shell-subspace deflation, 100 iterations each; variant (iii)
  cut (duplicates B-02).
- **Kill conditions:** B-03 — res0 $\ge10^{-5}$ after 200 deflated
  iterations $\to$ deflation dead, do not re-freeze. B-05 — no variant
  beats res0 $=2.15\times10^{-5}$ (iteration-26 floor) by 2× at
  iteration 100 $\to$ preconditioner route dead; floor is then a
  property of the discretised operator's near-null space and lanes 1 /
  B-02 are the only reopen routes. Controls: coarse correction disabled
  must reproduce the stall (A-06); random-vector deflation must not help
  (A-02).
- **Chain:** either mechanism converges the mode inside the existing bar
  $\to$ certificate method exists for hole/bond/rung/e2 $\to$ G-D3a
  (**T1**) decidable by direct certificate, complementing lane 1's
  lemma route; if deflation is the mechanism, A-02's Schur complement
  $s=v^THv-v^THP(PHP)^{-1}PHv$ becomes the physical form (sign of $s$ =
  pinning curvature, hole $>0>$ site, complement positivity stated, not
  just convergence) and feeds the census/bond predictions. Both dead
  $\to$ stop buying iterations against this floor; larger maxiter is
  already known futile (trajectory floor by iteration $\sim$26).
- **Price:** B-03 cap 600 s (checkpoint $\sim$130 s + continuation);
  B-05 cap 900 s. One sector; measured first chunk.

### Lane 6 — Interface-nucleus $\Delta F$ in the FP2 box (A-14; non-droplet slot, before PS-R47-1's search)

- **Freeze:** 1-D planar $D_4$–uniform interface profile at e4 in the
  FP2 box, $\bar\psi$/lever rule fixed and stated (periodic box gives an
  interface pair — state which object is priced), compared same-box
  against $\Delta F_{\mathrm{hole}}=87.6164$.
- **Kill condition:** interface $\Delta F$ above droplet $\Delta F$
  beyond error at all working boxes $\to$ candidate dead, droplet
  object stands for these boxes.
- **Chain:** interface value below droplet $\to$ certified droplet
  saddle (when it comes) does not govern nucleation in those boxes,
  G-D3b law bands would measure the wrong object cleanly $\to$ **T1**
  nucleation reading and **T6** curve re-aimed at the interface object
  (different index structure: translation zero mode, capillary modes).
  This is H1's slot served by a cheap decidable comparison before the
  one-sided two-centre search (lane 11).
- **Price:** 1-D profile, est. $\le$30 CPU-min.

### Lane 7 — Independent-falsifier scheduling: dependency/cost audit, then bond-only lane (PS-R47-FP4-narrowed; PS-R47-2's free test)

- **Freeze:** first the desk audit at run-48 freeze — for each proposed
  chunk sequence, name what each chunk's *interpretation* needs from
  earlier chunks; order by information per CPU, independent falsifiers
  first or in parallel windows. Then, if independence is confirmed, a
  bond-only lane (search + certificate) at measured e4-pair rates
  ($\sim$3622 s), certificate-method condition explicit (lanes 1/2/5
  outcome named in the freeze; bond may stall on the same instrument —
  parallel scheduling is the claim, not bond-first decisiveness).
- **Kill condition:** audit shows the bond certificate's reading
  genuinely requires the hole certificate (not merely the hole search)
  $\to$ FP4 killed for that pair, serial order reinstated with reason.
  Bond outcome itself: index $\ne4$ or oeee split $\ne3\oplus1$
  $\to$ pinning census (FP46-P1) falsified at the bond, whatever the
  hole does.
- **Chain:** bond index/split as predicted $\to$ census extrapolation
  (site $1+4$ $\to$ hole 1, bond 4) survives its free falsifier $\to$
  hole index-1 reading gains independent support $\to$ G-D3a (**T1**)
  chain strengthened before certification; census falsified $\to$
  pinning reading reworked before more saddle hunts are priced. FP3
  (rung) likewise un-gated from PHASE bands, subject to PS-R47-5 band
  re-examination + desk pitchfork-sign test ($\le$10 CPU-min) before
  any re-freeze.
- **Price:** audit desk $<$1 CPU-h; bond lane $\sim$3622 s measured
  rates, heavy window.

### Lane 8 — Decision-value desk lane: fork decision audit, then K-B4a (PS-R47-FP7-narrowed; fork brief §5)

- **Freeze:** desk decision audit before run-48 freeze: for each fork
  option (§0 strategic, (a) build (C)/substrate/park, (b) $U(1)$/
  non-abelian/no-go, (c) noise value/curve/seed-only), state whether
  K-B4a's two outcomes or a (C)-construction feasibility sketch's two
  outcomes (meets H1–H6, or names the first requirement it cannot meet)
  would change the option ranking. If either changes a ranking, it
  enters run 48 as a parallel desk lane scored on decision value —
  K-B4a first (gauge no-go proof or found Noether identity
  $\mathcal D(E[\psi])\equiv0$; scope stated in the frozen statement:
  v94 $F$ and its evolution laws, global invariances not a kill).
- **Kill condition:** neither test changes any ranking $\to$
  value-of-information zero, FP7 killed, fork brief stands as a
  close-report attachment only.
- **Chain:** K-B4a proved $\to$ **T2** closed-negative for the v94
  primitive, $E_6$ stays a label (mathematics grade A, physical reading
  D), fork (a)/(b) sharpened to substrate-change-or-park on evidence;
  K-B4a fails (identity found) $\to$ **T2** has a route for the first
  time without substrate change. (C)-sketch meets H1–H6 $\to$
  **T2–T5** become stated problems under a real construction; fails at
  a named requirement $\to$ (C) stops being carried as a working
  reading by default. Either way the programme learns whether T2–T5 are
  open problems or closed negatives — the either-way lane the last
  34 runs never proposed. **This lane decides nothing for Brandon**;
  it sharpens what he is asked (§6).
- **Price:** desk; K-B4a desk proof + two-engine jet-space check, no
  heavy window.

### Lane 9 — Fluctuation correction to the two small numbers (A-13, narrowed)

- **Freeze:** desk estimate first, prescription stated up front (cutoff,
  $\Theta=0.25$ operating point, barrier/noise 7.44): one-loop
  correction $\delta\Delta f$ to $f_{A_2\oplus A_2}-f_{D_4}$ at a
  both-crystals-exist point (off the melted edge), and scale estimate
  for the pinning eigenvalue $2.16\times10^{-3}$. Compute beyond desk
  only if the estimate is within $10\times$ of the gap.
- **Kill condition:** $|\delta\Delta f|\ll2.9\times10^{-4}$ at
  $\Theta=0.25$ under the frozen prescription $\to$ candidate dead,
  mean-field ordering stands at operating noise.
- **Chain:** correction comparable to gap $\to$ P4 ordering needs a
  fluctuation caveat, lane 4 becomes urgent, and fork (c) stops being
  about prediction and becomes about whether **T1**'s statements survive
  at the noise the simulations actually run $\to$ **T6** curve inherits
  the caveat. Runs parallel to lane 4 (different half of H3).
- **Price:** desk estimate $\le$30 CPU-min.

### Lane 10 — Carried candidate, re-priced: $A_2\oplus A_2$ droplet barrier at e4 (PS-R47-6, REGISTERed; not a new FP item)

- **Freeze:** as registered in `DISPOSITIONS.md`, at the e4 point only
  (FP6 edge lane struck — no barrier lane near $|\eta|=0.69$),
  **re-priced $>$1 CPU-h on measured e4 rates**, scored at freeze
  against lanes 1–9. Sequenced after lane 3: if wetting holds, this
  lane's object changes to core–shell; if wetting fails, it stands as
  posed.
- **Kill condition:** barrier ordering decisively direct-route at e4
  (frozen margin) $\to$ two-step alternative dead at the operating
  point; reversed/collapsed ordering $\to$ two-step nucleation is the
  lead G-D3 attack regardless of the hole certificate.
- **Chain:** two-step wins $\to$ **T1** nucleation route and **T6** rate
  go through the runner-up; direct wins $\to$ kinetic half of H3 closed
  at e4 and equilibrium rank is the right competition there.
- **Price:** $>$1 CPU-h measured rates; heavy window.

### Lane 11 — Carried candidate, re-priced and one-sided: two-centre seed search (PS-R47-1 / H1's test; not a new FP item)

- **Freeze:** one e4 search from a two-centre seed (two half-droplets,
  $\pi$ apart), RETURNS-style distance check against hole/site family,
  frozen as **one-sided**: return kills that seed, not H1; a distinct
  point is a candidate until certified. **Re-priced $\ge$42 CPU-min
  search-only, $\sim$60–80 with certificate** (measured rates), scored
  at freeze; after lane 6 (cheaper decidable non-droplet test first).
- **Kill condition:** converges to hole/site family modulo symmetry
  $\to$ that seed's alternative dead (H1 itself not killed; what
  invariant forces the return becomes the follow-up question).
- **Chain:** distinct index-1 candidate outside the droplet family
  $\to$ G-D3a's closure condition re-scoped, **T1** saddle hunt
  re-aimed; forced return $\to$ droplet-family scope begins to be
  justified rather than assumed.
- **Price:** heavy window at measured rates.

### Lane 12 — Conserved vs non-conserved selection census (A-10, NOT-RUN)

- **Freeze:** small selection census (few seeds, one box) under
  conserved (Model B) dynamics at the operating point, $\bar\psi$-matched
  against the Model-A record or the comparison is confounded; measured
  first chunk. The question is carried open in the fork brief (§4:
  blocks T0.2, not framed there); the matched census is the new
  decidable test.
- **Kill condition:** end-state statistics match the Model-A record
  within counting error $\to$ fork benign for T1 (killed as a threat,
  retained as a record question).
- **Chain:** selection changes under conserved dynamics $\to$ fork brief
  reissued with dynamics as fork (d) before Brandon decides (a)–(c);
  **T0** coherence (density reading Brandon settled vs Model-A flow),
  **T1** evidence scope, and G-D3 saddle relevance all re-scoped.
  Ranked below lanes 1–9 on price (1–2 CPU-h) and because its outcome
  binds only once fork (a)/(b) direction is known.
- **Price:** est. 1–2 CPU-h, measured first chunk.

### Lane 13 — Finite-size scaling of the hole pinning eigenvalue (A-15, NOT-RUN)

- **Freeze:** descriptive $\lambda_p$ at the hole in one larger box
  (search + single-o sector only, priced from measured FP2 costs),
  frozen factor stated in advance. Runs on the descriptive eigenvalue
  (residual-bounded, lane 1) without waiting for a converged
  certificate. Site box-insensitivity ($n=8\to10$, 1.2%) is record; the
  hole mode exists at one box only.
- **Kill condition:** sign change or factor-$>2$ move in $\lambda_p(L)$
  $\to$ intrinsic reading dead; "index 1 at the hole" is a finite-box
  statement and any certificate certifies the box.
- **Chain:** $\lambda_p$ $L$-independent $\to$ pinning (exponential in
  $\xi$) over box-quantised envelope mode ($L^{-2}$) $\to$ G-D3a object
  is the theory's object (**T1**, and **T6** rate built on it);
  $L$-dependent $\to$ box scaling enters every barrier statement.
  Ranked last on price.
- **Price:** est. 2–4 CPU-h at measured rates; heavy window.

### Held in slot, not separately laned

- **B-02 / A-01 threshold count** (SURVIVE-narrowed / NOT-RUN): fallback
  if lane 1's completeness lemma fails or the VA route's premise is
  challenged. Freeze sharper form: site control count must return
  exactly 5 (eeee 1 + single-o 4) — the true control; hole count
  $\ne1$ is a finding against the census, not method death; randomized
  rank is probabilistic, not rigorous completeness. Cap 1 CPU-h,
  measured first MINRES solve. A-01's projector-rank stability is not a
  rigorous certificate and $LDL^T$ at dof 359,375 is likely infeasible;
  feasibility is its question.
- **A-02 Schur deflation / A-06 two-scale preconditioner** (NOT-RUN):
  converge-the-mode slot held behind lane 5; A-02 becomes the lane if
  deflation works (physical form, §lane 5 chain).
- **A-04 salvage** (diagonal $E(s)$, $s=(t,t,0,0)$) and **A-05 salvage**
  (norm-normalised curvature ratio vs census 3, desk minutes): re-scope
  / micro-check before any freeze; A-04 as written must not be frozen.
- **Method/freeze-template items to the methodologist** (not research
  lanes): **B-06** method-ladder retry (named-method ladder; seed-only
  $\ne$ retry; determinism checks priced as themselves; stop rule 2
  counts distinct methods failed — with its decidable experiment, one
  seed-varied single-o sector, cap 200 s: convergence below $10^{-5}$
  kills B-06's premise); **B-07** plateau abort (res0 improvement $<5\%$
  over 50 iterations with eig0 stable $\to$ abort and record `plateau`
  + floor; desk replay on run-46/47 logs first — one false abort
  re-freezes thresholds once, a second kills the rule; emits B-12's
  floor fields); **§4 Q4** distance-to-bar as a packet field (consumes
  a gate slot if checker-enforced, cap 10 — methodologist disposition);
  FP4/FP7 scheduling and decision-value scoring (lanes 7/8 audits);
  B-09's search first-chunk extrapolation sub-rule with the 16-vs-5
  sector-count correction; heartbeat-liveness fix (FP8, already on the
  shared board). Per-role lessons remain eliminated; these go on the
  shared board for the methodologist's run-48 close pass.

## 6. What this review did not decide

- **No verdict, grade, gap, or recount.** FP2 NOTDONE PARKED; hole point
  uncertified, index unknown; P4 RUNNER-UP C/F3/I1 with H3's scope
  attached; G-D3 OPEN; G-E5 OPEN-narrowed; recount 90/45/27/14/4. No
  barrier value, $\Phi$, $\varepsilon_r$-law (dependence unestablished
  either way, correction 97), nucleation rate, or physical noise value.
- **Whether any SURVIVE/NOT-RUN candidate is true.** No lane-scale kill
  test was run; survivals are "not killed by record or quick check,"
  without plant calibration (§1). In particular: whether completeness
  can be proved from the records (lane 1), whether the sector group
  exists (lane 2), whether wetting holds (lane 3), whether bulk slack
  or fluctuations reorder the competitor gap (lanes 4/9), what causes
  the residual floor (lane 5), and whether a non-droplet saddle governs
  (lanes 6/10/11) are all open until their lanes run.
- **The droplet route's fate.** H1 killed as *hidden* only; PS-R47-1's
  warning stands in full — NOTDONE kills nothing, and no "route dead"
  or "route confirmed" statement is licensed by run 47 or this review.
- **Brandon's fork decisions** (`coord/FORK_BRIEF.md` §5, desk D/I1, no
  decision made there or here): §0 keep refining T1 vs move a bounded
  share to T2–T5 feasibility (or both); §1 (a) build reading (C) on the
  v94 primitive vs change the substrate vs park the ToE claim with (C)
  as labelled placeholder; §2 (b) add a $U(1)$ internal space vs
  non-abelian internal space vs prove K-B4a first and accept $E_6$ as a
  label only; §3 (c) fix a physical noise value (needs his physical
  input) vs accept the $\Theta_c(\eta)$ curve vs drop thermal noise
  for seed noise only. Lane 8 sharpens these; it does not answer them.
  Every T1 lane's priority score remains conditional on the §0 answer,
  and that conditionality should be carried in the score.
- **The identity question (A-11), to Brandon with the fork brief:** name
  one quantity, computable in the current primitive, whose value would
  differ between "IRH" and "generic $D_4$ pattern formation"
  (Swift–Hohenberg/PFC) — or concede none exists until a fork is
  decided, in which case **T6** cannot be entered by any fork option,
  because the curve predicted would be a PFC curve; and, in its
  sharpest form, pre-register a stopping/kill criterion for the ToE
  claim (what result, by when, ends it), which the fork options all
  lack. Killed as a lane (restates fork brief §0.1/R6.1; a failed desk
  search proves no absence); retained as a question ahead of §0.
- **Also Brandon's, carried not decided:** the $A_2\oplus A_2$ 2+2
  anisotropic frame as substrate (A-09, parked as his call in EXP-4701);
  conserved-vs-non-conserved dynamics as a framed fork (lane 12 tests
  its T1 threat; framing it is a brief decision); $\bar\psi$ prior,
  $w_6$ form, and the other standing strategic calls. Nothing in this
  review spends money, sends anything as Brandon, or merges anything.
- **Programme measurement.** PS-R47-FP2 (recount as AND-gate quantizer;
  34 flat runs) was killed as a decidable proposition, but its
  underlying observation — run 47 closed a competitor set, killed a
  mechanism law, narrowed G-E5, and delivered the fork brief while the
  recount stayed flat — is recorded here for the methodologist:
  subcondition/critical-path delta alongside the recount in scoring and
  close reports is a practice decision, not a finding of this review.

## 7. Handoff

This review returns to the main chat. On its delivery, the run-47 close
coordinator is dispatched from main to: merge to IRH main and push;
write the run-48 agenda under the full restructure (graph, team,
methodologist first close), scoring lanes 1–13 above with their
implication chains and measured-cost prices, one per duplicate slot;
and bring Brandon the fork brief (§6) with the A-11 identity question.
Run 47 does not close before that coordinator acts, and run 48 does not
launch on this file alone.

*Sources compiled: `ASSUMPTIONS.md`, `CANDIDATES_A.md`,
`CANDIDATES_B.md`, `PS_REVIEW.md`, `KILL_REPORT.md` (this directory);
`adj/ADJUDICATION.md`, `adj/DISPOSITIONS.md`, `coord/FORK_BRIEF.md`;
multi-agent-first-principles SKILL.md. Grades I1 throughout, C at most.*
