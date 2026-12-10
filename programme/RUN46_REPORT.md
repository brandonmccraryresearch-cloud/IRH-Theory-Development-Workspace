# IRH run 46 — report

Coordinator: Dragon (subagent, depth 1). Launched 2026-12-10T03:07Z on boot `61904b44-9fee-4dea-9570-7707146364c9`. Agenda `innovation-sprint-2026-12-02/RUN46_AGENDA_REFRAMED.md`, sha `f36b01ad…642b6b`. Local-compute mode; heavy lock shared with Theorem R waves 54/55. **Nine machine restarts** during the run (~05:01, 08:39, 10:36, 12:39, 14:35, 16:44, 18:37, 21:14, 23:29Z). Final boot `f4061fd7-a733-49ba-8911-deec18cfe09f`. Every step a restart interrupted was marked NOTDONE, quarantined by move, and rerun from frozen inputs; nothing was deleted. Grading UM-1 v3.1 / HLRE v5.1; one model family throughout, so **I1** everywhere.

## 1. Lanes and verdicts

| Lane | EXP (sha) | Verdict (frozen rule) | Grade |
|---|---|---|---|
| FP-PS-5 (lower wedge edge) | 4600 `bf948f10` (+A1) | **CONFIRMED-S5.** $P(e^2)(3e^2-1)^3$; root $0.567159902448139690\ldots$; upper edge $\sqrt{141/295}$; irreducible mod 7, 3 real roots, 89 primes 0 mismatches | **B / F / F2 / I1** |
| L46-R (G-D3 label, orientation-invariant) | 4601 `b27bc678` (+A1, A2) | **ORIENT-SOME**; FP-PS-1 not killed. PRIMARY "$D_4$ in any orientation": run 14 40/40, run 18 35/40; SECONDARY box-commensurate 39/40, 35/40; TERTIARY axis-star 9/40, 10/40. s38 is a strained $D_4$ (32 triads). Part (b) NOTDONE | C / E / F3 / I1 |
| L46-O (orientation prior) | 4602 `a21400f1` (+A1) | **AXIS-PREFERRED**; FP-PS-2 killed by K2. 11/42 axis ends, Wilson $[0.153,0.411]$ vs prior $1/97$ | C / E / F3 / I1 |
| L46-C (t01 at P2 without a box) | 4603 `b63c68b2` (+A1) | **STABLE** at both lattice constants; 0.44699 = transverse acoustic branch ×3 at $\mathbf q^*=0.4e_i$. $c_L^2/c_T^2\approx3$ **record-only** | C / E / F3 / I1 |
| L46-A0 (DC1/DC1b mountain-pass bounds) | 4604 `523001b5` | **DC1 ($4\varepsilon_r$) point NOTDONE** (n=8, 10 per-box BOUND; n=12 cap stall; n=16 gate-skipped). **DC1b ($9\varepsilon_r$) BOUND** at n=6, 7, 8 (per box). H0-KILL not fired | DC1: none. DC1b BOUND: C / E / F3 / I1 per box, with the CPU-overrun disclosure (R6) |
| L46-A (barrier $\varepsilon_r$-law at fixed $\eta$) | 4605 `f7cf185f` (+A1) | **G-NOTDONE.** No certified index-1 saddle at $2$, $4$ or $9\varepsilon_r$. e2 eeee certificate $1+4\times$oeee ($-1.20991\times10^{-4}$, $1.2\tau$); e4 oeee unconverged ($-0.0125313$ ×4 when converged by VA); e9 descriptive only; K-4 gated | Law band: none. Index data (e2 n=10, e4 n=8): C / E / F3 / I1, descriptive |
| L46-B | 4606 (never frozen) | **NOTDONE-DEFERRED** (coordinator 12:30Z: L46-A incomplete, restarts consumed time). Carried to run 47 | none |

Binding wording: DC1 is always "point NOTDONE" (corr 126). `Phi_box_upper` is a per-box bound on $\Delta F_{MP}(L)/64$, never a $\Phi$, never compared across boxes (corr 124). The barrier's $\varepsilon_r$-dependence stays **unestablished** (corr 97). G-D3 label choice is a **swappable assumption** (parent ruling b).

Pattern-seeker: 15 propositions filed 03:18:52Z (sha `4ce201a2…e2cb96e2`) before any result. Final dispositions (ADJ §P2.3): CONFIRMED 1, 10, 11, 13; KILLED 3; PARTIAL 2, 4, 5, 9, 12, 15; UNTESTED and carried to run 47 with live kill conditions 6, 7, 8, 14. 15/15 dispositioned.

## 2. Recount
`coord/recount46.log` (recount.py `17ff88cd`, inventory `e54d1127ac10` at IRH main `a53fa2c`, rc 0 under both Pythons, byte-identical, body identical to recount45): **90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap.** 33rd straight run with no change (run 45 was the 32nd). G-D3 OPEN.

## 3. Checks
- Verifiers (separate hands): Verifier-R GO / CONDITIONAL GO / GO (4600/4601/4602); Verifier-C GO (4603); Verifier-A0 CONDITIONAL GO (4604); Verifier-A CONDITIONAL GO (4605: band reproduced under both Pythons; e2 hinge certified, enclosure $[-1.21055,-1.20928]\times10^{-4}$ entirely below $-\tau=-1.01183\times10^{-4}$; distinct from translation, overlap 0.013).
- check_record: pass 1 (old checker `774071…`) rc 0 on 4600a–4603a both Pythons, tamper rc 1. Pass 2 (checker `de92cc60…`, AM-W54-CR2/CR3) rc 0 on 4604a and 4605a both Pythons, self-test rc 0; tamper T4604, T4605 rc 1 both Pythons.
- Grader (separate agent) pass 1 08:45Z and pass 2 19:05Z: `adj/ADJUDICATION.md`.

## 4. Corrections 107–140 (`RECORD_FIXES_run46.md`; applied notes in `RECORD_NOTES_run46.md`)
All ruled ACCEPT or ACCEPT-MODIFIED; none changes a band. Highlights: 107–110 Verifier-R (L46-R/O wording, C1 generator redesign); 111/116 wrong `observedBy` (new packets, not in-place edits); 112 check_record tightening (to checker maintainer); 114 L46-C decide code frozen after results (D3, admissible: frozen EXP text alone fixes the verdict); 117 EXP files made read-only; 120 note against run-45 record; 122 A0 CPU ≥5529 s over the 5400 s cap (band stands BOUND, disclosure mandatory, strict-truncation sensitivity: DC1b would be NOTDONE, not applied); 124 per-box bound only; 126 DC1 wording; 129 DC1b "≥2" even negatives; 133 e2 decided at eeee; 134 translation is a projection, report unconstrained counts too; 136 EXP-4605-A1 (DEV-6 pre-freeze window check); 138 converged e4 oeee citable as verifier-observed C/I1; 140 4605a has no checker row (VA_REPORT is the record of the independent route).

## 5. First-principles close review
Reviewer, killer and pattern-seeker were separate hands (spawned by the coordinator, R40-F-1108), all on boot `2a964142` (reviewer 20:29–20:36Z, killer 20:29–20:37Z, pattern-seeker 20:29–20:41Z). Files `coord/FP_REVIEW.md`, `FP_KILLER.md`, `FP_PATTERNS.md`. All I1; measured items cap C/I1, readings D/I1. No verdict, grade or recount changed.

- **Convergent finding (all three hands): the oeee ×4 negative is a carrier–envelope registry (pinning) mode, not a second physical instability.** Reviewer: it lies 0.998 (e2) / 0.955 (e4) in the span of carrier-shift and envelope-shift fields, orthogonal to translation to $10^{-10}$ (C/I1); its value is set by $\xi$, not $L$ (1.2% from n=8 to n=10 vs 56% box-mode spacing). Killer: 0.62 of its squared norm lies on an envelope-shifted-against-a-fixed-lattice direction vs $2\times10^{-5}$ for a random control (C/I1); every base field is centred on a crystal density maximum. Pattern-seeker (FP46-P1): the 4 is the $B_4$ vector representation on the four axes; a droplet centred on a crystal maximum has index $1+4=5$ exactly as observed; census 1/12/32/24/3 on $T^4$ ($\chi=0$). All three name the same consequence: an index-1 saddle may sit at a different centring — a hole (FP46-P2: $s=(\pi/2)(e_i+e_j)$, eeee-symmetric, seed with carrier signs $(-,-,+,+)$) or another carrier phase (FP review §2.1: only centre value 24 was ever searched; 0 and $-8$ were not).
- **Reviewer further:** e2's escalation had no power (GAD horizon $T=60$ vs e-folding time $\approx8.3\times10^3$; growth 1.007), so "returned to the base" is not evidence (corr 141); e2's negative is 2.7× the 6-ppp translation-pinning scale, so a grid origin is not excluded (corr 143); $\eta_{lo}$ depends only on $(S_{D_4}, S_{fcc}, \kappa)=(64/141, 16/45, 2)$, $\eta_{up}^2=1/(3-2S_{D_4})$ (corr 145); 0.44699 is a box-quantised TA level, not a gap (corr 146).
- **Killer attacks that land:** (i) L46-O wording — the box lattice itself favours the axis star (triad channels 56 vs 24 at $5\pi$, 32 vs 20 at $6\pi$), so "dynamically over-represented" claims an unseparated mechanism (corr 161). (ii) L46-A reading — the envelope-shift alternative belongs in R7's "What it does NOT show" (corr 164). Also corr 162 (L46-C wording guard), 163 (DC1b n=6 resolution note $1.07\times10^{-4}$). FP-PS-5, L46-A0 and L46-C's wording survive direct checks.
- **Pattern-seeker propositions:** FP46-P3 (pinning eigenvalue $\ln|\lambda|$ linear in $Rq_0$, slope $-0.732$; the $\tau$ index rule is a resolution cut — e2 sat at 1.196 τ); FP46-P4 (the 8/8 $6\pi$ nonD4 ends are one $A_2\oplus A_2$ product crystal, one-mode runner-up in the wedge for $|\eta|\gtrsim0.59$, ahead of fcc12, never below $D_4$; missing from the competitor set); FP46-P5 (orientation frequency monotone in resonant-triad count, or equivalently axis overlap — not yet separable); FP46-P6 (flow endpoints forced by $B_4$ symmetry, carry no selection information; A0 bounds unaffected); FP46-P7 (ooee 6-plet is a shape mode). Caveats: P3 rests on three points; P4 uses unoptimised phases; literature credits are from memory, not searched.
- **Freeze-ready lanes for run 47:** L47-FP2 (lead; alternative carrier phases, ~2.6 CPU-h, cap 4), L47-FP1 (e2 resolution test at 8 ppp, ~2.5 CPU-h, cap 3.5), L47-FP3 (rung saddle, ~1.6 CPU-h, cap 2.5, only if FP2 gives PHASE-NONE/ONE), L47-FP4 ($S_5$ genericity, ≤10 CPU-min), L47-FP5 (aliasing test, first draw measured then gated at 20 CPU-h cap); killer lanes K-A1 (re-centre e2 seed, ~1.5–3 CPU-h per centring, pre-step ≤10 CPU-min first), K-O1 (≤5 CPU-min), K-R1 (≤10 CPU-min), K-C1 (~15 CPU-min), K-L1 (≤10 CPU-min).
- **Proposed corrections 141–146 (reviewer) and 161–164 (killer)** are logged for the grader to rule; none changes a band, grade or the recount. FP corrections 148–160 are free for run-47 use (147 was taken by v-rec46 R1).

## 6. Disk
63 GB free at close. `run46/` 1.74 GB, of which w-a seed+work **1,734,592,915 B** (eigenvectors 96.9 MB; A0 seeds 378 MB; the rest the AM-4605-2 checkpoint dirs `w-a/work/ck_*`). This **exceeds** the parent-approved 0.6–1.2 GB. Kept under delete-nothing; prune is the parent's call. Run-43 quarantine and run-45 leftovers kept.

## 7. Needs Brandon / parent
1. G-D3 label: PRIMARY "$D_4$ in any orientation" is a swappable assumption; run 14 reads 40/40 under it, 39/40 box-commensurate.
2. Correction 97 manuscript fix (v95 l.616) still waits for Brandon.
3. Disk: prune or keep `w-a/work/ck_*` (1.73 GB vs 1.2 GB approved).
4. A0 CPU overrun (≥129 CPU-s past the 1.5 CPU-h cap; disclosed, band unchanged).
5. Correction 112 (check_record tightening) for the checker maintainer.
6. The uncommitted 9+/9− edit to `programme/v95/IRH_v95_draft.tex` in the IRH working tree is not run 46's and was not committed.

## 8. Open
G-D3; the barrier's $\varepsilon_r$-law (still no certified index-1 saddle off op — every off-op critical point found has the "1 + 4×oeee" structure); L46-B; L46-R part (b).

## 9. Lessons
R40-F-1109–1124, R40-S-612–616 in `agy-config/LESSONS.md`. Next: R40-F-1125 / R40-S-617.

## Close
Closed 2026-12-10 ~23:35Z in boot `f4061fd7-a733-49ba-8911-deec18cfe09f` (ninth restart ~23:29Z, after v-rec46 finished). Independent verifier v-rec46 **CONDITIONAL GO** (22:00–22:08Z, boot `1316a121`): all verdicts, grades and the recount reproduced with own code; sole condition R1 / correction 147 (packet 4603a fails checker CR2 on stage stamps; routed to the `check_record.py` maintainer). FP corrections 141–146 and 161–164 all ACCEPT, applied as record notes. FP_REVIEW.md present (reviewer + independent killer and pattern-seeker, all on one boot). Merge to IRH main as `run46/record-end`, commit `6a9da02`, merge `860ebee` (pushed, confirmed by `git ls-remote origin main`); follow-ups `c5b6eb5` (Close section) and `1be7c7a` (correction-number fix), both pushed; `ls-remote` confirms `1be7c7a`. Run-47 agenda `innovation-sprint-2026-12-02/RUN47_AGENDA_REFRAMED.md` written in the same turn (sha `c3686a171753`); it leads with L47-FP2 (alternative carrier phases / hole-centred seed) and carries L46-B with a frozen deferral trigger.
