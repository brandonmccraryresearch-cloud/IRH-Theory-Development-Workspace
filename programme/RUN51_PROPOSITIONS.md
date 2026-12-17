# IRH run 51 — PROPOSITIONS (pattern-seeker, at launch, before any desk lane freeze)

Written 2026-12-16 ~11:03Z. Inputs read: `pattern-seeker.md`, `FREEZE51.md`,
`AGENDA51.md` (incl. collaborator fold-ins adopted in FREEZE51), search-map head;
shared board identified (sha256
`62d947dd08a6985f249579044b1583ee916c7f48ce5cfd5f7178b1810359b2a6`, 208 lines).

**Invariants (unchanged):** recount **90/45/27/14/4**; **G-D3 OPEN**; identity
language capped at **"candidate"**; $\Theta$ a free bath parameter,
fitted-labelled, not derived; $E_6$ a label. No proposition below is a
deliverable verdict, closes a gap, or moves the recount. **Every proposition
is grade D / hypothesis** until the normal pipeline (specialist → verifier →
grader) tests it. Novelty is claimed only as the stated delta against the
freeze machinery (FREEZE51 + AGENDA51 as amended); the grader assigns AR/NO
tags — several entries may honestly tag AR if the grader reads the delta as
already implicit, and that tagging is not pre-empted here.

**H-gate rule (binding, FREEZE51 team table):** an open H-class proposition
blocks its target lane's status change to MET. Time-box: the cheapest kill
test is run **by the next run-window boundary after disposition** (run windows
02/06/10/14/18/22Z), or the proposition is parked with a reason and the gate
lifts — it cannot block forever. Target leg answers in writing
(ADOPT-AND-TEST / KILL-TEST RUN / REBUT with concrete reason); silence,
"obvious", and bare "out of scope" are not answers.

Count: **8 propositions — 4 H, 4 M, 0 L.**

---

## PS-R51-1 — Local rank is not codimension in the tolerance box (curvature/fold gap)
- **Statement:** The L51-01 Jacobian-rank exhibit is a statement about the
  tangent space at one point; the codimension claim is about the image of the
  observable map over a finite tolerance box. If the observable map folds or
  curves appreciably across that box, local codimension $\ge1$ and
  box-level codimension can disagree in either direction.
- **Perspective / domain:** differential geometry of maps; linearisation vs
  image of a neighbourhood (fold/caustic picture).
- **Kind:** hidden axiom.
- **Target leg:** L51-01 (P1). Also relevant: L51-03 (codimension clause wording).
- **Impact / class:** **H** — if true at the frozen tolerances, a MET(a)
  wording ("codimension $\ge1$ shown by rank") overstates what the exhibit
  shows, and a MET(b) codim-0 reading could equally be a fold artefact.
- **Angle:** hidden-axiom audit of plan/reading (productive angle).
- **Novelty delta vs freeze machinery:** FREEZE51/AGENDA51 L51-01 (iii) freezes
  the rank exhibit and (iv) freezes per-component tolerances and a fit norm,
  and the collaborator fold-ins add the affine-shift and 2-point
  $\mathcal R$ tests — but nothing in the freeze connects (iii) to (iv):
  no second-order/curvature quantity, no evaluation of the observable map at
  displaced points in the tolerance box, no fold check. The delta is exactly
  that missing link.
- **Line of reasoning:**
  1. [derived] Rank of $D\Phi$ at a point bounds the dimension of the image
     of a sufficiently small neighbourhood, with "sufficiently small"
     controlled by second derivatives of $\Phi$ — a quantity the freeze
     never asks for.
  2. [imported: AGENDA51 L51-01] The tolerance box is set by an error budget,
     not by the linearisation radius; the two scales are unrelated a priori.
  3. [guess] Amplitude-model observable maps with ratio-type components
     ($\mathcal R$, wedge ratio) are exactly where curvature across a box is
     plausibly non-negligible, because ratios curve where their denominators
     move.
- **If true, it would change:** L51-01 MET(a)/(b) wording and the run-52
  compute design (the compute would need a box-level, not point-level,
  prediction); L51-03's codimension clause inherits the correction.
- **Cheapest kill test:** desk, in the same stated amplitude model as the
  rank exhibit: evaluate the observable map at the IRH point displaced by
  $\pm$ one tolerance unit along each fit-parameter axis (and along the
  smallest-singular-value direction), and report the deviation of each
  held-out component from its linear prediction, in tolerance units.
  Expected outcomes: deviations $\ll1$ tolerance unit everywhere ⇒
  proposition killed for this box, rank wording stands; any deviation
  $\gtrsim1$ ⇒ MET wording must be box-qualified before freeze of the
  compute. Cost: desk arithmetic on an already-built map, $\le$1 CPU-min,
  no heavy lock.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.
- **H-gate:** open ⇒ blocks L51-01 MET; kill test by next window boundary
  after disposition or parked/gate lifts.

## PS-R51-2 — Discrete vacuum degeneracy is not a continuous internal space (zero-mode count)
- **Statement:** Phase-locking minima of the promoted amplitudes $A_j$ may
  form a discrete set related by the point group / lattice translations,
  with no continuous zero mode beyond those already present in $\psi$. In
  that case $\mathbb C^{12}$ supplies a finite vacuum label, not a continuous
  internal space in which $E_6$ (or a gauge variable) can live — and a
  "rigid ratio" read off one minimum is a selection fact, not dynamics.
- **Perspective / domain:** symmetry breaking; Goldstone counting vs discrete
  degeneracy (Ising-like vs XY-like order).
- **Kind:** invariant / new question.
- **Target leg:** L51-04C (P2). Also relevant: L51-04S (same shared object,
  separately scored), L51-02.
- **Impact / class:** **H** — MET-substance for 04C is defined by "phase
  dynamics with a rigid ratio the scalar sector cannot state"; if the phase
  sector is discrete-degenerate only, that band can be met in letter while
  the internal-space conclusion it feeds ($E_6$ variable / gauge revisit)
  does not follow.
- **Angle:** invariant/symmetry counting (new angle for this programme:
  zero-mode census as an identity discriminator).
- **Novelty delta vs freeze machinery:** AGENDA51 L51-04 freezes freedom
  count, phase-locking minima, defect-charge map under projection, and one
  rigid quantity; FREEZE51 adopts the rank-8 phase-locking / SNF owed-audit
  gate. Neither asks for the **dimension of the minima set** or a Hessian
  zero-mode count at the operating point, nor distinguishes continuous
  degeneracy from a finite orbit. The delta is that census and the
  wording consequence attached to each outcome.
- **Line of reasoning:**
  1. [derived] A continuous internal variable requires a continuous family
     of physically distinct configurations (or a field taking values in a
     continuous space with its own dynamics); a finite set of minima gives
     a discrete label.
  2. [imported: AGENDA51 L51-04] The 12 amplitudes are shell amplitudes of a
     real field; translations and point-group operations already act on
     their phases, so part of any minima orbit is redundancy, not new
     physics — the quotient in the freeze is "triality-covariant" but its
     effect on the minima set is not an asked-for output.
  3. [guess] Phase-locking terms in amplitude equations generically lock
     relative phases to discrete values; the burden is to exhibit a
     surviving continuous phase, not assume one.
- **If true, it would change:** 04C/04S MET-substance interpretation and the
  $E_6$-promoted-or-retired fork; a discrete-only result is closer to the
  KILL (re-description) side than the current band text suggests, and the
  scorecard should say so before results, not after.
- **Cheapest kill test:** desk, from the same amplitude equations the leg
  derives for phase-locking minima: Hessian of the amplitude free energy at
  the operating-point minimum; count zero (or symmetry-explained) modes
  after quotienting translations/point group, and state the cardinality /
  dimension of the minima set. Expected outcomes: an unexplained continuous
  zero mode ⇒ proposition killed, continuous internal space is statable;
  none ⇒ band wording must be split (discrete-label outcome named in
  advance). Cost: desk linear algebra on a $24\times24$ real Hessian,
  $\le$1 CPU-min.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.
- **H-gate:** open ⇒ blocks L51-04C MET-substance; kill test by next window
  boundary after disposition or parked/gate lifts. (04S answers separately
  if the lead registers it there; one owner named here to avoid double-count.)

## PS-R51-3 — Point-group invariance may project the $\theta$ coefficient to trivial
- **Statement:** A candidate defect $\theta$-term's coefficient must be
  invariant under the point-group action on Burgers vectors (and under
  triality, if invoked). The invariant subspace of the candidate pairing may
  be zero, or may force the quantised value to a generic-medium value —
  either way the term dies or de-identifies for a symmetry reason that
  single-valuedness alone never sees.
- **Perspective / domain:** representation theory; invariant bilinear forms
  under a finite group action.
- **Kind:** symmetry / hidden axiom.
- **Target leg:** L51-02 (P3). Also relevant: L51-04S.
- **Impact / class:** **H** — L51-02 MET-positive requires a forced value
  non-generic vs $D_4$ PFC (FREEZE51 duet-2 fold-in); an invariance
  projection is a distinct route to "forced but generic" or "forced to
  zero" that the current KILL band (total derivative / continuous
  coefficient) does not name.
- **Angle:** symmetry/invariant counting (under-tried angle; cf. PS-R51-2).
- **Novelty delta vs freeze machinery:** FREEZE51 adopts
  $\pi_4(SO(4))$ genericity, codimension/linking, periodicity-vs-pinning,
  and the YM wording cap; AGENDA51 L51-02 freezes charge-group typing
  (semidirect structure), quantisation from single-valuedness, and composite
  defects. None imposes point-group/triality invariance on the coefficient
  as a separate check with its own outcome wording. The delta is that
  projection computation.
- **Line of reasoning:**
  1. [derived] A term in the action of a $D_4$-symmetric medium must be a
     scalar under the medium's symmetry group; a pairing of vector-valued
     charges contributes only through its invariant part.
  2. [imported: AGENDA51 L51-02] Burgers vectors are vector-valued and the
     charge group is abelian $\times$ point group semidirect — so the
     action on charges is already in the lane; applying it to the
     coefficient is one further step, currently unasked.
  3. [guess] For root-lattice charge sets, invariant antisymmetric pairings
     are scarce; scarcity is exactly what would make a survivor
     interesting and a projection-to-zero decisive.
- **If true, it would change:** L51-02 band structure (a third kill route,
  named in advance) and prevents a MET-positive that is generic-by-symmetry
  from being read as identity evidence.
- **Cheapest kill test:** desk: write the candidate pairing as a matrix on
  the charge lattice basis the leg already types, average/project under the
  point-group action (finite group, exact rational arithmetic), report the
  dimension of the invariant subspace and the forced values on it.
  Expected outcomes: invariant subspace contains a non-generic forced value
  ⇒ proposition killed; subspace zero or generic-only ⇒ KILL/wording cap
  by symmetry. Cost: desk, $\le$1 CPU-min.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.
- **H-gate:** open ⇒ blocks L51-02 MET-positive; kill test by next window
  boundary after disposition or parked/gate lifts.

## PS-R51-4 — Box–lattice commensurability is a shared systematic across 05/06/07
- **Statement:** If the box sizes used by L51-05 (spread across $\ge3$ boxes),
  L51-06 (banked box) and L51-07 (centroid) are all commensurate with the
  $D_4$ lattice periods at small-denominator ratios, the three lanes share
  one systematic: commensurate boxes preferentially accommodate the e4 hole
  centring, so a small measured spread (05), banked spectra (06) and a
  centroid verdict (07) are not three independent confirmations but one
  box-choice seen three times.
- **Perspective / domain:** cross-leg bookkeeping; commensurability /
  finite-size artefacts in periodic simulation.
- **Kind:** pattern / hidden axiom.
- **Target leg:** L51-05 (P4). Also relevant: L51-06, L51-07 (same proposer,
  serial — the answer must still be written per lane).
- **Impact / class:** **H** — L51-05 MET is "measured spread $<0.025$ with
  scaling form confirmed"; if every box in the spread is commensurate, the
  spread measures box-to-box variation within one commensurability class
  and the scaling-form confirmation is weaker than the band states.
- **Angle:** cross-leg / cross-wave bookkeeping (productive angle).
- **Novelty delta vs freeze machinery:** AGENDA51 §4 notes the shared
  hole-centring code family and FREEZE51 adopts the box $d$/normalisation
  freeze (duet-1/E-3: $d,(L_i),(N_i),V$ printed before W-A). Printing the
  box is not auditing its commensurability class, and no lane is asked
  whether its boxes span more than one class or what an incommensurate /
  rotated box would do to the verdict. The delta is the class audit plus a
  pre-registered wording consequence.
- **Line of reasoning:**
  1. [derived] A periodic box admits only wavevectors on its reciprocal
     grid; a lattice whose shell wavevectors sit exactly on that grid is
     accommodated without strain, one that does not is strained or
     incommensurate — centring energetics differ between the two cases.
  2. [imported: AGENDA51 §4] 05/06/07 share the hole-centring code family;
     shared code plus shared box class means correlated, not independent,
     systematics.
  3. [guess] Box sizes chosen as round multiples of a period (the natural
     desk choice) land in the commensurate class by construction, so the
     audit is likely to find a single class unless deliberately varied.
- **If true, it would change:** L51-05 MET wording (spread within a
  commensurability class), the independence language available at close
  for 05+06+07 jointly, and possibly one box choice before W-A heavy spend.
- **Cheapest kill test:** desk, once P4 prints $(L_i)$ per FREEZE51 duet-1:
  tabulate each lane's box lengths against the $D_4$ periods, reduce the
  ratios, and state the commensurability class of each box. Expected
  outcomes: boxes span $\ge2$ classes (or a deliberately strained box is
  included) ⇒ proposition killed as stated; single class everywhere ⇒
  either one box is changed before its window or MET wording is
  class-qualified in the freeze. Cost: desk arithmetic, $\le$1 CPU-min,
  no heavy lock. (This test consumes the duet-1 printout; it does not
  duplicate it.)
- **Status:** HEURISTIC. **Grade note:** D / hypothesis.
- **H-gate:** open ⇒ blocks L51-05 MET; kill test by next window boundary
  after disposition or parked/gate lifts. Note the test is desk-cheap and
  should in practice land before W-A, well inside the box.

## PS-R51-5 — The candidate-space list has an unlisted cell: identity in the coarse-graining map
- **Statement:** L51-03's enumeration (selection principle, measure/initial
  data, boundary data, quantization, non-equilibrium primitive) classifies
  by where a candidate sits in the dynamics; it omits the cell where
  identity lives in the **coarse-graining / observable map itself** — which
  combinations of substrate variables are the physical observables, with a
  rigid structure (e.g. a forced operator algebra or selection rule on
  observables) that a generic $D_4$ PFC with the same statics does not have.
- **Perspective / domain:** reformulation; type-matrix / missing-cell audit
  of an enumeration.
- **Kind:** reformulation / new question.
- **Target leg:** L51-03 (P1). Also relevant: L51-01 (comparator class $G_K$
  is defined on dynamics; an observable-map difference may sit outside it).
- **Impact / class:** **M** — changes the enumeration's exhaustiveness claim
  and where identity spend can go; does not by itself move a grade.
- **Angle:** hidden-axiom audit of plan/reading (productive).
- **Novelty delta vs freeze machinery:** AGENDA51 L51-03 freezes the class
  list and requires owners/kill tests or explicit opens; FREEZE51 adds only
  the comparator-sealing order. No type-matrix (coefficient / state /
  dynamics / topology / boundary / observable-map) cross-check of the list
  is frozen, and the observable-map cell is not named. The delta is the
  matrix and the named cell — if the leg shows the cell reduces to a listed
  class, that reduction is itself the answer and should be written down.
- **Line of reasoning:**
  1. [derived] Two theories with identical statics and dynamics on a shared
     variable can still differ in which further observables exist and what
     algebra they obey; that difference is not a coefficient, state, or
     boundary condition.
  2. [imported: AGENDA51 L51-03] The programme has already been bitten by
     class-list incompleteness (three ranked classes, two dead, no
     exhaustiveness argument) — the repair should not reintroduce it one
     level up.
  3. [guess] Reading (C) talk of defect variables is, in part, an
     observable-map claim wearing dynamics language; naming the cell may
     re-aim part of 04C's rigid-quantity search.
- **If true, it would change:** L51-03 MET wording ("exhaustive-or-open"
  must cover the cell or record the reduction) and gives the ToE text a
  clause that survives a codimension-0 outcome.
- **Cheapest kill test:** desk: build the type-matrix, map each frozen class
  to its cell(s), and either (a) exhibit the reduction of the
  observable-map cell to a listed class in two or three sentences with the
  map written, or (b) add the cell with owner + kill test, or (c) record it
  explicitly open with a reason. Any of (a)–(c) settles the proposition;
  silence leaves the exhaustiveness claim unsupported. Cost: desk,
  $\le$1 CPU-min.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.

## PS-R51-6 — Count agreement is not subspace agreement (second-engine predicate)
- **Statement:** L51-08's engines can agree on the negative-eigenvalue count
  while disagreeing on the near-zero eigenspace itself (the index-1
  direction governance actually follows). A predicate that only compares
  counts certifies less than the G-D3a wording reuse will ask of it.
- **Perspective / domain:** test design / controls; subspace angles
  (principal angles between eigenspaces).
- **Kind:** new question / hidden axiom.
- **Target leg:** L51-08 (P4).
- **Impact / class:** **M** — changes the predicate design and what
  "agreement" may be quoted as; agreement already "upgrades nothing"
  (AGENDA51), so this bounds a future over-read rather than a current claim.
- **Angle:** test design / controls (productive, small sample).
- **Novelty delta vs freeze machinery:** AGENDA51 L51-08 freezes planted
  disagreements on counts, a near-threshold mode at the margin-10 boundary,
  and RETURNS as counts + agree/disagree flag; FREEZE51 adds the clustered
  near-zero Goldstone plant. No plant has equal counts with a rotated
  near-zero subspace, and no subspace-angle quantity is in RETURNS. The
  delta is that plant and quantity.
- **Line of reasoning:**
  1. [derived] Eigenvalue counts are integer invariants insensitive to
     eigenvector rotation within a near-degenerate cluster; saddle-following
     and centring verdicts are not.
  2. [imported: FREEZE51 fold-in 3.6] A clustered near-zero Goldstone plant
     is already adopted — clusters are precisely where count-agreement and
     subspace-agreement come apart cheapest.
  3. [guess] Shift-invert and contour methods disagree on vectors before
     they disagree on counts near a cluster, so the plant is likely to be
     discriminating rather than decorative.
- **If true, it would change:** L51-08 predicate/RETURNS (add principal-angle
  or overlap quantity with a frozen threshold) and the close wording for
  the first rep.
- **Cheapest kill test:** desk/synthetic: one planted spectrum with known
  count and a known rotation of the near-zero subspace between two
  synthetic "engine outputs"; check whether the frozen predicate flags it.
  Expected outcomes: predicate flags it ⇒ proposition killed (predicate
  already sees subspaces); predicate passes it ⇒ add the angle quantity
  before heavy spend, or record count-only scope in the freeze. Cost:
  synthetic linear algebra, $\le$1 CPU-min, no heavy lock.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.

## PS-R51-7 — $\Theta_c(\eta)$ may be hysteretic: bisection assumes a function
- **Statement:** The amplitude level $A(\Theta,\eta)$ whose crossing defines
  $\Theta_c$ may depend on continuation direction / initial condition
  (metastable branch), so $\Theta_c(\eta)$ is not a single-valued function
  and bisection converges to a branch-dependent crossing. Monotonicity
  checks along one continuation path cannot detect this.
- **Perspective / domain:** dynamics / bifurcation; hysteresis in
  noise-driven pattern formation.
- **Kind:** hidden axiom.
- **Target leg:** L51-06 (P4), leg $\Theta_c$ only. Also relevant: none —
  leg N and the prefactor consumer are untouched by this proposition.
- **Impact / class:** **M** — changes the frozen protocol (initialisation
  and sweep direction become part of the definition) and the curve's
  quotable meaning; raw $\Theta_c$ remains permanently
  non-discriminating either way, so no identity language is at stake.
- **Angle:** dynamics/bifurcation reading of a measurement protocol (new
  angle for this programme).
- **Novelty delta vs freeze machinery:** AGENDA51 leg $\Theta_c$ freezes
  box/window/seeds/grid/interpolation/tolerance, monotonicity of
  $A(\Theta,\eta)$, smallest-crossing bias, $A_0$ definition, $1/2$-level
  sensitivity, and bisection pricing. It does not freeze initialisation
  branch or sweep direction, and no up-vs-down or two-initialisation check
  is in the protocol. The delta is exactly that check and its wording
  consequence.
- **Line of reasoning:**
  1. [derived] Bisection prices and converges for a single-valued monotone
     crossing; a hysteretic observable has two crossings and bisection
     silently picks the branch it started on.
  2. [imported: AGENDA51 L51-06] The protocol already worries about
     smallest-crossing bias from noise — branch dependence is the same
     family of artefact at larger amplitude, currently unchecked.
  3. [guess] Near onset ($\eta$ wedge), pattern amplitude under noise is
     where metastability is most plausible; one $\eta$ point suffices for
     a first test.
- **If true, it would change:** leg $\Theta_c$ protocol freeze (branch and
  direction named in the definition, or hysteresis width reported as part
  of the curve) before any window is spent on the grid.
- **Cheapest kill test:** desk-priced, coarse: at one $\eta$ near the
  crossing, evaluate $A$ at one $\Theta$ from two initialisations
  (ordered vs disordered start) at the coarsest frozen resolution, inside
  an already-claimed window's measured first chunk — not a new heavy claim.
  Expected outcomes: agreement within the frozen tolerance ⇒ proposition
  killed at that $\eta$ (recorded as one-point, not general); disagreement
  beyond tolerance ⇒ protocol must name branch/direction before the curve
  freezes. Cost: bounded by the first-chunk measurement already frozen;
  the desk part (naming the test in the freeze) is $\le$1 CPU-min.
- **Status:** CONJECTURE. **Grade note:** D / hypothesis.

## PS-R51-8 — Score calibration is confounded by desk-vs-heavy and lane age
- **Statement:** In M51-10's retro-test, filed $P$ may separate decisive
  from non-decisive lanes only because $P$ encodes cost (desk lanes are
  cheaper and more often decisive) and because older lanes have had more
  chances to resolve. Unstratified Brier/log scores would then certify the
  cost term, not predictive power, and $P$-based sequencing would inherit
  the confound.
- **Perspective / domain:** statistics; confounding / Simpson-type reversal
  in a calibration audit.
- **Kind:** pattern / hidden axiom.
- **Target leg:** M51-10 (non-lead, non-proposer hand). Also relevant:
  grader (novelty/calibration wording at adjudication).
- **Impact / class:** **M** — changes what M51-10 may conclude and whether
  run-52 sequencing may cite $P$; no lane verdict in run 51 moves.
- **Angle:** cross-leg bookkeeping / meta-pattern (productive).
- **Novelty delta vs freeze machinery:** AGENDA51 M51-10 freezes the
  retro-test, conditional-$P$ labelling audit, and threshold sensitivity;
  FREEZE51 adopts band-probability Brier + log score beside the
  $P$-separation test. Neither stratifies by desk/heavy or by obstruction
  age, and no within-stratum separation is required before a calibration
  claim. The delta is the stratification requirement.
- **Line of reasoning:**
  1. [derived] $P$ contains $C$ in the denominator and $C$ contains lock
     hours; desk lanes ($h_{\rm lock}=0$) systematically score higher, so
     any desk/heavy difference in decisiveness leaks into $P$-separation.
  2. [imported: AGENDA51 §1, §3 age table] Lane ages 1–2+ are printed in
     the agenda precisely because age predicts resolution pressure; the
     same variable is a calibration confound.
  3. [guess] Within-stratum separation will be materially weaker than
     pooled separation; if it is not, that is a genuinely stronger
     calibration result and worth having on record.
- **If true, it would change:** M51-10's conclusion wording (pooled vs
  within-stratum) and the run-52 re-denomination question it feeds.
- **Cheapest kill test:** desk: recompute the separation and Brier/log
  scores within desk and heavy strata and within age strata, from the
  same filed values M51-10 already collects. Expected outcomes:
  within-stratum separation comparable to pooled ⇒ proposition killed,
  calibration claim strengthened; separation collapses within strata ⇒
  pooled claim must not be quoted. Cost: desk arithmetic on filed numbers,
  $\le$1 CPU-min.
- **Status:** HEURISTIC. **Grade note:** D / hypothesis.

---

## Notes for the lead
- No proposition above restates a FREEZE51-adopted collaborator item; each
  states its delta against that machinery for AR/NO tagging (FP7). If the
  grader tags any entry AR, the counterfactual line should name the freeze
  text that already contains the kill condition.
- H entries: PS-R51-1 (L51-01), PS-R51-2 (L51-04C), PS-R51-3 (L51-02),
  PS-R51-4 (L51-05). Each blocks only its named target's MET, time-boxed
  as stated at the head of this file.
- Quick checks run by pattern-seeker: none beyond reading; all kill tests
  above are priced $\le$1 CPU-min / desk or inside an already-frozen first
  chunk, and none was run here — statuses are CONJECTURE/HEURISTIC, grade D.
- Nothing here certifies, grades, or closes anything; dispositions
  (register / park / kill) and target-leg answers are the lead's and legs'.
