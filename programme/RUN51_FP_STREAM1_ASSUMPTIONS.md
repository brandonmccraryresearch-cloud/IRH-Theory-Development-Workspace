# STREAM 1 — Assumptions re-derivation, IRH run-51 FP close review

Independent hand, **C/I1 at most** throughout. This stream re-derives the
load-bearing assumptions behind the adjudicated verdicts in
`adj/ADJUDICATION51.md` (3718e260). It **never changes a verdict, grade, or
the recount** (90/45/27/14/4; G-D3 OPEN; identity "candidate"; $\Theta$ free
bath parameter, fitted-labelled; $E_6$ a label). Corrections, if any are
accepted, go through the corrections log / run-52 freeze, not here.
Light desk checks only; no heavy lock taken; small arithmetic in python3,
threads pinned 1.

Inputs read: `coord/STATE.md`, `FREEZE51.md`, `PAUSED51.md`, `WINDOWS51.md`,
`WD_REPORT51.md`, `adj/ADJUDICATION51.md`, `adj/VERIFIER51.md`,
`coord/PROPOSITIONS.md`, `coord/PS_ANSWERS.md`; dragon_swarm rule 8 skimmed;
lane reports/EXP files consulted where an assumption's definition had to be
located (REPORT_5101–5108, EXP-5105/06/07/08 + amendments, SEAL51.md,
COMPARATOR51_FROZEN_FIRST.md, AGENDA51 lane text).

## Classification and severity

For each assumption: **[checked]** = verified in the run-51 record itself;
**[inherited]** = taken from prior runs/literature/asserted F-fields, not
re-checked here; **[built-in]** = true (or nearly true) by construction of
the instrument, band, comparator, sector, box, or search design — the
wave-64 lesson (a surviving family was built into the engine, so its
survival was not evidence); **[undefined]** = the term/criterion/scope is
not stipulated in the record at a precision that would let a second hand
recompute the verdict boundary.

Severity: **S1** = if false, the adjudicated verdict (or its quotable scope)
flips; **S2** = verdict stands but the natural run-52 successor spend is
mis-aimed or a quotable number is wrong; **S3** = wording/record debt only.

## Cross-cutting assumptions (all lanes)

1. **Same-model checking [built-in, S2].** Proposer, mechanical checker,
   verifier, grader are same-model I1; the verifier's plants validate
   arithmetic/grep consistency, explicitly not the underlying computations
   or desk derivations (VERIFIER51 §5). Every "verified" in run 51 means
   "record-consistent at I1". This caps all verdicts at C/I1 — correctly
   applied — but it also means a shared misconception (e.g. a wrong
   operator definition copied into every script) passes every check.
2. **Banked objects [inherited, S1 for heavy lanes].** The 8$\pi$ hole/bond
   fields, $dF$ values (87.61641959266794 / 87.703076848047), the
   $A$-operator construction, parity-sector restriction machinery, and
   $(r,m)=(-2.4,-52/75)$ are inherited from runs 47–50. Run 51 checks
   reproduction of $dF$ from the banked field, not that the banked field
   is the right stationary point of the right functional. The one time
   this bit — wrong bond object, $dF$ 242.873 — it was caught by a $dF$
   assertion, i.e. by the inherited number, not by an independent typing.
   A systematically mistyped banked object would propagate identically
   into 05/06/07/08 and look like cross-lane agreement.
3. **Commensurate box [built-in, S1 for unscoped readings].** Every heavy
   lane ran at $L/\pi\in\{8,10,12\}$, one commensurability class,
   $q^*=q_0$ forced at the shell peak (PS-R51-4, confirmed in part, H
   still blocking). The box accommodates the $D_4$ lattice and the e4
   centring without strain *by construction*; small spread (05), banked
   spectra (06), centroid behaviour (07) are one box choice seen three
   times, not three confirmations. Adjudication scopes this correctly;
   the assumption to flag is that run-52 planning does not silently
   re-inflate them.
4. **Caps as verdicts [built-in, S2].** Several outcomes are statements
   about frozen caps (gad cpu_cap, window length, probe budget), not
   about the physics object. That is legitimate when named (NOTDONE,
   KILL-by-pricing-of-a-design) and dangerous only if quoted without the
   cap. Each lane below names its cap-dependence.

---

## L51-01 — MET(a) in form only + NO A-PRIORI TUPLE seal

Verdict rests on: predicted codim $N-K_{\rm eff}=4-2=2\ge1$ in form;
sealing executed, content empty; compute/compression/ToE routing blocked.

- **Both fallbacks together flip it [checked arithmetic, S1].**
  Adjudication notes codim 1 survives *either* the $\mathcal R$/eig
  dependence ($N_{\rm eff}=3$) *or* $K_{\rm eff}=3$ (mean pinned, no linear
  term). Re-derived: $3-3=0$. If both live fallbacks hold simultaneously,
  MET(a) codim $\ge1$ fails and the lane is MET(b)-shaped (codim 0) —
  the opposite fork-race reading. The two fallbacks are not independent
  in an obvious way: both are statements about the same observable map /
  protocol, and no in-record argument excludes their conjunction. The
  "margin" wording ("codim 1 survives either") is true and weaker than
  it reads.
- **Proxy observable map [built-in, S1].** Rank 2, fit-pair minor 0.0245,
  and the PS-R51-1 curvature deviation 0.023 tol units are computed in a
  stated amplitude model whose observable functional forms are "asserted,
  F-fields; calibrated at $(0,0)$ to banked values". A map calibrated to
  the banked point with asserted ratio-type forms will generically have
  full rank and small curvature near that point; the exhibit therefore
  tests the proxy, and only by an unstated proxy≈full-solver assumption
  the real map. Adjudication already makes the full-solver repeat a
  compute-freeze condition — correct — but MET(a)-in-form should be read
  as "form + proxy", not "form + map".
- **$G_K$ concession scope [inherited/asserted, S1].** "No violating term
  exhibited in the filed scalar sector" is a record-scope assertion
  (F-fields), and $G_K$ itself is stipulated with $K$ polynomial degree
  $\le3$ and $V$ "analytic (cubic+quartic truncation as filed; higher
  terms counted if admitted)". Whether the filed sector is complete —
  i.e. whether an unfiled primitive term exists — is exactly what the
  concession cannot check. If a violating term is later exhibited, the
  concession is superseded (recorded), and with it the compression
  reframing. Also **[undefined]**: "analytic" $V$ with a truncation
  convention leaves the coefficient count $K_{\rm eff}$ dependent on
  which higher terms are "admitted"; the counting rule for admission is
  not stipulated.
- **Matched-mean protocol [built-in, S2].** $K_{\rm eff}=2$ via affine
  shift holds because the frozen comparator declares mean $m$ a matched
  protocol parameter and the linear term its Lagrange multiplier. That is
  a stipulation about which protocol is *the* protocol; a protocol
  pinning $m=0$ (the record's own caveat) restores $K_{\rm eff}=3$. The
  physical question — which protocol the substrate/bath actually
  realises — is not asked in-lane. $t$ is gauge *relative to the chosen
  instrument*.
- **Tolerances as $\sigma$ [undefined, S2].** Tolerances are mostly
  asserted systematic allowances (F-fields), yet the fit norm treats them
  as Gaussian $1\sigma$ units in a $\chi^2$ with dof $=N-K_{\rm eff}$ and
  a 99.7% rejection point. No in-record argument makes a systematic
  allowance a standard deviation, nor the four components independent
  (they share box, solver, banked fields). The $\chi^2$ boundary is a
  convention; membership accept/reject near 11.83 would be
  convention-driven. Caps that "re-open rather than widen" mitigate but
  do not define the distribution.
- **Seal scope [undefined in unsealed record, S2].** NO A-PRIORI TUPLE is
  "no tuple … exists in the record searched (scope … inside the sealed
  payload)". From the unsealed record a second hand cannot audit what
  corpus was searched or what counted as "derivable from primitives
  independently of the fit observables" (e.g. a derivation using $S$ or
  the wedge edges — themselves fit-adjacent — in or out?). The outcome
  blocks compression correctly, but its strength (exhaustive vs
  best-effort search) is unauditable without opening the payload under a
  stated rule. Note also the asymmetry: absence in the record is not
  absence in principle; adjudication's sharpest-question framing handles
  this.
- Checked in-record: dependency-graph leak closures, scaling generators,
  affine-shift algebra, $\eta_+=\sqrt{141/295}$ arithmetic. Inherited:
  $\eta_\pm$, $\mathcal R$, eig-ratio banked values and their operator
  labels (the latter settled by D51-X1, itself unscored).

**Freeze-ready run-52 lane (01-A):** full-solver observable-map exhibit
*before* any codim compute freeze: $\Phi$ at centre $\pm$ tol displacements
in the full solver, reporting (i) $\mathcal R$/eig gradient angle,
(ii) curvature in tol units, (iii) the conjunction cell
($N_{\rm eff}=3$ **and** $K_{\rm eff}=3$ protocol variant) explicitly.
Kill condition: deviation $\gtrsim1$ tol unit, or gradient angle
consistent with dependence *and* $m$-pinned protocol adopted ⇒ codim
claim re-opens before spend. Plus a desk stipulation: tolerance-to-$\sigma$
rule and higher-$V$-term admission rule written into the freeze.

## L51-02 — KILL; gauge capped kinematic

- **$Q_{\rm top}$ construction [undefined, S2].** The candidate term
  $S_\theta=i\theta Q_{\rm top}$, $Q_{\rm top}\in\mathbb Z$ on "closed
  configurations", is never constructed: which configurations are
  allowed, whether odd-$Q$ sectors occur, and whether the intersection
  pairing is bilinear in Burgers data are asserted, not exhibited. The
  kill routes are robust to this in one direction (each route kills a
  class of candidates), but the loophole analysis ("odd-$Q$ absent ⇒
  $\pi\equiv0$") shows the verdict's *meaning* depends on the undefined
  configuration space. A future primitive could reopen by defining
  $Q_{\rm top}$ on a space where the routes do not apply — the KILL is
  of the stated-primitive candidate, as graded.
- **Reflection is a symmetry of the full measure [inherited/asserted,
  S2].** Pinning $\theta\in\{0,\pi\}$ assumes reflection
  $R\in W(F_4)$ is an exact symmetry of the microscopic action *and*
  measure *and* boundary/defect sector weights. Checked: $R$ preserves
  the 24 roots. Not checked: that no substrate primitive (the very thing
  04S seeks) breaks reflection. Within stated primitives this is sound;
  it is a premise, not a derivation, and it is shared with 04C/04S —
  a reflection-breaking primitive would move all three lanes at once
  (correlated, not independent, kills).
- **Positive-weights selection [checked given premises, S3].**
  $\exp(-F/\Theta)>0$ real ⇒ $\theta=0$ selected, absent a
  sign-alternating primitive. Sound; assumes $\Theta>0$ Gibbs form for
  the defect-sector sum, i.e. equilibrium reading. A non-equilibrium
  primitive (class 9) is outside scope by construction.
- **$\pi_4(SO(4))$ genericity [inherited, S3].** Standard homotopy,
  asserted F-fields, not recomputed; grade capped accordingly. Even if
  wrong in detail, routes 1–2 (periodicity, selection) and route 3
  (projection) stand; genericity is the weakest load-bearing piece and
  carries the least weight. Correctly ordered.
- **Projection domain [checked, S3].** Antisymmetric invariant subspace
  dim 0 under $B_4\le W(F_4)$ (exact). Assumes the pairing is a bilinear
  form on $\mathbb R^4$ charge vectors; a pairing on composite/
  disclination data not reducible to that form is outside the exhibit.
  Named here so "shown absent" is not over-quoted.

**Freeze-ready run-52 lane (02-A, only if a primitive is stated):** desk
definition of $Q_{\rm top}$ and the allowed configuration space from the
stated primitive, with odd-$Q$ existence decided; kill = $Q$ always even
or pairing projects to zero on the defined space. No lane without a
primitive — shell/θ algebra is closed.

## L51-03 — MET (enumeration); no MET-substance; ToE text unrouted

- **MET is built into the band [built-in, S2].** The frozen band is met
  by "classes with owners/kill tests **or explicit opens**"; five of nine
  classes are unassigned opens and class 8 is owner-to-scope. A lane
  whose success condition is satisfied by naming what is not done cannot
  fail except by omission of a class. That is a defensible design for an
  enumeration leg, but MET here carries no evidence about identity; the
  adjudication's "no MET-substance" is the load-bearing half and should
  always travel with the verdict.
- **Exhaustiveness axes [undefined, S1 for any exhaustiveness reading].**
  The type-matrix axes (coefficient/state/dynamics/topology/boundary/
  observable-map) are stipulated by the lane, not derived; there is no
  argument that the axes partition candidate space (classes visibly
  overlap: quantization→dynamics+observable-map; selection→coefficient+
  state). PS-R51-5 found one missing cell by inspecting the matrix; a
  second missing cell would be found the same way, not excluded by the
  MET. "Exhaustive-or-open" is therefore a claim about the matrix, and
  the matrix's completeness is the unchecked assumption.
- **Reduction rejection [asserted, S3].** Class 8's non-reducibility to
  classes 1–7 is asserted F-fields. If a reduction exists, class 8
  collapses and the enumeration's one piece of new content (the
  NO-substance "full" credit) weakens; verdict MET stands either way.
- **Routing block [checked, S3].** ToE text unrouted because FP1+FP10
  gate unmet in substance (01 seal empty). Assumption: the hard rule
  "only after L51-01 (a)/(b)" means (a) *in substance*, not (a)-in-form.
  Adjudication reads it that way; the alternative reading would have
  routed the text. Recorded here as an interpretation assumption with
  governance consequences, correctly resolved conservatively.

**Freeze-ready run-52 lane (03-A):** owners or explicit park-with-expiry
for classes 4–7, 9 and a scoped class-8 kill test, *or* a written
argument that the type-matrix axes partition the space (with overlaps
resolved). Kill condition for exhaustiveness language: any class found
outside the matrix ⇒ "exhaustive" wording withdrawn, enumeration reopens.

## L51-04C — KILL (re-description) + successor ABSTAIN; L51-04S — KILL

Shared exact core [checked]: rank $M_3$=$M_4$=8, SNF, spectra, nullspace =
translations, independently recomputed in both legs. This is the
strongest-checked material in the run. The assumptions are around it:

- **Truncation class [built-in, S1].** Both kills are proved inside:
  uniform amplitudes, polynomial momentum-conserving invariants,
  quartic + leading gradients, $D_4$ shell only. Inside that class,
  re-description is exact. Outside it — higher harmonics (charged one
  coupling each, argued to lock to the same row space), non-polynomial
  terms, amplitude-gradient couplings beyond leading, multi-shell
  amplitudes — the argument is a freedom-charging argument, not an
  elimination. The verdict wording ("must be imported from outside the
  shell / priced") states this correctly; the flip assumption is that
  "imported and charged $\ge4$ ratios" equals "not identity", which is
  the programme's compression criterion, stipulated, not derived.
- **Operating-point stability [inherited/unchecked, S2].** 04C's Hessian
  census is at a *stated* point ($A=1,u=20,v=1$) chosen stable
  ($u>9vA$), not shown to be the record operating point; 04C itself flags
  $u>9vA$ as a scalar-sector condition. If the actual $(u,v,A)$ violates
  it, the uniform $D_4$ phase state is unstable and the minima census
  describes a state the system is not in. The rank/SNF conclusions are
  point-independent; the zero-mode census's physical relevance is not.
  Nobody in run 51 evaluated $u-9vA$ at the banked point. Cheap desk
  check owed.
- **Comparator defines the target [built-in, S2].** 04S freezes a generic
  MPFC comparator at matched $\gamma$, matched $\Theta$, same $F$ class,
  same operating point, then shows no rigid quantity beyond it at zero
  added freedom. Matching $\gamma$ and $\Theta$ in the comparator
  absorbs exactly the quantities a substrate primitive might predict;
  the lane handles this by allowing "$\gamma$ predicted at zero freedom"
  as a separate MET route, and shows any fixing mechanism imports a
  kinetic ratio. That last step is asserted derivation (F-fields): it
  assumes kinetic coefficients are the only route to a time scale. A
  primitive fixing $\gamma$ geometrically (e.g. via a stated
  inertia/damping identity from substrate symmetry) is not excluded by
  exhibit, only by the freedom-counting premise. KILL stands on stated
  primitives; the premise is the load-bearing part.
- **Freedom counting [stipulated, S3].** "Each independent dimensionless
  ratio is a freedom; net $\le0$ required" (L50-01 ruling) is programme
  policy. It is applied consistently; it is not a theorem that nature
  charges this way. Both 04 verdicts inherit it.
- **ABSTAIN successor [undefined object, S2].** The (C) successor leg
  abstains because no action/measure/reflection is stated. An abstention
  on an undefined object cannot be flipped by evidence; it can only be
  dissolved by a statement. Risk: ABSTAIN ages like a result. The
  sharpest smaller question is correctly named; run 52 should time-box
  it (statement or explicit park), since "neither branch parks" plus an
  unstatable leg is a standing invitation to indefinite carry.
- Literature anchor (Burns–Provatas–Grant) [inherited I3, S3]:
  bibliographic details UNVERIFIED in-lane, used structurally only.
  Fine at grade; do not quote forward as verified.

**Freeze-ready run-52 lanes:** (04-A) desk: evaluate $u-9vA$ (and the
04C Hessian census) at the banked operating point; kill/repair =
sign negative ⇒ census re-done at the true minimum before any 04
successor spend. (04-B) statement lane, time-boxed: one (C) primitive
fixing a non-projected ratio *or* one Euclidean action+reflection pair;
substrate: one primitive with derived coupling/$\gamma$ vs the frozen
comparator. No statement by freeze ⇒ recorded park decision required
from lead (fork answers say neither parks; an unstatable leg needs an
explicit ruling, not a silent roll).

## L51-05 — NOTDONE; PS-R51-4 H blocking

- **10$\pi$ point identity [inherited/unchecked, S1].** The converged
  10$\pi$ point ($dF=88.93111974683856$, rel $7.5\times10^{-14}$) is
  called the hole $dF$, but adjudication explicitly does not adjudicate
  typing/centring identity beyond "converged non-uniform 10$\pi$ point";
  its scoped index shows eeee one negative and oeee *two* negatives
  unconstrained, and $\phi_2$ centroid $-0.02442$ per axis. The spread
  statistic $S$ assumes the 8/10/12$\pi$ points are the *same* centring
  family. If the 10$\pi$ point is a different centring or a higher-index
  point, $\ln(88.93112/87.61642)=0.014894$ is not even a two-box spread
  of one object, and a future 12$\pi$ convergence would complete a
  statistic over unlike objects. This is the lane's largest unchecked
  assumption and it is currently carried by the constructor seed's
  intent, not by a typing certificate.
- **Scaling-form prediction already mispredicts [checked arithmetic,
  S2].** Desk Eshelby: $\Delta F(L)=\Delta F_\infty+cL^{-4}$ with
  $cL^{-4}=-1.3098$ at 8$\pi$, $\Delta F_\infty=88.926$, predicting
  $dF(10\pi)\approx88.390$ and spread 8→12$\pi$ of 0.01192. Actual
  10$\pi$ value 88.931 *exceeds* $\Delta F_\infty$; the desk form
  mispredicts the intermediate box by $\approx0.54$ in $dF$
  ($\approx0.006$ ln units, ~24% of the 0.025 bar). Conversely an
  $L^{-4}$ fit through the actual 8/10$\pi$ points gives
  $\Delta F_\infty\approx89.843$, $dF(12\pi)\approx89.403$, spread
  $\approx0.0202$ — inside the bar but with ~5× less margin than the
  desk prediction suggested. Either higher-order finite-size terms are
  large at these boxes, or the 10$\pi$ point is not the same family
  (above), or the derivative identity mixes channels (desk report's own
  caveat). NOTDONE is unaffected; the inherited expectation "predicted
  MET-side spread" is materially weaker than filed, and "scaling form
  confirmed" (half the MET band) currently has no defined confirmation
  criterion **[undefined]**: with three points and a two-parameter form,
  what residual counts as confirmed vs refuted is not stipulated.
- **Bar 0.025 [undefined origin, S3].** Agenda51 itself calls the parent
  0.05 target underived and asks for re-derivation or an "arbitrary
  design choice" label; the freeze kept spread $<0.025$ without either
  in the record read here. MET/KILL at this bar is a design decision;
  quote it as such.
- **Constructor/cap [built-in, S2].** Four constructors collapsed to
  uniform under Newton (Newton finds minima; the hole is a saddle —
  collapse is the instrument's default, not evidence about the hole);
  gad is the saddle-preserving instrument and its frozen cpu_cap
  (1200 s, priced from the 10$\pi$ wall) bought 437 iterations at
  12$\pi$ vs ~1300–1600 estimated needed. NOTDONE is a cap statement.
  The run-52 price (3600–4400 cpu-s) assumes iteration count scales
  from 10$\pi$ and cpu/it stays at the W-D rate (2.753 vs W-C 2.131 —
  a 29% boot-to-boot swing already observed); price uncertainty is
  $\gtrsim\pm30\%$ before method risk. Checkpoint-resume across windows
  must be frozen in advance or the same cap failure repeats by design.
- **Commensurability [built-in, S1 for MET scope].** See cross-cutting
  3. Even a completed spread is within-class; the strained-box
  ($17\pi/2$) mitigation was frozen, not executed, and $17\pi/2$ at
  $M=27$ changes resolution and box together — a strained-box point
  would need its own typing/resolution control to be comparable.

**Freeze-ready run-52 lane (05-A):** before further gad spend, desk/
light typing certificate for the banked 10$\pi$ point (centring identity
vs 8$\pi$ hole family: centroid, index over sectors with translations
constrained, shell phases) and a stipulated scaling-form confirmation
criterion (form, fit points, residual bar) plus bar-origin label.
Then 12$\pi$ completion only under checkpoint-resume freeze with
re-priced cap from measured cpu/it on the day, and a recorded
PS-R51-4 decision (strained box vs scoped wording) *before* the window.
Kill condition: 10$\pi$ typing fails ⇒ spread statistic void, lane
re-scoped to constructor/typing, no 12$\pi$ spend on $S$.

## L51-06 — leg N MET / $\Theta_c$ protocol-only / prefactor KILL-by-pricing

### Leg N
- **Thermally-soft threshold [undefined, S2].** MET includes a
  "thermally-soft verdict stated"; the verdict is RMS variance
  $\Theta/(\lambda_p V)\approx2.89\times10^{-4}\ll1$. No numeric
  threshold for $\ll1$ is stipulated anywhere read. In practice the
  value is so small that any threshold in $[10^{-3},10^{-1}]$ gives the
  same verdict — $\Theta$ would need to be $\approx866$ (vs fitted
  0.25) for RMS variance $=1$, $\approx8.66$ for $0.01$ — so the
  undefined threshold does not flip this instance. But note *why* it is
  so small: $V=(8\pi)^4\approx3.99\times10^5$ in the denominator.
  **[built-in]** The verdict is substantially a consequence of the
  volume normalisation convention repaired at desk (correctly: the
  $h^d$ test killed unit-norm-as-amplitude [checked]); "thermally soft"
  is a statement about the repaired convention at this box, and its
  margin is convention-supplied, not measured.
- **Grid-variation comparison [checked numbers, S2].** $-0.31\%$ vs 10%
  bar. But the two sides differ in three ways at once: resolution
  ($M$ 24→32), field (banked vs Newton-polished at $M=32$), and solver
  convergence (banked $\lambda_p$ residual $2.13\times10^{-5}$, i.e.
  $\approx0.98\%$ relative — larger than the $-0.31\%$ variation being
  banded; $M=32$ residual $2.1\times10^{-8}$). The comparison therefore
  cannot attribute the $-0.31\%$ to grid dependence; it shows the
  *banked number* is stable at the 1% level, which is what the bar
  needs, but "grid variation" overstates what was isolated. Two
  resolutions also cannot establish a convergence order; $M=16$ was
  ruled not band-eligible after failing (lead decision, recorded) —
  legitimate, but the eligible pair was chosen knowing $M=16$ failed,
  so the 10% bar was never at risk from the eligible comparison
  **[built-in margin]**.
- $\Theta=0.25$ origin [inherited]: fitted value, fit not re-derived;
  leg N MET is about carrying the number in stated units, and is
  correctly labelled fitted, not derived. No flip risk if quoted so.

### Leg $\Theta_c$ (protocol only)
- **Test point not at the crossing [checked, S1 for protocol claim].**
  PS-R51-7's kill test is hysteresis *near the crossing*; the run test
  was at $\Theta=0.25$ where both initialisations melted
  ($A/A_0\approx0.14$–$0.22$, ordered mean $\approx0.199$, disordered
  $\approx0.138$). If the crossing is $A/A_0=1/2$, the test point is
  deep in the melted regime where both branches converge to the same
  disordered floor and disagreement is small *by construction*
  **[built-in]**. Disagreement $0.060<0.10$ there does not test
  hysteresis at the crossing, where metastability would live. The
  protocol wording (ordered init + upward sweep) is a genuine
  improvement and MET-freezable is scoped to protocol; but "two-start
  check run, no hysteresis flag" must not be quoted as evidence about
  $\Theta_c(\eta)$ single-valuedness. Adjudication's scoping
  ("one point, both melted") is correct and load-bearing.
- **$A_0$ definition drift [undefined/inconsistent, S2].** Agenda51:
  $A_0$ = $\Theta\to0$ limit of the same V1 average. EXP-5106-AM1:
  $A_0=A(\text{site crystal})$. These are different quantities (noisy
  $\Theta\to0$ average vs deterministic crystal amplitude); the
  disagreement ratio and any future $1/2$-level crossing inherit
  whichever is used. The freeze for the curve must pick one and record
  the change.
- **Dynamics scheme [inherited/invented in AM1, S2].** Semi-implicit
  spectral Euler, $dt=0.05$, 400 steps, sampling from step 200, noise
  covariance $1/(Wdx^4)$, 2 seeds/init: frozen before execution
  (good), but no $dt$-convergence, equilibration-time, or seed-count
  check. $A$ values are scheme quantities; $\Theta_c$ in "these units"
  (record's own phrase) may shift with scheme. Since raw $\Theta_c$ is
  permanently non-discriminating, the cost of this assumption is
  confined to phenomenology quotability — provided the cap wording
  travels.
- $\eta$ mapping [undefined, S3]: the test point is given as
  $(r,m)=(-2.4,-52/75)$; its $\eta$ coordinate on the future
  $\Theta_c(\eta)$ curve is not stated in the amendment.

### Prefactor (KILL by pricing, plain SLQ only)
- **The killed design is not the frozen first method [built-in, S1 for
  quotability].** EXP-5106 freezes "Fourier preconditioning first
  method: $P_0=H_m$ symbol … coupled identical Rademacher probes".
  EXP-5106-AM1 implemented plain coupled SLQ; WB_REPORT51 records
  Fourier-preconditioned as "EXP-5106 first method, not implemented in
  AM1". So the pricing kill applies to a design that was substituted
  in amendment, and the originally frozen design remains untested.
  Adjudication scopes the kill to plain SLQ correctly; any run-52
  summary saying "prefactor killed by pricing" without "plain design;
  frozen preconditioned design unrun" would be a record error this
  stream flags in advance.
- **SEM extrapolation [checked arithmetic, S3].** $\sim2.5\times10^5$
  probes from 12 probes assumes iid probe diffs, finite variance, and
  Lanczos $m=60$ bias negligible vs 0.02. The SEM estimate from $n=12$
  is itself uncertain, but the kill is robust: even if the true SEM
  were $4\times$ smaller, $\approx1.6\times10^4$ probes are needed.
  Bias (Lanczos truncation, deflation incompleteness) is the unpriced
  term: deflation negatives matched record indices [checked], but
  "located by LOBPCG $k=4$, $\lambda<0$ kept" assumes no missed
  negative mode per sector [inherited from index record]. A missed
  mode would bias logdet, not just add variance — relevant to any
  future preconditioned run's error budget, which must price bias, not
  only variance.
- **Ordering target [inherited, S3].** $0.1373$ vs $0.0867$ and the 0.02
  resolution target: origin of 0.1373 and the conversion from
  $\Theta\cdot$logdet-diff to rate units (collective-coordinate,
  negative-mode, mean-constraint terms excluded from
  $\log\det'_\perp$ "accounted separately") are inherited; the kill
  does not depend on them, a future measurement will. V1/V2 separation
  must be re-stipulated in that freeze.

**Freeze-ready run-52 lanes:** (06-A) Fourier-preconditioned SLQ as
originally frozen, with bias budget (Lanczos $m$ doubling on a probe
subset; deflation completeness certificate per sector) and probe price
from a measured preconditioned variance chunk; kill = priced probes
above window budget at measured variance. (06-B) $\Theta_c$ protocol
repair before any curve spend: single $A_0$ definition, $\eta$ mapping,
two-start test *at* an estimated crossing (bracket first, then test),
$dt$/equilibration check on one point. (06-C, desk) leg-N wording:
quote as banked-number stability at $\sim1\%$ solver-residual level;
stipulate thermally-soft threshold numerically for future use.

## L51-07 RETURNS PASS; L51-07H decisive-negative-scoped

- **RETURNS thresholds [stipulated, S3].** PASS criteria (centroid shift
  within 25% of $a=\pi/3$, phase distinct $>0.2$ rad, shell phase diff
  $<0.35$ rad, gradient norm within 25%, dist $>1$) are frozen before
  execution [checked] but their relation to "right object" is
  stipulated, not derived; norm match is by rescale (stated). The seed
  is constructed by shifting an envelope defined with chosen
  $\sigma_k$ lowpass/clipping/smoothing parameters **[built-in]**:
  RETURNS verifies the constructor did what it was built to do and that
  the L50-04 exact-torus-roll signature is absent — the latter is the
  real content. PASS correctly unblocks 07H; it is not evidence an
  off-centre index-1 point exists or not.
- **Search space restriction [built-in, S1 for scope].** 07H searches:
  one seed, envelope shifted along axis0 only, crystal phases fixed,
  sector feee (axes1–3 parity-even), ladder Newton→gad($v_0$ =
  seed−hole direction)→Newton. An off-centre index-1 point breaking
  parity in axes1–3, or centred off-axis, or in a different basin, is
  outside the instrument by construction. "Decisive-negative-scoped"
  is exactly right; the flip risk is purely quotational — governance
  for 07M "rests on hole/bond on this evidence" inherits the sector/
  seed restriction. Final point: dist-to-hole Frobenius 1.346 ($>1$,
  the desk distinctness scale) with centroid 0.00692 and rel residual
  $3.86\times10^{-7}$ (not the $10^{-10}$ Newton tol): distinctness was
  decided by centroid phase, and the returned point is not certified
  stationary at frozen tol. Both are recorded; a reader quoting
  "returned to the hole" should know it returned to hole *centring* at
  residual floor $3.9\times10^{-7}$, $dF$ $+6.9\times10^{-6}$ above hole.
- **Gad path candidate [unchecked, S3].** Rung-2 gad plateau
  ($dF\sim87.638$, rel $\sim5.9\times10^{-5}$, $\lambda\approx-0.189$)
  is an untyped non-stationary path point; no index certificate was
  (or could be) issued. It is neither evidence for nor against an
  off-centre saddle; do not let it harden into a "candidate" in
  run-52 prose.

**Freeze-ready run-52 lane (07-A, only if 07M needs it):** seed-class
variation before any governance claim beyond scope: at minimum one seed
breaking axes1–3 parity (full sector or rotated axis) with the same
ladder and typing; kill = distinct index-1 point found (re-aims G-D3b)
or scoped negative widened by one seed class, stated as such.

## L51-08 — predicate PASS; rep AGREE, count 0

- **Common-mode agreement [built-in, S1 for independence readings].**
  Three engines agree, but they share: the banked hole field, the
  $A$-operator construction (u-space, sector eoee, mean/translation
  constraints), $\sigma=-1.8921191191855627\times10^{-4}$, and
  preconditioner family $(H_m+0.05)^{-1}$ (shift-invert MINRES and
  contour GMRES both). Agreement therefore tests eigensolver
  implementation on a shared operator, not the operator, sector choice,
  or $\sigma$. If $A$ as constructed has a wrong constraint, all three
  engines agree on the wrong count. Frozen band already says agreement
  upgrades nothing; this stream's flag is that "three engines" must
  never be paraphrased as "independent verification" of G-D3a premises.
- **Count completeness [inherited/assumed, S2].** Count-below-$\sigma$
  is read from $k=6$ smallest-magnitude Ritz values (LOBPCG/shift-invert)
  and a contour block of 6, radius 0.008, one filter iteration.
  Completeness — no seventh mode below $\sigma$ outside the returned
  set — is assumed from the record index and the contour rank (2),
  not certified by e.g. an inertia count. Nearest $\lambda$
  $0.00010110176$ is $\approx2.9\times10^{-4}$ above $\sigma$
  ($\approx1900$ residual units), so the count is not marginal
  [checked]; the assumption is about *missed* modes, not borderline
  ones. Plants (8/8, incl. rotated-subspace PS-R51-6) test the
  predicate logic on synthetic spectra [checked], not engine behaviour
  on clustered spectra at scale.
- **Thresholds [stipulated, S3].** $\sigma=-\tau$,
  $\tau=10^{-3}|\lambda_0^{\rm ref}|$; near-zero subspace
  $|\lambda|<0.01$; angle $\le0.10$ rad. All frozen pre-execution;
  none derived. A mode at $|\lambda|$ just outside 0.01 is excluded
  from subspace comparison by definition. Fine for one rep; stipulate
  afresh if the predicate is reused for governance.

**Freeze-ready run-52 lane (08-A, desk/light):** one common-mode break:
inertia-style count (e.g. $LDL^{\mathsf T}$ pivot count of
$A-\sigma I$ in-sector, or contour with different centre/radius/block
and no shared preconditioner) on the same rep; kill = count differs ⇒
rep certificate claim dies per frozen band. Price before claiming a
window; do not expand to more reps until the common-mode question is
answered once.

---

## Undefined / unstipulated register (consolidated)

1. L51-01: higher-$V$-term admission rule for $K_{\rm eff}$; tolerance
   $\to\sigma$ distribution; seal search corpus/independence criterion
   (inside sealed payload).
2. L51-02: $Q_{\rm top}$ construction and allowed configuration space
   (odd-$Q$ existence).
3. L51-03: type-matrix axis completeness (exhaustiveness).
4. L51-04C/S: (C) successor object itself (action/measure/reflection) —
   ABSTAIN on an undefined object; substrate kinetic-primitive space.
5. L51-05: scaling-form "confirmed" criterion; 0.025 bar origin;
   10$\pi$ point typing (identity assumed, not certified).
6. L51-06: thermally-soft numeric threshold; $A_0$ (two definitions in
   record); $\eta$ coordinate of the $\Theta_c$ test point; 0.1373
   ordering-target derivation / rate-unit conversion terms.
7. L51-07H: distinctness thresholds' relation to governance (stipulated
   scales, not derived).
8. L51-08: $\sigma$/subspace/angle thresholds (stipulated); count
   completeness certificate.

## Built-in register (wave-64 analogues, consolidated)

1. Commensurate boxes everywhere: $q^*=q_0$ forced; 05/06/07 one
   systematic (PS-R51-4 H, still blocking — correctly).
2. L51-01 proxy map calibrated at banked values: rank/curvature partly
   by construction; $G_K$ concession puts the point on the image by
   construction, shifting all content to compression — which the empty
   seal then leaves unexhibited.
3. L51-03 band met by explicit opens: MET by band design.
4. L51-04 comparator matched in $\gamma/\Theta/F$-class: re-description
   partly by comparator construction (exact algebra inside the class is
   genuinely checked).
5. L51-06 leg N: $\ll1$ supplied by $V$ in the denominator; eligible
   grid pair chosen after $M=16$ failure, bar never at risk.
6. L51-06 $\Theta_c$: both starts melted ⇒ small disagreement by
   construction; crossing hysteresis untested.
7. L51-06 prefactor: plain design substituted for frozen
   Fourier-preconditioned first method; kill is of the substitute.
8. L51-07H: one axis0 seed, feee sector, hole-directed gad: negative is
   scoped to the instrument.
9. L51-08: shared operator/field/sector/$\sigma$/preconditioner family:
   agreement is common-mode.
10. Caps (gad cpu, windows, probe budgets) and same-model I1 checking:
    several verdicts are instrument statements, correctly named.

## What is genuinely checked in-record (for balance)

Exact rank/SNF/spectra (04C/04S, two hands), antisymmetric-projection
dim 0 (02), box $d/V$ and $h^d$ normalisation kill (06 desk), dependency
leak closures and affine-shift algebra (01), trajectory identity
AM3/AM4 and NOTDONE naming (05, verifier), heavy numbers' existence in
done.json/logs at quoted values (verifier sample), predicate logic on
plants incl. rotated subspace (08), RETURNS signature absence (07).
The run's scoping language is, in this stream's reading, unusually
careful; nearly every assumption above is already fenced by a scope
qualifier in the adjudication. The residual risks are (a) conjunctions
and identities the qualifiers do not cover (01 both-fallbacks, 05
10$\pi$ typing, 06 $A_0$ drift), and (b) quotation drift in run 52,
where qualifiers get dropped first.

## Run-52 freeze-ready lane suggestions (summary)

| Lane | Content | Kill condition |
|---|---|---|
| 01-A | Full-solver $\Phi$ exhibit incl. conjunction cell; stipulate $\sigma$/admission rules | curvature $\gtrsim1$ tol unit, or dependence + $m$-pinned ⇒ codim re-opens |
| 02-A | Only against a stated primitive: define $Q_{\rm top}$/config space | $Q$ always even or pairing projects to zero |
| 03-A | Owners/park for classes 4–7,9; scope class 8; or axis-partition argument | class outside matrix ⇒ exhaustiveness withdrawn |
| 04-A | Desk: $u-9vA$ + census at banked operating point | sign negative ⇒ census redone at true minimum |
| 04-B | Time-boxed primitive statement (C) and substrate, separately | no statement by freeze ⇒ explicit park ruling required |
| 05-A | 10$\pi$ typing certificate + scaling-confirmation criterion, then 12$\pi$ under checkpoint-resume freeze; PS-R51-4 decision before window | typing fails ⇒ $S$ void, no 12$\pi$ spend on spread |
| 06-A | Fourier-preconditioned SLQ (frozen first method) with bias budget | priced probes above budget at measured variance |
| 06-B | $\Theta_c$ protocol repair: one $A_0$, $\eta$ map, two-start at bracketed crossing, $dt$ check | disagreement at crossing ⇒ branch-labelled curve |
| 06-C | Desk: leg-N wording + numeric thermally-soft threshold | — (record repair) |
| 07-A | One parity-breaking seed class, same ladder/typing | distinct index-1 found ⇒ G-D3b re-aim |
| 08-A | One common-mode break (inertia count or unshared-preconditioner contour) | count differs ⇒ rep certificate dies |

All suggestions C/I1, freeze-ready in form only; pricing, windows, and
adoption are the lead/methodologist's. No verdict, grade, or recount is
changed by this stream.
