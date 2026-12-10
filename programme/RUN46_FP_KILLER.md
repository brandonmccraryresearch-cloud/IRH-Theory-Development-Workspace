# FP_KILLER — independent killer pass on run 46 (rule-8 first-principles close review)

- **Written:** 2026-12-10, 20:29–20:37Z, by a separate Dragon subagent (depth 2, session c72a706c). It did not build, verify or grade any run-46 lane. It did not read the FP reviewer's or the FP pattern-seeker's files (`coord/FP_REVIEW.md`, `coord/FP_PATTERNS.md`, `fp/`). It read `ps/PROPOSITIONS.md` only as the adjudication quotes it.
- **Boot:** `2a964142-b676-48b3-b988-0600dd57c369` at start (20:29:21Z) and the same at the last check, before writing. No restart.
- **Independence:** same model family as every builder, verifier and grader, so **I1**. Separated in context only.
- **Scope guard:** no verdict, grade, band or recount (90/45/27/14/4) is changed. This is the only file written in the run tree. Scratch work is in `/tmp/fp46k/`.
- **Banned statements kept out:** no extensive $F$ is compared across boxes, no physical noise value is given, and nothing here is a barrier, rate or $\varepsilon$ claim. The $c_L/c_T$ value is not repeated, and nothing here goes to an external service.
- **Quick checks:** conda Python 3.11.16 / NumPy, threads 1, `OPENBLAS_CORETYPE=Haswell`, `ulimit -v 2500000`. Every check exited 0. Total CPU was about 35 s and peak RSS was under 0.35 GB.
  - Measured items are capped at **C/I1** (one tool, one hand).
  - Desk readings are **D/I1**.
- **Corrections:** PROPOSED only, numbered from 161. The grader rules on them.

## CLAIM and STATUS

**CLAIM.** No graded run-46 verdict falls. Two attacks land as wording or interpretation problems, and each comes with a cheap, decisive kill lane:
1. **L46-O (lands, C/I1 on the fact).** On the $L=5\pi$ box lattice, the 24 axis-star vectors are the **only** shell-50 vectors with 56 resonant triad channels. The other 720 vectors have 24. At $L=6\pi$, shell 72 shows the same pattern: 32 against 20.
   - So the box lattice itself favours the axis star combinatorially. This finite-box effect has no $\mathbb R^4$ counterpart, and it is a named alternative to "dynamical" preference.
   - The allowed wording "dynamically over-represented" claims more than the data shows.
2. **L46-A descriptive (lands as an alternative explanation, C/I1 on the overlap and D/I1 on the reading).** The e2 oeee ×4 negative direction ($-1.21\times10^{-4}$) overlaps an *envelope-shift-at-fixed-lattice* direction with squared overlap 0.62. A random control with the same support gives $2\times10^{-5}$.
   - Its weight sits in the droplet's interface shell, and the droplet is centred on a crystal density maximum.
   - This is the signature of an envelope–lattice registry mode (Peierls–Nabarro type): the seed's centring sits at a registry maximum.
   - If that reading holds, the "second negative direction" says nothing against an index-1 saddle a small envelope shift away. Re-centring the seed is the cheapest test that could rescue or kill the L46-A route.

Three attacks do **not** land, and the quick checks support the record:
- **FP-PS-5.** The star constants were re-derived. D4 wins the one-mode competition against all 4095 sub-shells, H4-120 and F4-48 across the whole wedge.
- **L46-A0.** A record cross-resolution check gives $1.07\times10^{-4}$ relative at DC1b $n=6$.
- **L46-C.** The brief's phrase "local min" is acceptable only per box.

**STATUS.**

| Check | Result | Grade of this statement |
|---|---|---|
| K1: star constants by direct enumeration | $D_4$ $(24,192,3384)$ and fcc12 $(12,48,540)$ reproduce the carried inputs exactly. The tie is at $\lvert\eta\rvert=0.5671599024481397$ | PASS, C/I1 |
| K2: one-mode winner over all 4095 sub-shells of the $D_4$ root shell (36 distinct $(n,T,Q)$ classes), $\lvert\eta\rvert\in[0.50,0.70]$, step $10^{-4}$ | hex6 $(6,12,90)$ below 0.5392; fcc12 on $[0.5392,0.5672)$; **$D_4$ on $[0.5672,0.6914)$**; uniform above. Top $S$: $D_4$ 0.4539 (=64/141), then $(22,144,2538)$ 0.3714 | PASS, C/I1 |
| K3: competitors outside the shell | H4 600-cell star $(120,2400,129240)$, $S=0.3714$, and F4-48 $(48,384,10224)$, $S=0.3005$, are both above $D_4$ in $f$ at every tested $\lvert\eta\rvert\in\{0.55,0.567,0.57,0.60,0.65,0.69\}$ | PASS, C/I1 |
| K4: shell-50 triad degree ($L=5\pi$, 744 vectors) | $\{24:720,\ 56:24\}$. The 56-degree vectors are exactly the type $(0,0,5,5)$, the axis star | **LANDS**, C/I1 |
| K5: shell-72 triad degree ($L=6\pi$, 312 vectors) | $\{20:288,\ 32:24\}$. The 32-degree vectors are exactly $(0,0,6,6)$, the axis star | **LANDS**, C/I1 |
| K6: e2 oeee eigenvector (`work/eig_e2_eeee_oeee.npz`) against the base field (`work/base_e2.npz`), with the record operator `ga10core.py` (sha `51430a05…`) | The Rayleigh quotient of $U$ reproduces $-1.20991409\times10^{-4}$. Overlap with global translation $\partial_1\psi$ is $5\times10^{-11}$. Squared overlap with the envelope-shift direction $(\partial_1 g)\,\psi/g$ ($\perp$ translation) is **0.62** at envelope cutoff $q_0/4$ and 0.56 at $q_0/3$. The lattice-shift remainder is $-0.05$. A random shell control gives $1.9\times10^{-5}$. The squared weight is 72% in $r\in[4,12)$, the interface, and 0.7% in the core | **LANDS as alternative**, C/I1 overlap, D/I1 reading |
| K7: centring of base fields | op, e2, e4 and e9 bases all have their global maximum at the origin: $\psi(0)=1.36,\,2.06,\,3.02,\,4.63$. Every seed is centred on a density maximum. op is index 1 with this centring | Informational, C/I1 |
| K8: resolution of the DC1b $n=6$ critical value (record arithmetic) | 6 ppp: $75.79146580116428$ (A0). 8 ppp: $75.79954830547686$ (run-45 checkpoint, the L46-A e9 base). The relative difference is $1.07\times10^{-4}$, at the same box and the same $L$ | Supports A0, C/I1 (identity of the two objects is from the record) |

---

## 1. Per-result attacks

### 1.1 FP-PS-5 — B/F2/I1 (the wedge lower edge is a root of an irreducible $S_5$ quintic; the upper edge is $\sqrt{141/295}$)

- **Strongest attack.** The algebra is certified. Its *object* rests on three inherited premises:
  - the star constants;
  - that fcc12 is the competitor that sets the lower edge;
  - the one-mode ansatz.

  If some other star beat $D_4$ inside $(0.5672,0.6914)$, then "the wedge lower edge" would be the edge of nothing physical. A Galois group of a tie that never binds is just arithmetic.
- **Does it land? No (C/I1).**
  - K1 re-derives the constants by enumeration rather than taking them from the record.
  - K2 shows $D_4$ is the one-mode minimum on exactly $[0.5672,0.6914)$ among all sub-shells of its own shell.
  - K3 shows the two natural larger stars (H4, F4-48) never win inside the wedge.

  The B wording is already scoped to "the stated star constants", so nothing needs to change.
- **What survives as a premise.** Competitors that are not on the $D_4$ shell and not H4/F4 (for example, general $n\le 60$ spherical codes with triads) remain untested, along with the one-mode ansatz itself. Neither affects the B claim, which is conditional on its stated functional.
- **Kill lane K-L1 (freeze-ready, optional; cheapest remaining threat):**
  - **Hypothesis H:** no one-mode star built from the root/weight shells of $D_4$, $D_4^*$, $F_4$, $B_4$, $A_4$ or $H_4$ (each shell rescaled to $q_0$, every subset closed under negation, enumerated as symmetry orbits) has $f<f_{D_4}$ anywhere in $(0.56716,0.69135)$.
  - **Method:** enumerate the shells; compute $(n,T,Q)$ for each orbit-representative subset with $n\le 48$ (by orbit, not $2^{n/2}$); scan $\lvert\eta\rvert$ at step $10^{-5}$; reuse `/tmp/fp46k/ps5_subsets.py` logic.
  - **Kill condition:** any star with $f<f_{D_4}-10^{-12}$ at some $\lvert\eta\rvert$ in the wedge.
  - **Bands:**
    - HOLDS (no such star; adds C/I1 "competitor-set" support to the wedge reading; no change to the B algebra);
    - CUT (a star wins on a sub-interval; the one-mode wedge is redefined and FP-PS-5's object becomes "the $D_4$/fcc12 tie", not "the wedge edge");
    - NOTDONE (enumeration over the price).
  - **Price:** ≤10 CPU-min, ≤0.5 GB, no lock.

### 1.2 L46-R — ORIENT-SOME, C/F3/I1 (PRIMARY 40/40 at run 14, 35/40 at run 18; axis star 9–10/40)

- **Strongest attack.** "40/40 PRIMARY" is a count from a classifier whose thresholds R1 and R4–R7 were set knowing s38's numbers (corr 108). The PRIMARY count is therefore partly self-fulfilling for s38.
  - The blind criteria R2/R3 alone (32 triads, angle ≤0.05) do not define PRIMARY.
  - The classifier's false-positive rate on **near-$D_4$ non-$D_4$ 24-mode sets that sit on two adjacent shells** (s38's exact situation: shells 50/52) has never been measured.
  - C1 tests random rotations of exact $D_4$, which are true positives only. No control tests *strained or near* non-$D_4$ configurations.
  - An alternative explanation for s38 is a box-frustrated state with $D_4$-like triad topology. That is exactly what part (b) NOTDONE leaves open.
- **Does it land? Partly, on wording (D/I1).** The ADJ wording does carry "s38's pass is non-blind except on R2/R3". But the headline tally "40/40" travels without it, for example in the brief that set up this review. The blind statement is "39/40, plus s38 PRIMARY on non-blind thresholds".
- **Kill lane K-R1 (freeze-ready):**
  - **Hypothesis H:** at the frozen R1–R7 thresholds, PRIMARY has false-positive rate ≤5% on near-$D_4$ non-$D_4$ 24-mode fields on shells 50/52 at $L=5\pi$.
  - **Method:**
    - Generate ≥200 synthetic fields at the s38 amplitude scale in three families:
      - $D_4$ with one $\pm$ pair replaced by the nearest off-system shell-50/52 pair;
      - $D_4$ under random affine strain $\lvert\epsilon\rvert\le0.05$ snapped to the lattice;
      - 24-mode sets with 32 triads that are not root systems, if any exist; enumerate them.
    - Also generate ≥50 strained exact $D_4$ fields as true positives.
    - Run the frozen classifier read-only.
  - **Kill condition:** FPR >5% in any family, or s38's R1/R4–R7 margins fall inside the false-positive cloud. Either one demotes s38 to "PRIMARY-UNDECIDED", and the run-14 PRIMARY count becomes 39/40 + 1 undecided.
  - **Bands:** HOLDS (FPR ≤5% and s38 outside the cloud: s38 PRIMARY becomes blind-supported, C/I1); DEMOTE (as above); NOTDONE.
  - **Price:** ≤10 CPU-min, ≤1 GB, light.

### 1.3 L46-O — AXIS-PREFERRED, C/F3/I1 (11/42 against the prior 1/97, Wilson $[0.153,0.411]$)

- **Strongest attack: the box lattice predicts axis preference without any "dynamics" in the physical sense** (K4/K5, C/I1).
  - On shell 50 the axis-star vectors have 56 triad channels, and every other one of the 744 vectors has 24. On shell 72 it is 32 against 20.
  - In the nonlinear growth stage, a mode's growth is fed through resonant triads. Modes with 2.3× more channels capture amplitude preferentially.
  - That is a finite-box, lattice-commensurability mechanism. The axis star is also the highest-$F$ member at $N=32$ (record), so the preference is not energetic. Together these point at combinatorial capture, not physics that survives $L\to\infty$.
  - **Second attack (desk, D/I1):** the null hypothesis decides the headline.
    - Against 1/97 per orientation, the axis share is huge.
    - Against a class-uniform null (1/5 per class), $11/42=0.262$ sits **inside** its own Wilson interval: no axis excess. The full class distribution $[11,4,4,16,7]$ against class-uniform gives $\chi^2=12.5$ on 4 df, $p\approx0.014$, so it is still non-uniform, but driven by the 24-class (16) as much as by the axis class.
    - The per-orientation rates are 11, 0.33, 0.33, 0.67 and 0.15. They fall with class size, which is a stabiliser-order or triad-channel pattern rather than an axis-specific one.
- **Does it land? Yes, on the wording.** "Dynamically over-represented" implies a mechanism that is not separated from a lattice-triad effect. The count itself and K2's rejection of the counting prior stand.
- **PROPOSED correction 161** (wording, no band change). In the L46-O allowed wording:
  - replace "the axis star is dynamically over-represented" with "the axis star is over-represented in these box dynamics relative to the counting prior";
  - add to "What it does NOT show": "a dynamical (physical) preference as opposed to box-lattice combinatorics: on the $L=5\pi$ shell 50 the axis-star vectors alone have 56 resonant triad channels (others 24), and on the $L=6\pi$ shell 72 they have 32 (others 20) (FP_KILLER K4/K5, C/I1)".
- **Kill lane K-O1 (freeze-ready; zero new dynamics):**
  - **Hypothesis H_tri:** per-orientation end frequency is monotone in the orientation's triad-channel load $\Lambda=\sum_{v\in S}\deg(v)$ on the box shell.
  - **Method:**
    1. Enumerate the 97 orientations at $5\pi$ (the record enumerator, read-only) and compute $\Lambda$ for each.
    2. Fit $p_S\propto\Lambda_S^{\kappa}$ by maximum likelihood to the primary population $[11,4,4,16,7]$.
    3. Run the same fit on the run-18 $6\pi$ population (n=35, axis 10) as an out-of-sample prediction, freezing $\kappa$ from step 2.
    4. Split the secondary record population by grid ($N=32$ against $N=48$, run 15 t04–t72) and compare axis shares with Fisher's exact test.
  - **Kill condition:** H_tri is killed if the $6\pi$ prediction with frozen $\kappa$ misses the observed axis count outside its 95% predictive interval, **or** if classes with equal $\Lambda$ differ in frequency at $p<0.01$. The grid-anisotropy alternative is killed if the axis shares at $N=32$ and $N=48$ are consistent (Fisher $p>0.2$). It survives if they differ at $p<0.05$.
  - **Bands:**
    - LATTICE-TRIAD (H_tri survives and grid is consistent; wording becomes "box-lattice capture");
    - GRID (grid split significant);
    - NEITHER (both killed; a dynamical reading stays open);
    - NOTDONE.
  - **Price:** ≤5 CPU-min, ≤0.5 GB, light. It uses record fields and JSONs only.

### 1.4 L46-C — STABLE, C/F3/I1 (the brief says "t01 local min at P2"; lowest non-symmetry level 0.44699 = TA ×3 at $q^*=0.4e_i$)

- **Strongest attack (on the brief's phrasing, D/I1).** "Local minimum at P2", unqualified, means a local minimum of the infinite-volume functional. The record supports something narrower:
  - The record shows (i) positivity on two sampled $\mathbf q$-meshes plus 30 random points, and (ii) positive-definite long-wave stiffness at $\lvert\mathbf q\rvert\le0.1$. Between the long-wave series ($\lvert\mathbf q\rvert\le0.1$) and the first mesh point ($0.2$) there is an unsampled band. The lowest branch there is acoustic and rises smoothly in the data ($0.0946$ at 0.1, $0.246$ at 0.2), so a dip is implausible, but it is untested.
  - In infinite dimensions, Bloch positivity gives linear stability, not a nonlinear local minimum. The defensible statement is per box: in the $L=5\pi$ box the Hessian is positive modulo the 4 translations (lowest non-symmetry level 0.44699 > 0). That makes t01 a strict local minimum *of the box functional* modulo translations.
  - ARPACK lowest-6 with exact degeneracies is exactly the setting where the record undercounted 0.44699 (×4 instead of ×24, corr 120). That failure mode miscounts copies, not signs, and VC's dense spectra cover the decision-bearing points.
- **Does it land? Only against the brief's phrasing.** The ADJ allowed wording ("linearly Bloch–Floquet stable on two … meshes") is correctly scoped.
- **PROPOSED correction 162** (wording guard). Wherever the run report, the FP review or the run-47 agenda summarises L46-C, use either "linearly Bloch–Floquet stable on the sampled meshes (C/F3/I1)" or "a strict local minimum of the $L=5\pi$ box functional modulo translations". Never use an unqualified "local minimum at P2".
- **Kill lane K-C1 (freeze-ready):**
  - **Hypothesis H:** $\lambda_{min}(\mathbf q)>\tau$ on the unsampled band $0.1<\lvert\mathbf q\rvert<0.2$ along $e_1$, $(e_1+e_2)/\sqrt2$ and $(1,1,1,0)/\sqrt3$, and at the 147 mesh-A cell midpoints nearest the five lowest representatives.
  - **Method:** dense LAPACK at about 60 points (dim ≤3645), at lattice (a) only, using VC's route.
  - **Kill condition:** any $\lambda_{min}<-\tau$, which means STABLE is killed between mesh points. As a soft flag, a non-monotone acoustic branch on the band (any local minimum below the 0.1 value) means mesh completeness needs re-proving.
  - **Bands:** HOLDS (discharges the mesh-gap premise on the sampled lines, C/I1); KILL; FLAG; NOTDONE.
  - **Price:** about 15 CPU-min, ≤1.5 GB, under the medium lock.
  - **Discretion:** record-only output. No long-wave ratio is reported, so nothing touches the embargoed value.

### 1.5 L46-A0 — DC1b BOUND per box, C/F3/I1, with CPU-overrun disclosure; DC1 point NOTDONE

- **Strongest attack.**
  - (i) The bound $\Delta F_{MP}(L)\le\Delta F_P(L)$ uses an index-≥2 critical point as the pass, so it is valid but possibly loose by an unknown amount. Nothing in the lane estimates the gap.
  - (ii) The endpoint is the *box-filling* crystal at fixed mean density. In a finite periodic box with a conserved order parameter, the uniform-to-box-crystal mountain pass is not the nucleation process. It can be dominated by a box-spanning, slab-like path. The ADJ already forbids any $\Phi$ reading, so this does not land against the grade. It does mean the per-box bound cannot later be "upgraded" into barrier evidence by extrapolation, because the object is wrong for that.
  - (iii) Resolution: 6 ppp is coarse at $9\varepsilon_r$, where harmonics are larger.
- **Does it land?** (i) and (ii): no, the wording already disowns any barrier meaning. (iii): no. K8 gives a same-box 6→8 ppp change of $1.07\times10^{-4}$ relative in $\Delta F_P$ at $n=6$ (C/I1, assuming the run-45 checkpoint is the same critical point at higher resolution, as the record states).
- **PROPOSED correction 163** (record support, no grade change): attach K8 as a resolution note to the DC1b $n=6$ row: "the critical value changes by $1.07\times10^{-4}$ relative between 6 and 8 ppp at $n=6$; resolution sensitivity at $n=7,8$ untested".
- **Kill lane K-A0** (only if the bound is ever to be used quantitatively; otherwise park):
  - **Hypothesis H:** the per-box bound is within 10% of the box mountain-pass level.
  - **Method:** a climbing-image string (≥16 images) between UNIFORM and the CRYSTAL-D4 endpoint at DC1b $n=6$, 6 ppp, in the even subspace. Compare $E_{max}$ with $\Delta F_P$ in the same box.
  - **Kill condition:** $E_{max}<0.9\,\Delta F_P$ (the bound is loose by more than 10%).
  - **Bands:** TIGHT / LOOSE / STRING_FAILED (= NOTDONE).
  - **Price:** about 0.5–1 CPU-h estimated, ≤2 GB, heavy lock.
  - **Caveat:** the string failed at every e9 search in run 46. Freeze an over-cap clause (lesson L-5).

### 1.6 L46-A — G-NOTDONE; descriptive index data C/F3/I1 (e2 oeee ×4 at $-1.20991\times10^{-4}$, $1.2\tau$; e4 oeee ×4 at $-0.01253$)

- **Strongest attack: the extra oeee ×4 negative may be an artefact of where the seed is centred, not a property of the barrier.**
  - A droplet with a crystalline interior has two "translations": the exact global one, and a shift of the envelope relative to the lattice. The second costs only the envelope–lattice registry energy, a Peierls–Nabarro-type periodic potential that is small when the droplet spans many carrier periods and larger when it does not.
  - A Z$_2^4$-symmetric seed is forced onto a symmetric registry point. If that point is a registry **maximum**, the critical point picks up one extra negative direction per axis: oeee ×4, odd in exactly one axis, exactly as observed.
  - Evidence (K6, C/I1):
    - the e2 eigenvector is orthogonal to global translation ($5\times10^{-11}$);
    - it carries 0.56–0.62 of its squared norm on the envelope-shift direction, against $2\times10^{-5}$ for a random control on the same support;
    - its weight sits in the interface shell, not the core.
  - The e4 mode is deeper (61.6τ) on a smaller nucleus. That fits the registry picture, since pinning grows as the envelope sharpens relative to the lattice period. It also echoes run 45's observation that index 1 held only above about 3 carrier periods per radius (PS-FP45-1).
  - The op saddle is index 1 with the same on-maximum centring (K7). So the registry reading needs the registry-potential sign to differ between op and e2/e4. That is possible because PN potentials alternate with size, but it is a real strain on the hypothesis and is why this stays D/I1.
- **Does it land?** As an alternative explanation, yes: D/I1 on the reading, C/I1 on the overlap numbers. It changes no band; G-NOTDONE stands under the frozen rule. It does change what NOTDONE means. "e2 is not a saddle" is not evidence that no index-1 saddle exists at e2, and the next lane should not just repeat radial seeding.
- **PROPOSED correction 164** (record note, no band or grade change). Add to R7's "What it does NOT show": "that the oeee ×4 direction is a second physical unstable direction of the nucleation path; it overlaps an envelope-shift-at-fixed-lattice direction (squared overlap 0.62; random control $2\times10^{-5}$; FP_KILLER K6, C/I1) and may be an envelope–lattice registry mode fixed by the on-site Z$_2^4$ centring of the seed".
- **Kill lane K-A1 (freeze-ready; leads the run-47 L46-A follow-up):**
  - **Hypothesis H_PN:** at e2 ($r=-31/30$, $m=-0.39262962868485546$, $n=10$, 6 ppp), a Z$_2^4$-symmetric critical point with the envelope centred on a *different* symmetric registry point has its oeee lowest eigenvalue $>+\tau$. Its total certificate is then index 1 (5 subsectors, complete and converged).
  - **Method:**
    1. Build seeds $g(x)\,C(x+s)$ with $C$ the bulk crystal of the e2 plus-endpoint and $s$ running over the half-period shifts $(\pi/2)\epsilon$, $\epsilon\in\{0,1\}^4$, reduced modulo the crystal's period lattice $\pi D_4^*$ and $B_4$. Each such shift keeps a cosine series, so the seed stays in the eeee sector.
    2. Run the EXP-4605 eeee search with both methods (i)/(ii).
    3. Run the full 5-subsector certificate, saving eigenvectors.
    4. Report the K6 overlap for the new oeee lowest mode.
    5. Freeze an over-cap clause. Count interrupted CPU (L-5/L-6).
  - **Kill condition:** H_PN is **killed** if at every inequivalent centring the oeee lowest is $<-\tau$, or the search returns the original point (shift undone), or the new point has a higher total index.
  - **Bands:**
    - PN-RESCUE: some centring gives index 1, complete and converged. That is a candidate saddle only. Certification still needs ≥2 boxes including the largest, per R40-F-1100, so the next step is a box ladder, not a law.
    - PN-PARTIAL: oeee turns positive, but another sector goes negative.
    - PN-KILLED.
    - NOTDONE.
  - **Price:** estimated at 1.5–3 CPU-h per centring (an estimate scaled from run-46 e2 steps, not a measurement; the first chunk must be measured), ≤3.5 GB under `ulimit -v 4194304`, heavy lock, about 20 MB of eigenvectors per centring.
  - **Cheaper pre-step (≤10 CPU-min, light):** evaluate the registry energy profile directly. Translate the envelope $g$ against a fixed $C$ by $s\in[0,\pi/2]e_1$ in 8 steps, take the energy of $g(\cdot-s)C$ without relaxing, and check that $s=0$ is a local maximum of that profile. If it is a minimum, H_PN loses its mechanism and K-A1 drops in priority.

---

## 2. Inherited premises the record carries without naming them (D/I1)

| # | Premise | Where it bites | Cheapest discharge |
|---|---|---|---|
| P-1 | All L46-A seeds are centred on a crystal density maximum (K7) | L46-A, every index certificate | K-A1 pre-step |
| P-2 | The orientation prior's natural null is uniform per orientation | L46-O wording | K-O1 |
| P-3 | Shell-50/52 near-$D_4$ configurations are rare enough that R1–R7 cannot be fooled | L46-R s38 | K-R1 |
| P-4 | The competitor set for the one-mode wedge is the $D_4$ sub-shells | FP-PS-5's interpretation (not its algebra) | Discharged for sub-shells, H4 and F4-48 (K2/K3); K-L1 for the rest |

## 3. Proposed corrections (grader to rule; none changes a band or grade)

| # | Lane | Proposal | Basis |
|---|---|---|---|
| 161 | L46-O | Replace "dynamically over-represented" with "over-represented in these box dynamics relative to the counting prior". Add the triad-channel confound to "What it does NOT show" | K4/K5, C/I1 |
| 162 | L46-C | Wording guard: no unqualified "local minimum at P2". Use "linearly Bloch–Floquet stable on the sampled meshes" or "strict local minimum of the $L=5\pi$ box functional modulo translations" | §1.4, D/I1 |
| 163 | L46-A0 | Resolution note at DC1b $n=6$: $1.07\times10^{-4}$ relative, 6→8 ppp, same box | K8, C/I1 |
| 164 | L46-A | Add the envelope–lattice registry alternative for the oeee ×4 direction to R7 "What it does NOT show" | K6/K7, C/I1 overlap, D/I1 reading |

## 4. Kill lanes, priority order

1. **K-A1** (and its ≤10 CPU-min pre-step first): could turn L46-A's NOTDONE into a candidate saddle, or kill the registry reading.
2. **K-O1**: ≤5 CPU-min, decides between lattice-triad, grid and dynamical readings of the axis preference.
3. **K-R1**: ≤10 CPU-min, makes s38's PRIMARY label blind or demotes it.
4. **K-C1**: about 15 CPU-min, discharges the mesh-gap premise.
5. **K-L1**: ≤10 CPU-min, closes the competitor-set premise.
6. **K-A0**: parked unless the A0 bound is ever needed quantitatively.

## 5. Artefacts (scratch, not record)

- `/tmp/fp46k/ps5_subsets.py`: K1, K2.
- `/tmp/fp46k/offshell.py`: K3.
- `/tmp/fp46k/shell50.py`, `/tmp/fp46k/deg56.py`, `/tmp/fp46k/deg72.py`: K4, K5. The D4-orientation closure in `shell50.py` was buggy: a 60° pair only generates $A_2$. It returned 0 orientations and is **not** used; only its degree histogram is.
- `/tmp/fp46k/pn_check.py`: K6.
- K7 was an inline read of the base fields.
- Every check exited 0 under the conda interpreter. They are single-tool and single-hand, so **C/I1** at most.

**Boot at end:** `2a964142-b676-48b3-b988-0600dd57c369` (unchanged; checked before writing this file).
