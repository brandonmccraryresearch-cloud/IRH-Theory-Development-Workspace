# FP_KILLER — independent killer pass on run-45 `coord/FP_REVIEW.md`

- **Written:** 2026-12-09 ~20:40 CST, by a separate Dragon subagent (depth 2). It did not write FP_REVIEW.md, the lanes, or any run-45 verdict. This is the separated killer hand that FP_REVIEW's disclosure asked for.
- **Independence:** this is a second agent of the **same model family**, so it counts as **I1**, not I2. It is separated in context only.
- **Scope guard:** no verdict, grade, recount (90/45/27/14/4) or other file is changed. Only this file was written. No physical noise value is stated. Extensive $F$ is compared only within one box.
- **Quick checks:** `/tmp/fpk45/chk.py` plus an inline t01 Fourier check. Tool: conda Python 3.11.16 / NumPy, threads 1, exit 0, under 10 CPU-s, under 0.5 GB. Measured items are capped at **C/I1** and desk readings at **D/I1**.

## CLAIM and STATUS

**CLAIM.** FP_REVIEW's measured claims survive at their stated grades. Its scaling claim (secant exponent $\approx2.7$ against mean-field $1$) also survives, and the spinodal it rests on is exact. What fails is the lane designs:
- **Three frozen controls or guards would fail by construction:** the L46-A0 negative control, the L46-C $f$-match guard, and the L46-C negative control at $|\eta|=0.70$.
- **L46-A0's "upper bound on $\Phi$" is valid only per box.** It is not a bound on the extrapolated barrier.
- **Two lanes need reframing to state a closing question:** L46-B (mostly shape-mapping) and L46-D (exploratory).

**STATUS.**

| Check | Result |
|---|---|
| K1: the uniform spinodal sits at exactly $|\eta|=1/\sqrt3$ in the record convention $\varepsilon_r=(1/3-r)/q_0^4$, $\eta=(\bar\psi-1/3)/(q_0^2\sqrt{\varepsilon_r})$. The convention was reconstructed from the frozen points, which reproduce $\eta=-0.620988$ at $4\varepsilon_r$ and $9\varepsilon_r$ | PASS. The uniform Hessian is $(q_0^2-k^2)^2+3\psi'^2-q_0^4\varepsilon_r$. **C/I1** (convention reconstructed, algebra by hand) |
| K2: how sensitive the secant exponent is to the spinodal location | PASS (ran). Values: $2.727$ at $1/\sqrt3$; $2.04$ at $0.585$; $1.09$ at $0.595$ |
| K3: one-mode fold of the $D_4$ branch | $|\eta|_{fold}=\sqrt{1/(3-9S/4)}=\sqrt{141/279}=0.71090$, against the melting edge $\sqrt{141/295}=0.69135$. **C/I1**, desk algebra; it reproduces the record's upper-edge formula $1/(3-2S)$ under the same assumptions |
| K4: Fourier content of `w-l2/P2_N48_m5_t01.npy` | PASS. Power fraction on the $5D_4$ lattice $=1-2\times10^{-16}$; on shell $50$ $0.99998$; 24 equal star amplitudes. t01 is a perfect single-domain crystal. **C/I1** |
| K5: $\eta$ at P2 | $\eta(P2)=-0.568266$. That is inside the uniform spinodal and $0.0011$ above the $D_4$/fcc12 tie at $0.5671599$. **C/I1** |
| K6: whether $\sum x_i^4$ is invariant under the $F_4$ reflection in $(1,1,1,1)/2$ | It is not ($1\to0.25$), so $W(F_4)$ has no quartic invariant besides $|x|^4$ (degrees 2, 6, 8, 12). **C/I1** |

---

## 1. Claims in FP_REVIEW

| # | Claim (FP grade) | Verdict | Why / how (grade of this statement) |
|---|---|---|---|
| C1 | The $\varepsilon_r$-law of $\Phi$ at fixed $\eta$ is unestablished (no grade; ADJ R1) | **SURVIVES** | Same as ADJ R1. With only one $\varepsilon_r$ certified, no law is testable (C/I1 restatement) |
| C2 | "Carrier periods per radius" is $4.71$ / $3.19$ / $2.24$ / $1.31$, and index 1 holds only above about 3 (arithmetic C/I1; PS-FP45-1 D/I1) | **WEAKENED** | The numbers stand. The reading is **confounded**: at fixed $dx\,q_0$ the harmonic amplitudes grow as $\sqrt{\varepsilon_r}$ (A6), so "fewer periods" and "worse resolution" move together with $\varepsilon_r$. Two passes and two fails cannot separate them. PS-FP45-1's kill test must hold resolution fixed relative to the harmonics (L46-A step 4 does this only if it runs at both resolutions *before* the saddle search is declared failed) (D/I1) |
| C3 | Local exponent $\approx2.73$ ($2.83$ short ladder) in $\delta=|\eta|-1/\sqrt3$, against mean-field $1$; $d\ln\Phi/d|\eta|\approx85.2$ (C/I1 arithmetic) | **SURVIVES, relabel** | (i) It is a **two-point secant**, not a local exponent or derivative; call it "secant exponent" and "secant slope". (ii) The spinodal is exact (K1), so the large lever arm in $\delta$ ($\delta=0.0226$ vs $0.0436$) is not an artefact of a mislocated spinodal. Only a spinodal shift of about $+0.018$ would give exponent $1$ (K2), and none exists. (iii) Statistical error from $X_5=19.909\pm1.894$ is $\pm0.14$ in the exponent and $\pm4.5$ in the slope. It is robustly above $1$ (C/I1) |
| C3′ | Mean-field near-spinodal exponent $=1$ in $d=4$ (D, via DC3 E3) | **SURVIVES at D/I1** | Desk derivation: the one-mode amplitude energy has $\alpha\propto3\eta^2-1\propto\delta$, a cubic triad term $\beta\propto\eta$, and $\gamma$ constant. Then $A^*\sim\alpha/\beta\sim\delta$, $\xi\sim\alpha^{-1/2}\sim\delta^{-1/2}$, energy density $\sim\alpha^3/\beta^2\sim\delta^3$, so $\Phi\sim\delta^3\xi^d=\delta^{3-d/2}=\delta^1$ in $d=4$. Valid only as $\delta\to0$, where the nucleus becomes large and diffuse (D/I1) |
| C3″ | "$|\eta|=0.60$ is not in the asymptotic near-spinodal regime" (implied D) | **SURVIVES, strengthened** | There is extra independent support. The mean-field asymptote requires $\xi\propto\delta^{-1/2}$ to **grow** as $\delta\downarrow0$, but Q1 measured the nucleus **shrinking** from op to DC5 ($R_{1/2}$ ratio $0.717$). So $R(\eta)$ must have a minimum below $|\eta|=0.60$, and the asymptotic regime starts at $\delta\ll0.02$ (D/I1 inference on C/I1 data) |
| C4 | DC5 nucleus is geometrically smaller (Q1, C/I1, same-box ratio) | **SURVIVES** | It is a same-box ratio at $n=12$, and K-10 is correctly accepted. Caveat: a non-converged box can shrink both radii differently; it is a C/I1 single-box statement only |
| C5 | DC1b is not a clean $D_4$ droplet (Q2, C/I1) | **SURVIVES** | The off-star power of $17\%$ is large compared with the $\sim1\%$ unequal pair fractions. It is single-tool (C/I1) |
| C6 | No cheap rigorous index count (Q3, C/I1) | **SURVIVES** | A Weyl-type comparison bound is valid as an upper count, and at $\sim1.7\times10^5$ it is useless. The completeness premise (A2) stays carried (C/I1) |
| C7 | Short-ladder bias is positive in every window, below $1\%$ at $L_{max}\ge6.6R_{eq,\infty}$ (Q4, C/I1) | **WEAKENED as a rule** | It was measured on **one** ladder (the op point). Corr. 103's design rule "$L_{max}\ge7R_{eq,\infty}$ or report the bracket" is a transfer assumption at other $\eta$ and $\varepsilon_r$. ADJ R3 explicitly kept DC5's bias sign **unknown**, so FP's "plausibly $<1\%$ and positive" for DC5 overrides ADJ wording with an untested transfer (D/I1). The bracket $[\Delta F(L_{max}),\text{extrap.}]$ also needs a **monotone ladder**, and DC1b's ladder failed that (G4). Lanes using the bracket must guard monotonicity explicitly (C/I1) |
| C8 | t01's first non-symmetry direction is a sideband mode (Q5, C/I1) | **SURVIVES** | The shell content stands. A rough check: a transverse acoustic Bloch mode with $\mathbf q$ along one axis predicts power $\approx0.667$ on $|n|^2=51$ and $0.333$ on $41+61$. The observed values are $0.739$ / $0.243$. That is consistent with an acoustic-branch reading but not exact (D/I1) |
| C8′ | "As $L\to\infty$ sideband values go continuously to the translation zero modes" (implied D) | **WEAKENED to D/I1** | True only if 0.447 lies on an **acoustic** branch. An optical or amplitude branch does not go to zero. L46-C decides this (see fix C-iv) |
| C9 | PS-R45-8 killed for the first non-symmetry direction (corr. 104) | **SURVIVES** | An odd-sector vector with zero $|n|^2=50$ power has no on-shell competitor content. The even 0.668 direction is untested (C/I1) |
| C10 | Corr. 101: propagate corr. 97 | **SURVIVES** | Confirmed by grep: `IRH_v95_draft.tex:616` still prints "$1.570$ at $4\varepsilon_r$ … depends on $\varepsilon_r$ beyond leading order (C, I1)". MEMORY.md carries the same claim. The fix is a manuscript edit, so the coordinator's and Brandon's merge rules apply (C/I1) |
| C11 | Corr. 102: E1 is high by $\approx2\times$ at $|\eta|=0.60$ (C/I1 arithmetic) | **SURVIVES** | $0.620/0.311=1.99$. $\Theta_c\propto\Phi$ at a fixed log prefactor, so the factor carries over (C/I1). It applies at one point only |
| C12 | A10: the lowest barrier may be non-symmetric (inherited) | **SURVIVES** | Correctly flagged. Note that it does **not** affect upper bounds (L46-A0 below); it affects only the claim that an index-1 saddle in the symmetric subspace **is** the barrier |
| C13 | Exact points for $4\varepsilon_r$, $9\varepsilon_r$, $2\varepsilon_r$ | **SURVIVES** | Reproduced: $\eta=-0.6209879$ at both; $2\varepsilon_r$ gives $r=-31/30$ and $\bar\psi=-0.39264$. FP's formula "$1/3+8\sqrt2\,\psi'_{op}$" has inconsistent notation (it should read $1/3+\sqrt2\,\psi'_{op}$ with $\psi'_{op}=-0.51334$), but the number is right (C/I1) |

### Inherited assumptions FP_REVIEW missed

| # | Assumption | Where it bites | Grade |
|---|---|---|---|
| A12 | At $4\varepsilon_r$ and $9\varepsilon_r$, $\eta=-0.621$ still lies inside the **full-field** $D_4$ window, with $D_4$ the crystal at the CRYSTAL endpoint. DC2's edges are one-mode, and at $9\varepsilon_r$ the harmonics are about $3\times$ larger | L46-A0/A endpoints; L46-B stage 2 uses a "linear interpolation of DC2's table" for $\eta_u(4\varepsilon_r)$ | D/I1 |
| A13 | The CRYSTAL class equals $D_4$. Neither A0's nor A's classifier checks the end orbit; it checks "shell intensity grows". DC4 shows non-$D_4$ and rotated-$D_4$ ends exist in these boxes (s01 ends on $(6,3,2,1)\times16+(5,4,3,0)\times8$) | A barrier or bound to *a* crystal is not a barrier or bound to $D_4$ | C/I1 (DC4 orbits) |
| A14 | "εr-free" is a **leading-order** statement, so corrections of $O(\sqrt{\varepsilon_r})$ are expected even when the reduction is right ($\sqrt{4\varepsilon_r}=0.21$, $\sqrt{9\varepsilon_r}=0.31$). L46-A going **up** in $\varepsilon_r$ measures the size of the corrections, not the validity of the reduction. The clean validity test, $\varepsilon_r\to0$, is out of local memory: at $\varepsilon_r/4$ the box is $2\times$ per axis, $16\times$ in volume | Interpretation of EPSFREE vs LIN/SQRT | D/I1 |
| A15 | t01 is a perfect crystal (K4 confirms: one domain, $5D_4$ only) and has $W(F_4)$ symmetry, not just $B_4$ | L46-C wedge and elastic-constant count | C/I1 |
| A16 | P2 sits inside the uniform spinodal, $0.0011$ above the $D_4$/fcc12 tie (K5) | L46-C (near-degenerate competitor), L46-D (the label is set by nonlinear coarsening, not by nucleation) | C/I1 |

---

## 2. Lanes

| Lane | Verdict | Main reasons | Required fixes before freezing |
|---|---|---|---|
| **L46-A0** | **WEAKENED (logic valid per box; one control broken; value overstated)** | See §2.1 | A0-i … A0-vi |
| **L46-A** | **SURVIVES as a closing problem; design WEAKENED** | It closes a specific false-as-printed sentence (v95 l.616) and the $\varepsilon_r$-transfer question. Weak spots: the planted control can fail spuriously; $9\varepsilon_r$ sits in the cluster regime; there is no monotonicity guard; there is no $D_4$ endpoint check | A-i … A-vi |
| **L46-B** | **WEAKENED (largely shape-mapping; band labels conflate rivals; precision likely not met)** | See §2.3 | B-i … B-v |
| **L46-C** | **SURVIVES the problem; design WEAKENED (two frozen items fail by construction; symmetry miscounted)** | See §2.4 | C-i … C-v |
| **L46-D** | **WEAKENED (exploratory; no closing condition; binary label too coarse)** | See §2.5 | D-i … D-iv |
| **L46-E** (parked) | **SURVIVES as parked** | Its kill condition (block dimension vs memory) is decisive and cheap to price. The "B for index" cap is speculative: a verified-interval enclosure is a proof-grade route, not a second numerical method (D/I1) | Price at $n=12$ before any unparking |
| **L46-F** (record) | **SURVIVES** | Corrections 101–104 stand (C10, C11; C7 as weakened) | Add the corr.-103 rule as "requires a monotone ladder (guard G4)" and as "calibrated at the op point only" |

### 2.1 L46-A0: are the downhill-follow energies upper bounds on the true barrier?

**The minimax logic is valid** (standard, Ambrosetti–Rabinowitz; not new). Take the mountain-pass level in box $L$:

$$\Delta F_{MP}(L)=\inf_{\gamma:\,U\to C}\ \max_{s}\ \Delta F(\gamma(s)),$$

with the infimum over continuous mass-conserving paths from the uniform state $U$ to the crystal basin $C$. Any single admissible path gives an upper bound. Build the path in three pieces:
- $P+s v_0$ for $|s|\le\epsilon$, where the energy is $\Delta F_P-\tfrac12|\lambda_0|s^2+O(s^3)\le\Delta F_P$;
- the forward $H^{-1}$ gradient flow from each end, which is monotone non-increasing in $F$;
- the two flow endpoints, which must be $U$ and $C$.

Then $\Delta F_{MP}(L)\le\Delta F_P(L)$ holds **whatever the index of $P$**. Restricting the flow to the even, symmetric subspace does not hurt, because a path in a subspace is a path in the full space. So the bound is **immune to A10**. This logic SURVIVES (B/I1 as a hand argument; the numbers are C/F3/I1).

**What fails or is overstated:**

| # | Problem | Severity | Fix |
|---|---|---|---|
| A0-i | **The bound is per box, not on $\Phi$.** $\Phi$ is defined from the $L\to\infty$ extrapolation $\Delta F^*_\infty$. One box gives $\Delta F_{MP}(L_{max})\le\Delta F_P(L_{max})$. Both ladders rise with $L$ (corr. 103), so a finite-box upper bound says nothing about $\Delta F^*_\infty$ from above. FP's "an inequality on $\Phi$ that needs no saddle" is **KILLED** as worded. An extrapolation of a sequence of bounds is not itself a bound | High: the lane's stated value | Run A0 at $\ge3$ ladder boxes. Report the **per-box** inequalities $\Delta F_{MP}(L_j)\le\Delta F_P(L_j)$ (same-box, so allowed). Any $\Phi$-level statement is limited to "$\limsup\Delta F_{MP}(L)/64\le\lim\Delta F_P(L)/64$ *if* both ladders converge", stated as conditional. State the lane's purpose as **seeding the L46-A string**, not as bounding $\Phi$ |
| A0-ii | **The negative control fails by construction.** P has index $\ge2$. A flow started at $P+\delta v_{pos}$ does not "return to P's neighbourhood": round-off seeds the unstable directions and the flow leaves along them. The same holds on the index-1 op saddle. The frozen rule (control failure ⇒ NOTDONE) would then fire on every run | **Blocking** | Replace with controls whose answer is known. (−a) A flow from $U+10^{-3}$ noise must end UNIFORM. (−b) A flow from the converged crystal plus noise must end CRYSTAL. (−c) A planted mislabelled endpoint must be rejected by the classifier |
| A0-iii | **The CRYSTAL class does not check $D_4$** (A13). A flow can end in a non-$D_4$ or defected crystal; DC4 shows these exist. The bound would then be on a barrier to *some* crystal | Medium | Have CRYSTAL require the converged end orbit to be the $D_4$ star (24 equal amplitudes, record orbit test). Add the band BOUND-nonD4, reported separately |
| A0-iv | **The discrete scheme needs monotone energy.** A semi-implicit scheme is not energy-stable unless it is convex-split or stabilised. The bound needs $F$ non-increasing on the computed trajectory | Medium | Frozen guard: $F_{k+1}\le F_k+10^{-12}|F_k|$ at every step, otherwise NOTDONE. Use an energy-stable splitting |
| A0-v | **The bands have no stated precedence.** OTHER+STALLED and similar mixes are ambiguous | Low | First-match order: NOTDONE (STALLED, guard, control) → NO-BOUND → BOUND |
| A0-vi | "The hypothesis is killed by NO-BOUND" overstates the result. A $\pm v_0$ failure does not show that P lies on no $U\to C$ path; other unstable directions exist (DC1b has 7 class values) | Low | Word the kill as "the $\pm v_0$ path hypothesis killed" |

**Grade if fixed:** per-box bounds C/F3/I1; no $\Phi$ grade.

### 2.2 L46-A fixes

- **A-i (planted control).** "A doctored $\Phi_9=\Phi_9^{lin}$ must read LIN" fails whenever $|\Phi_9^{lin}-\Phi_9^{sqrt}|=\tfrac23|\Phi_4^{mid}-\Phi_{op}|\le t$: the control then reads BOTH, which is a false NOTDONE. *Fix:* plant a synthetic pair $(\Phi_4,\Phi_9)$ with $|\Phi_4-\Phi_{op}|\ge3t$, chosen and frozen before the run, independent of the measured $\Phi_4$.
- **A-ii (regime).** At $1.31$ periods, $9\varepsilon_r$ is in the cluster regime (C2, A14), so a two-term law through it mixes regimes, which K-3 already concedes. *Fix:* make the $2\varepsilon_r$ point **mandatory** (3.3 periods) and keep $9\varepsilon_r$ as a regime-boundary point. Decide the law on $\{\varepsilon_r^{op},2\varepsilon_r,4\varepsilon_r\}$ and report $9\varepsilon_r$ separately.
- **A-iii (monotone ladder).** The bracket needs G4 monotonicity (C7). *Fix:* list G4 explicitly in band G.
- **A-iv ($D_4$ identity).** The identity guard must require the $D_4$ end orbit (A13). Also check that $\eta=-0.621$ is inside the full-field $D_4$ window at each $\varepsilon_r$ (A12): a one-cell $D_4$ vs uniform vs fcc12 $f$ comparison is cheap.
- **A-v (reading).** EPSFREE, LIN, SQRT and NEITHER measure the **size** of the finite-$\varepsilon_r$ corrections, not whether the $\eta$-reduction is valid (A14). Freeze that reading into the EXP.
- **A-vi (confound).** Run the resolution check (step 4) **before** any index failure is attributed to "cluster regime" (C2).

**Grade cap** unchanged: C/F3/I1.

### 2.3 L46-B: narrowing or closing?

- **B-i (narrowing).** The stated problem, $\Theta_c(\eta)$ needs $\Phi(\eta)$, feeds a **reading aid** (DC3, D). No gap item closes on a shape. By the 2026-12-02 rule it counts only if tied to a decisive question. *Fix:* reframe stage 1 as a test of **mean-field spinodal scaling of the full-field barrier**. This decides whether the $\Theta$-independent spinodal-sliver reading (PS-FP45-3; IMPLICATIONS §3.2) rests on a barrier that actually vanishes as $\delta^1$. Kill: secant exponent between $0.59$ and $0.60$ stays $\ge2$.
- **B-ii (labels conflate rivals).** One ratio cannot separate LOGLIN ($0.427$) from a power law of exponent $1.5$ ($0.417$). The natural null, "the same secant exponent 2.73 continues", predicts $0.204$ and is not named. LOGLIN is also unphysical as a global law ($\Phi(1/\sqrt3)=0.045\neq0$). *Fix:* freeze on the exponent $p=\ln R/\ln(0.55849)$:
  - **SECANT** $p\ge2.2$ ($R\le0.278$);
  - **CROSSOVER** $1.3\le p<2.2$;
  - **MF** $0.8\le p<1.3$;
  - **SHALLOW** $p<0.8$.
  - Report LOGLIN and E1 values as descriptive only. This covers every region.
- **B-iii (precision).** DC5's ratio had $\sigma=0.025$ at $R=0.157$, from the X5 ladder at $\pm9.5\%$. A smaller barrier at $0.59$ with a DC5-style ladder is unlikely to reach $\sigma\le0.02$. *Fix:* price a long ladder first, or freeze $\sigma\le0.04$ with the exponent bands, which are wider.
- **B-iv (stage 2 transfer).** The transfer guard is tested at $|\eta|=0.60$ and then used at $0.645$. *Fix:* label stage-2 results "at $4\varepsilon_r$ only" unless a second transfer point exists. Its $\eta_u(4\varepsilon_r)$ is one-mode interpolated (A12).
- **B-v (DC1-style object risk).** The same index and identity guards as L46-A apply. Near the spinodal the saddle softens, so certify all sectors at the largest box.

### 2.4 L46-C fixes (problem survives: box-free stability of t01 closes the "local minimum" item beyond one box)

- **C-i ($f$-match guard fails by construction).** t01 at $N=48$, $L=5\pi$ carries crystal harmonics $m\in[-4,4]$ per axis ($5m$, $|5m|\le24$). A $\pi$-cell at 6 pts/$\pi$ holds $m\in[-3,2]$ and at 8 pts/$\pi$ holds $m\in[-4,3]$. The truncations differ, so "$f$ to $10^{-10}$" fails unless the harmonics are negligible at that level, which is unverified. *Fix:* compare at **matched spectral content**. Project t01 onto the $5\mathbb Z^4$ sublattice; K4 shows that is lossless. Run the cell with $m\in[-4,4]$ (9 pts/$\pi$) for the guard, and use 6 or 8 pts/$\pi$ only as a resolution study.
- **C-ii (negative control at $|\eta|=0.70$ fails by construction).** In one-mode, $0.70$ lies **between** the melting edge $0.69135$ and the fold $0.71090$ (K3). There the $D_4$ crystal is metastable and linearly **stable**, so the control returns STABLE, which counts as a control failure and gives NOTDONE. *Fix:* use $|\eta|\ge0.76$, beyond the fold with margin, where minimisation must melt the cell. Or use a planted unstable configuration.
- **C-iii (symmetry).** t01 is a perfect $D_4$-star cosine crystal (K4), whose point group is $W(F_4)$ (order 1152), not just $B_4$. $W(F_4)$ has no quartic invariant other than $|x|^4$ (K6). So the long-wave elasticity is **isotropic**: 2 Lamé constants plus density coupling, not "three cubic-type constants". This is already in the record at one-mode level (K-B1 / CLM-002, $c_L^2/c_T^2=3$). *Fix:* state 2 constants. Add a **cross-check band**: the full-field $c_L^2/c_T^2$ must lie within a frozen tolerance of 3, or the deviation is reported as a full-field correction. Using a $B_4$ wedge is safe, but first verify $B_4$ invariance of the minimised cell.
- **C-iv (link to L45-2; exact guard).** The $5\pi$-box spectrum is exactly the union of Bloch spectra at $\mathbf q\in0.4\,\mathbb Z^4$ folded into the cell BZ. Meshes of 8 and 12 do not contain $q=0.4$. *Fix:* add a mesh containing fifths. Guard: the Bloch value at the box-commensurate $\mathbf q$ in the same $B$-metric reproduces $0.4469895064$ to the KW enclosure. That also decides C8′, acoustic or not.
- **C-v (near-tie).** P2 is $0.0011$ in $\eta$ from the $D_4$/fcc12 tie (K5). Freeze reporting of the lowest $\mathbf q=0$ even-sector value (on-shell rearrangement) and its fcc12 content; this answers PS-FP45-6 at no extra cost. Linear stability does not establish global stability; state that in the EXP.

**Grade cap** C/F3/I1, mesh completeness carried.

### 2.5 L46-D fixes

- **D-i (no closing condition).** One path gives no measure statement, and G-D3 needs the population fraction. As written the lane is exploratory narrowing. *Fix:* make it a **mechanism test**. Hypothesis: "the end label is determined by the linear-stage projection onto the shell orbit amplitudes," with a frozen prediction rule (for example, the argmax orbit class at the end of linear growth). Kill if the prediction accuracy over all $\theta$ samples, on $\ge2$ independent paths, is $\le$ the majority-class rate. Otherwise it is MET (C/F3/I1).
- **D-ii (label too coarse).** DC4's $D_4$ ends include rotated orientations, s01 on $(6,3,2,1)$ and $(5,4,3,0)$. A binary $D_4$/nonD4 label hides orientation flips. *Fix:* record the end orbit class and count flips per class.
- **D-iii (resolution).** "Exactly once" is not decidable on a grid: two flips inside one $\pi/8$ interval are invisible. *Fix:* word the bands "at resolution $\pi/16$ on the 9-point grid, refined to $\pi/64$ only near observed flips".
- **D-iv (regime).** P2 lies inside the uniform spinodal (K5), so labels form in nonlinear coarsening. MULTI-FLIP is the a priori likely outcome and is uninformative unless D-i is adopted.

---

## 3. FP §6–§7 (same-agent killer and pattern passes)

| Item | Verdict | Note (D/I1 unless stated) |
|---|---|---|
| K-1 … K-7, K-10 | **SURVIVE** | They are adequate as registered. K-1's "negative control added" is the broken control (A0-ii) |
| K-4 (op index check at $n=20$) | **SURVIVES** | Correct guard. "Failure ⇒ NOTDONE for the whole law" is decisive |
| K-8 (mesh gaps) | **SURVIVES as parked**; C-iv adds an exact guard at commensurate $\mathbf q$ |  |
| K-9 | **SURVIVES** | No lane closes G-D3 |
| K-P (planted $\kappa_0$ invariant) | **SURVIVES** | $\kappa$ values $0.02126$ vs $0.01697$ (C/I1) |
| PS-FP45-1 | **WEAKENED** | Confounded with resolution (C2) |
| PS-FP45-2 | **SURVIVES** → L46-C with C-iv |  |
| PS-FP45-3 | **SURVIVES as parked**; tied to the reframed L46-B (B-i) |  |
| PS-FP45-4 | **WEAKENED** | One ladder; the mechanism is D; "every short-ladder value in the record is an upper estimate" overgeneralises (C7) |
| PS-FP45-5, -6 | **SURVIVE as parked**; -6 is folded into C-v at no cost |  |

## 4. Summary verdict counts

- **Claims:** 13 claim rows → 9 SURVIVE (C3 with a relabel; C3″ strengthened), 4 WEAKENED (C2, C3′ held at D, C7, C8′), 0 KILLED. One sub-wording is KILLED: "an inequality on $\Phi$ that needs no saddle" (A0-i).
- **Lanes:**
  - **Blocking defects:** three frozen controls or guards fail by construction (A0-ii; C-i; C-ii). Each must be fixed before freezing.
  - **Narrowing risk:** L46-B and L46-D become closing lanes only with the reframes B-i and D-i.
- **Recommended order unchanged in spirit:** L46-C (with fixes) → L46-A0 (as string seeding, per box) → L46-A (with $2\varepsilon_r$ mandatory) → reframed L46-B stage 1 → reframed L46-D.

Recount unchanged: 90/45/27/14/4. G-D3 OPEN. All statements here are I1.
