# ADJUDICATION — IRH run 48 (grader/adjudicator, 2026-12-12)

Desk only; no heavy job run for this adjudication. Read: `coord/`
(AGENDA48, FREEZE48, PROPOSITIONS, LEAD_RULINGS_0938Z, DISPOSITIONS,
STATE), `exp/REPORT_*.md`, `exp/AUDIT_L48-07.md`, `exp/EXP-4808.md`,
`exp/EXP-4801b.md`, PS responses, `adj/VERIFIER.md`,
`adj/VERIFIER_4801b.md`, `adj/VERIFIER_4804_4806.md`, `adj/VERIFIER_4807.md` (landed 22:16Z, PASS all 13 items), and
`ADOPTED_2026-12-11.md`. EXP-4703's frozen certificate definition was
re-opened for §2. This file supersedes `adj/ADJUDICATION_DRAFT.md`
where they differ (the draft left §2 open and L48-07 pending).

**Recount: 90/45/27/14/4, unchanged** (§2.3). **G-D3 OPEN. FP2
NOTDONE PARKED as a lane** (§2.4). Run 48 does not close until the
first-principles close review through main chat returns and the
methodologist runs (ADOPTED change 3; AGENDA48).

## 0. Grade rubric (explicit)

- **C/I1** — computation by one tool family, same model family
  throughout (I1), frozen EXP, measured exits, controls/margins as
  stated, verifier spot-check passed or discrepancies ruled in §3.
  The verifier is separated hands for checking; it does not raise
  independence above I1.
- **D/I1** — desk interpretation, proof, audit, or extraction finding
  by one agent, premise ledger stated; a second CAS engine is engine
  independence only, not agent independence.
- No lane earns B or above: no I2+ external verification, no
  rigorous-completeness proof, no kernel check in this run. Grades
  are awarded at, never above, the frozen caps (C/I1 compute /
  D/I1 interpretation). NOTDONE / ABSTAIN / PARKED / not-run lanes
  carry the grade of the finding actually made, or no grade where
  nothing was run; a cap is not a result.

## 1. Per-lane verdicts

| Lane | Verdict (frozen vocabulary) | Grade | Basis / scope |
|---|---|---|---|
| L48-01 cert lemma | **KILL** (lemma as stated); margin-10 calibration PASS | C/I1 arithmetic, D/I1 interpretation | Completeness cannot be supplied from records: Ritz values bound $\lambda_{\min}$ above only; script counterexample (residuals 0, `complete` True, true count 1 vs recorded 0). Missing lemma named exactly (threshold count at $-\tau$). Margin-10 is calibration, not validation (factor 10 chosen knowing $\sim111$). Verifier PASS. |
| L48-02 sector group + reps | **MET** | C/I1, D/I1 interpretation | Group = pairing dihedral via pair-swap + half-box translation; reps 1,4,2,4,4,1 (sum 16), exact under $Q_{sym}$, bounded ($\le3.4\times10^{-10}$) under saved $Q$. PS-R48-1 operator-transfer PASS ($\le4.91\times10^{-13}$ saved, $\le3.12\times10^{-14}$ $Q_{sym}$, parity exact) lifts the H gate. Form binding: sector labelling only; no index verdict. |
| B-02 threshold count | **MET, probabilistic** (hole single-o 0, site control 1) | C/I1 compute, D/I1 interpretation | Frozen kill conditions met; remainder distance-to-round $\sim10^{-67}$ vs 0.35 bar; sign margins $\sim10^{11}$. Explicitly **not rigorous completeness**: a missed mode orthogonal to all probes is probability-zero, not excluded. Verifier packet-in-full PASS, D1–D4 minor (§3). |
| L48-05 floor-cause B-03/B-05 | **KILL / KILL** (deflation dead; preconditioner route dead as frozen), with D5 wording ruling below | C/I1 compute, D/I1 interpretation | B-03 plateau res0 $2.1228\times10^{-5}$ unchanged; B-05 V1/V2/V3 floors $1.944/1.850/1.133\times10^{-5}$, V3 misses the $2\times$ kill line $1.075\times10^{-5}$ by 5.4%, none reaches res0 $<10^{-5}$. PS-R48-4 scope: hole oeee only, transfer to bond/rung not claimed. |
| L48-07 audit + bond | Audit **MET**; bond **INCONCLUSIVE / NOTDONE** (methods disagreement) | Audit D/I1 (C/I1 arithmetic); bond search record C/I1, interpretation D/I1 | Audit: bond reading is method-gated, not hole-outcome-gated; FP4 kill does not fire. Bond: method (i) GAD maxit exhausted, polish returned to base $\Delta F=242.873$; method (ii) string/climb $\Delta F_{ii}=87.703076848047$, rel. residual $6.46\times10^{-11}$; reldiff 1.769 vs $10^{-7}$ bar. No certificate/count run per freeze; census prediction (index 4, $3\oplus1$) **neither confirmed nor falsified; falsifier not-run, not survived**. $Q_{ii}$ banked uncertified (sha `4f7863d8…`), not RETURNS (1.4135), distance to hole 1.3367. PS-R48-7 scope: symmetric point only. |
| L48-01b hole completion | **MET, frozen wording verbatim:** "index-1 completion under margin-10 + probabilistic threshold-count standard (C/I1)" | C/I1 compute, D/I1 interpretation | Total negative 1 (eeee 1, other reps 0, multiplicities applied); margin-10 all reps, min margin factor 111.25 vs 10; eeee counts conclusive total 1 at hole and site; single-o carried 0/1 with transfer bound; site control total 5 as recorded; guard {UNIFORM, CRYSTAL-D4}; not RETURNS (1.3434); F-1122/F-1114 fields in every rep. Verifier PASS all 14 items, V1 minor. Whether this satisfies G-D3a is §2 — the proposer correctly did not claim it. |
| L48-03 wetting | **NOTDONE** (by extraction); ABSTAIN on the inequality | D/I1 extraction finding (C/I1 cap, no result) | $\sigma_{U,A_2A_2}$/$\sigma_{A_2A_2,D_4}$ not identifiable at freeze (no embedding, scaling, or registry); no profile values quoted, no heavy run; wetting neither killed nor shown. PS-R48-2 one-sided wording adopted (ruling R2) for any re-freeze. Verifier PASS. |
| L48-06 interface $\Delta F$ | **ABSTAIN** (interface neither killed nor wins) | C/I1 | Amended R1 object $\Delta F_{int}=\sigma_{constrained}(m=-52/75)(8\pi)^3$, factor $1/2$ and $\theta=1/2$ throughout. Candidate values span 161–5017 across ensembles/$L_n$; $w$-moment $L_n$ series still falling $3271\to2005\to776$; systematic spread exceeds any candidate difference/3, and upper-bound-type values cannot kill. Sharpest smaller question stated ($\sigma_\infty$ vs $0.005520$ under a vanishing-distortion constraint). Verifier PASS. |
| L48-04 bulk slack | **KILL at tested points only** (truncation threat dead at $\lvert\eta\rvert=0.660$ and $0.62926$, $\varepsilon_r=$ e4 path, $3\pi$ box, symmetry-constrained $A_2\oplus A_2$ definition) | C/I1 | Full gaps $+0.0031307190$ / $+0.0026533913$, error $\sim1.0$–$1.4\times10^{-5}\ll$ gap/3, gap/error $\approx300/190$. Unconstrained $A_2\oplus A_2$ seed collapsed to a rotated $D_4$ star at 0.660 (disclosed; that value is not $A_2\oplus A_2$ bulk $f$); quoted $f$ is tier-constrained. No wedge-wide claim; P4 stands as stated. Verifier numbers PASS; V4804-1 wording ruled in §3 (lead acceptance 20:14Z, caveat travels). |
| L48-08 K-B4a | **PASS as frozen and repaired** (decision audit: FP7 not killed; K-B4a desk proof complete, premises P1–P3 closed) | D/I1 | No nontrivial local finite-order Noether identity for $E$ and the stated evolution laws of the v94 primitive, generator class in-statement per PS-R48-5 amendment (ruling R4), MPFC law included and covered by the $t$-normal argument (verifier-confirmed). **Not** "no gauge fields in IRH", **not** T2 closed; K-B4b/c and the (C)-sketch remain open; nothing decided for Brandon. Verifier PASS with one CANNOT-CHECK (P3 quotation not re-opened; nontriviality caveat is in the premise). Second engine (Singular 4.4.1 + SymPy) does not raise I1. |
| L48-09 fluctuation desk | **TRIGGER-COMPUTE / ABSTAIN** on signed correction (not KILL) | C/I1 desk estimate, D/I1 interpretation | Central band $2\times10^{-4}$–$1.9\times10^{-3}$ straddles gap/10 at gap $0.002659$ ($\lvert\eta\rvert=0.620$); kill condition does not fire; no reordering claimed (sign, $\Theta$ conversion, cutoff, $\psi$ reading all prescription choices). Verifier PASS. |
| L48-10 $A_2\oplus A_2$ barrier | **Conditional, not run** (trigger unmet: L48-03 NOTDONE) | — (no grade) | Object depends on the wetting verdict; correctly not frozen/run. |
| L48-11 two-centre search | **Conditional, not run** (trigger unmet: L48-06 ABSTAIN) | — (no grade) | One-sided search sequenced after L48-06; correctly not frozen/run. |
| L48-12 conserved census | **PARKED** (capacity) | — | Reopen: fork (a)/(b) direction known. |
| L48-13 hole finite-size | **PARKED** (capacity; below threshold on hand-2 score too) | — | Reopen: L48-01 lemma lands + idle heavy window. Note the lemma KILLED and L48-01b completed under a different standard; the reopen condition as worded needs re-stating by the methodologist/lead before any re-freeze (§5). |

### 1.1 D5 ruling (L48-05 control wording) and amended sentence

The verifier's FAIL stands as a wording/control-reporting failure;
the kill numbers stand. The correct random control
(res0 $2.122698\times10^{-5}$) nominally beats true deflation
($2.122751\times10^{-5}$) by $5.3\times10^{-10}$ (relative
$2.5\times10^{-5}$), so the scripted marker flags
`random_control_helps: true`, verdict
`B03_KILL_or_control_failure_B05_KILL`. Under the frozen literal
wording (EXP-4805: random beating true deflation kills the mechanism
interpretation), **the literal wording governs**: the mechanism
interpretation is not established, and `REPORT_4805`'s "random
deflation does not help" is struck. Practically both plateau
unchanged at $\approx2.123\times10^{-5}$ and no mechanism was
claimed in the verdict, so B-03/B-05 KILL are unaffected. Amended
sentence, which governs every quotation of this lane:

> "Random deflation (correct orthogonalised form) plateaued at
> res0 $2.1227\times10^{-5}$, nominally $5.3\times10^{-10}$ below
> true deflation's $2.1228\times10^{-5}$; under the frozen literal
> control wording the script flags `random_control_helps: true`, so
> no deflation-mechanism interpretation is claimed — both plateau
> unchanged and the B-03 kill (res0 $\ge10^{-5}$) stands either way."

## 2. THE ruling: L48-01b vs G-D3a's closure condition

### 2.1 Ruling (verbatim, for quotation)

> **RULING: SATISFIES-SCOPED.** L48-01b's "index-1 completion under
> margin-10 + probabilistic threshold-count standard (C/I1)"
> satisfies the G-D3a subcondition "a certified off-op index-1
> saddle exists at some centring" (EXP-4703) **scoped to: the e4
> hole centring, at C/I1, under the margin-10 + probabilistic
> threshold-count standard as frozen in EXP-4801b, with the residual
> premises named in §2.2 carried in every quotation.** It does not
> establish rigorous completeness, does not certify the e2 point,
> does not establish a barrier value or an $\varepsilon_r$-law
> (G-D3b), and does not close G-D3. The hole point may be quoted as
> "index-1 at the e4 hole centring under the margin-10 +
> probabilistic threshold-count standard (C/I1), G-D3a subcondition
> satisfied-scoped" — never as "certified saddle" without that
> scope, and never as rigorous.

### 2.2 Reasons

1. **What "certified" meant in the closure condition.** EXP-4703 §2
   step 5 froze CERTIFIED index 1 as: total count below $-\tau$
   exactly 1 with multiplicities, every subsector *complete* in the
   code sense (largest computed Ritz value $\ge-\tau$;
   "completeness beyond the computed block is carried as a
   premise"), every subsector converged (residual
   $\le10^{-5}\max(1,\lvert\lambda\rvert)$), guard passes,
   $\Delta F_{hole}<\Delta F_{site}$ same-box, at e2 or e4. The
   closure condition was therefore never a rigorous-completeness
   condition: completeness was a carried premise for *every*
   subsector, at grade cap C/F3/I1. Judging L48-01b against a
   rigorous standard the closure condition never imposed would move
   the goalposts after the result.
2. **Where L48-01b is stronger than the frozen definition.**
   (a) Completeness in the two deciding classes is no longer a bare
   premise: eeee has a fresh conclusive threshold count (total 1,
   remainder $5.12\times10^{-70}$ vs 0.35 bar) and single-o a
   conclusive count (0; site control 1) carried to $Q_{sym}$ under a
   stated perturbation bound ($\max\lvert V-V_{sym}\rvert=
   2.1\times10^{-10}$ vs deciding margin $0.002353$). (b) Reps are
   exact by construction on $Q_{sym}$ with operator-level transfer
   proved (PS-R48-1), replacing EXP-4703's explicit-sector running
   at equal or better scope. (c) Site control through the identical
   pipeline returns index 5 with counts as recorded; guard passes;
   not RETURNS; $\Delta F=87.6164<88.0838$ same-box; F-1122/F-1114
   fields present. Every EXP-4703 element except (3) is met or
   exceeded.
3. **The one formal deviation: convergence bar.** The single-o rep
   stalls at res0 $2.11\times10^{-5}$, above EXP-4703's absolute
   $10^{-5}$ convergence bar (the same stall L48-05 proved
   incurable by deflation/preconditioner as frozen). Margin-10
   replaces it for sign purposes. This is a real standard change,
   frozen prospectively in EXP-4801b before the window, not applied
   retroactively to old records — but it must be named, which the
   scoped wording does.
4. **Margin-10 calibration.** Factor 10 was chosen knowing the
   record margin $\sim111$ (REPORT_4801: calibration, not
   validation), so margin-10 *as a threshold* carries no independent
   validation. What carries the sign is not the factor: the located
   single-o Ritz pair $\theta_0=+0.002163712$ with residual
   $2.11\times10^{-5}$ puts an eigenvalue in
   $[\theta_0-r_0,\theta_0+r_0]$, entirely above $-\tau$, with
   margin factor $111.25$ — an order beyond the calibrated bar and
   $11\times$ beyond it on the deciding pair. Calibration weakness
   therefore does not bind at the observed margin; it would bind
   for a future point landing near factor 10, and any such point
   must not inherit this ruling.
5. **Probabilistic completeness.** The counts are randomized:
   remainder estimators $\sim10^{-70}$/$10^{-67}$ against a 0.35
   conclusive bar, deciding residuals $\sim10^{-14}$, controls
   exact. Formally, a missed mode orthogonal to the stage-1 Krylov
   space and all 32 probes is probability-zero, not excluded, and
   no rigorous error-probability bound is stated. That is exactly
   a C/I1-grade completeness, stronger than EXP-4703's carried
   premise, weaker than proof. The scope in §2.1 says so.
6. **Residual premise for uncounted reps.** eeoo/eoeo/eooo/oooo
   (eig0 $0.0245/0.0246/0.1649/0.1671$, converged, min margin
   factors $\ge58780$) were not counted; completeness there remains
   a premise of the same kind EXP-4703 carried for all subsectors,
   now confined to reps whose located spectrum is far from $-\tau$.
   It is part of the scope, not hidden by it. A rigorous upgrade
   would count these reps (priced contingency exists) and replace
   the probabilistic count with a controlled-inner-solve inertia
   proof; until then "rigorous" is not available at any wording.

Net: satisfies-scoped, not satisfies outright (deviations 3, 5, 6
are real), and not "does not satisfy" (that would demand of
L48-01b a rigor the closure condition itself never demanded, and
would discard a completion stronger than the frozen definition in
every element but the convergence bar).

### 2.3 Recount: no move, justified

**90/45/27/14/4 stands.** (i) AGENDA48 pre-committed, before any
result: "No lane below, on any outcome, by itself closes a gap or
moves the recount — each moves a named subcondition." G-D3a is a
subcondition of G-D3; satisfying it scoped does not close G-D3,
whose barrier-law half (G-D3b) is unmeasured and whose rate
relevance is still exposed to the object routes (wetting
NOTDONE, interface ABSTAIN, off-centring unsearched). (ii) No other
lane closes a gap: K-B4a closes a primitive-internal subquestion
(T2 NOT MET), L48-04 kills a truncation threat at two tested
points, the rest are method/scope results. Moving the recount on a
subcondition would double-count it when/if G-D3 itself closes.

### 2.4 Status wording going forward

- **G-D3: OPEN.** G-D3a subcondition satisfied-scoped at e4 hole
  (C/I1, §2.1 scope). G-D3b (barrier law) is now the binding
  sub-question and is unmeasured; it was blocked on G-D3a and is
  no longer blocked by it, but no law lane ran.
- **FP2: NOTDONE PARKED as a lane.** Its PHASE bands required
  HOLE-1 at e2 and/or e4 under EXP-4703's definition with bond
  control; e2 was not completed and the bond control is
  INCONCLUSIVE/NOTDONE, so no PHASE band is awarded retroactively.
  The e4-hole subcondition FP2 was hunting is satisfied-scoped via
  L48-01b. FP2 reopens only for a named purpose (e2 completion, or
  a barrier-law lane under a new freeze), not as a re-run of the
  e4 hole hunt.

## 3. Corrections log (numbered; corrected figures govern)

1. **D1 (B-02, minor):** REPORT_48B02 first-chunk figures
   (33.64 s, 0.210 s/apply, projected 2797 s) are pre-fix; final
   marker 34.74 s, 0.217 s/apply, projected 2888 s. GO/re-price
   unchanged.
2. **D2 (B-02, minor):** frozen MINRES-residual diagnostic not
   recorded (fixed $m$ governed as frozen; diagnostic only).
3. **D3 (B-02, minor):** stage-2 probe seed 48022 pinned in code,
   not stated in freeze; seed continuity across the in-window fix
   CANNOT-CHECK (pre-fix code not retained).
4. **D4 (B-02, minor):** $\approx2674$ s total excludes superseded
   reruns; inclusive 2760.8 s, still under 3600 s cap.
5. **D5 (L48-05, FAIL wording):** ruled in §1.1; amended sentence
   governs. Kill numbers stand.
6. **D6 (L48-05, minor):** B-03 cost "$\approx125$ s" not
   reproduced from markers (88.0 s checkpoint-final + B-03 +
   random3 + stall); cap 600 s not approached under any accounting.
7. **V1 (L48-01b, minor):** lane total "$\approx4538$ s"
   understates its components (4578.7 s) and log-span total
   (4583 s) by $\approx41$–45 s; corrected $\approx4579$–4583 s
   vs cap $\approx6792$ s governs.
8. **V4804-1 (L48-04, FAIL procedural/wording, numbers PASS):**
   dropped $6\pi$ box + scatter vs A1 drop-order conditional;
   assumed optimiser $10^{-6}$ in place of measured scatter.
   Lead acceptance recorded 20:14Z; adjudication concurs and
   conditionalises: kill wording is tested-points-only with the
   box-term caveat travelling in every quotation. REPORT_4804's
   "Kill fires as frozen" is overreach and is struck in favour of
   §1's wording.
9. **V4804-2 (minor):** $N30$ units re-added by queue beyond A2's
   reduced plan (inside cap/window; A2 timeouts NOTDONE, D4 $N30$
   convergence-only). Centre $\mu$-sensitivity unmeasured
   (negligible; error line should say measured at 0.660 only).
   Tier spread "$\le10^{-9}$" rounds $1.07\times10^{-9}$.
10. **V4806-1 (minor):** ensemble exploration expanded beyond the
    frozen 4 units without a recorded re-price; cap tracked and
    held (1763.3/1800 s); outcome ABSTAIN, no claim inflation.
    "161–5017" top end is a maxiter-unconverged unit (disclosed);
    excluding fine units the span is 161–3893, ABSTAIN unaffected.
11. **Python-version disclosure (L48-01b/bond):** L48-01b chunks ran
    system `python3` (scipy 1.11.4); bond seed then hit a
    `minres(rtol=)` incompatibility in that interpreter (exit 1,
    NOTDONE-environment) and retried under conda python (scipy
    1.17.1), frozen code unchanged. No L48-01b chunk hit that path;
    margins/counts decisive by orders of magnitude. Disclosure
    accepted (verifier V3: scipy version labels appear only in
    STATE/report assertion, not in chunk logs — interpreter change
    and TypeError are logged); interpreter + scipy version belong
    printed in every future chunk log.
12. **OPENBLAS pin changes across boots:** Haswell (10:00Z window,
    fine) → segfault rc139 $\times2$ in dense eig after restart
    (boot `0e0d0a17…`, AMD EPYC) → Zen pinned and verified
    (11:46Z freeze; boot `3b4372b1…` probe PASS, L48-01b ran) →
    conda python + Zen segfaulted at 22:01Z (boot `de1140f9…`) →
    recorded re-pin amendment A-4807-1 to Cooperlake, probe PASS,
    all bond overflow chunks under that pin. Never unpinned;
    memwait never lowered. Ruling: the pin is boot- **and**
    interpreter-specific; the window-entry probe is mandatory
    after every restart, and a segfault chunk is NOTDONE, never a
    failure count. (Ops checklist item for the methodologist, not
    a new counted gate, §5.)
13. **A-4805-2 timing CANNOT-CHECK:** exact pre-rerun timing of the
    second random-control amendment cannot be checked from the
    retained record (single file mtime); both amendments recorded
    in STATE 11:08Z before any B-05 variant, so no B-05 result is
    affected. Recorded as a record-keeping gap, not a verdict gap.
14. **Extraction corrections (pre-result, correctly handled):**
    L48-03/L48-06 objects not identifiable as frozen (lever
    degenerate $m_{D4}=m_U=-52/75$; literal $\Delta F$ would have
    won by construction on a $\sim-2.43\times10^4$ bulk term) —
    caught desk-side before heavy spend, R1/R2 amendments adopted
    pre-result. MPFC law (v94 l.151) missing from EXP-4808 freeze
    scope — corrected via R4, proof covers it. L48-09 comparison
    gap corrected ($0.002659$ at $\lvert\eta\rvert=0.620$, not
    $2.9\times10^{-4}$, which is the melted point). $A_2\oplus A_2$
    unconstrained collapse to rotated $D_4$ disclosed, constrained
    $f$ quoted. None of these reached a verdict in uncorrected
    form; that is the freeze/extraction machinery working.
15. **Report wording overreach (complete list found):** REPORT_4805
    random-control sentence (item 5); REPORT_4804 "as frozen"
    (item 8); REPORT_4806 range top end (item 10); REPORT_4801b
    lane total (item 7); REPORT_48B02 first-chunk/total figures
    (items 1, 4). No report called the hole point a certified
    saddle, claimed rigorous completeness, or moved the recount;
    verifier sweeps confirm.

16. **Bond verifier V1–V3 (minor):** search cumulative
    $\approx2771$ s excludes seed attempt 1/probes/segfault
    probe/distances; all-in log-span 2942 s vs 3750 s cap governs
    if quoted. GAD best-point it-0 identified by exact
    $dF$/rel_res match + code min-rel_res rule (END line prints no
    iteration); mechanism verified. Scipy labels per item 11.

## 4. Pattern-seeker dispositions audit (vs `coord/DISPOSITIONS.md`)

| ID | Impact | Lead disposition | Audit | substance-changed (audited) |
|---|---|---|---|---|
| PS-R48-1 | H | Kill-test run, proposition killed, lemma adopted | **Concur.** Operator transfer PASS; H gate on L48-02 lifted by test. | Y |
| PS-R48-2 | H | Adopted one-sided wording (R2) | **Concur.** Kill test itself deferred (object not identifiable); H gate parks with that reason, L48-03 NOTDONE, no MET claimed — gate lifted time-boxed, not satisfied. Wording must be in any EXP-4803 v2 freeze. | Y |
| PS-R48-3 | M | Adopted-deferred | **Concur.** Cross term undecidable without L48-04 minimiser at ruling time; minimiser now saved, so the deferral reason has expired — test is a run-49 candidate (§6). L48-04/L48-09 verdicts travelled alone, as required. | N (yet) |
| PS-R48-4 | M | Adopted scope wording | **Concur.** Desk spacing check run (spacing does not separate floored/converged); L48-05 chain scoped, bond transfer not claimed. | Y |
| PS-R48-5 | H | Adopted amendment (R4) | **Concur.** Generator class in-statement, third scope row, MPFC added; H gate on L48-08 lifted by adoption + verifier spot-check. | Y |
| PS-R48-6 | M | Adopted as scheduling invariant, substance Y | **Disposition accepted, substance overstated.** No incidence-matrix test or written response is in the record, and no drop rule was amended; branch diversity was protected in practice, which is consistent with the proposition but is not the proposition being adopted. Audited substance-changed **N (yet)**; flips to Y only when the methodologist codifies a branch-protecting drop rule for run 49, recorded then. | N (yet) — lead's Y corrected |
| PS-R48-7 | M | Registered, scope adopted | **Concur.** Symmetric-point scope frozen into EXP-4807; bond INCONCLUSIVE/NOTDONE so the falsifier did not run; off-centring seed unsearched, run-49 candidate. | N (yet) |

Audited tally: **substance-changed 4 Y / 3 N (yet)**, vs lead's
5 Y / 2 N (PS-R48-6 corrected). H gates: PS-R48-1 lifted by test;
PS-R48-2 lifted time-boxed with wording adopted (target NOTDONE);
PS-R48-5 lifted by amendment. No H gate stands open against any
MET awarded in §1.

## 5. Gate budget, catches, sunset, parked list

**Gate budget 6/10** (ADOPTED cap 10; four slots free; no new gate
proposed — the python/pin probe, item 12, is an ops checklist item
inside the computation gate's machinery, not a seventh check).

| # | Check | Catch this run |
|---|---|---|
| 1 | Preregistration freeze | Yes: extraction no-goes caught pre-heavy (L48-03/06); R1/R2/R4 amendments pre-result; D5 literal wording available to rule on; L48-01b standard frozen before the window it decided. |
| 2 | Computation gate | Yes: every compute verdict capped C/I1, probabilistic scope enforced in wording; second CAS engine correctly not counted as independence. |
| 3 | Witness rule | No catch, no opportunity: no conditional Lean theorem in this run. Sunset note below. |
| 4 | Separated hands (builder mechanical, verifier spot-check) | Yes: D5 FAIL, V4804-1 FAIL, D1–D4/D6/V1/V4804-2/V4806-1; B-02 packet in full + every load-bearing verdict checked. This gate paid for itself this run. |
| 5 | First-principles close review | Pending: through main chat, close-blocking, no cap. Run 48 is not closed until it returns. Exempt from sunset demotion. |
| 6 | Pattern-seeker disposition gate | Yes: 3 H propositions, all dispositioned before close; PS-R48-1/2/5 changed a lemma, a kill wording, and a theorem statement. Exempt from sunset demotion. |

**Sunset notes for the methodologist:** no check is demoted on this
run. Checks 5–6 are exempt. Checks 1, 2, 4 all caught. Check 3
(witness) had no applicable object; recommend the methodologist
record whether its 2-wave sunset clock runs only on waves/runs
containing a conditional Lean theorem — demoting it for
inapplicability would remove the S5 protection where it matters.
Adjudication/recount remains procedure inside check 4, not a
separate counted check.

**Parked list update** (cap 10 per programme; named items now 7):
FP2 (reopen: e2 completion or barrier-law lane, new freeze; §2.4),
FP1, L47-B, FP5 (carried, conditions unchanged), L48-12 (reopen:
fork (a)/(b) direction), L48-13 (reopen condition to be re-stated,
§1), **bond signature `GAD-maxit3000-bestpoint-it0-methods-disagree`**
(new; reopen: new freeze waiving/repairing method-(i) acceptance
for the banked $Q_{ii}$ point, or a repaired GAD maxit/best-point
rule by copy). Not parked: L48-03 (NOTDONE, v2 candidate), L48-06
(ABSTAIN terminal), L48-09 (TRIGGER-COMPUTE), L48-10/11
(conditional, triggers named). Held slots (A-02/A-06 behind
L48-05 kills; A-04/A-05) need re-scoping before any freeze, per
AGENDA48.

## 6. Run-49 candidate ranking (input to methodologist/lead, not an agenda)

Heavy-track ranking by decisive value per priced cost; desk items
marked ◆ can run parallel to any heavy window and should not queue
behind it.

1. **Bond $Q_{ii}$ certificate/count** — cheapest live falsifier:
   point already banked ($\Delta F=87.703$, residual
   $6.46\times10^{-11}$), census prediction index 4 / $3\oplus1$
   untested. Needs a new freeze (method-(i) acceptance waived or
   GAD rule repaired) + reps verified on $Q_{ii}$ (8 predicted
   classes) + margin-10/count standard as in L48-01b. Either
   outcome is decisive for the census underpinning the hole
   reading; confirmation also validates the §2 standard on a
   second centring.
2. **PS-R48-7 off-centring seed** — the rate-relevant object the
   symmetric bond point cannot govern: single droplet displaced
   along one pinning direction, RETURNS-checked against
   hole/site/bond, $\ge$42 CPU-min class, one-sided. Directly
   probes whether the §2 saddle governs the rate or an asymmetric
   index-1 saddle sits below it. Sequenced after/with bond (same
   family, shared machinery).
3. ◆ **PS-R48-3 cross term** — deferral reason expired (L48-04
   minimiser saved); desk estimate $\le$30 CPU-min under
   REPORT_4809's frozen prescription. Until it runs, L48-04 and
   L48-09 verdicts must keep travelling alone; cheap combinability
   insurance for the H3 wording.
4. **EXP-4803 v2 wetting** — object route with the largest
   consequence if it holds (droplet saddle is the wrong object),
   but the most expensive candidate (proposed cap 6 CPU-h;
   registry-minimum scan, PS-R48-2 one-sided wording mandatory,
   constrained bulk $df$ at same $m$ from L48-04). Freeze only at
   the re-priced cap, never the inherited 30 CPU-min.
5. **L48-09 compute** — one-box Hessian spectra of both crystals at
   $\eta=0.620988$ + stated $\Theta$ conversion, log-det ratio at
   $\Lambda=1.5,2,3$. Prices the fluctuation caveat P4 currently
   carries unpriced at $\Theta=0.25$; decisive only with the
   cross term (item 3) attached.
6. ◆ **(C)-sketch** — desk, decision value audited nonzero
   (EXP-4808 §1: moves §0/(a), conditionally (b)); fork-dependent,
   so its priority is Brandon's §0 answer's to set, not this
   ranking's. Queued, not frozen; H6 branch must be stated or the
   fork-(b) cell is void.
7. **V3-strengthened preconditioner** — lowest: margin-10 + count
   already bypasses the floor for certificate purposes (§2), so
   this buys only a route to the absolute convergence bar, i.e.
   rigor cosmetics unless a rigorous-completeness upgrade (count
   uncounted reps + controlled inertia proof) is chosen as a
   programme goal — in which case it re-ranks with that package,
   as a new freeze, not a retry.

Also owed regardless of ranking: FP close review through main
(close-blocking), methodologist close (component priority for
run 49, PS-R48-6 drop-rule codification, L48-13 reopen re-statement,
witness-clock clarification), and the §3 corrections carried into
any quotation of run-48 results.
