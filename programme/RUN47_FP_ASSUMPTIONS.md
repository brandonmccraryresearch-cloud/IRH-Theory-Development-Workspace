# ASSUMPTIONS — IRH run 47 first-principles close review (assumption-stripper)

- **Role:** assumption-stripper, spawned directly from the main chat under Brandon's 2026-12-11 16:05 CST instruction that the first-principles review is always run through main.
- **Inputs read:** `multi-agent-first-principles/SKILL.md`; `ADOPTED_2026-12-11.md`; run-47 `adj/ADJUDICATION.md`, `adj/DISPOSITIONS.md`, `adj/VERIFIER_REPORT.md`, `coord/STATE.md`, `coord/PROPOSITIONS.md`, `coord/FORK_BRIEF.md`, `w-fp2/STATUS.md`, `w-fp2/DEVIATIONS.md`; run-46 `coord/FP_REVIEW.md`. The frozen cheap-check definitions in `exp/EXP-4702.md` were consulted only to identify what each named check tested.
- **Scope guard:** every adjudicated verdict is taken as given. Nothing here changes a verdict, grade, gap status, or the recount ($90/45/27/14/4$). FP2 remains **NOTDONE, PARKED**; the hole point is not a certified saddle; G-D3 remains **OPEN**; G-E5 remains **OPEN-narrowed**; no barrier value, $\Phi$, $\varepsilon_r$-law, or physical noise value is stated.
- **Labels:** **FACT** = directly established in the adjudicated record or by elementary arithmetic on it; **CONVENTION** = a chosen definition, threshold, scope, band, or bookkeeping rule; **INHERITED** = a premise carried from earlier work, with the reason it was adopted. A hidden assumption is a premise that does load-bearing work without being named as a premise in the result that rests on it.
- **Independence and grade:** this strip is one hand, I1. Interpretations are D/I1. The only new computation is desk arithmetic on adjudicated numbers (Python, exit 0), so those arithmetic statements cap at C/I1 and are not independent verification.

## 1. The three most load-bearing hidden assumptions

### H1 — The saddle being sought is a symmetric droplet at a carrier centring

**Where it bears load.** FP2 searches hole/bond carrier phases of a radial-envelope droplet; FP3 would search a one-dimensional rung slide; the pinning census enumerates droplet centrings. G-D3a's words are broader — “a certified off-op index-1 saddle exists at some centring” — but every run-47 attack operationalises “centring” inside the droplet family. PS-R47-1 names this explicitly, and its disposition correctly warns that NOTDONE kills nothing. The hidden part is subtler: the run's *next-step logic* still treats the droplet family as the default universe. FP2's reopen condition is a better certificate method for the same hole point; FP3 waits on FP2 bands; L47-A waits on a certified droplet saddle. A delocalised saddle, an interface saddle, a multi-droplet saddle, or a two-step saddle through $A_2\oplus A_2$ is not merely unsearched — it has no slot in the conditional lane graph except through pattern-seeker propositions PS-R47-1 and PS-R47-6.

**Why it is not established.** The run-46 pinning identification explains why the *site-centred* droplet has index $1+4$ and predicts the hole droplet should have index 1. That is evidence about one family. It is not evidence that the nucleation saddle, if one exists in the relevant sense, lies in that family. FP2's descriptive result — $\Delta F_{\mathrm{hole}}=87.6164 < \Delta F_{\mathrm{site}}=88.0838$ in the same box, total negative count 1, guard passing — is consistent with the census prediction but, with `converged_all` False and the RETURNS test unreached, certifies neither the point's index nor its distinctness from the site point, let alone the family's completeness.

**Sharpest smaller question.** *Does one e4 search from a two-centre seed (two half-droplets, $\pi$ apart; PS-R47-1's $\sim$15 CPU-min test) converge to an index-1 point outside the single-droplet family — and if it returns to the hole/site family, what invariant forces that return?* Either outcome changes the programme: a new point breaks the droplet assumption; a forced return begins to justify it.

### H2 — “Converged” is the certificate, and the identical retry is a second failure of the same kind

**Where it bears load.** FP2 stopped because the four single-o subsectors hit maxiter 400 with residual $\sim2.1\times10^{-5}$ against the frozen $10^{-5}$ bar, twice. The reopen condition is therefore “a certificate method that converges the single-o near-zero mode.” Two distinct premises are fused in that sentence.

First, the frozen `converged_all` criterion is treated as the boundary between certifying and not certifying the *sign count*. But the adjudicated numbers already separate the questions. In each single-o sector the approximate lowest eigenvalue is $\mathrm{eig}_0\approx+0.0021637$, which is $11.4\,\tau$ (with $\tau=1.892\times10^{-4}$), and the residual is $\sim2.12\times10^{-5}$. For a Hermitian operator, an approximate eigenpair with residual $r$ has a true eigenvalue within $r$ of the Rayleigh quotient; here $\mathrm{eig}_0-r\approx0.002143$, still far above $-\tau$, and $(\mathrm{eig}_0+\tau)/r\approx111$. So the *sign* of the located eigenvalue is not what the residual leaves in doubt. What remains in doubt is spectral completeness: whether LOBPCG located the lowest mode in each sector and whether any eigenvalue at or below $-\tau$ escaped the count. The record's `complete_all` True and `n_below_minus_tau` 0 assert completeness through the certificate machinery, but the strip finds no written lemma separating “residual small enough to sign the located mode” from “search complete enough to exclude an unlocated negative mode.” The frozen bar may be exactly the right proxy for the second statement — but that is an assumption, not a derivation in the record.

Second, the “second same-signature failure” is not independent evidence about the mode. The retry used the identical frozen inputs and `lean_lobpcg`'s fixed seed 4605; bit-identical output was predicted before the run and duly occurred. Stop rule 2 legitimately stops the lane — that is a resource and anti-loop rule, and it worked. But epistemically the run has one deterministic stall observed twice, plus the genuinely separate run-46 e4 site-certificate stall with the same signature. The reopen condition should therefore not be read as “the mode resisted two attempts”; it resisted one algorithm configuration, deterministically.

This does **not** disturb the verdict: the frozen rule required convergence, two required record fields (F-1122 translation Rayleigh quotients, F-1114 per-subsector boot ids) are absent, controls were not run, and RETURNS was not reached. Any one of those independently blocks a PHASE claim. The point is narrower: the named reopen condition may aim at the wrong obstacle.

**Sharpest smaller question.** *From the existing certificate records alone, can a rigorous interval-and-completeness argument prove that no single-o sector has an eigenvalue $\le-\tau$ — and if not, exactly which completeness lemma is missing?* If yes, FP2's reopen condition should be rewritten as completing the record/instrument (missing fields, controls, RETURNS), not inventing a new eigensolver. If no, the missing lemma names the method that must actually be built.

### H3 — “Competitor set complete” means complete inside a one-mode star universe, and equilibrium rank is the competition that matters

**Where it bears load.** P4 ($A_2\oplus A_2$ RUNNER-UP, C/F3/I1), K-L1 (no other enumerated one-mode star below $D_4$ in the wedge), PS-R47-3 ($A$-type product family closes), and the adjudication sentence “Competitor set complete; T1.1 stands as stated” jointly close the competitor question. The closure is real but scoped: stars built from named root/weight shells, negation-closed subsets enumerated as symmetry orbits, one-mode (or few-tier amplitude) free energies $f(\eta)$, compared on an $\eta$ grid inside $(0.56716,0.69135)$. Outside that universe sit multi-harmonic corrections, strained or incommensurate lattices, defected crystals, finite-box states, and — most importantly — kinetic competitors that win by barrier or basin rather than by $f$.

The margin makes the scope matter. The minimum interior gap is only $+0.00028979$ at $|\eta|=0.69$, near the wedge's upper edge. The record does not state the size of the leading correction omitted by the one-mode/tier ansatz at that point, so “never below $D_4$” is exact inside the ansatz and unpriced outside it. Meanwhile the dynamics already votes differently from equilibrium rank: 8/8 $6\pi$ non-$D_4$ ends are $A_2\oplus A_2$ (FP46-P4, carried into PS-R47-6), even though $f$ ranks it above $D_4$. A runner-up in $f$ can still be the winner in nucleation.

**Sharpest smaller question.** *At $|\eta|=0.69$, what is the leading correction to $f_{A_2\oplus A_2}-f_{D_4}$ beyond the frozen amplitude ansatz — and is it smaller than $0.00028979$?* In parallel, PS-R47-6's one-mode $A_2\oplus A_2$ droplet barrier at e4 ($\le1$ CPU-h) tests the kinetic reading. If the correction exceeds the gap, “competitor set complete” must be re-scoped in words; if the $A_2\oplus A_2$ barrier is below the $D_4$ site value, the competitor that matters was never the equilibrium runner-up.

## 2. Result-by-result strip

### 2.1 Fork brief (lane 0, desk D/I1; DONE, no decision made)

| Assumption | Label | Reason / note |
|---|---|---|
| The ToE-bar tiers T0–T7 are the right decomposition of “complete and rigorous IRH” | CONVENTION | Adopted 2026-11-25 as the programme's bar; the brief inherits it rather than re-deriving it. A different decomposition could make T1 refinement central or peripheral. |
| Recount stasis (33rd, now 34th, straight run) measures lack of progress | CONVENTION | The ledger counts gap closures, not narrowing, kills, or decisive negatives. The brief itself notes either-way feasibility outcomes are progress, which the recount cannot see. |
| Forks (a)/(b)/(c) plus the strategic question exhaust the decision space | INHERITED | Carried from the dependency map; conserved-vs-non-conserved dynamics is explicitly deferred, so exhaustiveness is known-false at the edges. |
| T2–T5 are “conditionally blocked” on reading (C)/substrate | INHERITED | From G-C8 decision record: (A) killed on reflection positivity, (B) dropped on $c_L^2/c_T^2=3$, (C) unconstructed. Each kill is scoped; the brief correctly keeps scopes attached. |
| Feasibility tests (K-B4a/b/c) would return decisive either-way answers | INHERITED | Priced as desk/small-compute in the record; K-B4b $d=4$ is CANNOT CHECK until sources are opened, so decisiveness is itself untested. |
| Deferring T1 is cheap because its inputs persist; deferring feasibility repeats the pattern | CONVENTION | A framing judgement (brief §0.3), not a measurement. It assumes coordinator attention, not heavy windows, is the binding resource. |
| Noise fork options (fix $\Theta$ / $\Theta_c$ curve / seed-noise only) are exclusive | CONVENTION | A hybrid — curve now, value later — is noted as collapse of (c2) into (c1), so exclusivity is presentational. |

**Hidden assumption in the brief's use, not its text:** that leaving the forks undecided is neutral for lane scoring. FP2 was scored and run as T1's cut-vertex while the brief simultaneously argues T1 may be “the tier that was never the obstacle.” Both can be true, but the priority score of every T1 lane is conditional on Brandon's §0 answer, and that conditionality is not carried in the score.

### 2.2 P4 — $A_2\oplus A_2$ competitor RUNNER-UP (C/F3/I1)

| Assumption | Label | Reason / note |
|---|---|---|
| Two tools agree to $5.6\times10^{-17}$ over 159 points; min interior gap $+0.00028979$; below fcc12 on $|\eta|\in[0.584,0.676]$ | FACT | Recomputed by the verifier from raw grids. |
| The competitor universe is one-mode/tier stars from named shells | INHERITED | FP46-P4 framed the question that way; K-L1 and PS-R47-3 close the same universe, not a larger one. See H3. |
| “Interior” means $f_{D_4}<0$ points of the frozen $\eta$ grid | CONVENTION | 109 of 110 wedge points; the gap statement is grid-and-definition scoped. |
| Lower one-mode $f$ = stronger competitor for selection | INHERITED | Standard equilibrium reading; contradicted as a complete story by the $6\pi$ dynamical ends (PS-R47-6). |
| $A_2\oplus A_2$'s 2+2 anisotropic frame is not pursued as substrate | CONVENTION | Explicitly parked as Brandon's call in EXP-4701; a scope decision, not a result. |

### 2.3 Cheap checks (all decided before the 21:30Z gate)

**P1 SIGNATURE-PASS (0.99635 e2, 0.97330 e4).**
- FACT: saved oeee eigenvectors have the stated overlaps; second tool agrees.
- CONVENTION: overlap $\ge0.8$ is the pass bar; signature leg only, not PIN-CONFIRMED.
- INHERITED: saved fields/eigenvectors from run 46 are the right objects (adopted because they are the record's e2/e4 points); float32 vector residuals $\sim7.5\times10^{-5}$ are acceptable (adopted from run-46 FP review Q1).
- Hidden: identifying the mode's *shape* is treated as supporting the pinning *census* (index predictions at other centrings). Shape identification at the site does not by itself validate the leading-harmonic census $F_{site}+A[V(s)-24]$ away from the site; FP2 was the test of that extrapolation and it is NOTDONE.

**K-O1 NEITHER (triad-load law killed; dynamical reading open).**
- FACT: observed $6\pi$ axis count 10 lies outside the 95% predictive interval $[21,31]$ under the fitted law; Fisher splits not significant.
- CONVENTION: $p_S\propto\Lambda_S^{\kappa}$ is the law's functional form; killing this form kills “the triad-load law” as frozen, not every combinatorial mechanism (PS-R47-7: $T_1$ and triad-degree are different counts).
- INHERITED: run-14/run-18 populations are exchangeable draws from one orientation distribution (adopted from L46-O); orientation classes from the record enumerator are the right partition.
- Hidden: NEITHER is a statement about two named mechanisms. The axis preference itself (11/42 vs prior 1/97) remains unexplained; “dynamical reading open” carries no priced next test except the parked FP5.

**K-R1 HOLDS (PRIMARY false-positive rate).**
- FACT: family-(a) FPR $0/100$; true positives $50/50$; family-(b) as frozen can never produce a non-$D_4$ set (displacement bound $0.354<0.5$); family (c) found 0.
- CONVENTION: frozen R1–R7 thresholds define PRIMARY; $\le5\%$ FPR is the HOLDS bar.
- INHERITED: synthetic near-$D_4$ families represent the false positives that matter (adopted from FP_KILLER K-R1). Family (b)'s degeneracy, found in-run, means one of the three families tested nothing; HOLDS is therefore narrower than its frozen statement suggests — a design gap the packet itself records.
- Hidden: s38's PRIMARY standing is “blind-supported” only against the families actually generated. A larger-strain family is a new lane, so the label ruling's swappable-assumption status is unchanged in kind.

**K-C1 HOLDS 44/44 (t01 Bloch stability on sampled points).**
- FACT: 44 sampled $\mathbf q$ points, $\lambda_{\min}$ from $0.11018$ to $0.44699$, none below $-\tau$; controls reproduce.
- CONVENTION: 27 line points + 15 midpoints + 2 controls constitute the test; midpoints are symmetry-equivalent (disclosed), so the effective sample is smaller than 44 independent points.
- INHERITED: dense Bloch matrix truncation and mesh representatives from run 46 (adopted to test the unsampled band of the same object).
- Hidden: sampled stability is read as t01 stability. No bound is stated on $\lambda_{\min}(\mathbf q)$ between samples; the minimum sampled value $0.11018$ is far from zero, which makes the gap plausible but still an interpolation assumption.

**K-L1 HOLDS (no other enumerated one-mode star below $D_4$ in the wedge).**
- FACT: moments match across tools; all non-$D_4$-congruent scanned subsets sit $\ge\sim2\times10^{-7}$ above $D_4$ on the grid; $D_4$-congruent 24-sets tie at 0.
- CONVENTION: shells of $D_4,D_4^*,F_4,B_4,A_4,H_4$, negation-closed subsets as symmetry orbits, rescaling to $q_0$, $\eta$ grid step $10^{-5}$ (amendment A4 conventions).
- INHERITED: one-mode $f$ ordering is the competition (see H3).
- Hidden: the minimum nonzero margin $\sim2\times10^{-7}$ is three orders below P4's gap; grid-and-ansatz scope is doing real work in the word “no.”

**P6 FORCED ($v_0$/endpoint $B_4$-invariance).**
- FACT: deviations at residual level ($v_0$ worst relative permutation deviation $4.39\times10^{-9}$ vs bar $10^{-8}$); endpoints invariant to $\sim10^{-13}$–$10^{-16}$.
- CONVENTION: regenerated $v_0$ accepted because $\lambda_0$ matches the A0 log exactly (diff 0.0) — an identification convention, recorded in the packet.
- INHERITED: A0 checkpoints/endpoints are the objects whose selection information is in question.
- Hidden: “forced by symmetry, therefore carries no selection information” assumes selection information could only enter through symmetry breaking of these endpoints. The bound values themselves (per-box) are explicitly unaffected; the inference is about interpretation, and it is sound only for the endpoint-identity claim it targets.

**FP4 GENERIC-S5.**
- FACT: generic eliminant $(3e^2-1)^3P_{10}(e)$, $P_{10}$ even, degree 5 in $u=e^2$, irreducible over $\mathbb Q(S_1,S_2,\kappa)$; 20/20 specialisations certified $S_5$, 0/20 solvable; controls behave.
- CONVENTION: excluded degenerations $\kappa=1$, $\kappa=S_1/S_2$, $S_1=S_2$ are outside “generic.”
- INHERITED: one-mode tie form $\tfrac1\kappa h(\eta;S_1)=h(\eta;S_2)$ (run-46 FP review §2.3). Genericity is proved for that family, so non-solvability is a property of the tie form — which was the hypothesis.
- Hidden: none material. This is the cleanest check in the bundle; its scope is stated in its statement.

### 2.4 FP2 — alternative carrier phases / hole seed (NOTDONE, PARKED)

| Assumption | Label | Reason / note |
|---|---|---|
| Hole search completed; methods (i)/(ii) agree to $1.6\times10^{-16}$; $\Delta F_{\mathrm{hole}}<\Delta F_{\mathrm{site}}$ same box; string $i_{\max}=1$ interior | FACT | Verified from raw records; recovery marker, not re-run. |
| Total negative count 1 (eeee exactly 1), complete_all True, converged_all False, guard PASS, both attempts | FACT | Verifier recomputed from both cert records. |
| The hole seed's polished point is a distinct centring | INHERITED, untested | RETURNS test belongs to the decide step and was not reached. Distinctness is assumed by the lane's framing, not established. |
| Leading-harmonic pinning census predicts hole index 1, bond index 4 | INHERITED | FP46-P1 census $V(s)=\sum_k\cos(k\cdot s)$, Morse counts $1/12/32/24/3$; adopted because it explains site index $1+4$. Extrapolation to hole/bond is the hypothesis under test. |
| eeee symmetry restriction contains the relevant saddle | INHERITED | Machinery inherited from EXP-4605; rung/asymmetric states deferred to FP3. See H1. |
| $\tau=10^{-3}\lvert\lambda_0\rvert$ separates physical negatives from zero modes | CONVENTION | Frozen rule from earlier runs; at e4 $\tau=1.892\times10^{-4}$, and the single-o eig$_0$ is $11.4\,\tau$ — the count is not $\tau$-marginal here. |
| Residual bar $10^{-5}$ at maxiter 400 is the convergence criterion | CONVENTION | Frozen in EXP-4703 §2; see H2 for what it does and does not certify. |
| One bounded identical retry is the right response to non-convergence | CONVENTION | Frozen rule; with fixed seed 4605 the retry is deterministic duplication, predicted in D-FP2-3 before it ran. |
| Subsector decomposition (16 sectors, reps None) is complete | INHERITED | Certificate machinery from L46-A; all 16 explicit this run. Completeness of the *eigensolve within* each sector is the H2 gap. |
| Identity guard (CRYSTAL-D4 / UNIFORM) identifies the point's nature | INHERITED | Guard inherited from L46-A; passing guard + descriptive count is “consistent with” the census, explicitly not certification. |
| e4 first, then e2; bond after hole | CONVENTION | Frozen chunk order; stop at hole-e4 therefore leaves bond/e2/controls entirely unrun — recorded not-run, never as passes. |
| Pricing from L46-A measured times (1445 s) | INHERITED, refuted | Actual e4 pair 3622 s (2.5×). Recorded as re-pricing flag C171; the lane stopped on stop rule 2 before the cap bit. |
| Missing F-1122/F-1114 fields block any PHASE claim | CONVENTION | EXP-4703 §5.4 frozen rule; correctly applied. It also means a future converged certificate still needs record completion. |

**Hidden assumption specific to FP2's stop:** stop rule 2 treats “same signature” as a property of the *mode*, when the evidence shows a property of the *solver configuration* (fixed seed, maxiter 400, no preconditioning/deflation, near-zero mode). The run-46 site stall and run-47 hole stall share solver, sector type, and near-zero eigenvalue scale. Whether they share a physical cause is exactly what a method change would test; parking “with the signature as reopen condition” is correct procedure, but the signature should be quoted as solver-plus-mode, not mode alone.

### 2.5 Conditional and parked lanes (FP3, L47-A, FP1, L47-B, FP5)

- **FP3 NOT TRIGGERED.** CONVENTION: trigger bands PHASE-NONE/PHASE-ONE partition the outcomes that make a rung search worthwhile. NOTDONE falls outside the partition, so no rung information exists. INHERITED: PS-R47-5 warns the rung near the site end should be index 4 by exchange of stability, so FP3's frozen H-RUNG bands may misclassify its own result; disposition correctly requires band re-examination plus the desk pitchfork-sign test before any re-freeze.
- **L47-A NOTDONE-DEFERRED.** FACT: no certified saddle, so no law bands. INHERITED: a barrier $\varepsilon_r$-law needs two certified points and would be a function of $\varepsilon_r$ at fixed $\eta$ — the very dependence correction 97 left unestablished. The lane's existence presupposes the law's form.
- **FP1 PARK.** INHERITED: e2's blocking negative may be grid pinning (run-46 FP review A-3: 2.7× pinning scale). Re-entry conditioned on FP2 PHASE-ONE at e2, which did not occur; the resolution question itself remains open and unpriced in run 48's named candidates.
- **L47-B PARK.** INHERITED: barrier exponent blocked on G-D3a; assumes exponent is the right reduced description once a saddle exists.
- **FP5 PARK.** CONVENTION: $P<0.01$ threshold from the adopted scoring; hand-2 re-score confirms. The axis-preference mechanism (K-O1 NEITHER) thus has no live lane — a scoring consequence, not a scientific closure.

### 2.6 G-E5 OPEN-narrowed; G-D3 OPEN; recount unchanged

- **G-E5.** FACT: run 37 met a lane-frozen placement condition, not the ledger's $p=5$ closure condition; degree undetermined in $[9171,40959]$; measurement verified. CONVENTION: the ledger's closure condition is authoritative over a lane's frozen condition — the ruling that keeps G-E5 open. Hidden: none; this is the run's cleanest piece of record hygiene, and it refutes a closure claim rather than making one.
- **G-D3.** FACT: no certified off-op index-1 saddle; recount unchanged for the 34th straight run. INHERITED: G-D3a (saddle existence) gates G-D3b (law) gates the nucleation reading — the dependency chain itself assumes the droplet-saddle route (H1) and a law of the assumed form (§2.5).
- **Recount.** CONVENTION: 90/45/27/14/4 partition; “no gap closes” is exact bookkeeping. Hidden reading to avoid: unchanged recount $\ne$ unchanged knowledge. Run 47 killed the triad-load law, closed the enumerated competitor universe, refuted a G-E5 closure claim, and localised FP2's stall — none of which the recount can express.

### 2.7 Propositions and dispositions (7/7)

- All seven are D/I1 (quick-check numbers C/I1): CONVENTION of the pattern-seeker role, correctly graded.
- PS-R47-1 (H) PARK: FACT that FP2 closed NOTDONE, so the H-gate blocks nothing; the warning is adopted in close wording. Hidden: parking an H proposition because its target did not reach MET can become a habit — the gate lifts precisely when the programme is stuck, which is when the warning matters most. Its test is named for run 48; that naming is what keeps the park honest.
- PS-R47-3/4/7 REGISTER: checked counts (QC1/QC2, EXIT=0) support registration of the *counts*; mechanism readings remain conjecture, as PS-R47-7's split disposition states.
- PS-R47-6 REGISTER as run-48 candidate: INHERITED premise that dynamics reaching $A_2\oplus A_2$ makes two-step nucleation kinetically live; barrier depends on surface cost and $\xi$ by carrier — assumed, unmeasured. This is H3's kinetic half.
- PS-R47-2/5 PARK: both are predictions about certificates that never ran (bond, rung). Their reopen conditions tie them to FP2/FP3 machinery, inheriting H1/H2.

## 3. Cross-cutting hidden assumptions

1. **Deterministic repetition counted as repeated failure.** Fixed-seed retry (FP2), and more generally any frozen identical re-run, produces certainty about the configuration, not about the object. Stop rules should count *configurations tried*, not attempts. (H2)
2. **Convergence criteria as epistemic boundaries.** Residual bars, $\tau$ rules, overlap bars, FPR bars, and $P$ thresholds are conventions that decide bands. Several results sit far from their bars (P1, K-C1, single-o sign) and several sit near them (K-L1 margin $\sim2\times10^{-7}$, P4 gap $2.9\times10^{-4}$); the record rarely states distance-to-bar as part of the result. It should: distance-to-bar is the cheapest robustness statement available.
3. **Universe closure read as world closure.** Competitor set, carrier phases, orientation classes, synthetic false-positive families, shell subsets — every closure in run 47 is closure inside an enumerated universe. The adjudication usually scopes correctly (“competitor set complete; T1.1 stands as stated”), but downstream summaries drop scopes. The scope is part of the result.
4. **Equilibrium rank as dynamical relevance.** $f$ ordering, wedge membership, and runner-up status are equilibrium statements; selection, nucleation, and axis preference are dynamical. K-O1 NEITHER and the $A_2\oplus A_2$ dynamical ends are the run's own evidence that the two rankings diverge.
5. **Heartbeat age as liveness.** Two coordinator deaths; the watchdog read a dead coordinator as healthy at 57 min heartbeat age. Operational, but load-bearing: FP2's first window was partly consumed by re-dispatch. Logged for the methodologist; noted here because it shaped what compute existed.
6. **Pricing by inheritance.** FP2 priced from L46-A times understated cost 2.5× (C171). Scores computed from inherited prices inherit their error; the priority formula's $C$ term needs measured-cost uncertainty, as the adjudication flags.

## 4. Freeze-ready questions for run 48 (from this strip)

1. **Two-centre seed search at e4** (PS-R47-1's test, $\sim$15 CPU-min): kill condition — converges to hole/site family modulo symmetry with RETURNS-style distance check; survival — a distinct index-1 candidate outside the droplet family. Decides H1's first step.
2. **Certificate interval/completeness lemma** (desk): from existing FP2 cert records, prove or refute that no single-o sector has an eigenvalue $\le-\tau$; name the missing completeness statement if refuted. Decides whether FP2's reopen condition is a new eigensolver or record completion (F-1122/F-1114 fields, controls, RETURNS). Decides H2.
3. **Correction to the P4 gap at $|\eta|=0.69$** (desk/small compute): leading beyond-ansatz correction to $f_{A_2\oplus A_2}-f_{D_4}$ vs the $0.00028979$ margin; plus PS-R47-6's $A_2\oplus A_2$ droplet barrier at e4. Decides H3's equilibrium and kinetic halves.
4. **Distance-to-bar reporting** (method, methodologist): every banded result states its margin to the frozen bar in the packet. No compute; prevents scope/margin loss in summaries.

## 5. What this strip does not claim

- That the hole point is or is not an index-1 saddle. It is uncertified; FP2 is NOTDONE, PARKED.
- That any verdict, grade, gap status, or recount entry should change.
- That the droplet route is dead, or that a non-droplet saddle exists. H1 says the family scope is assumed, not that it is wrong.
- Any barrier value, $\Phi$, $\varepsilon_r$-law, nucleation rate, or physical noise value.
- Independence above I1 for anything in this file.
