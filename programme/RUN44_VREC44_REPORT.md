# VREC44_REPORT.md — independent verification of IRH run 44 (G-D3, s13 competitor)

- **Verifier:** v-rec44 (did not build any run-44 artefact). Written 2026-12-09 ~21:40Z.
- **Environment:** boot_id `f49c6e4b-a534-4f7b-b4e3-07b2a4af8577`; at start, uptime 51 min (21:16:46Z), load average 6.67 (another job was holding the heavy lock). The own-operator check ran under the heavy lock with `ulimit -v 4194304` and threads pinned to 1. Its boot was the same at start and end (uptime 3321.83 → 3384.77 s). Wall time 62.9 s, peak RSS 2104 MB.
- **Pythons:** conda 3.11.16 / NumPy 2.4.6 (heavy check) and system 3.12.3 / NumPy 1.26.4 (partitions, check_record, recount).
- **Files written (only under `v-rec44/`):**
  - `vrec44_check.py`, `vrec44_check.json`, `vrec44_check.log`
  - `vrec44_partition.py`, `vrec44_partition_{sys,conda}.json`
  - `recount_vrec44_{sys,conda}.log`
  - `tamper_copy/`
- Nothing outside `v-rec44/` was edited, deleted or killed. The run-43 `restart_*` quarantine is untouched: two dirs, 527 MB and 568 MB.
- **Independence:** my checks are same-model and same-programme, so **I1**. They can confirm or break the record. They cannot raise any grade.

## 0. Frozen inputs

All 14 shas listed in FREEZE.md and in Amendments A1/A2 match the files on disk:
- EXP-4401…4404
- `e44_lib.py`, `e44a.py`, `e44b_probe.py`, `e44c_probe.py`, `wire44.py`
- `decide44.py`, `decide44c.py`
- `run_lanes44{,b,c}.sh`

The field sha is `52de9fa8…357f` and the block sha is `1659293b…5c6f`, both matching. The PROPOSITIONS sha matches `ps/PROPOSITIONS.sha256`.

## 1. Own operator: E-4401a and Part 1 (check 1)

I wrote my own code for this and imported nothing from run 44. It uses:
- a complex `fftn` route with its own integer k-grid;
- Löwdin (Gram$^{-1/2}$) orthonormalisation in place of QR;
- $\sin\theta_{\max}$ computed as $\|(I-QQ^{\mathsf T})Q_v\|_2$, a different formula from the lane's $1-\cos^2$.

Inputs check out: $\omega^2\in[-0.5475,\,61503.4525]$, $\psi$ is roll-invariant to $3.1\times10^{-15}$, and $\max|Y^{\mathsf T}Y-I|=6.7\times10^{-15}$.

| Quantity | v-rec44 | e44a.json | max diff |
|---|---|---|---|
| $\theta_j$ | $-7.5470252\times10^{-8},\,-6.0\times10^{-14},\,1.30\times10^{-12},\,-2.54\times10^{-13},\,0.020330040844146$ | same | $1.3\times10^{-16}$ |
| residuals | $7.42,0.63,1.05,7.23,7.67\times10^{-11}$ | same (fftn route) | $1.2\times10^{-18}$ |
| $\|g_i\|$ | $1317.14,1549.71,1604.96,1653.77$ | same | $0$ |
| $\rho_i$ | $0.01121,0.00251,0.03758,0.02703$ | same | $4\times10^{-15}$ |
| $\gamma$ | $-7.0259\times10^{-8},\,3.699\times10^{-8},\,1.8201\times10^{-7},\,4.0881\times10^{-7}$ | same | $6.8\times10^{-17}$ |
| $\sin\theta_{\max}$ | $1.08325\times10^{-5}$ | $1.08324\times10^{-5}$ | $1.6\times10^{-10}$ |
| out-of-span | $2.51,4.25,8.72,8.81\times10^{-6}$ | same | $10^{-18}$ |
| first non-sym overlap | $1.684\times10^{-6}$ | same | $10^{-17}$ |
| KW interval | $[0.0203300271092,\,0.0203300545791]$ | same | $2\times10^{-16}$ |

Generators: their odd part is $\le9.6\times10^{-16}$ relative, and the block's odd part is $0$. **Reproduced exactly.** The values the adjudication quotes ($1.083\times10^{-5}$; $\theta_0=-7.547\times10^{-8}$; $\gamma\in[-7.03\times10^{-8},4.09\times10^{-7}]$) are correct.

## 2. Wiring claim (check 2)

I implemented both the frozen EXP-4402 operator $B_Py=P(M^{1/2}HM^{1/2}Py)+10^3\bar y$ and the EXP-4404 deflated operator myself, using a different random seed (777) from `wire44.py`. Results, as $\|B\,y\|/\|y\|$:

| Vector | EXP-4402 probe | EXP-4404 deflated |
|---|---|---|
| Odd probe, complement vector | $5.4\times10^{-15}$ | $1000.0000000000$ |
| Even probe, complement vector | $3.0\times10^{-17}$ | $1000.0000000000$ |
| Own-sector control vector | $1.0014$ (odd), $1.0015$ (even) | — |

**Confirmed:** the EXP-4402/4403 operator annihilates the complementary parity sector, and the deflated operator lifts it. In the odd run, the four values with $|w|\le1.1\times10^{-15}$ and residuals $\sim1.9\times10^{-14}$ are exactly what ARPACK returns when it reaches this null space. It is correct to rule them wiring eigenvalues, void as evidence about $H$.

## 3. Krylov–Weinstein logic (check 3)

**Theorem.** For symmetric $H$, a unit vector $v$ and any real $\mu$, $\min_\lambda|\lambda-\mu|\le\|(H-\mu)v\|$.

The theorem applies here:
- $v_4$ is even and mean-zero.
- $H$ commutes with $P_0$ and with the roll, so it is symmetric on that invariant subspace.
- $\theta_4$ is the Rayleigh quotient and $v$ is normalised to $10^{-15}$.

**Rounding allowance.** $e_{\rm fl}=10^3\epsilon\|H\|_{\rm est}=1.366\times10^{-8}$. Two estimates of the floating-point error in $Hv_4$:
- **Measured:** the two independent FFT routes for $Hv_4$ differ by $2.1\times10^{-12}$ (absolute). $e_{\rm fl}$ is about $6\times10^3$ times that.
- **Worst-case style:** $\epsilon\log_2 n\,\|\omega^2\|_\infty\approx3\times10^{-10}$. $e_{\rm fl}$ is about $45$ times that.

So $e_{\rm fl}$ is a generous overestimate. It is a heuristic allowance, not interval arithmetic, which is consistent with grade C.

**K-MET holds:** lower end $0.0203300271>0$, margin $1.48\times10^6\ge10^3$.

**Extra (mine):** the same theorem gives $\theta_0\in[-8.92\times10^{-8},-6.17\times10^{-8}]$. So the lattice Hessian has a resolved negative even eigenvalue. The other three near-null Ritz values ($|\theta|\le1.3\times10^{-12}$) lie inside their residual intervals around $0$, so their signs are unresolved.

**Scope defect (→ R1).** KW proves that *an* eigenvalue lies in the interval, with no gap premise. It does **not** prove that this is the *first* non-symmetry even eigenvalue. That identification needs completeness:
- LOBPCG (run 43), or
- ARPACK on $B$ through the congruence ceiling. If $\mu_6=0.156$ is truly the sixth $B_{\rm even}$ value, then $\lambda_6\ge0.4525\cdot0.156=0.0706$, so $0.02033$ must be $\lambda_5$.

Both routes carry the Krylov-completeness premise. The adjudication (R2 bullet, Combined wording) and RUN44_REPORT ("$\lambda_4\in[\ldots]$ (Krylov–Weinstein, no gap premise)") join "first non-symmetry eigenvalue" to "no gap premise" in the same sentence.

## 4. Odd sector (check 4)

I used run 22's stored odd block `run22/w-gd3/d22a/hess/ckpt_odd_nodrop.npz`:
- sha `f3615d0c…a75e`, 12 vectors;
- same field: its record has grad rms $5.7949\times10^{-9}$, identical to e44a;
- even part $0$.

**$H$ on run 22's block.** With my operator, the Ritz values of $H$ on this block are $0.2348964973$ (pair), $0.2426479$ (pair), …, $0.2693379$. This reproduces run 22 to about $10^{-15}$. Residuals are $4\times10^{-8}$–$9\times10^{-7}$. So $H_{\rm odd}$ has an eigenvalue within $4\times10^{-8}$ of $0.234896$.

**Courant–Fischer test of the ARPACK minimum.** I solved the Rayleigh–Ritz problem for $B$ on $\mathrm{span}(M^{-1/2}Z)$, i.e. $Z^{\mathsf T}HZ\,c=\mu\,Z^{\mathsf T}(\omega^2+1)Z\,c$. This gives rigorous **upper bounds** on the 12 lowest $B_{\rm odd}$ values: $0.38935$ (pair), $0.39937$ (pair), $0.46793$, ….

- The ARPACK minimum, $0.3752087$, lies below the first bound, $0.38935$. That is consistent: it would be a contradiction only if ARPACK's minimum were above the bound.
- The congruence ceiling, $\lambda^{\rm odd}_{\min}/\min(\omega^2+1)=0.234896/0.4525=0.5191$, is respected.
- The degenerate-pair structure matches.

**Two different operators and algorithms agree.** LOBPCG on $H$ (run 22) and deflated ARPACK on $B$ (run 44) both find no negative or near-zero odd value. By Sylvester's law of inertia that is the only comparison that transfers between $H$ and $B$, since signs are preserved. The values themselves differ, as expected. Completeness is still carried.

## 5. Frozen partitions re-applied by hand (check 5)

`vrec44_partition.py` is written from the EXP text, not from `decide44*.py`. It recomputes Part 1 from $\theta$, the residuals and $\epsilon\|H\|$, not from the stored KW fields. Its output is byte-identical under both Pythons.

**E-4401a**
- Guards G1–G6 all clear. Nearest boundary: none within 1% of any threshold. The near-null $|\theta|$ and $|\gamma|$ are far from $10^{-6}$, and no $\theta$ is within $3\times10^{-10}$ of $-10^{-9}$.
- R2 (KILL) is false. R1 is true, so **MET**.
- $\theta_0$ disposition: out-of-span $2.5\times10^{-6}\le10^{-3}$ and $|\gamma_{\min}-\theta_0|/|\theta_0|=6.9\%\le10\%$, so **translation-attributed**.

**Part 1:** K-MET (margin $1.48\times10^6$; not near $10^3$ or $0$).

**E-4402a**
- Even sector: NOTDONE (rc 1, no JSON).
- Odd sector: all W and B guards pass; $|w|\le10^{-6}$, so KILL.
- Overall: **KILL**.

**E-4403a**
- `probe2_odd.json` is a byte copy of `probe_odd.json`, as EXP-4403's rule requires: EXP-4402's odd probe ended with rc 0.
- Even sector: MET (4 near-null, 5th value $0.0445\ge10^{-3}$). Odd sector: KILL.
- Overall: **KILL**.

**E-4404a**
- W guards pass in both sectors: lift $1000.0000000000$ in $[999,1001]$; complement fraction $\le3.0\times10^{-16}$; symmetry $\le2.4\times10^{-14}$; residuals $\le3.1\times10^{-12}$; converged; same boot; wall time $\le553$ s.
- B guards: clear.
- Even sector: MET. Odd sector: MET (min $0.3752$).
- Overall: **MET**.
- The negative control (`probe3_odd_NEG.json`) gives KILL.

**All six frozen verdicts and the disposition reproduce.**

## 6. Record packets (check 6)

`check_record.py` returns **rc 0** on all four review dirs under both conda 3.11.16 and system 3.12.3. Every artefact copied into a packet is byte-identical to its `w-gd3/` original.

Own tamper control, on copies under `v-rec44/tamper_copy/`:
- Both copies first pass with rc 0.
- I then flipped one byte in `review_E-4404a/probe3_even.json` (byte 472) and one in `review_E-4401a/verdicts44.json` (byte 306). I chose different victims from the builder's.
- Result: **rc 1** under both Pythons, with a manifest-digest mismatch reported in both the target row and the checker row.

**Defects found:**
- (a) **run_chk44.sh records a false rc.** The line `echo "$(date …) $(cat …boot_id) chk $M $P rc=$?"` expands `$?` *after* the two command substitutions, so it always logs `rc=0`. I demonstrated this: `false; echo "$(date) $(cat …) rc=$?"` prints `rc=0`. The four `rc=0` lines in `chk44.log` are therefore not evidence of exit status. The checker rows' `exitCode: 0` rests only on the JSONs having been written, and `chk44.py` writes its JSON at the end and never calls `sys.exit`. The lane chains `run_lanes44{,b,c}.sh` capture rc correctly, with `local rc=$?` on the next line, which is why `probe_even` correctly logged rc 1. (→ R4)
- (b) **E-4402a/E-4403a packets read as refutations.** Their `review.json` has `outcome: "refuted"`, and the only trace of the wiring-void ruling is free-text notes. A machine reader sees "refuted" for an s13 stability claim that the adjudication rules void. The checker-row notes in these two packets also report only "E-4401a MET, Part 1 MET". They omit the checker's own E-4402a output (odd KILL, E-4402a KILL). (→ R3)
- (c) **E-4404a has no independent replay.** Its checker row only re-applies the partition under another Python. There is no independent operator replay of the deflated probe values. §4 supplies an independent I1 consistency check for the odd sector. This is not blocking.

## 7. Recount (check 7)

`recount.py` sha is `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7` ✓. The inventory file sha is `e54d1127…219d`. IRH repo HEAD is `e2b12dc`, and the inventory file is clean.

Run under both Pythons, the recount gives **90 / 45 / 27 / 14 / 4**, rc 0. Its output is identical to `coord/recount44.log` apart from the header label. The body of `recount44.log` is identical to `recount43.log`. G-D3 is OPEN.

## 8. Pattern-seeker timing and dispositions (check 8)

**Timing.**
- `PROPOSITIONS.md` mtime is 20:38:57Z. Its self-stamp says 20:37:55Z, so the file was edited about 1 min after the stamp.
- The sha file is stamped 20:39:18.193Z, before the chain lock at 20:39:18.201Z. The first lane START is at 20:39:18Z, and the first lane output (`e44a.json`) at 20:39:45Z.
- No run-44 result file predates the propositions. **Pre-registration holds.**
- Small inaccuracy: the blindness note says `price44_arpack_even.log` was "empty at read". It was written at 20:27:29Z and holds a pricing line, with no eigenvalue.

**All ten propositions have dispositions in the adjudication §R6.** My spot-checks against the numbers:

| # | Disposition | My check |
|---|---|---|
| 1 | Registered | Correct. Only the diagonal roll was tested. |
| 2 | Killed (rank-one part) | Procedurally correct: three $|\gamma|>10^{-9}$ fires its own kill. **But the adjudication's inference "the rank-one Peierls–Nabarro picture fails" is not supported.** The $\gamma_j$ are Rayleigh–Ritz values on the generator span, so by Poincaré separation they are upper bounds on $\lambda_j$. They are pushed up by stiff-mode leakage, $\delta^{\mathsf T}H\delta$ with $\|\delta\|\sim10^{-5}$ against $\omega^2$ up to $6\times10^4$. The block Ritz values (three with $|\theta|\le1.3\times10^{-12}$, signs unresolved) match the rank-one prediction. The *statistic* failed; the picture is untested. (→ R2) |
| 3 | $\rho$ killed, rest confirmed | Correct: $\rho=0.0025$–$0.038$ is outside $[10^{-6},10^{-3}]$; $\sin\theta=1.08\times10^{-5}$; DK $2.37\ge100\sin\theta$; diagnostic $3.4$–$4.4\times10^{-8}<\rho_i$. |
| 4 | Killed | Correct: $\rho_1<\rho_0$. |
| 5 | Confirmed | Correct. |
| 6 | Confirmed | Correct: margin $1.4802\times10^6$ is inside $[1.466,1.496]\times10^6$, $r_4=7.7\times10^{-11}$. |
| 7 | Confirmed | Correct: $\mu_0=-1.6552\times10^{-7}$; three $|\mu|\le3.3\times10^{-12}$; $\mu_4=0.044538\le0.04493$; $\mu_5=0.15599\le0.07225/0.4525=0.1597$ (run-22 $\lambda_6$). |
| 8 | Value killed, structure confirmed | Stricter than the proposition's own kill list (its range $[0.30,0.5191]$ holds, and only the point $0.45\pm0.05$ misses). That is conservative, so acceptable. |
| 9 | Parked | Fine. |
| 10 | Adopted | Fine. |

## 9. Boots (check 9)

Every lane JSON has the same start and end boot (`f49c6e4b`): `e44a`, `probe_odd`, `probe2_even`, `probe2_odd`, `probe3_odd`, `probe3_even`. `wire44.json` records only a start boot, `f49c6e4b`. No run-44 `restart_*` dir exists.

**Correction 92 is incomplete.** Boot `f49c6e4b` began at **20:25:09.7Z**. This comes from two independent records: FREEZE (uptime 469.31 s at 20:32:59Z) and chain44 (uptime 848.28 s at 20:39:18Z). But `price44.log` is stamped 20:25:23Z in boot `cde44835` (uptime 5583.86 s), and the ARPACK pricing log runs to 20:27:29Z. So the stated "pricing 20:25–20:27Z, then restart" overlaps the new boot by about 2 min, by the two boots' own clocks. Either the clocks differ between boots or the two cells overlapped. This has no verdict impact, since pricing is not a verdict input and every lane ran in one boot. (→ R5)

## 10. Scope, wording and grades (check 10)

**Grades.** Every packet is labelled `[C]`, F3, track F, `kernelVerified: false`. Nothing anywhere is above C/F3/I1 ✓.

**t01 / gap closure.**
- The adjudication, RUN44_REPORT, RECORD_FIXES and the EXPs mention t01 only to exclude it ✓.
- "No gap closes" and "G-D3 OPEN" are stated ✓.
- No sentence claims a gap closure ✓.

**"Local minimum".**
- The adjudication and RUN44_REPORT explicitly do *not* call the lattice state a (strict) local minimum ✓. They use "modulo the continuum translation orbit, no negative direction is found in the computed spectrum" ✓.
- Only frozen EXP-4402 ("What MET would establish") says "s13 is a local minimum modulo (discretisation-broken) translations". That was conditional on a MET that was never reached, and no later document inherits it. It is an observation only, and the frozen file cannot be edited.

**Freeze timing of EXP-4404.** The disclosure is honest:
- It was frozen after the artefact KILL and after the even values were seen.
- Its partition is EXP-4402's, unchanged, with no threshold loosened, plus two tightening wiring guards.
- No odd $B$ value existed before the freeze: `probe3_odd` started at 20:55:37Z, after A2 at 20:55:22Z.
- The claim is kept separate from E-4402a.

Two gaps remain (→ R6):
- (i) Run 22's positive odd minimum of $H$ (0.234896, same field) was on record at freeze, and PS-R44-8 predicted odd MET. So E-4404a's odd sector replicates a known sign with a different operator and algorithm. It is not a blind test. R4 of the adjudication should say so: it currently says only "genuine odd spectrum unseen".
- (ii) EXP-4404's text says the wiring defect is "demonstrated by `wire44.py`". The file was frozen at 20:55:13Z, but `wire44` ran 20:55:22–37Z. At freeze the defect was asserted, and it was demonstrated afterwards.

**Mechanism wording.**
- RUN44_REPORT §"Mechanism finding" states flatly: "The $-7.55\times10^{-8}$ value is grid pinning of a translation … non-stationarity contributes only about $3.5\times10^{-8}\|g\|$". The adjudication R1 "Reading" calls it a "Peierls–Nabarro-type maximum".
- What the frozen rule establishes, at C/F3/I1, is only **in-span** translation attribution.
- The grid-pinning or PN mechanism is a grade-D reading. The run's own diagnostic ($\le4.4\times10^{-8}$, i.e. up to about 62% of $|\gamma_{\min}|$) and PS-R44-2's Cauchy–Schwarz bound ($1.8\times10^{-8}$, about 26%) leave room for a partial contribution from incomplete relaxation. They do not show that grid breaking alone sets the sign.
- Also, "the four translation directions carry curvatures of order $10^{-7}$ (one negative)" describes generator Rayleigh quotients, not eigen-curvatures (see §8, row 2). (→ R2)

## Verdict

The numbers are right. Every statistic reproduces with an independent operator to $\le2\times10^{-10}$. Every frozen verdict reproduces from the EXP text. The wiring defect is real, and the void ruling for E-4402a and E-4403a is correct. The odd-sector MET is consistent with run 22 through a rigorous Courant–Fischer bound. The packets pass and fail tamper as required. The recount is unchanged.

The required fixes are wording and record fixes. None changes a verdict or a grade.

**CONDITIONAL GO**, with required fixes:

- **R1 (KW scope).** In the adjudication (R2 bullet and Combined wording) and in RUN44_REPORT (Key numbers), say: "Krylov–Weinstein (no gap premise) puts *an* even eigenvalue of $H$ in $[0.0203300271,0.0203300546]$. That it is the *first* non-symmetry even eigenvalue rests on the carried Krylov-completeness premise." Optionally add the congruence cross-support: ARPACK $\mu_6=0.156>\theta_4/0.4525=0.0449$. Optionally also record the resolved negative enclosure $\theta_0\in[-8.92,-6.17]\times10^{-8}$.
- **R2 (mechanism and PS-R44-2 wording).**
  - Label RUN44_REPORT's "Mechanism finding" and the adjudication's R1 "Reading" (grid pinning / Peierls–Nabarro) as grade **D**. The C/F3/I1 content is in-span translation attribution only.
  - Drop "only" before the non-stationarity bound, and state that bound against $|\gamma_{\min}|$ (up to about 62%).
  - Replace "four translation directions carry curvatures of order $10^{-7}$ (one negative)" with: one resolved negative eigenvalue ($\theta_0$), three near-null Ritz values with unresolved sign ($|\theta|\le1.3\times10^{-12}$), and generator Rayleigh–Ritz values $\gamma$ that are Poincaré upper bounds inflated by stiff leakage.
  - Keep PS-R44-2 KILLED by its own statistic. Strike "so the rank-one Peierls–Nabarro picture fails", and record it as "statistic failed; picture untested; Ritz values consistent with rank one".
- **R3 (packets E-4402a/E-4403a).**
  - Add a machine-readable `decisionTrace` entry (e.g. field `outcome`, reason "frozen KILL is a wiring-defect KILL, void as evidence about $H$, correction 93", evidence `wire44.json`).
  - Correct the checker-row notes to report the checker's own E-4402a output (odd KILL, E-4402a KILL).
  - Re-run `check_record.py` under both Pythons and the tamper control.
- **R4 (rc capture).** Record as a new correction that `run_chk44.sh` logs `rc=$?` after command substitutions, so `chk44.log`'s rc values are invalid. State in the checker rows that their exitCode rests on the JSON having been written. Fix the pattern (capture `rc=$?` on the line right after the command) before run 45, and add it to LESSONS.
- **R5 (correction 92).** Amend it to disclose that boot `f49c6e4b` began at 20:25:09.7Z (from two uptime records), overlapping the boot-`cde44835` pricing stamps (20:25:23–20:27:29Z). Say that the cause (clock skew or overlapping cells) is undetermined and that no verdict is affected.
- **R6 (EXP-4404 disclosure).** In adjudication R4 (and RUN44_REPORT), add two statements:
  - Run 22's positive $H_{\rm odd}$ minimum (0.234896, same field, I1) and PS-R44-8's MET prediction were on record at freeze, so E-4404a's odd sector is a replication with a different operator and algorithm, not a blind test.
  - The wiring defect was asserted in EXP-4404 at freeze (20:55:13Z) and demonstrated by `wire44` afterwards (20:55:22–37Z).

**Non-blocking observations:**
- The frozen EXP-4402 conditional "local minimum modulo translations" wording was never inherited. Keep it that way.
- The PROPOSITIONS self-stamp (20:37:55Z) differs from its mtime (20:38:57Z), and its "empty at read" note is inaccurate. Neither affects pre-registration.
- PS-R44-8's value-kill is stricter than its own kill list (conservative).
- E-4404a's checker is a partition re-application only.
- The even-probe price (31–94 min) overestimated the actual time (about 4 min to convergence).
- Correction 94 (the check_record tightening) is still carried to run 45.

CONDITIONAL GO
