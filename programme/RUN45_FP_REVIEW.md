# FP_REVIEW — IRH run 45 first-principles close review (G-D3)

- **Rule:** dragon_swarm SKILL.md rule 8 (Brandon 2026-12-09 17:43 CST), run under `multi-agent-first-principles` + `first-principles-unification`.
- **Written:** 2026-12-10 ~02:10Z (2026-12-09 20:10 CST), one Dragon subagent (depth 2), after adjudication (`adj/ADJUDICATION.md`) and recount (90/45/27/14/4, unchanged).
- **Scope guard:** this file changes no frozen verdict, grade, recount, running lane or other file. Corrections are *proposed* (numbered from 101) for the coordinator to log. No physical noise value is stated. No extensive $F$ is compared across box sizes (only $L\to\infty$ extrapolated $\Delta F^*_\infty$, densities, or same-box ratios).
- **Independence:** every claim here is **I1** (one model family, one agent). Quick checks are single-tool numpy, so measured items are capped at **C/I1** and readings at **D/I1**.

## CLAIM and STATUS

**CLAIM.** Run 45's results break down into four smaller, separately attackable statements: (a) the barrier's $\varepsilon_r$-law at fixed $\eta$ is **unestablished** and reduces to finding a certified index-1 saddle at $4\varepsilon_r$ and $9\varepsilon_r$; (b) the barrier's $\eta$-shape near the operating point is much steeper than every record estimator (local exponent $\approx2.7$ in distance to the spinodal; $d\ln\Phi/d|\eta|\approx85$), so DC3's $\Theta_c(\eta)$ reading aid is high by $\approx2\times$ at $|\eta|=0.60$; (c) the t01 local-minimum result (L45-2) reduces, for $L\to\infty$, to a Bloch–Floquet stability check on a single $D_4$ cell, because its softest non-symmetry direction is a box-quantised **sideband** mode; (d) DC4's realisation effect reduces to locating a label boundary on a measure-preserving path between two realisations. Five freeze-ready lanes and one parked idea follow, with four proposed corrections (101–104).

**STATUS.**

| Check | Tool | Exit | Result |
|---|---|---|---|
| Q1 droplet size/amplitude, op vs DC5 vs DC1 fields (`/tmp/fp45/size_check.py`) | conda Python 3.11.16, NumPy 2.4.6, record `ga10core.py` | 0 | PASS (ran); DC5 is geometrically smaller, not only weaker |
| Q2 shell-orientation content of op, DC5, DC1, DC1b saddles (`/tmp/fp45/orient_check.py`) | same | 0 | PASS (ran); DC1b is not a clean $D_4$ droplet |
| Q3 crude min–max bound on #negative eigenvalues (`/tmp/fp45/inertia_bound.py`) | same | 0 | PASS (ran); bound useless ($\sim1.7\times10^5$) — completeness premise is real |
| Q4 short-ladder bias on the record op ladder (`/tmp/fp45/ladder_bias.py`) | same + SciPy `curve_fit` | 0 | PASS (ran); bias positive in every window |
| Q5 Fourier-shell content of L45-2's saved eigenvectors (`/tmp/fp45/vec_shells.py`) | same | 0 | PASS (ran); first non-symmetry direction has 0 power on $|n|^2=50$ |
| Q6 arithmetic on adjudicated numbers (`/tmp/fp45/nums.py`) | same | 0 | PASS |
| Independent adversarial killer (child agent) | — | — | **NOT RUN — this subagent cannot spawn children (depth 2/2).** A same-agent killer pass is in §6, labelled as such |
| Independent pattern-seeker (child agent) | — | — | **NOT RUN — same reason.** A same-agent pattern pass is in §7 |
| Literature credit checks | `browser_search` | n/a | Backofen–Voigt 2010, Zhang–Du 2012, Zhang–Zhang–Du 2014, Yin–Zhang–Zhang 2019, Tóth et al. 2011 resolve |

All quick checks: threads 1, `ulimit -v 2.5 GB`, peak RSS $\le256$ MB, total $<30$ CPU-s, no heavy lock, nothing written outside `/tmp/fp45/` and this file.

**Separated-hands disclosure (for the coordinator).** The task asked for two child agents (killer, pattern-seeker). The runtime forbids spawning at this depth. Sections 6 and 7 are same-agent passes written after the lanes were drafted, which is weaker than separate generators (multi-agent-first-principles: "Assigned dissent is weaker than a separate generator"). The coordinator may spawn an independent killer and pattern-seeker on this file before close; if not, the close report should state that the FP review's separated hands were same-agent.

---

## 1. Shadows (run-45 results and the record they touch)

| ID | Shadow | Source | Recorded grade | Type |
|---|---|---|---|---|
| S1 | DC1 $4\varepsilon_r$ critical point: $\Phi=1.5702$, $\rho=2.912$; index $\ge2$ ($p1$ negative $-0.012677$ after translation constraint) | EXP-DC1, ADJ R1, corr. 97 | NOTDONE; object not a barrier | computation (invalid object) |
| S2 | DC1b $9\varepsilon_r$ critical point: $\hat\Phi=1.177\pm0.019$, index $\gg1$ ($p0$: $-0.758$, $-0.194\times3$; $p1$: $-0.396$, $-0.037$; $p2$: $-0.193$; $p3$: $-0.038$) | RESULTS_45b, ADJ R2 | NOTDONE | failure |
| S3 | DC5: $\Phi(-0.60)=19.909/64=0.311$, certified index 1 all sectors at $n_0=12$; $\hat R=0.157$ (short op ladder) / $0.167$ (long op ladder) | ADJ R3 | KILL of PS-DC-6, C/F3/I1 | computation |
| S4 | Op saddle (run 13): index 1 all 16 sectors at $12\pi,16\pi$; classes 0–2 at $20\pi$; **no index check $22\pi$–$32\pi$**; run 45 re-certified $n=12$ all classes | run13 a-ga10, v-ga10; RESULTS_45b | F3/I1 (F2/I1 at $12\pi$) | computation |
| S5 | t01 local min mod translations at P2, $L=5\pi$, $N=48$; first non-symmetry value $0.44698950642\ldots$ in the **odd** sector; even-sector lowest $0.66836$; Krylov completeness carried | ADJ R4, verdict45.json | MET, C/F3/I1 | computation |
| S6 | DC4: s38 nonD4 on both $N=32$ and $N=48$ at identical continuum IC; controls D4 on both | ADJ R5 | MET, C/F3/I1 | computation |
| S7 | DC2: lower wedge edge $0.5671599$ (D4/fcc12), not $1/\sqrt3$; thin margin | ADJ R6 | KILL, C/I1 | computation |
| S8 | Short op ladder ($n\le18$) extrapolates to $126.75$ vs long $119.06$ | corr. 100 | record fix | failure (method) |
| S9 | PS-R45-14's $\rho$-ratio prediction $[1.10,1.50]$ for DC5: measured $R_{eq,\infty}$ ratio $7.08/10.465=0.677$ | RESULTS_45b; PS file | (sub-claim of a KILLED PS) | failure |
| S10 | DC3 E1 curve assumes an $\eta$-independent envelope/full-field ratio | compute/RESULTS.md | D/I1 | assumption |
| S11 | Run-17 "GRID drives s38" withdrawn → realisation effect | corr. 98 | record fix | failure |
| S12 | v95 l.616 (IRH main 773a589) states $\Phi=1.570$ at $4\varepsilon_r$ and "the barrier depends on $\varepsilon_r$ beyond leading order (C, I1)" | `programme/v95/IRH_v95_draft.tex:616` | C/I1 as printed | manuscript text resting on S1 |

## 2. Questions (1)–(4) applied to each run-45 result

### 2.1 DC1 / DC1b ($\varepsilon_r$-law)

- **(1) Breakdown.** The question "is $\Phi$ $\varepsilon_r$-free at fixed $\eta$" splits into: (1a) *existence* of an index-1 uniform→$D_4$ saddle at each $\varepsilon_r$; (1b) *identity* — that saddle connects the uniform basin to the crystal basin; (1c) *value* $\Delta F^*_\infty$ with an unbiased box extrapolation; (1d) *law* — fit across $\ge3$ certified points. Run 45 failed at (1a) for both new points. Nothing about (1d) is known.
- **(2) Scaling.** The natural variables are $\Phi(\eta,\varepsilon_r)$ and $\rho=R_{eq}q_0\sqrt{\varepsilon_r}$. With DC1 invalid (corr. 97), the only certified points are at one $\varepsilon_r=0.010677$ (two $\eta$ values). **The $\varepsilon_r$-law is unestablished in either direction** (ADJ R1).
- **New quick-check observation (Q2, C/I1).** Shell power on the 24 axis-star directions: op $1.0000$, DC5 $0.9999$, DC1 $0.9944$, **DC1b $0.8328$**, and DC1b's six coordinate-pair fractions are unequal ($0.1683$ to $0.1654$) while op/DC5 are exactly $1/6$ each. DC1b is not a permutation-symmetric $D_4$ droplet; 17% of its shell power is on mixed directions.
- **Carrier periods per droplet radius** $R_{eq}q_0/(2\pi)$: op $4.71$, DC5 $3.19$, DC1 $2.24$, DC1b $1.31$ (arithmetic, C/I1). Index 1 held at $4.71$ and $3.19$ and failed at $2.24$ and $1.31$. At fixed $\eta$ this number scales as $\varepsilon_r^{-1/2}$, so raising $\varepsilon_r$ necessarily drives the droplet into a few-period "cluster" regime. This reading was first flagged by the run-45 pattern-seeker (PS-R45-3, "the line between a crystallite droplet and a single localized bump blurs"); credit there, not new here.
- **(3) Inherited assumptions** — see §3 rows A1–A6.
- **(4) Lanes:** L46-A0, L46-A (§5).

### 2.2 DC5 ($\eta$-shape)

- **(1) Breakdown.** $\Phi(\eta)$ at fixed $\varepsilon_r$ splits into a near-spinodal branch ($|\eta|\to1/\sqrt3$) and a near-coexistence branch ($|\eta|\to\eta_u$, thin wall). DC5 sits between.
- **(2) Scaling (C/I1 arithmetic on adjudicated numbers):** with $\Phi_{op}=119.06/64=1.8603$ (long ladder) and $\Phi(-0.60)=0.3111$, the local exponent in $\delta=|\eta|-1/\sqrt3$ is $\ln(0.167)/\ln(0.5190)=2.73$ ($2.83$ with the short-ladder ratio 0.157). Mean-field near-spinodal theory in $d=4$ gives exponent $1$ (Klein–Unger type counting; DC3's E3). So $|\eta|=0.60$ ($\delta=0.0226$) is **not** in the asymptotic near-spinodal regime. $d\ln\Phi/d|\eta|=85.2$ between the two points.
- **Droplet size (Q1, C/I1).** At the same box $n=12$: core amplitude / one-mode $A^*$ is $0.727$ (op) vs $0.499$ (DC5); half-maximum radius $R_{1/2}$ (from the 4-volume where the local amplitude exceeds half its core value) is $9.21$ (op) vs $6.61$ (DC5), ratio $0.717$; $R_{eq}$ ratio $0.669$. So the DC5 nucleus is **geometrically smaller, not just weaker**: my pre-check hypothesis that the $R_{eq}$ drop was an amplitude-weighting artefact of the $R_{eq}$ definition is **killed** (it would have needed $R_{1/2}$ ratio $\ge1$). Toward the spinodal side the nucleus shrinks: driving-force (thin-wall-like) behaviour, not near-spinodal divergence. $\kappa=\Phi/\rho^4$: $0.02126$ (op) vs $0.01697$ (DC5), ratio $0.798$ (C/I1 arithmetic).
- **Consequence for DC3 (proposed corr. 102):** E1 gives $\Phi_{E1}(-0.60)=0.620$, the certified value is $0.311$; the envelope/full-field ratio is $550.93/119.06=4.63$ at $\eta_{op}$ and $183.6/19.909=9.22$ at $-0.60$. E1's $\eta$-independence assumption is refuted at one point; the $\Theta_c$ curve is high by $\approx2\times$ at $|\eta|=0.60$. Above $|\eta_{op}|$ nothing is measured.
- **(3)** DC5's index was certified at $n_0=12$ only; its ladder ran to $n=18$ (A3). Its short ladder has $L_{max}/R_{eq,\infty}=7.99$, which by Q4 suggests a small positive bias (A4).
- **(4) Lane:** L46-B.

### 2.3 L45-2 (t01 local minimum)

- **(1) Breakdown (Q5, C/I1).** The saved lowest odd-sector vector (value 0.44699) has **zero** power on the occupied shell $|n|^2=50$ and its power on $|n|^2=51$ (0.739), $41$ (0.146), $61$ (0.097): it is a **sideband (wavelength-modulation) mode** of the $5D_4$ star, with the minimal box-allowed offset. The even-sector lowest vector (0.66836) is 93.7% on $|n|^2=50$: an on-shell rearrangement. So in this box the softest direction is a modulation, not a rotation toward an on-shell competitor. Caveat: values are levels of the congruent operator $B$ (metric $M=(\omega^2+1)^{-1}$), so the ordering of 0.447 vs 0.668 is metric-dependent; only signs are physical (conversion TABLE: $B$ levels not convertible).
- **(2) Scaling.** In a box of side $L$ the minimal sideband offset is $2\pi/L$. As $L\to\infty$ sideband values go continuously to the translation zero modes (phase Goldstone branch). So the $0.447$ gap is a box quantity; the box-free content of "t01 is a local minimum" is **Bloch–Floquet stability**: $\min_{\mathbf q\in BZ}\lambda_{min}(H(\mathbf q))\ge0$ with zeros only at $\mathbf q=0$ translations. Its long-wave limit is positivity of the elastic–density stiffness (Born-type criteria). Standard method for periodic patterns (Eckhaus/Floquet analysis; PFC elastic constants Elder–Grant 2004) — not new; new to the record.
- **(3)** Krylov completeness (A2); one box, one seed, commensurate wavenumber $k=q_0$ exactly (A8).
- **PS-R45-8** (parked to this review: "soft cluster points toward fcc12") — **killed for the first non-symmetry direction** by Q5: an odd-sector vector carries no $|n|^2=50$ power, so it has no on-shell competitor content. The even-sector on-shell direction (0.668) remains untested for fcc12 vs hex6 content (D).
- **(4) Lane:** L46-C.

### 2.4 DC4 (same realisation, two grids)

- **(1) Breakdown.** "Realisation effect" splits into: which feature of the s38 initial condition decides nonD4, and how close s38 is to a label boundary in IC space.
- **(2) Scaling.** $\tilde D$ is matched by construction, so the residual variable is the realisation itself (a point in IC space under the Gaussian measure). The population question (fraction of the IC measure ending $D_4$) is what G-D3 needs.
- **(3)** Three realisations at one point and box (A9).
- **(4) Lane:** L46-D.

### 2.5 DC2 (wedge edge)

- No new lane: the result is exact one-mode algebra (C/I1; edges B/I1 in v95). Inherited: competitor hull completeness (the edge moves to 0.5526 with hex6 alone; IMPLICATIONS §3.2). Already registered; not repeated.

## 3. Inherited assumptions (labelled map)

| # | Assumption | Label | Where it bit or may bite | Why adopted |
|---|---|---|---|---|
| A1 | A Newton–MINRES critical point reached from a radial-envelope seed is the nucleation saddle | INHERITED (run 13) | DC1 (index $\ge2$), DC1b (index $\gg1$). Newton converges to the nearest critical point of any index | Worked at the op point, where the droplet spans 4.7 periods |
| A2 | Eigen-solver completeness (LOBPCG $k=4$–6 per class; ARPACK $k=6$) | INHERITED, carried premise | every saddle index (run 13, DC1, DC1b, DC5) and minimum certificate (runs 16, 18, 44, 45). Q3: the crude comparison bound $H\ge H_m+\min_x(f_3\varphi+3\varphi^2)$ allows up to 166,960 (op, DC5) / 162,136 (DC1) negative directions, so there is no cheap rigorous count | no affordable rigorous inertia method locally |
| A3 | Index certified at one or two boxes persists along the whole ladder | INHERITED | op: no index check at $22\pi$–$32\pi$ (run 13 V-report: "supported but not certified"); DC5: $n_0=12$ only, ladder to 18; DC1: $n=10$, $p0$ only | cost of Hessians at large boxes |
| A4 | Short-ladder extrapolation is unbiased | INHERITED → refuted at op (corr. 100; Q4 quantifies) | DC5's $X_{op}$; any lane with $L_{max}<\sim7R_{eq,\infty}$ | local memory caps |
| A5 | Index guard in the $p0$ class suffices | INHERITED (EXP-DC1 G3) | DC1 (corr. 97). **Record scan** (grep of `swarm/` run reports and adjudications for index/negative-eigenvalue statements; other directories not scanned): the only full-field saddle certified in $p0$ alone is **DC1**. Partial certifications: run-13 op saddle (all sectors at $12\pi,16\pi$; classes 0–2 at $20\pi$; none above); DC5 (all sectors, one box); run-18 triad-leak competitor minimum (even/odd blocks, Julia dense Hessian on a 2112-mode **subspace**); run-16 D-1601c (multiplicities uncertified, superseded by L45-2); envelope saddle 550.93 and DC3-E1 (radial-envelope objects; full-space index undefined) | cheapness |
| A6 | Fixed $dx\,q_0=1.481$ (6 pts/$\pi$, 4.24 points per carrier wavelength) is adequate at every $\varepsilon_r$ | INHERITED (EXP-DC1 "same $dx$") | at $9\varepsilon_r$ harmonics are $\approx3\times$ larger ($\propto\sqrt{\varepsilon_r}$); the second harmonic $2q_0=5.66$ sits just below Nyquist $k=6$ and the third aliases. G2 checked resolution at $n_0$ only. Possible contributor to DC1b's index failure (untested) | record convention at op |
| A7 | "Same $\eta$" = same physics across $\varepsilon_r$ (PS-R45-12: relative wedge position $x$ moves $0.387\to0.422$) | INHERITED (O2 framing) | every fixed-$\eta$ comparison; PS-R45-12's own reading used DC1, so its "not a reparametrisation effect" conclusion is void until certified points exist | leading-order scaling |
| A8 | Results at the commensurate box ($k=q_0$ exactly, $L=5\pi$) represent $\mathbb R^4$ | INHERITED | L45-2, DC4, all G-D3 labels | periodic boxes |
| A9 | Three realisations represent the IC measure | CONVENTION (stated as not a population statement) | DC4 | cost |
| A10 | The relevant barrier is the $Z_2^4$-even, permutation-symmetric saddle with the $D_4$ star axis-aligned | INHERITED (ga10 parity reduction) | a lower non-symmetric saddle (faceted, off-centre, mixed-orientation, or two-step via a non-$D_4$ precursor) would give a lower barrier. Non-classical critical-nucleus shapes are documented in phase-field models (Zhang–Chen–Du, PRL 98, 265703, 2007) and amorphous/two-step precursors in PFC (Tóth, Pusztai, Tegze, Tóth, Gránásy, PRL 107, 175702, 2011) | exact, cheap sector reduction |
| A11 | $R_{eq}$ (shell intensity / bulk one-mode $A^*$) measures droplet size | CONVENTION (run 13) | tested by Q1: geometric $R_{1/2}$ tracks $R_{eq}$ within ~7% between op and DC5 — **holds here** (C/I1) | definition |

## 4. Proposed corrections (for the coordinator's log; nothing edited here)

**101 — propagate correction 97 to every place that states the $\varepsilon_r$-dependence as established.** Found by grep (not exhaustive outside these paths):
- IRH main `programme/v95/IRH_v95_draft.tex:616` (HEAD 773a589): "$1.570$ at $4\varepsilon_r$, the same $\eta$, so the barrier depends on $\varepsilon_r$ beyond leading order (C, I1)". Proposed reading: "the $\varepsilon_r$-dependence of $\Phi$ at fixed $\eta$ is unestablished: the only certified index-1 barriers are at $\varepsilon_r=0.010677$" — a manuscript edit, so Brandon's word / coordinator merge rules apply.
- `dimensionless-conversion-2026-12-09/IMPLICATIONS.md` §3 items 3 ("barrier is not $\varepsilon$-free at the 15% level"), 7 ("DC1's 15.6% sets the tolerance"), 8 (G-A9 "because the barrier is now measured (DC1)"), and §4 G-A10 row; `gaps/GAP_IMPACT.md` l.230–231 (incl. the G-A5 "15.6% tolerance"); `gaps/ADVANCEMENTS.md` l.42; `compute/RESULTS.md` DC3 caveat; `compute/dc3/README_THETA_C.md` l.29.
- MEMORY.md line "the barrier is NOT $\varepsilon_r$-free (DC1: $\Phi=1.570$ vs the predicted 1.86, NOTDONE)" (parent's file).
- The G-A5 freezing tolerance for fixed-$\eta$ comparisons has no measured basis now; until L46-A lands, any lane using one must state it as a choice.

**102 — DC3's E1 assumption refuted at one point.** Envelope/full-field ratio $4.63$ at $\eta=-0.621$ vs $9.22$ at $\eta=-0.60$; E1 overestimates $\Phi(-0.60)$ by $\times1.99$ ($0.620$ vs $0.311$). The $\Theta_c$ curve (frozen EXP-DC3, reading aid D) is high by $\approx2\times$ at $|\eta|=0.60$ and unmeasured above $|\eta_{op}|$. Annotate, do not edit the frozen file. (C/I1 arithmetic on adjudicated values.)

**103 — correction 100 quantified (refinement, Q4, C/I1).** On the record op ladder (`run13/w-ga10/logs/t6_extrap.log`), truncated windows give: $n_{max}=18$: Aitken $124.71$ (+4.7%), exp-3 on last 4 boxes $126.46$ (+6.2%), Yukawa-$L^{-3/2}$ $150.1$; $n_{max}=20$: Aitken +2.0%; $n_{max}=22$: +0.7%; $n_{max}=24$: +0.25%; $n_{max}=28$: +0.02%. **Bias is positive in every window**, so a monotone-increasing ladder gives a bracket $[\Delta F(L_{max}),\ \text{extrapolation}]$. Bias falls below 1% at $L_{max}\approx6.6R_{eq,\infty}$ ($\approx6$ fitted decay lengths). Proposed design rule: ladder to $L_{max}\ge7R_{eq,\infty}$ or report the bracket. DC5's ladder has $L_{max}/R_{eq,\infty}=7.99$, so its own bias is plausibly $<1\%$ and positive (assumes the op calibration transfers); the KILL margin is unaffected.

**104 — PS-R45-14 sub-claim and PS-R45-8 dispositions (addendum, no verdict change).** PS-R45-14's $\rho(-0.60)/\rho(-0.621)\in[1.10,1.50]$ failed (0.677; geometric $R_{1/2}$ ratio 0.717 at $n=12$) — record alongside the existing KILL. PS-R45-8 ("soft cluster points toward fcc12"), parked to this review, is **killed for the first non-symmetry direction** (Q5: zero power on $|n|^2=50$); the even on-shell direction stays untested.

## 5. Freeze-ready lanes for run 46

Common rules for all lanes: LOCAL_COMPUTE_RULES (flock `~/workspace/.locks/heavy.lock`, `ulimit -v 4194304`, threads 1, `OPENBLAS_CORETYPE=Haswell`, explicit conda python, setsid nohup chains with boot_id done markers, rc on the next line, dead-boot guard); restart/timeout/OOM/EDQUOT ⇒ NOTDONE; eigenvectors saved; checker under conda 3.11.16 and system 3.12.3; a planted negative control per lane; anything $>100$ MB retained needs the coordinator's word. Each EXP must re-freeze these designs in its own words before computing.

### L46-A0 (cheap, run first) — unstable-manifold upper bounds from the invalid DC1/DC1b objects

- **Problem.** DC1 and DC1b are critical points of index $>1$, so they are not barriers. Do they at least bound the mountain-pass barrier from above?
- **Hypothesis.** For each, following the lowest $p0$ eigenvector $\pm v_0$ by a mass-conserving gradient flow reaches the uniform state on one side and a grown crystal on the other. Then the box-$L$ mountain-pass level satisfies $\Delta F_{MP}(L)\le\Delta F_P(L)$, because energy decreases monotonically along both flow branches, which together form a uniform→crystal path whose maximum is at $P$ (standard minimax reasoning; Ambrosetti–Rabinowitz 1973 — not new).
- **Method.** Fields: DC1 largest box (`dimensionless-conversion…/compute/dc1/ckpt_lad.npz`, $n=16$), DC1b largest box (`w-l1b/work/ckpt_dc1b_lad.npz`, $n=17$); recompute $v_0$ at that box (record `t2_spec.py`, $p0$). Perturb $\pm10^{-3}\|\varphi\|v_0$; semi-implicit $H^{-1}$ (Cahn–Hilliard) gradient flow in the even sector until $\|\nabla F\|_{rel}<10^{-8}$ or energy plateau. Endpoint classes: UNIFORM (shell power $<10^{-6}$ of start), CRYSTAL (shell intensity $>2\times$ start and growing to box-filling), OTHER (converged non-uniform non-crystal), STALLED (no class within the cap). Positive control: op saddle $n=16$ (index 1) must give {UNIFORM, CRYSTAL}. Negative control: perturb along a positive-curvature $p2$ vector — flow must return to $P$'s neighbourhood or the classifier is broken.
- **Frozen kill / bands (per point; every region covered).** BOUND: endpoints exactly {UNIFORM, CRYSTAL} ⇒ $\Phi_{MP}(L)\le\Delta F_P(L)/64$ at that box. NO-BOUND: both branches same class, or any OTHER. NOTDONE: STALLED, control failure, guard failure. The hypothesis "the object lies on a uniform→crystal path" is killed by NO-BOUND.
- **Price.** $\le1$ CPU-h total, peak $\le1.5$ GB, disk $\le150$ MB transient, $\le10$ MB retained (endpoint summaries; flow fields not kept).
- **Grade cap.** Logic B (theorem-level given endpoints); numbers C/F3/I1. A bound is per box; it is not an extrapolated barrier.
- **Why first.** BOUND at both points gives a free initial string through $P$ for L46-A and an inequality on $\Phi$ that needs no saddle.

### L46-A (lead) — certified index-1 saddles at $4\varepsilon_r$ and $9\varepsilon_r$; the $\varepsilon_r$-law re-tested

- **Problem.** Run 45 never obtained an index-1 uniform→$D_4$ saddle away from $\varepsilon_r=0.010677$ (ADJ R1, R2). The $\varepsilon_r$-law of $\Phi$ at fixed $\eta$ (O2 and its two-term variants) is untested.
- **Hypotheses (frozen together, a rival kept alive).** H0 ($\varepsilon_r$-free): $\Phi_4,\Phi_9\in1.8603(1\pm0.10)$. H-lin: $\Phi=\Phi_0+a\varepsilon_r$. H-sqrt: $\Phi=\Phi_0+b\sqrt{\varepsilon_r}$. H-x (PS-R45-12): $\Phi$ depends on the relative wedge position $x$ only, which predicts $\Phi_{op}<\Phi_4<\Phi_9$ (since $x$ rises $0.387\to0.399\to0.422$ and $\Phi$ rises with $|\eta|$). PS-FP45-1 (§7): no smooth two-term law, because $9\varepsilon_r$ is in the cluster regime.
- **Points (exact, from EXP-DC1/EXP-4501b).** $\eta=-0.620988$; $4\varepsilon_r=41/960$: $r=-12/5$, $\bar\psi=-52/75$; $9\varepsilon_r=369/3840$: $r=-349/60$, $\bar\psi=-181/150$ ($q_0^2=8$, $u=v=1$). Optional fourth point $2\varepsilon_r=41/1920=0.0213542$: $r=-31/30$, $\bar\psi=-0.392630$ (irrational; derived as $1/3+8\sqrt2\psi'_{op}$), droplet $\approx3.3$ periods, continuum regime.
- **Method.**
  1. Saddle search, two methods: (i) high-index saddle dynamics *downward* from the DC1 / DC1b critical points to index 1 (Yin, Zhang & Zhang, SIAM J. Sci. Comput. 41, A3576, 2019); (ii) climbing-image string between UNIFORM and CRYSTAL endpoints (initial string from L46-A0's flow branches; string method for PFC critical nuclei: Backofen & Voigt, J. Phys.: Condens. Matter 22, 364104, 2010; mass-conserving dimer variant: Zhang, Zhang & Du, Commun. Comput. Phys. 16, 781, 2014). Not new as methods.
  2. Identity guard: $\pm v_0$ flows from the found saddle reach {UNIFORM, CRYSTAL} (L46-A0 classifier).
  3. Index certificate: all five parity classes (all 16 sectors) at $\ge2$ boxes **including the largest**, LOBPCG $k=6$ per class with deflation, $\tau=10^{-3}|\lambda_0|$; $p1$ translation-constrained; plus a permutation-symmetry report (pair fractions as in Q2). Completeness carried (A2).
  4. Resolution: $8/\pi$ production at $9\varepsilon_r$ (A6) with a $10/\pi$ check at the largest feasible box; $6/\pi$ at $4\varepsilon_r$ with an $8/\pi$ check at the **largest** box.
  5. Ladder: continue to $L_{max}\ge7R_{eq}(L_{max})$ (corr. 103); report the bracket $[\Delta F(L_{max}),\ \text{models' max}]$ and the models' midpoint.
- **Statistic.** $\Phi_4$, $\Phi_9$ as brackets $[\ell,h]$; $\Phi_{op}=1.8603\pm0.0005$ (record long ladder).
- **Frozen bands (first match; all regions covered).**
  - G: any guard, identity, index or control failure; restart/OOM ⇒ **NOTDONE**.
  - E: both brackets inside $[1.674,2.046]$ ⇒ **EPSFREE** (H0 met).
  - Otherwise define $\Phi_9^{lin}=\Phi_{op}+\tfrac83(\Phi_4-\Phi_{op})$ and $\Phi_9^{sqrt}=\Phi_{op}+2(\Phi_4-\Phi_{op})$, using $\Phi_4$'s midpoint, with tolerance $t=\max(0.03,\ 2\times$ combined bracket half-width$)$:
    - **LIN** if $|\Phi_9^{mid}-\Phi_9^{lin}|\le t$ and $|\Phi_9^{mid}-\Phi_9^{sqrt}|>t$;
    - **SQRT** if the reverse;
    - **BOTH** (undecided; sharpen with the $2\varepsilon_r$ point) if both $\le t$;
    - **NEITHER** if both $>t$ ⇒ the two-term law is killed on $[\varepsilon_r^{op},9\varepsilon_r]$.
  - H-x is killed by $\Phi_4^{h}<\Phi_{op}$ or $\Phi_9^{h}<\Phi_4^{\ell}$ (reported in every band).
  - Planted control: a doctored $\Phi_9$ equal to $\Phi_9^{lin}$ must read LIN.
- **Price (from run-45 PRICING scaled; first chunk to be measured).** Per point: saddle search 2–5 CPU-h, ladder $\le1$ CPU-h, Hessians all classes at 2 boxes $\le1.5$ CPU-h ⇒ 8–15 CPU-h total for two points (+4–6 for $2\varepsilon_r$). Peak RSS $\le2.5$ GB ($49^4$ at $8/\pi$, $n\le12$ for $9\varepsilon_r$). Disk $\le0.5$ GB per chunk; retained eigenvectors $\approx0.6$–1.2 GB (needs the coordinator's word; run-45 deflation files were 20–269 MB each).
- **Grade cap.** C/F3/I1 (one numpy code family). F2 needs a binary-independent second route within 1% (as in run 13).
- **What it closes.** The sharpest open sub-question of G-D3(ii)/G-A10 (the $\varepsilon_r$-law). It does not close G-D3.

### L46-B — $\eta$-shape of the certified full-field barrier, scaling-aware

- **Problem.** $\Theta_c(\eta)=\Phi(\eta)/\ln(\nu Vt)$ needs $\Phi(\eta)$; only two certified points exist and DC3's E1 shape is refuted at one (corr. 102).
- **Hypotheses (rivals).** LOGLIN: $\ln\Phi$ linear in $|\eta|$ with slope 85.2 (through op and DC5). E1-shape: $\Phi\propto\Phi_{E1}$ locally. MF: near-spinodal mean-field $\Phi\propto\delta^1$ anchored at DC5. TW: thin wall $\Phi\propto(\eta_u-|\eta|)^{-3}$ anchored at op.
- **Stage 1 (op $\varepsilon_r=41/3840$), $|\eta|=0.59$** ($\delta=0.01265$; droplet small, feasible). Predicted $\Phi(0.59)/\Phi(0.60)$: LOGLIN $0.427$, E1-shape $0.471$, MF $0.558$.
  - Bands on the ratio (bracket midpoint; precision $\sigma\le0.02$ required, else NOTDONE): **STEEPER** $<0.40$; **LOGLIN** $[0.40,0.45)$; **E1** $[0.45,0.51)$; **MF** $[0.51,0.61]$; **SHALLOWER** $>0.61$.
- **Stage 2 ($4\varepsilon_r$, after L46-A yields $\Phi_4$), $|\eta|\in\{0.60,0.645,0.665\}$.** Boxes are half the op size at fixed $\eta$, so $|\eta|=0.645$, which is out of local memory at the op $\varepsilon_r$, becomes affordable.
  - **Transfer guard** (tests the inherited assumption that the shape ratio is $\varepsilon_r$-independent): $\Phi(0.60,4\times)/\Phi_4$ vs $\Phi(0.60,op)/\Phi_{op}=0.167$ — TRANSFER if within 15%, else NO-TRANSFER (stage-2 shape then applies at $4\varepsilon_r$ only).
  - Predicted $\Phi(0.645)/\Phi(0.621)$ at $4\varepsilon_r$ ($\eta_u(4\varepsilon_r)\approx0.6867$, linear interpolation of DC2's table): LOGLIN $7.74$, TW $3.91$, E1 $\approx3.35$.
  - Bands: **SHALLOW** $<2.8$; **TW/E1** $[2.8,4.6]$; **INTERMEDIATE** $(4.6,6.2)$; **LOGLIN** $[6.2,9.6]$; **STEEP** $>9.6$.
  - $0.665$ is descriptive (may be NOTDONE on memory).
- **Method.** Run-45 DC5 recipe (same code, all-sector index at the largest box, corr. 103 ladder rule), plus L46-A's identity guard.
- **Price.** Stage 1 ≈3 CPU-h; stage 2 ≈4 CPU-h per point ⇒ ≈15 CPU-h; peak $\le3$ GB (measured first chunk decides $0.665$); disk as L46-A.
- **Grade cap.** C/F3/I1. Output: $\Phi(\eta)$ at one or two $\varepsilon_r$, stated without any physical noise value.

### L46-C — Bloch–Floquet stability of $D_4$ at P2 (box-free extension of L45-2)

- **Problem.** L45-2 is a one-box statement ($L=5\pi$), and its gap is a box-quantised sideband (Q5). Is t01's crystal linearly stable in $\mathbb R^4$?
- **Hypothesis.** At P2 ($r=-0.5475$, $\bar\psi=-0.2$, $q_0^2=8$), the $D_4$ crystal is Bloch-stable. That means $\lambda_{min}(H(\mathbf q))\ge-\tau$ for every Bloch vector $\mathbf q$ in the Brillouin zone, with near-zero values only on the translation branch as $\mathbf q\to0$. It also means that the long-wave elastic–density stiffness (three cubic-type elastic constants of the $B_4$-symmetric crystal plus the density coupling) is positive definite. Two lattice constants are tested: (a) the box-imposed $k=q_0$ exactly (t01's), and (b) the $f$-minimising isotropic dilation at fixed mean.
- **Method.** Single conventional cell of side $\pi$ (the real-space period of the reciprocal lattice $2D_4$ at $|k|^2=8$), 6 and 8 points per $\pi$. Field: minimise $f$ in the cell from the one-mode seed, then check it against t01 at P2 (t01 restricted to one cell must reproduce $f$ to $10^{-10}$). Bloch Hessian $H(\mathbf q)$ via the shifted symbol $(\mathbf k+\mathbf q)$; lowest 4 eigenvalues by eigsh on an irreducible-wedge $\mathbf q$-grid ($B_4$ order 384; mesh 8 and 12 per reciprocal axis). Long-wave constants from finite strains of the cell.
  - Controls: (+) $\mathbf q=0$ must return 4 translation near-zeros; (−) a planted point outside the $D_4$ band (e.g. $|\eta|=0.70$ at the same $\varepsilon_r$, $D_4$ unstable to uniform) must produce a negative value or a melted cell.
- **Frozen bands.** **STABLE**: $\min_{\mathbf q}\lambda_{min}\ge-\tau$ on both meshes and all long-wave constants $>0$, at both lattice constants. **UNSTABLE**: some $\lambda<-\tau$ robust under mesh refinement, or a negative long-wave constant (state which). **SPLIT**: stable at one lattice constant only. **NOTDONE**: control or guard failure. $\tau=10^{-8}$ relative to $\|H\|$, frozen from a rounding estimate.
- **Not new** (Floquet–Bloch and Born-type stability; PFC elastic constants, Elder & Grant, PRE 70, 051605, 2004). New to the record. It ties to G-C8's elastic sector (CLM-002) but does not touch Route A or EXP-004.
- **Price.** $\le0.5$ CPU-h, $\le0.5$ GB, $<20$ MB disk. **Grade cap** C/F3/I1 (completeness on the mesh carried).
- **Value.** With L45-2 it upgrades "local minimum in one box" to "linearly stable crystal in $\mathbb R^4$ at P2", or exposes a long-wave instability that the box hides.

### L46-D — label boundary between s38 and a $D_4$ realisation (DC4 follow-up)

- **Problem.** DC4 shows s38's nonD4 end is a property of the realisation. What separates it from $D_4$ realisations?
- **Hypothesis.** On the measure-preserving path $\mathrm{IC}(\theta)=\cos\theta\,\mathrm{IC}_{s38}+\sin\theta\,\mathrm{IC}_{s01}$, $\theta\in[0,\pi/2]$ (white-noise measure and $\tilde D$ preserved; linear mixing $\alpha a+(1-\alpha)b$ would not preserve the measure — killer K-6), the end label changes **exactly once**.
- **Method.** Frozen run-14 driver at P2, $L=5\pi$, $N=32$, 9 equally spaced $\theta$, then bisection to $\Delta\theta=\pi/64$ around each flip. Record each IC's projection onto the near-shell $D_4$-star orbit amplitudes at the linear stage. Control: $\theta=0$ and $\pi/2$ must reproduce DC4's labels bit-identically.
- **Frozen bands.** **ONE-FLIP** (a single boundary $\theta^*$; report the linear-stage projections either side). **MULTI-FLIP** ($\ge2$ flips: the label is not a monotone function of the linear content — sensitive nonlinear stage). **NO-FLIP** (all $D_4$ or all nonD4 inside $(0,\pi/2)$; the endpoints' labels still hold). **NOTDONE** (endpoint reproduction fails).
- **Price.** 9–15 runs at $N=32$; per-run time to be re-measured locally (run-14 timing is from the VM); estimate $\le3$ CPU-h, $\le1$ GB, $<50$ MB retained.
- **Grade cap.** C/F3/I1, one path. Not a population statement. It bears on G-D3's seed-source item, since "realisation decides" turns into "which IC feature decides".

### L46-E (PARKED idea, not run-46) — rigorous inertia without Krylov completeness

- **Problem.** A2 underlies every index and minimum certificate in the record. Q3 shows the global comparison operator gives no usable count.
- **Idea.** A localized comparison operator: $f_3\varphi+3\varphi^2<0$ only inside the droplet, so split space into a near-shell, near-core finite block (Galerkin) plus a complement bounded below by $H_m-\|W\|$. Then apply Lehmann–Goerisch / Temple-type lower bounds to the block. This is the computer-assisted eigenvalue-enclosure tradition (Plum; Nakao–Plum–Watanabe), which is not new as a method.
- **Kill.** The required block dimension exceeds local memory at the op point (estimate first on $n=12$).
- **Why parked.** Unpriced, probably VM-scale; value is certificate quality, not a new physical fact. Grade cap if done: B for the index (two independent methods).

### L46-F (record lane, no compute)

Log corrections 101–104. Add an "index-certification status" column to the G-D3/G-A10 barrier table (A5 scan). Add the ladder rule $L_{max}\ge7R_{eq,\infty}$ or bracket (corr. 103) to the run-46 freeze template.

**Recommended run-46 order:** L46-A0 → L46-A (lead) → L46-C (cheap, can run in a lock gap) → L46-B stage 1 → L46-D; L46-B stage 2 after L46-A.

## 6. Adversarial killer pass (same agent — NOT a separated hand; see disclosure)

| # | Target | Objection | Disposition |
|---|---|---|---|
| K-1 | A0 | Flows from a high-index point (DC1b: 7 negative values across the five class representatives, ≈22 if each class's multiplicity $\binom4p$ applies, which holds only approximately since its permutation symmetry is broken) can approach another saddle and appear to stall; a finite-time endpoint can be misclassified | **REGISTER**: STALLED band ⇒ NOTDONE; classifier thresholds frozen; negative control added |
| K-2 | A | Downward saddle dynamics can land on an index-1 saddle between two non-uniform patterns (wrong transition) | **REGISTER**: identity guard ($\pm v_0$ flows → {UNIFORM, CRYSTAL}) is mandatory |
| K-3 | A | With three points and two-parameter forms, NEITHER may reflect a regime crossover, not "no law"; the $9\varepsilon_r$ droplet is ~1.3 periods | **REGISTER**: NEITHER is read as "no two-term law on this range"; optional $2\varepsilon_r$ point keeps three continuum-regime points |
| K-4 | A | $\Phi_{op}$ from run 13 is index-certified only up to $20\pi$ (A3); the reference itself carries the persistence premise | **REGISTER**: A adds an op-point all-class check at $n=20$ (61^4, ≈1 CPU-h, within the cap) as a guard; failure ⇒ NOTDONE for the whole law |
| K-5 | B | Stage 2 at $4\varepsilon_r$ mixes the unknown $\varepsilon_r$-law into the shape | **REGISTER**: transfer guard |
| K-6 | D | Linear mixing changes the IC measure and $\tilde D$ | **REGISTER**: $\cos\theta/\sin\theta$ rotation |
| K-7 | C | t01 at $L=5\pi$ is pinned at $k=q_0$; the $\mathbb R^4$ crystal relaxes its lattice constant | **REGISTER**: two lattice constants, SPLIT band |
| K-8 | C | Bloch stability on a finite mesh misses instabilities between mesh points | **PARK**: two meshes plus smoothness of $\lambda_{min}(\mathbf q)$; completeness on the mesh carried and stated |
| K-9 | all | No lane closes G-D3; all are C-capped single-tool | **ACCEPT** as a fact. G-D3 closure needs the IC/noise measure (Brandon's physics call), which is out of scope |
| K-10 | §2.2 | The Q1 half-max radius depends on the $n=12$ box (not converged) | **ACCEPT**: Q1 is a same-box ratio only (C/I1); no extensive comparison across boxes was made |
| K-P | planted candidate "L46-X: $\Phi=\kappa_0\rho^4$ with one constant $\kappa_0$ across certified points" | Kill test: $\kappa$ at the two certified points, $0.02126$ vs $0.01697$ (20% apart) | **KILLED** — the plant was caught, so the kill test (compare a claimed invariant across certified points) discriminates |

## 7. Pattern pass (same agent — NOT a separated hand; grade D/I1 each)

| ID | Proposition | Disposition |
|---|---|---|
| PS-FP45-1 | Index-1 Newton saddles from a radial seed exist only above ~3 carrier periods per radius (4.71 ✓, 3.19 ✓, 2.24 ✗, 1.31 ✗); fixed-$\eta$ scaling to large $\varepsilon_r$ crosses into a cluster regime where the continuum-droplet law need not hold. Credit: PS-R45-3 had the core observation | **REGISTER** → tested by L46-A (kill: a certified index-1 saddle reached by Newton from a radial seed below 2.5 periods, or a smooth two-term law through a sub-2.5-period point) |
| PS-FP45-2 | t01's local-minimum property is box-free iff Bloch-stable; the finite-box gap is a sideband quantum | **REGISTER** → L46-C |
| PS-FP45-3 | Because $d\ln\Phi/d|\eta|\approx85$, any fixed $\Theta$ makes nucleation observable only below some $|\eta|^*(\Theta)$; only the spinodal sliver is $\Theta$-independent. Partly not new (IMPLICATIONS §3.2 sliver reading) | **PARK** until L46-B gives a shape |
| PS-FP45-4 | Short-ladder overshoot has a fixed sign because the approach to $L\to\infty$ is slower than exponential (Yukawa-like prefactor of the image interaction), so every short-ladder value in the record is an upper estimate | **REGISTER** (corr. 103 data support the sign at the op point, C/I1; the mechanism is D) |
| PS-FP45-5 | DC1b's off-star, permutation-broken content suggests the large-$\varepsilon_r$ pathway may run through a non-$D_4$ precursor (two-step nucleation; credit Tóth et al. PRL 107, 175702, 2011) | **PARK**: no lane until L46-A's identity guard shows what the index-1 saddle at $9\varepsilon_r$ contains |
| PS-FP45-6 | The on-shell even direction (0.668) is the competitor-rearrangement channel; its fcc12 vs hex6 content decides whether the near-tie with fcc12 (DC2) shows up in t01's Hessian | **PARK** (cheap diagnostic on the saved `vec_even_0.npy`; D) |

## 8. Grades summary

| Claim | Grade |
|---|---|
| $\varepsilon_r$-law of $\Phi$ at fixed $\eta$ | unestablished (no grade); ADJ R1 restated |
| DC5 droplet geometrically smaller than op (Q1) | C/I1 (one tool, same-box ratio) |
| DC1b not a clean $D_4$ droplet (Q2) | C/I1 |
| No cheap rigorous index count (Q3) | C/I1 |
| Short-ladder bias positive, $<1\%$ at $L_{max}\ge6.6R_{eq,\infty}$ at the op point (Q4) | C/I1 |
| t01 first non-symmetry direction is a sideband mode (Q5) | C/I1; ordering vs the even level metric-dependent |
| Local exponent 2.7 and slope 85.2 of $\Phi(\eta)$ | C/I1 arithmetic on C/F3/I1 inputs; two points only |
| E1 envelope/full-field ratio $\eta$-dependent (4.63 → 9.22) | C/I1 arithmetic |
| All §6–§7 readings and propositions | D/I1 |

Recount unchanged: 90/45/27/14/4. G-D3 OPEN.

## Coordinator addendum (2026-12-10 ~02:30Z): separated hands
The reviewer above ran at depth 2 and did its killer and pattern-seeker passes itself (same-agent). The coordinator then spawned an independent killer (`FP_KILLER.md`) and an independent pattern-seeker (`FP_PATTERNS.md`): separate sessions, same model family, so I1. Their results govern the run-46 lane designs:
- L46-A0 bounds are **per-box only** ($\Delta F_{MP}(L)\le\Delta F_P(L)$, B/I1 hand argument); not a bound on the extrapolated $\Phi$. Run at $\ge3$ ladder boxes; new controls (perturbed uniform/crystal flows + planted mislabel); $D_4$ endpoint check; energy-monotonicity guard; extra band from FP-PS-7 (BOUND at every box rules out an $\varepsilon_r$-free barrier, $\Phi_4\le1.5703<1.674$).
- L46-A: planted synthetic-pair control; $2\varepsilon_r$ mandatory; monotone-ladder guard; tail-length-scaled ladders (FP-PS-4/8 supersede the radius rule of corr. 104 for DC-type nuclei).
- L46-B reframed as a test of mean-field spinodal scaling with bands on the exponent (two-point secant 2.7, C/I1; mean-field 1 in $d=4$, D/I1).
- L46-C: crystal symmetry is $W(F_4)$ (order 1152), isotropic long-wave elasticity; match spectral content (9 pts/$\pi$); negative control at $|\eta|\ge0.76$; Bloch mesh containing $q=0.4$ as an exact guard.
- L46-D replaced by FP-PS-1/2: s38's "nonD4" end is very likely a strained, box-incommensurate $D_4$ (32 zero-sum triads, $D_4$ angles ±0.02; C/I1) — re-label every recorded end state with an orientation-blind test first.
No verdict, grade or recount changed.
