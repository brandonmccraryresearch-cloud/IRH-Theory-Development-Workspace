# CANDIDATES_B — IRH run-48 FP close review, object-hypothesizer B (formal/computational)

- **Role / isolation:** hypothesizer B, formal/computational voice, spawned
  directly from the main chat (Brandon 2026-12-11 16:05 CST). Worked
  alone; the parallel hypothesizer's list was not read.
- **Grades:** proposals **D/I1**; quick-check arithmetic **C/I1** at most
  (single hand/tool per check). Nothing here is evidence above I1.
- **Nothing adjudicated is changed.** Recount **90/45/27/14/4** unchanged;
  **G-D3 OPEN**; G-D3a satisfied-scoped at the e4 hole centring under the
  margin-10 + probabilistic threshold-count standard (C/I1) exactly as
  adjudicated; FP2 NOTDONE PARKED as a lane; P4 RUNNER-UP as stated.
  The hole point is never called a certified saddle below without that
  scope. No verdict, grade, or recount change is proposed.
- **Inputs:** `coord/fp/FP_HANDOFF.md`, `adj/ADJUDICATION.md`,
  `coord/DISPOSITIONS.md`, run-47 `coord/fp/FP_REVIEW.md`, and the
  run-48 reports cited per candidate. Sharpest handoff questions
  addressed: (1) probabilistic completeness standard and its rigorous
  upgrade price, margin-10 inheritance; (2) object routes (wetting v2,
  $\sigma_\infty$ interface, bond $Q_{ii}$/off-centring); (3) $A_2\oplus
  A_2$ competitor identity; (4) L48-09 fluctuation compute design;
  (5) K-B4a grade closure; (6) method (extraction failures, pin/boot
  fragility, PS substance accounting).

## Quick checks run (light, no heavy lock, threads pinned 1)

1. **Margin arithmetic.** Single-o deciding pair
   $\theta_0=+0.002163712$, $\tau=1.892\times10^{-4}$,
   $r_0=2.11\times10^{-5}$: margin factor
   $(\theta_0+\tau)/r_0=111.5$ (record 111.25; rounding of $r_0$),
   $\theta_0+\tau=0.002353$. The $Q\to Q_{sym}$ transfer bound
   $2.1\times10^{-10}$ is $10^{-5}$ of $r_0$ and $9\times10^{-8}$ of
   $\theta_0+\tau$: operator perturbation is not what the margin is
   buying. Exit 0.
2. **$\sigma_\infty$ extrapolation instability.** L48-06 $w$-moment
   series $\Delta F_{int}=3271\to2005\to776$ at
   $L_n=8\pi,16\pi,24\pi$ gives
   $\sigma=0.2060,0.1263,0.04888$; threshold
   $87.6164/(8\pi)^3=0.005519$. Two-point $1/L_n$ extrapolations give
   $\sigma_\infty=0.0466$ (first pair), $-0.106$ (last pair),
   $-0.0297$ (outer pair): the sign of $\sigma_\infty$ is
   model-undetermined from this series. Exit 0.
3. **Pricing ratios.** First-chunk projection vs actual: B-02
   $2674/2797=0.96$ (good); L48-01b $4583/6792=0.67$ of cap; L48-06
   $1763.3/18.2=96.9\times$ its first-chunk projection (units changed
   ensemble class after the projection). Exit 0.
4. **Bloch mode counts (L48-09).** $A_2\oplus A_2$/$D_4$ cell
   $(3\pi)^4$, reciprocal spacing $2/3$ per axis: Fourier modes with
   $|k|\le\Lambda$ number $\approx126$ ($\Lambda=1.5$), $\approx400$
   ($\Lambda=2$), $\approx2024$ ($\Lambda=3$) by 4-ball volume.
   Exit 0.
5. **Shell–Schur feasibility (deterministic completeness).** On the
   saved hole point ($48^4$ full grid, $V\in[-0.333,11.312]$,
   $\hat V(0)=2.840$, $\sum|\hat V|=53.3$): the shell
   $\{L(k)+V_{\min}<\delta\}$, $L(k)=-2.4+(8-k^2)^2$, holds
   $72{,}288$ full-grid modes at $\delta=0.5$ ($\sim5{,}300$ in a
   parity sector) and $87{,}392$ at $\delta=2$. The Hilbert–Schmidt
   norm of the shell–complement coupling block
   $P_s V P_c$ (computed exactly from $\hat V$ by FFT
   cross-correlation) is $81.6$ at $\delta=0.5$ and $88.5$ at
   $\delta=2$, so the crude Schur correction bound
   $\|P_sVP_c\|^2/\delta$ is $\sim10^4$, against a deciding margin of
   $0.002353$. Exit 0, $\sim$8 s.
6. **Bond certificate price assembly.** From measured run-48 units:
   reps cert $\approx540$ s (hole, 6 reps), eeee count $1588$ s,
   single-o count $\approx1320$ s per control (B-02 stage 2
   $2531$ s / 2 controls + stage 1 $\approx54$ s). A bond lane with
   cert + eeee count + two single-o-class counts assembles to
   $\approx4768$ s before contingency. Exit 0.

---

## B-01 — Quantify the probabilistic count: explicit failure-probability bound, plus deterministic shell probes

- **Idea.** The B-02/L48-01b count is currently scoped by a qualitative
  sentence: a missed mode orthogonal to all 32 Rademacher probes and
  the stage-1 Krylov space is "probability-zero, not excluded"
  (REPORT_48B02; adjudication §2.2 item 5: "no rigorous
  error-probability bound is stated"). Replace that sentence with a
  number. For a fixed missed unit eigenvector $v$ with eigenvalue
  $\lambda<-\tau$, the stage-2 remainder estimator sees
  $f_\delta(\lambda)\cdot \tfrac1s\sum_i \langle v,r_i\rangle^2$-type
  mass (modulo Lanczos quadrature error, which the located-mode
  residuals $\sim10^{-14}$ already bound empirically). Small-ball /
  Hanson–Wright bounds for Rademacher quadratic forms give an explicit
  $\varepsilon(s)$ for
  $P(\text{remainder estimate}<0.35\mid\text{missed mode})$, worst-case
  over $v$ and over $\lambda$ in the dangerous band
  $\lambda\in[-\tau-\text{few}\,\delta,-\tau]$ where
  $f_\delta(\lambda)\approx\tfrac12$ rather than $\approx1$. Hybrid
  hardening at near-zero marginal cost: add a small set of
  *deterministic* probes spanning the shell modes nearest the
  threshold (the located $\theta_1\approx0.22$ gap in $B$-spectrum
  means the dangerous subspace is thin), so the residual probabilistic
  statement covers only the complement of an explicitly named
  deterministic subspace.
- **Why it matters.** This is the cheapest rigorous upgrade available:
  it converts the scope sentence carried in every quotation of the
  G-D3a ruling from an unquantified caveat into a stated
  $\varepsilon$, without new heavy compute. It also decides what
  $s$ must be for future counts (bond, e2, rung) to reach a frozen
  $\varepsilon$ target, i.e. it prices the standard itself.
- **Kill test.** Desk derivation, then synthetic validation: plant a
  known missed mode (construct $B' = B - \mu vv^\top$ on a small
  sector, or reuse the desk small-sector congruence checks
  1=1/5=5/117=117) and measure the empirical miss rate against the
  bound at reduced $s$ where misses are observable. If the bound is
  vacuous ($\varepsilon\gtrsim10^{-2}$ at $s=32$ in the dangerous
  band) or the synthetic rate violates it, the candidate dies and the
  qualitative scope sentence stands as the honest standard.
- **Lane sketch.** Desk lane, $\le$1 day: (i) derive $\varepsilon(s,
  \delta)$ with the Lanczos-quadrature error term stated separately;
  (ii) synthetic planted-mode validation at small sector; (iii) freeze
  an $\varepsilon$ target (e.g. $10^{-6}$) and the implied $s$ for
  run-49 counts. **Kill condition:** bound vacuous at affordable $s$
  ($\le128$ probes $\approx4\times$ the $\approx1320$ s single-o
  count) or synthetic violation. **Chain:** quantified count standard
  $\to$ every future certificate (bond B-04, e2, G-D3b law points)
  inherits a priced, stated completeness $\to$ G-D3a scope wording
  strengthens without re-running anything $\to$ **T1** evidence chain
  no longer carries an unquantified premise.

## B-02 — Deterministic completeness: shell–Schur is dead at these numbers; price the two surviving rigorous routes honestly

- **Idea.** Before anyone freezes a "rigorous completeness" lane, record
  what the numbers kill. Quick check 5: a shell projection
  ($|k^2-8|$ shell, $\sim5{,}300$ sector modes) plus Schur-complement
  norm bound fails by $\sim7$ orders of magnitude
  ($\|P_sVP_c\|_{HS}^2/\delta\sim10^4$ vs margin $0.002353$), and
  Gershgorin in Fourier basis is worse ($\sum|\hat V|=53.3$). Dense
  interval arithmetic on a $\sim5{,}300$-mode shell is not feasible on
  this machine; sparse real-space LDL$^\top$ on a $48^4$ grid has
  catastrophic 4-D fill-in. The two routes not killed by arithmetic:
  (a) **controlled-inner-solve inertia** — shift-invert Lanczos/ARPACK
  (the run-46 VA route already converged the site oeee mode to
  residual $2.3\times10^{-7}$) with rigorous residual bounds on every
  inner solve and a Temple–Kato gap argument using the located
  $\theta_1\approx0.22$ separation; (b) **interval FEAST** — contour
  projector trace with interval-arithmetic quadrature (Arblib via
  Julia, already noted available in run 47) where the contour is
  placed in the measured gap and resolvent norms on the contour are
  bounded a posteriori. Both are builds, not runs.
- **Why it matters.** Adjudication §2.2 item 6 names the rigorous
  upgrade (count uncounted reps + controlled inertia proof) without a
  price. An unpriced upgrade invites either overclaiming ("rigorous"
  by adjective) or a lane frozen at inherited prices. This candidate
  prices it and, just as importantly, records the dead routes so they
  are not re-proposed.
- **Kill test.** Desk feasibility per route, one sector, small analogue
  first: (a) on the desk small sector, does the controlled-inner-solve
  argument actually close (inner residual bounds $\times$ condition
  numbers $<$ gap)? (b) does interval FEAST on the small sector return
  a count interval of width $<1$ at affordable quadrature order? If
  both fail on the analogue, rigorous completeness is PARKED with the
  named reopen condition (external machine / interval library maturity)
  and B-01's quantified probabilistic standard is the programme
  standard.
- **Lane sketch.** Desk + small-sector prototypes, cap $\sim$2 CPU-h
  light compute. **Kill condition:** neither route closes on the small
  sector, or closes only at projected full-sector cost $>$10 CPU-h.
  **Chain:** priced rigorous route (or its priced absence) $\to$
  methodologist/Brandon can decide whether "rigorous" is a programme
  goal at all $\to$ certificate wording for G-D3a/G-D3b stops drifting
  $\to$ **T1/T7** (formalisation tier) gets an honest entry price.

## B-03 — Replace margin-10 with a perturbation-budget criterion; formalise the inheritance ban

- **Idea.** Margin-10 was calibrated knowing the record margin
  $\sim111$ (adjudication §2.2 item 4), and the ruling already bans
  inheritance by a future point landing near factor 10 — but "near" is
  not a rule. Two formalisations. (i) **Perturbation budget:** for a
  located Ritz pair, sign is already rigorous at margin factor $>1$
  (residual interval); what extra margin buys is robustness against
  operator perturbation $\|\Delta A\|$ (point error $Q_{sym}$ transfer
  $2.1\times10^{-10}$, discretisation, sector-rep transfer). Freeze
  the criterion as
  $\theta_0+\tau > r_0 + \|\Delta A\|_{\text{bound}} +
  \text{(stated safety term)}$, with each term measured or bounded in
  the packet. Quick check 1 shows the current point passes by
  $\sim10^5$ on the perturbation term; the criterion would have
  decided the same way with no calibrated constant. (ii) **Inheritance
  rule:** a scoped ruling may be inherited by a new point only if its
  deciding margin factor is $\ge10\times$ the frozen threshold factor
  *and* the threshold was frozen before that point's margin was
  known; otherwise the new point needs its own adjudication. Both are
  freeze-template amendments, not gates (gate budget stays 6/10).
- **Why it matters.** Bond $Q_{ii}$ (B-04), e2, and every G-D3b law
  point will quote the §2 standard. Without a formal rule, the first
  point landing at margin factor 15 will be argued either way after
  the fact — exactly the goalpost motion §2.2 item 1 refused.
- **Kill test.** Retrospective: apply the perturbation-budget criterion
  to all run-47/48 certificate records (hole, site, reps table). If it
  disagrees with any adjudicated sign/count outcome, or if
  $\|\Delta A\|$ cannot be bounded from packet fields for the bond
  point, the criterion dies and margin-10 + qualitative ban stands.
- **Lane sketch.** Desk, methodologist-owned, $\le$half day.
  **Kill condition:** retrospective disagreement, or unboundable
  perturbation term on a live point. **Chain:** frozen sign criterion
  with no calibrated constant $\to$ bond/e2/law certificates decidable
  without re-adjudicating the standard each time $\to$ G-D3b
  (**T1/T6**) points become routine measurements.

## B-04 — Bond $Q_{ii}$ certificate/count lane, priced from measured units, with second-tool deciding rep

- **Idea.** Adjudication §6 rank 1 already names this lane; the
  formal/computational content is the freeze design. Banked point
  $Q_{ii}$, $\Delta F=87.703$, rel. residual $6.46\times10^{-11}$,
  census prediction index 4 ($3\oplus1$) untested, 8 predicted rep
  classes to verify on $Q_{ii}$ before any rep is trusted (the
  EXP-4807 design). Freeze: (i) rep-class verification on $Q_{ii}$
  first (operator transfer, PS-R48-1 form), explicit 16 sectors as
  the priced fallback; (ii) margin criterion per B-03 (or margin-10
  with B-03's inheritance rule stated); (iii) counts only on deciding
  reps under conditional triggers as in EXP-4801b §4, with B-01's
  $\varepsilon$ and $s$ stated; (iv) **independent second tool on the
  deciding single-o rep**: ARPACK shift-invert (run-46 VA route)
  must agree on count and located eigenvalue within frozen tolerance —
  engine independence, honestly labelled, not agent independence.
  Price assembled from measured units (quick check 6):
  $\approx4768$ s + contingency, inside one 2 h window only if counts
  stay conditional; freeze the drop order (which count is dropped
  first) before the window, per the V4804-1 lesson.
- **Why it matters.** Cheapest live falsifier of the census underpinning
  the hole reading; confirmation also validates the §2 standard on a
  second centring, which is what G-D3b law points will need.
- **Kill test.** The lane's own frozen bands: census prediction
  (index 4, $3\oplus1$) confirmed or falsified; methods disagreement
  between SLQ count and ARPACK on the deciding rep kills the
  certificate claim for that rep (not the point) and reopens B-02.
- **Lane sketch.** Heavy lane, one window, cap $\sim$6000 s with
  measured first chunk and pre-registered drop order. **Kill
  condition:** rep classes fail verification on $Q_{ii}$ *and* explicit
  16-sector fallback exceeds cap $\to$ NOTDONE with signature, point
  stays banked. **Chain:** bond index decided $\to$ pinning census
  confirmed/falsified $\to$ hole reading's object scope priced $\to$
  G-D3 rate object (droplet vs bond vs off-centring) narrowed before
  G-D3b law spend (**T1/T6**).

## B-05 — $A_2\oplus A_2$ competitor identity: Hessian index of the constrained minimiser

- **Idea.** L48-04's unconstrained $A_2\oplus A_2$ seed collapsed to a
  rotated $D_4$ star; the quoted $f$ is tier/symmetry-constrained.
  So the competitor object is currently a constrained variational
  class, not a stationary point of the full functional. Decide which
  it is: compute the Hessian index (count below 0, B-02 machinery at
  $\sigma=0$, reps from the $A_2\oplus A_2$ symmetry) at the
  constrained minimiser, split into symmetry-preserving and transverse
  sectors. Index 0 transverse $\Rightarrow$ genuine metastable
  competitor (collapse was a basin/seed artefact, to be explained);
  index $\ge1$ transverse $\Rightarrow$ $A_2\oplus A_2$ is a saddle
  of the full $f$, and every downstream use (P4 runner-up, wetting
  $\sigma_{U,A_2A_2}$, two-step nucleation) must carry
  "constrained-class" scope, with the negative transverse mode named
  as the decay direction toward $D_4$.
- **Why it matters.** Handoff question (3): competitor object identity
  propagates into wetting (B-07), fluctuation (B-06), and the kinetic
  two-step route. A one-count computation settles the object's type.
- **Kill test.** The count itself, with site/hole-style controls
  (known-index points through the identical pipeline). If reps cannot
  be verified for the $A_2\oplus A_2$ symmetry at affordable cost,
  the lane dies to explicit sectors or PARKED — it does not proceed
  on unverified reps.
- **Lane sketch.** Heavy, $\sim$1300–2600 s by B-02 unit prices
  (one or two deciding sectors), cap 3600 s. **Kill condition:**
  count inconclusive at frozen $\varepsilon$ (B-01) after cap, or
  reps unverifiable. **Chain:** competitor typed $\to$ P4 scope,
  wetting object, and two-step route all inherit a correct object
  $\to$ **T1** selection claim's competitor set is stated in objects
  that exist.

## B-06 — L48-09 fluctuation compute as Bloch-band log-det, $\Theta$ conversion as frozen variants

- **Idea.** The desk estimate (REPORT_4809) straddles gap/10 with sign,
  cutoff, and $\Theta$ conversion all prescription choices. The
  compute design that makes those choices explicit and convergent:
  Hessian of each crystal is a periodic-coefficient operator; its
  log-det per volume is a Brillouin-zone integral of band log-eigenvalues.
  Freeze: (i) Bloch $k$-mesh with mesh-refinement convergence stated
  (not one box); (ii) band truncation by $\Lambda\in\{1.5,2,3\}$ with
  mode counts $\approx126/400/2024$ (quick check 4) — dense
  eigensolves per $k$-point, batched, first-chunk priced; (iii)
  Goldstone bands: translation modes touch 0 at $\Gamma$;
  $\int\log k^2\,d^4k$ is integrable in 4-D, but the mesh must exclude
  / analytically integrate the $\Gamma$ cell, frozen in advance;
  (iv) $\Theta$ conversion and $\psi$ reading frozen as **named
  variants** (each a separate band in the packet), never a single
  signed number; (v) PS-R48-3 cross term attached (deferral reason
  expired, minimiser saved) so L48-04/L48-09 stop travelling alone.
- **Why it matters.** P4 ordering currently carries an unpriced
  fluctuation caveat at $\Theta=0.25$ with central band up to
  $0.71\times$ gap. A convergent band computation either prices the
  caveat below gap/10 or shows the ordering is prescription-dependent
  at stated $\Theta$ — both are decisions, unlike the desk band.
- **Kill test.** Mesh/truncation convergence: if log-det ratio does
  not stabilise under $k$-mesh refinement and $\Lambda$ increase
  within the frozen error budget (gap/30), the compute is ABSTAIN
  with the divergence named (UV sensitivity in $d=4$ is the known
  failure mode, run-13 record) — not a signed correction.
- **Lane sketch.** Desk freeze + batched dense eigensolves; price by
  measured first chunk ($k$-points $\times$ modes$^3$; $\Lambda=2$,
  $6^4$ mesh is the design point, $\Lambda=3$ only if chunk pricing
  allows), cap 2 CPU-h. **Kill condition:** non-convergence as above,
  or $\Gamma$-cell treatment moves the answer by $>$gap/10.
  **Chain:** fluctuation correction priced or shown
  prescription-bound $\to$ P4/H3 scope completed $\to$ **T1**
  ordering at physical $\Theta$ stated honestly $\to$ **T6** rate
  prefactor caveat bounded.

## B-07 — Wetting v2: unit-class pricing and sequential registry elimination under one-sided logic

- **Idea.** EXP-4803-V2-DRAFT is well-pinned (matched-filter pinning,
  registry minimum $\ge4$ planned 5, PS-R48-2 one-sided wording,
  proposed cap 6 CPU-h) but its unit count multiplies:
  $\sigma_{A_2A_2,D_4}$ alone is 5 registries $\times$ 2 $L_n$
  $\times$ 2 $dx$ = 20 units, plus 8 each for $\sigma_{U,D_4}$,
  $\sigma_{U,A_2A_2}$ — 36 units before robustness, against L48-06's
  measured fine-unit timeout at 600 s. Freeze instead: (i) **price by
  unit class** (coarse/fine $\times$ $L_n$), first chunk per class,
  cap assembled from classes, never a single first-chunk projection
  (quick check 3: L48-06's projection missed by $97\times$ when units
  changed class); (ii) **sequential registry elimination**: registries
  are raced coarse-first; a registry is eliminated only when its
  coarse lower confidence bound exceeds the current minimum's upper
  bound by the frozen margin — valid because the frozen statistic is
  the registry *minimum* and the kill direction is one-sided
  (PS-R48-2: wetting-favourable bound; failure $\to$ PARKED scan,
  KILL only if spread $<$ margin/3); (iii) matched-filter validation
  gates (plateaus, $L_n$/$dx$ stability, penalty sensitivity) as
  pre-registered kill conditions, per the draft.
- **Why it matters.** Wetting is the object route with the largest
  consequence (droplet saddle = wrong saddle for the rate) and the
  largest price. Without unit-class pricing it will either blow its
  cap mid-scan (inconclusive minimum = wasted spend) or be frozen at
  the inherited 30 CPU-min the adjudication already forbids.
- **Kill test.** First-chunk-per-class pricing: if assembled cap
  exceeds 6 CPU-h, the lane does not freeze at a smaller cap by
  silently dropping registries — it returns for re-scoping (fewer
  $L_n$/$dx$ with stated error) or PARKED. In-run: any validation
  gate failure $\to$ ABSTAIN/NOTDONE with signature, no $\sigma$
  quoted.
- **Lane sketch.** Heavy, cap assembled $\le$6 CPU-h, desk freeze
  first. **Kill condition:** as above. **Chain:** wetting decided
  one-sided $\to$ G-D3 object confirmed or re-aimed to core–shell
  before G-D3b law spend $\to$ **T1/T6** rate object correct.

## B-08 — $\sigma_\infty$ interface: frozen extrapolation model or permanent ABSTAIN

- **Idea.** L48-06 ABSTAIN is terminal for the run, but the sharpest
  smaller question ($\sigma_\infty$ vs $0.005519$ under a
  vanishing-distortion constraint) will return. Quick check 2 shows
  the existing $L_n$ series cannot answer it by extrapolation:
  two-point $1/L_n$ fits give $\sigma_\infty$ of both signs. So any
  re-freeze must freeze, before compute: (i) the constraint whose
  distortion vanishes as $L_n\to\infty$ (named, with the distortion
  measured per unit, not asserted); (ii) the extrapolation model
  ($1/L_n$ vs $1/L_n^p$ vs exponential) with a model-selection rule
  that can return "undecided"; (iii) $L_n$ values and unit prices by
  class (B-07 machinery), including the fine-resolution unit that
  timed out at 600 s in L48-06. If no vanishing-distortion constraint
  can be stated, the interface route is PARKED permanently in favour
  of B-07/B-04 object routes, and that is recorded as a decision, not
  drift.
- **Why it matters.** Interface $\Delta F$ is the non-droplet
  falsifier that has now consumed two runs' worth of ensemble
  invention (v2–v7 in L48-06 alone). Either it becomes a decidable
  computation with a frozen limit model, or it stops consuming
  windows.
- **Kill test.** Desk: state the constraint and prove/measure
  distortion $\to0$ on existing units; fit the frozen model to the
  existing series as a dress rehearsal — if the model-selection rule
  returns "undecided" on data of the quality the new units will
  produce, do not freeze heavy units.
- **Lane sketch.** Desk first ($\le$half day), heavy only on desk
  PASS, cap by unit class. **Kill condition:** no statable
  vanishing-distortion constraint, or dress-rehearsal undecided.
  **Chain:** interface decided or permanently parked $\to$ non-droplet
  slot (PS-R47-1) served by a decidable test or honestly closed
  $\to$ G-D3 object scope (**T1**) stops carrying an open-ended
  ensemble search.

## B-09 — Extraction certificate: executable object constructor before freeze; pricing by unit class

- **Idea.** L48-03 and L48-06 both failed at extraction (object not
  identifiable as frozen; lever degenerate $m_{D4}=m_U=-52/75$),
  caught desk-side before heavy spend — the machinery worked, but at
  the cost of two lanes' windows. Formalise the catch: no EXP freezes
  until it carries an **extraction certificate** — (i) an executable
  constructor for every named object (embedding, registry, ensemble,
  constraint) that runs on a coarse grid in $\le$60 s light compute;
  (ii) a degeneracy check (the frozen statistic must actually vary
  with the object's defining parameter — the $m$-lever test that
  would have caught L48-06 at freeze); (iii) unit-class price table
  (B-07) with invalid-ensemble units counted in cap accounting.
  This is freeze-template machinery inside gate 1, not a new gate.
- **Why it matters.** Extraction failure is now the programme's
  most repeated lane-killer (03, 06, plus MPFC scope in 4808 and the
  L48-09 gap correction — all caught, all costing re-freeze cycles).
  A constructor certificate moves the catch before the freeze, where
  it is cheap.
- **Kill test.** Retrospective: apply the certificate checklist to
  EXP-4803/4806/4808/4809 as frozen. If it would not have flagged at
  least the 03/06 objects pre-freeze, it is ceremony — kill it.
  Prospective: first run-49 freeze using it must show constructor
  runtime and degeneracy check in the packet.
- **Lane sketch.** Desk/methodologist, $\le$half day plus retrospective
  test. **Kill condition:** retrospective test fails to flag 03/06.
  **Chain:** fewer extraction NOTDONEs $\to$ heavy windows spent on
  decidable objects $\to$ pace fix actually delivered (the overhaul's
  premise) across **all tiers**.

## B-10 — Environment fingerprint and automated pin ladder

- **Idea.** Run 48 lost chunks to boot/interpreter/pin combinations:
  Haswell segfault after restart, Zen verified, conda+Zen segfault,
  Cooperlake re-pin (adjudication §3 item 12), system-python scipy
  1.11.4 `minres(rtol=)` TypeError vs conda 1.17.1. Each recovery was
  correct and recorded; each cost window time and a recorded
  amendment. Automate: every chunk wrapper computes an environment
  fingerprint (boot id, CPU model, interpreter path+version, scipy
  version, OPENBLAS_CORETYPE) printed in the chunk log header
  (adjudication already requires interpreter+scipy in logs), looks up
  a fingerprint-keyed pin table, and on unknown fingerprint runs the
  probe ladder (check-small under candidate pins in frozen order)
  *before* the window's first heavy chunk, recording the result.
  Segfault chunk = NOTDONE, never a failure count (already ruled).
- **Why it matters.** Restarts every $\sim$2–3 h make this a per-window
  tax on every heavy lane; the probe is mandatory already — the
  candidate only removes the human/agent re-derivation each time and
  the amendment paperwork.
- **Kill test.** Replay: the fingerprint table seeded from run-48
  records must reproduce every recorded pin decision (Haswell reject,
  Zen accept system-python, Zen reject conda, Cooperlake accept
  conda) on the recorded fingerprints. Any mismatch kills the
  automation; manual recorded re-pins stand.
- **Lane sketch.** Desk/tooling, $\le$half day, no heavy compute.
  **Kill condition:** replay mismatch. **Chain:** window-entry
  fragility removed $\to$ heavy windows start on science $\to$ pace,
  all tiers; also removes a recurring source of NOTDONE noise from
  lane accounting.

## B-11 — K-B4a machine certificate: exact syzygy export, second engine, premise re-open

- **Idea.** K-B4a is PASS as frozen/repaired at D/I1, with one verifier
  CANNOT-CHECK (P3 quotation not re-opened) and a second CAS engine
  correctly not counted as independence. Grade closure for the T2
  subquestion, in order of price: (i) re-open and quote P3 in the
  packet (desk, minutes — removes the CANNOT-CHECK); (ii) export the
  syzygy/jet-algebra computation as an exact rational certificate
  (generators, syzygies, reduction steps) checkable by a second
  engine (Singular / msolve / Macaulay2) from the certificate alone,
  without re-deriving — engine independence for the algebra, honestly
  labelled; (iii) only if (ii) is clean, price a Lean statement of
  the finite-order jet lemma (the algebraic core, not the physics
  scope) — desk pricing only, no build commitment. The (C)-sketch's
  decision value (EXP-4808 §1) is scored separately and remains
  Brandon's fork to prioritise; this candidate does not decide it.
- **Why it matters.** T2 currently rests on a D/I1 desk proof with an
  un-reopened premise. (i)+(ii) are cheap and convert it to a
  checkable certificate; (iii) prices the only route above C/I1 for
  this subquestion.
- **Kill test.** Certificate check by second engine: any syzygy
  reduction that does not verify exactly kills the certificate claim
  (proof returns to D/I1 desk as adjudicated, no verdict change).
  P3 re-open: if the quotation does not support the premise as
  stated, that is a finding for adjudication, reported, not patched
  silently.
- **Lane sketch.** Desk, $\le$1 day for (i)+(ii). **Kill condition:**
  as above. **Chain:** T2 subquestion certificate-grade $\to$ fork
  (b) ($U(1)$ vs non-abelian vs K-B4a first) decided on checked
  algebra $\to$ **T2** entry price honest.

## B-12 — Off-centring search as symmetry-quotient scan, priced one-sided

- **Idea.** PS-R48-7's off-centring seed (single droplet displaced
  along one pinning direction) is adjudication §6 rank 2. Formal
  design: displacement parameter $s$ along the pinning direction,
  seeds at frozen $s$ values, each polished and RETURNS-checked
  against hole/site/bond **modulo the full symmetry group** (the
  quotient distance already used: hole RETURNS 1.3434, bond 1.3367
  from hole, bars $10^{-8}$). One-sided logic frozen: a distinct
  index-1 candidate below hole $\Delta F$ re-aims the rate object;
  return to hole/bond at all sampled $s$ kills only those seeds.
  Price from measured search units (bond search $\approx2771$ s
  cumulative, cap 3750 s; e4 search chunk-1 alone 2499.57 s in
  run 47): a 3-seed scan is a multi-window commitment unless seeds
  are warm-started from hole/bond points — freeze warm-start and
  per-seed cap, with drop order, before any window.
- **Why it matters.** The satisfied-scoped hole saddle governs the
  rate only if no asymmetric index-1 saddle sits below it; this is
  the direct probe, and its cost is the reason it must be designed,
  not inherited at "≥42 CPU-min" prices.
- **Kill test.** Per-seed: polish returns to a known point (quotient
  distance $<10^{-8}$) or $\Delta F$ above hole with index $\ne1$
  on the deciding reps — seed killed, scan continues only within
  frozen cap.
- **Lane sketch.** Heavy, sequenced after B-04 (shared machinery),
  cap assembled from measured search units, $\ge$2 windows or
  warm-start reduction demonstrated in first chunk. **Kill
  condition:** first-chunk pricing shows per-seed cost $>$ cap/3 with
  no warm-start saving $\to$ re-scope to 1 seed or PARKED.
  **Chain:** off-centring decided one-sided $\to$ G-D3a saddle's rate
  relevance scoped $\to$ G-D3b law (**T1/T6**) measured at the right
  object.

---

## Slot map (lane only one per slot)

- **Count standard:** B-01 (quantify) $\to$ B-02 (rigorous price) —
  B-01 first, desk, decides whether B-02 is needed at all.
- **Sign criterion:** B-03 (methodologist template; feeds B-04/B-12
  freezes).
- **Bond/object falsifiers:** B-04 (bond cert) then B-12
  (off-centring), shared machinery; B-07 (wetting) and B-08
  (interface) are the other object routes — B-08 desk gate before
  any heavy interface spend.
- **Competitor:** B-05 (identity) before B-06 (fluctuation) is
  interpreted, since B-06's $A_2\oplus A_2$ spectrum depends on which
  object it is; B-06 desk freeze can proceed in parallel.
- **Method:** B-09 (extraction certificate), B-10 (pin ladder) —
  methodologist items, no gate slot consumed.
- **T2:** B-11 desk; (C)-sketch priority remains Brandon's fork.

**Sharpest three in my judgement:** B-01 (quantified completeness —
cheapest rigorous upgrade, decides the standard every future count
inherits), B-04 (bond certificate priced from measured units with
second-tool deciding rep), B-09 (extraction certificate — the
repeated lane-killer, caught retrospectively or killed).
