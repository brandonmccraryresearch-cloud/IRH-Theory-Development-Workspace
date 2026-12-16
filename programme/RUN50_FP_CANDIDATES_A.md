# CANDIDATES_A — IRH run-50 FP review, object-hypothesizer A (theoretical-physics voice)

Grade **I1** throughout; proposals **D/I1**, desk arithmetic **C/I1**
(Python stdlib, threads pinned 1, exit 0, no heavy lock). Worked
**alone**: the parallel hypothesizer's list, the stripper's file and
the pattern-seeker's review file were not read (run-50
`coord/PROPOSITIONS.md` and `DISPOSITIONS.md` are adjudicated record
inputs, read as given). **No verdict, grade or recount is changed.**
Recount **90/45/27/14/4 unchanged**; no gap closed in run 50.
**G-D3 OPEN**; G-D3a **SATISFIES-SCOPED** C/I1 at the e4 hole
centring under margin-10 + probabilistic threshold-count, premises
carried — never a certified saddle unscoped, never rigorous.
**FP2 NOTDONE PARKED.** Taken as given from adjudication: derived
noise **KILL** as stated (L50-02, $\Theta$ a free bath parameter in
every reading on current primitives); holonomy candidate dead in the
scalar sector and $E_6$ **demoted to label** (L50-09, charge algebra
abelian $\times$ point group); identity **unanswered, not conceded**,
resting on the L50-06 codimension design (unrun) or internal space
from L50-12/13 (both ABSTAIN, scorecard 0/3). Brandon's fork answers
bind every lane below: T1 **and** T2–T5; reading (C) **and**
substrate change, no parking, all the way out or until a clear
winner; gauge delegated (L50-09 decided $U(1)$ defect-charge first —
candidates respect that ordering and revisit non-abelian only on
exhibited internal space); noise value **and** $\Theta_c(\eta)$ both;
identity critical, ours to answer.

Two handoff questions get a direct physics-voice answer inside the
candidates: Q1 (codimension / is $G_K$, $K=4$ honest or rigged?) is
A50-01 — as filed, the counting is rigged *against* IRH by one
continuous dimension, in a way nobody has yet named; Q4 (gauge
$U(1)$-first: typed target or label?) is A50-05 — it becomes a typed
target exactly if the defect $U(1)$ carries a quantised topological
coefficient, and is a label until then.

Quick checks run (exit 0): wedge ratio $0.69135/0.56716=1.21897$
(matching REPORT_5006's 1.2190, i.e. it *is* $\eta_+/\eta_-$);
$\mathcal R=0.0867/0.4674=0.18549$; gap$/\Theta=0.3468$; competitor
eig ratio $9.1621$; $S=64/141=0.45390$; $D_4$ roots $=24$, antipodal
pairs $=12$.

---

## A50-01 — Codimension recount: the held-out vector is one continuous dimension short, and the fix is a rank audit, not more observables

**Idea.** REPORT_5006 freezes $G_K$ with $K=4$ and a held-out vector
of "dim 6 $>K$": $(\mathcal R$, index vector $(1,4,5)$, competitor
eig ratio $9.162$, wedge ratio $1.2190$, $S=0.4539$, bond–hole
gap$/\Theta=0.3468)$, fit subset $(\eta_-,\eta_+,S)$. Counted as
*independent continuous* quantities this collapses. The index vector
is three integers — decisive if mispredicted, but integers do not
absorb continuous tuning freedom in a dimension count; they are
inequality constraints, not coordinates. Of the five continuous
entries, wedge ratio $=\eta_+/\eta_-$ identically (quick check
above: $1.21897$), so it is a function of the fit subset, not held
out; $S$ is *in* the fit subset. What remains genuinely held out and
continuous is $\mathcal R$, eig ratio, gap$/\Theta$ — **three**
quantities against $K=4$ tuning coefficients. As filed, a generic
fit is therefore *underdetermined by one* on the continuous sector:
generic reproduction within tolerance is the expected outcome even if
IRH is rigid, and codimension $>0$ could only be shown through the
discrete indices or through functional dependence the design never
exhibits. The honest object is not a longer observable list (that is
how rigging enters from the other side) but the **rank of the
observable map**: exhibit, desk-side in an amplitude model, the
Jacobian of (fit observables, held-out observables) with respect to
$(k_1,k_2,k_3,k_4,\eta)$ and count its rank and the dimension of the
reachable set's intersection with the tolerance box. Codimension is
then a rank statement, immune to entry-counting games in both
directions. Note $k_4$ (mobility/inertia ratio) "entering dynamics
only" (REPORT_5006) cannot move any static observable in the vector —
so for this vector the effective $K$ may be 3, which would restore
exact determination; but that must be *shown*, and if shown, $k_4$
must be struck from $K$ for static tests and counted only where a
dynamical observable (e.g. $\Theta_c$ shape, A50-08) is held out.

**Why it matters.** This is handoff Q1 answered: codimension is the
last scalar candidate standing after L50-02 and L50-09 killed, and
as filed it cannot decide — a null result would be uninformative
(underdetermined fit) and a positive result would be suspect
(entry-counting). Either outcome spent on compute would waste the
one scalar-sector shot. The rank audit is desk-cheap and converts
the design into a decidable test or kills it before spend, which is
exactly the FP3/FP6 discipline the programme keeps relearning.

**Kill test.** Desk amplitude-model (or symmetry) computation of the
observable-map Jacobian at the IRH point: if rank shows the three
continuous held-out quantities are functionally dependent on the fit
subset within $G_K$ (reachable set has codimension 0 in the
tolerance box), codimension dies as stated and scalar-sector identity
is recorded dead-by-design, not by compute. Conversely if effective
$K$ for statics is 4 with all four moving held-out entries
independently, the filed design is underdetermined and must add one
*functionally independent* continuous observable (candidate:
pinning eigenvalue ratio $\lambda_p^{hole}/\lambda_p^{site}$, or
$\Theta_c$ shape exponent from A50-08) or drop to a $K=3$ claim —
before any compute freeze.

**Lane sketch.** IDENTITY-RANK-AUDIT, desk 2h, gates L50-06 compute.
Freeze: amplitude model stated, Jacobian exhibited with numbers,
effective-$K$ ruling per observable class (static/dynamical),
revised held-out set with independence shown. Kill condition as
above; loser (compute on filed design) explicitly not frozen.

**Chain.** Decidable codimension test $\to$ A-11 answered in form or
scalar sector honestly closed $\to$ T1 acquires content beyond PFC
or (C)/substrate becomes the *only* identity route by elimination,
which is itself a fork-race result Brandon's both-paths direction
can spend against.

## A50-02 — Internal space from shell amplitudes: twelve complex amplitudes are already in the room

**Idea.** Both ABSTAIN lanes (L50-12 (C), L50-13 substrate) stall at
"state an internal space." But $D_4$ PFC already contains a candidate
one, unexamined as such: the 24 roots of $D_4$ form 12 antipodal
pairs (quick check), so a one-shell amplitude description carries 12
complex amplitudes $A_j$ with $\psi$ reconstructed as their
superposition. Generic PFC treats these as slaved coordinates of one
real field. The substrate/(C) move with content is to **promote the
amplitude multiplet to the primitive** — an internal space
$\mathbb{C}^{12}$ (or a triality-covariant quotient of it) with its
own invariant dynamics, $\psi$ a projection — and ask what rigid
quantity the promotion buys that scalar $\psi$ cannot state:
phase-locking patterns between amplitude triplets related by
triality, amplitude-space defect charges ($\pi_1$ of the
phase-locked manifold need not be abelian $\times$ point group once
phases are primitive rather than derived), or a generations count as
a representation multiplicity of the amplitude symmetry. This is not
the killed audit family: no $\gamma$ is dialled, no $c_L/c_T$ is
quoted; the claim to test is whether amplitude primitivity is a
*re-description* (phases slaved, everything reduces to $\psi$) or a
*different theory* (phase dynamics with its own rigid ratios).

**Why it matters.** L50-09 killed holonomy *in $\psi$ variables* and
demoted $E_6$ to a label "unless (C)/substrate supplies internal
space" — this candidate names the cheapest internal space that is
already latent in the $D_4$ shell structure, giving both fork
branches a concrete object instead of parallel prose, and giving the
scorecard row (i) "stated construction" a first statable entry.

**Kill test.** Desk amplitude-equation derivation: if the
phase-locking minima of the generic amplitude free energy force all
relative phases to $\psi$-determined values with no residual
degeneracy or extra rigid ratio at the operating point, promotion is
re-description and dies; likewise if every amplitude-space defect
charge maps to abelian $\times$ point group under projection. Either
kill is a deliverable: internal space must then come from outside
the shell structure, and L50-12/13 next attacks are re-aimed
accordingly.

**Lane sketch.** AMPLITUDE-INTERNAL-SPACE, desk 3h, shared by both
fork branches (scorecard rows scored per branch on the same object).
Freeze: amplitude free energy stated, phase-locking analysis,
defect-charge map under projection, one named rigid quantity or
recorded none. Kill as above.

**Chain.** Primitive internal space with rigid content $\to$ $E_6$
label either promoted to variable or permanently retired $\to$
T2–T5 gauge/generations targets become typed $\to$ identity strong
form revives in amplitude variables; re-description kill $\to$
substrate change must import structure, priced honestly against (C).

## A50-03 — Composite-defect commutator in the full space group: the one scalar-sector holonomy question L50-09 did not ask

**Idea.** L50-09's kill is correct for what it audited: Burgers
(translation) charges fuse abelianly, Frank (point-group) action
semi-directs. But defect *classification* in a crystal is by
conjugacy classes of the space group, and composite defects —
a dislocation bound to a disclination, i.e. a Volterra defect with
both parts — fuse by group multiplication in a non-abelian group;
whether the *physical* fusion of two such composites is
order-dependent modulo conjugation and core relaxation is a sharper
question than "is the charge algebra abelian $\times$ point group,"
and it is not answered by that audit. In four dimensions the
rotational part is richer still ($\pi_1(SO(4))=\mathbb{Z}_2$, and
disclination lines/sheets have linking data with no 3D analogue).
The candidate: compute, desk-side, the commutator of two explicit
composite $D_4$ space-group elements and ask whether the resulting
defect is removable by conjugation/relaxation or carries a
measurable residue (net Burgers vector after a closed defect loop —
a holonomy in the literal sense).

**Why it matters.** If a residue exists, the scalar sector carries a
non-abelian-*shaped* observable after all — not gauge holonomy, and
it must not be sold as such — but a quantity generic $D_4$ PFC also
has, so its identity value is nil unless IRH predicts the residue's
*energetics* rigidly. Its real value is negative-space: it closes
the last loophole in the L50-09 demotion, so "$E_6$ is a label" rests
on a complete defect audit rather than a partial one. Cheap insurance
on a load-bearing negative.

**Kill test.** Explicit group computation: if every composite
commutator is conjugate to identity or relaxes to a pure
translation/rotation defect already in the L50-09 algebra, candidate
dies and the demotion is complete. A nontrivial residue does *not*
revive identity by itself (generic PFC shares it) — it re-aims the
question to residue energetics, scored under A50-01's codimension
rules or not at all.

**Lane sketch.** COMPOSITE-DEFECT-AUDIT, desk 1.5h. Freeze: two named
composite elements, commutator, conjugacy/relaxation analysis,
wording cap frozen (no holonomy-identity language either way).

**Chain.** Complete defect audit $\to$ $E_6$ demotion unassailable or
residue typed $\to$ T2–T5 target definition rests on finished
ground; feeds A50-02's defect-charge map.

## A50-04 — Reading (C) signature mechanism: the defect-elastic cone, with the speed ratio struck from evidence

**Idea.** L50-12's sketch stalls at (ii): Lorentzian signature must
arise, not be inserted. The statable mechanism: in inertial MPFC the
linearised dynamics is already hyperbolic with a characteristic cone;
reading (C) becomes a construction only when the cone is derived
from *defect* dynamics — long-wavelength elastic field of the $D_4$
crystal with defect worldlines as sources — and reflection positivity
(or its Gaussian-level analogue) is stated for the defect theory.
The trap to pre-register against: cone speed ratios are generic
($c_L^2/c_T^2=3$ is killed identity content) and $\gamma$ dials the
cone, so signature *existence* is cheap and discriminates nothing.
What could discriminate is the defect sector's rigid content inside
the emergent geometry: e.g. the ratio of dislocation core energy to
elastic self-energy at the operating point, or Peierls-barrier
anisotropy between symmetry-distinct glide systems — quantities a
(C) construction must compute and generic MPFC merely fits.

**Why it matters.** Brandon directed both paths all the way out;
(C) currently has words where a mechanism should be, and scorecard
0/3. This gives (C) its first falsifiable desk deliverable and
pre-registers the generic-ratio trap so a future "signature derived"
headline cannot launder killed content.

**Kill test.** Desk: state defect variables + equations + Gaussian
reflection-positivity analogue + one rigid quantity with a number.
Failure on any element after one priced desk leg $\Rightarrow$ (C)
records ABSTAIN age 2 with the missing element named — not parked,
not silently continued; success on signature alone with no rigid
quantity scores row (i) partial, row (ii) NO, explicitly.

**Lane sketch.** C-SIGNATURE-MECHANISM, desk 3h (L50-12 successor).
Freeze the four deliverables and the struck-evidence list
($c_L/c_T$, $\gamma$-dialled speeds) before writing.

**Chain.** (C) construction with rigid quantity $\to$ fork race has a
leader on rows (i)–(ii) $\to$ T2–T5 emergent-gauge questions typed;
repeated ABSTAIN with named missing element $\to$ substrate branch
carries identity spend by recorded elimination, per Brandon's
clear-winner clause.

## A50-05 — Quantised $\theta$-term for the defect $U(1)$: what would make $U(1)$-first a typed target

**Idea.** Handoff Q4: L50-09 decided $U(1)$ defect-charge
conservation first as "the only gauge-shaped object the scalar
sector actually carries." A conserved Burgers current is kinematics,
not yet a gauge theory, and risks being a label with better manners
than $E_6$. It becomes a typed target if the defect theory admits a
topological term — a $\theta$-term coupling defect world-sheets to
the dual gauge field — whose coefficient is **quantised** by
single-valuedness of the defect partition function. A quantised
$\theta$ is exactly the species of quantity the identity ruling
wants: dimensionless, rigid, no continuous tuning, and statable
before any internal space exists. In 4D the natural term couples
dislocation sheets to disclination sheets (mutual statistics of
defects), which ties this candidate to A50-03's composite audit.

**Why it matters.** It converts the delegated gauge decision from
ordering-by-elimination into a decidable desk question with an
identity-shaped payoff, and it is the only gauge candidate that does
not wait on L50-12/13 internal space. If $\theta$ is quantised and
nonzero is forced (or forced to a specific value by $D_4$
triality), IRH has a rigid quantity generic PFC does not state; if
$\theta$ is a free continuous coupling, it joins $\gamma$ in the
dialled-parameter bin and $U(1)$-first is recorded as kinematics.

**Kill test.** Desk derivation: if the candidate term is a total
derivative on closed defect configurations, or its coefficient is
continuous with no quantisation condition from the stated
primitives, candidate dies and gauge wording is capped at
"defect-charge conservation (kinematic)" until internal space.
Quantisation shown but value free among discrete options
$\Rightarrow$ candidate survives as design, value to be computed,
not fitted.

**Lane sketch.** DEFECT-THETA-TERM, desk 2.5h. Freeze: term stated,
quantisation argument or its failure, relation to A50-03 composites,
wording caps both ways.

**Chain.** Quantised $\theta$ $\to$ identity candidate outside
scalar-codimension class $\to$ T2–T5 $U(1)$ build has a rigid target
and non-abelian revisit condition sharpened; kill $\to$ gauge sector
honestly kinematic, spend redirected to A50-02 internal space.

## A50-06 — Generations as index, or proved obstruction: make scorecard row (iii) decidable desk-side

**Idea.** Three generations are not derived, and both fork branches
score NO on row (iii) with no obstruction proved either. The
decidable desk question: is there an index-type count already latent
in the structures on the table — Dirac-type operator on the
amplitude internal space of A50-02, zero-mode count on a $D_4$
defect core, representation multiplicity under triality — that
*forces* a small integer, and is that integer 3 without choosing a
representation to make it so? Equally valuable is the obstruction
direction: a desk proof that every count available from scalar
$\psi$ + $D_4$ symmetry is either 1, representation-chosen, or
continuous-parameter-dependent — which would prove generations
*require* internal space, converting row (iii) from an embarrassment
into a fork-race discriminator.

**Why it matters.** Brandon's ToE criterion (ratification item,
REPORT_5001) includes "generations remain underived without
insertion" as a demotion clause; nobody has stated what would count
as derivation vs insertion at desk level. This candidate supplies
that statement and tests it against structures already named,
instead of waiting for a construction to exist before asking.

**Kill test.** Any proposed count that changes under continuous
deformation of stated primitives, or equals 3 only for a chosen
representation/embedding with alternatives equally licensed, dies as
insertion and is recorded as such. Obstruction direction dies if a
forced count is exhibited. Either way row (iii) gets a typed state.

**Lane sketch.** GENERATIONS-INDEX-AUDIT, desk 2h, after/with
A50-02. Freeze: candidate operators/counts enumerated, deformation
and representation-choice tests stated per candidate.

**Chain.** Forced 3 $\to$ T2–T5 generations mechanism typed, identity
strengthened beyond codimension; proved obstruction $\to$ internal
space is *necessary*, fork spend justified by theorem-shaped
reason; insertion exposed $\to$ demotion clause in the ToE criterion
becomes operable.

## A50-07 — Derived noise revival, priced honestly: one spectral density predicting $\gamma$ *and* $\Theta$

**Idea.** L50-02 killed derived noise *on current primitives*: no
substrate spectrum in record, FDT forces $X=1$, $\Theta$ free. Its
own reopen condition is the candidate: a substrate proposal
predicting $\gamma$ and the bath spectrum with no new dimensionless
freedom. Sharpen it into a decidable form before L50-13's successor
spends: the proposal must exhibit a single spectral density
$J(\omega)$ (from stated substrate primitives) from which both the
damping $\gamma$ and the noise strength follow, so that the ratio
$\Theta/\gamma$ — or $\Theta_*/\Theta_c$ shape — is a rigid number,
and $X(k,\omega)\ne1$ appears only if a named non-equilibrium
primitive (two-sector bath: longitudinal/transverse sectors at
different effective temperatures is the natural $D_4$ candidate) is
stated. Pre-register the accounting: every dimensionless number in
$J$ counts against compression under the L50-01 ruling.

**Why it matters.** Brandon directed noise value *and*
$\Theta_c(\eta)$ both; currently both are fitted/defined, honestly
labelled. This is the only route by which either becomes identity
content, and stating its admission price now prevents a future
substrate sketch from claiming derived noise with a dialled spectrum
— the audit-family failure mode in new clothes.

**Kill test.** Admission test at freeze, desk: substrate proposal
that does not exhibit $J(\omega)$ with $\gamma$ and $\Theta$ both
derived and dimensionless-freedom count printed does not freeze a
noise lane; $X\ne1$ claimed without named non-equilibrium primitive
dies on PS-R50-2's already-dispositioned argument.

**Lane sketch.** NOISE-REVIVAL-ADMISSION, desk 1h (ruling text) +
gated successor. Freeze the admission criteria into the substrate
scorecard; no compute.

**Chain.** Admitted $J(\omega)$ $\to$ $\Theta_*$ identity candidate
revives as new freeze $\to$ $\Theta_c/\Theta_*$ discriminates, FP5
inherits derived $\Theta$; no admission $\to$ noise stays
fitted-and-labelled permanently, recorded, Brandon's "both" honoured
in labelled form.

## A50-08 — $\Theta_c(\eta)$ shape, not value: melting universality as the curve's discriminating content

**Idea.** L50-10 defined $\Theta_c(\eta)$ (shell amplitude halving,
V1 reading) and correctly recorded the raw curve as
non-discriminating after L50-02. But a curve has shape: the
approach $A(\Theta,\eta)/A_0(\eta)$ near $\Theta_c$, its
$\eta$-scaling collapse (or failure), and any exponent/amplitude
ratio are universality-class data. Generic MPFC melting is
mean-field-flavoured with known amplitude-equation exponents; if
IRH's $\psi$ reading (coarse-grained, V1) forces a different
collapse function — or if internal space (A50-02) changes the
melting order/exponents — the *shape* discriminates where the value
cannot. Desk first: derive the amplitude-model prediction for the
collapse function and state which shape observable is rigid vs
$\gamma$/$\Theta$-dialled, before any curve compute freezes.

**Why it matters.** It rescues Brandon's "both" from pure
bookkeeping: the curve lane currently pending spectra bank would
otherwise produce a fitted number with a permanent wording cap.
Shape analysis is also where $k_4$ (dynamics-only coefficient,
A50-01) legitimately enters $K$, tying the identity accounting
together.

**Kill test.** Desk amplitude derivation: if collapse function and
exponents are forced identical to generic MPFC at matched $\gamma$
for every stated $\psi$ reading, shape candidate dies and
$\Theta_c$ compute, if frozen at all, is phenomenology with cap
wording — recorded before spend, not after.

**Lane sketch.** THETA-C-SHAPE-DESK, desk 2h, gates $\Theta_c$
compute freeze (with L50-05 bank). Freeze: collapse observable,
generic prediction, tolerance, $k_4$ accounting.

**Chain.** Rigid shape deviation $\to$ dynamical identity observable
joining A50-01's held-out set $\to$ T6 curve discriminates; kill
$\to$ curve spend deprioritised by evidence, capacity to governance
lanes.

## A50-09 — Kinetic network of centrings: governance as a spectral gap, not a census winner

**Idea.** Governance has been framed as "which saddle wins" while
the record shows ordering-level prefactors
($\Theta\ln\sqrt3=0.1373$ vs gap $0.0867$), an unsearched asymmetric
class (L50-04 parked, constructor wrong-object), and typed
neighbours (bond index 4, competitor index 2). Reframe: the rate is
governed by a kinetic network whose nodes are centrings/defect
configurations and whose edges are index-1 saddles with Langer
prefactors; the observable is the network's spectral gap / mean
first-passage structure, in which an index-2 point is a junction,
not a failed transition state, and connectivity (L50-11, parked) is
an edge-existence question. Under this framing, "does the hole
govern" becomes "what fraction of reactive flux passes through the
hole edge" — a quantity that can be bounded one-sidedly from typed
nodes even with the asymmetric class unsearched, provided the bound
is stated as searched-set wording.

**Why it matters.** It dissolves a binary question the programme
cannot currently answer into a flux-fraction question it can bound,
and it gives the parked heavy lanes (04 constructor, 11
connectivity, 05 spectra bank) a shared object to serve instead of
three separate verdicts — composition debt (run-49 FP §6(4))
addressed structurally.

**Kill test.** Desk: if flux-fraction bounds from typed nodes are
trivial (0 to 1) under every stated prefactor convention, reframe
buys nothing and dies; constructor/connectivity lanes then proceed
under existing one-sided wording. Nontrivial bound $\Rightarrow$
07M band question (L50-03) must be re-posed against flux-weighted
$\Delta F$, or the mismatch recorded.

**Lane sketch.** KINETIC-NETWORK-DESK, desk 2h. Freeze: node/edge
set from typed record, prefactor convention (L50-05), bound
derivation, searched-set wording.

**Chain.** Flux bound $\to$ G-D3b law stated at the right object or
park justified quantitatively $\to$ T1/T6; trivial bound $\to$
governance stays binary-open, heavy lanes sequenced by constructor
first (L50-04 reopen) as adjudicated.

## A50-10 — Exponent-0 band from elastic image interactions: a same-object spread with a derivation

**Idea.** L50-03 repaired the band to a design target
$|\ln\mathrm{ratio}|\le0.05$ and correctly refused to derive it
from centring spread (PS-R50-3); 07M waits on a measured
same-centring box spread. There is a desk route to that spread's
*form*: finite-box correction to a droplet barrier in an elastic
crystal is dominated by image interactions of the droplet's strain
field, with a definite box-size scaling (power law set by the
elastic multipole order of the hole configuration, or exponential
if the relevant field is screened at the operating point). Deriving
which regime holds at e4, with the coefficient bounded from typed
spectra, turns "measure the spread" into "measure one coefficient
against a predicted scaling" — a band derived from the object, not
a multiple of an unrelated spread, and a two-box measurement that
can actually falsify.

**Why it matters.** Handoff Q2 asks whether the 0.05 design target
plus L48-13 abandonment is sound or deferral in new clothes. As
filed it is honest deferral; this candidate is the cheapest route
to making it sound, and it re-scopes L48-13's $\lambda_p$ content
as a diagnostic of the same scaling rather than a standalone lane.

**Kill test.** Desk derivation: if the correction's scaling form
cannot be fixed from stated elasticity/spectra (multipole order
unidentifiable, screening length unknown at operating point), band
stays design-only and 07M freeze requires the measured spread as
adjudicated — recorded, not relitigated. Predicted scaling
$\Rightarrow$ two-box point freezes against it; measured spread
exceeding band/2 kills same-box-class design as already frozen.

**Lane sketch.** BAND-SCALING-DERIVATION, desk 2h, gates 07M freeze
with L50-03. Freeze: scaling form, coefficient bound, falsification
criterion for the two-box point.

**Chain.** Derived band $\to$ G-D3b first law point discriminates
exponent 0 from $\pm c$ at stated $|c|$ $\to$ T1/T6; kill $\to$
deferral is principled and priced, capacity argument settled.

## A50-11 — $\sigma(\delta)$ minimum as object: wetting re-posed as a curve with a rigid feature

**Idea.** L50-08 killed the extrapolation estimator (rival plants)
and parked $\sigma$ with the distortion object statable as a curve
$\sigma(\delta)$, $\delta$ a measured distortion norm, no level
shown with $\delta\to0$ and $\sigma$ stabilising. Re-pose: the
object is the curve, and the rigid feature to seek is a minimum or
kink at finite $\delta$ — anisotropic surface tension (Wulff)
generically makes the wetting layer select a distortion, so
$\sigma(\delta)$ having structure is the physical expectation, and
$\sigma_\infty$ as a single extrapolated number was the wrong
observable all along (compounding the limit-mixing PS-R50-7 named).
A constrained-slab measurement at two or three $\delta$ values,
distortion printed, no extrapolation, decides whether the curve has
the feature; comparison threshold stated in the same finite-box
limit as the measurement.

**Why it matters.** Wetting has consumed three runs as an
identifiability park. This gives its reopen a decidable, estimator-
free form aligned with the adjudicated sharpest-smaller (direct
constrained slab, measured $\delta$), and a curve feature, if rigid
across $\eta$, is codimension-class content for A50-01 rather than
a threshold straddle.

**Kill test.** Measured $\sigma(\delta)$ monotone/flat within error
over the accessible $\delta$ range with no stabilising feature
$\Rightarrow$ wetting object killed in this form, park stands with
reason; feature present but $\eta$-dialled to match generic MPFC
$\Rightarrow$ phenomenology, capped wording.

**Lane sketch.** SIGMA-CURVE-SLAB, desk design 1.5h + one heavy unit
priced first-chunk in run window. Freeze: $\delta$ definition,
slab constructor RETURNS check, same-limit threshold, feature
criterion.

**Chain.** Curve feature $\to$ G-D3 object confirmed/re-aimed,
held-out observable for identity $\to$ T1/T6; kill $\to$ interface
route closed by measurement, governance rests on hole/bond/network
(A50-09).

## A50-12 — ToE criterion as compression accounting: make demotion operable before it is needed

**Idea.** The ToE kill criterion is a ratification item
(REPORT_5001): if L50-02 and L50-09 both kill (they have) **and**
L50-06 generic fit reproduces held-out vector within tolerance
**and** generations underived without insertion, IRH-as-ToE demotes
to effective $D_4$ PFC phenomenology. Two of its clauses have now
fired; the remaining two are exactly A50-01 (codimension, currently
undecidable as filed) and A50-06 (generations). The candidate is to
operationalise the criterion as **compression accounting** before
those tests run: IRH must compress the held-out observable set by a
stated margin (bits, or equivalently codimension with tolerances
converted) relative to $G_K$ at matched freedom, with the
generations clause scored by A50-06's insertion test — thresholds
frozen now, while the outcome is unknown, so demotion or survival
is a measurement rather than a negotiation. This is Brandon's
identity direction made operable: not conceded, not parked, and not
unfalsifiable either.

**Why it matters.** Without pre-frozen thresholds, a null codimension
result will invite exactly the denomination games the programme's
reviews keep catching (entry-counting, tolerance-shopping,
scorecard re-weighting). Freezing the accounting now protects both
outcomes: survival would mean something, and demotion, if it comes,
would be the programme working as Brandon directed — following both
paths until a clear winner, including the winner being "effective
phenomenology, honestly labelled."

**Kill test.** This is a ruling, not a lane: it dies only if Brandon
declines ratification, in which case the un-operationalised
criterion remains a ratification item and identity language stays
capped at "candidate" (FP3) with the reason recorded. Thresholds
proposed after codimension compute exists are void by construction.

**Lane sketch.** TOE-COMPRESSION-RULING, desk 1.5h, methodologist-
adjacent, no gate slot. Freeze: compression measure, threshold,
generations insertion test pointer (A50-06), demotion wording and
survival wording both drafted in advance.

**Chain.** Operable criterion $\to$ identity tests (A50-01/02/05/06)
spend against a finish line $\to$ T1–T5 programme identity decided
by measurement; declined $\to$ recorded, candidate language cap
permanent until ratified.

---

## Ranking note (physics voice, for the compiler)

Sharpest three: **A50-01** (codimension as filed cannot decide —
fix before any compute; answers handoff Q1), **A50-02** (cheapest
statable internal space, serves both fork branches), **A50-05**
($U(1)$-first becomes typed or is capped as kinematics; answers
handoff Q4). A50-12 should freeze before A50-01's compute regardless
of rank, because its thresholds are void if set afterwards.
A50-04/06/07 are the fork-race scorecard made decidable; A50-08/09/
10/11 are T1/T6 object repairs. None of these changes a verdict,
grade or recount; most full kill tests are run-51 work, and survival
here means only that the candidate is statable with a kill condition
that could fire.
