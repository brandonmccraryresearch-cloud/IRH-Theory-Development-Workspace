# PROPOSITIONS — IRH run 48 pattern-seeker (mandatory)

- Written 2026-12-12 ~07:27Z, desk only. Read: pattern-seeker agent file,
  `coord/AGENDA48.md` (incl. Amendment A1), run-47 `fp/FP_REVIEW.md`.
- Every proposition is grade **D / hypothesis, I1** until the normal
  pipeline tests it. Nothing here closes, grades, or certifies anything.
- Non-restatement: none of PS-R48-1…7 restates PS-R47-1…7 or
  PS-R47-FP1…FP8. Where a proposition touches a lane those items created
  (wetting, bond, certificate), the new content is a hidden assumption
  *inside the run-48 lane as frozen*, named explicitly per entry.
- **Substance-changed tracking (from W57/R48):** success is not kill
  rate. Each entry states the substance that would change if it survives
  its kill test (claim scope, hunted object, method validity, or
  portfolio structure). At close the lead records, per proposition,
  `substance-changed: Y/N` alongside register/park/kill; a killed
  proposition that forced a freeze amendment also counts Y.
- H-class propositions block their target lane's MET status, time-boxed
  (kill test run in-box, else parked with reason and gate lifts).

## PS-R48-1 — Sector-representative transfer needs $U$ to commute with the discretised operator, not just to preserve $V$

- **Statement:** L48-02's corrected reps table licenses running one
  sector per class only if the candidate action $U$ (signed permutations
  / half-period translations) is a unitary similarity of the full
  discretised Hessian $H$ that also maps sector projectors to sector
  projectors, $U P_s U^{-1}=P_{s'}$. Pointwise equality of the potential
  $V$ under $U$ does not imply this: the kinetic/shell part of $H$ can
  pick up phase factors under a half-period translation that $V$ never
  sees, in which case representative spectra need not equal class spectra
  even where $V$ matches exactly.
- **Perspective / domain:** representation theory of discretised
  operators; analogy: a symmetry of a potential is not automatically a
  symmetry of its quantisation on a grid.
- **Kind:** hidden axiom.
- **Target leg:** L48-02 (also relevant: L48-01, L48-01b).
- **Impact:** H — if transfer fails, a reps-only certificate certifies
  the representatives, not the classes, and L48-01's completeness lemma
  inherits the gap; the $\sim3\times$ cost saving is then bought with
  scope.
- **Angle:** hidden-axiom / form-binding (which object a restriction binds).
- **Line of reasoning:**
  1. [imported: FP_REVIEW lane 2] Single-o spectra agree to
     $\sim10^{-12}$ beyond the Klein four $(01),(23)$; the oo class
     splits. The lane as frozen searches for an action on saved
     $V=\mathrm{potential}(Q_{hole})$ mapping sectors to sectors.
  2. [derived] Spectral equality of sectors $s,s'$ follows from
     $U H U^{-1}=H$ plus $U P_s U^{-1}=P_{s'}$, or from
     $P_{s'}H P_{s'}=U(P_s H P_s)U^{-1}$ directly. Equality of $V$
     alone gives neither, because $H$ also contains the shell/kinetic
     operator and the sector decomposition is a statement about basis
     parity, not about $V$.
  3. [guess] A half-period translation acts diagonally in Fourier space
     with phases $\pm1$ per mode; whether those phases preserve each
     parity sector, or permute sectors with signs that matter for the
     preconditioner/constraint basis, is exactly what a $V$-only search
     cannot see.
- **If true, it would change:** L48-02's output from "reps table" to
  "reps table + transfer lemma"; any certificate frozen on reps alone
  before the lemma lands carries representative-only scope. Substance:
  method validity of every future certificate.
- **Cheapest test or kill check:** desk, minutes, once L48-02 names a
  candidate $U$: apply $U$ matrix-free to 2–3 random vectors in one
  single-o sector and check $\|H(Ux)-U(Hx)\|/\|Hx\|<10^{-10}$ and that
  $Ux$ lies in the claimed target sector (parity audit). Kill condition
  for this proposition: both checks pass for every class generator —
  then transfer is proved at operator level and the proposition dies
  having forced the right lemma. Failure of either check kills the
  reps-only freeze, not the lane.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-2 — The wetting kill condition is one-sided: a single registry gives an upper bound on $\sigma_{A_2A_2,D_4}$, so "inequality fails" may be inconclusive

- **Statement:** $\sigma_{A_2A_2,D_4}$ is a minimum over relative
  orientation, registry offset, and possibly incommensurate matching of
  the two crystals. A 1-D profile at one stated registry computes an
  upper bound on it. Hence if L48-03 finds
  $\sigma_{U,D_4}>\sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$ wetting is
  proved a fortiori, but if the inequality fails at that registry,
  wetting is *not* killed — a better registry could still satisfy it.
  The frozen kill condition ("fails beyond error bars $\to$ wetting
  dead") silently assumes the chosen registry attains the minimum.
- **Perspective / domain:** variational principles / interface science;
  analogy: grain-boundary energy is a minimum over misorientation, and
  one boundary plane never bounds it below.
- **Kind:** hidden axiom (variational direction).
- **Target leg:** L48-03 (also relevant: L48-10, whose object depends on
  the wetting verdict).
- **Impact:** H — it changes what a negative L48-03 result licenses:
  "wetting dead, droplet barrier stands as posed" vs "wetting undecided
  at tested registries," which is the premise L48-10 is sequenced on.
- **Angle:** variational-bound direction audit (new angle: check which
  side of an inequality a computation bounds).
- **Line of reasoning:**
  1. [imported: AGENDA48 L48-03; FP_REVIEW lane 3] Three 1-D profiles,
     orientation/registry stated for $\sigma_{A_2A_2,D_4}$; kill on
     failure beyond error bars.
  2. [derived] Any trial interface profile upper-bounds the true
     interface free energy for its boundary conditions; minimising over
     registries can only lower $\sigma_{A_2A_2,D_4}$, i.e. can only move
     the wetting inequality toward holding.
  3. [derived] Therefore the test as frozen is decisive in the
     wetting-holds direction and merely suggestive in the fails
     direction, unless registry variation is shown small against the
     failure margin. The same applies, with opposite bookkeeping, to
     orientation choice in $\sigma_{U,A_2A_2}$.
  4. [guess] Registry variation for two unrelated lattices
     ($D_4$ vs $A_2\oplus A_2$) is plausibly comparable to the margins
     this programme keeps meeting ($\sim10^{-4}$ in bulk $f$), so this
     is not a pedantic corner.
- **If true, it would change:** L48-03's verdict vocabulary and
  L48-10's sequencing premise; a failed inequality becomes PARKED with
  reopen condition "registry scan," not KILL. Substance: scope of a
  negative result that gates a heavy lane.
- **Cheapest test or kill check:** desk + the lane's own 1-D solver:
  scan $\sigma_{A_2A_2,D_4}$ over a coarse grid of registry offsets
  (and the symmetry-distinct orientations) at the frozen $\eta$,
  $\le$30 CPU-min. Kill condition for this proposition: registry spread
  $\ll$ the wetting margin in whichever direction the lane lands —
  then the single-registry kill stands and this proposition dies.
  Spread comparable to margin confirms it and forces the verdict
  rewording before L48-10 freezes.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-3 — Bulk slack (L48-04) and fluctuation correction (L48-09) are not independent corrections to the same gap

- **Statement:** L48-04 prices the one-mode truncation slack in bulk
  $f$; L48-09 prices the one-loop fluctuation correction
  $\delta\Delta f$ at $\Theta=0.25$. If the fluctuation determinant is
  evaluated around the one-mode minimiser while the slack is the shift
  to the full minimiser, the two corrections share a cross term (the
  Hessian, hence the log-det, changes as higher harmonics turn on), so
  "each separately smaller than the $2.9\times10^{-4}$ gap" does not
  imply "together smaller," and summing them double-counts part of the
  harmonic content. The lanes are scored and sequenced as parallel
  halves of H3; the correction algebra says they are one expansion
  split at an arbitrary reference point.
- **Perspective / domain:** perturbation theory / effective action;
  analogy: tree-level shift plus one-loop around the wrong vacuum.
- **Kind:** pattern (shared reference point).
- **Target leg:** L48-09 (also relevant: L48-04).
- **Impact:** M — changes how the two verdicts may be combined into a
  statement about ordering at operating noise; does not change either
  lane's internal result.
- **Angle:** cross-lane correction algebra (new).
- **Line of reasoning:**
  1. [imported: FP_REVIEW lanes 4, 9] Both lanes compare against the
     same one-mode gap; L48-09's prescription is frozen up front,
     L48-04 minimises full bulk spectrally.
  2. [derived] Writing $f_{\mathrm{full}}=f_{\mathrm{1mode}}-\text{slack}$
     and $\delta f_{\mathrm{fluct}}$ as a log-det of the Hessian at a
     chosen minimiser, $\delta f_{\mathrm{fluct}}$ evaluated at the
     one-mode and at the full minimiser differ by a term of order
     (harmonic amplitude)$\times$(Hessian shift), which is not
     controlled by either lane's error budget as frozen.
  3. [guess] With margins at $10^{-4}$ and a UV-sensitive log-det in
     $d=4$ (run-13 record), the cross term is the same order as the
     quantities being compared, not a higher-order nicety.
- **If true, it would change:** the close wording on H3's equilibrium
  half — the two lanes jointly price the gap only after a stated
  reference-point convention; otherwise each verdict travels alone.
  Substance: combinability of two lane verdicts.
- **Cheapest test or kill check:** desk estimate, $\le$30 CPU-min:
  from L48-04's full minimiser (or a one-mode amplitude shift of the
  measured slack size), estimate the Hessian eigenvalue shift in the
  lowest shells and the induced log-det change under L48-09's frozen
  cutoff. Kill condition: cross term $<10\%$ of the gap — lanes are
  independent for practical purposes and this proposition dies.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-4 — The residual floor may be multiplicity-dependent, so a floor cure on one single-o sector need not transfer to bond/rung certificates

- **Statement:** L48-05 decides floor cause (Gram/block truncation vs
  $V$-blind preconditioner) on one hole single-o sector, and its chain
  claims "certificate method exists for hole/bond/rung/e2." If the
  floor is set by near-degeneracy/clustering of the low spectrum
  (spacing of eig0 to its neighbours) rather than by solver mechanics
  alone, the cure transfers only to sectors with similar spectral
  spacing — the bond's predicted $3\oplus1$ split and any rung sector
  have different clustering, so they can stall at a different floor
  under the cured method.
- **Perspective / domain:** numerical linear algebra (LOBPCG convergence
  vs eigenvalue clustering).
- **Kind:** hidden axiom (transfer across sectors).
- **Target leg:** L48-05 (also relevant: L48-07 bond, L48-01b).
- **Impact:** M — scopes L48-05's chain claim and prices L48-07's
  certificate-method condition honestly.
- **Angle:** solver-behaviour transfer audit.
- **Line of reasoning:**
  1. [imported: FP_REVIEW lane 5] Floor at res0 $\approx2.12\times10^{-5}$
     by iteration $\sim$26, eig0 stable; site certificate converged,
     hole single-o did not, run-46 e4 site stalled with same signature.
  2. [derived] The record already contains sectors that converged and
     sectors that floored under the same solver family; whatever
     distinguishes them is a sector property (spectrum, $V$ structure),
     not only a solver property. A cure demonstrated on one floored
     sector identifies the mechanism there, not its sector-dependence.
  3. [guess] Eigenvalue spacing near eig0 is the likeliest sector
     property to control a LOBPCG floor; the bond $3$-plet is by
     construction a cluster, i.e. the worst case.
- **If true, it would change:** L48-05's success wording ("method
  exists for sectors with spacing $\ge$ tested") and L48-07's pricing
  (bond certificate may need its own floor budget). Substance: scope
  of a method claim feeding two later lanes.
- **Cheapest test or kill check:** desk log-mining, minutes, no new
  solves: tabulate, from existing run-46/47 certificate logs, per-sector
  eig0 spacing to next eigenvalue vs final residual (converged and
  floored sectors). Kill condition: no monotone relation (floored
  sectors span the same spacing range as converged ones) — floor is
  solver-side and this proposition dies. A clean separation confirms it
  and names the transfer variable before L48-05 freezes its chain.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-5 — K-B4a has a third outcome the decision audit must price: no local Noether identity, but the generator class was never the physical one

- **Statement:** L48-08/K-B4a asks for a gauge no-go proof or a found
  Noether identity $\mathcal D(E[\psi])\equiv0$ for the v94 $F$ and its
  evolution laws. A jet-space proof of absence quantifies over local,
  finite-order generators acting on $\psi$ as written. It does not
  quantify over generators that act nonlocally, through the compactified
  direction of reading (C), or after a field redefinition — yet the
  chain wording "T2 closed-negative for the v94 primitive" will be read
  downstream as closing the gauge question for the primitive tout
  court. The decision audit should therefore score three outcomes, not
  two, and the freeze should state the generator class in the theorem
  statement itself, not in a scope footnote.
- **Perspective / domain:** calculus of variations / symmetry
  classification; analogy: "no local conserved current" vs "no
  conserved charge" are different theorems.
- **Kind:** hidden axiom (quantifier scope).
- **Target leg:** L48-08 (also relevant: lead, for fork-brief wording).
- **Impact:** H — it changes what a K-B4a proof would close (T2 scope)
  and hence the decision value L48-08 is scored on; a two-outcome audit
  overstates the value of the no-go outcome.
- **Angle:** quantifier-scope audit of a desk proof lane.
- **Line of reasoning:**
  1. [imported: FP_REVIEW lane 8] Scope stated in freeze: v94 $F$ and
     evolution laws; global invariances not a kill. Chain: proved
     $\to$ T2 closed-negative for the v94 primitive, $E_6$ a label.
  2. [derived] "Global invariances not a kill" already concedes the
     generator class matters; the same concession applies to nonlocal
     and compactification-mediated generators, which reading (C)
     explicitly introduces (one direction compactified, Lorentz from
     phonons) — i.e. the programme's own surviving reading lives
     outside the jet-space quantifier.
  3. [derived] A decision audit that scores only {identity found,
     no-go proved} assigns the no-go outcome a ranking change it may
     not deliver once the third outcome is named.
- **If true, it would change:** L48-08's audit table (three outcomes),
  K-B4a's frozen statement (generator class in-statement), and the fork
  brief's T2 wording. Substance: what a desk proof closes.
- **Cheapest test or kill check:** desk, <1 CPU-h: read the K-B4a
  freeze draft's quantifiers against the three generator classes above.
  Kill condition for this proposition: the frozen statement already
  quantifies over, or explicitly excludes with ranking consequences
  priced in the audit, nonlocal/compactified/redefined generators —
  then the third outcome is already handled and this proposition dies.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-6 — The OR-routes in the implication graph share common-mode inputs, so portfolio diversification is overstated

- **Statement:** The agenda's graph treats the object routes
  (L48-03/06/10/11) and the certificate routes (L48-01/02/05) as
  alternatives whose scores add. All object routes share the same box,
  the same e4 operating point, and the same carrier discretisation; all
  certificate routes share the same certificate machinery and sector
  decomposition. A single common-mode defect (box artefact at e4, a
  sector-decomposition error) fails a whole branch at once, so the
  branch-level probability of at least one success is lower than the
  per-lane $P$ values suggest, and the drop order under window pressure
  should protect branch diversity, not just reverse-$P$ order.
- **Perspective / domain:** portfolio / reliability theory (common-cause
  failure).
- **Kind:** pattern (programme structure).
- **Target leg:** lead (also relevant: methodologist at close).
- **Impact:** M — changes drop order and mid-run re-scoring triggers;
  changes no lane's internal verdict.
- **Angle:** common-mode failure analysis of the agenda graph (new).
- **Line of reasoning:**
  1. [imported: AGENDA48] Implication graph with OR certificate/object
     routes; drop order reverse-$P$ among heavy lanes (A5).
  2. [derived] Reverse-$P$ dropping can delete an entire branch's
     cheap members while keeping expensive members of the other branch,
     if $P$ correlates within branch — which shared inputs make likely.
  3. [guess] The cheapest insurance is sequencing: one object-route
     result (L48-06) and one certificate-route result (L48-01/02)
     before any second heavy spend in either branch — largely already
     the schedule, but as accident, not as a stated invariant that
     survives re-planning.
- **If true, it would change:** the stated drop rule (protect one lane
  per branch) and the fork-adverse re-score trigger (add common-mode
  failure of a branch as a re-score event). Substance: portfolio
  structure, tracked as substance-changed if the drop rule is amended.
- **Cheapest test or kill check:** desk, minutes: build the
  lane $\times$ shared-input incidence matrix from AGENDA48 freezes and
  check whether reverse-$P$ drop order ever removes a whole branch
  before its first result. Kill condition: it cannot, under the frozen
  windows — proposition dies as already-handled.
- **Status:** CONJECTURE. **Grade note:** D/I1.

## PS-R48-7 — A symmetric bond point of index 4 does not govern the bond family: an asymmetric index-1 saddle can bifurcate from it

- **Statement:** L48-07 tests the pinning census at the bond: index 4,
  oeee split $3\oplus1$. But a symmetric stationary point with three
  pinning-negative directions is a point the dynamics leaves; the
  governing transition state of the bond family, if any, is generically
  an asymmetric index-1 saddle reached by descending one pinning
  direction and re-converging — the census can be confirmed at the bond
  while the rate-relevant saddle sits off-centring, unsearched. (New
  content beyond PS-R47-2, which predicted the symmetric-point index;
  this is about what confirming it does not settle.)
- **Perspective / domain:** bifurcation theory / transition-state
  search; analogy: a symmetric hilltop's index does not locate the
  passes around it.
- **Kind:** new question.
- **Target leg:** L48-07 (also relevant: L48-11 two-centre, proposer B).
- **Impact:** M — scopes what a bond confirmation licenses about
  G-D3a's saddle hunt; suggests a cheap seed the two-centre search does
  not cover (single droplet, off-centring, not two half-droplets).
- **Angle:** symmetry-breaking of the envelope (new).
- **Line of reasoning:**
  1. [imported: FP_REVIEW lane 7; PS-R47-2 disposition] Bond index
     $\ne4$ or split $\ne3\oplus1$ falsifies the census; confirmation
     strengthens the hole index-1 reading.
  2. [derived] Confirmation is a statement about the symmetric point.
     With three negative pinning directions, nearby asymmetric
     stationary points are the generic expectation (pitchfork-type
     bifurcations along each negative direction, coupled by the
     stabiliser), and an index-1 member of that family would be a
     G-D3a candidate outside every current seed family: not hole, not
     site, not two-centre.
  3. [guess] If such a saddle exists below the hole $\Delta F$, the
     certified hole saddle — when it comes — again governs the wrong
     rate, by a mechanism disjoint from wetting (L48-03) and interface
     (L48-06) routes.
- **If true, it would change:** L48-07's chain wording and adds an
  off-centring single-droplet seed to the non-droplet slot, cheaper
  than L48-11's two-centre search. Substance: hunted object.
- **Cheapest test or kill check:** one e4 search seeded from the bond
  profile displaced along a single pinning direction (offset
  $\sim$quarter period), RETURNS-style distance check against
  hole/site/bond families; priced at measured search rates
  ($\ge$42 CPU-min class), one-sided like L48-11. Kill condition:
  returns to a known family modulo symmetry — that seed's alternative
  dead (proposition weakened, not killed in full; a second displacement
  magnitude is the named follow-up before parking).
- **Status:** CONJECTURE. **Grade note:** D/I1.

## Tally and substance-changed ledger (to be completed at close)

| ID | Impact | Target | Substance that would change | Disposition | substance-changed |
|---|---|---|---|---|---|
| PS-R48-1 | H | L48-02 | certificate method validity | — | — |
| PS-R48-2 | H | L48-03 | scope of wetting negative; L48-10 premise | — | — |
| PS-R48-3 | M | L48-09 | combinability of L48-04+L48-09 verdicts | — | — |
| PS-R48-4 | M | L48-05 | transfer scope of floor cure | — | — |
| PS-R48-5 | H | L48-08 | what K-B4a closes (T2 scope) | — | — |
| PS-R48-6 | M | lead | drop rule / branch diversity | — | — |
| PS-R48-7 | M | L48-07 | hunted saddle object | — | — |

7 propositions: H 3 (PS-R48-1, 2, 5), M 4. Each target leg answers in
writing (ADOPT-AND-TEST / KILL-TEST RUN / REBUT); H kill tests run
in-box or the proposition parks with reason and the MET gate lifts.
