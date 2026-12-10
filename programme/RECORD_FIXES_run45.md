# RECORD_FIXES_run45.md — IRH run 45 corrections (start 96)

## 96: correction-94 tightening applied to check_record.py
Applied 2026-12-09 ~21:38Z (boot f49c6e4b). An executed control/checker row with nonzero exitCode now fails unless the row declares `"notdoneDeclared": true`. Backup `check_record.py.pre-run45.bak`. New self-test (fixture = run-44 E-4401a packet; mutate a control row to rc 1 → rejected; add notdoneDeclared → accepted) passes under conda 3.11.16 and system 3.12.3 (5/5 tests OK both). Re-run over run 41–44 packets (R40-F-1094): 13/13 rc 0, zero nonzero-exit findings. Tightening, so no Brandon word needed.

## 97: DC1's $4\varepsilon_r$ object is not index 1
Builder-B's all-sector Hessian check (`w-l1b/logs/x_t2_4x_n10.log`, rc 0, boot a1b0f2e4) finds a translation-constrained negative eigenvalue $-0.012677$ in the $p1$ class besides $p0$. EXP-DC1's frozen G3 checked $p0$ only. DC1 verdict unchanged (NOTDONE) but $\Phi=1.570$ is not a barrier. "Barrier is not $\varepsilon_r$-free" (REPORT/MEMORY/conversion text) is unsupported: the dependence is unestablished. Parent to correct MEMORY and check the applied v95 patch wording.

## 98: run-17 "GRID drives selection for s38" withdrawn
R45-DC4 (MET) shows the same continuum IC ends nonD4 on both $N=32$ and $N=48$ at matched $\tilde D$. Run-14 and run-17 s38 draws were different realisations. Relabel as a realisation effect.

## 99: GD3_RELABEL §6 factor
$(32/48)^2$ holds $\sigma$ fixed and changes $\tilde D$ by $16/81$; the matched-$\tilde D$ factor in normalised coefficients is 1. File lives in the dimensionless-conversion dir; not edited from run 45.

## 100: DC5 op ladder extrapolation vs record
Run-45 short ladder ($n\le18$) extrapolates the op barrier to $126.75\pm3.83$; record long ladder ($n\le32$) gives $119.06\pm0.03$. Ratio verdict uses a common method; KILL holds with either ($0.157$ / $0.167$). Short-ladder extrapolations of $\Delta F^*$ are biased high by ~6% at this decay length; future lanes must ladder to convergence.

## 101: Builder-A t01 steps ran before PROPOSITIONS filing (verifier R2)
v-rec45 found Builder-A ran `sym45.py` (21:35:30Z) and two price-mode solves (21:38:09Z, 21:39:05Z) before PROPOSITIONS.md was filed at 21:39:22Z. The solves recorded no eigenvalues, none feeds the EXP-4502 decision rule, the roll check was re-run after the 23:26:10Z freeze, and the pattern-seeker had no access to them, so PS blindness holds and the L45-2 verdict (MET, C/F3/I1) is unchanged. The run rule "predictions filed before any result" was broken in letter for setup/pricing steps. ADJUDICATION's "filed before any lane result" is amended (see ADJUDICATION.md, Amendment A1). Lesson: launch builders only after the PS filing sha is recorded, including pricing runs.

## 102: propagate correction 97 (FP_REVIEW proposed 101; verifier R1)
Places that still state the barrier's $\varepsilon_r$-dependence as established: IRH v95 `programme/v95/IRH_v95_draft.tex:616` (merge 658baea, still at 773a589) — manuscript edit, Brandon's word / parent; dimensionless-conversion IMPLICATIONS.md §3 items 3, 7, 8 and §4 G-A10 row; GAP_IMPACT.md lines 230–231 (the "15.6%" G-A5 tolerance has no basis); ADVANCEMENTS.md line 42; RESULTS.md DC3 caveat; DC3 README line 29; first-principles-runs-2026-12-09/REPORT.md; MEMORY.md line (parent). Replacement wording: "unestablished — DC1's $4\varepsilon_r$ object has index $\ge2$, so $\Phi=1.570$ is not a barrier". Run 45 edits none of these files; a notice is filed in the conversion dir (CORRECTION_97_NOTICE.md).

## 103: DC3 barrier-shape curve E1 (FP proposed 102)
E1 assumes a fixed envelope-to-full-field ratio; refuted at one point (4.63 at $\eta_{op}$, 9.22 at $\eta=-0.60$). E1 overstates $\Phi(-0.60)$ by ~2× (0.620 vs 0.311), so the $\Theta_c$ reading aid is ~2× high there. DC3 is frozen: annotate, do not edit. Grade C/I1 (one point).

## 104: correction 100 quantified (FP proposed 103)
On the record's operating-point ladder the short-ladder bias is positive in every window: +4.7% (Aitken) / +6.2% (exp fit) at $n\le18$, +0.7% at $n\le22$; below 1% once the largest box is ~6.6 droplet radii. Rule: ladder to $\ge7$ radii or report the bracket [largest-box value, extrapolation]. DC5 reached 7.99 radii; KILL unaffected.

## 105: pattern-seeker dispositions (FP proposed 104)
PS-R45-14 (droplet-size ratio) KILLED: measured 0.677; DC5 nucleus is geometrically smaller (half-max radius ratio 0.717, same box). PS-R45-8 KILLED for the first non-symmetry direction (zero power on the occupied shell).

## 106: FP review separated hands
FP_REVIEW.md's killer and pattern-seeker passes were same-agent (depth limit). Independent killer and pattern-seeker were spawned by the coordinator (FP_KILLER.md, FP_PATTERNS.md); results recorded in RUN45_REPORT.
