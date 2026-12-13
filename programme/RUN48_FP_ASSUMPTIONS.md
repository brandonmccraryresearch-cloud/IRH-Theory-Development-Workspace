# ASSUMPTIONS — IRH run 48 first-principles close review (assumption strip)

Grade **I1** throughout; interpretations D/I1, desk arithmetic checks
C/I1 at most (Python, exit 0, quoted in §5). No verdict, grade or
recount is changed by this file. Adjudicated results are taken as
given from `adj/ADJUDICATION.md` (2026-12-12), `coord/DISPOSITIONS.md`,
`coord/STATE.md`, `coord/AGENDA48.md`, `exp/REPORT_*.md`,
`adj/VERIFIER*.md`, and the run-47 FP review
(`~/workspace/swarm/run47/coord/fp/FP_REVIEW.md`).

**State taken as given.** Recount **90/45/27/14/4, unchanged**.
**G-D3 OPEN**; G-D3a subcondition **SATISFIES-SCOPED** at the e4 hole
centring, C/I1, under the margin-10 + probabilistic threshold-count
standard, residual premises carried in every quotation. **FP2
NOTDONE PARKED** as a lane. **G-E5 OPEN-narrowed** (carried; no
run-48 lane touched it). The hole point is never quoted here as a
certified saddle without that scope, and never as rigorous.

Method: every run-48 result stripped to **FACT** (measured, derived,
or frozen-and-observed), **CONVENTION** (a definition, bar, standard
or decision rule somebody chose), **INHERITED** (taken from the
earlier record, with the reason it was adopted where the record
states one). §3 names the three most load-bearing hidden
assumptions — the ones nobody wrote down, or wrote down only in a
form weaker than the load they now carry — each with the sharpest
smaller question it reduces to. §4 is cross-cutting method. §5 lists
freeze-ready consequences. Three extraction children (certificate
branch; competitor/nucleation branch; K-B4a + method machinery)
supplied lane-level strips folded into §2; their unwritten-assumption
flags are credited inline where used.

---

## 1. What run 48 actually established, in one paragraph

Run 48 converted run 47's certificate stall into a scoped
satisfaction and priced everything around it. The sign of the
located single-o mode was never in doubt (run-47 H2); completeness
was. Run 48 killed the hope that completeness was already in the
records (L48-01), proved the sector symmetry that makes
representatives exact on a symmetrised point (L48-02 + PS-R48-1),
counted eigenvalues below $-\tau$ probabilistically where it
mattered (B-02), killed the two frozen cures for the residual floor
(L48-05), and completed the hole certificate under a new, weaker,
prospectively frozen standard (L48-01b) which the adjudicator ruled
satisfies G-D3a scoped. Around that core: the bond falsifier did not
run to a verdict (L48-07 INCONCLUSIVE/NOTDONE, point banked
uncertified); the two object-route lanes that could re-aim G-D3
both failed to identify their object (L48-03 NOTDONE by extraction,
L48-06 ABSTAIN); the competitor's truncation threat died at two
tested points under a constrained definition of the competitor
(L48-04); the fluctuation correction straddles the decision bar
(L48-09 TRIGGER-COMPUTE/ABSTAIN); and a desk proof closed a
primitive-internal subquestion about gauge redundancy (L48-08
K-B4a, D/I1) without deciding anything for Brandon. No gap closed.
That is the honest shape of the run: one subcondition satisfied
under a named standard, three object questions still open, one
competitor scope priced, one fork subquestion narrowed.

---

## 2. Lane-by-lane strip

### 2.1 L48-01 — certificate lemma: KILL; margin-10 calibration PASS (C/I1 arithmetic, D/I1 interpretation)

- **FACT.** Completeness cannot be supplied from the existing
  records: Ritz values bound $\lambda_{\min}$ above only; a script
  counterexample has residuals 0, `complete` True, true count 1 vs
  recorded 0. The missing lemma is named exactly: a threshold count
  at $-\tau$. Located single-o pair $\theta_0=+0.002163712$,
  residual $2.11\times10^{-5}$, margin factor $\approx111$.
- **CONVENTION.** Margin-10: sign accepted when
  $|\theta_i+\tau|/\mathrm{res}_i\ge10$. The factor 10 was chosen
  knowing the record margin $\sim111$ — calibration, not validation,
  and the report says so. The convention's content is therefore not
  "10 is safe" but "111 is far from any plausible bar"; the bar
  itself carries no independent evidence.
- **INHERITED.** $\tau=1.892\times10^{-4}$ as the count threshold
  (EXP-4703, adopted so "negative" means negative beyond numerical
  noise, not merely $<0$); the sector decomposition and the hole
  point itself from run 47 (adopted because the search was verified
  and $\Delta F_{hole}<\Delta F_{site}$ same-box); run-47 H2's
  sign/completeness separation as the lane's framing.
- **Unwritten.** That a calibration chosen *after* seeing the margin
  can be frozen *before* the deciding window and thereby become a
  standard. Prospectivity in time is real (EXP-4801b froze before
  18:00Z); prospectivity in information is not — the standard's
  designer knew the deciding number. This is legitimate for a
  one-off scoped ruling and illegitimate as a reusable threshold,
  and the record contains both readings without a rule separating
  them (see H1).

### 2.2 L48-02 — sector group + reps: MET (C/I1, D/I1 interpretation)

- **FACT.** The sector-equivalence group is the pairing dihedral
  generated by pair-swap permutations and half-box translation, 8
  elements; representatives 1,4,2,4,4,1 (sum 16, desk-checked §5);
  exact under the orbit-averaged $Q_{sym}$, bounded
  ($\le3.4\times10^{-10}$) under saved $Q$. PS-R48-1 operator
  transfer PASS: commutation $\le4.91\times10^{-13}$ saved,
  $\le3.12\times10^{-14}$ on $Q_{sym}$, parity exact — the H gate
  lifted by test, not by adoption.
- **CONVENTION.** Form binding: sector *labelling* only; the lane
  awards no index verdict. $Q_{sym}$ (orbit average) as the point at
  which reps are exact — a constructed point, not the searched one.
- **INHERITED.** The 16-sector decomposition itself (run 46/47,
  adopted because the Hessian's symmetry sectors were the only
  affordable certificate decomposition); EXP-4703's wrong reps
  (1,4,6,4,1) as the thing to correct (run-47 B-08).
- **Unwritten.** That certifying at $Q_{sym}$ certifies the searched
  hole point, via a perturbation bound
  ($\max|V-V_{sym}|=2.1\times10^{-10}$ vs deciding margin
  $0.002353$). The bound is stated and seven orders inside the
  margin, so this is written — but the *general* principle "the
  symmetrised point may stand for the searched point whenever the
  perturbation is small against the deciding margin" is now load-
  bearing for bond/rung certificates too, where no such bound has
  been measured. Transfer of the principle is assumed; transfer of
  the number is not available.

### 2.3 B-02 — threshold count: MET, probabilistic (C/I1 compute, D/I1 interpretation)

- **FACT.** Hole single-o count 0, site control 1; remainder
  distance-to-round $\sim10^{-67}$ against a 0.35 conclusive bar;
  sign margins $\sim10^{11}$; controls exact. Verifier packet-in-
  full PASS, discrepancies D1–D4 minor (first-chunk figures pre-fix,
  MINRES diagnostic unrecorded, probe seed pinned in code not freeze,
  cost accounting excluding superseded reruns).
- **CONVENTION.** "Conclusive" = remainder within 0.35 of an integer
  under a randomized estimator (32 probes). The 0.35 bar and probe
  count are chosen; no rigorous error-probability bound is stated.
- **INHERITED.** The count-at-$-\tau$ formulation from run-47 B-02
  (held in slot, triggered by L48-01's kill); the site point as
  control (index 5 as recorded in run 46).
- **Unwritten.** The probability model. "A missed mode orthogonal to
  the stage-1 Krylov space and all 32 probes is probability-zero"
  is true for a generic random probe and unquantified for the
  actual deterministic-seeded probes on this operator: no bound of
  the form $\Pr(\text{miss})\le\varepsilon$ with $\varepsilon$
  computed from the probe distribution, the spectral gap, and the
  inner-solve accuracy appears anywhere. The remainders
  ($10^{-67}$) measure estimator self-consistency, not miss
  probability. Everyone in the chain knows this — the adjudication
  says "exactly a C/I1-grade completeness" — but the *quantitative*
  gap between $10^{-67}$ (quoted) and the true miss probability
  (unquoted, presumably tiny, possibly dominated by inner-solve
  systematics rather than probe randomness) is nowhere priced.
  See H1.

### 2.4 L48-05 — floor-cause pair: KILL / KILL (C/I1 compute, D/I1 interpretation)

- **FACT.** Deflation (B-03) plateau res0 $2.1228\times10^{-5}$
  unchanged; preconditioner variants (B-05) floors
  $1.944/1.850/1.133\times10^{-5}$, V3 missing the frozen $2\times$
  kill line $1.075\times10^{-5}$ by 5.4% (desk-checked §5); none
  reaches res0 $<10^{-5}$. Random control nominally beats true
  deflation by $5.3\times10^{-10}$; under the frozen literal wording
  the mechanism interpretation is struck (adjudication §1.1 amended
  sentence governs).
- **CONVENTION.** The $2\times$ improvement line and the
  random-beats-true control clause as kill conditions; hole oeee
  sector only (PS-R48-4 scope: transfer to bond/rung not claimed).
- **INHERITED.** The stall signature from runs 46/47 (single-o
  LOBPCG floor $\sim2.12\times10^{-5}$); B-03/B-05 as the frozen
  cures from run-47 FP lane 5.
- **Unwritten.** That the floor is a *solver* property at all. Two
  method families now fail to move it, the random control matches
  the true control to $2.5\times10^{-5}$ relative, and the plateau
  value is stable across runs, centrings and methods. The record
  treats the floor as an obstacle bypassed by margin-10 + count;
  nobody has priced the alternative reading — that
  $\approx2.12\times10^{-5}$ is a property of the discretised
  operator/mode pair (e.g. a near-degenerate subspace the residual
  norm cannot see past) — under which "converge the mode" was
  always the wrong reopen condition and the absolute $10^{-5}$ bar
  was unmeetable in principle, not merely in practice. The
  distinction matters for whether a V3-strengthened preconditioner
  (run-49 candidate 7) is rigor cosmetics or a category error.

### 2.5 L48-07 — audit MET; bond INCONCLUSIVE / NOTDONE (audit D/I1; bond record C/I1, interpretation D/I1)

- **FACT.** Audit: the bond reading is method-gated, not
  hole-outcome-gated; FP4 kill does not fire. Bond search: method
  (i) GAD exhausted maxit 3000, best-point rule returned the it-0
  point, polish returned to base $\Delta F=242.873$; method (ii)
  string/climb $\Delta F_{ii}=87.703076848047$, relative residual
  $6.46\times10^{-11}$; methods reldiff 1.769 vs $10^{-7}$ bar. No
  certificate/count run, per freeze. Census prediction (index 4,
  $3\oplus1$) neither confirmed nor falsified. $Q_{ii}$ banked
  uncertified (sha `4f7863d8…`), not RETURNS (1.4135), distance to
  hole 1.3367. Environment failures (scipy `minres(rtol=)` TypeError,
  OPENBLAS segfault, re-pin to Cooperlake) all recorded as NOTDONE
  chunks, never failure counts.
- **CONVENTION.** Two-method agreement ($10^{-7}$ reldiff) as the
  acceptance gate for a searched saddle; symmetric bond point only
  (PS-R48-7 scope frozen in); methods disagreement $\Rightarrow$ no
  certificate, falsifier recorded not-run.
- **INHERITED.** The census prediction itself (index 4 at bond) from
  the pinning-census reading of runs 46/47; GAD + string/climb as
  the two methods; the e4 operating point and box.
- **Unwritten.** (i) That method (ii)'s point is *the* bond point.
  It is a critical point to residual $6.46\times10^{-11}$ at
  $\Delta F$ below site and near hole, which is suggestive and
  nothing more: without the count, its index, its sector structure
  (8 predicted classes on $Q_{ii}$, unverified), and its relation
  to the census are all assumed in every downstream sentence that
  calls it "the banked bond point" rather than "a banked critical
  point near the bond seed". (ii) That two-method disagreement is
  evidence about the point rather than about method (i)'s
  best-point rule, which returned iteration 0 — a selection-rule
  failure that would manufacture disagreement at any point where
  GAD descends slowly. The parked signature
  `GAD-maxit3000-bestpoint-it0-methods-disagree` names this, to the
  record's credit; the run-49 ranking's first item (certify $Q_{ii}$)
  nonetheless inherits (i).

### 2.6 L48-01b — hole completion: MET, frozen wording verbatim (C/I1 compute, D/I1 interpretation)

- **FACT.** Total negative 1 (eeee 1, other reps 0, multiplicities
  applied); margin-10 on all reps, minimum margin factor 111.25
  against 10; eeee counts conclusive total 1 at hole and site;
  single-o carried 0/1 with transfer bound; site control total 5;
  guard {UNIFORM, CRYSTAL-D4}; not RETURNS (1.3434); F-1122/F-1114
  fields in every rep. Verifier PASS all 14 items, V1 minor (lane
  total understated by $\approx$41–45 s).
- **CONVENTION.** The standard itself: margin-10 sign + probabilistic
  count in deciding classes + carried completeness premise in
  uncounted reps (eeoo/eoeo/eooo/oooo, eig0 $0.0245$–$0.1671$, min
  margin factors $\ge58780$). Frozen prospectively in EXP-4801b;
  wording frozen verbatim.
- **INHERITED.** EXP-4703's definition of CERTIFIED index 1 as the
  comparison baseline — including its carried completeness premise
  for *every* subsector, which is what makes the adjudicator's
  "stronger in every element but the convergence bar" argument
  run. Also inherited: $\Delta F_{hole}=87.6164<88.0838=\Delta
  F_{site}$ same-box from run 47; e4 as the centring; the box.
- **Unwritten.** See H1. Additionally: that "satisfies-scoped"
  quotations will in fact carry the scope. The ruling's protection
  is entirely verbal; no mechanical check (grep-level, packet-level)
  enforces scope-carrying in downstream summaries, papers, or the
  Drive pack. Wave 58's PS-R58-4 named exactly this failure mode
  (citation-scope drift) on the Theorem R side; run 48 created a
  new scope-carrying obligation without adopting the audit.

### 2.7 L48-03 — wetting: NOTDONE by extraction; ABSTAIN on the inequality (D/I1 extraction finding)

- **FACT.** $\sigma_{U,A_2A_2}$ / $\sigma_{A_2A_2,D_4}$ were not
  identifiable at freeze: no embedding, scaling, or registry for
  the $A_2\oplus A_2$ phase in the record. No profile values quoted,
  no heavy run. Wetting neither killed nor shown. PS-R48-2 one-sided
  wording adopted (ruling R2): a single registry gives an upper
  bound on $\sigma_{A_2A_2,D_4}$, so failure at one registry is
  inconclusive; kill only if spread $<$ margin/3.
- **CONVENTION.** The wetting inequality
  $\sigma_{U,D_4}>\sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$ as the
  decidable form of "the droplet saddle is the wrong object"
  (run-47 A-08).
- **INHERITED.** $A_2\oplus A_2$ as *the* competitor (P4 runner-up,
  one-mode universe, H3 scope); interface free energies as
  well-defined objects for both phases at the same $m$; the
  $\approx$30 CPU-min price, which the adjudication now says must
  never be inherited again (v2 proposed cap 6 CPU-h).
- **Unwritten.** That $A_2\oplus A_2$ *has* an embedding as a phase
  in the same box/registry language as $D_4$ at all. L48-04 then
  showed the unconstrained $A_2\oplus A_2$ seed is not even a local
  minimum at $(|\eta|=0.660$, e4 $\varepsilon_r)$ — it collapses to a
  rotated $D_4$ star. A wetting layer of a phase that is not a local
  minimum of the unconstrained functional is a different object
  from the one A-08 priced: $\sigma_{A_2A_2,D_4}$ would be the
  excess of a constrained/tier-pinned construction, and whether
  that construction can wet is a question about the constraint as
  much as about the physics. The v2 draft's "constrained bulk $df$
  at same $m$" inherits this silently. See H2/H3.

### 2.8 L48-06 — interface $\Delta F$: ABSTAIN (C/I1)

- **FACT.** Amended R1 object
  $\Delta F_{int}=\sigma_{constrained}(m=-52/75)(8\pi)^3$, factor
  $1/2$ pair halving and $\theta=1/2$ throughout. Candidate values
  span 161–5017 across ensembles/$L_n$ (161–3893 excluding the
  maxiter-unconverged top end); $w$-moment series still falling
  $3271\to2005\to776$ for $L_n=8\pi,16\pi,24\pi$; $1/L_n$
  extrapolations unstable (linear $\sigma_\infty\approx-0.006$,
  quadratic $-0.18$), none quoted. Three $\theta$-pinning ensembles
  discarded with reasons (slice-pins don't pin $\theta$ because
  $m_{D4}=m_U=-52/75$; $q$-constraint has a registry loophole giving
  negative $\sigma$; core-pinning doesn't converge in zone width).
  Upper-bound-type values cannot kill; no valid upper bound below
  87.6164. Sharpest smaller question stated: $\sigma_\infty$ vs
  $87.6164/(8\pi)^3=0.005520$ (desk-checked §5) under a
  vanishing-distortion constraint.
- **CONVENTION.** $\theta=1/2$ phase fraction; axis-normal interface;
  same-box comparison against $\Delta F_{hole}$; decided only if
  $|\Delta F_{int}-87.6164|>3\times$error and $>5\%$.
- **INHERITED.** The interface-as-critical-nucleus object (run-47
  A-14, PS-R47-1 sharpened); $m=-52/75$ operating point; the literal
  frozen object, which extraction caught would have "won by
  construction" on a $\sim-2.43\times10^4$ bulk term — caught
  desk-side before heavy spend, R1 amendment pre-result.
- **Unwritten.** That a $\sigma_\infty$ exists for this system at
  this $m$ in the sense the comparison needs. Every ensemble tried
  either fails to pin $\theta$, admits a registry loophole, or
  carries $O(\xi/L_n)$ constraint distortion with no demonstrated
  vanishing rate; the falling series is consistent with
  $\sigma_\infty$ below threshold, at threshold, or with no clean
  limit on accessible $L_n$. ABSTAIN is the correct verdict; the
  unwritten assumption is in the *sequencing*: L48-11 (two-centre)
  was gated on this lane as "the cheaper non-droplet test", i.e.
  the agenda assumed the interface object was identifiable at
  desk scale. It was not, and neither was wetting's. Two of the
  three object-route lanes failed at object identification, not at
  measurement — a pattern about the agenda's object inventory, not
  about either lane (see §4).

### 2.9 L48-04 — bulk slack: KILL at tested points only (C/I1)

- **FACT.** Full gaps $+0.0031307190$ ($|\eta|=0.660$) and
  $+0.0026533913$ ($0.62926$), error $\sim1.0$–$1.4\times10^{-5}$,
  gap/error $\approx300/190$ (desk-checked §5). Differential
  harmonic correction shrinks the one-mode gap by
  $\sim1.1$–$2.0\times10^{-4}$, sign unchanged. Unconstrained
  $A_2\oplus A_2$ seed collapsed to a rotated $D_4$ star at 0.660
  (24 active modes, frame eigenvalues $1,1,1,1$, $f$ within
  $4.6\times10^{-7}$ of the $D_4$ seed); quoted $f_{A_2A_2}$ is
  symmetry-constrained (tier-amplitude variance penalty $\mu=30$,
  $\mu$-sensitivity $\Delta f<10^{-10}$ at 0.660 coarse). $6\pi$ box
  check dropped in re-price; box term stated, not measured.
  V4804-1 procedural FAIL ruled: tested-points-only wording, box
  caveat travels.
- **CONVENTION.** "The competitor" = tier-constrained $A_2\oplus
  A_2$, i.e. the one-mode tier ansatz's implicit constraint made
  explicit as a penalty. Tested points on the e4 $\varepsilon_r$
  path, $3\pi$ box. Kill = full gap $>0$ beyond error at both
  points.
- **INHERITED.** P4's runner-up and gap as the threat to kill;
  run-47 H3's narrowing (test where both crystals exist, not at the
  melted edge $|\eta|=0.69$); $\eta$ as the organising parameter.
- **Unwritten.** That the constrained object is the competitor whose
  bulk rank matters. The collapse is the most informative event in
  the lane and it cuts both ways: if unconstrained $A_2\oplus A_2$
  is not a local minimum at the operating point, then (a) the
  equilibrium threat is weaker than P4 stated — there is no second
  bulk phase there to rank — but (b) every downstream use of
  $A_2\oplus A_2$ as a phase (wetting layer, two-step barrier
  L48-10, droplet of $A_2\oplus A_2$) inherits a construction
  problem: the object must be held in place by a constraint whose
  physical status (symmetry sector? transient? saddle?) is
  unexamined. The lane killed the truncation threat to a
  *constrained* gap; the record has not yet said what
  $A_2\oplus A_2$ *is* at e4. See H3.

### 2.10 L48-08 — K-B4a: PASS as frozen and repaired (D/I1)

- **FACT.** No nontrivial local finite-order Noether identity for
  $E$ and the stated evolution laws of the v94 primitive; generator
  class in-statement per PS-R48-5 amendment (ruling R4); MPFC law
  included, covered by the $t$-normal argument (verifier-confirmed
  by inspection). Literal prior wording false (trivial syzygy
  $\mathcal D=(D_{x_1}E)-ED_{x_1}$), machine-checked. Premises
  P1–P3 closed desk-side; P3 quotation CANNOT-CHECK in spot-check
  (not re-opened); nontriviality caveat is in the premise. Second
  engine (Singular 4.4.1 + SymPy) is engine independence only.
- **CONVENTION.** Nontriviality clause (some coefficient not
  vanishing on the prolonged shell) as the theorem's content;
  generator class finite-order, local, smooth, acting on $\psi$ as
  written; scope v94 $F$ under H6a primitive-unchanged. Pass $\ne$
  "no gauge fields in IRH", $\ne$ T2 closed; K-B4b/c and the
  (C)-sketch open. Decision-audit value scored on fork-brief
  criteria, not on a prediction of Brandon's values.
- **INHERITED.** Fork options/deciders and H1–H6 from the run-47
  fork brief; K-B4a intent from run-14 rescope; Noether-second-
  theorem equivalence imported (the no-identity proof does not
  depend on it; the "no gauge redundancy" reading does); $F$ form
  initially from a ToE-bar quotation, only later P1-checked
  against v94 — whereupon a fourth law (MPFC) was found missing
  from the freeze.
- **Unwritten.** (i) The generator class lived in header/ledger, not
  the theorem statement, until PS-R48-5 forced it in; nonlocal,
  compactification-mediated and auxiliary-field generators are
  excluded by scope text, field-redefinition generators unnamed
  (local invertible covered "in substance"). The downstream risk is
  reading the pass as about the primitive *tout court*. (ii) The
  $t$-normal triangularity for all evolution laws $P$ is inspection,
  not CAS-checked in either engine. (iii) The decision audit assumes
  the fork brief's deciders are complete and stable, and that one
  (C)-sketch represents reading (C) — representativeness assumed,
  stated only in cell scope notes.

### 2.11 L48-09 — fluctuation desk: TRIGGER-COMPUTE / ABSTAIN on signed correction (C/I1 desk estimate, D/I1 interpretation)

- **FACT.** Central band $2\times10^{-4}$–$1.9\times10^{-3}$
  straddles gap/10 at gap $0.002659$ ($|\eta|=0.620$); kill
  condition does not fire; comparison gap corrected pre-result
  ($0.002659$, not the melted-point $2.9\times10^{-4}$). No
  reordering claimed.
- **CONVENTION.** Frozen prescription for the estimate; sign,
  $\Theta$ conversion, cutoff, and $\psi$ reading all prescription
  choices, named as such.
- **INHERITED.** $\Theta=0.25$ as the runs' noise value (record
  correction: not 0.055); $\psi$ "Both" reading (coarse-grained in
  noise-driven runs, ensemble-averaged in mean-field statements,
  never combined in one equation); P4 gap as the quantity to
  correct.
- **Unwritten.** That a one-loop/log-det correction at a stated
  $\Theta$ conversion is the right *kind* of object to compare
  against a static gap — i.e. that the ordering question is
  "static gap plus perturbative correction" rather than a
  non-perturbative statement about the noisy dynamics' selected
  state. PS-R48-3 adds that L48-04 and L48-09 are not independent
  corrections to the same gap (cross term deferred, minimiser now
  saved, deferral reason expired); until the cross term runs, the
  two verdicts travel alone by instruction, which is an admission
  that their conjunction is currently meaningless. See H3.

### 2.12 Conditional and parked lanes (L48-10/11 not run; L48-12/13 PARKED)

- **FACT.** L48-10 ($A_2\oplus A_2$ barrier) trigger unmet
  (L48-03 NOTDONE); L48-11 (two-centre) trigger unmet (L48-06
  ABSTAIN); both correctly not frozen/run, no grade. L48-12
  conserved census PARKED (capacity; reopen: fork direction known).
  L48-13 finite-size PARKED (capacity + below hand-2 threshold;
  reopen condition as worded — "L48-01 lemma lands" — is now stale,
  since the lemma KILLED and completion came under a different
  standard; adjudication §5 flags re-statement owed).
- **CONVENTION.** CONDITIONAL = sequenced on predecessor outcome;
  PARKED $\ne$ DROP/ABSTAIN, reopen condition on record; one-sided
  lanes scored by band table (return branch $m\approx0.05$).
- **INHERITED.** Objects, seeds, e4 point, box, discretisation and
  certificate machinery shared with the RUN lanes — common-mode
  exposure PS-R48-6 named and the drop rule does not yet encode.
- **Unwritten.** Reopen conditions are unowned (no decider, no check
  cadence); at priced load idle heavy windows will not exist, so
  PARKED may be effectively dead while counted live. L48-10's
  construction (centring/seed set, decision margin, one barrier vs
  two) was never frozen; a wrong centring would kill two-step
  nucleation by construction. L48-11's single seed was scored
  hand-1 as if decisive ($E[m]=0.5$) though return is near-zero
  information; seed coverage assumed representative, while
  PS-R48-7's off-bond-centring family is a cheaper unsearched
  alternative.

### 2.13 Pattern-seeker dispositions (audit: substance-changed 4Y / 3N-yet)

- **FACT.** PS-R48-1 (H) killed by test, lemma adopted, gate lifted.
  PS-R48-2 (H) one-sided wording adopted, gate lifted time-boxed
  with target NOTDONE. PS-R48-5 (H) amendment adopted, gate lifted.
  PS-R48-4 scope wording adopted. PS-R48-3 deferred, reason now
  expired. PS-R48-6 disposition accepted, substance overstated
  (lead Y corrected to N-yet; no incidence-matrix test or drop-rule
  amendment in record). PS-R48-7 registered, scope adopted, falsifier
  not-run.
- **CONVENTION.** Substance-changed Y/N tracked, not kill rate;
  H-class blocks target MET, time-boxed.
- **INHERITED.** The proposition set's non-restatement of
  PS-R47-1…7; H1's droplet-scope warning carried as dispositioned,
  not re-laned.
- **Unwritten.** That "adopted wording" and "lifted time-boxed" are
  dispositions of the same strength as "killed by test". Two of
  three H gates lifted without the proposition being tested
  (PS-R48-2's kill test deferred with its object; PS-R48-5's by
  amendment). Both were correct calls; the ledger's Y column does
  not distinguish them from PS-R48-1's tested kill, so
  substance-changed overstates tested content by construction.

---

## 3. The three most load-bearing hidden assumptions

### H1 — A standard calibrated on the deciding number, plus a probabilistic count with no error bound, can be inherited as "the certificate standard"

Run 48's central achievement rests on a standard assembled from
three parts, each defensible, whose conjunction nobody has priced
as a reusable instrument. (i) Margin-10: the factor was chosen
knowing the margin was $\sim111$; frozen before the window, but not
before the number. (ii) The probabilistic threshold count: remainders
$\sim10^{-67}$ against a 0.35 bar, with no rigorous bound on miss
probability — the quoted small number measures estimator
self-consistency, while the actual failure mode (a mode orthogonal
to Krylov space and all 32 probes, or an inner-solve systematic
shared by every probe) is bounded by nothing in the record.
(iii) Carried completeness in uncounted reps, confined to reps far
from $-\tau$ — the same kind of premise EXP-4703 carried everywhere,
now smaller. The adjudicator's ruling is careful: satisfies-scoped,
deviations named, "any such point [landing near factor 10] must not
inherit this ruling". But the run-49 ranking already inherits the
standard wholesale — bond $Q_{ii}$ certificate "margin-10/count
standard as in L48-01b" is candidate 1 — and no rule in the record
states when inheritance is licensed: what margin factor, what probe
count, what remainder, what uncounted-rep distance, what transfer
bound. The comparison that licensed the ruling was backward-looking
(stronger than EXP-4703's carried premise in every element but one);
inheritance needs a forward-looking criterion, and there is none.
Worse, the one element where L48-01b is weaker — the absolute
convergence bar, abandoned because the floor proved incurable by
two method families — may not be a solver limitation at all (§2.4):
if $\approx2.12\times10^{-5}$ is a property of the discretised
operator/mode pair, then every future certificate under this
standard inherits an unexamined claim about what residuals mean.

*Sharpest smaller question:* state the inheritance criterion
numerically before run 49 freezes anything under this standard —
minimum margin factor, probe count and remainder bar, maximum
uncounted-rep proximity to $-\tau$, transfer-bound requirement —
and price the rigorous upgrade against it: count the uncounted reps
(priced contingency exists) and replace the randomized count with a
controlled-inner-solve inertia proof, or bound the randomized
count's miss probability from probe distribution, gap and inner
accuracy. If the upgrade is cheap relative to one heavy window,
the probabilistic standard should be retired, not inherited; if it
is expensive, the criterion is what makes inheritance honest. A
near-factor-10 point must be named in advance as the case the
criterion exists to refuse.

### H2 — The satisfied droplet saddle governs the rate, though every object-route test of that claim failed to identify its object

G-D3a is satisfied-scoped at the e4 hole centring. G-D3b — the
barrier law, now the binding sub-question — will be built, when it
is built, on $\Delta F_{hole}=87.6164$ and its $\varepsilon_r$
dependence. That construction assumes the hole-centred droplet
saddle is the rate-governing object. Run 48 tested that assumption
three ways and got no answer any time: wetting NOTDONE (object not
identifiable), interface ABSTAIN (object identifiable only under
ensembles that don't converge), bond INCONCLUSIVE (point banked,
index unknown, census untested). The conditional lanes that would
test it further (two-step barrier, two-centre search) never
triggered, because their triggers were the failed lanes. Meanwhile
the symmetric-centring family itself is unsearched off-centring
(PS-R48-7: an asymmetric index-1 saddle can bifurcate from the bond
point and sit below the hole), and finite-size dependence of the
hole point is PARKED with a stale reopen condition. So the
programme's position is: the one object it can certify is certified
scoped; whether that object is the one the physics uses is exactly
as open as it was in run 47, but the agenda's centre of gravity has
moved to building on it (G-D3b unblocked, bond certificate ranked
first as a census check *within* the family). Run-47 H1 was killed
as *hidden* because PS-R47-1 named the droplet scope; run 48 shows
the scope is named and still load-bearing, because naming it did
not produce a single decided object-route test. The hidden
assumption is no longer "the saddle is a droplet" — it is "object-
route tests can be sequenced behind certificate work without the
certificate's object silently becoming the programme's object".

*Sharpest smaller question:* does any index-1 point in the banked or
cheaply searchable set sit below $\Delta F_{hole}=87.6164$ — concretely,
certify/count the banked $Q_{ii}$ point ($\Delta F=87.703$, census
prediction index 4) and run one off-centring seed displaced along a
pinning direction, RETURNS-checked against hole/site/bond. Either
outcome is decisive for governance: a lower asymmetric index-1
re-aims G-D3b before it is built; none found at priced search
strength converts H2 from an assumption into a scoped negative.
Until one of those runs, every G-D3b sentence should carry "if the
hole droplet governs" the way L48-01b sentences carry their scope.

### H3 — Static, constrained, mean-field ordering is the competition; the competitor is a phase

Three run-48 results share one premise nobody stated: that
$D_4$ vs $A_2\oplus A_2$ is decided by comparing static free
energies of two phases, with corrections. L48-04 killed the
truncation threat to a *constrained* gap — after the unconstrained
competitor collapsed into a rotated $D_4$ star, i.e. after the
record showed $A_2\oplus A_2$ is not a local minimum of the
unconstrained functional at the operating point. L48-09 found the
fluctuation correction at $\Theta=0.25$ straddles the decision bar,
under a prescription whose sign, $\Theta$ conversion, cutoff and
$\psi$ reading are all choices, with the L48-04 cross term deferred.
L48-03 could not identify $\sigma$ for a wetting layer of the same
object. Put together: the competitor's status as a phase (local
minimum? constrained construction? transient? saddle?) is
unexamined, the correction that could reorder the static ranking
is unpriced at the operating noise, and the kinetic route that
could bypass ranking entirely is unidentified. Run-47 H3 survived
narrowed as "complete inside a one-mode star universe, equilibrium
rank is the competition"; run 48 priced the equilibrium half at two
points and in doing so produced evidence *against* the framing —
a competitor that must be held in place by a tier penalty is not
competing in equilibrium rank, and a fluctuation band that straddles
gap/10 means the static gap is not yet the decision variable at
$\Theta=0.25$. The hidden assumption is that these are three
separate caveats on one ranking, rather than one question — what
is $A_2\oplus A_2$ in this functional, and what selects between
structures at the operating noise — asked three ways.

*Sharpest smaller question:* map the unconstrained stability
boundary of the $A_2\oplus A_2$ seed in $(\eta,\varepsilon_r)$
(collapse at $|\eta|=0.660$ on the e4 path; centre unconstrained
not run) and state, for the operating point, which object the
constrained $f$ represents. Paired with the expired-deferral
PS-R48-3 cross term (desk, $\le$30 CPU-min, minimiser saved), this
decides whether L48-04 + L48-09 can be combined into a ranking
statement at $\Theta=0.25$ at all, and whether L48-03 v2 / L48-10
are pricing a phase, a constraint, or a saddle. If $A_2\oplus A_2$
is nowhere an unconstrained local minimum in the wedge, P4's
runner-up should be re-scoped in words, and the wetting/two-step
lanes re-aimed or dropped on that basis — a cheaper kill than
6 CPU-h of profiles.

---

## 4. Cross-cutting method assumptions

- **Object identifiability is assumed at freeze; extraction is where
  lanes actually die.** L48-03 and L48-06 both failed because the
  frozen object was not identifiable from the record (no embedding/
  registry; literal $\Delta F$ winning by construction). The
  machinery caught both desk-side before heavy spend — freeze/
  extraction working as designed (adjudication §3 item 14) — but
  the agenda priced both as measurement lanes. Two of three
  object-route lanes dying at identification says the agenda's
  object inventory, inherited from run-47 FP lane sketches, was
  optimistic in a way scores did not encode: $p_v$ priced verdict
  probability, not object-existence probability.
- **Scores were conditional in prose, unconditional in numbers.**
  Hand-2 found $E[m]=0.50$ for 11/13 lanes (best band at probability
  1), flat $w=0.5$, so ranking was $p_v/C$ alone; OR-dilution,
  one-sidedness and the setup cap unpriced until hand-2; $w$
  cut-vertex by inspection, no graph script; T1 lanes scored at
  $w=0.5$ regardless of Brandon's undecided fork §0, with no mid-run
  re-score trigger until premortem F19. Ordering survived; printed
  $P$ and three band labels did not. The assumption that a scripted
  $P$ is an objective ranking, rather than arithmetic over asserted
  inputs, is the method's standing temptation.
- **Common-mode sharing is named (PS-R48-6) and unencoded.** OR-
  routes share box, e4 point, discretisation and certificate
  machinery; per-lane $P$ overstates branch diversification, and a
  reverse-$P$ drop rule can delete a whole branch. Disposition
  accepted, substance N-yet; flips only when the methodologist
  codifies a branch-protecting drop rule for run 49.
- **Environment is part of the instrument, priced as overhead.**
  OPENBLAS pin is boot- *and* interpreter-specific (Haswell fine,
  Zen segfault $\times$2 after restart, Cooperlake after re-pin);
  scipy version changed mid-lane; deflate subprocess OOM-killed
  3+ times inside memwait; watchdog read a paused run as STALE
  because the pause was in bullet lines, not a PAUSED heading.
  Ruling recorded: window-entry probe mandatory after every restart,
  segfault/timeout = NOTDONE never a failure count. The unwritten
  assumption was that "same code, same box" means same instrument;
  run 48 refuted it three times in one day.
- **Distance-to-bar is now reported; distance-to-scope is not.**
  Margin factors, gap/error $\approx300/190$, remainder vs bar —
  exemplary. But scope obligations created this run (L48-01b scope,
  L48-04 box caveat, K-B4a primitive-internal qualifier, P4 H3
  scope) travel by instruction, not by check. See §2.6.
- **Gate budget 6/10 with catches logged** is honest accounting;
  the premortem's F24 warning stands: counted generously (form-
  binding, premortem, hand-2, plateau abort, distance-to-bar) the
  checks exceed the cap, and gates-vs-habits is unnamed. Witness
  gate had no applicable object; whether its sunset clock runs on
  inapplicable runs is correctly referred to the methodologist —
  demoting it for inapplicability would remove the S5 protection
  where it matters.
- **Desk is not free.** Desk lanes consumed the 1.5-CPU box,
  coordinator lifetimes, and the extraction work that saved the
  heavy windows; desk prices in $C$ were optimistic and the
  heavy/light classification of "small solves" unstated (premortem
  F16). The run's best decisions (extraction no-goes, R1/R2/R4
  amendments) were desk work the score treated as near-zero cost.

## 5. Desk arithmetic checks (this strip; Python, exit 0)

- Margin factor $(\theta_0+\tau)/r_0$ with $\theta_0=0.002163712$,
  $\tau=1.892\times10^{-4}$, $r_0=2.11\times10^{-5}$: $111.5$,
  consistent with the recorded 111.25 (residual rounding).
- Gap/error: $0.0031307190/10^{-5}\approx313$;
  $0.0026533913/(1.4\times10^{-5})\approx190$. Matches $\approx$300/190.
- Reps sum $1+4+2+4+4+1=16$. ✓
- $\sigma_\infty$ threshold $87.6164/(8\pi)^3=0.005519$, matches
  $0.005520$.
- V3 floor miss $1.133/1.075=1.054$, i.e. 5.4% past the kill line. ✓
- Interface span ratio $5017/161\approx31$ — order-of-magnitude
  ensemble dependence, as stated.

These are consistency checks on quoted numbers, C/I1 at most; they
validate arithmetic, not objects.

## 6. Freeze-ready consequences (for the killer/compiler; none changes a verdict)

1. **Inheritance criterion for the margin-10 + probabilistic
   standard** (H1): numerical, frozen before any run-49 lane uses
   the standard; near-factor-10 refusal named in advance. Kill
   condition: a proposed use that cannot state its margin factor,
   probe/remainder bars, uncounted-rep proximity and transfer bound
   against the criterion does not freeze.
2. **Rigorous-upgrade pricing** (H1): count uncounted reps +
   controlled inertia proof, or a miss-probability bound for the
   randomized count; priced against one heavy window. Either
   outcome retires or licenses the probabilistic standard.
3. **Governance test before G-D3b** (H2): bond $Q_{ii}$ count +
   one off-centring seed, RETURNS-checked, one-sided wording.
   Already run-49 candidates 1–2; this strip adds only the
   sequencing claim — before, not after, barrier-law construction.
4. **Competitor-identity map** (H3): unconstrained $A_2\oplus A_2$
   stability boundary in $(\eta,\varepsilon_r)$ + PS-R48-3 cross
   term; decides P4 re-scope wording and whether L48-03 v2/L48-10
   price a phase, a constraint or a saddle.
5. **Scope-carrying audit** (§2.6, §4): mechanical check that
   L48-01b/L48-04/K-B4a/P4 quotations in summaries and pack carry
   their scope; prospective, desk.
6. **Object-identifiability gate** (§4): a lane whose object is not
   identifiable from the record at freeze is priced as an
   identification lane, not a measurement lane; $p_v$ split into
   object-existence and verdict-given-object.

## 7. What this strip did not decide

Whether the probabilistic standard should be retired (H1 prices it,
does not decide it); whether the hole droplet governs the rate
(H2's test is named, not run); what $A_2\oplus A_2$ is (H3's map is
named, not drawn); Brandon's fork decisions (§0 T1 vs T2–T5,
reading (C) vs substrate, $U(1)$, noise, A-11 identity), which no
run-48 lane decided and this strip does not touch; G-D3b's law,
unmeasured; e2 completion, unrun. Recount 90/45/27/14/4 stands;
G-D3 OPEN; FP2 NOTDONE PARKED; G-E5 OPEN-narrowed.

## 8. Addenda from extraction children (folded after first write)

- **Wetting embedding later found, verdict unchanged.** `A2A2_EMBEDDING.md`
  subsequently located `tiers.json` and the conversion map: the star embeds
  as $k=n/3$, $|k|^2=8=q_0^2$, axis period $3\pi$ in the recorded
  orientation, so the e4 $8\pi$ box is incommensurate for that orientation;
  amplitude scaling $\alpha=8\sqrt{\varepsilon_r}=1.653279569$ at e4. This
  does not retroactively change L48-03 NOTDONE, but it sharpens §2.7: the
  original freeze tacitly assumed a same-box e4 formulation could exist.
  Any v2 must pin orientation, tier-1 alignment, interface normal, registry
  set and a commensurate box; the `tiers.json` orientation as first registry
  is a representative choice, not evidence it is wetting-minimising.
- **B-02 filter sensitivity.** Remainder sensitivity assumes a missed
  negative mode would have $f_\delta\approx1$ (lie sufficiently below
  $\sigma=-\tau$ for the logistic filter, $\delta=0.002$, to register);
  structured/symmetry-aligned orthogonality to probes/Krylov space is not
  excluded by "probability-zero"; finite-$m$ Lanczos/filter bias is not
  separately bounded beyond frozen design and controls. Strengthens H1.
- **Constrained transfer step unwritten.** Eigenvalue/count transfer
  $Q\to Q_{sym}$ uses a sup-norm multiplication-perturbation bound versus
  margin without an explicit constrained-operator Weyl/count-stability
  step; $Q_{sym}$ treated as the same hole point on tiny
  displacement/residual, not a continuation proof. Strengthens §2.2/H1.
- **Thermal protection of the pinning sign.** Under L48-09's literal
  prescription $\Theta/\lambda_p=115.5$ for $\lambda_p=0.0021637$: thermal
  displacement in that mode is much larger than one in the stated units, so
  the sign of $\lambda_p$ is not thermally protected under that
  prescription. This is prescription-bound (conversion is a choice), but it
  is the sharpest single number behind H3's "static ordering is the
  competition" concern, and it also bears on H2: a saddle whose pinning
  curvature is thermally overwhelmed may not govern a rate the way a static
  $\Delta F$ suggests.
- **Bond pricing transfer.** Hole per-sector costs/stall behaviour assumed
  transferable to bond sectors for pricing; predicted bond reps (8 classes,
  $S_3$ fixing axis 0) assumed likely enough to price, 16-sector fallback
  retained in audit. Strengthens §2.5.
