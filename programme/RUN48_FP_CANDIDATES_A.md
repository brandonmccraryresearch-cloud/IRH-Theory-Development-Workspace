# CANDIDATES_A — IRH run-48 FP close review, object-hypothesizer A (theoretical-physics voice)

- **Grades:** proposals **D/I1**; desk arithmetic below **C/I1** (single
  hand, Python 3, exit 0, quoted inline). Same model throughout; nothing
  here is evidence above I1 and elegance counts for nothing.
- **Taken as given, unchanged:** recount **90/45/27/14/4**; **G-D3
  OPEN**; G-D3a subcondition **SATISFIES-SCOPED** at the e4 hole centring
  under margin-10 + probabilistic threshold-count standard (C/I1,
  adjudication §2.1 scope in every quotation); G-D3b barrier law
  unmeasured; FP2 NOTDONE PARKED as a lane; bond $Q_{ii}$ banked
  uncertified ($\Delta F_{ii}=87.703$, census index 4 / $3\oplus1$
  untested); wetting NOTDONE, interface ABSTAIN, off-centring
  unsearched; L48-04 truncation KILL at tested points only; L48-09
  TRIGGER-COMPUTE/ABSTAIN; K-B4a PASS D/I1 (v94 primitive only, T2 not
  closed). Fork decisions are Brandon's and undecided; no candidate
  below decides one. The hole point is never called a certified saddle
  without its §2.1 scope.
- **Worked alone:** parallel hypothesizer's list not read.
- **Quick checks run (C/I1, exit 0):** $\Delta F_{bond}-\Delta
  F_{hole}=0.0867$, $e^{-0.0867/0.25}=0.707$; $\Delta F_{site}-\Delta
  F_{hole}=0.4674$, $e^{-0.4674/0.25}=0.154$;
  $\sigma_{crit}=87.6164/(8\pi)^3=0.005519$ (matches adjudication's
  $0.005520$); Betti numbers of $T^4$ are $(1,4,6,4,1)$, $\chi=0$;
  classical-nucleation barrier exponent $2-d/2$ vanishes at $d=4$;
  4-D nested-dissection separator at dof $359375$ is $\approx14678$,
  dense factor $\approx1.05\times10^{12}$ flops; single-o sector dof
  $\approx22461$; $\mathrm{eig}_0/\tau=11.44$.

The organising observation of this list: run 48 converted G-D3a from a
solver stall into a scoped existence statement, and in doing so moved
the binding physics question from *"does an index-1 saddle exist"* to
*"which saddle, among several now-banked or still-unsearched objects,
governs the rate, and under what standard may the programme quote the
answer."* Most candidates below attack that second question, which no
run-48 lane was frozen to ask.

---

## A48-01 — The rate is a sum over saddles with prefactors, not a census winner

**Idea.** G-D3's physical content is a nucleation rate, and Langer's
formula prices it as a sum over index-1 saddles,
$\Gamma\propto\sum_s \frac{|\lambda_-^{(s)}|}{2\pi}
\sqrt{\det H_{min}/|\det H_s|}\;e^{-\Delta F_s/\Theta}$, not as the
lowest $\Delta F$ alone. The banked numbers make the distinction
load-bearing: bond$-$hole $\Delta\Delta F=0.0867=0.35\,\Theta$
($e^{-0.35}=0.707$) and site$-$hole $0.4674=1.87\,\Theta$
($e^{-1.87}=0.154$) at the operating $\Theta=0.25$ (quick check above).
*If* the bond point were index-1 it would contribute $\sim$70% of the
hole term before prefactors; the census says index 4, in which case it
is not a transition state at all and the hole governs by default — but
that conditional is exactly the untested prediction, and the prefactor
ratio (near-zero pinning mode $\mathrm{eig}_0\approx0.00216$ in the
hole Hessian inflates $\sqrt{1/|\det H_s|}$) has never been estimated
for any centring. The simplest equivalent form of "does the
satisfied-scoped droplet govern the rate" is therefore a **prefactor
budget**: $\Delta F$ differences are already $\lesssim2\Theta$, so the
rate question is decided by index + prefactor, not by further
$\Delta F$ refinement.

**Why it matters.** It re-prices every object route (wetting,
interface, off-centring, bond) in common units: an alternative object
matters iff its $\Delta F-\Theta\ln(\text{prefactor ratio})$ beats the
hole's. Without this, lanes keep winning/losing on $\Delta F$ margins
smaller than the uncomputed prefactor term.

**Kill test.** Desk estimate of the Langer prefactor ratio hole vs site
from spectra already in the record (sector eig0 values + continuum
edge), frozen prescription for the determinant ratio (product over
located modes × stated tail model). If the prefactor contributes
$|\Theta\ln(\text{ratio})|<0.02$ (i.e. $\ll0.0867$), the candidate is
dead: $\Delta F$ ordering alone governs and no prefactor lane is owed.

**Lane sketch.** Desk, $\le$30 CPU-min. Freeze: determinant-ratio
prescription, tail model, kill line above. **Kill condition:** as
stated. **Chain:** prefactor budget $\to$ object routes ranked in rate
units $\to$ G-D3b law stated as rate law, not barrier-only law $\to$
**T1** nucleation reading and **T6** $\Theta_c(\eta)$ curve inherit the
correct object. Grade cap C/I1 desk.

## A48-02 — Morse theory on the carrier-phase torus predicts the missing centrings

**Idea.** The pinning census reads, in pinning-Hessian index (full index
minus the one envelope mode): hole 0 ($\Delta F$ lowest), bond 3
(predicted), site 4. But the carrier-phase (centring) space is a torus
$T^4$, and a Morse function on $T^4$ obeys $c_k\ge b_k=(1,4,6,4,1)$
with alternating sum $\chi(T^4)=0$ (quick check). A census containing
only pinning indices $\{0,3,4\}$ cannot be complete as stated: either
orbit multiplicities conspire exactly (countable desk-side), or
additional critical centrings of pinning index 1 and 2 exist —
off-centring saddles whose existence is forced by topology, not by
search luck — or $E(s)$ is degenerate/non-Morse along some direction,
which is itself a finding about the pinning reading. This converts
PS-R48-7's off-centring seed from a one-sided search into a
**completeness audit with a predicted answer**.

**Why it matters.** It is the cheapest possible decision on whether the
centring census — the structure underpinning the hole reading — is
topologically closed, and it either predicts where the unsearched
saddles sit (index, hence full index 2/3, hence *not* transition
states, which would strengthen "hole governs" in A48-01's budget) or
exposes a degeneracy the census language hides.

**Kill test.** Desk: enumerate centring orbits under the $D_4$ lattice
translations with multiplicities, assign adjudicated/predicted pinning
indices, check Morse inequalities and $\chi=0$. If the known orbits
already saturate them, candidate dead (no missing centrings forced).
If they cannot, the deficit by index is the prediction; a subsequent
seeded search at the predicted index that returns only to known
centrings kills the Morse reading (degeneracy instead).

**Lane sketch.** Desk audit first ($\le$1 CPU-h), search only on
deficit. **Kill condition:** saturation as above. **Chain:** census
topologically closed $\to$ hole-as-TS uniqueness among centrings is a
theorem-shaped statement at C/I1 $\to$ G-D3a scope strengthens without
new certificates $\to$ **T1**; deficit found $\to$ off-centring lane
gets a predicted index and a decidable target instead of a fishing
expedition.

## A48-03 — $d=4$ is the marginal dimension for the barrier: freeze the $\varepsilon_r$-law prediction before measuring it

**Idea.** G-D3b is now the binding sub-question and no law lane has
run. First principles already fix the shape to test: classical
nucleation $\Delta F^\ddagger\sim\sigma^d/|\Delta f|^{d-1}$ with
near-onset $\sigma\sim\varepsilon_r^{3/2}$, $\Delta f\sim\varepsilon_r^2$
gives $\Delta F^\ddagger\sim\varepsilon_r^{\,2-d/2}$ — exponent
$+\tfrac12$ at $d=3$, **$0$ at $d=4$**, $-\tfrac12$ at $d=5$ (quick
check). In four spatial dimensions the barrier is marginal:
$\varepsilon_r$-independent at leading order, with at most logarithmic
corrections, and by the dimensionless conversion it should collapse to
a function of $\eta$ alone, $\Delta F^\ddagger=g(\eta)$ (+ logs). The
record's two same-box values (hole 87.6164, site 88.0838 at e4) plus a
second $\varepsilon_r$ point would test a *pre-registered* exponent-0
prediction — a new-shadow test — instead of fitting a law after the
fact. Note this also disciplines the fork-(c) noise question: barrier
$\approx87.6$ against $\Theta=0.25$ is a ratio of $\sim$350, so at
operating noise the e4 droplet essentially never nucleates thermally;
whatever $\Theta_c(\eta)$ means, it is not set by this barrier at this
$\varepsilon_r$, and the curve's interesting region is where
$g(\eta)/\Theta=O(10)$.

**Why it matters.** A measured exponent $\ne0$ (beyond log drift)
falsifies the amplitude/CNT reading of the saddle the programme just
scoped-certified; exponent 0 with $\eta$-collapse is the first
law-shaped statement G-D3b could own, and it is exactly the kind of
primitive-level prediction the identity question (A-11, Brandon's)
asks for — though generic $D_4$ PFC shares it, so it discriminates
readings of the saddle, not IRH from PFC. Said plainly.

**Kill test.** Freeze $g(\eta)$ collapse + exponent-0 (log allowance
stated) *before* the e2 (or second-$\varepsilon_r$) hole completion;
measure $\Delta F_{hole}$ at matched $\eta$. Kill: ratio
$\Delta F(\varepsilon_2)/\Delta F(\varepsilon_1)$ outside the frozen
log band, or $\eta$-matched points disagree beyond box error.

**Lane sketch.** Needs one more centring completion under the §2.1
standard (e2 was FP2's unmet half; new freeze, measured-cost pricing).
**Kill condition:** as stated. **Chain:** law confirmed $\to$ G-D3b
first subcondition moves $\to$ **T1** nucleation reading becomes
quantitative, **T6** curve has a stated object; law falsified $\to$
saddle is not CNT-like, object routes (A48-01/02) re-rank upward.

## A48-04 — $A_2\oplus A_2$ may not exist as an unconstrained phase; wetting must be re-posed for a ghost phase

**Idea.** Two run-48 facts are one fact: the unconstrained
$A_2\oplus A_2$ seed collapsed to a rotated $D_4$ star (L48-04), and
$\sigma_{U,A_2A_2}$/$\sigma_{A_2A_2,D_4}$ were not identifiable at
freeze (L48-03). If the tier-constrained $A_2\oplus A_2$ minimiser is
not a local minimum of the unconstrained bulk $f$ on the e4
$\varepsilon_r$ path, then there is no bulk $A_2\oplus A_2$ phase to
wet with, and the wetting inequality as posed compares interfaces to a
non-existent phase. The physically correct object is then **ghost-phase
wetting**: a constrained/metastable layer of finite thickness set by
the negative bulk mode, $\ell\sim|\lambda_-|^{-1/2}$, bound to the
$D_4$–uniform interface — decidable, and with a different signature
(finite $\ell$, no $\sigma$ sum rule) from true wetting. The competitor
question (handoff Q3) and the wetting question (Q2) are the same
existence question.

**Why it matters.** EXP-4803 v2 at a proposed 6 CPU-h cap would spend
the run's largest budget measuring $\sigma$'s whose bulk referent may
not exist. The existence check is orders cheaper and re-poses the lane
either way.

**Kill test.** Bulk Hessian lowest eigenvalue at the saved L48-04
constrained minimiser (both tested $\eta$), unconstrained amplitude
space. If $\lambda_{\min}>0$ with margin, ghost reading dead:
$A_2\oplus A_2$ is a genuine metastable phase, wetting v2 stands as
posed (registry/embedding still owed). If $\lambda_{\min}<0$, wetting
v2 as frozen is dead and must be re-frozen as finite-layer binding.

**Lane sketch.** Desk/small solve on saved minimiser, $\le$1 CPU-h.
**Kill condition:** as stated, both directions decisive. **Chain:**
existence decided $\to$ competitor object identity (P4 scope) and
wetting object fixed in one step $\to$ **T1** selection statement and
G-D3 object choice stop carrying an undefined referent.

## A48-05 — Rigorous completeness: price the deterministic routes honestly, including the one that cannot work

**Idea.** Handoff Q1 asks the price of upgrading probabilistic
completeness. Three deterministic routes, priced from first principles:
(i) **Sparse inertia** $LDL^T$ of $H+\tau I$ in real space: the Hessian
is a local stencil operator, but 4-D nested dissection at dof 359375
has separator $\approx14678$ and dense-factor cost
$\approx1.05\times10^{12}$ flops (quick check) — days single-threaded,
outside local-compute rules; sector restriction ($\approx22461$ dof)
helps only if the sector operator stays local, which symmetry
projection generally destroys. This route should be recorded as
considered-and-priced-out, not left as a vague "rigorous upgrade."
(ii) **Lehmann–Maehly / Kato–Temple enclosures** from Ritz pairs plus a
rigorous lower bound on the first unlocated eigenvalue: the bound is
the whole difficulty and is circular without a gap certificate.
(iii) **Homotopy/spectral-flow count:** track eigenvalue crossings of
$-\tau$ along $H(s)=H_{uniform}+s\,\mathrm{diag}(V-V_{uniform})$,
$s:0\to1$, where $H(0)$ spectrum is analytic; crossings are countable
by determinant-sign/inertia at sampled $s$ only if no crossing is
missed between samples — needs a Lipschitz bound on eigenvalue paths,
$\|dH/ds\|=\|V-V_{uniform}\|_\infty$, which *is* computable desk-side.
That is the one deterministic route whose missing lemma is statable
today. Its price is (samples $\times$ inertia-or-count cost), and the
sample count is set by gap/Lipschitz — estimable before freezing.

**Why it matters.** "Rigorous upgrade" currently functions as an
unpriced IOU in every scoped quotation. Pricing it converts a standing
caveat into a decision: buy route (iii), or formally accept
probabilistic completeness as the programme standard at C/I1.

**Kill test.** Desk: compute $\|V-V_{uniform}\|_\infty$ and the
resulting sample count to guarantee no missed crossing given the
deciding gap $0.00235$; if samples $\times$ per-sample count cost
exceeds a stated cap (e.g. 10 CPU-h), route (iii) is priced out and
the candidate's surviving content is the recorded pricing of (i)/(ii).

**Lane sketch.** Desk pricing first; compute only if priced inside cap.
**Kill condition:** as stated. **Chain:** deterministic count bought
$\to$ §2.1 scope loses "probabilistic" $\to$ G-D3a quotable at higher
standard $\to$ **T1** evidence chain and **T7** formalisation target
both sharpen; priced out $\to$ standard accepted explicitly, caveat
stops masquerading as a pending task.

## A48-06 — Margin-tiered standard: replace the inheritance ban with a stated function of margin

**Idea.** Adjudication §2.2(4) rules that a future point near margin
factor 10 "must not inherit this ruling," because factor 10 was
calibrated knowing $\sim111$. A ban is not a standard. The
first-principles replacement: quote the standard *as a function of
observed margin* — e.g. margin $\ge100$: scoped-satisfies as §2.1;
$30$–$100$: provisional, second-tool count required; $10$–$30$: no
satisfies language, count + convergence both required; $<10$: absolute
bar. The tiers are admittedly conventional, but a frozen convention
stated before the next point lands is exactly what margin-10 itself
failed to be. Same for the probabilistic count: remainder-to-bar ratio
($10^{-67}$ vs $0.35$ here) tiered likewise.

**Why it matters.** The next centring (bond, e2, off-centring) will
land at some margin; without pre-stated tiers the programme re-litigates
§2 from scratch under result pressure — the precise failure mode the
freeze machinery exists to prevent.

**Kill test.** Desk/methodologist: apply tiers retrospectively to
run-46 site, run-47 hole, run-48 hole/site/bond records; if any
adjudicated wording would change tier inconsistently with its verdict,
tiers are mis-drawn and must be re-frozen once (a second failure kills
the tiering approach, ban stands).

**Lane sketch.** Desk, methodologist-owned, no compute. **Kill
condition:** as stated. **Chain:** standard becomes portable $\to$
every future certificate lane freezes against it $\to$ **T1/T7**
evidence language stabilises; fork-independent.

## A48-07 — Fluctuation correction at fixed renormalised $\eta$, not fixed bare parameters

**Idea.** L48-09's design question (handoff Q4) is not only the
$\Theta$ conversion. A one-loop log-det difference in $d=4$ contains
UV-divergent pieces $\propto\Lambda^4,\Lambda^2$ whose finite remainders
depend on what is held fixed. Holding bare $(\varepsilon_r,\bar\psi)$
fixed and holding the *measured* wedge geometry fixed (lower edge
$0.56716$ tie, upper $\sqrt{141/295}$) give different
$\delta\Delta f$, differing by counterterms that shift $\eta$ itself.
The physically quotable statement — "ordering survives at operating
noise" — is the renormalised one: absorb divergent/mass pieces into
$\varepsilon_r,\eta$ redefinitions pinned at the wedge edges, then
$\delta\Delta f_{ren}$ is the correction to the gap *at the same point
of the measured phase diagram*. The desk band
$2\times10^{-4}$–$1.9\times10^{-3}$ straddling gap/10 may be largely
counterterm, not physics.

**Why it matters.** Without the prescription, L48-09 compute can return
a number that neither kills nor confirms the caveat, because its sign
and size are prescription artefacts — the run-13 UV-sensitivity record
already warned of this.

**Kill test.** Desk: decompose the frozen-prescription estimate into
counterterm-shaped pieces (proportional to $\partial f/\partial\eta$,
$\partial f/\partial\varepsilon_r$ differences) vs remainder. If
remainder $\ll$ gap/10 at $\Theta=0.25$, fluctuation caveat dead under
the renormalised reading; if remainder still straddles, compute lane
proceeds with renormalised prescription frozen.

**Lane sketch.** Desk $\le$30 CPU-min, sequenced with PS-R48-3 cross
term (same minimiser, same prescription). **Kill condition:** as
stated. **Chain:** caveat killed or priced honestly $\to$ P4 ordering
statement at operating noise settled $\to$ **T1** scope, fork (c)
sharpened for Brandon (noise question becomes about $g(\eta)/\Theta$,
A48-03, not about gap survival).

## A48-08 — Interface $\sigma_\infty$: the $L_n$ series is the signal, fit the finite-size law instead of fighting it

**Idea.** L48-06 abstained because candidate $\sigma$ values span
161–5017 and the $w$-moment series falls $3271\to2005\to776$ with
$L_n$. A falling series is not noise; planar-interface free energies in
periodic boxes carry known finite-size structure — capillary-wave
broadening and interface–interface interaction $\sim e^{-L/\xi}$ or
power-law in $L$ depending on ensemble/constraint. The constrained
$m=-52/75$ object (lever-degenerate: $m_{D4}=m_U$) is precisely where
ensemble choice changes the $L$-law. Candidate: identify which
finite-size law the existing three points follow (desk fit against
candidate laws, $\xi$ from bulk spectrum), extrapolate
$\sigma_\infty$ with stated law, and compare against
$\sigma_{crit}=0.005519$ (quick check). If the law is exponential with
measured $\xi$, one larger box decides; if power-law with slow
exponent, the interface route is priced out by extrapolation error and
should be parked with that reason instead of abstained repeatedly.

**Why it matters.** Interface is one of three object routes that can
dethrone the droplet (A48-01 budget); leaving it in ABSTAIN limbo
blocks L48-11's trigger logic indefinitely.

**Kill test.** Desk fit: if no candidate law fits the three points
within their stated errors, candidate dead (series is ensemble artefact,
object must be re-posed). If a law fits and extrapolated
$\sigma_\infty$ interval excludes $\sigma_{crit}$ on either side,
interface question decided at desk grade; straddle $\to$ one priced
box, frozen.

**Lane sketch.** Desk first. **Kill condition:** as stated. **Chain:**
$\sigma_\infty$ decided $\to$ interface object in/out of A48-01 budget
$\to$ G-D3 object settled or re-aimed $\to$ **T1/T6**.

## A48-09 — K-B4a's successor is a defect-charge audit, not a bigger Noether search

**Idea.** K-B4a (D/I1) closes local finite-order Noether identities for
the v94 primitive. Gauge structure, if it is to exist without substrate
change, must then be emergent/composite — and in a crystal the
canonical emergent gauge-like sector is defect elasticity (Kröner
incompatibility, dislocation/disclination charges). The decidable desk
question: what is the defect charge algebra of the $D_4$ lattice —
Burgers vectors in the $D_4$ root lattice (abelian, translations) and
Frank vectors in the point group — and can any non-abelian structure
arise, or is the defect sector provably abelian-plus-point-group? If
abelian, "emergent non-abelian gauge from $D_4$ defects" is
closed-negative desk-side, and fork (b) collapses to: add internal
space, change substrate, or accept $E_6$ as label — sharpened on
evidence, deciding nothing for Brandon. If a non-abelian charge
structure exists, it is the first concrete T2 route not requiring new
primitives.

**Why it matters.** K-B4b/c as framed risk being larger searches of the
same type K-B4a just closed; the defect audit is a different, finite,
group-theoretic question with either-way value (FP7's lesson).

**Kill test.** Desk group theory with stated defect classes; kill =
charge algebra shown abelian $\times$ point group with no extension
class available at this order — candidate's positive hope dead, its
negative result is the deliverable. (Kill condition is on the hope,
stated in advance, per one-sided wording discipline.)

**Lane sketch.** Desk D/I1, parallel to any heavy window. **Chain:**
either outcome $\to$ fork (b) options re-ranked on evidence $\to$
**T2** subquestion moves; (C)-sketch value (handoff Q5) assessed
against a defect sector that does or does not need (C)'s extra
dimension to house charges.

## A48-10 — Extraction identifiability as a freeze gate with a witness, priced by run 48's two failures

**Idea.** L48-03 and L48-06 both died at extraction: objects not
identifiable as frozen (no embedding/registry; lever-degenerate
$m$), caught desk-side before heavy spend — the machinery working, at
the cost of two lane slots. The generalisable fix is an
**identifiability witness** at freeze: for every named object in an
EXP, exhibit one concrete instance (embedding, registry, scaling,
ensemble) with numbers, or the lane does not freeze. This is the
witness rule (gate 3, currently sunset-questioned for inapplicability)
applied to lane objects rather than Lean theorems — which also answers
the adjudication's sunset note: the witness *principle* caught nothing
in run 48 only because it was scoped to conditional Lean theorems,
while its object-level form would have caught both extraction failures
at freeze time instead of mid-run.

**Why it matters.** Two of thirteen lanes spent their slots on
unidentifiable objects; the witness costs desk minutes at freeze.

**Kill test.** Retrospective: apply identifiability-witness checklist
to run-48's thirteen freezes; if it flags $\ge$3 lanes that in fact
ran cleanly (false positives), checklist is mis-drawn, re-freeze once;
second failure kills it. If it flags exactly 03/06 (and 09's
prescription gap), adopt via methodologist — inside existing gate
budget (witness gate re-scoped, not a seventh check).

**Lane sketch.** Desk/methodologist. **Kill condition:** as stated.
**Chain:** freeze quality $\to$ lane slots stop dying at extraction
$\to$ every programme's pace; fork-independent, **T7**-adjacent
(formalisation of method).

---

## What this list does not do

No verdict, grade, or recount is changed or proposed for change. Bond
certificate, off-centring search, wetting v2, L48-09 compute, and
(C)-sketch as ranked in adjudication §6 are not re-proposed here;
A48-01/02/04/08 re-price or re-pose them, and the killer should treat
overlap with §6 as duplication where the content is the same. Fork
decisions and the A-11 identity question remain Brandon's.
