# PROPOSITIONS — IRH run 47 pattern-seeker
- Written: 2026-12-11, re-dispatch attempt 2 (attempt 1 died on output token cap, nothing saved).
- Read: agent file; dragon_swarm SKILL.md (rule 7/8); LOCAL_COMPUTE_RULES.md; CONTEXT47.md; FREEZE.md; run-46 RUN46_REPORT, FP_REVIEW, FP_KILLER, FP_PATTERNS, PROPOSITIONS + dispositions.
- Grades: every proposition D / hypothesis, I1. Quick-check numbers cap at C/I1 (single tool, same agent).
- Quick checks (ps/checks/, Python 3.12.3, pure Python, threads 1, <3 s each, <0.1 GB, EXIT=0):
  - QC1 qc1_products.py: product-star (n,T,Q) and one-mode f(eta).
  - QC2 qc2_shell32.py: triad-degree census shells 50/72/32 + axis T1.
  - QC2b qc2b_shells.py: triad-degree census shells 18/98/128.
- No extensive F compared across boxes; no physical noise value; no barrier value claimed.

## PS-R47-1 — The G-D3a closure condition assumes the saddle is a droplet (programme-level)
- Statement: G-D3a ("a certified off-op index-1 saddle exists at some centring") is read by every run-47 lane as a radial-envelope droplet (eeee phases or the FP3 rung). If FP2 returns PHASE-NONE and FP3 MONOTONE, the frozen logic calls "the barrier route as posed dead" — but that kills only the droplet family. A delocalised, multi-droplet or interface saddle is searched by no lane.
- Perspective: hidden axiom (closure-condition scope). Kind: hidden axiom. Target: coordinator (lane 0, FORK BRIEF). Impact: H.
- Line of reasoning:
  1. FP2 searches 3 eeee carrier phases; FP3 searches the 1-D slide coordinate [derived from FREEZE.md].
  2. The pinning census (FP46-P1) is a census of droplet centrings only [derived].
  3. Nothing in the record excludes a saddle with no radial envelope [derived: absence, not evidence].
  4. "Route dead" would therefore overstate a double negative [derived].
- If true, it would change: the close statement on PHASE-NONE + MONOTONE; G-D3a would need "droplet-route dead" wording and a named next family.
- Cheapest test: one e4 search from a two-centre seed (two half-droplets, $\pi$ apart); a new index-1 point kills the droplet assumption. Cost ~15 CPU-min.
- Status: CONJECTURE. Grade note: D/I1.

## PS-R47-2 — Pinning index ladder: the phase-0 droplet is index 4, with the oeee 4-plet split 3+1
- Statement: under the leading-harmonic census, FP2's phase-0 (bond, centre value 0) droplet has pinning index 3, hence total index 4; its oeee 4-plet splits under the bond stabiliser into a 3-plet (negative) and a singlet (positive). The phase-$(-8)$ (hole) droplet is index 1. If phase-0 returns index 1, the census is killed, not adjusted.
- Perspective: representation theory (restriction of the $B_4$ vector rep). Kind: pattern. Target: L47-FP2. Impact: M.
- Line of reasoning:
  1. Bond class: $V=0$, index 3, count 12; hole: $V=-8$, index 0, count 3 [imported: FP46-P1].
  2. Total index = pinning index + 1 (growth) [imported: FP46-P1].
  3. Bond stabiliser fixes one axis, so the vector rep restricts as $3\oplus1$ [derived].
  4. The 3-plet stays negative by continuity from the site ($\lambda=-0.0125$ at e4) [assumed].
  5. Caveat: at e2 the hole-site splitting is $32A=\frac23|\lambda_{vec}|\|\partial_s\psi\|^2$, $10^{-4}$-scale times a norm factor — possibly near the energy resolution; the index, not $\Delta F$, decides at e2 [derived from FP46-P2/P3].
- If true, it would change: FP2's certificate reading — a phase-0 index-4 result confirms the census for free; index 1 kills it.
- Cheapest test: free — read FP2's certificates (oeee eigenvalue split + total index).
- Status: CONJECTURE. Grade note: D/I1.

## PS-R47-3 — The $A$-type product family closes: $A_3\oplus A_1$ and $A_2\oplus A_1\oplus A_1$ collapse to fcc12/hex6; only $A_2\oplus A_2$ is triad-coupled
- Statement: the remaining $A$-type product stars contribute no new wedge competitor. Their triad-free tier has optimal amplitude 0 wherever $3\eta^2-1>0$ (all of the wedge except the spinodal sliver $|\eta|<1/\sqrt3$), so they collapse to their triad-bearing factor. $A_2\oplus A_2$ is the unique case whose tiers are triad-coupled, which is why it survives as runner-up.
- Perspective: one-mode variational structure. Kind: pattern. Target: lane 1 (FP46-P4). Impact: M.
- Line of reasoning:
  1. QC1 single-amplitude $f$: $A_3\oplus A_1$ is $-0.0149$ at $|\eta|=0.5672$ vs $D_4$ $-0.0285$; $A_2\oplus A_1\oplus A_1$ is $-0.0019$; $A_1^{\oplus4}$ has $T=0$ [derived, QC1; $D_4$/$A_3$ validate PASS].
  2. No triad contains an $A_1$-tier vector (its component cannot cancel) [derived].
  3. With $3\eta^2-1>0$, the tier's free-energy terms are all $\ge0$ in its amplitude (positive quadratic + positive quartic), so its optimum is 0 [derived].
  4. In $A_2\oplus A_2$, triads mix pure and mixed tiers [imported: FP46-P4], so no tier can be set to 0 [derived].
  5. Note: my single-amplitude $A_2\oplus A_2$ $f$ ($-0.0097$) is an upper bound on the record's 3-amplitude value ($-0.0275$); the gap measures tier freedom, not an error [derived].
- If true, it would change: the competitor set is closed for $A$-type products; lane 1 needs no further product search.
- Cheapest test: QC1 itself (seconds); a 2-amplitude minimisation for $A_3\oplus A_1$ would confirm the collapse directly ($\le10$ CPU-min).
- Status: CHECKED (QC1, python3 qc1_products.py, EXIT=0; collapse argument derived, not run). Grade note: D/I1 (C/I1 for QC1 numbers).

## PS-R47-4 — No discriminating box exists in $3\pi$–$8\pi$ for axis triad-degree; the box route for separating combinatorics from dynamics is closed
- Statement: at every shell where a $D_4$ star exists in $3\pi$–$8\pi$, the axis vectors are the uniquely maximal triad-degree class — shells 18/50/72/98 give axis degrees 32/56/32/56 against 20/24/20/20 for all other vectors — and shells 32/128 are degenerate (24 vectors = the axis star alone). So no box choice separates "axis is combinatorially favoured" from "axis is dynamically favoured" by degree.
- Perspective: combinatorics of shells. Kind: pattern (negative result). Target: cheap checks (K-O1). Impact: M.
- Line of reasoning:
  1. QC2 reproduces killer K4/K5: shell 50 $\{24{:}720,56{:}24\}$, shell 72 $\{20{:}288,32{:}24\}$ [derived, QC2].
  2. QC2b extends: shell 18 $\{20{:}288,32{:}24\}$; shell 98 $\{20{:}1344,56{:}24\}$; shells 32/128 $\{8{:}24\}$ only [derived, QC2b].
  3. The pattern (axis uniquely maximal, rest flat) holds at every non-degenerate shell [derived].
  4. A discriminator must therefore vary within the non-axis classes (as $T_1$ does) or be dynamical [derived].
- If true, it would change: K-O1 must not spend a population on a "discriminating box" — none exists in this range; the $T_1$ split (PS-R47-7) is the surviving combinatorial test.
- Cheapest test: QC2/QC2b themselves (seconds).
- Status: CHECKED (qc2_shell32.py, qc2b_shells.py, EXIT=0). Grade note: D/I1 (C/I1 for the counts).

## PS-R47-5 — The rung's index is 4 near the site end, not 1; FP3's H-RUNG needs the rung near the hole end
- Statement: by exchange of stability at the pitchfork where the rung bifurcates from the site branch, the rung inherits the site's index minus the slide direction: $1$ (growth) $+3$ (surviving pinning negatives) $=4$. FP3's frozen H-RUNG (index-1 rung) therefore requires the rung to sit near the hole end, after further bifurcations flip the other three pinning directions — or the census bookkeeping fails at the rung.
- Perspective: bifurcation theory / snaking. Kind: hidden axiom (in FP3's bands). Target: L47-FP3. Impact: M.
- Line of reasoning:
  1. Site index is $1+4$ [imported: FP46-P1].
  2. The rung bifurcates where one pinning eigenvalue crosses zero [imported: snaking theory, credit].
  3. On the bifurcating branch the slide direction is stable (supercritical pitchfork) but the other three stay negative by continuity [assumed: supercritical; pitchfork sign uncomputed].
  4. Hence index 4 just past the bifurcation [derived].
  5. An index-4 certificate from FP3 is therefore RUNG-CONFIRMED under the census, not RUNG-HIGHER-INDEX [derived].
- If true, it would change: FP3's band assignment — an index-4 result would be misclassified by the frozen bands.
- Cheapest test: FP3's own certificate (index + oeee split); a desk pitchfork-sign computation from the site branch would settle step 3 ($\le10$ CPU-min).
- Status: CONJECTURE. Grade note: D/I1.

## PS-R47-6 — Two-step nucleation via $A_2\oplus A_2$ is the programme's unregistered alternative if the direct droplet route dies (programme-level)
- Statement: the dynamics demonstrably reaches $A_2\oplus A_2$ (8/8 $6\pi$ nonD4 ends), so a two-step route $U\to A_2\oplus A_2\to D_4$ is kinetically live even though one-mode $f$ ranks it above $D_4$. If FP2/FP3 kill the direct $D_4$ droplet, the next G-D3 attack is the $A_2\oplus A_2$ droplet barrier, not a new $D_4$ seed family.
- Perspective: kinetics (Ostwald-step-like). Kind: new question. Target: coordinator (lane 0, FORK BRIEF). Impact: M.
- Line of reasoning:
  1. 8/8 $6\pi$ nonD4 ends are $A_2\oplus A_2$ [imported: FP46-P4].
  2. One-mode $f$ orders $D_4$ below $A_2\oplus A_2$ by 3.86% at P2 [imported: FP46-P4].
  3. A barrier is not $f$: it also depends on the droplet's surface cost and $\xi$, which differ by carrier [assumed].
  4. No lane prices the $A_2\oplus A_2$ droplet barrier [derived from FREEZE.md].
- If true, it would change: the run-48 agenda — a new lane (one-mode $A_2\oplus A_2$ droplet barrier at e4 vs the $D_4$ site value) becomes the lead G-D3 attack.
- Cheapest test: one-mode radial-envelope barrier for the $A_2\oplus A_2$ carrier at e4, same code as the op saddle with the carrier swapped ($\le1$ CPU-h).
- Status: CONJECTURE. Grade note: D/I1.

## PS-R47-7 — $T_1$ and triad-degree are different counts; K4 explains axis-vs-rest only, P5 explains the within-rest ordering
- Statement: triad-degree is flat (24) on all non-axis shell-50 vectors, while $T_1$ splits the non-axis classes 512 vs 384 — so the killer's K4 and the pattern-seeker's P5 are complementary counts, not rival readings of one mechanism. $T_1$ survives as the combinatorial test; degree does not.
- Perspective: combinatorics (two counts, one shell). Kind: pattern. Target: cheap checks (K-O1). Impact: M.
- Line of reasoning:
  1. Degree at shell 50 is $\{24{:}720,56{:}24\}$ [derived, QC2; reproduces K4].
  2. $T_1$ is 1152/512/384 across the classes [imported: FP46-P5; axis value reproduced by QC2].
  3. Observed per-orientation frequencies 11 / 0.556 / 0.183 follow $T_1$ monotonically [imported: FP46-P5].
  4. Degree cannot produce the 0.556 vs 0.183 split (both sit on degree-24 vectors) [derived].
  5. Hence the two counts are not the same object under two names [derived].
- If true, it would change: the L46-O mechanism reading — cite K4 for axis-vs-rest and P5 for within-rest, never either alone.
- Cheapest test: extend run-46 qc4 to dump one representative system per class; compute mean degree per class and confirm flatness ($\le10$ CPU-min).
- Status: CHECKED for the counts (QC2, EXIT=0); the mechanism reading is CONJECTURE. Grade note: D/I1 (C/I1 for the counts).

---
**Impact tally (7 propositions):** H 1 (PS-R47-1); M 6. Programme-level: PS-R47-1, PS-R47-6.
**Effort split:** ~60% on the highest-hit angles (pinning census, competitor set, orientation combinatorics); ~40% new angles (closure-condition scope, bifurcation exchange of stability, two-step kinetics).
