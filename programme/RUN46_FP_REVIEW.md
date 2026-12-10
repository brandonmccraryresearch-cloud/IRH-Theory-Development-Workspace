# FP_REVIEW — IRH run 46 first-principles close review (FP REVIEWER hand)

- **Rule:** dragon_swarm SKILL.md rule 8. Run under `multi-agent-first-principles` and `first-principles-unification` (six steps).
- **Hand:** FP REVIEWER, one Dragon subagent at depth 2. The KILLER (`FP_KILLER.md`) and PATTERN-SEEKER (`FP_PATTERNS.md`) work separately. This file was written without reading theirs, and the coordinator merges the three.
- **Written:** 2026-12-10 20:29–20:40Z (14:29–14:40 CST). This is after pass-2 adjudication and the recount (90/45/27/14/4, unchanged).
- **Boot ID:** `2a964142-b676-48b3-b988-0600dd57c369` at start (20:29:22Z) and at end (20:36:05Z). It did not change, so the quick checks stand.
- **Scope guard:**
  - Nothing here changes a frozen verdict, a grade, the recount or a running lane.
  - Corrections are **proposed**, numbered from 141.
  - No extensive $F$ is compared across box sizes.
  - No physical noise value is given.
  - There is no barrier, rate or $\varepsilon$-law claim.
  - $c_L^2/c_T^2$ stays record-only.
- **Independence:** **I1** throughout (one model family). Quick checks are single-tool, so measured items cap at **C/I1** and readings at **D/I1**.

## CLAIM and STATUS

**CLAIM.**
1. **The oeee 4-plet is not a box sideband.** The negative oeee 4-plet that blocks L46-A at both off-op points is, at both e2 and e4, the **relative carrier–envelope translation mode**: the droplet's envelope slides while the $D_4$ carrier stays fixed. The evidence:
   - span fraction in {carrier shift, envelope shift} is 0.998 at e2 and 0.955 at e4;
   - the overlap with total translation is $\sim10^{-10}$;
   - the eigenvalue at DC1 changes by only 1.2% between boxes $n=8$ and $n=10$.

   It is an intrinsic droplet mode, set by $\xi$, not by $L$ (C/I1 single-tool, plus record arithmetic).
2. **e2's blocking negative is within 3× of grid pinning.** At e2 the negative ($-1.21\times10^{-4}$) is only 2.7× the 6-ppp grid's translation-pinning scale ($R(\partial_1Q)=4.4\times10^{-5}$). A grid origin for e2's NOTDONE reason cannot be excluded (C/I1). At e4 the ratio is 62.
3. **The e2 escalation had no power.** The search's frozen GAD horizon ($T=60$) is about 140× shorter than the mode's e-folding time ($8.3\times10^{3}$). "Returned to the base" is the expected no-power outcome, not evidence against an off-centre saddle (C/I1 arithmetic on frozen constants).
4. **The radial seed fixes one carrier phase.** Three Z$_2^4$-even carrier phases exist (carrier value at the centre 24, 0 or $-8$). Only the first was ever explored. This is a known snakes-and-ladders structure in disguise (D/I1, credit below), and it gives the cheapest next attack on G-D3's saddle question.
5. **The lower wedge edge depends on three numbers.** FP-PS-5's lower edge is a function of three dimensionless numbers only: $S_{D_4}=T^2/(nQ)=64/141$, $S_{fcc}=16/45$ and the prefactor ratio $\kappa=(n^3/T^2)_{fcc}/(n^3/T^2)_{D_4}=2$. The upper edge depends on $S_{D_4}$ alone (C/I1 numeric, 30 digits).
6. **Aliasing is at most part of L46-O's axis preference.** At $L=5\pi$, $N=32$ the axis star is the *only* orientation class whose cubic products are alias-free. That is suggestive, but aliasing fails to order the non-axis classes and fails at $6\pi$, so it cannot be the whole mechanism (D/I1 reading on a C/I1 count).

**STATUS.**

| Check | Tool | Exit | Result |
|---|---|---|---|
| Q1 oeee eigenvector decomposition at e2 ($n=10$) and e4 ($n=8$) (`/tmp/fp46/oeee_decomp.py`, sha `f3ba3892…`) | conda Python 3.11.16, NumPy/SciPy, record `ga10core.py` (sha `51430a05…`), saved `Q_*_eeee.npz` and `eig_*_eeee_oeee.npz` | 0 / 0 | PASS. It reproduces the recorded eigenvalues ($-0.0125312803$; $-1.2099141\times10^{-4}$) as Rayleigh quotients, residual $7.6\times10^{-5}$ (float32 vectors) |
| Q2 aliasing census of all $D_4$ orientations, shells 50 and 72 (`/tmp/fp46/alias.py`, sha `f8bcf662…`) | same Python, integer enumeration | 0 | PASS. Re-enumerates **97** and **41** orientations with the recorded class compositions |
| Q3 dimensionless reduction of the wedge edges (`/tmp/fp46/edge.py`, sha `ee3261d4…`) | mpmath, 30 digits | 0 | PASS. $\eta_{lo}=0.567159902448139690\ldots$ from the reduced form; upper edge equals $\sqrt{141/295}$ |
| Record arithmetic (GAD horizon, ratios, $\xi$) | by hand from REPORT_A, a46sad.py, RESULTS_45b, VREC45 | n/a | PASS |
| Second tool or independent hand on Q1–Q3 | — | — | **NOT RUN**, so every measured item caps at C/I1 |

Limits followed: threads 1, `ulimit -v 2500000`, peak RSS 225 MB, total CPU about 40 s. No lock. Nothing was written outside `/tmp/fp46/` and this file.

---

## 1. Shadows (run-46 results used here)

| ID | Shadow | Source | Recorded grade |
|---|---|---|---|
| S1 | FP-PS-5: $\eta_{lo}^2$ is a root of an irreducible quintic with $\mathrm{Gal}=S_5$; upper edge $\sqrt{141/295}$ | ADJ R1 | B/F/F2/I1 |
| S2 | L46-R: PRIMARY 40/40 (run 14), 35/40 (run 18); s38 is a box-incommensurate $D_4$; the $6\pi$ nonD4 ends are 42-mode shell-72 states | ADJ R2 | C/E/F3/I1 |
| S3 | L46-O: axis 11/42 against a prior of 1/97 at $5\pi$, class counts $[11,4,4,16,7]$ for sizes $[1,12,12,24,48]$; $6\pi$ 10/35 against 1/41 (reported only) | ADJ R3 | C/E/F3/I1 |
| S4 | L46-C: t01 Bloch-stable; 0.44699 = TA ×3 at $q^*=0.4e_i$ (box quantum $2/5$ at $L=5\pi$) | ADJ R4 | C/E/F3/I1 |
| S5 | L46-A0: per-box BOUNDs; DC1 point NOTDONE; DC1b BOUND per box | ADJ R5–R6 | C per box / none |
| S6 | L46-A: e2 = eeee 1 + oeee ×4 at $-1.20991\times10^{-4}$ ($1.196\tau$); e4/DC1 $n=8$ oeee ×4 at $-0.0125313$; escalated feee search returned the base | ADJ R7, corr 133, 138 | C (index data) / none |
| S7 | Run 45: DC1 $n=10$ $p1$ (= oeee class) at $-0.0126772$, translation-distinct; op $n=12$ and DC5: $p1$ translation modes only ($\pm4.7\times10^{-7}$ at DC5) | RESULTS_45b, VREC45 | C/I1 |
| S8 | Corr 134: at e4 the translation Rayleigh quotient is about $\tau_{e4}$ | RECORD_FIXES | ACCEPT |
| S9 | Failure: e9 has index $\ge17$ and every string search failed (builder-only) | ADJ R7 | none |

## 2. Questions (1)–(4) applied to each result

### 2.1 L46-A / S6–S8: what the oeee 4-plet is

**(1) Further breakdown: done, Q1.** On the saved eeee field $Q$ I built three vectors in the oeee sector, all spectrally exact:
- $v_T=\partial_1Q$, the total translation;
- $v_C$, the carrier shift (each Fourier mode multiplied by its nearest-carrier wavenumber $K_1=2\,\mathrm{round}(k_1/2)$);
- $v_E=v_T-v_C$, the envelope shift.

| point | $\lambda_{oeee}$ (record) | $\langle u,\hat v_T\rangle$ | $\langle u,\hat v_E\rangle$ | $\langle u,\hat v_C\rangle$ | span$\{v_C,v_E\}$ fraction | $R(\hat v_T)$ (grid pinning) | $\lvert\lambda_{oeee}\rvert/R(\hat v_T)$ |
|---|---|---|---|---|---|---|---|
| e2, $n=10$ | $-1.20991\times10^{-4}$ | $-4.8\times10^{-11}$ | 0.9964 | $-0.097$ | **0.998** | $4.41\times10^{-5}$ | **2.7** |
| e4, $n=8$ | $-1.25313\times10^{-2}$ | $-2.8\times10^{-10}$ | 0.9733 | $-0.136$ | **0.955** | $2.02\times10^{-4}$ | 62 |

**Reading (C/I1 measured; the identification is D/I1).**
- The negative oeee direction is orthogonal to translation and lies almost entirely in the plane spanned by the carrier and envelope shifts. It is therefore the *relative* translation: the envelope moves against a fixed carrier.
- The $R(\hat v_T)$ value at e4 reproduces corr 134's "about $\tau_{e4}$" ($\tau_{e4}=2.04\times10^{-4}$), which is an internal consistency check.
- Caveat: the Rayleigh quotient of my crude relative vector (orthogonalised $v_C$) is **positive** (0.0197 at e4, $6.8\times10^{-4}$ at e2). The 0.2–4.5% of $u$ outside the plane carries the negative curvature, so the plane identifies the mode but not its energy.

**(2) Dimensionless form: does it scale with $L$ or with $\xi$?**
- *$L$:* at DC1 ($4\varepsilon_r$, 6 ppp) the mode is $-0.0125313$ at $n=8$ (VA) and $-0.0126772$ at $n=10$ (run 45, VREC). That is a 1.2% change, while $(2\pi/L)^2$ changes by 56%. **It is not a box-quantised sideband** (C/I1, record arithmetic, two runs). In contrast, L46-C's 0.44699 level *is* a box-quantised TA mode ($q^*=2/5$ = one box quantum at $L=5\pi$), so it is not an intrinsic gap and must move as $L^{-2}$ at large $L$ (D/I1 reading of S4).
- *$\xi$:* using the record ratios $L/\xi_\parallel$, $\xi_\parallel(e2)=12.22$ and $\xi_\parallel(e4)=8.64$ (ratio $\sqrt2$, as one-mode scaling requires). In units of the base eigenvalue, $\ln\lvert\lambda_{oeee}/\lambda_0\rvert=-6.73$ (e2) and $-2.79$ / $-2.71$ (e4, $n=8$ / $10$). Two readings fit equally well:
  - (a) $\propto e^{-c\,\xi_\parallel}$ with $c\approx1.1$;
  - (b) $\propto\varepsilon^{5.7}$.

  Both predict $\lvert\lambda/\lambda_0\rvert\sim10^{-5}$ at op, below $\tau=10^{-3}\lvert\lambda_0\rvert$, which matches S7 (op is index 1). Separating them needs a third $\varepsilon$ point, or the sign test in L47-FP2. D/I1.
- Reading (a) is the standard *beyond-all-orders* carrier–envelope locking of localized Swift–Hohenberg states. In the amplitude equations the relative shift is an exact zero mode, broken only at order $e^{-\mathrm{const}\cdot q_0\xi}$. Its sign alternates along the snaking branch. Credit: Pomeau 1986; Burke & Knobloch 2006–07 ("snakes and ladders"); Kozyreff & Chapman 2006; Lloyd–Sandstede–Avitabile–Champneys 2008 for 2D patches. All credit only, not re-checked here. Not new.

**(3) Inherited assumptions found.**
- **A-1 (inherited: the radial seed's carrier phase).** `seed_from_profile` puts the carrier $4\sum_{i<j}\cos2x_i\cos2x_j$ at its **maximum** (value 24) at the droplet centre. A half-period shift ($\pi/2$) along one axis gives value 0, and along two axes gives value $-8$. Both are still Z$_2^4$-even, so they are distinct eeee seeds that the machinery can already run. A shift along three or four axes is equivalent to one or zero. Only phase 24 was ever explored (EXP-4605 seeds). In snaking theory these are the other symmetric branches. The branch whose relative mode is positive is the natural index-1 candidate, and the rung (asymmetric) states connect the branches.
- **A-2 (inherited: "escalated search returned the base" means no off-centre saddle).** Method (i) is GAD from $B+0.02\lVert B\rVert u$ with dt 0.02 and maxit 3000, so $T=60$ (`a46sad.py` / `a5.py` constants). The descent rate along $u$ is $\lvert\lambda\rvert$, so the growth over the horizon is $e^{60\times1.21\times10^{-4}}=1.007$. Even a 10× preconditioner gain gives $\lesssim1.08$. GAD then meets its $10^{-5}$ tolerance near $B$, and the Newton polish returns $B$. The string climb also converged to $B$ (log `a5s_e2_feee.log`, climbpolish to $80.91581395259166$). **The e2 escalation had no power to leave the base.** C/I1 arithmetic.
- **A-3 (inherited: a 6-ppp index count at $\lvert\lambda\rvert\sim10^{-4}$ is physical).** At e2 the blocking negative sits $1.2\tau$ deep and only 2.7× above the grid's translation pinning. Corr 134 already flags that projection is not removal; this goes further, because the grid also pins the *relative* mode. A resolution test is owed before e2's NOTDONE reason is read as physics.
- **A-4 (translation handling, corr 134).** Confirmed consistent. The oeee mode is translation-distinct both with and without the constraint (the record values, plus my overlap of $10^{-10}$–$10^{-11}$).

**(4) Lanes:** L47-FP1, L47-FP2 and L47-FP3 in §5.

### 2.2 L46-A0 (S5)
- (1) No further breakdown. A per-box bound is already the atomic statement. The concatenated-path premise (corr 131) is the only open piece, and L-4 covers it.
- (2) $\Delta F_P/L^4$-type densities would be the scaling-safe form, but no claim is made because cross-box comparison is barred.
- (3) Inherited: the $\pm v_0$ flow endpoint is the *axis-star* bulk crystal in every box (corr 128). With A-1 in view, the $+v_0$ branch's choice of carrier phase is also inherited from the seed. No change.
- (4) No new lane. L46-A0's n=12 is a cap outcome and is already carried.

### 2.3 FP-PS-5 (S1)
- **(1)/(2) Dimensionless reduction (Q3, C/I1).** Write each star as $f=(n^3/T^2)\,h(\eta;S)$ with $h=\min_x\big[\tfrac12(3\eta^2-1)x^2-\lvert\eta\rvert x^3+x^4/(4S)\big]$ and $S=T^2/(nQ)$.
  - $S_{D_4}=64/141$, which is exactly the selection ratio $S=\tau^2/q_4$. $S_{fcc}=16/45$, and $\kappa=2$.
  - The tie $\tfrac38h(\eta;S_{D_4})=\tfrac34h(\eta;S_{fcc})$ gives $\eta_{lo}=0.5671599024481397\ldots$, matching the B-graded value.
  - The upper edge solves $3\eta^2-1=2\eta^2S_{D_4}$, i.e. $\eta_{up}^2=1/(3-2S_{D_4})=141/295$.
  - Sensitivities: $\partial\eta_{lo}/\partial S_{D_4}=-1.771$, $\partial\eta_{lo}/\partial S_{fcc}=+2.233$, $\partial\eta_{lo}/\partial\kappa=+0.141$.
  - **Reading (D/I1):** the wedge is $D_4$'s better $S$ (upper edge) against fcc12's larger prefactor, $\kappa=2$ (lower edge).
- (3) Inherited: the claim that "non-solvability" is specific to these constants. The $S_5$ group may be generic for this family of ties, which would make it a property of the one-mode tie, not of $D_4$. That leads to lane L47-FP4.
- Does not change R1's grade or wording. An optional added sentence is proposed as corr 145.

### 2.4 L46-R and L46-O (S2, S3)
- (1) Breakdown: L46-O's AXIS-PREFERRED splits into three possible sources: (i) the IC measure, (ii) grid anisotropy, which is aliasing because the linear operator is exactly isotropic on lattice modes, and (iii) nonlinear kinetics. Part (ii) is testable by counting (Q2).
- **Q2 result (C/I1 count; reading D/I1).** Fraction of ordered star triples whose sum has a component $\lvert q_i\rvert\ge N/2$:

| box | class (size: composition) | $N=32$ | $N=48$ | observed per-orientation rate |
|---|---|---|---|---|
| $5\pi$ | 1: (5,5,0,0)$_{24}$ axis | **0.000** | 0 | 11 |
| $5\pi$ | 12: (7,1,0,0)$_8$+(4,4,3,3)$_{16}$ | 0.014 | 0 | 4/12 or 4/12 (the two size-12 classes are not separated in the record) |
| $5\pi$ | 12: (7,1,0,0)$_4$+(5,5,0,0)$_4$+(5,4,3,0)$_{16}$ | 0.007 | 0 | (as above) |
| $5\pi$ | 24: (6,3,2,1)$_{16}$+(5,5,0,0)$_4$+(4,4,3,3)$_4$ | 0.022 | 0 | 16/24 = 0.67 |
| $5\pi$ | 48: (6,3,2,1)$_{16}$+(5,4,3,0)$_8$ | 0.022 | 0 | 7/48 = 0.15 |
| $6\pi$ | 1: (6,6,0,0) axis | 0.123 | 0 | 10 (of 35) |
| $6\pi$ | 16 | 0.139 | 0 | — |
| $6\pi$ | 24 | 0.144 | 0.001 | — |

  - The axis star is the unique alias-free class at $5\pi/N32$. But the 24- and 48-classes have equal aliasing and per-orientation rates 4.6× apart.
  - At $6\pi$ every class aliases at 12–14% and the axis is still strongly preferred (10/35 against 1/41).
  - **So cubic aliasing is at most a partial cause** (D/I1). The record note that the axis star has the *highest* $F$ at $N=32$ points to kinetics over energetics. That note is PS input, not re-checked.
- (3) Inherited:
  - the label ruling (swappable, already marked);
  - the "orientation is decided early" picture (unstated in the record);
  - the IC measure as isotropic (never tested).
- (4) Lane L47-FP5 (the $N=48$ pilot).

### 2.5 L46-C (S4)
- (2) As noted in 2.1, 0.44699 is the TA branch at one box quantum. It is a finite-$L$ number. Any "gap" language must say "box-quantised, scales as $L^{-2}$". This is a reading, D/I1. The record wording ("single-box gap … TA branch at $q=0.4e_i$") is already correct.
- (3) Inherited: the near-tie position. P2 is 0.0011 in $\eta$ from the $D_4$/fcc12 tie, so the stability result is local to a strip where, by §2.3, the competition is set by $\kappa$ against $S$. No lane is needed beyond the carried record.
- Discretion: nothing about $c_L/c_T$ goes outside the record.

## 3. Inherited-assumption map (new items only)

| ID | Assumption | Label | Why it was adopted | Effect |
|---|---|---|---|---|
| A-1 | The radial seed has the carrier maximum at the centre | INHERITED | Copied from the op seed (run 13), where it gives index 1 | Two other symmetric eeee droplets were never explored |
| A-2 | Escalation returning to base means no off-centre saddle | INHERITED | Same GAD constants as at op, where every $\lvert\lambda\rvert$ is $O(10^{-2})$ | The e2 escalation had no power |
| A-3 | A 6-ppp count at $\lvert\lambda\rvert\sim10^{-4}$ is physical | INHERITED | Frozen $\tau=10^{-3}\lvert\lambda_0\rvert$ rule, with no grid-pinning floor | e2's NOTDONE reason may be grid-made |
| A-4 | The oeee 4-plet is a box effect | (an open question in the task) | — | Refuted at C/I1: 1.2% box dependence; it is the relative carrier–envelope mode |
| A-5 | The $S_5$ group is specific to the $D_4$/fcc12 constants | INHERITED (implicit in "not expressible in radicals" emphasis) | Never tested | L47-FP4 |
| A-6 | The axis preference is dynamical, not a discretisation artefact | INHERITED | Never tested | Partial aliasing signal; L47-FP5 |

## 4. Proposed corrections (for the coordinator's log; nothing edited here)

| # | Target | Proposed text | Direction |
|---|---|---|---|
| **141** | REPORT_A §3.2, ADJ R7 "e2 escalated search returns the base" | Add: "The method-(i) GAD horizon ($T=\mathrm{dt}\cdot\mathrm{maxit}=60$) is about $1/140$ of the oeee e-folding time ($1/\lvert\lambda\rvert\approx8.3\times10^3$); growth along $u$ is about 1.007. Returning to the base therefore carries no evidence about an off-centre critical point." | Tightening (wording) |
| **142** | ADJ R7 scoped data (a)/(b) | Add a descriptive identification: "The oeee ×4 negative direction lies 0.998 (e2) / 0.955 (e4) in the span of the carrier-shift and envelope-shift fields and is orthogonal to $\partial_aQ$ to $10^{-10}$: it is the relative carrier–envelope translation (C/I1, FP quick check, single tool)." | Neutral (descriptive) |
| **143** | ADJ R7 "Why C", e2 | Add: "At e2 the oeee value is 2.7× the 6-ppp translation-pinning Rayleigh quotient ($4.4\times10^{-5}$); a discretisation origin of the second negative is not excluded until a resolution check exists." | Tightening |
| **144** | ADJ R7 "What it does NOT show" | Add: "Nothing about Z$_2^4$-even critical points seeded with the other two carrier phases (centre value 0 or $-8$); only the carrier-maximum seed was searched." | Tightening |
| **145** | ADJ R1 (optional added sentence; no grade change) | "$\eta_{lo}$ depends only on $S_{D_4}=64/141$, $S_{fcc}=16/45$ and $\kappa=2$; $\eta_{up}^2=1/(3-2S_{D_4})$ (C/I1 numeric)." | Neutral |
| **146** | L46-C record wording wherever "gap 0.44699" appears outside the run tree | Qualify as "box-quantised TA level at one box quantum ($L=5\pi$), not an intrinsic gap" | Tightening |

None of these changes a band, a grade or the recount.

## 5. Freeze-ready lanes for run 47

The machine rules apply to all of them: heavy lock, `ulimit -v 4194304`, threads 1, a measured first chunk, resumable chunks, an over-cap clause (L-5), interrupted-CPU counting (L-6), and full-segment checks where relevant (L-4).

### L47-FP2 (lead; cheapest attack on the off-op saddle): alternative carrier phases in the eeee sector
- **Problem:** L46-A found no index-1 saddle off op. Is the true nucleus a *different* symmetric droplet?
- **Hypothesis H-PHASE:** at e4 ($n=8$) and e2 ($n=10$), at least one of the carrier-phase-0 or phase-$(-8)$ radial seeds converges to an eeee critical point whose full-space certificate is index 1 and whose identity guard passes (UNIFORM / crystal).
- **Method:**
  - Run the existing `a5.py search` and `cert` with `seed_from_profile` modified only in the carrier phase: shift by $\pi/2$ on axis 1, and on axes 1 and 2.
  - Use the same profile, $\tau$ rule, guard and certificate as EXP-4605.
  - Same-box energies only.
  - Controls: phase 24 must reproduce the record base to $10^{-10}$; a planted wrong-phase field must be detected by a carrier-value check at the centre.
- **Kill condition:** both alternative phases at both points either (a) converge to the phase-24 base modulo symmetry, or (b) give certificates of index $\ge2$ / fail the guard. Then H-PHASE is KILLED and the attack moves to rung states (L47-FP3).
- **Bands:**
  - **PHASE-SADDLE** (index 1 at both e2 and e4, complete and converged): feeds L46-A's law question as new certified points.
  - **PHASE-ONE** (index 1 at exactly one point).
  - **PHASE-NONE** (kill).
  - **NOTDONE** (cap, unconverged, or restart without resume).
- **Price:** 4 searches + 4 certificates.
  - e4 measured at 930 s search + 515 s certificate; e2 at 1907 s + 1339 s.
  - CPU about $2\times(930+515+1907+1339)\approx9.4\times10^3$ s, so **about 2.6 CPU-h**, with a cap of 4 CPU-h.
  - RSS $\le0.9$ GB (record peak 0.86 GB).
  - Disk $\le0.15$ GB (fields and eigenvectors, no checkpoint directories unless priced).
- **Grade cap:** C/E/F3/I1.

### L47-FP1: resolution test of the e2 blocking mode
- **Hypothesis H-PHYS:** e2's oeee ×4 negative is physical: at 8 ppp (`a5.py refine`, $n=10$) it stays below $-\tau$ with $\lvert\Delta\lambda\rvert/\lvert\lambda\rvert\le0.3$. Control: e4 at 8 ppp (62× above pinning) should be stable.
- **Method:** spectral refine plus Newton, then the oeee certificate only, plus $R(\partial_1Q)$ at both resolutions.
- **Kill:** at 8 ppp, $\lambda_{oeee}(e2)\ge-\tau$, which means e2's NOTDONE reason was grid-made. Record it as such; e2 then goes back to the escalation ladder.
- **Bands:**
  - **STABLE-NEG** (below $-\tau$, change $\le30\%$);
  - **SHIFTED-NEG** (below $-\tau$, change $>30\%$);
  - **SUB-TAU** ($\lvert\lambda\rvert<\tau$) = kill;
  - **FLIP** ($\lambda>+\tau$) = kill;
  - **CONTROL-FAIL** (e4 changes $>10\%$) = lane void;
  - **NOTDONE**.
- **Price:**
  - e2 at 8 ppp has 3.1× the dof; the 6-ppp oeee solve took 342 s, so the certificate is about 1100 s, refine plus Newton $\le1.5$ CPU-h, and RSS about 2.7 GB ($\le4$ GB cap).
  - e4 at 8 ppp is about 0.6 CPU-h, RSS about 1.2 GB.
  - Total about **2.5 CPU-h**, cap 3.5 CPU-h.
  - Disk $\le0.1$ GB.
- **Grade cap:** C/E/F3/I1.

### L47-FP3: rung (asymmetric) saddle with a search that has power
- **Hypothesis H-RUNG:** at e4 an index-1 critical point exists in feee with the envelope displaced relative to the carrier along the oeee direction (credit PS-R46-6's "off-centre along the $p1$ 4-plet").
- **Method:** a constrained family $\langle\phi-B,\hat u_{rel}\rangle=d$, using GAD in the complement at $d\in\{k\cdot\pi/16\}_{k=0..8}$ (up to half a carrier period). Take the $d$-profile of the constrained critical energy (same box), then do an unconstrained Newton polish at the profile's interior extremum and run the full certificate.
- **Kill:** the profile is monotone on $[0,\pi/2]$ with no interior stationary point, or the polished point has index $\ne1$.
- **Bands:** RUNG-SADDLE / RUNG-HIGHER-INDEX / MONOTONE (kill) / NOTDONE.
- **Price:** 9 constrained GADs in feee at $n=8$ ($\approx2\times$ eeee dof). About 500 s each, so about **1.3 CPU-h** plus one certificate (about 0.3 CPU-h). Cap 2.5 CPU-h, RSS $\le1.2$ GB, disk $\le0.1$ GB.
- **Order:** run it only if L47-FP2 lands PHASE-NONE or PHASE-ONE.
- **Grade cap:** C.

### L47-FP4: is $S_5$ generic for one-mode ties? (desk + CAS)
- **Hypothesis:** for the tie $\tfrac{1}{\kappa}h(\eta;S_1)=h(\eta;S_2)$, the eliminant in $u=\eta^2$ has generic degree 5 and generic Galois group $S_5$ over $\mathbb Q(S_1,S_2,\kappa)$, so FP-PS-5's non-solvability is a property of the one-mode tie, not of $D_4$.
- **Method:** symbolic elimination (Singular and SymPy), then a specialization check at about 20 random rational $(S_1,S_2,\kappa)$, with irreducibility mod $p$, a 5-cycle and a transposition Frobenius.
- **Kill:** the generic eliminant factors, or most specializations have a solvable group. Then $S_5$ is special to these constants and the D4/fcc12 pair is arithmetically distinguished, which would be a finding in its own right.
- **Bands:** GENERIC-S5 / SPECIAL / NOTDONE.
- **Price:** $\le10$ CPU-min, $\le1$ GB, negligible disk.
- **Grade target:** B/F/F2 if two tools agree. I1.

### L47-FP5: discretisation test of the axis preference
- **Hypothesis H-ALIAS:** the $5\pi$ axis preference is partly an $N=32$ aliasing artefact. The axis star is the only alias-free class there (Q2), so at $N=48$, where all classes are alias-free, the axis share drops.
- **Method:** pilot of 10 run-14 IC draws (same seeds, P2, $L=5\pi$) at $N=48$, to the run-14 end time, labelled with the frozen R1–R7 plus class signature.
- **Kill:** axis share at $N=48$ $\ge$ the $N=32$ share on the same draws (paired). Then aliasing is not the cause and the lane escalates to an IC-measure test.
- **Bands (paired, same draws):**
  - **ALIAS-DRIVEN**: axis count drops by $\ge50\%$ of the $N=32$ count;
  - **PARTIAL**: drops by 1 or more but less than 50%;
  - **NOT-ALIAS**: no drop (kill);
  - **NOTDONE**.

  $n=10$ is a pilot. It is decisive only for NOT-ALIAS or for a total drop; otherwise it extends to 30.
- **Price:** not in the record. Measure the first draw, and gate the rest on the measured cost at a 20 CPU-h cap. An $N=48$ 4-D field is 5.3 M points, about 42 MB per float64 copy, RSS estimated $\le1.5$ GB, disk $\le0.5$ GB for end fields.
- **Grade cap:** C.

## 6. Grades summary (all I1)

| Item | Grade |
|---|---|
| oeee 4-plet lies in span{carrier shift, envelope shift} (0.998 / 0.955), translation-orthogonal | C/I1 (single tool) |
| 4-plet is box-insensitive (1.2% from $n=8$ to $n=10$), so not a box sideband | C/I1 (record arithmetic) |
| Identification as beyond-all-orders locking / snaking relative mode | D/I1 (reading; credit to the literature) |
| e2 negative is 2.7× grid pinning; resolution unproven | C/I1 |
| e2 escalation had no power ($T=60$ against $8.3\times10^3$) | C/I1 (arithmetic) |
| Three inequivalent even carrier phases; only one explored | C/I1 (algebra on the seed formula) |
| $\eta_{lo}=\eta_{lo}(S_{D_4},S_{fcc},\kappa)$; $\eta_{up}^2=1/(3-2S_{D_4})$ | C/I1 (numeric, 30 digits) |
| Axis star is the unique cubic-alias-free class at $5\pi/N32$; 97 and 41 orientations reproduced | C/I1 |
| Aliasing is at most a partial cause of AXIS-PREFERRED | D/I1 |
| 0.44699 is box-quantised (scales as $L^{-2}$) | D/I1 |

**Not claimed:**
- that any saddle exists;
- any barrier, rate or $\varepsilon$-law;
- any change to G-D3, which stays OPEN;
- any change to the recount (90/45/27/14/4) or to any frozen verdict.

**Boot at end:** `2a964142-b676-48b3-b988-0600dd57c369` (20:36:05Z), unchanged.
