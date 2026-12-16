# CANDIDATES_B — IRH run-50 FP review, object-hypothesizer B (formal/computational)

Worked alone; parallel hypothesizer, assumption-stripper and
pattern-seeker outputs not read. Inputs: multi-agent-first-principles
SKILL.md, run50 `coord/fp/FP_HANDOFF.md`, `coord/AGENDA50.md`,
`coord/FREEZE50.md`, `coord/DISPOSITIONS.md`, `adj/ADJUDICATION.md`,
`adj/VERIFIER.md`, `exp/REPORT_5001..5013`,
`coord/EXTRACTION_TRIAL50.md`, run49 `coord/fp/FP_REVIEW.md` §7–§9,
`run49/coord/FORK_ANSWERS_BRANDON_2026-12-13.md` (both / both /
delegated / both / identity critical — binding).

Adjudicated results taken as given: recount **90/45/27/14/4**
unchanged, no gap closed; **G-D3 OPEN**; G-D3a SATISFIES-SCOPED C/I1
at the e4 hole under margin-10 + probabilistic count, never a
certified saddle unscoped, never rigorous; **FP2 NOTDONE PARKED**.
No heavy chunk launched in run 50 (16–18Z wave window,
MemAvailable $\sim$1.08 GB $<$ 2700 MB memwait gate); codimension
compute unrun (design only). All candidates D/I1 proposals; desk
arithmetic C/I1 at most (Python, threads pinned 1, exit 0, no heavy
lock). No verdict, grade or recount changed by anything below.

Desk checks run for this file (exit 0): heavy lock caps from
AGENDA50 sum to $1.05+0.625+0.938+0.625 = 3.238$ h against a 2 h
run window; nominal codimension $6-4=2$, static-only $6-3=3$;
wedge ratio $0.69135/0.56716 = 1.2190$; $\Theta\ln\sqrt3 = 0.1373$;
gap$/\Theta = 0.3468$; extraction-trial detection probabilities
below.

---

## B50-01 — The held-out vector is contaminated: $S$ and the wedge ratio are functions of the fit subset

**Idea.** REPORT_5006 freezes fit subset $(\eta_-,\eta_+,S)$ and
held-out $V=(R,\text{indices }(1,4,5),\text{eig ratio }9.162,
\text{wedge ratio }1.2190, S=0.4539, \text{gap}/\Theta=0.3468)$,
then amends: fit $\ge4$ observables, predict $\ge2$. But $S$ appears
on both sides, and wedge ratio $=\eta_+/\eta_-$ is determined by the
fit subset exactly. Two of the six "held-out" entries are therefore
not held out under any fit that uses the named subset; the genuinely
independent continuous held-out content is three numbers
($R$, eig ratio, gap$/\Theta$) plus a discrete index vector. The
advertised codimension $6-4=2$ is not the operative number in
either direction (see B50-02), and a fit could "predict" $S$ and the
wedge ratio within tolerance by construction, manufacturing a
codimension-$>0$ reading — or masking one — depending on which
entries miss.

**Why it matters.** Identity now rests entirely on this design
(L50-02 and L50-09 both killed). A contaminated held-out set is
exactly the rigging failure FP49 lane 6 and PS-R50-1 were meant to
exclude, and it is cheaper to fix on paper than after compute.

**Kill test (desk, $\le$1 h).** Re-issue the design with a partition
of observables into fit set $F$ and held-out set $H$ such that no
entry of $H$ is an algebraic function of $F$ under the $G_K$
parametrisation, with the dependency graph printed. If no such
partition with $|H|-|F\text{-dof}|\ge1$ exists from banked
observables, the codimension test as designed is undecidable and
must acquire a new observable (B50-03) before compute freezes.

**Lane sketch.** IDENTITY-DESIGN-REPAIR (desk, gates codimension
compute): dependency graph, clean partition, tolerances re-stated
per independent entry. *Kill:* clean partition impossible from
banked observables $\Rightarrow$ codimension compute does not
freeze; identity rests on 12/13 internal space, recorded. *Chain:*
clean test $\to$ A-11 decidable in form $\to$ T1 content / fork
discriminator.

## B50-02 — $K=4$ is miscounted both ways: $k_4$ is dynamics-only, indices are discrete

**Idea.** Of the four $G_K$ coefficients, $k_4$ (mobility/inertia
ratio) enters dynamics only, while every entry of $V$ is static.
For the static test the effective family dimension is $K_{stat}=3$,
so nominal codimension is $6-3=3$, not 2 — $K=4$ makes the test
look weaker (more generic freedom) than it is, i.e. conservative
for identity but dishonest as accounting, and a fit optimiser will
waste a dimension on a parameter that cannot move any residual.
Conversely the index vector $(1,4,5)$ is discrete: it contributes
no continuous codimension, only a pass/fail stratum condition, so
counting it as one of six continuous observables overstates
codimension. Net honest statement: 3 independent continuous
held-out numbers (B50-01) against $K_{stat}=3$ static coefficients
fit on $\ge$3 independent fit observables — codimension could be
exactly 0, i.e. the test may be *saturated*, decidable only through
the discrete stratum and tolerance geometry. Also unexhibited:
"scaling removes 2 combinations (asserted, F-fields)" — the dof
count itself rests on an unprinted scaling argument.

**Why it matters.** FP_HANDOFF Q1 asks whether $G_K$ $K=4$ is honest
or rigged. Answer from counting alone: neither — it is
mis-denominated, and the saturation question is the real one. A
saturated test that "passes" proves nothing; one that fails at
tolerance proves only tolerance choice.

**Kill test (desk).** Exhibit (i) the scaling reduction with printed
transformation, (ii) the Jacobian rank of the observable map
$k\mapsto V$ at a generic $G_K$ point in an amplitude-model
realisation (desk model, not full field), (iii) effective
codimension $=\dim H - \mathrm{rank}$. If effective codimension
$=0$, kill the compute freeze until a genuinely new held-out
observable is added.

**Lane sketch.** CODIMENSION-ACCOUNTING (desk, merged with B50-01
freeze): rank exhibit + saturation verdict. *Kill:* rank saturates
$H$ $\Rightarrow$ no compute; design returns for new observable.
*Chain:* honest codimension $\ge1$ $\to$ compute worth its price
$\to$ A-11.

## B50-03 — Buy one new held-out observable from the banked spectra instead of more fit freedom

**Idea.** If B50-01/02 show saturation, the cheapest repair is not a
bigger $K$ debate but one more independent observable already
implied by banked objects: e.g. a second eig ratio at bond/site,
pinning-mode ratio $\lambda_p^{site}/\lambda_p^{hole}$, or
$\Theta$-scaled prefactor log-det ratio once the spectra bank
exists. Each is a number generic $G_K$ must predict after fitting
statics, none is a function of $(\eta_-,\eta_+,S)$.

**Why it matters.** Converts identity from a counting argument that
can be saturated into an overdetermined one, at desk cost if the
observable is already in the record, and ties the spectra bank
(FP4, owed) to the identity question Brandon marked critical.

**Kill test.** Candidate observable shown to be a function of fit
set under $G_K$ (dependency graph, B50-01) or unmeasurable within
tolerance from banked data $\Rightarrow$ candidate dies, next
candidate or saturation stands.

**Lane sketch.** HELD-OUT-OBSERVABLE (desk, inside B50-01/02 lane):
rank candidates by independence $\times$ measurability, freeze one.
*Kill:* none independent-and-measurable $\Rightarrow$ codimension
route recorded saturated; identity spend moves to 12/13.

## B50-04 — Heavy capacity is arithmetically over-subscribed: price the queue, not the lane

**Idea.** Run 50 froze four heavy lanes with lock caps totalling
3.238 h into 2 h run windows, then adjudicated inside a wave
window with MemAvailable 1.08 GB against a 2.7 GB gate. Even with
perfect memory, one window cannot clear the queue; with the gate
as a random variable (balloon state, concurrent wave), expected
throughput is below one lane per window. Four NOTDONE-PARKED heavy
verdicts (04/05-bank/07/11) is therefore not bad luck; it is the
deterministic output of freezing $\sum\text{caps} > \text{window}$
with no queue discipline. Scheduling honesty (never lowering the
gate) is real and should be kept; capacity planning is the failure.

**Why it matters.** FP_HANDOFF Q3. The same freezes are "ready for
18Z" — if FP simply orders them, run 51 inherits an over-subscribed
queue and repeats the verdict pattern, ageing parks (04 age 2,
07 owed since run 49) without new information.

**Kill test (desk arithmetic + log audit).** Reconstruct from STATE
heartbeats/logs the empirical MemAvailable distribution at run
window entries; compute $P(\text{gate pass})$ and expected lock-hours
per window. If expected throughput $\ge$ frozen queue, this
candidate dies. (Desk prior: caps alone already exceed one window,
so at minimum a two-window queue with explicit order is required.)

**Lane sketch.** HEAVY-QUEUE-DISCIPLINE (methodologist, no gate
slot): freeze rule $\sum$ lock caps $\le$ expected window throughput
$\times$ windows budgeted; explicit queue order by $P$/cap with
drop order pre-registered (as L50-07 already does internally);
memwait gate state logged at every window entry whether or not a
lane claims it, so the gate distribution becomes measured rather
than anecdotal. *Kill:* measured throughput clears queue
$\Rightarrow$ discipline unnecessary, record and drop.

## B50-05 — Split every heavy freeze into a priced first chunk that fits the worst window

**Idea.** Each unrun freeze (04 seed, 05-bank SLQ, 07 second engine,
11 relax) already names a "sharpest smaller" first chunk (one rep
eoee; one sign; SLQ unit price) but none is frozen as a standalone
chunk with its own cap, done-marker and verdict language. Freeze
chunk-1 of each at $\le$25 min lock so that any single gate-passing
window banks at least one measured unit price, converting
NOTDONE-PARKED into priced partial progress and feeding B50-04's
throughput estimate with real numbers.

**Why it matters.** Unit prices are the missing input everywhere:
$\Theta_c$ continuation (REPORT_5010, asserted F-fields), spectra
bank, second engine, connectivity. One measured chunk per lane is
worth more than four ready freezes.

**Kill test.** A chunk-1 that cannot produce a verdict-relevant
number (unit price, one rep count, one endpoint) within its cap
$\Rightarrow$ that lane's pricing claim dies and it re-scores
before re-freezing.

**Lane sketch.** FIRST-CHUNK-BANKING (heavy-light, queue head):
four chunk-1 freezes, resumable, done markers. *Kill:* chunk
exceeds cap without number $\Rightarrow$ lane parked with measured
reason, not scheduling reason.

## B50-06 — Second engine: make disagreement decidable before running it

**Idea.** L50-07's kill is "disagreement kills that rep's
certificate claim" — but no tolerance/agreement predicate between
LOBPCG counts, shift-invert Lanczos and contour counting is frozen
numerically (the criterion predicate regression artefact is named,
not exhibited). Freeze the agreement predicate as executable code
with planted-disagreement tests (synthetic spectra with known
counts, including a near-threshold mode at the margin-10 boundary)
*before* the heavy run, so the second engine's verdict is a
predicate evaluation, not a judgement call by the same hands.

**Why it matters.** H2 cap stands until completion; a completion
whose agreement criterion is chosen after seeing both engines
lifts nothing. Planted tests also give the run its first
plant-validated checker in this cluster (verifier was explicitly
not plant-validated).

**Kill test (desk).** Predicate fails to flag a planted
disagreement, or flags planted agreement $\Rightarrow$ predicate
dies, engine run does not freeze.

**Lane sketch.** AGREEMENT-PREDICATE (desk, gates L50-07 successor):
executable predicate + plants + regression artefact filed.
*Kill:* as above. *Chain:* decidable agreement $\to$ H2 cap lifts
or rep claim dies cleanly $\to$ P4/governance wording on checked
spectra.

## B50-07 — Spectra bank: price SLQ by variance target, and bank the denominator first

**Idea.** The bank serves prefactor log-det and fluctuation
remainder from one-box spectra, but no variance target for the
stochastic Lanczos quadrature is frozen: how many probes to resolve
$|\Theta\ln\mathrm{ratio}|$ against the 0.02 kill line and the
0.0867 bond–hole gap (printed ratio 1.584, REPORT_5005)? Freeze
probe count from a variance model measured on chunk-1 (B50-05),
with the denominator (hole index-1 rate term; bond index 4 not a
rate term) and $V$ of the e4 box printed in the same freeze —
discharging FP_HANDOFF Q6's owed $V$ where it is actually consumed,
not in the convention lane.

**Why it matters.** $\Theta/\lambda_p = 115.54$ raw vs $115.54/V$
per-density is a factor-$V$ ambiguity sitting inside every
thermal-softness statement; convention MET (L50-05) with $V$ owed
is premature exactly where numbers get quoted. Binding $V$'s
printing to the bank freeze makes the convention citable.

**Kill test.** Measured SLQ variance at affordable probe count
cannot resolve 0.02 in $\Theta\ln\mathrm{ratio}$ units
$\Rightarrow$ prefactor lane dies by pricing, recorded; or $V$
cannot be stated for the banked box $\Rightarrow$ convention
reverts to not-citable.

**Lane sketch.** SPECTRA-BANK-PRICED (heavy, chunked): variance
target, probe count, $V$ printed, V1/V2 separate. *Kill:* as
above. *Chain:* banked spectra $\to$ FP5 decidable, rate in rate
units $\to$ T1/T6; identity observable B50-03 may draw on it.

## B50-08 — Off-centring constructor: formalise RETURNS as invariant vector, price the mask

**Idea.** REPORT_5004's flag is precise: rolling the whole field is
a torus translation, seed is symmetry-equivalent hole (norm diff
$1.3\times10^{-12}$, dist 61.34). The successor constructor
(droplet envelope displaced against fixed crystal, mask/blend) is
"unpriced in record". Specify it formally before building:
invariant vector for RETURNS (norm, mean, shell structure-factor
phases, droplet centroid relative to lattice phase, gradient norm),
with the hole/site/bond invariant values printed and the
off-centred target required to differ in centroid-phase while
matching norm/mean within tolerance. Desk-build and coarse-execute
($\le$60 s) against that spec; only then price the warm seed.

**Why it matters.** Governance (does any index-1 point sit below
87.6164 off-centring?) is age-2 parked and gates 07M object choice.
The extraction trial's one decisive flag came from this lane; a
spec-first constructor is the trial's remedy applied to itself.

**Kill test (desk/coarse).** Mask constructor cannot produce a seed
whose invariant vector differs from hole/site/bond in
centroid-phase while holding norm/mean, or coarse execution
exceeds cap $\Rightarrow$ constructor route dies as specified,
off-centring parks with a measured signature instead of a
scheduling one.

**Lane sketch.** MASK-CONSTRUCTOR-SPEC (desk + coarse): invariant
spec, desk build, RETURNS table. *Kill:* as above. *Chain:*
constructor passes $\to$ one warm seed (B50-05 chunk) $\to$
governance probed $\to$ 07M object.

## B50-09 — $\Theta_c(\eta)$ curve: price continuation by bisection count and seed variance, or don't freeze it

**Idea.** REPORT_5010 defines $\Theta_c$ cleanly ($A/A_0$ crosses
0.5, V1, convention units) but continuation pricing is asserted
F-fields. Desk arithmetic: bisection to $\pm$3% in $\Theta$ needs
$\sim$6 evaluations per $\eta$; $\times$3 seeds for window variance
$\times$5–9 $\eta$ points $=$ 90–162 noise-run units before any
unit price is measured. Freeze the curve only as: unit price
measured chunk-1 (one $(\eta,\Theta)$ point, seed variance
printed), then $\eta$ grid sized to budget by formula, with
sequential stopping when the $A/A_0$ crossing bracket is narrower
than seed noise. Brandon's "both" is honoured by a curve whose
resolution is stated, not by an unfrozen promise.

**Why it matters.** Raw $\Theta_c$ is permanently non-discriminating
(L50-02 kill, FP2 dispositioned); its value is T6 phenomenology and
the marked operating point $\Theta=0.25$. Overspending heavy
windows on it starves identity/governance lanes; underspecifying it
repeats the deferral pattern FP_HANDOFF Q2 flags.

**Kill test.** Measured unit price $\times$ minimum grid
(5 $\eta$ $\times$ 6 $\times$ 3) exceeds one run window
$\Rightarrow$ curve freezes at reduced grid with stated resolution
or parks with price attached — not "pending bank" indefinitely.

**Lane sketch.** THETA-C-PRICED-CONTINUATION (heavy-light):
chunk-1 unit+variance, formula-sized grid. *Kill:* as above.

## B50-10 — Extraction trial has no statistical teeth at $n=13$; give it a denominator or retire it

**Idea.** Trial scoring: flags on $\ge1/3$ of desk-scoped lanes, or
zero flags on decisive lanes that later die at extraction. Run 50:
13 freezes, flags 04 (decisive, wrong-object), 05-bank, 12, 13
(desk-scoped). Desk check: if true desk-scoped flag rate were
$p=0.1$, $P(\ge1\text{ flag in }4)=0.34$; the $\ge1/3$ threshold
on $\sim$4 desk-scoped lanes is crossed by 2 flags, an event with
no calibrated false-positive rate, and flagger $=$ freeze author
(same hands) throughout. As scored, the trial can neither convict
nor acquit the gate; "gate evidence WEAK" is the only honest
verdict available, run after run.

**Why it matters.** FP_HANDOFF Q5 (teeth or intent gaming). The one
decisive flag (04) was real and valuable — but that is evidence
the *constructor-execution* requirement works, not that the trial
scoring does. Conflating them keeps a ceremony alive inside
check 1.

**Kill test (desk).** Pre-register for run 51: pooled denominator
across runs 50–51, flagger separated from freeze author for at
least the decisive lanes, and a numeric decision rule with stated
error rates; if separation is impossible under team size, retire
trial scoring and keep constructor-execution as a plain freeze
requirement (no gate-evidence claim).

**Lane sketch.** EXTRACTION-TRIAL-DECISION (methodologist, no slot):
pooled scoring or retirement, decided at run-51 freeze. *Kill:*
neither pooled rule nor retirement adopted $\Rightarrow$ trial
language capped at "unscored" permanently.

## B50-11 — Band target 0.05: derive the required box-spread measurement before 07M, priced

**Idea.** L50-03 repaired the band to a design target
$|\ln\mathrm{ratio}|\le0.05$ (admitted $|c|\le0.0721$ at ratio 2)
and correctly refused to freeze 07M until same-centring box/$N$
spread is measured $< $ band$/2 = 0.025$. That prerequisite
measurement is itself unpriced and unscheduled — the deferral risk
in FP_HANDOFF Q2. Price it now: hole centring, two box sizes,
$\Delta F$ spread + $\lambda_p$ diagnostic (absorbing abandoned
L48-13), chunked as B50-05 first chunk. If measured spread
$\ge0.025$, band target dies and exponent-0 discrimination needs a
different design (larger ratio, more points) — a finding, not a
delay.

**Why it matters.** G-D3b's first law point is the T1/T6
discriminator; every run the prerequisite stays unpriced, 07M is
deferral in new clothes regardless of intent.

**Kill test.** Spread measurement priced $>$ one window, or measured
spread $\ge$ band$/2$ $\Rightarrow$ 0.05 target killed as stated,
07M redesign or park with measured reason.

**Lane sketch.** BOX-SPREAD-PREREQUISITE (heavy-light, queue with
B50-05): two-box hole spread, $\lambda_p$ diagnostic. *Kill:* as
above. *Chain:* spread $<$ band$/2$ $\to$ 07M freezes honestly
$\to$ exponent-0 vs $\pm c$ $\to$ T1/T6.

## B50-12 — U(1) defect-charge: make it a computable conservation check, not a label

**Idea.** L50-09 decided U(1) defect-charge first on abelian
evidence — correct ordering, but "Burgers-vector current" is
currently a typed name, not a computable object. Formalise: from a
banked field configuration, extract defect set, Burgers vectors,
and a discrete continuity residual $\partial_t\rho + \nabla\cdot
J$ over a short evolution chunk; conservation within tolerance is
the deliverable, violation localises where the scalar sector's
gauge-shaped structure breaks. Desk-specify extraction (phase
winding on plaquettes) with planted-defect synthetic tests first.

**Why it matters.** FP_HANDOFF Q4 (typed target or label). This is
the only gauge-shaped object the scalar sector carries; making it
computable gives T2–T5 a checked primitive and gives (C)/substrate
sketches (both ABSTAIN, scorecard 0/3) a rigid quantity they must
reproduce — scorecard row (ii) material.

**Kill test (desk plants).** Extraction fails planted-defect
recovery (wrong Burgers vector / missed defect) $\Rightarrow$
route dies at desk cost; conservation residual on real chunk
$\gg$ discretisation error $\Rightarrow$ U(1) reading dies as
stated, recorded.

**Lane sketch.** DEFECT-CHARGE-COMPUTABLE (desk plants, then
heavy-light chunk). *Kill:* as above. *Chain:* checked conservation
$\to$ T2–T5 typed target; (C)/substrate must reproduce it.

---

## Sharpest three

**B50-01 + B50-02** (one freeze): the codimension design — now the
sole scalar identity candidate — has a contaminated held-out set
and a mis-denominated $K$; effective codimension may be 0. Fix
counting before any compute, or identity spend is theatre.
**B50-04 + B50-05**: heavy queue arithmetically over-subscribed
(3.238 h caps, 2 h windows, random memory gate); price the queue
and bank first chunks, or run 51 repeats four NOTDONE-PARKED
verdicts by construction. **B50-06**: second-engine agreement must
be a planted-tested predicate frozen before the run, or H2's cap
lifts on same-hands judgement.
