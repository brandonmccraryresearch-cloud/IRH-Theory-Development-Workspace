# ADJUDICATION51 — IRH run 51 grader/adjudicator

Filed 2026-12-17 after 08:00Z, after the last claimed heavy window (W-D
06:00–08:00Z). Grader is distinct from P1–P4, the pattern-seeker, and the
spot-check verifier. Same-model throughout: **I1**. Desk reading only; no
heavy lock, no lane result produced here, no computation re-verified beyond
the verifier packet (`adj/VERIFIER51.md` sha256 `d361ba26…`,
VERIFIED WITH TWO MINOR CORRECTIONS, plants 2/2). This file does not close,
merge, delete, back up, write Drive, or message anyone. The first-principles
review is not run here; it goes through main chat after PAUSED.

**Invariants, none moved:** recount **90/45/27/14/4**; **no gap closed by
any lane**; **G-D3 OPEN**; G-D3a SATISFIES-SCOPED C/I1 only — never a
certified saddle unscoped, never rigorous; identity capped **"candidate"**
(not decided, not conceded); $\Theta$ a free bath parameter,
fitted-labelled, not derived; raw $\Theta_c$ permanently
non-discriminating; $E_6$ a label; FP2 parked, expiry run-52 close; gate
budget **6/10**. Withdrawn S5, struck CERT-L13, and the withdrawn wave-57
$c_7$ quadric are not cited. Outside collaborator input is I1 UNVERIFIED
and moves no grade alone; where a collaborator claim is credited below, the
credit is to the local audit that checked it. ABSTAIN / PARKED / NOTDONE
are distinct; abstention is allowed.

**Verifier corrections applied in all wording below.** (C1) Plain-SLQ probe
count to resolve 0.02 is $\sim2.5\times10^5$
($12(2.897218366098856/0.02)^2=251{,}816$), **not** $\sim2\times10^6$ as
WB_REPORT51 printed; "~145x" is the SEM ratio (144.86), the variance ratio
is $\sim2.1\times10^4$. Pricing conclusion unchanged. (C2) W-D gad cost is
2.753 cpu-s/it overall vs W-C AM3 2.131 overall (the it400–437 segment
alone is 2.838 vs 2.128); WD_REPORT51's segment phrasing is superseded by
these numbers. Also noted: REPORT_5101's "sealing pending" wording is
stale against STATE.md 11:11Z (sealing executed, outcome NO A-PRIORI
TUPLE); REPORT_5103's verdict sentence omits C/I1, which its header
carries and which is applied here.

## Lane table (frozen bands; grade/I-level; distance-to-bar where banded)

| Lane | Adjudicated verdict | Grade | Distance-to-bar / scope | Age; decisive coding* |
|---|---|---|---|---|
| L51-01 | **MET(a) IN FORM ONLY**; sealing outcome **NO A-PRIORI TUPLE**; compute/compression/ToE routing blocked | C/I1 | Predicted codim 2 vs bar $\ge1$ (model-conditional; codim 1 survives either the $\mathcal R$/eig dependence or $K_{\rm eff}=3$ fallback) | slot 1; split/non-decisive |
| L51-02 | **KILL**; gauge capped "defect-charge conservation (kinematic)" | C/I1 (exact exhibits B/I1) | $\theta=0$ selected (generic); antisymmetric invariant subspace dim 0 of 6 — exact, not marginal | age 1; decisive |
| L51-03 | **MET (enumeration)**; **no MET-substance**; ToE text drafted, not routed, not ratified | C/I1 | 9 classes with owners/kill tests/explicit opens; classes 4–7, 9 unassigned opens, class 8 P1-to-scope | split (enumeration decisive, text unrouted) |
| L51-04C | **KILL (re-description)** shell promotion; successor leg **ABSTAIN** | C/I1 (exact exhibits B/I1) | Residual degeneracy / rigid ratio exactly absent; $\ge4$ dialled ratios charged | age 2; split |
| L51-04S | **KILL (re-description)**; $\gamma$ not predictable at zero added freedom | C/I1 (exact exhibit B/I1) | Missing primitive, not a number | age 2; decisive |
| L51-05 | **NOTDONE** (12pi gad cpu_cap; site NOTDONE-constructor); **no spread, no MET/KILL band verdict** | C/I1 for measurements/naming | Gad rel $2.800\times10^{-2}$ vs tol $10^{-5}$ ($\sim2800\times$); it437 vs est. 1300–1600 needed | age 2 in run, carries 3; non-decisive |
| L51-06 leg N | **MET** (fitted-labelled value, $V$ printed) | C/I1 | RMS variation $-0.31\%$ vs 10% bar ($\sim32\times$ inside) | age 2; decisive leg |
| L51-06 leg $\Theta_c$ | **MET-freezable-with-price (protocol only)**; curve not run, no $\Theta_c$ value | C/I1 | Two-start disagreement 0.060 vs tol 0.10; both melted at $\Theta=0.25$ | age 2; split |
| L51-06 prefactor | **KILL by pricing, plain coupled SLQ design only**; ordering undecided, no number | C/I1 | SEM 2.897 vs 0.02 target (SEM ratio 144.86; $\sim2.5\times10^5$ probes, C1) | age 2; decisive for the design |
| L51-07 | **RETURNS PASS** (hard expiry not triggered) | C/I1 | 8/8 checks; centroid phase 0.9464 distinct, norm/mean held | age 2; decisive desk |
| L51-07H | **DECISIVE-NEGATIVE-SCOPED** (frozen one-seed search) | C/I1 | Returned to hole, $dF$ +$6.9\times10^{-6}$, distinct/below false; residual floor $3.86\times10^{-7}$, gad cap — scope limits, § below | age 2; decisive-scoped |
| L51-08 | Predicate **PASS** (plants 8/8); rep **AGREE**, count 0 all engines; agreement upgrades nothing | C/I1 | Nearest $\lambda$ 0.00010110176 above $\sigma$; angles $\le5.4\times10^{-7}$ rad vs 0.10 | age 2; decisive-scoped |
| M51-10 | Unscored calibration finding accepted (see below) | unscored, I1 | AUC 0.833 pooled; band probs no skill beyond base rates; 0.01 threshold untested | — |
| D51-X1 | Unscored corrections classification accepted; no item bears-on-recount | unscored, I1 | $\theta_0$ operators settled; margin 110.962 wording debt | — |

\* Decisive coding recorded here per M51-10 recommendation 4 (realised
band/decisive coding in the adjudication table, ages included) so the
successor calibration need not re-derive it from prose. Coding is grader
judgement, I1, and scores nothing retroactively.

## Per-lane reasons

### L51-01 — MET(a) in form only; what stands, what is blocked
Stands, C/I1: comparator frozen first with the concession
IRH$_{\rm scalar}\in G_K$ (no violating term exhibited in the filed scalar
sector — a record-scope statement, asserted F-fields); dependency graph
with leaks closed ($S$ stratum label on neither side, wedge ratio
excluded as a function of the fit, $\mathcal R$/gap counted once,
gap/$\Theta$ and every $\Theta$-scaling observable excluded
unconditionally); leak-free re-split, $N=4$, $K_{\rm eff}=2$ via the
exhibited scaling generators and the affine-shift test ($t$ is gauge
under the frozen matched-mean protocol; $K_{\rm eff}=3$, codim 1, if a
future protocol pins $m=0$ with no linear term); rank exhibit rank 2 in
the stated model, fit-pair minor 0.0245; tolerances and $\chi^2$ fit norm
stated with caps that re-open rather than silently widen; compute priced
($\le1$ heavy window at the banked box if fields banked, else re-price —
asserted F-fields). Predicted codimension 2 meets the MET(a) bar
$\ge1$ in form, with margin: codim 1 survives either live fallback.
MET(b) codim-0 is not shown; branch (c) is avoided at design level only.

Blocked, and this is the load-bearing half: gate (v) sealing was executed
by a non-fitter hand (STATE.md 11:11Z) with outcome **NO A-PRIORI TUPLE**
in the record. The protocol was performed; its content came back empty.
Compression content via an a-priori tuple is therefore **unexhibited**,
the FP1+FP10 gate is **not met in substance**, and consequently (i) no
codimension compute freeze is authorised by this adjudication, (ii) no
A50-12 compression accounting, (iii) no ToE ratification text to Brandon
(see L51-03). Full-solver box-curvature repeat and the 2-point
$\mathcal R$ test ($|\Delta\mathcal R|>0.01$ in the full solver; desk
model indication does not discharge it) remain compute-freeze conditions.
Identity is not decided: the scalar test, if it ever runs, decides
membership consistency plus the compression count, nothing more. If
sealing stays empty and a future $\chi^2$ accepts membership, scalar
identity records dead-by-design in compression form too — a fork-race
result, not a park. Sharpest smaller question: *state an a-priori
$(w,g)$ tuple from primitives independent of the fit observables, or
record that none exists and re-aim identity spend to L51-02/04C/04S
successors and the L51-03 classes.*

### L51-02 — KILL, C/I1; gauge capped kinematic
All three kill routes close at desk: periodicity alone leaves $\theta$
continuous/dialled; reflection pins $\{0,\pi\}$ but microscopic scalar
weights (real, positive) select $\theta=0$, the generic $D_4$ PFC value,
with the odd-$Q$-absent loophole making $\pi$ identical to 0 on allowed
configurations; point-group invariance projects the antisymmetric pairing
to zero exactly (PS-R51-3, below). $\pi_4(SO(4))=\mathbb Z_2\oplus
\mathbb Z_2$ genericity audited in-lane as standard homotopy (asserted
F-fields, grade capped accordingly); discrete $\{0,\pi\}$ is generic to
any $SO(4)$ medium and is not identity evidence. Charge group typed
$D_4\rtimes W(F_4)$, non-abelian as a discrete group; the wording wall
stands — no continuous Yang–Mills upgrade, no covariant derivative or
gauge boson exhibited. $U(1)$ defect-charge-first remains a typed
conservation target only. Distance-to-bar: MET-positive needs a stated
primitive supplying sign-alternating sector weights (or an invariant
antisymmetric pairing, shown absent) **and** non-genericity vs $D_4$
PFC; neither is in the record. Next attack if reopened: name such a
primitive with its freedom count, desk. B50-12 vacuous check was not run
and is not cited.

### L51-03 — MET (enumeration), C/I1; text drafted, not routed/ratified
Enumeration leg is unconditional and met: 9 unranked classes, each with
owner + kill test or explicit open with reason, including the PS-R51-5
observable-map cell as class 8. No MET-substance: no ignored statable
candidate was found; class 8 is a named open, not a candidate. Classes
4 (selection principle), 5 (measure/initial), 6 (boundary), 7
(quantization), 9 (non-equilibrium) are unassigned explicit opens;
class 8 is P1-to-scope, execution unassigned. Dead classes (derived
noise, original holonomy ranking, single numbers) are not revived.
ToE text is drafted with repaired clause, generations insertion test,
both demotion and survival wordings, and conjunction failure mode
addressed — and stays **unrouted**: the hard rule (only after L51-01
(a)/(b)) plus the FP1+FP10 gate, unmet in substance per L51-01 above,
block putting it to Brandon pre-loaded or otherwise this run. It is not
ratified. Effective $P\in[0.0589,0.0906]$ (E-5b) is a reporting bound,
uncalibrated; no split invented.

### L51-04C / L51-04S — both KILL (re-description), C/I1; fork-race reading
04C: phases slaved to $\psi$; locked minima set is the translation torus
$T^4$ already in $\psi$; SNF($M_3$)=$[1^8]$ no discrete label,
SNF($M_4$)=$[1^7,2]$ the $\mathbb Z_2$ is $\psi\mapsto-\psi$; Hessian
exactly 4 zero modes (translations); defect windings quotient to
abelian Burgers charges, core unlocking is confined and $\psi$-visible;
non-projected couplings move minima continuously at $\ge4$ charged
ratios — dialled, not rigid; sub-shell states are point-group-breaking
polymorphs visible in $\psi$. Co-Scientist §3.1 rank-8/SNF claim verified
by exact local recomputation with two caveats (SNF($K$) basis; Gram
spectrum sign-reversed as a Hessian claim — cubic locking vs quartic
anti-locking, $u>9vA$ a scalar-sector condition). The REPORT_5012
successor leg is **ABSTAIN**, distinct from the KILL: sketch-unstatable,
not negative; reflection-positivity route left open, no action/measure
stated. Sharpest smaller question: *state one (C) primitive fixing a
non-projected ratio, or one Euclidean action+reflection pair*; priced
desk $\sim3$ h in run 52, only against a stated primitive — shell
algebra is closed.
04S: same rank-8 exhibit verified; $\gamma$ prediction at zero added
dimensionless freedom shown unavailable within stated primitives (any
fixing mechanism imports the kinetic ratio it claims to predict;
comparator at matched $\gamma$ states the same quantities); different-$F$
route priced as import, not prediction. Burns–Provatas–Grant anchor is
I3 literature, bibliographic details UNVERIFIED in-lane, used only
structurally.
Fork race: **both branches' shell-promotion routes are eliminated by
recorded kill; neither branch parks** (Brandon fork answers). (C) proper
survives only as the ABSTAIN successor question; substrate survives only
as a to-be-stated primitive. Scorecards 0/3 each with one absence counted
once (no triple-count). $E_6$ stays a label in both; identity stays
"candidate". Distance-to-bar in both legs is a missing primitive, not a
marginal number.

### L51-05 — NOTDONE, C/I1; no band verdict available
Desk Eshelby pre-test done and not desk-killed: excess dipole
$1.3098\,I$ isotropic, elastic image channel power-law $O(L^{-4})$ in
$d=4$ (not pure screened exponential), dipole magnitude negligible vs
the 0.025 bar, total finite-size derivative not negligible
($d\ln\Delta F/d\ln L=0.05980$); predicted MET-side spread **if** the
$L^{-4}$ form holds — a prediction, not a verdict. Heavy record:
constructor failures in W-A (tiling seed, residual 1.72, collapsed to
uniform) and W-B (AM1 embed, AM2 shell-bg, both Newton-collapsed to
uniform; measured period $\pi$, $12\pi$ commensurate, $17\pi/2$ not
used, recorded); W-C AM3 saddle-preserving gad **converged at $10\pi$**:
$dF=88.93111974683856$, rel $7.52\times10^{-14}$, non-uniform, scoped
index eeee one negative, oeee two negatives unconstrained (typing/
centring identity beyond "converged non-uniform $10\pi$ point" is not
adjudicated here); $12\pi$ NOTDONE in W-C (restart during Newton-after-
gad) and NOTDONE in W-D AM4 (gad stopped at the frozen cpu_cap 1200 s,
it437, rel $2.800\times10^{-2}$, $dF$ 71.29929873187304; Newton from that
endpoint collapsed to uniform, `converged_nonuniform=false`). Site
remains **NOTDONE-constructor** throughout. Trajectory identity AM3/AM4
at all 18 shared iterations verified; the cap, priced from the $10\pi$
wall, bought fewer iterations at the higher measured cpu/it (C2 numbers
above).
Adjudication: **NOTDONE (gad cpu_cap at $12\pi$; constructor at site)**,
not KILL — nothing bounds the true $12\pi$ hole $dF$ — and not the
frozen priced-deferral band, which was for a prerequisite pricing above
its windows or an unfixable scaling form desk-side; this lane was
attempted and stopped on cap/restart/constructor. No 3-box spread $S$
exists; $\ln(88.93111974683856/87.61641959266794)=0.014894$ is a two-box
ratio only and is **not** distance-to-bar against 0.025, however
suggestive. No MET, no KILL, 07M does not freeze on this lane. Age 2 in
run 51 (inherits L50-03/L48-13), carries age 3 into run-52 re-score, no
silent roll. Sharpest smaller question: *converge the $12\pi$ hole point
(one box) and only then compute $S$.* Priced next attack (WD_REPORT51,
verified arithmetic): gad continuation from the `ck_am4` checkpoint or a
re-priced cap, $\sim$1300–1600 iterations $\times\sim2.75$ cpu-s/it
$\approx3600$–$4400$ cpu-s — more than one 1.75 h-usable window at this
rate unless checkpoint-resume across windows is frozen in advance;
alternative string/constrained-Newton saddle search. Any of these needs
a newly frozen amendment plus a recorded window decision; none is
claimed here. PS-R51-4 H scope: still open, blocks any unscoped L51-05
MET and any 05+06+07 independence language (see propositions).

### L51-06 — three legs banded separately
Bank core: $d=4$, $L_i=8\pi$, $N_i=48$, $V=(8\pi)^4=398987.637$ printed
where consumed; agenda $(8\pi)^3$ and $L^3/2$, $L^4/2$ values confirmed
not the box and not quotable (duet-1/E-3 confirmed at desk, credit to the
desk check). Operator labels settled via D51-X1 (below).
**Leg N: MET, C/I1.** $\Theta=0.25$ fitted-labelled (free bath parameter,
not derived — no derived-value band exists); $\Theta/\lambda_p=115.54$
in $u$-coordinate, RMS variance $\Theta/(\lambda_p V)\approx2.89\times
10^{-4}\ll1$ with $V$ printed, so the thermally-soft reading suggested
by the literal 115.54 flips; grid variation M=32 vs M=24 is $-0.31\%$,
inside the frozen 10% bar by a factor $\sim32$ (M=16 correctly ruled not
band-eligible). Unit-norm-as-field-amplitude convention was desk-killed
and repaired before heavy spend; the repaired convention is what is MET.
**Leg $\Theta_c$: MET-freezable-with-price (protocol only), C/I1.**
Protocol names ordered init + upward sweep (PS-R51-7), two-initialisation
check run: disagreement $0.060<0.10$ tolerance, no hysteresis flag at
$\Theta=0.25$ under the AM1 scheme, **both initialisations melted**
($A/A_0\sim0.14$–$0.22$, crossing below 0.25 in these units). The curve
itself was not run and no $\Theta_c$ value is adjudicated; raw
$\Theta_c$ is permanently non-discriminating and carries no identity
language. Price attached per agenda ($\sim6$ bisections/$\eta$ $\times$
seeds $\times$ $\eta$ grid, sequential stopping).
**Prefactor: KILL by pricing under the plain coupled SLQ design, C/I1.**
12 probes, $\Theta\cdot$diff mean $-2.418$, SEM $2.897$ vs the frozen
0.02 resolution target: SEM ratio 144.86, $\sim2.5\times10^5$ probes by
$1/\sqrt{n}$ scaling (C1 applied; do not quote $\sim2\times10^6$
forward). No prefactor number is quoted and the $0.1373$ vs $0.0867$
ordering is undecided. The kill is scoped to the plain design;
Fourier-preconditioned SLQ is the named next attack, not run, and needs
its own freeze. (First SLQ attempt's wrong bond object was caught,
killed, logged, and corrected with in-script assertions — recorded, not
hidden; deflation negatives hole 1 / bond 4 match record indices.)

### L51-07 / L51-07H — RETURNS PASS; heavy decisive-negative-scoped
Desk: RETURNS PASS 8/8 by script count — centroid phase moved (0.9464)
while norm/mean/shell phases held; the L50-04 exact-torus-roll signature
is absent; right object by the frozen vector. Hard expiry not triggered;
07H correctly unblocked. (v1 OOM was a NOTDONE-class implementation
failure, not a RETURNS fail; v2 same constructor/criteria.)
Heavy, grader's call: **DECISIVE-NEGATIVE-SCOPED, C/I1** — not NOTDONE.
Reasons: the frozen negative branch is "none found within the frozen
search", and the frozen search (one warm seed, centroid axis0 0.9464,
rung-1 Newton, rung-2 gad, Newton-after-gad) ran to completion rc0
inside its frozen caps; both Newton branches returned to the hole
centring (final centroid 0.00692, $dF=87.61642646873682$ vs hole
87.61641959266794, $+6.9\times10^{-6}$, dist-to-hole Frobenius 1.346,
`phase_distinct=false`, `distinct_candidate=false`, `below_hole=false`).
The residual floor (final rel $3.86\times10^{-7}$, rung-1 plateau
$3.46\times10^{-7}$) and the gad cap (plateau $dF\sim87.638$,
rel $\sim5.9\times10^{-5}$ at cpu_cap 1500, untyped path candidate, no
index certificate) are **scope limits**, recorded as such: this is not a
proof that no off-centre index-1 point exists, not an exclusion beyond
this seed/ladder, and no stationary distinct candidate was certified.
Converting it to NOTDONE would rewrite the frozen band to demand an
exhaustive converged search the freeze never priced. Governance for 07M
planning rests on hole/bond on this evidence; reopen on a new
constructor/seed class. Age 2.

### L51-08 — predicate PASS, rep AGREE, agreement upgrades nothing
Predicate plants 8/8 PASS including clustered near-zero Goldstone and the
PS-R51-6 rotated-subspace plant; predicate carries principal-angle
$\le0.10$ rad, so count agreement is never quoted as eigenspace
agreement. First rep (eoee, hole, A-operator,
$\sigma=-1.8921191191855627\times10^{-4}$): LOBPCG / shift-invert /
contour all count 0, nearest $\lambda$ 0.00010110176, residuals
$\le1.5\times10^{-7}$, angles $\le5.4\times10^{-7}$ rad. Adjudicated
**PASS/AGREE scoped to this one rep, C/I1**; per the frozen band,
agreement upgrades nothing — no engine-independence wording beyond the
one rep, G-D3a wording unchanged (SATISFIES-SCOPED C/I1, premises
carried). Age 2.

### M51-10 (unscored) and D51-X1 (unscored) — dispositions, no grade inflation
M51-10 accepted as filed, I1, unscored: filed $P$ separates decisive
from non-decisive pooled (AUC 0.833, exact permutation $p=0.0034$,
$n=23$ runs 49+50) so $P$-based **ordinal** sequencing does not die; but
run 49 alone is weak (0.667), the separation is partly mechanical (cost
in the denominator; heavy outcomes capacity-censored), within-heavy
sequencing — the actual drop-order use — is not validated, band
probabilities carry no skill beyond base rates (pooled Brier 0.664 vs
uniform 0.667, log 1.118 worse than uniform 1.099; low band
under-predicted $\sim0.13$, $E[m]$ $\sim11\%$ optimistic), and the 0.01
threshold has never bitten and is untested as a gate. Cardinal use of
$P$ is not licensed; threshold stays 0.01 provisional/uncalibrated, no
change recommended on this evidence. Recommendations (re-denominate low
band toward $\sim0.30$, score sub-legs separately, record realised
band/decisive/age in adjudication tables — done above) go to the
methodologist for run 52; nothing applied here.
D51-X1 accepted as filed, I1, unscored: **no item bears-on-recount** on
the local record searched; recount unchanged. $\theta_0$ settled:
$0.0021637$ is operator $A$ (run-47 Ritz), $0.0029636957$ is operator $B$
(run-48 stage-1 Ritz, oeee) — "spectral gap 0.00296" for $A$ is not
licensed wording. Unrounded $r_0$ table filed; margin wording debt
flagged (record min margin 110.962, eoee sector, not 111.25; scope
unaffected). Cannot-decide items (D02 law/$\Phi_4$, C02, C01/H1c, C03,
truth of GEN/Wang–Huang–Liu/C15 and the Theorem R items) remain
UNVERIFIED audit debts, citable only with filing + UNVERIFIED label;
C02-H2a/H2b and C15-$S$ namespace collisions are binding citation
warnings. Duet grades remain claimed I1 UNVERIFIED. No grade moves.

### Process ruling: missed W-A, capacity shift, FP6
W-A (original clock 14–16Z) was **missed by dispatch omission**: no
agent dispatched, no lock taken, nothing ran, no WINDOWS51 entry at the
time. That is a process failure, recorded as a gap with no readings
reconstructed; it is **not NOTDONE for any lane** and nothing about any
lane may be inferred from it. The capacity shift (W-label table moved
one run window, CAPACITY_REPLAN51) is **accepted** as a process ruling:
the frozen shift clause names launch/freeze slips and this was a dispatch
slip of the heavy start, but the reading preserved every frozen lane,
cap, drop order, and trigger, touched no wave window, and cost time
only; the alternative would have dropped lanes for an operations miss
the plan never priced. No second silent shift occurred; W-D was claimed
by recorded decision at 03:13Z, before W-C ended, for L51-05 $12\pi$
only, and its remainder was released in writing. **FP6 repetition test
satisfied**: adjudication is after the last claimed heavy window
(W-D ended 08:00Z; grader spawned 08:01Z), not before the first claimed
window and not before the last. Check 4 operated: distinct spot-check
verifier spawned after heavy verdicts landed (06:33Z, after W-D closed
06:29Z), filed 06:37Z, plant-validated 2/2 at I1 same-model strength for
the arithmetic/grep checks actually run — it validates record/arithmetic
consistency, not the underlying computations or desk derivations. Gate
budget statement: **6/10 active, 4 free, unchanged** — checks (1)
preregistration freeze, (2) computation gate, (3) witness rule, (4)
separated hands, (5) FP close review, (6) pattern-seeker disposition; no
new check added, none retired; H-gates sit inside checks 1/5/6 and are
not counted.

## Pattern-seeker dispositions (every proposition)

Open-H check first: no adjudicated MET above violates an open H.
PS-R51-1's H is discharged at design level before L51-01 MET(a)-in-form;
PS-R51-2/3 H-gates blocked MET-substance/MET-positive and both verdicts
are KILL regardless; PS-R51-4's H remains open and **no L51-05 MET is
adjudicated** (NOTDONE), and 05+06+07 are nowhere quoted as independent
confirmations.

| Prop | Class/target | Disposition | Target-leg answer cited | Kill test | H-gate status |
|---|---|---|---|---|---|
| PS-R51-1 curvature/fold | H / L51-01 | **KILL (scoped to stated-model box)**; full-solver repeat registered as compute-freeze condition | REPORT_5101 ADOPT-AND-TEST, max deviation 0.023 tol units $\ll1$ | Run (desk) | **Discharged at design level**; blocks unqualified codim claim / compute without repeat, not MET(a)-in-form |
| PS-R51-2 discrete $\ne$ continuous | H / L51-04C (+04S) | **REGISTER** as standing wording rule (confirmed) | REPORT_5104C §5 + REPORT_5104S §4: exactly 4 translation zero modes, no discrete label beyond $\psi\mapsto-\psi$ | Run (desk census) | **Discharged**; no MET claimed, verdicts KILL |
| PS-R51-3 invariance projects $\theta$ | H / L51-02 | **REGISTER** as third kill route (confirmed) | REPORT_5102 §4: antisymmetric invariant dim 0, symmetric dim 1 (identity form) | Run (exact projection) | **Discharged**; verdict KILL regardless |
| PS-R51-4 commensurability systematic | H / L51-05 (06/07) | **REGISTER, still blocking** | REPORT_5105 + PS_ANSWERS: $L/\pi=8,10,12$ single class, $q^*=q_0$ forced; confirmed in part | Run (desk tabulation); proposition not killed | **Still blocking** unscoped L51-05 MET and 05+06+07 independence language; strained-box mitigation frozen but not executed ($17\pi/2$ not used, recorded) |
| PS-R51-5 observable-map cell | M / L51-03 | **REGISTER** as class 8, explicit open | REPORT_5103 type-matrix; reduction attempted, rejected (asserted F-fields); owner P1-to-scope + kill test | Run in form (matrix/reduction) | n/a (M) |
| PS-R51-6 count $\ne$ subspace | M / L51-08 | **REGISTER** as standing predicate requirement (confirmed, mitigated) | REPORT_5108: rotated plant (0.5 rad) flagged DISAGREE(subspace); angle $\le0.10$ rad in predicate | Run (synthetic plant) | n/a (M) |
| PS-R51-7 $\Theta_c$ hysteresis | M / L51-06 $\Theta_c$ | **REGISTER** protocol requirement; one-point test negative, general claim not killed | REPORT_5106 + WB: ordered init + upward sweep named; two-start disagreement 0.060 < 0.10, both melted | Run (two-start, one $\eta$/$\Theta$ point, AM1 scheme) | n/a (M) |
| PS-R51-8 calibration confound | M / M51-10 | **KILL strong form (scoped to sample)**; age stratum **PARKED** as data gap | REPORT_M5110 addendum: desk AUC 0.794, heavy 0.900, pooled 0.833; age uncoded in past adjudications, not runnable | Run (within-stratum); age split not run, reason recorded | n/a (M) |

Reasons in brief: PS-R51-1's effect is negligible in the stated model
but the box-qualification it forced is permanent wording, hence kill
scoped, condition carried. PS-R51-2/3/5/6 are confirmed and adopted —
register, not kill; killing a confirmed proposition would misstate the
record. PS-R51-4 is confirmed in part and its mitigation was not
executed, so it cannot be discharged or parked-with-reason while a
future L51-05 MET is contemplated; it stays registered and blocking
exactly what it blocks, nothing more. PS-R51-7's test is one point under
one scheme with both starts melted — enough to freeze the protocol
wording, not to kill hysteresis generally. PS-R51-8's strong form fails
on this sample; the weaker qualification (heavy stratum too
small/censored to validate within-heavy sequencing) stands, and the age
stratum is parked until adjudication tables code age (started above).

### NO-substance recount vs NOVELTY_TAGS51 (no retro re-scoring)
Tags at filing stand: **NO-total 6** (PS-R51-1, 4, 5, 6, 7, 8),
**AR-total 2** (PS-R51-2, 3). AR propositions earn no NO-substance
credit by construction, whatever their value — and both AR items were in
fact confirmed and load-bearing in their KILL verdicts; that is recorded
here so the ledger is not read as "AR = worthless". Substance settled
per NO tag against its filed counterfactual:

| Prop | Substance | Counterfactual check |
|---|---|---|
| PS-R51-1 | **partial-carried** | Wording box-qualified + compute condition added; band unchanged (MET(a)-in-form either way) |
| PS-R51-4 | **partial-carried** | Independence/MET wording scoped in every heavy report; no box changed, no MET existed to block (NOTDONE on cap/constructor) |
| PS-R51-5 | **full** | Cell added as class 8 with owner + kill test rather than reduced; enumeration content differs |
| PS-R51-6 | **full** | Predicate/RETURNS changed before heavy spend (angle quantity + rotated plant); rep wording carries subspace agreement |
| PS-R51-7 | **partial-carried** | Protocol text changed (branch/direction named, two-start check); test negative, no disagreement found |
| PS-R51-8 | **partial-carried** | Conclusion wording gained within-stratum qualification; headline verdict unchanged |

Signed-ledger counts, as far as the record allows and with no invented
weights: **credits — full 2, partial-carried 4, no-substance 0** (of
NO-total 6); **register entries carried forward — PS-R51-2, 3, 4, 5, 6,
7** (standing rules/opens); **debits carried — PS-R51-4 H still open
(blocks unscoped L51-05 MET), PS-R51-1 full-solver repeat owed before
any compute, PS-R51-8 age stratum unrun**. Debits are not netted against
credits; no net score is claimed. Advance expectation at filing
(NO-substance $\le$ half of NO-total; AR $\ge$ NO) is recorded, not
revised: AR $\ge$ NO already missed at filing (2 vs 6); NO-substance
$\le3$ holds on a full-only count (2) and fails on an any-substance
count (6) — the expectation did not define partial, so both readings are
stated and neither is retro-fitted. FP7: run-50 9/9 acceptance is not
cited as validation of anything here.

## Recount, invariants, obstruction ages, park expiries carried
Recount **90/45/27/14/4 unchanged**; no lane closed a gap or moved the
recount. G-D3 OPEN; G-D3a SATISFIES-SCOPED C/I1 only (margin wording
110.962 henceforth). Identity "candidate"; $\Theta$ free bath parameter
fitted-labelled; raw $\Theta_c$ non-discriminating; $E_6$ a label.
Carried: **FP2** park-with-reopen, **expiry run-52 close**; $\sigma$ slab
(L50-08) and connectivity (L50-11, **age 2 confirmed** per E-5a — the
"Age 1" in REPORT_5011 was a lane-local undercount; park/expiry
unchanged, no silent roll) queued not in run, **expiry run-52 close**;
L51-05 obstruction age 2 → 3 at run-52 re-score; L51-04C/04S age 2 with
successor/primitive questions open, neither branch parked; L51-01
compression blocked on the absent a-priori tuple; plain-SLQ prefactor
design killed, Fourier-preconditioned successor unfrozen; class 8 and
classes 4–7, 9 explicit opens. Gate budget 6/10. H-gates FP1+FP10 not
met in substance (L51-01), FP6 satisfied this run, FP7 honoured in the
recount above.

## What remains open / next-run priority inputs (not a launch)
1. **L51-05 $12\pi$ completion** — gad continuation from `ck_am4` with
   checkpoint-resume across windows frozen in advance, or
   string/constrained-Newton; priced 3600–4400 cpu-s at measured rates;
   decide the PS-R51-4 strained-box question ($17\pi/2$ or another
   commensurability class) **before** spending, since an unscoped MET is
   H-blocked without it. Site constructor is a separate named debt.
2. **Identity compression decision** — produce an a-priori tuple or
   record its absence and re-aim; full-solver curvature + 2-point
   $\mathcal R$ tests only inside a compute freeze that the tuple
   justifies. ToE text stays unrouted until the FP1+FP10 gate is met in
   substance or codim-0 is recorded.
3. **Internal-space primitives** — (C) successor ABSTAIN question and
   substrate primitive statement, each with freedom count and kill test;
   neither parks; class-8 observable-map scoping and owners for classes
   4–7, 9.
4. **Prefactor** — Fourier-preconditioned SLQ freeze with variance target
   0.02 and probe pricing from measured variance; plain design is dead.
5. **$\Theta_c$ curve** — only as labelled phenomenology under the frozen
   protocol, priced grid; raw curve non-discriminating regardless.
6. **Method** — M51-10 recommendations to the methodologist (low-band
   re-denomination, sub-leg scoring, realised-band/decisive/age coding
   in adjudication tables); D51-X1 cannot-decide source texts owed
   before any citation as established.

Next step in this run is PAUSED for the first-principles review through
main chat. No close, merge, delete, backup, Drive write, or message is
authorised by this adjudication.
