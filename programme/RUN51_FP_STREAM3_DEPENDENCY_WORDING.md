# STREAM 3 — dependency / wording audit, IRH run-51 FP close review

Independent hand; all output **C/I1 at most**. This stream changes no verdict,
grade, or recount. Inputs read: `coord/STATE.md`, `coord/FREEZE51.md`,
`coord/PAUSED51.md`, `adj/ADJUDICATION51.md`, `adj/VERIFIER51.md`,
`coord/PROPOSITIONS.md`, `coord/PS_ANSWERS.md`, `coord/COLLABORATOR_INPUTS.md`.
No separate dissent filing is among those inputs; the binding dissent-type
constraints in the record are the pattern-seeker H-gates (PS-R51-1..4), the
verifier corrections C1/C2, and the adjudication scope limits. If a dissent
filing exists outside the read set, the close must reconcile it against §3
below before using any §2 sentence.

## 1. Dependency map

Reading rule: "depends on" = the verdict's wording silently fails, narrows, or
becomes unquotable if that input fails. It does not mean the input is wrong.

| Verdict (adjudicated) | Depends on (lane / instrument / seed / inherited claim) | Silent-dependency / failure mode |
|---|---|---|
| L51-01 MET(a) **in form only**, C/I1; NO A-PRIORI TUPLE | Comparator frozen first + concession IRH$_{\rm scalar}\in G_K$ (asserted F-fields, no violating term exhibited in filed scalar sector); affine-shift test under frozen matched-mean protocol ($K_{\rm eff}=2$; $K_{\rm eff}=3$, codim 1 if a future protocol pins $m=0$); stated-model rank exhibit (fit-pair minor 0.0245); PS-R51-1 desk kill test (deviation 0.023 tol units, stated-model box only); gate (v) sealing by non-fitter hand; compute price asserted ($\le1$ window *if fields banked*) | Three unchecked/asserted inputs carry the form: the $G_K$ concession, the protocol-conditional $K_{\rm eff}$, and the banked-fields price. "Codim 2" is model-conditional and predicted, never measured. The empty sealing is the single point that blocks compute, compression accounting, and L51-03 ToE routing simultaneously. |
| L51-02 KILL, C/I1 (exact exhibits B/I1) | Stated primitives (real positive scalar weights); PS-R51-3 exact projection (antisymmetric invariant dim 0 of 6); $\pi_4(SO(4))=\mathbb Z_2\oplus\mathbb Z_2$ genericity audited in-lane as standard homotopy (asserted F-fields, grade capped); odd-$Q$-absent loophole making $\pi\equiv0$ | KILL is exact *within stated primitives*; a stated primitive supplying sign-alternating weights reopens it. B50-12 vacuous check was not run and must not be cited as support. |
| L51-03 MET (enumeration), no MET-substance, C/I1 | 9-class list incl. PS-R51-5 class 8 (reduction attempted/rejected on asserted F-fields); owners/kill tests or explicit opens (classes 4–7, 9 unassigned; class 8 P1-to-scope); **routing** depends on L51-01 (a)/(b) + FP1+FP10 gate | Split dependency: enumeration is unconditional, text routing is wholly downstream of L51-01's blocked gate. Any sentence merging the two halves overstates. $P\in[0.0589,0.0906]$ (E-5b) is an uncalibrated reporting bound. |
| L51-04C KILL (re-description) + successor ABSTAIN, C/I1 | Co-Scientist §3.1 rank-8/SNF exhibit **as locally recomputed exactly** (two caveats: SNF($K$) basis; Gram spectrum sign-reversed as Hessian claim, $u>9vA$ scalar-sector condition); PS-R51-2 zero-mode census (exactly 4 translation modes); charged $\ge4$ dialled ratios | Shares the *same* rank-8 exhibit and PS-R51-2 census with L51-04S — the two KILLs are not two independent confirmations of that exhibit. Successor ABSTAIN is sketch-unstatable, not a negative result. |
| L51-04S KILL (re-description), C/I1 | Same rank-8 exhibit as 04C; zero-added-freedom accounting for $\gamma$; Burns–Provatas–Grant anchor (I3 literature, bibliographic details UNVERIFIED in-lane, used structurally only) | $\gamma$ wording depends on the freedom count, not on the unverified citation; the citation must never be quoted as checked. Missing primitive, not a marginal number. |
| L51-05 NOTDONE (12$\pi$ gad cpu_cap; site NOTDONE-constructor), C/I1 for measurements/naming | Banked $8\pi$ hole $dF=87.61641959266794$ (spread denominator); $10\pi$ AM3 converged point $dF=88.93111974683856$; constructor seed lineage (tiling seed residual 1.72 → AM1 embed → AM2 shell-bg → AM3/AM4 gad from AM2 seed); frozen cpu_cap 1200 s priced from $10\pi$ wall; measured cpu/it 2.753 (AM4) vs 2.131 (AM3), verifier C2; restarts in W-C; PS-R51-4 commensurability ($L/\pi=8,10,12$ single class, $q^*=q_0$ forced) | NOTDONE is a statement about cap/constructor/restart, not about the true $12\pi$ hole $dF$ (nothing bounds it). Typing/centring identity of the $10\pi$ point beyond "converged non-uniform" is unadjudicated (oeee two negatives unconstrained). Trajectory identity AM3/AM4 (18/18 shared iterations) proves the cap, not physics, stopped AM4. |
| L51-06 leg N MET, C/I1 | Banked box $d=4$, $L_i=8\pi$, $N_i=48$, $V=(8\pi)^4=398987.637$ printed where consumed (duet-1/E-3 desk check; $(8\pi)^3$, $L^3/2$, $L^4/2$ not quotable); repaired unit-norm convention (original desk-killed); $\Theta=0.25$ fitted-labelled; M=32 vs M=24 variation $-0.31\%$ (M=16 not band-eligible); operator labels via D51-X1 | MET is conditional on the repaired convention, the printed $V$, and fitted $\Theta$; there is no derived-value band. Literal $\Theta/\lambda_p=115.54$ flips reading once $V$ is included — quoting 115.54 without $V$ inverts the conclusion. |
| L51-06 leg $\Theta_c$ MET-freezable-with-price (**protocol only**), C/I1 | PS-R51-7 protocol wording (ordered init + upward sweep); one two-start check at one $\eta$/$\Theta$ point under AM1 scheme (disagreement 0.060 < 0.10, **both melted** at $\Theta=0.25$); agenda price | One melted point freezes protocol wording; it does not kill hysteresis generally, run the curve, or produce a $\Theta_c$ value. Raw $\Theta_c$ permanently non-discriminating. |
| L51-06 prefactor KILL **by pricing, plain coupled SLQ only**, C/I1 | 12 probes, SEM 2.897 vs 0.02 target (SEM ratio 144.86; $\sim2.5\times10^5$ probes, verifier C1 — **not** $\sim2\times10^6$); deflation indices matching record (hole 1 / bond 4); first attempt's wrong bond object caught/killed/logged | Kill is scoped to the plain design's variance; ordering $0.1373$ vs $0.0867$ undecided, no prefactor number exists. Fourier-preconditioned SLQ is named, unfrozen, unrun. |
| L51-07 RETURNS PASS, C/I1 | Frozen RETURNS vector incl. circular centroid (CoSci 3.6); centroid phase 0.9464, norm/mean/shell phases held; v2 constructor (v1 OOM = NOTDONE-class implementation failure, not RETURNS fail) | PASS unblocks 07H only; it is a right-object desk check, not evidence for a distinct stationary point. |
| L51-07H DECISIVE-NEGATIVE-**SCOPED**, C/I1 | **One** warm seed (centroid axis0 0.9464); frozen ladder rung-1 Newton → rung-2 gad (cpu_cap 1500, plateau $dF\sim87.638$, rel $\sim5.9\times10^{-5}$, untyped path candidate, no index certificate) → Newton-after-gad; banked hole $dF$ as return target; residual floor rel $3.86\times10^{-7}$ | Negative is scoped to this seed/ladder/caps. It is not a proof no off-centre index-1 point exists and not an exclusion beyond the frozen search. Single-seed dependence is total: a new seed class reopens it. |
| L51-08 predicate PASS + rep AGREE count 0, C/I1 | Plants 8/8 incl. clustered near-zero Goldstone + PS-R51-6 rotated-subspace plant; predicate carries principal-angle $\le0.10$ rad; **one** rep (eoee, hole, A-operator, $\sigma=-1.8921191191855627\times10^{-4}$ inherited); three engines (LOBPCG/shift-invert/contour) | Agreement upgrades nothing (frozen band). Count agreement must never be quoted as eigenspace agreement (angles $\le5.4\times10^{-7}$ rad are this rep's). No engine-independence wording beyond the one rep; G-D3a wording unchanged, premises carried. |
| M51-10 unscored, accepted | Filed $P$ values runs 49+50 ($n=23$); band probabilities; ages **uncoded** in past adjudications (PS-R51-8 age stratum parked); heavy outcomes capacity-censored; cost in $P$ denominator (partly mechanical separation) | Pooled AUC 0.833 does not validate within-heavy sequencing (the actual drop-order use) or cardinal $P$ use; run 49 alone 0.667; Brier/log no skill beyond base rates; 0.01 threshold untested. |
| D51-X1 unscored, accepted | Local record searched; duet Dec-13 corrections (outside work, I1 UNVERIFIED); $\theta_0$ operator settlement ($0.0021637$ = operator $A$ run-47 Ritz; $0.0029636957$ = operator $B$ run-48 stage-1 Ritz oeee); margin record 110.962 (eoee), not 111.25 | "No item bears-on-recount" is scoped to the local record searched. Cannot-decide items (D02 law/$\Phi_4$, C02, C01/H1c, C03, GEN/Wang–Huang–Liu/C15, Theorem R items) remain UNVERIFIED audit debts; C02-H2a/H2b and C15-$S$ namespace collisions are binding citation warnings. |
| Process: FP6 satisfied; check 4 operated; gate budget 6/10 | Missed W-A (dispatch omission) + capacity shift preserving every lane/cap/drop order; W-D claimed by recorded decision 03:13Z before W-C ended; verifier distinct, after heavy verdicts, plants 2/2; grader distinct, after 08:00Z, desk only | Verifier validates record/arithmetic consistency only — not underlying computations or desk derivations (its plants test grep/arithmetic, at I1 same-model strength). Grader re-verified nothing beyond the verifier packet. Same-model I1 throughout: builder/verifier/grader separation is role separation, not model independence. |

### Single points of failure (cross-lane)

1. **Banked $8\pi$ hole / hole-centring code family / commensurate boxes.**
   L51-05 (spread denominator, constructor seeds), L51-06 (banked box,
   deflation indices), L51-07/07H (centroid, return target), L51-08 (hole rep,
   $\sigma$), and inherited G-D3a all anchor on the same banked object, code
   family, and single commensurability class (PS-R51-4). A centring/box error
   is correlated across all of them; they are never independent confirmations.
2. **Empty a-priori tuple (L51-01 gate (v)).** One empty content result blocks
   codimension compute, A50-12 compression accounting, FP1+FP10 in substance,
   and L51-03 ToE routing. Conversely, no downstream sentence may borrow
   substance from the form-only MET(a).
3. **Same-model I1 + desk-only grader + arithmetic-only verifier.** Every
   heavy number's chain is: P4 (single heavy proposer, serial) → verifier
   record/arithmetic spot-check → grader desk adjudication. No hand
   re-ran a heavy computation or re-derived a desk proof. Wording must not
   imply independent recomputation.
4. **Asserted/unverified inputs inside otherwise exact verdicts:** L51-01
   $G_K$ concession + banked-fields price; L51-02 $\pi_4(SO(4))$ asserted
   F-fields; L51-03 class-8 reduction asserted F-fields; L51-04S
   Burns–Provatas–Grant bibliographic details UNVERIFIED; collaborator
   post-03:25 CST Co-Scientist replies uncaptured (no claim about them is
   licensed); duet corrections UNVERIFIED except where locally audited
   (rank-8/SNF, box volume, $\theta_0$ labels via D51-X1).
5. **Frozen caps and seed choices as verdict-makers:** L51-05 NOTDONE
   (cpu_cap priced from a different box's wall; restart), L51-07H scoped
   negative (one seed, gad cap, residual floor), L51-06 prefactor pricing
   kill (12 probes, plain design), $\Theta_c$ protocol (one melted point).
   Each verdict is exactly as strong as its cap/seed/design scope.
6. **Inherited record:** recount 90/45/27/14/4, G-D3 OPEN, G-D3a
   SATISFIES-SCOPED C/I1 (margin 110.962 henceforth), $\Theta$ free bath
   parameter fitted-labelled, $E_6$ a label, identity "candidate", ages
   (L51-05 age 2 → 3; connectivity age 2 confirmed per E-5a), FP2/$\sigma$
   slab/connectivity expiry run-52 close, run48 modules imported read-only,
   pinned conda/scipy/OpenBLAS instrument. No run-51 lane re-derived these;
   close wording inherits them at their existing grades.

## 2. Wording law — copy-ready sentences (MAY use verbatim)

General law binding every sentence below and any paraphrase: (a) every MET
carries its qualifier (in-form-only / enumeration / protocol-only / leg-scoped)
in the same sentence, including headlines and table cells; (b) grade and I1
travel with the verdict; (c) numbers travel with their scope (box, seed,
design, fitted label); (d) ABSTAIN, PARKED, and NOTDONE are never interchanged;
(e) no sentence implies a gap closed or a recount change.

- **CR-01.** "Run 51 closed no gap and moved no recount: the recount stands at 90/45/27/14/4, G-D3 remains OPEN, and identity remains capped at 'candidate'."
- **CR-02.** "G-D3a remains SATISFIES-SCOPED at C/I1 only, with margin wording 110.962 henceforth; it is not a certified saddle unscoped and not rigorous."
- **CR-03.** "L51-01 is MET(a) in form only at C/I1: predicted codimension 2 in the stated model meets the frozen bar $\ge1$, with codimension 1 surviving either live fallback."
- **CR-04.** "L51-01 gate (v) sealing was executed by a non-fitter hand with outcome NO A-PRIORI TUPLE, so compression content is unexhibited, the FP1+FP10 gate is not met in substance, and no codimension compute, compression accounting, or ToE routing is authorised by run 51."
- **CR-05.** "L51-02 is KILL at C/I1 (exact exhibits B/I1): $\theta=0$ is selected, the generic $D_4$ PFC value, and the gauge wording is capped at defect-charge conservation (kinematic), with no continuous Yang–Mills upgrade."
- **CR-06.** "L51-03 is MET (enumeration) at C/I1 with no MET-substance: 9 classes each carry an owner and kill test or an explicit open, and no ignored statable candidate was found."
- **CR-07.** "The L51-03 ToE text is drafted only — unrouted and unratified — because routing waits on L51-01 and the FP1+FP10 gate, which run 51 did not meet in substance."
- **CR-08.** "L51-04C is KILL (re-description) at C/I1, and its successor leg is ABSTAIN — sketch-unstatable, not negative — with the reflection-positivity route left open."
- **CR-09.** "L51-04S is KILL (re-description) at C/I1: $\gamma$ is not predictable at zero added dimensionless freedom within the stated primitives."
- **CR-10.** "Both fork branches' shell-promotion routes are eliminated by recorded kill and neither branch parks; (C) survives only as the ABSTAIN successor question and substrate only as a to-be-stated primitive, with $E_6$ still a label."
- **CR-11.** "L51-05 is NOTDONE at C/I1 for measurements and naming — $12\pi$ gad stopped at the frozen cpu_cap (it437, rel $2.800\times10^{-2}$) and Newton collapsed to uniform, site NOTDONE-constructor — so no 3-box spread exists and no MET/KILL band verdict is available."
- **CR-12.** "The L51-05 two-box ratio $\ln(88.93111974683856/87.61641959266794)=0.014894$ is not the frozen 3-box spread and is not distance-to-bar against 0.025."
- **CR-13.** "L51-06 leg N is MET at C/I1 as a fitted-labelled value with $V=(8\pi)^4=398987.637$ printed where consumed and M=32-vs-M=24 RMS variation $-0.31\%$ inside the frozen 10% bar; $\Theta=0.25$ remains a free bath parameter, not derived."
- **CR-14.** "L51-06 leg $\Theta_c$ is MET-freezable-with-price, protocol only, at C/I1: the protocol names ordered initialisation and upward sweep, the two-start disagreement was 0.060 against tolerance 0.10 with both initialisations melted at $\Theta=0.25$, the curve was not run, no $\Theta_c$ value is adjudicated, and raw $\Theta_c$ remains permanently non-discriminating."
- **CR-15.** "The L51-06 prefactor is KILL by pricing under the plain coupled SLQ design only at C/I1 (12 probes, SEM 2.897 against the 0.02 target, $\sim2.5\times10^5$ probes by $1/\sqrt{n}$ scaling); no prefactor number is quoted, the ordering is undecided, and Fourier-preconditioned SLQ is the named, unfrozen, unrun next attack."
- **CR-16.** "L51-07 RETURNS is PASS at C/I1 (8/8 checks), so the hard expiry was not triggered and L51-07H was correctly unblocked."
- **CR-17.** "L51-07H is DECISIVE-NEGATIVE-SCOPED at C/I1: the frozen one-seed search returned to the hole centring ($dF$ $+6.9\times10^{-6}$, distinct and below-hole both false), which is not a proof that no off-centre index-1 point exists beyond this seed, ladder, and caps."
- **CR-18.** "L51-08 predicate is PASS (plants 8/8, principal-angle $\le0.10$ rad carried) and the one rep is AGREE with count 0 on all three engines at C/I1; agreement upgrades nothing and G-D3a wording is unchanged."
- **CR-19.** "M51-10 is accepted unscored at I1: filed $P$ separates decisive from non-decisive pooled (AUC 0.833) but band probabilities carry no skill beyond base rates, within-heavy sequencing is not validated, cardinal use of $P$ is not licensed, and the 0.01 threshold remains provisional, uncalibrated, and untested."
- **CR-20.** "D51-X1 is accepted unscored at I1: no item bears-on-recount on the local record searched, $\theta_0$ operators are settled ($0.0021637$ operator $A$, $0.0029636957$ operator $B$), and cannot-decide items remain UNVERIFIED audit debts citable only with filing plus UNVERIFIED label."
- **CR-21.** "PS-R51-4 is registered and still blocking: $L/\pi=8,10,12$ is a single commensurability class with $q^*=q_0$ forced, the strained-box mitigation was frozen but not executed ($17\pi/2$ not used, recorded), and it blocks any unscoped L51-05 MET and any 05+06+07 independence language."
- **CR-22.** "All eight pattern-seeker propositions are dispositioned (PS-R51-1 kill-scoped with full-solver repeat owed before any compute, PS-R51-2/3/5/6/7 registered, PS-R51-4 registered still blocking, PS-R51-8 strong form killed on this sample with the age stratum parked), with NO-substance full 2 / partial-carried 4 / none 0 of NO-total 6 and AR-total 2, debits not netted against credits."
- **CR-23.** "FP6 is satisfied (adjudication after the last claimed heavy window W-D), check 4 operated (distinct spot-check verifier after heavy verdicts, plants 2/2, corrections C1/C2 applied), and the gate budget stands at 6/10; the missed original W-A was a dispatch omission, not NOTDONE for any lane, and nothing about any lane may be inferred from it."

Copy-ready count: **23** (CR-01..CR-23).

## 3. Barred wordings (must NOT appear, including paraphrase equivalents)

- **B-01.** "Run 51 closed a gap / closed G-D3 / advanced the recount" — or any recount number other than 90/45/27/14/4 as the standing recount.
- **B-02.** "Identity is decided / established / conceded" (or "dead") — identity is "candidate"; scalar identity dead-by-design is a conditional future fork-race outcome, not a run-51 result.
- **B-03.** "L51-01 MET" without "in form only" in the same sentence/cell; likewise "codimension 2 shown/measured" (it is predicted, stated-model, protocol-conditional).
- **B-04.** "An a-priori tuple was sealed / compression demonstrated / FP1+FP10 met" — sealing outcome is NO A-PRIORI TUPLE; gate not met in substance.
- **B-05.** "ToE text approved/ratified/put to Brandon" — drafted, unrouted, unratified.
- **B-06.** "L51-03 found a candidate / MET-substance" — enumeration only; class 8 is a named open.
- **B-07.** "Non-abelian gauge theory / Yang–Mills / covariant derivative / gauge boson" for L51-02 — capped at defect-charge conservation (kinematic); $U(1)$ defect-charge-first is a typed target only.
- **B-08.** "Continuous internal space exhibited / $E_6$ promoted (or retired) by 04C/04S" — discrete degeneracy only; $E_6$ a label; successor ABSTAIN is not a negative.
- **B-09.** "$\gamma$ predicted" or quoting Burns–Provatas–Grant details as verified — I3, bibliographic details UNVERIFIED in-lane.
- **B-10.** "L51-05 MET / KILL / spread 0.0149 < 0.025 so MET-side" — NOTDONE; two-box ratio is not the spread and not distance-to-bar. The desk Eshelby prediction ("predicted MET-side spread *if* the $L^{-4}$ form holds") must never be quoted without its conditional, and never as a verdict.
- **B-11.** "PS-R51-4 resolved/discharged by the commensurate-box constructor" — including quoting STATE.md's lead-decision parenthetical "(resolves PS-R51-4 commensurability scope for this lane)" as a discharge. Adjudication, verifier, and PS_ANSWERS all keep the H open and blocking; the close follows them.
- **B-12.** "05, 06 and 07 independently confirm…" in any form — shared banked hole, code family, commensurability class, and single heavy proposer (PS-R51-4).
- **B-13.** "Prefactor measured / ordering decided / $0.1373$ vs $0.0867$ resolved" — KILL by pricing, plain design only, no number.
- **B-14.** "$\sim2\times10^6$ SLQ probes" (verifier C1; correct $\sim2.5\times10^5$) and "variance missed by 145×" (145× is the SEM ratio; variance ratio $\sim2.1\times10^4$).
- **B-15.** "$\Theta_c$ measured / $\Theta_c(\eta)$ curve obtained / $\Theta_c$ discriminates identity" — protocol only, curve not run, raw $\Theta_c$ permanently non-discriminating; "no hysteresis" unscoped (one point, one scheme, both melted).
- **B-16.** "$\Theta$ derived" or quoting $\Theta=0.25$ / leg-N value without fitted-labelled; quoting $\Theta/\lambda_p=115.54$ without $V$ (inverts the reading); quoting $(8\pi)^3$, $L^3/2$, or $L^4/2$ as the L51-06 box.
- **B-17.** "No off-centre index-1 point exists / excluded" from L51-07H — scoped one-seed negative only; also "07H NOTDONE" (adjudicated decisive-negative-scoped; converting it rewrites the frozen band).
- **B-18.** "Engines agree, so G-D3a upgraded / certified saddle / rigorous" — agreement upgrades nothing; one rep; count agreement quoted as eigenspace agreement.
- **B-19.** "Spectral gap 0.00296" for operator $A$ (that value is operator $B$); margin "111.25" (record 110.962); any D51-X1 cannot-decide item cited without filing + UNVERIFIED label; duet grades quoted as checked.
- **B-20.** "$P$ is calibrated / threshold 0.01 validated / sequencing by $P$ within heavy lanes is validated" — pooled ordinal separation only; Brier/log no skill beyond base rates.
- **B-21.** "Independently verified/recomputed" for any heavy number or desk derivation — verifier checked record/arithmetic consistency at I1 same-model strength; grader was desk-only beyond the verifier packet. "Plant-validated" without that scope.
- **B-22.** Any claim about Co-Scientist replies after 03:25 CST on 2026-12-16 (uncaptured), or collaborator input quoted as moving a grade — outside work, I1 UNVERIFIED; credit goes to the local audit that checked it.
- **B-23.** Interchanging ABSTAIN / PARKED / NOTDONE (e.g. "04C successor parked", "L51-05 parked/deferred by pricing band", "FP2 closed") — FP2, $\sigma$ slab, connectivity (age 2) expire at run-52 close; L51-05 carries age 3 into run-52 re-score, no silent roll.
- **B-24.** Citing withdrawn S5, struck CERT-L13, or the withdrawn wave-57 $c_7$ quadric; citing B50-12 (not run) or REPORT_5101's stale "sealing pending" wording.

Barred count: **24** (B-01..B-24).

## 4. Dissent / pattern-seeker wording constraints — compliance check

- **PS-R51-4 (H, still blocking): reflected.** CR-11/CR-12 give L51-05 no MET
  and no spread; CR-21 states the block verbatim; B-10/B-11/B-12 bar the
  unscoped MET, the STATE.md parenthetical discharge reading, and 05+06+07
  independence language. No §2 sentence violates the open H. The close must
  also carry the run-52 consequence: decide the strained-box question
  ($17\pi/2$ or another commensurability class) *before* spending on the
  $12\pi$ completion, since an unscoped MET is H-blocked without it.
- **PS-R51-1 (H, discharged at design level): reflected with residue.**
  CR-03 keeps codimension predicted/stated-model; B-03 bars unqualified
  codim claims; CR-22 carries the full-solver curvature repeat (and the
  2-point $\mathcal R$ test) as compute-freeze conditions. Discharge does
  not license compute wording.
- **PS-R51-2 / PS-R51-3 (H, discharged, registered as standing rules):**
  CR-05/CR-08/CR-09/CR-10 keep discrete≠continuous and invariance-projection
  consequences; B-07/B-08 bar the continuous-internal-space and Yang–Mills
  readings the propositions were filed to block. Both verdicts are KILL
  regardless of the H-gates, so no MET wording is at stake.
- **PS-R51-5/6/7 (M, registered):** class 8 as explicit open (CR-06, B-06);
  principal-angle in predicate, count≠subspace (CR-18, B-18); $\Theta_c$
  branch/direction in protocol definition, one-point test not general
  (CR-14, B-15).
- **PS-R51-8 (M, strong form killed scoped, age parked):** CR-19/B-20 keep
  pooled-vs-within-stratum qualification; age coding in adjudication tables
  started this run, stratum itself unrun.
- **Verifier corrections as dissent constraints:** C1 in CR-15/B-14, C2
  numbers (2.753 vs 2.131 cpu-s/it overall) in §1; stale-wording notes
  (REPORT_5101 sealing-pending, REPORT_5103 grade omission) in B-24 and
  CR-04/CR-06 respectively.
- **NO-substance ledger:** CR-22 states full 2 / partial-carried 4 / none 0
  with debits un-netted; the close must not net credits against the
  PS-R51-4 debit or retro-fit the advance expectation (AR $\ge$ NO missed
  at filing; NO-substance $\le3$ holds full-only, fails any-substance —
  both readings stand).

## 5. Top dependency risks for the close (summary)

1. Banked-hole/code/box correlation across 05/06/07/08 + PS-R51-4 H still
   blocking — independence language is the easiest close error (B-11/B-12).
2. Form-only L51-01 MET(a) borrowing substance downstream (compute, ToE
   routing, identity) despite NO A-PRIORI TUPLE (B-03/B-04/B-05).
3. Same-model I1 chain with arithmetic-only verification read as independent
   recomputation (B-21).
4. Cap/seed/design-scoped verdicts (05 NOTDONE, 07H scoped negative,
   prefactor pricing kill, $\Theta_c$ protocol) quoted unscoped (B-10,
   B-13, B-15, B-17).
5. Asserted/unverified inputs ( $G_K$ concession, $\pi_4(SO(4))$ F-fields,
   class-8 reduction, Burns–Provatas–Grant details, uncaptured collaborator
   replies, D51-X1 cannot-decide items) quoted as checked (B-09, B-19, B-22).
