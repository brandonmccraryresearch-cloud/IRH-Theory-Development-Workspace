# Run-16 manuscript notes (status-note candidates for v94 / v95)

Author: w-rec16 (run 16 end-of-run record commit, Dragon subagent, I1), 2026-12-02. Branch `run16/record-end`, cut from main `54167d455506c25199e1c4f77a408f7a585965c7`.

**What this file is.** A list of manuscript-facing notes that follow from the three adjudicated run-16 rulings. **None is applied.** No `.tex` or PDF is edited on this branch, including `programme/v95/`. Every item touching a major revision waits for the deepest-research gate (Brandon's standing gate, 2026-11-04), and manuscript wording is Brandon's call. Line numbers refer to `programme/v95/IRH_v95_draft.tex` at main `54167d4` (sha256 `fd0d6edc67744d4b1d879276cf503f686ab42e09c695669af86852866eed3233`, unchanged since run 15) and `programme/v94/IRH_v94.tex` (sha256 `e69c95656cc237e09c71256b45f012a776bfaaaa319dea21a13bfb9540975993`). Each item names its source ruling (in `swarm/run16/adj/`) and that file's sha256. Text in quotation marks is copied from the ruling. Grades are those of the rulings; nothing here raises a grade or drops a scope qualifier.

**Scope note.** None of the three run-16 rulings proposes a direct `.tex` edit (a `grep` of the rulings for "manuscript", "erratum", "v94", "v95" and "status note" finds 0 hits in each). The items below are the ruled wordings any v95 status note on the same topic should follow. They are candidates only. The run-15 candidates in `RUN15_MANUSCRIPT_NOTES.md` stay in force except where superseded below.

## 1. G-D3 nucleation / noise selection — a-gd3

Source: `a-gd3_RULING.md`, sha256 `b23e4b8d48e0f85bd62e300a7d2b005361dea4a1c211e931fcba9af11b644b96`.

- **Where v95 stands.** v95 §gd3 (l.550–561) and the T1.1 summary (l.1161) still describe noise selection at $L=3\pi$ only; neither the $L=5\pi$, $N=32$ (run 14) nor the $N=48$ (runs 15–16) results are in v95. Candidate only: if v95 is updated past $L=3\pi$, the run-16 ruled wording supersedes the run-15 candidate for $N=48$: "'selects $D_4$' is reproduced on two code- and binary-independent integrators. The C/FFTW ETDRK4 route gives 80/80 $D_4$ (Wilson95 [0.954, 1.0]) and the Python semi-implicit route 72/72 (Wilson95 [0.949, 1.0]). The 72 paired keys agree in end class and member type, $|\Delta F|\le2.1\times10^{-14}$. Both routes share one initial-data draw by design. **B/F2/I1** (label-level F2, CLOSED_SCOPED)."
- **Scope qualifiers (required, a-gd3 binding scope rule).** "under prior U\* (Dragon's delegated choice, swappable)"; P2 $(r,\bar\psi)=(-0.5475,-0.2)$; $L=5\pi$; $N=48$; "noise drawn per grid node, σ=1e-3 (before mean subtraction)". U\* does not enter this single-point label but is carried anyway. "Box- and point-scoped; no infinite-volume claim." Do not cite it as "$D_4$ dynamically selected" in general.
- **Shared-initial-conditions disclosure (required, R1).** Label-level F2 certifies that the label does not depend on the integrator; it does not certify independence from IC sampling (both routes sample one draw of the IC ensemble).
- **dt.** "'dt-stable': 10/10 dt=0.005 pairs agree, $|\Delta F_{\rm exc}|\le6.3\times10^{-14}$. **C/F3/I1.**"
- **Hessian (R3.4).** If stability at $N=48$ is mentioned, use only the allowed wording: no negative eigenvalue in the computed low spectrum of the congruent operator at t01, ≥4 zero modes identified with the translations, multiplicities not certified (0.447 level ≥24 copies; neither Lanczos list is the true lowest 40), C/F3/I1. **Forbidden:** "local minimum" or "strict local minimum"; "inertia (0, 4, n−4)"; "exactly 4 zero modes" as a certified count; any multiplicity from an eigsh list; "≥20 copies at 0.5232"; the index residual 7.625e-2 as a value discrepancy.
- **T1.1.** Stays PARTIAL, sample-scoped: "No non-$D_4$ end; T1.1 not triggered, PARTIAL."
- **Cross-$N$ comparisons (PS-R16-4, grade D).** Any $N=32$ vs $N=48$ comparison must name the IC measure: all record generators use per-node σ, so per-mode amplitude at $N=48$ is $(32/48)^2$ of $N=32$; the observed differences are not significant (Fisher p 0.28–0.40).

## 2. G-A12 S2 (icosahedral signature, all-directions bound) — a-ga12

Source: `a-ga12_RULING.md`, sha256 `885fd272698ff061c9935c9afce239e8529fdd2a7db5766d536d74f3d2800984`.

- If v95 cites the S2 all-directions cover: "Coverage 93.769% ±0.054% stands (run-13 measurement; not re-measured)." Route B2a certifies "990 of 1003" run-13 main gap nodes at node level, "not integrated into the main tiling (C/I1, F3, one route)"; the new certificates "must not be read as a coverage change". S2 is OPEN (a-ga12 §R10); G-A12's first Status line (CLOSED-scoped, run 11) is unchanged.
- Ball residual: "residual unchanged, ball 0 0.4819 ru (21 gaps) and ball 1 0.4649 ru (8 gaps) (C/I1)". The guard reading ("the residual is enclosure-limited") is "C/I1, sample only"; A-1603 is NOT MET. Nothing certifies a ball box.
- Ball vertices: "ray discontinuities of the route's functional (hypothesis, grade D)" — never stated as a result.

## 3. G-E5 ($p=5$) — a-ge5

Source: `a-ge5_RULING.md`, sha256 `ddceb08ba454e85d2f8189564599656631b7c0a665f148822b8c0a826912b877`. G-E5 is Jacobian-conjecture work, not IRH physics; no v94/v95 note follows. If a Jacobian paper cites it: "$9171\le\deg\bar V\le40959$ (C/I1), not narrowed in runs 14–16"; "A 9-piece facstd cover of it (not a prime decomposition; degrees are ideal multiplicities …)"; "with the tops added by the degBound-13/14 std of $I_5$ … (no witness element named)"; "By purity these are uncut pieces of $V(\text{tops})$, not of $\bar V$." Forbidden: "the 9 components", "degree 126/84 components", "D-1602a met", "D-1602b met for F02/F11", "D-1502 half 2 met (run 16)", "68 per-chart runs", "T5(13)/T5(14) forms", "degree-13/14 elements", "generic degree = 1", and $\deg\bar W_{\mathbb Q}$ as "the char-0 degree".
