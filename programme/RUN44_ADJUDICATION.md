# RUN44_ADJUDICATION.md — IRH run 44 (G-D3), adjudicated 2026-12-09 ~21:20Z, boot f49c6e4b

Coordinator: run-44 coordinator (Dragon delegate). Baseline IRH main `e2b12dc`. Methodology UM-1 v3.1 / HLRE v5.1. All grades C/F3/I1 at most (single local operator family, one agent; Krylov completeness carried).

## Scope (correction 90)

Every statement below is about the **s13 non-$D_4$ competitor** at P2 $(r,\bar\psi)=(-0.5475,-0.2)$, $L=6\pi$, $N=48$ (`run34/w-gd3/d34c/full/P2_N48_m6_s13.npy`, sha `52de9fa8…357f`), using the run-43 D-43b c10 repaired even block (`ckpt_even_nodrop.npz`, sha `1659293b…5c6f`). **Nothing here is about the $D_4$ end state t01 at $L=5\pi$.**

## R1 — E-4401a (EXP-4401): MET, C/F3/I1

- Frozen partition row R1 holds with wide margins: $\sin\theta_{\max}=1.083\times10^{-5}$ (bar $10^{-3}$); near-null out-of-span $\le8.81\times10^{-6}$; first non-symmetry overlap with span$(g)$ $1.68\times10^{-6}$; near-null $|\theta|\le7.55\times10^{-8}$ and Galerkin $\gamma\in[-7.03\times10^{-8},4.09\times10^{-7}]$, all $\le10^{-6}$.
- Guards clear: shas match FREEZE.md; rfftn vs fftn route $5.7\times10^{-16}$; $\max|Y^TY-I|=6.7\times10^{-15}$; block and generators even to $10^{-15}$; $\theta_j$ vs checkpoint and vs fftn route $\le5.3\times10^{-17}$; boot unchanged in-step; rc 0.
- **Disposition of $\theta_0=-7.547\times10^{-8}$ (frozen rule): translation-attributed (discretisation-broken symmetry).** Out-of-span $2.5\times10^{-6}$, $|\gamma_{\min}-\theta_0|/|\theta_0|=6.9\%$.
- Reading (**grade D**, interpretation, v-rec44 R2): the discrete functional is invariant only under grid shifts. The block's Ritz values show one resolved negative translation-attributed value ($-7.55\times10^{-8}$; v-rec44 encloses it in $[-8.92,-6.17]\times10^{-8}$) and three near-null values of unresolved sign ($|\theta|\le1.3\times10^{-12}$). The positive Galerkin $\gamma$ values are upper bounds inflated by leakage into stiff modes, not eigenvalue curvatures. A grid-pinning (Peierls–Nabarro-type) maximum along one translation direction is consistent with this but is not tested. **Modulo the continuum translation orbit, no negative direction is found.** I do **not** call the discrete state a strict local minimum of the lattice functional: it has a $-7.5\times10^{-8}$ direction.
- Checker `chk44.py` (own complex-fftn operator, own k-grid, Cholesky bases): agrees at frozen bars under conda 3.11.16/NumPy 2.4.6 and system 3.12.3/NumPy 1.26.4 (max diffs: $\theta$ $1.8\times10^{-16}$, $\sin\theta$ $2.0\times10^{-8}$ against the $10^{-6}$ bar); negative control flips to KILL under both.
- Diagnostic (grade D): $\|\partial_i\nabla F\|/\|g_i\|\approx3.5\times10^{-8}$, against $\rho_i=\|Hg_i\|/\|g_i\|\in[0.0025,0.038]$. The large $\rho_i$ sit in stiff modes, which is why the angles stay $10^{-5}$. The non-stationarity bound is up to about 62% of $|\gamma_{\min}|$, so non-stationarity is not excluded as a contributor to $\theta_0$ (v-rec44 R2).

## R2 — E-4402a (EXP-4402): KILL by frozen rule; adjudicated a wiring-defect KILL, void as evidence about $H$

- Part 1 (Krylov–Weinstein): **K-MET.** Some even eigenvalue of $H$ lies in $[0.0203300271,\ 0.0203300546]$, margin $1.48\times10^{6}$ (set by the frozen allowance $e_{\rm fl}=1.366\times10^{-8}$; residual $7.67\times10^{-11}$). That needs no gap premise. Identifying it as the *first* non-symmetry eigenvalue rests on the carried Krylov-completeness premise (v-rec44 R1).
- Even probe (ncv 40): rc 1, NumPy `_ArrayMemoryError` at ARPACK eigenvector extraction. NOTDONE. No value was printed (correction 91).
- Odd probe (ncv 32): converged, four values $|w|\le1.12\times10^{-15}$, residuals $\le1.9\times10^{-14}$, giving frozen odd KILL and therefore E-4402a KILL.
- **Ruling.** The frozen probe operator $B_Py=P(M^{1/2}HM^{1/2}Py)+10^3\bar y$ annihilates the complementary parity sector. `wire44.py`, one matvec: $\|B_Py_c\|/\|y_c\|=2.3\times10^{-14}$ (odd probe), $1.7\times10^{-16}$ (even probe). The four values are rounding-leaked complement vectors, eigenvalues of the wiring and not of $H$. The KILL is recorded as the frozen verdict and is **void as evidence about $H$** (cf. run-16 R3.3). It is a defect in my EXP design: no frozen guard tested for an artificial null space (correction 93, lesson R40-F-1097).

## R3 — E-4403a (EXP-4403): KILL by frozen rule (inherited odd); same ruling

- Even (ncv 20, frozen script unchanged): converged in 246 s, $\{-1.6552\times10^{-7},-1.15\times10^{-12},-1.28\times10^{-14},3.31\times10^{-12},0.044538,0.155990\}$, giving even MET.
- Odd reused from EXP-4402 by its frozen rule, giving KILL. Same wiring ruling as R2. The even values are consistent with R4 to $10^{-15}$ relative, but under EXP-4403's operator their completeness is weaker (an artificial null space was available to ARPACK and was not taken), so they are not used for any grade.

## R4 — E-4404a (EXP-4404, frozen after R2/R3 were seen; genuine odd spectrum unseen at freeze): MET, C/F3/I1

- Deflated operator $B_cy=P(M^{1/2}HM^{1/2}Py_0)+10^3P_cy_0+10^3\bar y$. Complement-lift check $1000.0000000000$ (both sectors). Returned vectors' complement fraction $\le3.0\times10^{-16}$. Symmetry $\le2.1\times10^{-14}$. Own residuals $\le3.1\times10^{-12}$. Converged, boot unchanged, rc 0.
- Even ($k=6$, ncv 20, 275 s): $\{-1.6552\times10^{-7},\ -1.145\times10^{-12},\ -1.29\times10^{-14},\ 3.31\times10^{-12},\ 0.0445382,\ 0.1559897\}$. Exactly 4 near-null, 5th $\ge10^{-3}$, giving even MET.
- Odd ($k=4$, ncv 16, 553 s): $\{0.3752087,\ 0.3752087,\ 0.3803480,\ 0.3803480\}$ (two degenerate pairs, splitting $\le1.3\times10^{-13}$), giving odd MET.
- Partition re-applied under system Python (stdlib) gives identical verdicts. The negative control (odd min doctored to $-10^{-5}$) flips to KILL.
- **Freeze-timing disclosure (amended per v-rec44 R6):** EXP-4404 was written after the wiring-artefact KILL and after the EXP-4403 even values were seen. Its partition is EXP-4402's, unchanged, plus two wiring guards. The genuine odd spectrum had not been computed when it was frozen. However, run 22's positive odd minimum for this field (0.234896 in $H$) and PS-R44-8's MET prediction were already on record. So the odd MET **replicates a known sign with a different operator and algorithm; it is not a blind test**. EXP-4404's statement that the defect is "demonstrated by `wire44.py`" was written at freeze (20:55:13Z); `wire44` ran at 20:55:22–37Z. The defect was asserted at freeze and demonstrated afterwards (v-rec44 also reproduced it independently, $5.4\times10^{-15}$). That timing is why R4 is a separate claim and does not replace E-4402a. v-rec44 adds an independent odd check: a Rayleigh–Ritz bound for $B$ on run 22's stored odd block gives rigorous upper bounds starting at 0.38935, consistent with 0.3752.

## Combined allowed wording (C/F3/I1, scope above)

> At P2, $L=6\pi$, $N=48$, at the s13 non-$D_4$ competitor, the even-sector near-null space of the Hessian found by LOBPCG (run 43) equals the span of the four spectral translation generators to $\sin\theta\le1.1\times10^{-5}$. Its four values ($|\lambda|\le7.6\times10^{-8}$, one of them $-7.55\times10^{-8}$) are discretisation-broken translations. An even eigenvalue is enclosed in $[0.0203300271,0.0203300546]$ (Krylov–Weinstein, no gap premise), and under the carried Krylov-completeness premise it is the first non-symmetry one. Deflated restarted Lanczos on the congruent operator, a different algorithm with independent starts, finds exactly these four near-null values in the even sector and none in the odd sector, whose lowest congruent value is $0.3752$. Modulo the continuum translation orbit, no negative direction is found in the computed spectrum. Krylov completeness is a carried premise. This is not a gap closure and is not a statement about the $D_4$ end state t01.

## R5 — G-D3 and recount

G-D3 stays **OPEN**. The t01 local-minimum question is unanswered: there is no t01 eigenvector block locally. Recount 90 / 45 / 27 / 14 / 4, body identical to run 43 (`coord/recount44.log`, frozen `recount.py` sha `17ff88cd…d6d7`). Unchanged for the thirty-first straight run.

## R6 — Pattern-seeker dispositions (PROPOSITIONS.md filed 20:37:55Z, before any result; sha in `ps/PROPOSITIONS.sha256`)

| # | Disposition | Reason |
|---|---|---|
| PS-R44-1 | REGISTERED (partly tested) | Block and generators are even to $10^{-15}$ under the diagonal roll (consistent). The full 16-sector $(\mathbb Z_2)^4$ claim was not tested by any lane. It goes to run 45 as an operator-size reduction. |
| PS-R44-2 | KILLED (rank-one part) | $\gamma_{\min}$ matches $\theta_0$ (6.9% < 10%) and the disposition is translation-attributed, as predicted. But three $|\gamma|$ are $>10^{-9}$ ($3.7\times10^{-8}$, $1.8\times10^{-7}$, $4.1\times10^{-7}$), so the proposition fails its own frozen statistic. The rank-one picture itself is untested: the $\gamma$ are leakage-inflated upper bounds, and the Ritz values (one resolved negative, three unresolved near-null) are consistent with it (v-rec44 R2). |
| PS-R44-3 | KILLED (ρ magnitude); rest CONFIRMED | Predicted $\rho\in[10^{-6},10^{-3}]$; measured $0.0025$–$0.038$. The stiff-mode localisation (angles $10^{-5}$), the uninformative Davis–Kahan estimate (2.37) and diagnostic $<\rho$ all held. |
| PS-R44-4 | KILLED | $\rho_0=0.0112$ is not the smallest ($\rho_1=0.0025$). |
| PS-R44-5 | CONFIRMED | E-4401a R1 MET. |
| PS-R44-6 | CONFIRMED | Margin $1.4802\times10^6\in[1.466,1.496]\times10^6$; $r_4=7.7\times10^{-11}$. |
| PS-R44-7 | CONFIRMED | $\mu_0=-1.6552\times10^{-7}\in[-1.75,-1.58]\times10^{-7}$ (pred. $-1.668$, 0.8% off); exactly 4 near-null; $\mu_4=0.044538\le0.04493$. |
| PS-R44-8 | KILLED (value); structure CONFIRMED | Odd minimum $0.3752$, outside $0.45\pm0.05$. Ceiling $0.5191$ respected, no sign change, lowest pair degenerate. |
| PS-R44-9 | PARKED to run 45 | $N=56$ re-relax; not run here. |
| PS-R44-10 | ADOPTED as a run-45 design rule | No cross-$L$ difference of extensive $F$ in any barrier, rate or $\varepsilon$-threshold statement; densities or a commensurate box only. |
