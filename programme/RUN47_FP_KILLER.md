# KILL_REPORT — IRH run-47 first-principles close review (adversarial killer)

- **Role/method:** killer spawned directly from the main chat (Brandon 2026-12-11 16:05 CST: the FP review always runs through main so its agents can spawn children). Four checker children, one per round-1 input file (ASSUMPTIONS H1–H3 + §4, CANDIDATES_A, CANDIDATES_B, PS_REVIEW), each doing record search (`rg` over run47, run46 FP files, earlier swarm records) plus cheapest quick checks; the killer re-ran the load-bearing arithmetic. Quick checks only, threads pinned to 1, no heavy lock, no job above desk/small-solve scale.
- **Taken as given, unchanged by anything here:** recount **90/45/27/14/4**; FP2 **NOTDONE, PARKED** (hole point is not a certified saddle; total_negative 1 descriptive only); G-D3 **OPEN**; G-E5 **OPEN-narrowed**; P4 $A_2\oplus A_2$ RUNNER-UP C/F3/I1; cheap checks as adjudicated. No verdict, grade, or recount entry is changed or proposed for change.
- **Grades:** I1 throughout. Interpretations D/I1; checked desk arithmetic C/I1 at most (single hand/tool per check; cross-checker agreement is same-model, I1).
- **Plant honesty:** **no planted control was in the round-1 outputs, so these verdicts are not plant-validated.** Per the skill, a missed plant would void a part's kill verdicts; with no plant, the kill rate below carries no calibration. Treat KILLs that rest on record citations as checkable claims, and SURVIVEs as "not killed by record or quick check," never as confirmed.
- **Verdict convention:** SURVIVE = not in the record as stated, kill condition decidable and not already fired, adds content beyond H1–H3 / PS-R47-1…7 dispositions. KILL = already in record/dispositioned, already killed by adjudicated results, circular, vacuous, internally inconsistent, or premise refuted by quick check — true-but-recorded is KILL. NOT-RUN = survives the record screen but its decisive kill test is lane-scale compute not run here (priced). Several B-file survivals are likewise lane-scale; they are marked SURVIVE because their kill tests are cheap (≤~1 CPU-h, one sector) and fully specified — the distinction is price, not epistemic status. No SURVIVE/NOT-RUN item has had its kill test run.

## Tally

38 items tested (H1–H3, A-01…A-15, B-01…B-12, PS-R47-FP1…FP8):

| File | SURVIVE | KILL | NOT-RUN |
|---|---|---|---|
| ASSUMPTIONS H1–H3 | 2 (H2, H3-narrowed) | 1 (H1) | 0 |
| CANDIDATES_A | 4 | 6 | 5 |
| CANDIDATES_B | 6 | 6 | 0 |
| PS_REVIEW | 2 (FP4, FP7-narrowed) | 6 | 0 |
| **Total** | **14** | **19** | **5** |

Neither H-class proposition (PS-R47-FP1, FP2) blocks any MET: FP2 closed NOTDONE, not MET (verified). Both are killed below on record grounds in any case.

## The three sharpest survivals

1. **H2 + B-08 (certificate reopen, re-aimed).** H2's separation is arithmetic-verified (killer re-run, EXIT=0: $\mathrm{eig}_0/\tau=11.435$, $(\mathrm{eig}_0+\tau)/r=111.05$, $\mathrm{eig}_0-r=0.002143$ vs $-\tau=-0.000189$): the located single-o mode's sign is not what the $10^{-5}$ residual bar leaves open — spectral *completeness* (no unlocated eigenvalue $\le-\tau$) is, and no written lemma separates the two. The desk interval/completeness lemma (§4 Q2, including an audit of what `complete_all=True` actually proves) is decidable at desk cost and decides whether FP2's reopen condition is record completion (F-1122/F-1114 fields, controls, RETURNS) or a new eigensolver. B-08 sharpens it from the other side: EXP-4703's frozen reps (1,4,6,4,1) are demonstrably wrong at the hole — the oo-class splits (eeoo/ooee eig0 $=0.02451288$, killer-verified in `w-fp2/logs/chunk2_hole_cert_e4.log:94`, vs cross pairs $0.024601$) while single-o spectra agree to $\sim10^{-12}$; correct hole classes look like 1,4,2,4,4,1. Proving the true sector-equivalence group (desk, minutes) fixes the reps table, cuts certificate cost roughly threefold, and removes three redundant stall chances. Together with the B-09/B-10 kills (below), the cheapest reopen is: desk lemma + corrected reps + the record's existing VA ARPACK route applied to the hole sector — not new threshold-count machinery first.
2. **A-07, narrowed (one-mode truncation vs the $2.9\times10^{-4}$ gap).** H3 names the scope; A-07 adds the decisive method — full-bulk differential variational slack vs the gap — which is not in the record. Narrowing forced by the FP6 kill: at $|\eta|=0.68$–$0.69$, $f_{A_2\oplus A_2}=0$ (melted), so the "gap minimum at 0.69" is $|f_{D_4}|$ against uniform, not a crystal–crystal margin. The test must run where both crystals exist (e.g. $|\eta|\approx0.66$, relative gap 45.6%, and wedge centre), with commensurate boxes per crystal or extrapolation, else box bias can exceed the gap. Est. ≤1 CPU-h measured chunk. A-13 (fluctuation correction) survives only under the same narrowing and with a stated cutoff/$\Theta$ prescription (one-loop log-det is UV-sensitive in $d=4$, run-13 record).
3. **A-08 (wetting inequality).** Sharpens PS-R47-6's registered two-step alternative into a decidable statement: $\sigma_{U,D_4} > \sigma_{U,A_2A_2}+\sigma_{A_2A_2,D_4}$ or not, from three 1-D planar interface profiles at one wedge point (desk + small solves, est. ≤30 CPU-min; $\sigma_{A_2A_2,D_4}$ needs stated orientation/registry). If wetting holds, the certified droplet saddle — when it comes — is the wrong saddle for the rate, and G-D3 must be re-aimed at a core–shell nucleus before more certificate work is priced. This is the cheapest test that can change what G-D3 is hunting.

Runners-up: **PS-R47-FP4** (independent falsifiers must not serially gate on the known-stalling hole certificate; bond certificate priced at measured e4-pair rates, ~3622 s, with certificate-method condition explicit), **B-03/B-05 as a pair** (floor cause: Gram/block truncation vs $V$-blind preconditioner, decidable for ~600–900 s on one sector), **PS-R47-FP7-narrowed** (desk decision audit; K-B4a as parallel desk lane — the recommendation pre-exists in the fork brief, the survival is the scoring mechanism).

## Agenda-changing kills

- **PS-R47-FP6 (edge barrier lane struck).** The $|\eta|=0.69$ "near-degeneracy" is $f_{A_2\oplus A_2}=0$ (melted, already at 0.68) against $f_{D_4}\to0$ at the wedge edge; there is no $A_2\oplus A_2$ crystal there to nucleate into. Do not spend a barrier lane near the edge; PS-R47-6's e4-point candidate is unaffected (but re-priced, below). This kill also narrows A-07/A-13/H3 as noted above.
- **A-04 + A-05 (pinning-potential lane as written is removed).** A-04's one-axis path $s=(t,0,0,0)$ never reaches the hole offset $(\pi/2)(e_i+e_j)$; census $V$ on-axis goes $24\to0$ (bond) $\to24$, so "minima at hole" cannot fire — a lane frozen as stated would kill the pinning reading by construction. Salvage: diagonal path $s=(t,t,0,0)$ reaches the hole ($V=-8$). A-05's premise is false: the leading-harmonic census predicts site/hole Hessian ratio $48/16=3$, not 1 (killer re-run EXIT=0: observed $\lambda$ ratio 5.79, residual factor $\approx1.93$ before norm normalisation). The real question is norm-normalised ratio vs 3 — desk, minutes.
- **B-09 + B-10 (FP2 reopen repriced).** The certificate overrun was sector count (16 sectors run vs the 5-sector run-46 certificate the 515 s price came from), not convergence expectation; B-09's pricing rules as stated misdiagnose it and its retrospective test is circular. And "no second tool for certificates" is false: run-46 VA ran independent-code ARPACK shift-invert with enclosures, converging the site oeee mode to residual $2.3\times10^{-7}$. With B-08's corrected reps the certificate returns to its ~515 s price class, and a converged second-tool route already exists in the record.
- **H1 (no double-counting).** The droplet-family scope is already named verbatim by PS-R47-1, dispositioned PARK with the warning adopted in close wording and the two-centre test named a run-48 candidate. It must not enter run 48 as a new FP item. Its test is also underpriced: "~15 CPU-min" predates measurement; chunk-1 e4 search alone measured $2499.57\,\mathrm{s}=41.7$ min (killer re-run EXIT=0), e4 pair 60.4 min. Re-price ≥42 CPU-min search-only, ~60–80 with certificate, and freeze as one-sided (return to hole/site kills that seed, not H1; a distinct point is a candidate until certified — certification being exactly what stalled). Likewise PS-R47-6's barrier "≤1 CPU-h" should be re-priced >1 CPU-h on measured e4 rates; freezing either at inherited prices repeats the FP2 pricing error (C171).
- **A-11 (identity question is not a lane).** It restates fork brief §0.1/R6.1, and failing to exhibit a discriminating quantity in one desk run proves no absence. It goes to Brandon with the fork brief as a question, not into run 48 as a desk lane.

## Per-item verdicts

### ASSUMPTIONS H1–H3 and §4 questions

| ID | Verdict | Reason | Next test / price |
|---|---|---|---|
| H1 droplet-family scope | **KILL** (as hidden) | Named verbatim by PS-R47-1 (`coord/PROPOSITIONS.md`), dispositioned PARK, warning in adjudication close wording; lane-graph slots already exist as PS-R47-1/PS-R47-6 run-48 candidates. ASSUMPTIONS concedes PS-R47-1 "names this explicitly." | Existing PS-R47-1 test, re-priced (see agenda kills) |
| H2 converged = certificate | **SURVIVE** | Sign-vs-completeness separation appears nowhere in adjudication/verifier/dispositions; arithmetic verified (above). Second half (identical retry) is *not* hidden — D-FP2-3 predicted bit-identity pre-run; that sub-claim is recorded. Correctly does not disturb NOTDONE (missing fields, controls, RETURNS each block PHASE). | §4 Q2 desk lemma + `complete_all` audit; desk |
| H3 competitor completeness | **SURVIVE, narrowed** | Equilibrium half real and unnamed: unscoped "competitor set complete" rests on one-mode/tier universe, min gap $+0.00028979$ (verifier §2, exact), no stated omitted-correction size. Kinetic half KILL: PS-R47-6 already REGISTERed. K-L1 margin $\sim2\times10^{-7}$ means a single-point check cannot re-scope "complete" wedge-wide; FP6 kill moves the test point off the edge. | A-07 as narrowed; PS-R47-6 under existing registration |
| §4 Q1 two-centre search | Not decidable as stated; underpriced | One-sided discovery test; return kills the seed, not H1; distinct point uncertified. 15 CPU-min vs measured 41.7 min search. | Re-price ≥42 min search, ~60–80 with cert; freeze one-sided |
| §4 Q2 interval/completeness lemma | Decidable as stated | Desk audit; both outcomes named in advance. Success rewrites reopen condition only; does not retroactively certify. | Freeze as-is, desk lane; highest value-per-cost in §4 |
| §4 Q3 gap correction + barrier | Not decidable as stated; split | "Leading correction" undefined until extension named (sign of difference correction undetermined as worded); barrier half duplicates PS-R47-6, underpriced. | Q3a = A-07 narrowed; Q3b = PS-R47-6 re-priced >1 CPU-h; do not bundle |
| §4 Q4 distance-to-bar | Method rule, not a lane | No kill condition; packet-format convention. If checker-enforced it consumes a gate slot (cap 10) — methodologist disposition. | Adopt via methodologist as packet field |

### CANDIDATES_A

| ID | Verdict | Reason | Next test / price |
|---|---|---|---|
| A-01 count-not-vector (inertia/projector) | **NOT-RUN** | Counting is old record (run12/13); applying count/projector to the FP2 stall is new and decidable beyond H2. Projector-rank stability is not a rigorous certificate; $LDL^T$ at dof 359,375 likely infeasible — feasibility is the question. Same slot as B-02 (B-02's site control is the sharper freeze). | One single-o sector, projector rank vs refinement + site control (count 5); cap first chunk ≤1 CPU-h |
| A-02 Schur deflation on $v_{rel}$ | **NOT-RUN** | Deflation named only as unpriced reopen option (`ADJUDICATION.md:28`); analytic construction + $1\times1$ Schur sign + controls new. Sign logic needs complement positivity, not just convergence. Same slot as B-03/B-04; most physical reopen route. | One deflated sector, hole + site sign; est. ≤1 CPU-h |
| A-03 bound-state ladder | **KILL** | Envelope/beyond-all-orders reading already in record (run46 FP review); kill test internally inconsistent — pinning excluded, reduced $p$-mode is the translation zero mode, so factor-2 vs $+0.00216$ cannot pass as stated. | — |
| A-04 reconstruct $E(s)$ | **KILL** as stated | One-axis path never reaches hole (agenda kills). Salvage: two-axis diagonal. | Re-scope first |
| A-05 curvature asymmetry | **KILL** as stated | Census predicts ratio 3, not 1 (agenda kills); stated kill test tests the wrong number. Salvage: norm-normalised ratio vs 3. | Desk, minutes (salvage) |
| A-06 two-scale preconditioner | **NOT-RUN** | Preconditioned solver named in adjudication; specific envelope coarse correction, $23\times$ shift diagnosis, frozen-maxiter bar, disabled-correction control new. Duplicate slot with B-05/A-01/A-02 — lane only one reopen route per freeze. | One sector ± correction; est. ≤1 CPU-h |
| A-07 one-mode truncation threat | **SURVIVE, narrowed** | Sharpest survival 2 (above). | Full bulk, both crystals, both-existing $\eta$, commensurate boxes; ≤1 CPU-h chunk |
| A-08 wetting layer | **SURVIVE** | Sharpest survival 3 (above). | Three 1-D interface profiles; ≤30 CPU-min |
| A-09 2+2 anisotropy observable | **KILL** | Already in record, explicitly parked as Brandon's call (run46 FP_PATTERNS; EXP-4701); no defined order parameter/threshold/null — "weakens to a remark" is not a kill condition. | — |
| A-10 conserved vs non-conserved census | **NOT-RUN** | Question carried open in fork brief with long record; matched selection census is a new decidable test. Must match $\bar\psi$ between Model A/B or comparison is confounded. | Small census, $\bar\psi$-matched; est. 1–2 CPU-h, measured first chunk |
| A-11 identity question | **KILL** as lane | Agenda kills. Retain as question to Brandon. | — |
| A-12 generations "three" | **KILL** | Triality/generation count already treated as acknowledged input with standing rule (run9); fork brief: no fermion carrier, T3 NOT STARTED. Recounting adds no coupling route. | — |
| A-13 fluctuation corrections | **SURVIVE, narrowed** | Applying one-loop estimate to the two small numbers not in record; machinery old and UV/prescription-sensitive — prescription must be frozen up front; test point off the melted edge (FP6). Overlaps A-07; desk estimate can run parallel. | Desk $\delta\Delta f$ estimate; ≤30 CPU-min; compute only if within $10\times$ of gap |
| A-14 interface nucleus | **SURVIVE** | Slab/interface named in PS-R47-1 and run46 killer, but $\Delta F$ comparison vs $\Delta F_{hole}=87.6164$ same box is new and decidable. Profile must fix $\bar\psi$/lever rule; periodic box gives interface pair. | 1-D interface profile at e4 in FP2 box; ≤30 CPU-min |
| A-15 finite-size $\lambda_p(L)$ | **NOT-RUN** | Site box-insensitivity is record; hole mode at one box only — test new and decidable on descriptive eigenvalue. | Hole search + single-o sector, larger box; est. 2–4 CPU-h at measured rates |

### CANDIDATES_B

| ID | Verdict | Reason | Next test / price |
|---|---|---|---|
| B-01 sign-decision interval | **KILL** | Restates H2 almost verbatim; residual enclosures already in record (run46 VA Krylov–Weinstein/Kato–Temple). Kill test vacuous for located pair (interval bound is a theorem); live half outsourced to B-02. Fold margin-10 freeze into H2/Q2. | — |
| B-02 threshold count below $-\tau$ | **SURVIVE, narrowed** | Count *at* $-\tau$ not in record (VA used rigorous lower-bound shift, random-start premise). Kill condition partly circular: hole count $\ne1$ is a finding against the census, not method death; only site control (count 5) is a true control. Randomized rank is probabilistic, not rigorous completeness. Fallback if VA route's premise is challenged. | Site + hole single-o, measured first MINRES solve; cap 1 CPU-h |
| B-03 deflated warm restart | **SURVIVE** | Mechanism new and code-verified: `X0` exists, never passed (`a46sad.py:215,491`); only negative vectors saved; Gram truncation; tol $10^{-6}$ vs bar $10^{-5}$. Kill condition can genuinely fire. | Checkpoint Ritz vectors (~130 s) + $k{=}1$ continuation 200 iters; cap 600 s |
| B-04 analytic carrier-phase seed | **KILL** as stated | False premise: `sigma` in `fp2_seed.py` is a discrete $\pm1$ sign pattern, not a continuous phase — no derivative exists. Carrier-shift fields already in record; seed-residual kill test pre-decided against a good start. Fold carrier-shift $X_0$ into B-03's slot. | — |
| B-05 $V$-aware preconditioner | **SURVIVE** (variants i–ii) | $V$-blind form code-verified; floor trajectory real (res0 $2.14\times10^{-5}$ at it 26 → $2.12\times10^{-5}$ at it 76+ — a floor, not slow convergence; larger maxiter alone is futile). Variant (iii) duplicates B-02, cut. | Shift-tuning + shell-deflation, 100 iters each, one sector; cap 900 s |
| B-06 method-ladder retry | **SURVIVE** | Diagnosis is H2's; the *rule* (named-method ladder; seed-only ≠ retry; determinism priced as itself) is not in record and carries a decidable experiment. | Seed-varied single-o sector, cap 200 s + methodologist amendment (desk) |
| B-07 plateau abort | **SURVIVE** | Not in record; arithmetic checks (~415 s banked across four sectors); replay kill test can fire on run46/47 logs. | Desk replay on cert logs, minutes |
| B-08 symmetry reps | **SURVIVE, sharpened** | Sharpest survival 1 (above): frozen reps wrong at hole (oo split), group question live. | Desk group search on saved $V$, minutes; corrected reps table in re-freeze |
| B-09 measured-cost pricing | **KILL** as stated | Agenda kills (sector-count misdiagnosis; circular retrospective). Only search first-chunk extrapolation sub-rule is new — hand to methodologist with 16-vs-5 correction. | — |
| B-10 second tool (ARPACK+Arblib) | **KILL** | Agenda kills: VA already did independent-code ARPACK + enclosures. Arblib $6\times6$ enclosure adds nothing without residual interval; float error nine orders below margin. | — (apply VA route to hole sector) |
| B-11 exact-rational wrong object | **KILL** | Vacuous: no exact-rational certificate proposal in record to reject; own kill condition already fires (VA enclosure tighter than B-01 interval, fits caps). | — |
| B-12 residual-floor registry | **KILL** | Vacuous kill test (rows fit schema by construction); signature machinery exists (loop detector fired). Implement as fields emitted by B-07, not a candidate. | — |

### PS_REVIEW (PS-R47-FP1…FP8)

| ID | Verdict | Reason | Next test / price |
|---|---|---|---|
| FP1 (H) certificate gate, not saddle | **KILL** | Core is H2 verbatim; method candidates already the adjudicated reopen condition. Internally inflated: "failed three times" counts the bit-identical retry, contradicting FP5/H2. Surviving form is H2's desk lemma; do not re-freeze FP1 separately. Blocks no MET. | — |
| FP2 (H) recount AND-gate quantizer | **KILL** | "Unchanged recount $\ne$ unchanged knowledge" with same examples already in ASSUMPTIONS; kill test thresholds ("most"/"substantial fraction") unfrozen, so no audit outcome refutes it as stated. Subcondition-delta reporting is methodologist practice, not a decidable proposition. Blocks no MET. | — |
| FP3 one multiplet, four solves | **KILL** as stated | False premise: cert record saves no single-o eigenvectors (only eeee has `eigvec_file`), so projected-residual test cannot run desk-side. Unitary transport preserves residual norm $\sim2.1\times10^{-5}>$ bar — saves ~391 s, cannot convert NOTDONE. Salvage: after a method converges one sector, transport the rest (subsumed by B-08). | — |
| FP4 serial chunk order hostages | **SURVIVE, narrowed** | Bond certificate (PS-R47-2 falsifier) never ran because hole gated it; FP3 likewise. No prior file states information-per-CPU ordering. Narrowed: bond is another e4 pair (~3622 s) and may stall on same instrument — parallel/independent scheduling is the claim, not bond-first decisiveness. | Desk dependency+cost audit at run-48 freeze, <1 CPU-h; then bond-only lane at measured rates if independence confirmed |
| FP5 frozen retry = known-null | **KILL** | H2's second premise + cross-cutting rule verbatim; retry predicted pre-run. Also procedurally load-bearing: second failure licensed the PARK ruling. Surviving rule form is B-06. | — |
| FP6 $A_2\oplus A_2$ kinetic, $\eta$-edge | **KILL** | Agenda-changing kill (above): edge "near-degeneracy" is melted $A_2\oplus A_2$ vs vanishing $f_{D_4}$. | — |
| FP7 fork desk tests unrun | **SURVIVE, narrowed** | K-B4a/(C)-sketch recommendation pre-exists in fork brief; surviving content is scoring diagnosis (decision-value work scores below subcondition work; named run-48 candidates all T1-internal) + decidable pre-freeze audit. Agenda outcome identical if compiler demotes to KILL and carries K-B4a via fork brief. | Desk decision audit before run-48 freeze; K-B4a parallel desk lane if ranking changes |
| FP8 heartbeat ≠ liveness | **KILL** | Verbatim in adjudication ("heartbeat age alone does not prove liveness; logged to shared board"). Replay re-derives a logged conclusion; false-IRRELEVANT parsing error is a different failure conflated in. Watchdog fix already with methodologist/board. | — |

## Cross-file duplicates (lane only one per slot)

- **Certificate count/completeness slot:** H2/Q2 (desk, first) → B-02 / A-01 (same test, B-02 freeze sharper) → VA route (record) if completeness premise challenged. B-01, FP1 are H2 restatements, killed.
- **Converge-the-mode slot:** A-02 (Schur) / B-03 (warm restart) / B-05 (preconditioner) / A-06 (two-scale) — B-03+B-05 pair decides floor cause cheapest; A-02 is the physical form if deflation works. B-04 killed (false premise), its salvage folds into B-03.
- **Symmetry slot:** B-08 survives; FP3 killed as stated, salvage subsumed.
- **Retry-rule slot:** B-06 survives; FP5 killed as restatement. B-07/B-12: B-07 survives, B-12 is its output fields.
- **Competitor slot:** A-07 (bulk slack) + A-13 (fluctuation) + A-08 (wetting) attack different halves of H3; all narrowed off the melted edge. FP6 killed; PS-R47-6 e4 barrier stands, re-priced.
- **Non-droplet saddle slot:** A-14 (interface $\Delta F$, cheap, decidable) vs PS-R47-1 two-centre search (one-sided, re-priced) — A-14 first.
- **Method/measurement slot:** FP4, FP7, B-06, B-07, §4 Q4 — methodologist/freeze-template items, not research lanes; Q4 consumes a gate slot if checker-enforced.

## What this report does not claim

- That any SURVIVE/NOT-RUN candidate is true — only that record search and quick checks did not kill it. No kill test above the desk scale was run.
- That the hole point is or is not an index-1 saddle; FP2 remains NOTDONE, PARKED, and H2/Q2 success would rewrite the reopen condition, not certify retroactively.
- Any change to verdicts, grades, gap statuses, or the recount 90/45/27/14/4. G-D3 OPEN, G-E5 OPEN-narrowed.
- Independence above I1, or plant validation (no plant was present).
