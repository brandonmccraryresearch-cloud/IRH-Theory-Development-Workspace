# Run-15 manuscript notes (status-note candidates for v94 / v95)

Author: w-rec15e (run 15 end-of-run record commit, Dragon subagent, I1), 2026-11-29. Branch `run15/record-end`, cut from main `b7a20b2c9f22b6492897033cfdf528128b1e1f9b`.

**What this file is.** A list of manuscript-facing notes that follow from the three adjudicated run-15 rulings. **None is applied.** No `.tex` or PDF is edited on this branch, including `programme/v95/`. Every item touching a major revision waits for the deepest-research gate (Brandon's standing gate, 2026-11-04), and manuscript wording is Brandon's call. Line numbers refer to `programme/v95/IRH_v95_draft.tex` at main `b7a20b2` (sha256 `fd0d6edc67744d4b1d879276cf503f686ab42e09c695669af86852866eed3233`) and `programme/v94/IRH_v94.tex` (sha256 `e69c95656cc237e09c71256b45f012a776bfaaaa319dea21a13bfb9540975993`). Each item names its source ruling (in `swarm/run15/adj/`) and that file's sha256. Text in quotation marks is copied from the ruling. Grades are those of the rulings; nothing here raises a grade.

**Scope note.** None of the three run-15 rulings proposes a direct `.tex` edit (a `grep` of the rulings for "manuscript", "erratum", "v94", "v95" and "status note" finds no hit). The items below are the ruled wordings any v95 status note on the same topic should follow. They are candidates only.

## 1. G-D3 nucleation / noise selection — a-gd3d

Source: `a-gd3d_RULING.md`, sha256 `2ae876b00d686b0cf720e302860a12c496fdb81f88632a43a97f1273b77c4297`.

- **Where v95 stands.** v95 §gd3 (l.550–561) and the T1.1 summary (l.1161) describe noise selection at $L=3\pi$ only ("the sharpest open form of G-A5 and G-D3 is whether the basin fraction $p_{D_4}(r,\bar\psi,L)$ … tends to $1$", l.561). Neither the run-14 $L=5\pi$, $N=32$ result nor the run-15 $N=48$ result is in v95. Candidate only: if v95 is updated past $L=3\pi$, use the ruled wording, e.g. "at P2 $(r,\bar\psi)=(-0.5475,-0.2)$ on grid $N=48$, 72/72 seeds end in $D_4$ (Wilson95 [0.949, 1.0]), so the frozen rule reads 'selects $D_4$' at the realized $n=72$ … Grade C/F3/I1, single route", together with "The $N=32$ result (P2 'mixed', 39/40 per route) stands" and "A combined 80/80 is data, not a label."
- **Prior qualifier (required).** Any pooled sliver statement must carry "selects $D_4$ under prior U\*" with "(Dragon's choice, swappable)"; U\* was Dragon's delegated choice (Brandon, 2026-11-27 02:23 CST) and run 15 re-weights nothing (a-gd3d R7 item 5).
- **Scope (required).** "P2, $L=5\pi$, $N=48$. There is no infinite-volume claim and no claim at other $L$ or $N$." (R7 item 6). Do not cite it as "$D_4$ dynamically selected".
- **T1.1.** Stays PARTIAL: "$D_4$ lowest" here means only "no lower non-$D_4$ end was found" (R4); not a global-minimum statement. The $N=48$ Hessian is NOT RUN, so no stability claim at $N=48$ may appear.
- **Member degeneracy.** If v95 mentions the $D_4$ member-type ordering seen at $N=32$, the ruled reading is that the $D_4$ member types are energetically degenerate at $N=48$ to ≤5e−14 on both routes and the $N=32$ offset is gone (B/F2/I1 for 4 types; 5th type C/F3/I1); "No member ordering is claimed."

## 2. G-A12 S2 (icosahedral signature, all-directions bound) — a-ga12s3

Source: `a-ga12s3_RULING.md`, sha256 `c5622571a68d2ba8bd7d6e010a284adcf57f4b6dce81ad3e86dcffbfa8700e59`.

- If v95 cites the S2 all-directions cover: "Coverage 93.769% ±0.054% stands (run-13 measurement). Main chart: 1003 gap regions in the record." B2a certificates are "node-level certificates (check_partial sub), not yet integrated into the main tiling (C/I1, F3)"; no coverage change is supported. S2 is OPEN; the overall G-A12 grade stays F3 (S1 part unchanged).
- The run-14 explanation of the `sing` failures may be stated as: the 15 run-14 `sing` nodes "do not meet the zero set ($q_2\ge0$ by Lagrange; B/I1, F2; CLOSED_SCOPED)" — interval overestimation, not real crossings.

## 3. G-E5 ($p=5$) — a-ge5f

Source: `a-ge5f_RULING.md`, sha256 `59ae456859d88620e6331473c6613f9fd544a24f3dc0c3b2d63b677d371b008a`. G-E5 is Jacobian-conjecture work, not IRH physics; no v94/v95 note follows. If a Jacobian paper cites it: "$9171\le\deg\bar V\le40959$ (C/I1), not narrowed"; "By purity $\bar V\cap H_\infty$ has dim 2, so these are uncut pieces of $V(\text{tops})$, not of $\bar V$"; never write that $\bar V$ has 3-dimensional pieces at infinity (excluded by purity, a-ge5f R6).
