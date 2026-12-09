# Run 43 adjudication (rulings adj-r43)

- **Coordinator:** closing subagent ff9e7d58, 2026-12-09.
- **Frozen inputs:** `coord/FREEZE.md` (16:25 UTC); EXP-4301 `57c62bef…52b1`, EXP-4302 `b88537c9…e8ed`, EXP-4303 `3bc196f8…7068`; `ps/PROPOSITIONS.md` `a6b74ab9…b853` (filed 16:24:40 UTC, before the freeze and before any result).
- **Baseline:** IRH main `4ea92f9`. Methodology UM-1 v3.1 / HLRE v5.1, single local operator: every lane caps at C/F3/I1.
- **Boots:** `fbbece77` (d43c, D-43 c10), `1ab9e37b` (lost the c08 target), `cde44835` (D-43 c08, D-43b c10 + c08). Two restarts, both NOTDONE re-runs (corrections 83, 84). Every verdict below was produced with its control in the same boot (PS-R39-5).

## Ruling adj-r43-1: D-43c (EXP-4303, claim D-4303a): **MET, R1-MET, C/F3/I1**

- Both arms rc 0, same boot, core probes "Core: Haswell" / "Core: SkylakeX", file sets equal.
- Output shas differ on every compared file (`ckpt_Y`, `ckpt_w`, three hist files: hist and eig arrays).
- Max $|\Delta\lambda|=6.314393452555578\times10^{-16}\le10^{-12}$. First matching row: R1-MET.
- Checker `d43c_chk.py`: PASS under system 3.12.3 / NumPy 1.26.4 and conda 3.11.16 / NumPy 2.4.6 (exact sha equality, $|d-d_{filed}|=0\le10^{-15}$, same region). Negative control (SkylakeX arm ← Haswell arm) → R2-KILL under both Pythons, as staged.
- Packet `w-gd3/review_D-4303a`: `check_record.py` rc 0 (both Pythons); manifest-only tamper rc 1.
- **Consequence (frozen in EXP-4303):** the tightening rule is adopted: any cross-boot comparison of non-converged solves pins `OPENBLAS_CORETYPE` (and records it in sysrec). Filed in LOCAL_COMPUTE_RULES.md and LESSONS (R40-F-1092).
- **Reading:** the BLAS kernel class changes bits but, on this 30-step prefix, eigenvalues only at the $10^{-16}$ level. Kernel class is a sufficient cause of bitwise cross-boot differences (bears on correction 70) but too small, at this prefix, to explain run 41's cross-boot TRUE-iteration differences by itself; that remains attributed only partially.

## Ruling adj-r43-2: D-43 cell c10 (EXP-4301, claim D-4301a, $c_{pre}=1.0$, $P_YMP_Y$): **MET, R1-MET, C/F3/I1**

- Control PASS (same boot, stale source sha unchanged, mode-4 resid $9.609960940\times10^{-8}$, TRUE j0/j1 400/400 maxiter-exits); price gate 2385.1 s ≤ 7200 s, frozen before the target.
- Wiring guard: `D43 proj_calls` j0 2402, j1 present and non-zero; $Y$ sha logged, Gram $\max|G-I|=7.5\times10^{-15}$. G-wiring passes.
- Target: $r_1=9.609960950646461\times10^{-8}$, $n_{in}=9.609960931258442\times10^{-8}$, $n_{out}=6.104393190649137\times10^{-12}$; TRUE iters 1200/1200; $r_1/F=0.4368$. Boundary distances all $>3\times10^{-10}$. $n_{out}<10^{-8}$ and $|r_1-n_{in}|=1.9\times10^{-16}\le0.02n_{in}$ → R1-MET.
- Checker `chk43.py` PASS both Pythons (max abs diff $\le4\times10^{-15}$, bar $10^{-12}$); negative control ($n_{out}:=2\times10^{-7}$, $F:=r_1$) → R2-KILL both Pythons.
- Packet `review_D-4301a_c10`: rc 0 both Pythons; tamper rc 1.

## Ruling adj-r43-3: D-43 cell c08 ($c_{pre}=0.8$; ran only because c10 MET): **MET, R1-MET, C/F3/I1**

- Third attempt (boot cde44835); attempts in boots fbbece77 and 1ab9e37b killed by restarts, quarantined, never read for values.
- Control PASS; gate 2355.3 s PASS (frozen 19:06:59 UTC in boot cde44835; the 2892.1 s figure belongs to the quarantined boot-1ab9e37b attempt, v-rec43 R1). Target: $r_1=9.609961092629037\times10^{-8}$, $n_{in}=9.609960921801077\times10^{-8}$, $n_{out}=1.8119861202722434\times10^{-11}$; TRUE 1200/1200; $r_1/F_{c08}=0.2630$ → R1-MET.
- $r_1(0.8)/r_1(1.0)=1+1.48\times10^{-8}$: the run-42 factor 1.781 disappears once the preconditioner is projected.
- Checker PASS both Pythons; negative control → R2-KILL both. Packet `review_D-4301a_c08` rc 0; tamper rc 1.

## Ruling adj-r43-4: D-43b cell c10 (EXP-4302, claim D-4302a; $P_YMP_Y$ because D-43 c10 MET): **MET, R1-MET, C/F3/I1**

- Repair: si-0 $k=3$ block re-solved from the stale columns, 42 iters, max residual $1.089\times10^{-6}\to7.416\times10^{-11}<10^{-9}$ → G-repair passes (control and target identical to all printed digits).
- Target: $r_1=7.670409093254416\times10^{-11}<1.1\times10^{-7}$; TRUE j0/j1 91/62, converged; $n_{in}=7.12\times10^{-12}$, $n_{out}=7.64\times10^{-11}$. B-boundary far. → R1-MET.
- Checker PASS both Pythons; negative control ($r_1:=2\times10^{-7}$) → R2-KILL both. Packet `review_D-4302a_c10` rc 0; tamper rc 1.

## Ruling adj-r43-5: D-43b cell c08 (run because D-43 c08 MET): **MET, R1-MET, C/F3/I1**

- Repair 45 iters, max residual → $6.377\times10^{-11}$. $r_1=7.199523740762832\times10^{-11}$, TRUE 93/66 converged. Checker PASS both, negative control R2-KILL both, packet rc 0, tamper rc 1.

## Mechanism finding (C/F3/I1 for each measured statement; the $G$-law form stays grade D)

What D-43 and D-43b support: (1) with the stale si-0 block kept and the preconditioner projected, the residual is pure in-span leakage, $r_1=n_{in}$ to $2\times10^{-16}$ relative, with $n_{out}=6\times10^{-12}$–$2\times10^{-11}$, and $r_1$ is $c_{pre}$-independent ($1+1.5\times10^{-8}$); (2) with the block re-converged (and the preconditioner still projected) the residual falls to the fresh-block level ($7.7\times10^{-11}$, $7.2\times10^{-11}$), matching runs 41/42's fresh values ($7.65$, $7.35\times10^{-11}$). So the stale floor is harness-side and not a property of $H$; the run-42 excess is removed by projecting the preconditioner. D-43b changes two things at once (repair and projection), so it does not show the repair alone suffices. The functional form $o=G(c_{pre})L$ (PS-R43-8) was not exercised and remains grade D. This discharges the G-D3 **provenance caveat** as a C/F3/I1 local finding; G-D3 itself stays OPEN (its open items are selection/nucleation, not this caveat).

## Pattern-seeker dispositions (all 10)

| ID | Prediction | Result | Disposition | Reason |
|---|---|---|---|---|
| PS-R43-1 | MET; $r_1,L\in[9.6099,9.6101]\times10^{-8}$; $o\in[10^{-13},10^{-10}]$; $\lambda_4=0.02033004084369257\pm6\times10^{-16}$ | MET; $r_1=9.60996\times10^{-8}$; $o=6.10\times10^{-12}$; $\lambda_4=0.020330040843691954$ (off by $6.2\times10^{-16}$) | **Register** (confirmed, with the $\lambda_4$ sub-prediction missed by $2\times10^{-17}$ outside its band) | Verdict, $r_1$, $L$, $o$ all inside; the eigenvalue miss is at rounding and recorded as is |
| PS-R43-2 | TRUE 1200; best in $[60,1200]$; control $r_1$ = target $\pm10^{-13}$ | TRUE 1200/1200; best j1 97; control $9.6099609400\times10^{-8}$ vs target $9.6099609506\times10^{-8}$ (diff $1.1\times10^{-16}$) | **Register** | All checked sub-predictions hold; $h_1[1]$ not read (no claim made) |
| PS-R43-3 | $r_1(0.8)/r_1(1.0)=1\pm10^{-6}$; MET | $1+1.48\times10^{-8}$; MET | **Register** | Confirmed |
| PS-R43-4 | $r_0\in[7.8,8.6]\times10^{-9}$; eig within $10^{-16}$, lean above | $r_0=8.1585\times10^{-9}$; eig $-8.927228848\times10^{-10}$ vs $-8.927228628\times10^{-10}$ (diff $2.2\times10^{-17}$, below) | **Register** (lean refuted) | Residual and tolerance hold; the direction lean was wrong |
| PS-R43-5 | shas differ; $|\Delta\lambda|\in[10^{-15},10^{-11}]$; near-null fail relative $10^{-12}$ | shas differ; $6.3\times10^{-16}$ (the relative-bar sub-prediction for near-null values holds: $6.3\times10^{-16}/5.6\times10^{-13}\approx10^{-3}\gg10^{-12}$) | **Kill** (magnitude part); sha and relative-bar parts registered | Difference is below the predicted floor; $\epsilon\|H\|$ is too pessimistic for a 30-step prefix. The absolute-bar recommendation is not needed: the frozen $10^{-12}$ absolute bar passed with 3 orders to spare |
| PS-R43-6 | KILL means wiring; operator-active proof | No KILL; `proj_calls` D-43 802 (ctrl) / 2402 (target), D-43b 182/124 and 186/132, $Y$ sha/Gram logged in every projected run | **Register** (tightening already adopted in the drivers) | The guard fired nowhere and the call counters are on file |
| PS-R43-7 | one-matvec test on $z$ | not run | **Park** | Superseded: D-43b exhibits a converged vector with fresh-level residual, which settles "floor not intrinsic" more strongly; kept as a cheap independent cross-check for run 44 |
| PS-R43-8 | excess $=G(c_{pre})L$; D-43b tol-limited MET or $r_1=2.29L_b$ | D-43b MET, tol-limited, $L_b=n_{in}=7.1\times10^{-12}\in[10^{-12},10^{-10}]$ | **Park** | The tol-limited branch matched, but D-43b ran with $P_YMP_Y$ (frozen rule after D-43 c10 MET), so $G$ was not exercised; the linear-response law is untested |
| PS-R43-9 | $o$ reported directly, in $[10^{-13},10^{-10}]$ | $o=6.10\times10^{-12}$ (c10), $1.81\times10^{-11}$ (c08), from the split | **Register** | Confirmed; the decider reads $o$ from the split |
| PS-R43-10 | $L$ vs $\lambda_4\|c\|$ within 0.1%; recount stays 90/45 | $n_{in}$ vs $\lambda_4\|c\|$: within $6.7\times10^{-6}$ relative per v-rec43 (the coordinator first cited pred_in_rel_diff, a different statistic); recount 90/45 | **Register** | Confirmed; the closure wording is adopted as a C/I1 mechanism statement, no grade moves |

## Recount

`coord/recount43.log` (frozen script `run19/w-rec19/recount.py`, sha `17ff88cd…d6d7`): **90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap**, body identical to `recount42.log`. G-D3 OPEN.
