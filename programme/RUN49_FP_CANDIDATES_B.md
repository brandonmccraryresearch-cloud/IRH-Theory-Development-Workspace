# CANDIDATES_B — IRH run-49 FP close review, object-hypothesizer B (formal/computational)

Grade **I1** throughout; proposals D/I1, desk arithmetic C/I1 at most
(quick checks: Python 3, threads pinned 1, exit 0; no heavy lock).
Worked **alone** — parallel hypothesizer, stripper and pattern-seeker
outputs not read. Adjudicated run-49 results taken as given: recount
**90/45/27/14/4** unchanged, **G-D3 OPEN**, G-D3a SATISFIES-SCOPED
C/I1 at the e4 hole (never a certified saddle unscoped, never
rigorous), FP2 NOTDONE PARKED; bond index 4 (3+1) under the EXP-4901
criterion, competitor stationary index-2 saddle at centre, criterion
margin $\ge30$ filed with rigorous upgrade DECLINED, off-centring
PARKED, prefactor/fluctuation ABSTAIN, sigma PARK-WITH-REOPEN,
exponent-0 freeze filed with 07M parked on governance. No verdict,
grade or recount is changed by anything below. Brandon's fork answers
(2026-12-13) are treated as binding direction: T1 **and** T2–T5;
reading (C) **and** substrate change, neither parked; gauge ordering
delegated ("figure it out"); noise value **and** $\Theta_c(\eta)$
curve; identity question (A-11) a critical standing target.

One desk finding up front, because it conditions lane B49-01: the
EXP-4907 log band $|\ln(\Delta F_2/\Delta F_{e4})|\le0.22$ is derived
in the freeze from a "same-box site-hole spread 5.3%, allowance 4×
that spread rounded". The recorded spread is
$0.4674/87.6164 = 0.53\%$, not $5.3\%$; $4\times$ it is $0.021$, so
the frozen band is $\sim10\times$ wider than its own stated
derivation (C/I1 arithmetic, exit 0). Either a different spread
quantity was meant and is undocumented, or the band carries a
factor-10 slip. This does not change any verdict — 07M is parked —
but no measurement should freeze against $0.22$ until the derivation
is repaired or the wider band is re-justified on purpose.

---

## B49-01 — Exponent-0 band re-derivation and box-dependence measurement

**Idea.** Repair the band before any 07M freeze, in two desk steps
and one cheap compute step: (i) audit the $5.3\%$ figure against the
record (above); (ii) state what the band must discriminate — at an
$\varepsilon_r$ ratio of 2, $|\ln\mathrm{ratio}|\le0.22$ admits
$|c|\le0.317$ in $\Delta F^\ddagger=g(\eta)+c\ln(\varepsilon_r/
\varepsilon_{e4})$, i.e. it cannot distinguish exponent 0 from
exponent $\pm0.3$; at ratio 4 it admits $|c|\le0.159$; (iii) measure
box dependence directly at fixed $\varepsilon_r$ (same hole, second
box class) so the allowance is a measured number, not a multiple of
a mis-stated spread. Choose the $\varepsilon_r$ ratio and band
jointly so the admitted $|c|$ interval is stated in the freeze.

**Why it matters.** A law-shaped subcondition is only as strong as
its band. As frozen, "inside band" is compatible with a substantial
log slope, and the band's derivation contains an apparent factor-10
error — exactly the favourable-direction meta-measurement failure
PS-R48-FP8 warned about, now with a concrete instance.

**Kill test.** Desk: if a documented spread quantity equal to
$5.3\%$ exists in the record, the slip claim dies (band stands, cite
it). Compute: if measured same-$\varepsilon_r$ box spread already
exceeds a repaired band, the same-box-class design dies and 07M
needs a box-extrapolation form or parks.

**Lane sketch.** Desk audit + band re-freeze (◆, $\le$1 h) gating any
07M EXP; optional one-point second-box hole completion priced from
the 07M unit ($4579\,\mathrm{s}\times1.25$ cap class, re-measured
first chunk). *Kill condition:* band cannot be derived from a
measured spread with admitted-$|c|$ stated $\Rightarrow$ 07M does
not freeze; L48-13 finite-size $\lambda_p$ decision is taken
explicitly at the same freeze, not carried. *Chain:* honest band
$\to$ G-D3b first law point discriminates $\to$ T1/T6.

## B49-02 — Criterion-as-code: executable predicate, mutation and refusal audit

**Idea.** Turn the EXP-4901 inheritance criterion (margin $\ge30$,
probe/remainder bars, uncounted-rep proximity, transfer bound,
refusal band 10–30) into a single executable predicate with a test
suite: adjudicated points (hole 111.25 PASS, site 825.38 PASS, bond
202.61 PASS — bond clears the bar by $6.75\times$, hole by
$3.71\times$), the synthetic margin-11 refusal, and systematic
mutations (each bar violated singly; margin swept 5–50; remainder
and proximity bars swept across their thresholds). A second,
independently written implementation must agree on every case.

**Why it matters.** Handoff Q2 asks whether margin $\ge30$ has teeth
or is calibration again. Teeth are a property of the predicate's
behaviour on points not yet seen; that is testable now, desk-side,
without waiting for a consumer to land in the refusal band. It also
converts "criterion filed" from prose into an artefact a verifier can
sample mechanically (the run-49 verifier sampled arithmetic, not
behaviour).

**Kill test.** Any mutation that should refuse but passes, or any
disagreement between the two implementations, kills the criterion
as filed (re-freeze once, per L49-01's own condition). If the
predicate refuses nothing in a swept neighbourhood of adjudicated
points except the one synthetic case, "teeth" is killed as a claim
and the criterion is re-labelled calibration-consistency only.

**Lane sketch.** Desk (◆ $\le$2 h), inside gate 1, no new slot.
*Kill condition:* as above. *Chain:* portable, behaviour-tested
standard $\to$ every future certificate consumer decidable by running
code $\to$ T1/T6 law points routine; refusal-band landing becomes a
recorded event with a pre-committed verdict, which is also the stated
reopen trigger for the declined rigorous upgrade.

## B49-03 — Second-engine completion for the two deciding spectra

**Idea.** Both run-49 deciding spectra rest on one engine each: bond
index 4 on SLQ counts (ARPACK second tool explicitly NOT run,
REPORT_4904), competitor index 2 on LOBPCG after ARPACK-SA failed to
converge in 2001 iterations (NOTDONE chunk, REPORT_4902). Complete
the independence the freezes promised: shift-invert Lanczos (or
contour/FEAST-style counting) on the bond deciding reps (eeee, eoee)
and on the competitor centre Hessian, priced from measured units
(bond count chunks and the 133 s LOBPCG chunk are in the record;
first chunk re-measured).

**Why it matters.** Engine independence was in the L49-04 freeze
design and was dropped for window/cap, with the claim honestly not
made. But the two results now carry programme weight — census
confirmation and competitor typing (wetting-v2-as-frozen killed) —
on single-engine evidence at C/I1. A second engine is the cheapest
grade-relevant purchase available; it is not the declined rigorous
upgrade and does not re-open it.

**Kill test.** Second-engine count/index disagreement on any deciding
rep kills that rep's certificate claim (frozen L49-04 wording already
says so) and re-opens competitor typing if the centre index differs
from 2. Agreement upgrades nothing by itself — it removes a named
single-point-of-failure.

**Lane sketch.** Heavy, one window, unit-priced from record, drop
order: bond eoee (min margin) $\to$ bond eeee $\to$ competitor
centre. *Kill condition:* disagreement as above; first chunk
$>50\%$ over price $\Rightarrow$ recorded re-pricing before chunk 2.
*Chain:* typed competitor + confirmed census on two engines $\to$
P4 re-scope and governance reading rest on checked spectra $\to$ T1.

## B49-04 — Symmetry-broken constructor for off-centring (extraction repair)

**Idea.** L49-05 parked because the displaced droplet breaks the
parity sector and the sector code cannot construct the seed. Build
the missing object properly: a full-grid (or orbit-reduced under the
residual symmetry of the displaced configuration) GAD/Newton
constructor with (i) coarse execution $\le60$ s filed at freeze,
(ii) RETURNS identity via canonical invariants (sorted shell
amplitudes, $\Delta F$, index signature) rather than coordinate
comparison, (iii) unit-class prices measured on a coarse grid before
any production chunk. The constructor is itself the deliverable of
chunk 0; the seed search freezes only after it passes.

**Why it matters.** Governance is inconclusive-with-reason solely
because this object could not be constructed; 07M parked on it.
Extraction failure, not physics, is the binding constraint — the
same failure class as L48-03/06. A reusable symmetry-broken
constructor also serves substrate-change and (C)-construction work
under Brandon's both-paths direction, where displaced/defect
configurations are the native objects.

**Kill test.** Constructor cannot reproduce the known hole/site/bond
points (RETURNS to each, invariants matching record) on the coarse
grid $\Rightarrow$ constructor killed, off-centring stays parked with
signature. Warm-start pricing showing no saving over cold
$\Rightarrow$ re-scope to a single seed or park.

**Lane sketch.** Desk+small first (constructor + coarse RETURNS),
heavy seed only on pass, one-sided wording frozen. *Kill condition:*
a distinct index-1 point below $\Delta F_{hole}=87.6164$ re-aims
G-D3b; return to known points kills those seeds only. *Chain:*
governance decided or honestly bounded $\to$ 07M unparks at the right
object $\to$ T1/T6.

## B49-05 — Index-1 census completeness as a statistical statement

**Idea.** Replace the open-ended "unsearched" governance caveat with
a quantified one: run a deflated multi-seed saddle search (seeds:
hole/site/bond neighbourhoods, displaced droplets from B49-04,
random shell-amplitude perturbations), catalogue distinct index-1
points below a frozen $\Delta F$ ceiling, and report a
capture–recapture / Good–Turing estimate of the unseen mass below
that ceiling, with the estimator's assumptions stated (seed
distribution is a modelling choice, not a fact).

**Why it matters.** "Asymmetric index-1 unsearched" currently has no
size. A bounded statement — unseen index-1 mass below ceiling
estimated at $x$ under stated seed model — is what a rate claim
actually needs, and it converts governance from a binary block into
a priced quantity that can shrink run over run.

**Kill test.** Estimator instability: if doubling seeds moves the
unseen-mass estimate by more than its stated interval, the
statistical framing is killed and governance reverts to
searched-set wording only. Discovery of any new index-1 point below
the hole kills hole-governance immediately (that is the point).

**Lane sketch.** Heavy, chunked by seed batch, each batch a done
marker; ceiling and seed model frozen before batch 1. *Kill
condition:* as above; cap exceeded with estimate unconverged
$\Rightarrow$ report searched set + NOTDONE on completeness, never
an extrapolated claim. *Chain:* governance quantified $\to$ G-D3b
object scope priced $\to$ T1; also the template for completeness
language wherever the programme says "unsearched".

## B49-06 — Prefactor spectra under the frozen prescription, with control

**Idea.** Execute REPORT_4906's frozen prescription instead of
re-deriving it: constrained-Hessian log-det ratio at the hole via
stochastic Lanczos quadrature with translation/negative modes
deflated, tail model matched above $\Lambda\in\{1,1.5,2,3\}$, both
remainders reported — and run the identical pipeline on the $D_4$
crystal control, where the spectrum's low end is already in the
record (index-0 control PASS, REPORT_4902), as a pipeline validation.
Mode-norm convention and $\Theta$-to-$F$ conversion derived in the
freeze, so $\Theta/\lambda_p$ becomes identifiable rather than
asserted (literal 115.54 stands unconverted in the record).

**Why it matters.** Multiplicity alone ($\Theta\ln\sqrt3=0.137$)
exceeds the $0.02$ prefactor-kill line by $\sim7\times$, and the
bond–hole gap is $0.347\Theta$ ($e^{-0.347}=0.707$): rate ordering
cannot be read off $\Delta F$ until the prefactor is a number.
PS-R48-FP5 (thermal softness) also cannot be killed or confirmed
while the conversion is unidentifiable.

**Kill test.** $|\Theta\ln\mathrm{ratio}|<0.02$ kills the prefactor
lane ($\Delta F$ ordering governs, multiplicity notwithstanding —
that would itself be a finding). Control-pipeline failure (known
low spectrum not reproduced) kills the measurement, not the lane.
Converted $\Theta/\lambda_p\ll1$ with gaps $\gg\Theta$ kills FP5.

**Lane sketch.** Heavy, one box, spectra shared with B49-07 where
possible; unit prices from count-chunk record. *Kill condition:* as
above; tail-model remainder dominating the ratio at all $\Lambda$
$\Rightarrow$ ABSTAIN with divergence named. *Chain:* rate stated in
rate units $\to$ G-D3b form settled (FP5 gate) $\to$ T1, and
$\Theta_c(\eta)$ inherits the correct object (Brandon: both noise
value and curve).

## B49-07 — Fluctuation remainder: cross term + one-box spectra, renormalisation as root-find

**Idea.** REPORT_4908 abstained because counterterm coefficient,
PS-R48-3 cross term and spectra are all absent. Compute them as one
designed unit: cross term on the saved minimiser ($\le30$ CPU-min
class), one-box Hessian spectra for both crystals at
$\eta=0.620988$, $\Lambda=1.5,2,3$, variants V1/V2 reported
separately — with the renormalisation condition (wedge edges pinned)
implemented as an explicit root-find on the counterterm, so "pinned"
is a solved equation with a residual, not a prescription in prose.
Note the competitor is now typed index-2 saddle: the fluctuation
question must be re-posed for the constrained/saddle object actually
quoted, and the freeze must say which object the remainder corrects.

**Why it matters.** The band $2\times10^{-4}$–$1.9\times10^{-3}$ is
$0.75$–$7.1\times$ gap/10 — it straddles the decision line, so the
caveat is live. L48-04 and L48-09 still travel alone. And post-typing,
part of the original question may be void: fluctuations around a
saddle competitor are a different computation from fluctuations
around a phase.

**Kill test.** Subtracted remainder $\ll$ gap/10 at $\Theta=0.25$
kills the caveat under the renormalised reading (both variants).
Remainder still straddling after counterterm + cross term kills the
desk route; compute freezes only with convergence kill lines.
Root-find failure (no counterterm pins both edges) kills the
renormalised-$\eta$ prescription as stated — a substantive result.

**Lane sketch.** Desk design + small/heavy chunks, unit-class priced.
*Kill condition:* as above; non-convergence = ABSTAIN with divergence
named. *Chain:* P4 ordering at operating noise settled for the typed
object $\to$ T1 scope; fork (c) sharpened for both-paths work.

## B49-08 — Sigma object: distortion as a measured constraint, extrapolation validated on planted data

**Idea.** Two formal repairs to the parked sigma gate. (i) Make
"vanishing distortion" executable: define distortion as a normed
functional of the slab profile (e.g. $w$-moment deviation from the
equal-$\omega$ reference), impose it as an explicit constraint with
measured value at each $L_n$, and report $\sigma$ as a function of
the constraint level — the object becomes a curve with a stated
limit, not a point with an unmeasured coefficient. (ii) Validate the
extrapolation model on synthetic series with planted
$\sigma_\infty$ (including the recorded $0.206/0.126/0.049$ shape):
an estimator that cannot recover planted values within its stated
interval on synthetic data may not be applied to real data. Current
extrapolations ($-0.00624$ linear, $-0.18229$ quadratic, threshold
$0.005519$; spread $\approx32\times$ threshold) are undecided by
construction until then.

**Why it matters.** Sigma/wetting is parked on identifiability, and
the competitor typing killed wetting-v2-as-frozen: any successor
object (ghost-phase finite layer, core–shell) will need the same
machinery. Planted-data validation is the cheapest honesty device
available and the programme already uses plants elsewhere.

**Kill test.** No constraint level at which distortion $\to0$ with
$\sigma$ stabilising $\Rightarrow$ sigma object killed in this form,
park stands with reason. Estimator failing planted recovery kills
the extrapolation route regardless of the real series.

**Lane sketch.** Desk (◆) estimator validation first; constrained
slab compute only on pass, unit-class priced, PS-R48-2 one-sided
wording. *Kill condition:* as above; assembled cap $>6$ CPU-h
$\Rightarrow$ park-with-reopen. *Chain:* interface object decided
one-sided or honestly dead $\to$ G-D3 object confirmed/re-aimed
$\to$ T1/T6.

## B49-09 — Extraction gate: prospective blinded trial with lane-intent field

**Idea.** Run-49 retrospective evidence is weak by its own report
(4 EXPs, same-hand, non-blind; 4809 a false-positive candidate
because the lane was honestly desk-scoped). Make run 50 the
prospective trial: every freeze carries constructor output + lever
check + unit prices **and a lane-intent field** (decisive / desk-
scoped / exploratory — PS-R49-6), flag/no-flag recorded by a hand
other than the check author, blind to lane outcome, with
false-positive defined relative to intent. Pre-register the scoring:
flag rate on decisive lanes, false-positive rate on desk-scoped
lanes, and the ceremony kill line, before the first run-50 freeze.

**Why it matters.** The gate is now load-bearing in freeze discipline
but validated only retrospectively on the failures it was designed
from. A prospective trial is the difference between a rule and a
ritual, and it prices the gate's cost in false positives — which
matters more now that both-paths direction doubles the lane surface.

**Kill test.** Pre-registered: flags on $\ge$1/3 of desk-scoped lanes
or zero flags on decisive lanes that later die at extraction
$\Rightarrow$ gate re-frozen once or killed as ceremony. Inter-rater
disagreement above the frozen rate kills the check wording, not the
principle.

**Lane sketch.** Methodologist, desk, inside check 1, no new slot.
*Kill condition:* as above. *Chain:* freeze quality measured
prospectively $\to$ lane slots stop dying at extraction across both
fork paths $\to$ pace, all tiers.

## B49-10 — Provenance enforcement by wrapper, not vigilance

**Idea.** Run-48 chunk logs: interpreter/scipy printed 0/75 sampled.
Run-49: pin probe PASS but wrapper printed system python and scipy
version absent from chunk logs (disclosed, REPORT_4904). Replace
discipline with mechanism: a single chunk-wrapper that refuses to
launch unless it can stamp interpreter path+version, scipy version,
code/input shas, pin probe result and seed into the chunk log header,
and a log-audit script that fails the packet if any chunk log lacks
the header. Replay test: re-run one recorded chunk through the
wrapper and diff outputs.

**Why it matters.** Provenance is the binding error mode (FP9), and
two consecutive runs show prose requirements failing in the same
place. This is the B-10 fingerprint idea reduced to the part that
can be enforced mechanically today, without waiting for full pin
automation.

**Kill test.** Replay mismatch kills the wrapper (manual re-pins
stand). Any run-50 chunk log without a complete header that reaches
adjudication kills the enforcement claim — the audit script, not the
author, must catch it.

**Lane sketch.** Desk tooling (◆ $\le$1.5 h), methodologist-owned, no
gate slot. *Kill condition:* as above. *Chain:* quotability and
replayability by construction $\to$ grade integrity, all tiers;
also the precondition for any future second-engine or external
verification to mean anything.

## B49-11 — A-11 identity quantity as a computational identifiability scan

**Idea.** Brandon: the identity question is critical and ours to
answer. Formalise it as identifiability: take a generic $D_4$
phase-field-crystal family with its tunable parameters, compute a
vector of dimensionless observables the programme already quotes
(wedge edges in $\eta$, $S=\tau^2/q_4=64/141$ analogues, gap ratios,
$\Theta_c(\eta)$ shape, saddle index pattern, barrier scaling
exponent), and scan which observables the generic family can match
simultaneously by tuning and which it cannot. A primitive
distinguishing quantity is, operationally, an observable (or
combination) outside the generic family's reachable set at the
programme's measured precision — or the scan shows the reachable set
covers everything, which is the honest concession with evidence.
Run the same scan for the substrate-change path's candidate
primitives, so both paths are scored on one instrument.

**Why it matters.** Every law point so far (exponent-0 included) is
shared with generic PFC, as the record itself notes. Without a
discriminator, T1 refinement and T2–T5 feasibility — both now
pursued — cannot distinguish "IRH" from "a $D_4$ PFC with good
bookkeeping". The scan turns A-11 from a slogan into a computation
with a kill condition, and gives the ToE stopping criterion a
measurable form: if the reachable set covers all quoted observables
at achievable precision after a frozen scan budget, the identity
claim stops there.

**Kill test.** Generic family matches the full observable vector
within stated precision $\Rightarrow$ candidate discriminators
killed, concession recorded with the scan as evidence. Scan
non-convergence / reachable-set boundary unresolved at cap
$\Rightarrow$ ABSTAIN with the unresolved observable named, not a
claim either way.

**Lane sketch.** Desk design (observable vector + generic family
parametrisation frozen first), then chunked scan, unit-priced;
pattern-seeker propositions feed candidate observables. *Kill
condition:* as above. *Chain:* discriminator found $\to$ IRH
identity stated as a measurable quantity, both fork paths inherit a
target $\to$ all tiers; none found $\to$ ToE kill criterion fires
honestly instead of drifting.

## B49-12 — Noise value and $\Theta_c(\eta)$ curve as one continuation computation; gauge ordering decided by a finite holonomy computation

**Idea.** Brandon: both noise value and curve; gauge ordering
delegated. (i) Design $\Theta_c(\eta)$ as numerical continuation
from the operating point, with the noise value as the curve's value
at the physical $\eta$ under both $\psi$ readings (V1/V2 separate),
step-size and turning-point handling frozen, each curve point a
resumable chunk with the B49-06/B49-07 spectra reused where the
object coincides. (ii) Decide U(1) vs non-abelian vs K-B4a-first by
the cheapest decisive computation the record supports: finite
holonomy/commutator of defect transports in the $D_4$ substrate
model (K-B4c territory, frozen naming what it adds beyond the stated
answer — abelian dislocations, finite holonomy), with exact rational
arithmetic where the group is finite, second engine on the group
computation.

**Why it matters.** "Do both" and "figure it out" need designs, not
enthusiasm: continuation makes the curve and the value one
computation with shared pricing, and the gauge question should be
settled by a finite checkable computation before either reading (C)
construction or substrate change spends on gauge structure.

**Kill test.** Continuation failing to close (turning point /
hysteresis unresolved at cap) kills the curve-as-designed; report
the value point only, with the obstruction named. Holonomy
computation showing the commutator trivial/nontrivial decides the
ordering; if the model cannot state defect transport exactly, the
computation is killed at extraction (B49-09 gate applies) and K-B4a
premises become the first lane instead — that fallback is the
decision, recorded either way.

**Lane sketch.** Desk design both halves; compute chunked, unit
prices measured first chunk. *Kill condition:* as above. *Chain:*
$\Theta_c(\eta)$ + noise value $\to$ T6 curve with stated object,
fork (c) decided on evidence; gauge ordering $\to$ T2–T5 feasibility
and both substrate paths inherit a settled input.

---

## Sharpest three (author's ranking, for the killer)

1. **B49-01** — the band derivation appears to contain a factor-10
   slip and admits $|c|\le0.317$ at ratio 2; cheapest possible fix
   to the programme's next law point.
2. **B49-11** — A-11 as identifiability scan: the only candidate that
   can produce, or honestly kill, the identity quantity Brandon
   named critical.
3. **B49-04 + B49-05** — constructor repair then quantified census:
   governance is blocked by extraction, and this unblocks it with a
   sized caveat instead of a binary one.

*Not proposed, deliberately:* re-buying the declined rigorous upgrade
(decision recorded, reopen trigger named — B49-02 makes the trigger
mechanical); deterministic completeness routes already priced dead;
wetting-v2-as-frozen (killed by typing); any lane that parks reading
(C) or substrate change (Brandon's direction forbids it).
