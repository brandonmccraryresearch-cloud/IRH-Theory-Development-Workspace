# FP_PATTERNS — IRH run 46, independent pattern-seeker for the rule-8 first-principles close review

- **Written:** 2026-12-10, 20:29–20:45Z, by one Dragon subagent at depth 2. This is a separate session from the FP reviewer and the FP killer. I did **not** open `coord/FP_REVIEW.md` or `coord/FP_KILLER.md`.
- **Boot:** at start (20:29:21Z) and at end (20:41:37Z, after the file was written) the boot ID was `2a964142-b676-48b3-b988-0600dd57c369`, unchanged both times.
- **Read:**
  - `multi-agent-first-principles/SKILL.md`
  - `run46/ps/PROPOSITIONS.md` (headers and the dispositions recorded in ADJ §P2.3)
  - `run46/adj/ADJUDICATION.md` (passes 1 and 2)
  - `w-r/REPORT_R.md`, `w-c/REPORT_C.md`, `w-a/REPORT_A.md`
  - `v46/va/VA_REPORT.md` (header, §1, §7)
  - `run45/coord/FP_PATTERNS.md` (template)
  - `run45/w-l1b/RESULTS_45b.md` (the op and DC1b sector spectra)
  - `w-r/verdict_L46-O.json` (class signatures and counts)
  - `dimensionless-conversion-2026-12-09/CONTEXT.md`
- **Scope guard:**
  - This file is the only one I wrote, apart from scratch files in `/tmp/fp46p/`. It changes no verdict, grade or recount (90/45/27/14/4), and G-D3 stays OPEN.
  - It compares no extensive $F$ across box sizes: every energy statement is a one-mode density or a same-box ratio.
  - It states no barrier value, rate, $\varepsilon$-law of $\Phi$, or physical noise value. FP46-P3 is about a Hessian eigenvalue, and it says explicitly that it implies nothing about $\Phi(\varepsilon_r)$.
  - It contains no $c_L/c_T$ number.
- **Independence:** every item is **I1** (same model family). Numbers from my own single-tool quick checks are capped at **C/I1**. Readings, mechanisms and predictions are **D/I1**.

## STATUS (quick checks, `/tmp/fp46p/`)

Setup: conda Python 3.11.16, NumPy 2.4.6, SciPy 1.17.1, `OPENBLAS_CORETYPE=Haswell`, threads 1, `ulimit -v 2500000`. Total CPU was about 0.6 CPU-min, peak RSS under 1 GB, and no lock was taken.

| # | Check | Script | Exit | Result |
|---|---|---|---|---|
| Q1 | Critical-point census of the leading-harmonic pinning potential $V(s)=\sum_{k\in 2R(D_4)}\cos(k\cdot s)$ on $T^4=\mathbb R^4/\pi D_4^*$. 4000 Newton starts, classes taken modulo the lattice | `morse.py` | 0 | PASS: 1+12+32+24+3 classes, Euler sum 0 |
| Q2 | Mode set of a run-18 $L=6\pi$ nonD4 end: top 42 modes, Gram matrix, triads, frame tensor, split into eigenplanes | `q42.py` | 0 | PASS: an $A_2\oplus A_2$ product star (FP46-P4) |
| Q3 | The same eigenplane split on all 8 recorded $6\pi$ nonD4 ends (run 18 N32 s01, s02, s06, s23, s38; N48 s02, s13, s36) | `a2chk.py` | 0 | PASS: 8/8 identical structure |
| Q4 | One-mode free energy: $D_4$, fcc12, and $A_2\oplus A_2$ (3 tier amplitudes; field phases or zero phases) over $\eta\in[-0.72,-0.50]$. Exact moments on an $18^4$ torus grid | `a2a2.py` | 0 | PASS: reproduces $D_4$ $(24,192,3384)$ and fcc12 $(12,48,540)$ |
| Q5 | Enumeration of the commensurate $D_4$ orientations on shells 50 ($5\pi$) and 72 ($6\pi$), their $B_4$ stabilisers, 1-star resonant-triad counts, overlap with the axis star, and the $I_6$ invariant | `orient.py`, `orient72.py`, `o50b.py` | 0 | PASS: 97 and 41 systems, matching the record |
| Q6 | Arithmetic: a fit of $\ln\lvert\lambda_{vec}\rvert$ against $Rq_0=3.06/\sqrt{\varepsilon_r}$ at fixed $\eta$ | inline | 0 | PASS (3 points; residuals ≤0.10 in ln) |
| Q7 | Near-shell coincidences for t01's secondary Bloch dip | `bloch.py` | 0 | Ran; inconclusive, so **no proposition** (a closer coincidence at $(0,0.5,0.5,1.25)$ is not soft) |
| — | Literature credits | own knowledge, **not re-checked by search** | n/a | Marked "(credit, unverified here)" |

---

## FP46-P1 — the "1 + 4" structure: radial growth plus the vector-irrep pinning mode of a **site-centred** droplet sitting on the maximum of the $D_4$ pinning potential **[the main item]**

**Why the multiplicity is exactly 4 (symmetry, B-level as logic, D/I1 as an application).**
- Every DC-type critical point (DC1 and e4, e2, DC1b, op) is seeded radially and is $Z_2^4$-even about the envelope centre. It is also $S_4$-symmetric, so its point group is the box's hyperoctahedral group $B_4=Z_2^4\rtimes S_4$, of order 384.
- The parity subsectors have multiplicities **1, 4, 6, 4, 1** (eeee, oeee, ooee, oooe, oooo). These are exactly the $S_4$-orbit sizes of the parity patterns.
- The oeee orbit spans the 4-dimensional **vector** representation of $B_4$, which is irreducible. So one oeee eigenvalue must come ×4. The "4" is the box symmetry acting on the four axes, not a coincidence among four modes.
- Under the crystal's $W(F_4)$ this representation stays irreducible, as the 4-dimensional reflection representation.
- The $W(D_4)$ action on the roots is not what fixes the count. It enters only through the isotropy noted below.

**What the 4-plet is.**
- It is not a sideband and not translation. VA measured an overlap of 0.0126 with $\partial_1Q$, and the grid-split translation mode sits separately at $+2.56\times10^{-5}$.
- It is the **relative shift of the crystal carrier against the droplet envelope**. This is the partner of translation in a localized pattern, and only global translation is an exact Goldstone mode.
- Run-45 FP-PS-7 named this the snaking off-centring mode, and PS-R46-6 identified the oeee ×4 with "DC1's p1 4-plet". Both credited, not new.
- Known result in disguise: pinning of localized patterns to their own carrier lattice, which produces snaking (Pomeau 1986; Burke & Knobloch 2006/07; Lloyd, Sandstede, Avitabile & Champneys 2008; credit, unverified here).

**New: the pinning landscape is the $D_4$ crystal potential itself, and its Morse census predicts the observed index (Q1, C/I1).**
- To leading harmonic, the free energy of a droplet with carrier offset $s$ is $F_{site}+A\,[V(s)-24]$, where $V(s)=\sum_{k}\cos(k\cdot s)$ runs over the 24 star vectors $k=2(\pm e_i\pm e_j)$. $V$ is periodic on $\pi D_4^*$, with cell volume $\pi^4/2$.
- Its critical points modulo the lattice:

| class | $V$ | index of $V$ | count | representatives |
|---|---|---|---|---|
| site (crystal maximum) | 24 | 4 | 1 | $0$ |
| bond / quarter points | 0 | 3 | 12 | $(\pi/2)e_i$ (4) and $(\pi/4)(\pm1,\pm1,\pm1,\pm1)$ (8): one $W(F_4)$ orbit, split 4+8 by $B_4$ |
| — | −3 | 2 | 32 | e.g. $\pi(\tfrac12,\tfrac16,\tfrac56,\tfrac16)$ |
| — | −4 | 1 | 24 | |
| deep holes | −8 | 0 | 3 | $(\pi/2)(e_i+e_j)$, one per axis pairing $\{12\vert34\},\{13\vert24\},\{14\vert23\}$ |

- The alternating sum is $1-12+32-24+3=0=\chi(T^4)$, so the census is complete.
- The $D_4$ roots form a 2-design, so $\nabla^2V(0)=-\sum kk^T=-48\,I$ is isotropic. The site therefore has one 4-fold pinning eigenvalue, which matches ×4.
- With $A>0$ (the observed negative 4-plet fixes the sign), the droplet index is the pinning index plus 1 (the growth direction). This predicts **index 5** at the site. That is exactly the "total neg 5" of e2 (n=10) and e4/DC1 (n=8): eeee 1, plus oeee 1×4.

**Hidden axiom exposed.**
- Every DC-type point in the record is site-centred, because the radial seed puts the envelope centre on a crystal maximum.
- L46-A's escalations started Newton from the base plus a perturbation, so they could only return to the base. VA's correction 133 already found that the feee search "could only return to the base".
- So the record has never searched the other symmetric centrings, and the off-op "index >1" results are results about the site-centred branch only.

**Kill test.** Any of these kills the leading-harmonic pinning reading:
- the e2 or e4 oeee eigenvector does not have the relative-shift signature: projected onto the carrier modes it should look like $\sum_k (k\cdot e_1)\,\sin(k\cdot x)\times$envelope, with overlap ≥0.8 after removing $\partial_1Q$;
- the hole-centred droplet of FP46-P2 is not index 1;
- the bond-centred droplet is not index 4.

The eigenvector check is cheap: it uses saved `eig_*` npz files and needs no new solves.

**Target:** G-D3 (L46-A law question); correction 97 context. **Impact: H.**

**Bands:**
- PIN-CONFIRMED: eigenvector signature passes, and P2 returns HOLE-1.
- PIN-PARTIAL: signature passes, but P2 returns HOLE-OTHER.
- KILLED: signature fails.
- NOTDONE.

## FP46-P2 — the index-1 candidate off op is the **hole-centred** droplet, and it lies in the $Z_2^4$-even (eeee) sector, so the existing eeee machinery can find it with no parity breaking and no HiSD

**Reading (D/I1).**
- The 3 deep-hole offsets $s=(\pi/2)(e_i+e_j)$ and the 4 bond offsets $(\pi/2)e_i$ are 2-torsion modulo $\pi D_4^*$. Each axis reflection maps $s$ to an equivalent offset, so these droplets are **eeee-symmetric** about the envelope centre. The 8 quarter points are not.
- The hole-centred droplet is the minimum of $V$. In the pinning model it has pinning index 0, so its total index is 1.
  - Its symmetry is $B_4$ reduced to the stabiliser of one axis pairing, order 128.
  - With $A>0$ it lies below the site-centred DC in the same box by $32A=\tfrac23\,\lvert\lambda_{vec}\rvert\,\lVert\partial_s\psi\rVert^2$, to leading harmonic.
  - The size of that drop is not estimated here: no barrier number.
- This sharpens run-45 FP-PS-7, which proposed an index-2→1 HiSD descent along the 4-plet. The descent target turns out to be reachable directly in eeee.
- The seed is a radial envelope times a carrier with sign pattern $\sigma_i\sigma_j$ on the pair terms $\cos(2x_i\pm2x_j)$, using $\sigma=(-,-,+,+)$ for the hole and $\sigma=(-,+,+,+)$ for the bond. This equals the axis-star carrier shifted by $s$.

**Kill test.** Run the L46-A eeee search, methods (i) and (ii), from the hole seed at e4, n=8, 6 ppp. That is the same box and resolution as the DC1/e4 certificate, so same-box comparison is legitimate. Then run the full 5-subsector certificate.

Killed if any of these holds:
- Newton converges back to the site-centred DC (field distance modulo symmetries below $10^{-8}$);
- the converged hole point has index ≠1;
- the converged hole point has $\Delta F_{hole}\ge\Delta F_{site}$ in the same box.

**Freeze-ready lane L47-HOLE.**
- **Hypothesis:** at e4 (and then e2), an eeee critical point with hole-centred carrier exists with total index 1 across all five subsectors, guard UNIFORM / axis-star $D_4$, and same-box $\Delta F$ below the site point.
- **Control:** a bond-seeded run predicts index 4 (eeee 1, plus 3 from the $B_3$ vector 3-plet, minus 0). If it shows the predicted 1+3 pattern, the census is validated independently.
- **Planted:** a seed with $\sigma$ applied to only half of the axis-1 pair terms. It is not 2-torsion, so it must leave eeee-consistency or flow to a listed class.
- **Bands:**
  - HOLE-1: index 1, guard passes, $\Delta F_{hole}<\Delta F_{site}$.
  - HOLE-OTHER: converges off-site, but the index or energy condition fails.
  - RETURNS: converges to the site point (P1 and P2 killed for this box).
  - NOTDONE: cap, restart or unconverged.
- **Price:** about the e4 eeee search plus certificate in REPORT_A, so ≤1.5 CPU-h and ≤0.6 GB, with a first chunk measured at n=6. The frozen EXP must carry an over-cap clause (lesson L-5).
- **Grade cap:** C/F3/I1. It gives no $\Phi$ and no $\varepsilon$-law. A certified HOLE-1 saddle at two off-op points is the **prerequisite** the run-47 L46-A law question lacks.

**Target:** G-D3 / L46-A successor. **Impact: H.**

## FP46-P3 — the pinning eigenvalue is beyond all orders: $\ln\lvert\lambda_{vec}\rvert$ is linear in $Rq_0\propto\varepsilon_r^{-1/2}$ at fixed $\eta$, so the e2 G-trigger was a predictable crossing of the $\tau$ cut

**Observation (Q6, C/I1 arithmetic on record eigenvalues).**
- At fixed $\eta=-0.621$, I use $Rq_0=3.06/\sqrt{\varepsilon_r}$ (the record's $R_{eq}q_0\sqrt{\varepsilon_r}=3.06$):

| point | $\varepsilon/\varepsilon_{op}$ | $Rq_0$ | carrier periods | $\lambda_{vec}$ | source |
|---|---|---|---|---|---|
| e2 | 2 | 20.94 | 3.33 | $-1.2099\times10^{-4}$ | VA, certified |
| e4 / DC1 n=8 | 4 | 14.81 | 2.36 | $-1.2531\times10^{-2}$ | VA, converged |
| DC1 n=10 | 4 | 14.81 | 2.36 | $-1.2677\times10^{-2}$ | run-45 RESULTS_45b |
| DC1b | 9 | 9.87 | 1.57 | $-0.3959$ (lowest p1) | run-45 RESULTS_45b |

- A one-line fit gives slope $-0.732$ per unit $Rq_0$, with residuals $-0.046$, $+0.103$, $-0.057$ in $\ln$.
- **e2 predicted from e4 and e9 alone: $1.72\times10^{-4}$, against $1.21\times10^{-4}$ observed.**
- **Op predicted: about $2.2\times10^{-7}$.** That is below op's $\tau=6.3\times10^{-5}$ and of the same order as op's recorded p1 translation pair $\pm4.7\times10^{-7}$. It is consistent with the record's "op index 1 in every sector".
- The e4 value is box-insensitive: n=8 and n=10 differ by 1.2%. So it is not a finite-box artefact.
- The e2 value is 4.7× the grid-split translation scale ($2.56\times10^{-5}$) and lies on the trend. So it is probably not a grid artefact either.

**Reading (D; known result in disguise).**
- The pinning of a localized pattern is exponentially small in its size in carrier periods, $\propto\exp(-C/\sqrt{\varepsilon})$. It is invisible to any power series in $\varepsilon$ (Pomeau 1986; Kozyreff & Chapman 2006; Chapman & Kozyreff 2009; credit, unverified here).
- Consequences:
  - (i) The frozen index rule $\tau=10^{-3}\lvert\lambda_0\rvert$ is a resolution cut through an exponentially varying mode. Off-op index counts are therefore set by where $\lvert\lambda_{vec}\rvert$ crosses $\tau$. At e2 the ratio was 1.196: e2 sat on the crossing, which is why G fired there "with margin 1.2".
  - (ii) The one-parameter $\eta$ reduction is untouched at all polynomial orders. The pinning sector is the place where $\varepsilon_r$ enters non-perturbatively.
- **This says nothing about $\Phi(\varepsilon_r)$.** Correction 97 stands.
- Caveats:
  - Identifying DC1b's p1 mode as the pinning mode is uncertain, because at 1.57 periods it is not droplet-like and has two p1 negatives.
  - The fit uses 3 points from two runs at different resolutions (6 and 8 ppp).
  - Snaking may flip the sign at other sizes.

**Kill tests.** Any of these kills the beyond-all-orders reading:
- a fourth fixed-$\eta$ point (for example $3\varepsilon_{op}$ or $1.5\varepsilon_{op}$) whose $\lvert\lambda_{vec}\rvert$ deviates from the fit by more than ×3;
- e2 recomputed at 8 ppp moves $\lvert\lambda_{vec}\rvert$ by more than ×2 (grid artefact);
- the oeee eigenvector fails P1's relative-shift signature.

**Lane (fold into L47-HOLE as a descriptive row).**
- oeee lowest at one new fixed-$\eta$ point, plus e2 at 8 ppp.
- **Bands:**
  - BAO (both within the bars).
  - GRID (8 ppp changes the value by more than ×2).
  - OFF-TREND (new point off by more than ×3).
  - NOTDONE.
- **Price:** ≤1 CPU-h, ≤0.5 GB.
- **Grade:** C/I1 for the eigenvalues, D for the mechanism.

**Target:** the τ rule in EXP design and correction-97 context. **Impact: M.**

## FP46-P4 — the $L=6\pi$ "nonD4" competitor is an $A_2\oplus A_2$ product crystal with a resonance-fixed scale ratio. In the one-mode functional it is the **runner-up through most of the $D_4$ wedge**, ahead of fcc12, but never below $D_4$

**Observation (Q2, Q3, C/I1).** All 8 recorded $6\pi$ nonD4 ends have the same 42-mode set:
- $f_{42}=0.99992$ and $P_{43}/P_{42}=1.5\times10^{-3}$.
- Every coordinate is even, so it is the $3\pi$ shell-18 structure replicated. That predicts run 13's lost "$3\pi$ 42-mode competitor" is this same object; untestable, because the fields are lost.
- In the eigenplanes of the frame tensor (eigenvalues $6/7, 6/7, 8/7, 8/7$ in units of $\lvert k\rvert^2\cdot42/4$), with $q=q_0$:
  - **6 "pure" vectors** $(h,0)$, where $h$ runs over a hexagon of radius $q$;
  - **36 "mixed" vectors** $(a,b)$, where $a$ runs over a hexagon of radius $q/\sqrt3$ rotated by 30° and $b$ over a hexagon of radius $q\sqrt{2/3}$.
- Its triads: 62 in total, with $(a_1,b)+(a_2,-b)+(-(a_1+a_2),0)$ and hex×hex triads.
- The power tiers $6:12:24$ (relative power $1:0.435:0.177$) are the pure set plus a split of the mixed set.

**Not a box accident.**
- The ratio $\lvert a\rvert^2:\lvert b\rvert^2=1:2$ is forced by triad resonance: a pure vector is the sum of two adjacent mixed $a$'s, which needs $\lvert h\rvert=\sqrt3\lvert a\rvert$.
- So the star exists in $\mathbb R^4$. The $3\pi$ and $6\pi$ boxes merely hold it.

**One-mode comparison (Q4, C/I1; 3 tier amplitudes, phases from field s01).** Densities $f$ in $\varepsilon_r^2$ units, same functional as the wedge:

| $\eta$ | $D_4$ | fcc12 | $A_2\oplus A_2$ |
|---|---|---|---|
| −0.5672 (lower edge) | −0.028501 | −0.028497 | −0.027452 |
| −0.5683 (P2) | −0.028265 | −0.028150 | −0.027175 |
| −0.60 | −0.021220 | −0.018079 | −0.019083 |
| −0.62 | −0.016577 | −0.011790 | −0.013918 |
| −0.66 | −0.007114 | −0.000247 | −0.003872 |

- Away from the wedge, at $\eta=-0.50$ and $-0.54$, the $A_2\oplus A_2$ minimiser collapses to its pure tier, which is hex6. This reproduces the hex6/fcc12 ordering, a check on the code.
- $A_2\oplus A_2$ overtakes fcc12 between $\lvert\eta\rvert=0.58$ and $0.60$ and stays the runner-up up to its own onset, between 0.66 and 0.69.
- At P2 the one-mode $D_4$ advantage over $A_2\oplus A_2$ is **3.86%** of $\lvert f_{D_4}\rvert$. Run 46 recorded a same-box full-field ratio of **0.035** for these ends at $N=32$. That is close agreement between a one-mode and a full-field dimensionless number; it is suggestive, not a test.
- Zero phases do worse, so the field's phases matter. With optimised phases, $A_2\oplus A_2$ could go lower than shown.

**Hidden axiom.**
- The wedge and the record's competitor list are $\{D_4,\text{fcc12},\text{hex6}\}$. The structure the dynamics actually produces when $D_4$ fails at $6\pi$ is not on that list.
- The lower edge (the $S_5$ quintic, B/F2/I1) is **not** preempted on this ansatz: $A_2\oplus A_2$ is above both at $\eta_{lo}$.
- It is not new that a 42-mode competitor exists: run 13 and run 18 recorded it. The identification and the wedge comparison are new to the record, as far as the files I read show.

**Kill test.** A frozen one-mode computation by two tools, with phases optimised under the triad phase-locking conditions and all tier amplitudes free.
- The wedge-relevance claim dies if $A_2\oplus A_2$ falls below fcc12 nowhere in $[0.5672, 0.6914]$.
- A favourable kill, which would be **big**, is the case where it falls below $D_4$ anywhere in that interval: the wedge edges then move.

**Freeze-ready lane L47-A2A2.**
- **Bands:**
  - RUNNER-UP: below fcc12 on a sub-interval, never below $D_4$. This is predicted.
  - PREEMPTS: below $D_4$ somewhere, so the wedge is redefined.
  - IRRELEVANT: never below fcc12.
  - NOTDONE.
- Add an orientation-free $A_2\oplus A_2$ test (eigenplane split as in Q3) to the run-46 PRIMARY classifier, so ends are labelled positively rather than as "nonD4".
- **Price:** ≤0.2 CPU-h.
- **Grade:** C/I1 at one tool, B possible at two tools for the one-mode statement.

**Parked, Brandon's call:** the $A_2\oplus A_2$ crystal has a 2+2 anisotropic frame. Any use of it as a substrate idea for G-C8 reading (C) is a substrate question, and is not pursued here.

**Target:** G-D3 competitor set; v95 wedge paragraph (manuscript edit on Brandon's word only). **Impact: H** for the record, **M** for G-D3.

## FP46-P5 — orientation frequency rises steeply and monotonically with the orientation's resonant-triad connectivity to the rest of the shell, which is a candidate mechanism for AXIS-PREFERRED

**Observation (Q5, C/I1 counts; the frequencies are record I1).**
- Enumeration reproduces 97 ($5\pi$) and 41 ($6\pi$) systems. The $B_4$ stabiliser orders are 384, 32, 16 and 8, so each class size is $384/\lvert\mathrm{Stab}\rvert$ (orbit–stabiliser).
- **The axis star is the unique $B_4$-invariant orientation in both boxes.**
- Below, $T_1$ is the number of (star vector, off-star shell vector) pairs that close a triad on the shell:

| box | class (record signature) | $T_1$ | shares with axis star | per-orientation frequency (primary $5\pi$, n=42; saved $6\pi$, n=35) |
|---|---|---|---|---|
| $5\pi$ | axis 5500 | 1152 | 24 | 11/1 |
| | 12b (7100+5500+5430) and 24 (6321+5500+4433) | 512 | 4 | 20/36 = 0.556 |
| | 12a (7100+4433) and 48 (6321+5430) | 384 | 0 | 11/60 = 0.183 |
| $6\pi$ | axis 6600 | 576 | 24 | 10/1 |
| | 16 (8220+6600+6442) | 360 | 6 | 17/16 = 1.06 |
| | 24 (8220+6442) | 288 | 0 | 8/24 = 0.33 |

- The ordering is monotone in both boxes.
- The log–log slopes are 3.7–3.9 ($5\pi$) and 4.8–5.2 ($6\pi$).
- The secondary $5\pi$ record ($n=77$, overlapping the primary) gives the same ordering, and so does the run-19 $6\pi$ N48 record ($n=29$, NOTDONE as a population).
- The degree-6 anisotropy invariant $I_6$ is identical for the 512 and 384 groups (922800), so simple degree-6 grid anisotropy does not explain the split.
- **Confound:** $T_1$ and the overlap with the axis star rank the classes identically in both boxes.

**Reading (D).**
- Every shell mode grows at the same linear rate, so orientation is chosen in the nonlinear stage.
- An orientation with more resonant triads into the rest of the shell collects power from more noise modes, and so has a larger basin.
- An alternative reading is a cascade through partial axis-star capture, through shared vectors.
- This is the first mechanism candidate with numbers attached for L46-O's AXIS-PREFERRED; ADJ R3 listed the mechanism as untested.

**Kill test.** Pick a box where $T_1$ and axis-overlap rank the classes **differently**, found by enumeration, which costs seconds. Freeze the predicted class ranking, then run a small blind P2 population.
- The triad reading is killed if the ranking follows overlap, not $T_1$.
- Both readings are killed if neither ranking holds.
- A cheaper diagnostic: classify early-time snapshots, if any are saved, to see whether ends pass through the axis star.

**Lane L47-ORI (enumeration plus a small population).**
- **Bands:**
  - TRIAD (rank follows $T_1$).
  - OVERLAP (rank follows overlap).
  - NEITHER.
  - NOTDONE (n < 30).
- **Price:** the population is the cost, ≤2 CPU-h at $N=32$.
- **Grade:** C/E/F3/I1.

**Target:** G-D3 (the orientation half of the selection mechanism). **Impact: M.**

## FP46-P6 — "every flow from DC1/DC1b ends at uniform or the axis-star $D_4$" is forced by symmetry, so A0's endpoint identity carries no selection information

**Argument (B-level as logic; D/I1 as applied).**
- DC1 and DC1b are $B_4$-invariant. $\lambda_0$ is simple in every certificate, so $v_0$ spans a 1-dimensional $B_4$ representation, presumably the trivial one.
- The $H^{-1}$ gradient flow commutes with $B_4$. So the $\pm v_0$ flows stay $B_4$-invariant up to round-off. This is the principle of symmetric criticality (Palais 1979; credit, unverified here).
- By Q5, the only $B_4$-invariant commensurate $D_4$ orientation is the axis star.
- The other recorded phases cannot appear either:
  - fcc12, hex6 and $A_2\oplus A_2$ stars have no $B_4$-invariant orientation, since each singles out axes or planes.
  - The only $B_4$-invariant crystal endpoints on the shell are the axis star or a $B_4$-invariant union of sign orbits.
- So the endpoint class is a symmetry consequence. ADJ correction 128 ("CRYSTAL-D4 = bulk axis star") is right, and in this subspace it is the only possibility.
- This does **not** weaken the A0 per-box bounds. A path in a subspace is a path, and the bounds stand.
- It does mean that "flows end at $D_4$" must never be cited as evidence for $D_4$ selection.

**Kill test.** Either kills the argument:
- $\lambda_0$'s eigenvector is not $B_4$-invariant (a seconds-long check on saved $v_0$);
- a saved endpoint field departs from $B_4$ invariance by more than $10^{-8}$ relative.

**Lane:** a record note plus one check. **Bands:**
- FORCED (both invariant).
- BROKEN (either fails, so the endpoint carries information).
- NOTDONE.

**Price:** ≤1 CPU-min. **Grade:** C/I1 for the check.

**Target:** the interpretation of the A0 guard. **Impact: M** (it prevents an over-reading).

## FP46-P7 — the near-soft ooee 6-plet is a shape (envelope-anisotropy) mode, not pinning

**Observation (record).** The ooee lowest eigenvalues are $+0.01393$ at e2 (0.138 of $\lvert\lambda_0\rvert$) and $+0.02457$ at e4 (0.121 of $\lvert\lambda_0\rvert$). At $9\varepsilon$, DC1b's spectrum goes negative in many classes.

**Reading (D).**
- The leading-harmonic pinning model (P1) has no ooee mode. So the 6-plet, the $S_4$ orbit of axis pairs, is a droplet shape mode.
- The likely candidate is the Newell–Whitehead–Segel "rod" anisotropy of run-45 FP-PS-3, acting pairwise on the planes $(x_i,x_j)$.
- Its softening toward larger $\varepsilon$ fits the shrinking period count. Run-45 FP-PS-6 already gave the $W(F_4)$ multiplet structure at $9\varepsilon$ (3+6=9), credited.

**Kill test.** The lowest ooee eigenvector's carrier-mode content is pinning-like rather than envelope-like, meaning the relative-shift signature of P1 is projected in a pair-plane.

**Price:** saved eigvec only, if stored; otherwise piggy-back on L47-HOLE certificates.

**Bands:** SHAPE, PIN, NOTDONE. **Grade:** D. **Target:** G-D3 descriptive. **Impact: L.**

---

## Answers to the coordinator's direct question: why "1 + 4" at every DC-type point?

1. **The "4" comes from the box symmetry, not from a sideband or $W(D_4)$.**
   - The DC points are $B_4$-invariant.
   - The oeee subsector is the $S_4$-orbit of size 4 and carries the irreducible vector representation.
   - The $D_4$ star's 2-design property makes the pinning curvature at the site isotropic, so the four do not split even under $W(F_4)$.
2. **The 4-plet is the carrier-versus-envelope pinning mode.** Translation is separate, at $+2.56\times10^{-5}$, overlap 0.0126.
3. **The "1+4" is the index of the site-centred branch.**
   - The site is the maximum of the pinning potential $V$ (index 4).
   - The census of $V$ on $T^4$ (1/12/32/24/3, Euler sum 0) puts the index-1 candidates at the 3 deep holes, which are eeee-reachable (FP46-P2).
4. **Its magnitude scales as $\exp(-C/\sqrt{\varepsilon})$ at fixed $\eta$ (FP46-P3).**
   - That is why it is invisible at op, at about $2\times10^{-7}$.
   - It sat right at $\tau$ at e2 and is large at e4 and DC1b.

## Propositions table

| ID | Proposition (short) | Target | Impact | Grade | Cheapest kill | Bands |
|---|---|---|---|---|---|---|
| FP46-P1 | "1+4" = growth + $B_4$-vector pinning 4-plet of a site-centred droplet. Leading-harmonic $V$ census on $T^4$: 1/12/32/24/3, $\chi=0$; predicts index 5 at the site (observed 5) | G-D3 / L46-A successor | H | C/I1 (census, multiplicity logic); D/I1 (reading) | Eigenvector relative-shift signature, overlap <0.8 after removing $\partial_1Q$; or P2 not HOLE-1 | PIN-CONFIRMED / PIN-PARTIAL / KILLED / NOTDONE |
| FP46-P2 | The hole-centred droplet ($s=(\pi/2)(e_i+e_j)$) is eeee-symmetric and is the index-1 candidate. Seed with carrier signs $\sigma=(-,-,+,+)$; bond seed is a control (index 4) | G-D3; prerequisite for the L46-A law question | H | D/I1 | e4 n=8 eeee Newton returns to the site point, or index ≠1, or $\Delta F_{hole}\ge\Delta F_{site}$ (same box) | HOLE-1 / HOLE-OTHER / RETURNS / NOTDONE |
| FP46-P3 | $\ln\lvert\lambda_{vec}\rvert$ linear in $\varepsilon_r^{-1/2}$ at fixed $\eta$ (slope −0.732 per $Rq_0$). e2 predicted $1.7\times10^{-4}$ (obs. $1.21\times10^{-4}$); op about $2\times10^{-7}$; the τ-rule index is a resolution cut. Not a $\Phi$ statement | EXP τ rule; corr-97 context | M | C/I1 (arithmetic); D (mechanism) | A 4th fixed-$\eta$ point off by more than ×3, or e2 at 8 ppp moves by more than ×2 | BAO / GRID / OFF-TREND / NOTDONE |
| FP46-P4 | $6\pi$ nonD4 ends (8/8) are an $A_2\oplus A_2$ product crystal (6+36 vectors, resonance-fixed 1:2 ratio). One-mode runner-up in the wedge for $\lvert\eta\rvert\gtrsim0.59$, above $D_4$ everywhere tested; P2 gap 3.86% vs record 3.5% | G-D3 competitor set; wedge paragraph | H (record) / M (G-D3) | C/I1 | Two-tool optimised-phase one-mode: never below fcc12 (kills relevance); below $D_4$ (favourable, big) | RUNNER-UP / PREEMPTS / IRRELEVANT / NOTDONE |
| FP46-P5 | Per-orientation frequency is monotone in resonant-triad count $T_1$ (equivalently axis overlap): $5\pi$ 1152/512/384 → 11/0.556/0.183; $6\pi$ 576/360/288 → 10/1.06/0.33. Axis star is the unique $B_4$-invariant orientation | G-D3 orientation mechanism (L46-O follow-up) | M | C/I1 (counts); D (mechanism) | Blind population in a box where $T_1$ and overlap rankings differ | TRIAD / OVERLAP / NEITHER / NOTDONE |
| FP46-P6 | Flow endpoints (uniform / axis-star $D_4$) are forced by $B_4$ symmetry plus simple $\lambda_0$, so they carry no selection information; the A0 bounds are unaffected | Interpretation of the A0 guard | M | D/I1 (logic B-level) | $v_0$ or endpoint not $B_4$-invariant (>$10^{-8}$) | FORCED / BROKEN / NOTDONE |
| FP46-P7 | The ooee 6-plet (+0.0139 e2, +0.0246 e4) is a shape/NWS mode, not pinning | G-D3 descriptive | L | D/I1 | Eigenvector carrier content pinning-like | SHAPE / PIN / NOTDONE |

**Suggested run-47 order (cheap first):** P6 check (1 min) → P1 eigenvector signature (saved files) → P4 two-tool one-mode (≤0.2 CPU-h) → L47-HOLE (P2 plus P3 rows, ≤1.5 CPU-h) → L47-ORI.

Recount unchanged: 90/45/27/14/4. G-D3 OPEN. Correction-97 wording unchanged, and remains Brandon's call.
