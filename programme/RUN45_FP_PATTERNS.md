# FP_PATTERNS — IRH run 45, independent pattern-seeker for the first-principles close review

- **Written:** 2026-12-09 ~20:40 CST, by one Dragon subagent (depth 2). It is a separate session from the FP_REVIEW author, with no shared transcript. It read the files listed below, then ran its own quick checks.
- **Read:** `coord/FP_REVIEW.md`, `ps/PROPOSITIONS.md`, `adj/ADJUDICATION.md`, `w-l1b/RESULTS_45b.md` + `w-l1b/logs/{dc5_rows,dc5_op_rows,dc1b_rows,*_extrap}.log`, `w-l2/facts45.json`, `w-dc4/REPORT_DC4.md`, `dimensionless-conversion-2026-12-09/compute/RESULTS.md` + `logs/dc1_extrap.log`, `run13/w-ga10/logs/t6_extrap.log`, the `ga10core.py` header, and `multi-agent-first-principles/SKILL.md`.
- **Scope guard:** this file edits nothing else. It changes no verdict, grade or the recount (90/45/27/14/4). It states no physical noise value. It compares no extensive $F$ across box sizes: every energy comparison below is same-box, a density, or an extrapolated $\Delta F^*_\infty$. G-D3 is still OPEN.
- **Independence:** every item is **I1**. The model family is the same as FP_REVIEW's, so this is a separated hand only in session and inputs, not in model. Numbers from my own single-tool checks are capped at **C/I1**. Readings and mechanisms are **D/I1**.

## STATUS (quick checks, all in `/tmp/fpp45/`)

Every check ran under conda Python 3.11.16, NumPy 2.4.6, SciPy and SymPy 1.14.0, with threads 1 and `ulimit -v` ≤1 GB where it was set. Total CPU was ≈3 CPU-min, peak RSS <700 MB, and no heavy lock was taken.

| # | Check | Script | Exit | Result |
|---|---|---|---|---|
| P1 | Spread of each mode's Fourier envelope along and across its own wavevector. Saved fields: op $n{=}12$, DC5 $n{=}12$, DC1 $n{=}10$, DC1b $n{=}6$ | `env_aniso.py` | 0 | PASS (ran) |
| P2 | Ladder decay lengths compared with the linear-symbol lengths $\xi_\parallel=\sqrt{4q_0^2/a}$ and $\xi_\perp=a^{-1/4}$ (arithmetic on the record exp4 fits) | by hand + logs | — | PASS |
| P3 | Exact lower wedge edge: resultant elimination, irreducible factor, Galois group | `edge.py`, `gal.py` | 0 | PASS: degree-10 polynomial, Galois group $S_5$ in $u=\eta^2$ |
| P4 | Box-commensurate $D_4$, $A_3$ and $A_2$ orientations on the shells $|n|^2=49$–$52$ at $L=5\pi$ | `orient.py`, `d4count.py` | 0 | PASS |
| P5 | Mode set of the DC4 end states s38, s01 and s05 ($N{=}32$ fields): triads, angles, frame tensor | `s38.py`, `s38b.py` | 0 | PASS: **s38's "nonD4" end has the $D_4$ triad graph** |
| P6 | Whether the t01 power spectrum is invariant under the $W(F_4)$ "Hadamard" element $H$ (top 600 modes) | `f4.py` | 0 | PASS: invariant to $3\times10^{-8}$ relative |
| — | Literature credit | own knowledge, **not re-checked by search in this pass** | n/a | Citations marked "(credit, unverified here)" need a scout check before they enter any manuscript |

---

## FP-PS-1 — s38's "nonD4" end state is a strained, box-incommensurate $D_4$ crystal, not another phase (labelling artefact) **[the most consequential item]**

**Observation (P5, C/I1).** The 24 strongest modes of s38's end field hold power fraction 1.0000, and the 25th/24th power ratio is $4.8\times10^{-5}$. The set has the following properties:
- It has exactly **32 zero-sum triads**, the same number as the $D_4$ star (s05 also has 32).
- Its pairwise angles fall in the $D_4$ pattern within $\pm0.02$ in cosine: $\{-1, \approx-\tfrac12, \approx0, \approx\tfrac12\}$.
- Its frame tensor $\sum vv^T$ is isotropic to $\pm3\%$ (eigenvalues $0.970, 0.970, 1.030, 1.030$; s05 gives exactly 1).
- It uses **18 vectors on $|n|^2=50$ and 6 on $|n|^2=52$** (so $k^2=8.32$, 4% off $q_0^2$), with amplitudes $0.0963$ and $0.0756$.

The 18 shell-50 vectors are not a subset of any of the 97 box-commensurate $D_4$ orientations; at most 6 of them fit any one. So the state is a $D_4$ crystal in an orientation the $L=5\pi$ box cannot hold exactly. The box forces it into a slightly strained, two-shell approximation. Its same-box free-energy density is $-0.019941$ against $-0.022084$ for the commensurate $D_4$ (ratio 0.903; same box, same $N$).

**What FP_REVIEW and ADJ R5 missed.** DC4's "realisation effect" is probably **orientation selection**: each noise realisation nucleates some $D_4$ orientation. If that orientation is one of the 97 commensurate ones, the end state is a clean $D_4$. If not, the box strains it and the shell-membership labeller calls it nonD4. In $\mathbb R^4$ there is no such distinction. Consequences:
- (i) G-D3's P2 count of 39/40 at $N=32$ may really be 40/40 "$D_4$ phase".
- (ii) FP_REVIEW's L46-D (label boundary on a path between s38 and s01) would map an **orientation** boundary, not a phase boundary.
- (iii) The labeller is box-dependent by construction.

**Known result in disguise.** Commensurability strain and orientation pinning of crystals in periodic boxes are standard in PFC and MD practice. Credit to the general literature (unverified here); new to the record.

**Cheapest kill test.**
- (a) Re-label every recorded G-D3 end state with an **orientation-free** $D_4$ test: top-24 modes, triad count 32, angle pattern within tolerance, frame anisotropy below a frozen bound. No compute beyond FFTs.
- (b) Take s38's mode set, find the nearest exact $D_4$ orientation (orthogonal Procrustes fit to the $D_4$ roots), and relax it in a box where that orientation is commensurate. If no such box is affordable, use a Bloch cell rotated to it.

The proposition is killed if s38 fails the orientation-free test, or if (b) relaxes to a non-$D_4$ star.

**Freeze-ready lane L46-PS1 (record + small compute).**
- **Hypothesis:** every end state labelled nonD4 at P2 (run 14 s38, and any other in runs 14–18) is a $D_4$ star by the orientation-free test, and its same-box density excess over commensurate $D_4$ is explained by strain. Prediction: excess below 15% of $|f_{D4}|$; s38 is at 9.7%.
- **Method:** a frozen orientation-free classifier (thresholds frozen before reading any further field). Planted controls: one $D_4$ field rotated by a random $SO(4)$ element and resampled must classify D4; a hex6 or fcc12 field must classify nonD4. Then an all-record re-label table. For s38, Procrustes residual plus relaxation in a commensurate cell, only if a cell of side $\le 8\pi$ exists at $N\le 40$ (≤0.4 GB).
- **Bands (all regions):**
  - **ORIENT-ALL:** every nonD4 end passes, and (b) relaxes to $D_4$.
  - **ORIENT-SOME:** some pass and some fail; list them.
  - **PHASE:** no nonD4 end passes the test, or (b) relaxes to a non-$D_4$ star. FP-PS-1 is killed.
  - **NOTDONE:** a control fails or a field is missing.
- **Price:** ≤0.3 CPU-h, ≤0.5 GB, <10 MB retained.
- **Grade cap:** C/F3/I1. It does not by itself turn 39/40 into 40/40. That needs Brandon or the grader to rule on what the G-D3 label should mean ("$D_4$ phase in any orientation" vs "commensurate $D_4$ in this box").

## FP-PS-2 — the box can hold 97 exact $D_4$ orientations on the $q_0$ shell: a hidden prior over labels, and a free isotropy diagnostic

**Observation (P4, C/I1).** At $L=5\pi$ the shell $|n|^2=50$ has 744 vectors. It carries **97 exact $D_4$ root systems**: the axis star (1), two classes of 12, one of 24 and one of 48. s01's end, $(6,3,2,1)\times16+(5,4,3,0)\times8$, is in the 48-class. The same shell also carries 1164 $A_3$ (fcc12) systems and 1552 $A_2$ (hex6) systems. The neighbouring shell 52 has 28 $D_4$ systems, and the odd shells 49 and 51 have none.

The two exact orientations found at $N=48$ have the same free-energy density to $2.6\times10^{-14}$ (s01 $-0.022084106314141$, s05 $-0.022084106314178$). At $N=32$ they differ by $1.05\times10^{-7}$.

**Reading (D).**
- (i) The number of commensurate orientations per phase is a box-imposed "orientation entropy". With random ICs it biases which phase and orientation a run reaches, independently of free energies.
- (ii) The orientation splitting at fixed $N$ is a direct, cheap **grid-isotropy gauge**. It is $10^{-7}$ at $N=32$ and $<10^{-13}$ at $N=48$, and is cleaner than any manufactured test. FP_REVIEW's A8 (commensurate-box assumption) is right but missed both points.

**Kill test.** Over the record's P2 seed population, the fraction of ends in the axis star vs the other 96 orientations. If orientation choice were set by IC overlap alone, the shares should be roughly proportional to the class sizes (1:12:12:24:48, out of 97). Killed if the axis star takes far more than its 1/97 share (for example ≥50% of the 152 $N=48$ runs). That would mean a dynamical preference, such as the box-aligned harmonic lattice, and not counting.

**Lane L46-PS2 (record only).** Tabulate the end orientation class for every saved P2 end field in runs 14–18. Use a Wilson interval against the counting prior 1/97 for the axis star. Bands: **COUNTING** (interval contains 1/97); **AXIS-PREFERRED** (interval above 1/97); **AXIS-AVOIDED** (below); **NOTDONE** (fewer than 30 saved fields). Price ≤0.2 CPU-h, ≤0.3 GB. Grade C/I1.

## FP-PS-3 — the critical droplet's mode envelopes follow the Newell–Whitehead–Segel anisotropy: each density wave stretches along its own wavevector, so the nucleus is a core plus 12 long "rods", not a ball

**Observation (P1, C/I1, Fourier second moments in box-index units, averaged over the 6 axis-pair families, all families identical to $10^{-12}$).**

| field | $\langle\delta q_\parallel^2\rangle$ | $\langle\delta q_\perp^2\rangle$ (mean of 3) | ratio ⊥/∥ |
|---|---|---|---|
| op $n=12$ | 0.0267 | 0.426 | **16.0** |
| DC5 $n=12$ | 0.0163 | 0.658 | **40.4** |
| DC1 $n=10$ (index ≥2) | 0.206 | 1.249 | 6.1 |
| DC1b $n=6$ (index ≫1) | 6.48 | 1.86 | 0.29 |

At op, the along-$k$ Fourier width ($\approx0.16$ index units) corresponds to an along-$k$ envelope length comparable to the box ($L=37.7$). So each mode's envelope is **box-limited along its own $k$**, while across $k$ it is localized on the droplet scale.

**Mechanism (D, standard).** Near the shell the metastable symbol is $a+(2\mathbf k\cdot\mathbf q)^2+O(q_\perp^4)$. Envelope variation along $k$ costs $4q_0^2q_\parallel^2$, and variation across costs only $q_\perp^4$. This gives decay lengths $\xi_\parallel=\sqrt{4q_0^2/a}$ and $\xi_\perp=a^{-1/4}$. This is the Newell–Whitehead–Segel scaling ($x_\parallel\sim\varepsilon^{-1/2}$, $x_\perp\sim\varepsilon^{-1/4}$; Newell & Whitehead 1969, Segel 1969 — credit, unverified here). Taking $a$ = the symbol minimum, $a=\varepsilon_r q_0^4(3\eta^2-1)$, I get:
- op: $a=0.1072$, $\xi_\parallel=17.3$, $\xi_\perp=1.75$;
- DC5: $a=0.0547$, $\xi_\parallel=24.2$, $\xi_\perp=2.07$.

DC5 is more anisotropic than op, as predicted: $a$ falls toward the spinodal.

**What it changes.**
- (i) The record's radial-envelope model $\psi=m+c(\rho)+A(\rho)\sum e^{ik\cdot x}$ forces one isotropic envelope on all 24 modes. That removes exactly the freedom the full-field saddle uses, which is a candidate mechanism for the 4.63× (op) and 9.22× (DC5) envelope failures. The failure factor and the anisotropy rise together across the two certified points: 4.63→9.22 and 16→40.
- (ii) FP_REVIEW's §2.2 says the DC5 nucleus is "geometrically smaller". That holds for $R_{eq}$ and $R_{1/2}$, which are core measures, but its **tails are longer**. "Smaller" is direction-dependent.
- (iii) The one-parameter $\eta$ reduction rests on isotropic $\varepsilon^{-1/2}$ scaling. For a localized multi-mode droplet the perpendicular structure scales as $\varepsilon^{-1/4}$. The $\varepsilon_r$-correction to $\Phi$ at fixed $\eta$ can then enter with a non-integer power, so neither the linear nor the $\sqrt{\varepsilon_r}$ form is privileged. (DC1b's descriptive fit exponent was 0.794, on an invalid object.) This is a hidden assumption in O2 and in L46-A's LIN/SQRT bands.

**Kill test.** On L46-A's certified index-1 saddles at $4\varepsilon_r$ and $9\varepsilon_r$, NWS predicts the ⊥/∥ moment ratio falls like $\xi_\parallel^2/\xi_\perp^2\propto a^{-1/2}$. At fixed $\eta$ that is a factor 2 per $4\times\varepsilon_r$ and 3 per $9\times$, measured at matched box in units of $\xi_\parallel$. The reading is killed if a certified saddle has ⊥/∥ ≤ 2, which would be a near-isotropic envelope, or if the ratio rises with $\varepsilon_r$.

**Lane L46-PS3 (two parts).**
- **(a) Diagnostic, attached to L46-A/B; no new solves.** Report the per-mode moment tensor for every certified saddle, at two boxes each. Bands: **NWS** (ratio within a factor 1.5 of $16\times(a_{op}/a)^{1/2}$ after box correction); **ANISO-OTHER** (ratio >2 but outside that band); **ISO** (≤2); **NOTDONE**.
- **(b) Anisotropic multi-amplitude envelope saddle, PARK until (a) lands.** Use 12 complex envelopes $A_k(\mathbf x)$ with the operator $a+(2i\mathbf k\cdot\nabla+\nabla^2)^2$ and the cubic and quartic couplings of the star, on a coarse grid, at the op point. Kill: its barrier stays ≥3× the full field, so the envelope anisotropy does not explain the 4.63× failure. Price unmeasured; to be estimated on a $24^4$ first chunk; probably ≤2 CPU-h, ≤1.5 GB.
- **Grade:** (a) C/I1; mechanism D.

## FP-PS-4 — correction to FP_REVIEW's corr. 103 design rule: the ladder length follows the tails ($\xi_\parallel$), not $R_{eq}$, so DC5's short ladder is probably *more* biased than op's, not <1%

**Observation (P2, C/I1 arithmetic on the record exp4 fits).**
- Increment decay lengths: op short ladder ($n\le18$) **16.62**; DC5 ($n\le18$, same window) **20.71**. The ratio is **1.246**.
- Predicted ratios: $\xi_\parallel$ gives 1.40, $\xi_\perp$ gives 1.18, $R_{eq}$ gives **0.677**. The ladder lengthens toward the spinodal while the core shrinks, which rules out the $R_{eq}$ ruler.
- $L_{max}/\ell$: op short 3.40 (known overshoot +4.7% Aitken, +6.2% exp-3), **DC5 2.73**, op long 8.80.

**Correction proposed (number it after 104).** FP_REVIEW's corr. 103 rule "$L_{max}\ge7R_{eq,\infty}$, so DC5's bias is plausibly <1%" is wrong for DC5. By the measured ladder length, DC5 sits deeper in the short-ladder regime than the op short ladder did. Its positive bias is plausibly ≳5%, so $\Phi(-0.60)=0.311$ is probably high.
- The KILL of PS-DC-6 is **unaffected**: a lower true $\Phi(-0.60)$ makes the ratio smaller.
- The $\eta$-slope 85.2 and the local exponent 2.73 are **lower bounds** in magnitude if the bias sign holds.
- The design rule should read: $L_{max}\ge c\,\ell$, with $\ell$ measured from the ladder itself or predicted as $\xi_\parallel=\sqrt{4q_0^2/a}$. The bias at op falls below 1% at about $L_{max}/\ell\approx6$, per FP_REVIEW's Q4 windows rescaled: $n_{max}=24\to L/\ell_{long}\approx6.6$.

**Kill test.** Extend the DC5 ladder to $L_{max}/\ell\ge6$ ($n\approx40$ is out of local memory at 6/π). A cheaper route is two more boxes, $n=20$ and $22$, refitting to see whether the extrapolation falls. The proposition is killed if $X_5$ at $n_{max}=22$ rises above 19.91 or changes by less than 1%.

**Lane L46-PS4.** Add DC5 boxes $n=20$ and $22$: $61^4$/$67^4$ even sector, ≈1.6/2.3 GB peak, about 2–3 CPU-h. Pre-freeze the bands on $\Delta X_5/X_5$ between the $n\le18$ and $n\le22$ fits:
- **FALLS-BIG** (< −3%), which supports FP-PS-4;
- **FALLS-SMALL** ([−3%, −1%));
- **STABLE** ([−1%, +1%]), which kills FP-PS-4's magnitude claim;
- **RISES** (> +1%), which kills the sign;
- **NOTDONE** (OOM or restart).

Grade C/F3/I1. This can share L46-B's queue slot.

## FP-PS-5 — the lower wedge edge has no closed form in radicals: $\eta_{lo}^2$ is a root of an irreducible quintic with Galois group $S_5$

**Result (P3, C/I1; matches DC2's 30-digit nsolve to all 18 digits shown).** With the one-mode functional $f=\tfrac12(3\eta^2-1)nA^2-|\eta|TA^3+\tfrac Q4A^4$ and stars $(n,T,Q)$ = $D_4$ (24, 192, 3384) and fcc12 (12, 48, 540), eliminating the amplitudes gives
$$1417379191177995\,u^5-2486933832681981\,u^4+1629598896444798\,u^3-473788594808746\,u^2+52547245211655\,u-373608225225=0,\quad u=\eta_{lo}^2,$$
with root $|\eta_{lo}|=0.567159902448139690480\ldots$. The quintic is irreducible over $\mathbb Q$, and SymPy's `galois_group` returns **$S_5$**. The constant term is $3^4\,5^2\,17^4\,47^2$; the 47 is the same prime as in $141=3\cdot47$. The fcc12/hex6 edge, 0.5391077399…, also has an $S_5$ quintic. The same functional reproduces the upper edge $\sqrt{141/295}$ exactly, which checks the setup.

**Reading (D).** The two wedge edges are different kinds of number:
- The upper edge is quadratic and depends on one invariant, $S=T^2/(nQ)=64/141$. FP_REVIEW and the memory line call it "fixed by $S$ alone", and that is confirmed.
- The lower edge needs **two** invariants per star, $S$ and $n^2/Q$ ($D_4$: 64/141 and 24/141; fcc12: 16/45 and 4/15), and is not expressible in radicals.

So no "nice" closed form for the barrier-free sliver width $1/\sqrt3-|\eta_{lo}|=0.0101904$ exists. The manuscript should state it as an algebraic number with its minimal polynomial, not hunt for a formula. Not new as mathematics (one-mode PFC crossings); the $S_5$ fact is new to the record.

**Kill test.** A second tool, such as Singular or PARI `polgalois`, returns a solvable Galois group, or a different minimal polynomial.

**Lane L46-PS5 (no compute beyond seconds).** Recheck with Singular 4.4.1 (factorisation) and an independent Galois computation. Bands: **CONFIRMED-S5**, **SOLVABLE** (FP-PS-5 killed), **NOTDONE**. If confirmed, the minimal polynomial goes into v95's wedge paragraph, which is a manuscript edit on Brandon's word. Grade: B possible at two tools; I1.

## FP-PS-6 — t01 has the full $W(F_4)$ point symmetry (order 1152), not just $B_4$ (384); the box breaks it for perturbations, so L46-C's wedge and multiplicities are set wrong

**Observation (P6, C/I1).** Under the triality-type element $H=\tfrac12\begin{psmallmatrix}1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1\end{psmallmatrix}\in W(F_4)\setminus W(B_4)$:
- t01's top 600 Fourier powers, down to $10^{-12}$, are invariant to $3.2\times10^{-8}$ relative.
- Every crystal mode maps to an integer mode. The crystal's harmonic lattice is $5D_4$, which $W(F_4)$ preserves.
- Perturbation modes off that lattice do not map to integer modes. For example, the $|n|^2=51$ shell carrying 74% of the 0.447 vector is odd, and $H$ sends odd-sum vectors to half-integers.

**Consequences.**
- (i) In $\mathbb R^4$ the crystal's point group is $W(F_4)$. L46-C's irreducible Bloch wedge should use order 1152 (3× smaller than the $B_4$ wedge it specified). Its degeneracy expectations should use $W(F_4)$ irreps (dimensions 1, 2, 4, 6, 8, 9, 12, 16).
- (ii) The box samples only a $B_4$-invariant, not $W(F_4)$-invariant, set of Bloch vectors. So the 0.447 sideband's box value is one member of a $W(F_4)$ star of Bloch vectors that the box only partly holds. This strengthens FP_REVIEW's Bloch–Floquet lane.
- PS-R45-5 said "$B_4$ … irreducible ⇒ 4-fold translation multiplet". That conclusion survives, but the group was named too small.

**Supporting pattern (D/I1, post hoc on RESULTS_45b).** DC1b's negative eigenvalues regroup into plausible $W(F_4)$ multiplets across parity classes:
- $-0.1935$ (×3 in $p0$) and $-0.1933$ (×6, class $p2$): $3+6=9$, a $W(F_4)$ irrep dimension;
- $-0.0370$ ($p1$, ×4) and $-0.0380$ ($p3$, ×4): $4+4=8$, also an irrep dimension;
- $-0.758$ (1) and $-0.396$ ($p1$, ×4).

The total is 22 negative directions. The 0.1% and 3% splittings inside a multiplet would be box breaking at $n=6$.

**Kill test.** Apply $H$ to the saved DC1b $p0$ and $p2$ eigenvectors (`w-l1b/work/dc1b_phi_G3_defl_p{0,2}.npz`), lifted to the full grid. If they span an $H$-invariant 9-space to within the splitting, the multiplet reading survives. It is killed if the overlap is below 0.9. For t01, a phase-level check (not just power) of $H$ modulo a translation.

**Lane L46-PS6 (fold into L46-C plus a small diagnostic).** Re-freeze L46-C with the $W(F_4)$ wedge and an $H$-symmetry guard on the relaxed cell. Add the DC1b multiplet diagnostic. Bands: **F4-MULTIPLETS** (both groupings $H$-closed at overlap ≥0.9); **PARTIAL**; **NO** (kill); **NOTDONE**. Price ≤0.3 CPU-h, ≤1 GB (DC1b is a $25^4$-even field). Grade C/I1.

## FP-PS-7 — DC1's $p1$ negative mode is the site-centred/off-centred droplet instability of homoclinic snaking; the true index-1 barrier at $4\varepsilon_r$ is just below 1.570

**Observation.** DC1 has one strong $p0$ negative ($-0.190$) and one weak $p1$ negative ($-0.0127$, translation-constrained, class multiplicity 4, so a vector 4-plet). DC1's droplet spans 2.24 carrier periods. Index 1 held at 4.71 and 3.19 periods (FP_REVIEW Q-arith; credit PS-R45-3 / PS-FP45-1).

**Reading (D; known result in disguise).** Localized crystal patches in Swift–Hohenberg-type models lie on intertwined **snaking** branches: site-centred and off-centred families, joined by asymmetric "rung" states. Few-period patches gain extra unstable directions that are exactly these off-centring 4-plets. Credit, unverified here: Burke & Knobloch 2006/2007; Lloyd, Sandstede, Avitabile & Champneys 2008 (localized hexagon patches); Thiele et al. 2013 (localized states in the conserved Swift–Hohenberg / PFC equation). The pinning that drives snaking is exponentially small at many periods (beyond all orders, as PS-R45-1 noted) but $O(1)$ at 1–2 periods. That explains why the record's Newton saddles lose index 1 exactly where the period count falls.

**Prediction.** Descending from DC1 along the $p1$ 4-plet, with the $p0$ direction held as the unstable one (index-2→1 HiSD), reaches an **off-centred** index-1 saddle with $\Phi_4\in[1.54,1.5702]$. The eigenvalue is small ($|\lambda_{p1}|/|\lambda_{p0}|=0.067$), so the drop is small.

**Missed by FP_REVIEW (logic, B-level if the premises hold).** If L46-A0 returns BOUND at **every** ladder box of DC1, then $\Delta F_{MP}(L)\le\Delta F_P(L)$ for all $L$. So $\limsup\Delta F_{MP}\le100.49$, which gives $\Phi_4\le1.5703<1.674$, and **H0 (EPSFREE) is killed by L46-A0 alone**, with no index-1 saddle needed. One direction of the $\varepsilon_r$-law, "the barrier drops", is therefore decidable cheaply. FP_REVIEW's statement "unestablished in either direction" is true today but undersells what A0 can settle.

Proposed fixes:
- add an **H0-KILL** band to A0, firing when BOUND holds at ≥3 ladder boxes including the largest, with $\Delta F_P$ increasing;
- make L46-A's EPSFREE band unreachable when A0 fired H0-KILL (consistency guard);
- the same applies to DC1b at $9\varepsilon_r$, with the bound 1.18.

**Kill test.** The HiSD descent from DC1 along $p1$ ends at a saddle whose identity guard fails (it does not connect UNIFORM to CRYSTAL), or with $\Phi_4<1.54$, or it finds no index-1 state.

**Lane L46-PS7 (put it in front of L46-A).** Index-2→1 HiSD from DC1 at $n=10$ (saved `dc1_4x_phi_n10.npy` and `_defl_p1.npz`). If successful, continue the ladder $n=10\to16$ with an all-class index check at the largest box.
- **Bands:** **OFFCENTRE** (index-1, identity guard passes, $\Phi_4\in[1.54,1.5702]$, centre displaced along the $p1$ direction); **OFFCENTRE-LOW** (same, but $\Phi_4<1.54$); **OTHER-SADDLE** (index 1 but identity fails); **NO-DESCENT** (flow returns to DC1 or stalls); **NOTDONE**.
- **Price:** about 2–4 CPU-h, ≤2 GB ($60^4$ full grid is needed once the $Z_2^4$ parity is broken, so the full field must be priced; first chunk measured at $n=8$). Disk ≤0.5 GB per chunk.
- **Grade cap:** C/F3/I1.

## FP-PS-8 — "same $\eta$" fails a second way: at fixed $\eta$ the tail length $\xi_\parallel$ shrinks like $\varepsilon_r^{-1/2}$ in $x$-units but is fixed in $\xi$-units, so box ladders must be scaled by $\sqrt{\varepsilon_r}$, and the DC1 ladder fit already shows it

**Observation (C/I1 arithmetic).** At fixed $\eta$, $a\propto\varepsilon_r$, so $\xi_\parallel\propto\varepsilon_r^{-1/2}$. DC1 ($4\times$) predicts a ladder length ratio of 2.0 against op; the record fits give $11.42/4.45=2.57$ (different windows: op $n\le32$, DC1 $n\le16$). The corresponding $\xi_\perp$ ratio would be 1.41. So at fixed $\eta$, in $q_0\sqrt{\varepsilon_r}$ units the ladder is roughly invariant, as the one-parameter reduction says. The NWS perpendicular scale, however, is not (FP-PS-3).

**Use.** A frozen, a-priori ladder plan for L46-A and B: box sizes in units of $\xi_\parallel=\sqrt{4q_0^2/a}$, with $L_{max}\ge6\xi_\parallel$. That is $L_{max}\approx52$ at $4\varepsilon_r$ and $\approx35$ at $9\varepsilon_r$, both affordable at the resolutions L46-A specifies.

**Kill.** L46-A's measured ladder lengths at $4\varepsilon_r$ and $9\varepsilon_r$ differ from $\ell_{op}\sqrt{\varepsilon_{op}/\varepsilon_r}$ by more than a factor 1.5 at matched windows in $\xi$-units. This is a parameter for L46-A, not its own lane. Grade D/I1.

---

## Dispositions I recommend for FP_REVIEW's own items

| FP_REVIEW item | My recommendation |
|---|---|
| corr. 103, "DC5 bias plausibly <1%" | **Amend** (FP-PS-4): the ladder length, not $R_{eq}$, controls the bias. DC5 is probably biased ≳5% high. The KILL is unaffected. |
| §2.2, "DC5 nucleus geometrically smaller, not only weaker" | **Qualify** (FP-PS-3): the core is smaller, but the along-$k$ tails are longer. |
| L46-A bands LIN/SQRT/BOTH/NEITHER | **Keep, with a note**: the NWS $\varepsilon^{1/4}$ perpendicular scale makes non-integer exponents natural (FP-PS-3). NEITHER should not be read as "regime crossover" alone. |
| L46-A0 | **Add the H0-KILL band** (FP-PS-7). |
| L46-C | **Re-freeze** with the $W(F_4)$ wedge and $H$ guard (FP-PS-6). |
| L46-D (label boundary s38↔s01) | **Hold until L46-PS1**: if s38 is a strained $D_4$, L46-D maps an orientation boundary, which is a different question. |
| PS-FP45-1 (≥3 periods) | Register, now with a mechanism (FP-PS-7, snaking pinning). |
| PS-FP45-5 (two-step via a non-$D_4$ precursor at $9\varepsilon_r$) | Weakened. DC1b's spectrum groups into $W(F_4)$ multiplets (FP-PS-6), which points to a symmetric few-period $D_4$ cluster, not a foreign precursor. Still park it. |
| PS-FP45-6 (even on-shell direction vs fcc12) | Keep parked. Note there are 1164 commensurate $A_3$ systems on the shell, so a "toward fcc12" overlap test needs an orientation-matched projector. |

## Suggested run-46 order (cheap first)

1. L46-PS5 (seconds)
2. L46-PS1 and PS2 (record, ≤0.5 CPU-h)
3. L46-PS6, inside L46-C
4. L46-A0, with the H0-KILL band
5. L46-PS7
6. L46-A
7. L46-PS4, sharing L46-B's slot
8. L46-PS3(a), attached to every certified saddle

## Grades

| Item | Grade |
|---|---|
| s38 end set has $D_4$ triad graph, angles within ±0.02, frame anisotropy ±3%, 18+6 shell split (P5) | C/I1 |
| 97 / 1164 / 1552 commensurate $D_4$ / $A_3$ / $A_2$ systems on shell 50 at $L=5\pi$ (P4) | C/I1 |
| Mode-envelope moment anisotropy 16 (op), 40 (DC5) (P1) | C/I1 (one box each, box-limited along $k$) |
| Ladder-length ratio 1.246 vs $R_{eq}$ 0.677 (P2) | C/I1 arithmetic on C/F3/I1 fits |
| Lower-edge minimal quintic, irreducible, Galois $S_5$ (P3) | C/I1 (SymPy only; B needs a second tool) |
| t01 power $W(F_4)$-invariant to $3\times10^{-8}$ (P6) | C/I1 (power only, phases not checked) |
| All readings, mechanisms (NWS, snaking, orientation prior, strained-$D_4$ relabel, multiplets) and predictions | D/I1 |

Recount unchanged: 90/45/27/14/4. G-D3 OPEN.
