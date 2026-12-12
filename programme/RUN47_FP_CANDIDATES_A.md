# CANDIDATES_A — IRH run-47 first-principles close review (object-hypothesizer A, theoretical-physics voice)

- **Generated alone.** A second hypothesizer works in parallel; their output was not read.
- **Inputs read:** multi-agent-first-principles SKILL.md; ADOPTED_2026-12-11.md; run-47
  `adj/ADJUDICATION.md`, `adj/DISPOSITIONS.md`, `adj/VERIFIER_REPORT.md`, `coord/STATE.md`,
  `coord/PROPOSITIONS.md`, `coord/FORK_BRIEF.md`, `w-fp2/STATUS.md`, `w-fp2/DEVIATIONS.md`;
  run-46 `coord/FP_REVIEW.md`. Plus the certificate code (`w-fp2/src/a46sad.py`,
  `ga10solve.py`) and the hole certificate record, for the quick checks below.
- **Adjudicated results taken as given, unchanged by anything here:** FP2 NOTDONE PARKED
  (hole $\Delta F$ below site, certificate stalled twice with the same signature, single-o
  near-zero mode; reopen = a converging certificate method); P4 $A_2\oplus A_2$ RUNNER-UP
  C/F3/I1; cheap checks decided (triad-load law killed); G-D3 OPEN; recount 90/45 unchanged
  (34 runs); fork brief done, decisions Brandon's. The hole point is **not** a certified
  saddle and is never called one below.
- **Grades:** every candidate D/I1 as a proposal. Quick-check arithmetic below is C/I1 at
  most (single hand, single tool). Elegance is not evidence; each candidate stands or falls
  by its kill test.
- **Honesty note:** one hand wrote this list. Independence, if any, comes from the review's
  other agents and the killer, not from this file.

## Quick checks run (light only, no heavy lock)

1. **Residual meaning (code read).** In `lean_lobpcg` (`a46sad.py:227,270`) the recorded
   `res` is $\|Ax-\lambda x\|$ with $x$ orthonormal. For the stalled single-o mode:
   $\lambda_0 \approx +0.0021637$, $\|r\| \approx 2.12\times10^{-5}$, so
   $\|r\|/\lambda_0 \approx 0.0098$ and $\lambda_0/\tau \approx 11.4$
   ($\tau = 1.892\times10^{-4}$). The next eigenvalue in the same sector is $0.16594$ —
   a gap ratio of $\approx 77$. The frozen bar ($\|r\| \le 10^{-5}$) failed by a factor
   $\approx 2.1$; the *sign* information in the record is far stronger than the bar suggests
   (but see A-01: a residual interval alone does not count eigenvalues).
2. **Sector ladder (record arithmetic).** Lowest eigenvalues by number of odd axes at the
   hole: eeee $-0.18921$ (growth), single-o $+0.00216$, double-o $+0.0245$, triple-o
   $+0.1649$, oooo $+0.1671$. This is a bound-state ladder in the droplet's potential well
   ($s$-, $p$-, $d$-like), with the continuum edge near $0.166$ — see A-03.
3. **Site/hole curvature asymmetry.** $|\lambda_{oeee}(\mathrm{site},e4)| /
   \lambda_{oeee}(\mathrm{hole},e4) = 0.0125313/0.0021637 \approx 5.79$, while
   $\Delta F_{site}-\Delta F_{hole} = 0.46741$ same box. A pure cosine pinning potential
   predicts equal-magnitude opposite curvatures (after norm normalisation, not yet done) —
   see A-05.
4. **Preconditioner scale (code read).** `make_ops` (`ga10solve.py:30`) preconditions with
   $1/(H_m+0.05)$ in Fourier space, ignoring the spatial potential $V$. The shift $0.05$ is
   $\approx 23\times$ the stalled eigenvalue $0.00216$ — see A-06.
5. **Competitor gap scale.** P4's minimum interior gap is $+0.000290$ against
   $f_{D_4}\approx-0.028$ scale — about 1% of the free-energy density. Any correction to
   the one-mode truncation larger than $2.9\times10^{-4}$ in the gap can flip the ordering
   — see A-07.

---

## A-01 — Certify the count, not the eigenvector: shifted inertia / spectral projector

- **Idea.** The certificate's scientific content is a *count*: how many eigenvalues lie
  below $-\tau$ in each sector. The frozen method certifies it indirectly, by converging
  eigenvectors to $\|r\|\le10^{-5}$, and it stalled on a mode whose sign is already
  determined to 1% by its residual and which sits $11\tau$ from the threshold with a
  $77\times$ gap above it. The direct object is the inertia of $H+\tau I$ (Sylvester:
  the number of negative pivots in an $LDL^T$ factorisation equals the number of
  eigenvalues below $-\tau$), or equivalently the rank of the spectral projector onto
  $(-\infty,-\tau)$ via a contour integral / Chebyshev filter. Neither needs the
  near-zero eigenvector to converge; both are insensitive to exactly the mode that stalls.
- **Why it matters.** This is a certificate route around the stall that is mathematics,
  not a bigger iteration cap. It also fixes the logic: the current bar conflates
  "eigenvector accurate" with "count certain", and those differ by orders of magnitude
  here. Honest caveat: a residual interval alone does **not** count — $\theta_0$ being a
  Ritz value bounds $\lambda_0\le\theta_0$, and a missed lower eigenvalue is not excluded
  by $\|r\|$ alone. That is precisely why the count must come from inertia/projector,
  with the residual interval as a cross-check, not the certificate.
- **Kill test.** Compute the inertia count below $-\tau$ for one single-o sector at the
  hole point (matrix-free factorisation may be infeasible at dof 359,375; a contour/FEAST-
  style projector rank with a stated contour and quadrature error is the fallback). If the
  count is not 0, or the projector rank is not stable under contour/quadrature refinement,
  the candidate dies and the descriptive reading (total_negative 1) is in trouble — which
  would itself be a finding.
- **Lane sketch (run 48, freeze-ready).** Hypothesis: inertia/projector count below
  $-\tau$ is 0 in each single-o sector and 1 in eeee, reproducing total_negative 1 without
  eigenvector convergence. Method: measured first chunk on one sector (price the
  factorisation/projector before committing); controls: site point (count must be 5:
  eeee 1 + oeee 4) and a planted shift. **Kill condition:** count $\ne$ descriptive count
  at either point, or rank unstable under refinement. Grade cap C/I1 (single tool unless a
  second projector implementation agrees).

## A-02 — Physics deflation: Schur complement on the analytic relative-shift mode

- **Idea.** The stalled mode is known analytically before any eigensolver runs: it is the
  relative carrier–envelope shift (run-46 FP review: span fraction 0.998/0.955,
  translation-orthogonal to $10^{-10}$). Build the trial vector $v_{rel}$ from the field
  itself (carrier-shift minus envelope-shift construction), deflate it from the sector
  operator, and solve the complement — whose spectrum starts at $0.166$, a $77\times$ gap,
  so LOBPCG should converge trivially there. The certificate then reduces to a $1\times1$
  Schur complement $s = v^T H v - v^T H P (P H P)^{-1} P H v$ on the deflated space: the
  sign of $s$ is the pinning curvature with all other modes relaxed. This is the
  certificate as physics: one collective coordinate, everything else slaved.
- **Why it matters.** It converts an ill-conditioned 359k-dof eigenproblem into a
  well-conditioned complement solve plus one number with a physical meaning. It also
  produces the quantity the pinning theory actually predicts (curvature of the pinning
  potential, norm-normalised), which A-04/A-05 need. And it is reusable at site, bond and
  rung centrings, where the same mode stalls or will stall.
- **Kill test.** Deflate and check: (i) complement LOBPCG converges inside the frozen bar
  at modest maxiter; (ii) Schur-complement sign at the hole is positive and at the site
  negative, with $|s|$ consistent with the recorded eigenvalues after norm normalisation.
  If the complement still stalls, the mode identification is wrong or incomplete — kill.
- **Lane sketch.** Hypothesis: deflated complement converges and $s_{hole}>0>s_{site}$.
  Controls: deflate a random vector instead (must not help); deflate the total-translation
  vector (already constrained; must change nothing). **Kill condition:** complement
  residual $>10^{-5}$ at the frozen maxiter, or Schur sign disagrees with the descriptive
  eigenvalue sign at either centring. Price: desk + one sector solve, well under the FP2
  certificate price. Grade cap C/I1.

## A-03 — The right object is a bound-state ladder, not a pinning mode alone

- **Idea.** Read the hole spectrum as bound states of the droplet potential well:
  $s$-like $-0.189$ (growth), $p$-like $+0.00216$ (the stalled mode), $d$-like $+0.0245$,
  then triple-o/oooo at the continuum edge $\approx0.166$. In a translationally invariant
  continuum the $p$ triplet/quartet is exactly zero (translation); the lattice pinning is
  the *perturbation* that splits it to $+0.00216$ at the hole and $-0.0125$ at the site.
  The envelope (amplitude-equation) reduction should therefore predict the whole ladder
  from a radial Schrödinger-like operator, with pinning as a beyond-all-orders correction
  $\sim e^{-c\xi}$ — and the certificate question becomes: is the $p$-mode splitting
  positive at the hole, computed in the reduced operator where it is a 1-D radial problem?
- **Why it matters.** "Pinning mode" names the splitting, not the mode. The bound-state
  reading explains why the stall is structural (a near-zero mode separated by $77\times$
  from everything else is the worst case for a Fourier preconditioner and the best case
  for a reduced model), predicts the double-o and triple-o values as consistency checks
  the record already contains, and gives the $\varepsilon$-scaling of $\lambda_p$ that
  decides whether the e2 hole mode sits inside $\tau$ (extrapolating the site ratio
  e4/e2 $\approx103$ puts $\lambda_p(e2,\mathrm{hole})\sim2\times10^{-5}<\tau_{e2}$ —
  descriptive only, not a claim).
- **Kill test.** Build the envelope radial operator from the recorded droplet profile and
  compute its $s/p/d$ bound-state eigenvalues; compare with $-0.189/+0.00216/+0.0245$
  (pinning splitting excluded for $p$, so compare $|{\lambda_p}|$ only as a scale). If the
  reduced operator misses the ladder by more than a stated factor (say 2) or puts the
  $d$-mode above the continuum, the reduction is the wrong object — kill.
- **Lane sketch.** Desk + small radial solves; no heavy window. **Kill condition:** ladder
  mismatch beyond the frozen factor, or $p$-mode sign in the reduced-plus-pinning model
  disagrees with A-02's Schur sign. Grade cap C/I1.

## A-04 — Reconstruct the pinning potential $E(s)$ directly

- **Idea.** Stop inferring the pinning potential from eigenvalues at two centrings.
  Compute it: constrained minimisation at fixed relative shift $s$ along one axis
  (envelope displaced against carrier), $s$ over one carrier period, same box. The
  profile $E(s)$ must be periodic, with minima at hole centrings, maxima at site, and
  saddles at bond — or the pinning reading is wrong. Its Fourier harmonics then predict
  all three curvatures and the bond index (PS-R47-2's 3+1 split) from one curve.
- **Why it matters.** Every pinning statement in runs 46–47 rests on eigenvalue signs at
  isolated centrings. $E(s)$ is the object those signs are samples of; measuring it tests
  the reading, prices the rung (FP3's slide coordinate is this same $s$), and gives the
  barrier between centrings — the quantity that decides whether a droplet, once nucleated
  at the hole, stays there. It also directly serves PS-R47-5: the rung's index near the
  site end is readable from $E(s)$ plus the transverse curvatures.
- **Kill test.** If $E(s)$ is not periodic with the carrier period, or its minima are not
  at the hole centrings, or $E(\mathrm{site})-E(\mathrm{hole})$ disagrees with the
  recorded same-box $0.46741$ beyond tolerance, the pinning-potential reading dies.
- **Lane sketch.** $\sim$9–17 constrained minimisations at e4 (rung-profile machinery,
  FP3's method, but as a measurement not a saddle hunt); measured first chunk; same-box
  energies only. **Kill condition:** as above. Grade cap C/I1.

## A-05 — The site/hole curvature asymmetry is unexplained

- **Idea.** $|\lambda_{site}|/\lambda_{hole}\approx5.79$ at e4. A single-harmonic pinning
  potential gives ratio 1 (after norm normalisation by $\|\partial_s Q\|^2$ at each
  centring, which nobody has computed). The asymmetry, if it survives normalisation, means
  higher harmonics dominate, or the envelope relaxes differently at the two centrings, or
  the two droplets are not the same droplet translated — each possibility predicts a
  different bond curvature and a different $E(s)$ shape (A-04 discriminates).
- **Why it matters.** The census (FP46-P1) treats centrings as samples of one potential.
  A factor-$\sim$6 curvature asymmetry is either a normalisation artefact (cheap to
  check, embarrassing to leave) or the first quantitative failure of the leading-harmonic
  census — which would also weaken PS-R47-2's bond prediction before it is ever run.
- **Kill test.** Compute $\|\partial_s Q\|^2$ at site and hole from recorded fields;
  form $V''=\lambda\,\|\partial_s Q\|^2$ (with the A-02 Schur correction if available).
  If $|V''_{site}|/V''_{hole}$ is within, say, 20% of 1, the asymmetry was normalisation
  — candidate killed, census strengthened. If it stays $\gtrsim2$, the leading-harmonic
  census is quantitatively wrong and A-04 becomes mandatory before any bond lane.
- **Lane sketch.** Desk arithmetic on recorded fields, minutes. **Kill condition:** ratio
  $\approx1$ after normalisation. Grade cap C/I1.

## A-06 — Two-scale preconditioner: the stall is a preconditioner mismatch, priced in advance

- **Idea.** The eigensolver preconditioner $1/(H_m+0.05)$ is Fourier-diagonal and blind to
  the droplet potential $V(x)$; its shift exceeds the target eigenvalue by $23\times$. The
  stalled mode is localised on the envelope scale $\xi$, invisible to a translation-
  invariant preconditioner. A two-level preconditioner — Fourier smoothing plus a coarse
  correction on an envelope subspace (the 12 amplitude envelopes, or a radial basis on the
  droplet) — is the standard cure and is physics-shaped: it knows the droplet exists.
- **Why it matters.** Adjudication's reopen candidates (larger maxiter, shifted/preconditioned
  solver, deflation) are listed unpriced. This candidate prices the preconditioned option
  against A-01/A-02 and, if it works, fixes every future certificate (bond, rung, e2),
  not just this one. If it fails, that failure is evidence the mode is not envelope-
  localised as believed.
- **Kill test.** One single-o sector, hole point, frozen bar: converged residual
  $\le10^{-5}$ within the frozen maxiter 400 (not a raised cap — the point is to converge
  inside the existing rule). Control: same run with the coarse correction disabled must
  reproduce the stall. **Kill condition:** no convergence inside maxiter, or convergence
  also without the correction (then the diagnosis was wrong).
- **Lane sketch.** One sector solve, measured first chunk. Grade cap C/I1.

## A-07 — $A_2\oplus A_2$ threatens through the one-mode truncation, not the wedge

- **Idea.** P4 closed the competitor set *within one-mode stars*: min gap $+0.000290$
  ($\sim$1% of $|f|$). But one-mode $f$ is a variational upper bound for every competitor,
  and the bound's slack differs by star — higher harmonics slave differently to a
  $D_4$ star (24 vectors, rich triads) than to $A_2\oplus A_2$ (product structure). If the
  differential slack exceeds $2.9\times10^{-4}$, the full bulk energies reorder and the
  runner-up wins somewhere in the wedge, most plausibly near $|\eta|=0.69$ where the gap
  is smallest. The threat is not that P4 was wrong — it is that "competitor set complete"
  is a statement about a truncation, quoted as a statement about the theory.
- **Why it matters.** T1.1 ("$D_4$ selected") reads off the wedge. A reordering at full
  bulk level would not touch P4's verdict (C/F3/I1, one-mode, as stated) but would move
  the wedge edge and the selection claim. This is the cheapest place where the runner-up
  can actually hurt.
- **Kill test.** Full bulk minimisation (spectral, same box, both crystals, a few $\eta$
  values bracketing 0.69 and the wedge centre): if the full gap stays positive and within
  a stated factor of the one-mode gap, the truncation threat dies at those points. If the
  full gap changes sign anywhere in the wedge, T1.1's statement needs re-scoping — a
  finding, not a verdict change by this review.
- **Lane sketch.** Small-box bulk solves, desk-priced, no droplet machinery.
  **Kill condition:** full gap $>0$ at all tested $\eta$ with margin $>$ numerical error.
  Grade cap C/I1.

## A-08 — $A_2\oplus A_2$ as a wetting layer: the kinetic threat, sharpened

- **Idea.** PS-R47-6 proposes two-step nucleation $U\to A_2\oplus A_2\to D_4$. The sharp
  form is wetting: does $A_2\oplus A_2$ wet the $D_4$ nucleus surface (interface tensions
  satisfying $\sigma_{U,D_4} > \sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$)? If yes, the
  critical nucleus is a $D_4$ core in an $A_2\oplus A_2$ shell, the barrier is not the
  droplet barrier G-D3 is hunting, and the saddle — if certified — is the wrong saddle
  for the rate. The dynamics already reaches $A_2\oplus A_2$ in 8/8 nonD4 ends at $6\pi$;
  wetting would explain why.
- **Why it matters.** G-D3a asks for *a* certified index-1 saddle. The rate needs *the*
  saddle on the dominant path. A wetting layer makes those different objects, and no lane
  in runs 41–47 distinguishes them.
- **Kill test.** Planar interface tensions $\sigma_{U,D_4}$, $\sigma_{U,A_2A_2}$,
  $\sigma_{A_2A_2,D_4}$ at one wedge point (1-D profile solves, cheap): if the wetting
  inequality fails by a clear margin, the candidate dies and PS-R47-6's droplet-barrier
  test stands as posed. If it holds, the G-D3 saddle hunt must be re-aimed at a core–shell
  nucleus before more certificate work is priced.
- **Lane sketch.** Desk + 1-D profiles. **Kill condition:** $\sigma_{U,D_4} \le
  \sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$ beyond error bars. Grade cap C/I1.

## A-09 — The runner-up breaks 4-D isotropy: an observable the fork brief never prices

- **Idea.** $D_4$ is isotropic in 4-D in the relevant sense; $A_2\oplus A_2$ is a 2+2
  product — it picks a splitting of the four dimensions into two planes. If the dynamics
  ever selects or nucleates through $A_2\oplus A_2$, the emergent geometry inherits a
  preferred 2+2 splitting at intermediate scales. Conversely, the *absence* of any 2+2
  signature in end states is evidence about the selection mechanism that the wedge alone
  does not provide. Either way, "runner-up" is not a benign second place: it is the
  anisotropic alternative, and its near-degeneracy (1% gap) means fluctuations, boxes, or
  noise can tip local regions into it.
- **Why it matters.** Fork (a)/(b) decisions assume the substrate's symmetry is $D_4$'s.
  A live 2+2 competitor is a symmetry fork hiding inside T1, upstream of the gauge and
  dimension questions (H5: how $3+1$ arises — a 2+2 splitting is a different answer than
  anyone has priced).
- **Kill test.** In existing end-state data, measure a 2+2 anisotropy order parameter for
  $D_4$ ends vs $A_2\oplus A_2$ ends; if $D_4$ ends show no transient 2+2 signature above
  noise and the gap at operating $\eta$ is not small (P4 grid says where it is), the
  candidate weakens to a remark. **Kill condition:** anisotropy indistinguishable from
  the isotropic null in all recorded ends.
- **Lane sketch.** Desk analysis of recorded fields. Grade cap C/I1.

## A-10 — The fork brief's unasked fork: conserved vs non-conserved dynamics

- **Idea.** The brief explicitly carries "conserved vs non-conserved dynamics" as *not
  framed* (its §4 closing note). It is not a detail. If $\psi$ is a density (the
  coarse-grained reading Brandon settled), the dynamics must conserve it (Model B);
  the programme's gradient flow is Model A. The saddle of $F$ is the same object, but
  selection rates, nucleation paths, phonon damping, and the meaning of $\Theta$ all
  change. A theory whose dynamics violates its own field's conservation law has a T0
  problem upstream of every fork in the brief.
- **Why it matters.** Every fork option (build (C), change substrate, add $U(1)$, fix
  noise) is priced assuming the current dynamics. If conserved dynamics selects
  differently, or nucleates through a different saddle, T1 evidence and the G-D3 hunt
  both need re-scoping — and that is cheaper to learn now than after a substrate decision.
- **Kill test.** Re-run a small selection census (few seeds, one box) under conserved
  dynamics at the operating point: if end-state statistics match the Model-A record
  within counting error, the fork is benign for T1 (candidate killed as a *threat*,
  retained as a record question). If selection changes, the fork brief must be reissued
  with dynamics as fork (d), before Brandon decides (a)–(c).
- **Lane sketch.** Small census, measured first chunk, no heavy window if priced honestly.
  **Kill condition:** statistics match. Grade cap C/I1.

## A-11 — The identity question: what would distinguish IRH from generic pattern formation?

- **Idea.** The fork brief asks what to build next; it never asks what IRH *is* such that
  building it is distinguishable from studying Swift–Hohenberg/PFC pattern formation with
  $D_4$ symmetry. Concretely: name one quantity, computable in the current primitive,
  whose value would differ between "IRH" and "generic $D_4$ PFC" — or concede there is
  none until a fork is decided, in which case T6 (data-facing prediction) cannot be
  entered by any option in the brief, including (c1)/(c2), because the curve predicted
  would be a PFC curve.
- **Why it matters.** Thirty-four runs without a recount change is a symptom; this is a
  possible cause. If no discriminating quantity exists in the primitive, the strategic
  question (§0) is mis-posed: refining T1 refines PFC, and feasibility tests test PFC,
  and neither moves IRH. The sharpest form: pre-register a *stopping/kill criterion* for
  the ToE claim (what result, by when, ends it), which the brief's options all lack.
- **Kill test.** Desk: exhibit one discriminating quantity with a stated IRH value and a
  stated generic-PFC value, differing beyond error. If exhibited, candidate dies and the
  quantity becomes a T6 candidate. If a serious attempt finds none, the brief goes back
  to Brandon with the identity question as fork (§−1), ahead of §0.
- **Lane sketch.** Desk, one run. **Kill condition:** discriminating quantity exhibited.
  Grade D/I1 (desk).

## A-12 — Generations: is there a "three" anywhere in the structure, or is T3 empty by counting?

- **Idea.** Three generations are not derived, and the fork brief treats T3 as NOT
  STARTED — a scheduling fact. The first-principles question is whether the existing
  structure contains any natural "three" that could ever become generations: triality of
  $D_4$ (the $S_3$ outer automorphism permuting $8_v,8_s,8_c$), the centre $\mathbb{Z}_3$
  of $E_6$, the 27 of $E_6$ decomposing under subgroups, three carrier phases (24/0/$-8$),
  three centrings. Each is a candidate seed or a coincidence; a counting argument that
  none can couple to a fermion sector without new field content would close T3 for the
  primitive as firmly as K-B4a would close T2 — and would tell Brandon that fork (b) is
  not only about gauge fields.
- **Why it matters.** Brandon's fork decisions are priced without T3 ever being posed as a
  question with a possible negative answer. A no-go here changes the substrate fork's
  value; a live "three" changes it the other way.
- **Kill test.** Desk representation count: for each candidate "three", state the coupling
  it would need to a fermion sector and whether the primitive supplies it. **Kill
  condition:** one candidate with a stated, non-vacuous coupling route in the current
  primitive. Otherwise T3-for-the-primitive is closed-negative by counting, recorded as
  such. Grade D/I1.

## A-13 — Fluctuation corrections vs the two small numbers the programme now rests on

- **Idea.** Two load-bearing numbers are small: the competitor gap $2.9\times10^{-4}$ and
  the pinning eigenvalue $2.16\times10^{-3}$, both mean-field (saddle/one-mode) values at
  $\Theta=0.25$ with barrier/noise $7.44$. Fluctuation (one-loop / finite-$\Theta$)
  corrections to free-energy differences and to pinning curvature are unestimated anywhere
  in the record. If they are comparable to either number, the wedge ordering and the
  pinning sign are mean-field artefacts at the operating noise — and the noise fork (§3)
  stops being about prediction and becomes about whether T1's statements survive at the
  noise the simulations actually run.
- **Why it matters.** The programme's precision (gaps quoted to $10^{-17}$ tool agreement)
  is numerical, not physical. This candidate prices the physical error bar against the
  two numbers that carry the current conclusions.
- **Kill test.** Estimate one-loop correction to $\Delta f = f_{A_2A_2}-f_{D_4}$ at the
  gap minimum (Gaussian fluctuation determinant ratio, desk + small solves): if
  $|\delta\Delta f| \ll 2.9\times10^{-4}$ at $\Theta=0.25$, candidate dies. If comparable,
  P4's ordering needs a fluctuation caveat and A-07 becomes urgent.
- **Lane sketch.** Desk estimate first; compute only if the estimate is within $10\times$
  of the gap. **Kill condition:** correction $\ll$ gap. Grade cap C/I1.

## A-14 — The critical nucleus may be an interface, not a droplet (PS-R47-1, sharpened)

- **Idea.** PS-R47-1 warns G-D3a assumes a droplet saddle; its test is a two-centre seed.
  The sharper alternative is a slab/interface nucleus: in 4-D a planar $D_4$–uniform
  interface pair (or a single interface in a periodic box) is a critical configuration
  whose $\Delta F$ scales as $L^3$ (area) against the droplet's $L$-independent barrier.
  In the boxes actually used, which is lower is a computation, not an assumption — and an
  interface saddle has a different index structure (translation zero mode, capillary
  modes) that no droplet certificate would see.
- **Why it matters.** If the interface barrier is below the droplet barrier at working
  box sizes, the certified droplet saddle (when it comes) does not govern nucleation in
  those boxes, and G-D3b's law bands would measure the wrong object cleanly.
- **Kill test.** Compute $\Delta F$ for a planar interface configuration at e4 in the FP2
  box (1-D profile, cheap) and compare with $\Delta F_{hole}=87.6164$ same box: if the
  interface value exceeds the droplet value by a clear margin at all working boxes,
  candidate dies. **Kill condition:** interface $\Delta F$ above droplet $\Delta F$
  beyond error. Grade cap C/I1.

## A-15 — Finite-size scaling of the pinning eigenvalue: intrinsic or box?

- **Idea.** Run-46 showed the site oeee mode is box-insensitive between $n=8$ and $n=10$
  (1.2%). The hole mode exists at one box only. If $\lambda_p(\mathrm{hole})$ moves
  materially with $L$, the "index 1 at the hole" reading is a finite-box statement and
  the certificate, however obtained, certifies the box. The scaling $\lambda_p(L)$ also
  discriminates pinning (exponential in $\xi$, $L$-independent once $L\gg\xi$) from a
  box-quantised envelope mode ($L^{-2}$).
- **Why it matters.** G-D3a's closure condition is about the theory, not the box. This is
  the cheapest check that the object being certified is the theory's object — and it can
  run on the descriptive eigenvalue (residual-bounded, A-01) without waiting for a
  converged certificate.
- **Kill test.** Descriptive $\lambda_p$ at the hole in one larger box (search + single-o
  sector only, priced from measured FP2 costs, C171): if $\lambda_p$ changes by more
  than a frozen factor (say 2) or changes sign, the intrinsic reading dies.
  **Kill condition:** sign change or factor-$>2$ move. Grade cap C/I1.

---

## Sharpest three, in this hand's judgement

1. **A-01 / A-02** (count-not-vector; Schur deflation): the certificate stall is a method
   mismatch, not a physics obstacle — the sign information already in the record is
   $11\tau$ from threshold with a $77\times$ gap. Either route reopens FP2 on physics
   rather than iteration count.
2. **A-07** (one-mode truncation vs the $2.9\times10^{-4}$ gap): the runner-up's real
   threat is differential variational slack, and it is cheap to test.
3. **A-11** (identity question): the fork brief prices four decisions without asking what
   distinguishes IRH from generic $D_4$ pattern formation, or what would end the ToE
   claim. That question is upstream of all four.
