# IRH run 45 — report (closed 2026-12-10)

Coordinator: Dragon (subagent). Boots: `f49c6e4b-a534-4f7b-b4e3-07b2a4af8577` (freezes, DC4, L45-2 solves, DC1b) and `a1b0f2e4-c5df-46db-bf3e-5bebe9bc28fc` (after the ~00:58Z runtime restart; interrupted steps quarantined and rerun). Local-compute mode; heavy lock shared with Theorem R wave 53. Grades UM-1 v3.1 / HLRE v5.1; single model family = I1.

## 1. Lanes and verdicts

| Lane | Source | Verdict | Grade |
|---|---|---|---|
| L45-1 = DC1 ($4\varepsilon_r$ barrier) | adopted from dimensionless conversion | NOTDONE (frozen); object index $\ge2$ (corr. 97) | — |
| R45-DC1b ($9\varepsilon_r$ barrier, lead) | EXP-4501b `fecef657` | NOTDONE (G3, G4 failed; many negatives in $p0$–$p3$) | — |
| R45-DC5 (barrier at $\eta=-0.60$) | EXP-4505 `ee58a1da` | KILL of PS-DC-6: ratio $0.157\pm0.025$ (0.167 vs record op) | C/F3/I1 |
| L45-2 (t01 local minimum, eigenvectors saved) | EXP-4502 `95e82166` | MET: first non-symmetry value 0.44699 (odd sector), KW enclosure $[0.446989506424,0.446989506435]$; Krylov completeness carried | C/F3/I1 |
| R45-DC4 (same-realisation $N=32$/$N=48$) | EXP-4504 `11e1ff76` | MET: s38 nonD4 on both, s01/s05 D4 on both; $N=32$ reruns bit-identical to run 14 | C/F3/I1 |
| L45-4 = DC2 (lower edge at $1/\sqrt3$) | adopted | KILL: edge 0.5671599 ($D_4$/fcc12 tie); upper edge $\sqrt{141/295}$ | C/I1 |

Pattern-seeker: 15 propositions filed 2026-12-09T21:39:22Z (sha `a646814e…8b64e`), all dispositioned in `adj/ADJUDICATION.md` (Amendments A1, A2 after the verifier).

Descriptive only (not barriers): DC1 $\Phi=1.570$ at $4\varepsilon_r$; DC1b $\hat\Phi=1.1773\pm0.0187$ at $9\varepsilon_r$. **The $\varepsilon_r$-dependence of the barrier is unestablished either way.**

## 2. Recount
`coord/recount45.log` (recount.py `17ff88cd`, inventory `e54d1127ac10`, rc 0): **90 total / 45 open / 27 / 14 / 4**, identical to run 44. 32nd straight run with no change. G-D3 OPEN.

## 3. Checks
- Checkers under conda 3.11.16 and system 3.12.3: L45-2 max diff $1.8\times10^{-15}$ / $8.5\times10^{-14}$; DC5, DC1b, DC4 checkers rc 0 both.
- check_record (with correction-96 tightening): E-4502a, E-4504a, E-4501b, E-4505a rc 0 under both Pythons; tamper copies rc 1.
- Independent verifier v-rec45: **CONDITIONAL GO** (`v-rec45/VREC45_REPORT.md`). All verdicts and the recount reproduced with own code; DC1 $p1$ eigenvalue $-0.0126772$ confirmed on the full $60^4$ grid. Required fixes: R1 (propagate corr. 97 outside the run tree) → corr. 102 + notice filed; v95 l.616 and MEMORY need the parent/Brandon. R2 (Builder-A pre-filing steps) → corr. 101 + ADJUDICATION A1. Both applied within run 45's authority.

## 4. Corrections 96–106 (`RECORD_FIXES_run45.md`)
96 check_record tightening; 97 DC1 not index 1; 98 run-17 "GRID drives s38" withdrawn; 99 GD3_RELABEL §6 factor; 100 DC5 short-ladder bias; 101 pre-filing builder steps; 102 propagate 97 (v95 l.616, conversion files, MEMORY); 103 DC3 E1 curve ~2× high at $\eta=-0.60$; 104 ladder bias quantified (now weakened by FP-PS-4: convergence follows tail length, DC5 possibly ~5% high; KILL unaffected); 105 PS-R45-14, PS-R45-8 killed; 106 FP separated hands.

## 5. First-principles close review (`FP_REVIEW.md`, `FP_KILLER.md`, `FP_PATTERNS.md`)
Reviewer (same-agent passes, depth limit) plus coordinator-spawned independent killer and pattern-seeker (I1). Findings:
- Breakdown: Newton-from-radial-seed is not a saddle method; index certificates must be all-sector; DC1b object is not a clean $D_4$ droplet.
- Scaling: near-operating barrier secant exponent ~2.7 in distance to the uniform spinodal $|\eta|=1/\sqrt3$ (C/I1) vs mean-field 1 in $d=4$ (D/I1); nucleus shrinks toward DC5, so not asymptotic. Envelopes are NWS-anisotropic (16× at op, 40× at DC5, C/I1), explaining the radial-envelope model's 4.63×/9.22× errors.
- Inherited assumptions: eigen-solver completeness; index along the whole ladder; one box = infinite space; symmetric axis-aligned saddle only; CRYSTAL endpoint = box-aligned $D_4$.
- New structure: t01's symmetry is $W(F_4)$ (power spectrum, C/I1); lower wedge edge $\eta_{lo}^2$ root of an $S_5$ quintic (SymPy only, C/I1); box at $L=5\pi$ holds 97 exact $D_4$ orientations (hidden orientation prior).
- **Most consequential:** s38's "nonD4" end is very likely a strained $D_4$ in an orientation the box cannot hold (C/I1). If confirmed, run 14's 39/40 may be 40/40 for the $D_4$ phase and the G-D3 label definition needs a ruling.
No verdict, grade or recount changed.

## 6. Disk
66 GB free. `run45/` 1.2 GB: `w-l1b/work` 704 MB + 56 MB quarantine against 140/250 MB priced; `w-l2/smoke` ~297 MB non-result. Run-43 quarantine (~1.1 GB) kept. Nothing deleted.

## 7. Needs Brandon / parent
1. v95 `IRH_v95_draft.tex:616` and the MEMORY line still state the barrier is not $\varepsilon_r$-free; corr. 97 makes that unsupported (manuscript edit = Brandon's word).
2. G-D3 label ruling: "D4 in any orientation" vs "box-aligned D4" (FP-PS-1), before any relabel lane's result is used.
3. Disk overrun above (delete or keep); L46-A would keep 0.6–1.2 GB of eigenvectors (>100 MB rule).
4. An uncommitted 9+/9− edit to `programme/v95/IRH_v95_draft.tex` sits in the IRH working tree; not run 45's, not committed.
5. Pattern-seeker updated a MEMORY.md line (Θ=0.25) while filing — confirm sanctioned.
6. Standing: physical noise read-off from a $\Theta_c$ curve; loosening-amendment list; GD3_RELABEL §6 fix (corr. 99).

## 8. Open
G-D3; the barrier's $\varepsilon_r$-law (no certified index-1 saddle off the operating point); t01 stability without a box (L46-C); s38 orientation reading; DC5 ladder bias sign/size.

## 9. Lessons
R40-F-1100–1108, R40-S-608–611 in `LESSONS.md`. Next: R40-F-1109 / R40-S-612.

## Close
Closed 2026-12-10 ~02:35Z in boot `a1b0f2e4-c5df-46db-bf3e-5bebe9bc28fc`. Verifier CONDITIONAL GO, fixes applied within run authority (out-of-tree items handed to parent). FP_REVIEW present. Merge to IRH main as `run45/record-end`, run-46 agenda `innovation-sprint-2026-12-02/RUN46_AGENDA_REFRAMED.md` written in the same turn.
