# Run 46 adjudication — pass 1 (GRADER-ADJUDICATOR, lanes EXP-4600..4603)

- Written 2026-12-10 ~08:45Z. Boot at start (08:41:09Z) and at end (08:43:16Z, uptime 220 s): `6703ee08-e524-429a-9cbf-926549bd24fd`, unchanged. No builds re-run. Only records, verifier reports and `check_record.py` were used.
- Inputs read: CONTEXT46, STEERING_LOG, FREEZE, STATE; RUN46_AGENDA_REFRAMED (sha `f36b01ad…`); EXP-4600/4601(+A1,A2)/4602(+A1)/4603; REPORT_R, REPORT_C, verdict_FP-PS-5.json, verdict_L46-R.json, verdict_L46-O.json, verdict_4603.json; VR_REPORT, VC_REPORT; ps/PROPOSITIONS.md; w-a/verdict_L46-A0.json (only for interim dispositions); um-1 and hlre-v5-1 SKILL.md; run45 RUN45_REPORT and ADJUDICATION.
- Freeze check: the current sha256 of EXP-4600, 4601, 4601-A1, 4601-A2, 4602, 4602-A1 and 4603 each equals its FREEZE.md line. Every EXP is read-only (mode `r--r-----`), so correction 117 is applied.
- PROPOSITIONS.md sha `4ce201a2ad2880972b8f54c880a5d4a4271ae1d591807dacf6906c4da2cb96e2` matches the filing line (03:18:52Z). The first EXP freeze was 03:27:35Z and the first computation (ps5 tool logs) 03:29:04Z, so the pattern-seeker filed before any lane computed.
- Method: UM-1 v3.1 with HLRE v5.1 grades. Every verifier and builder is the same model family, so **independence is I1 throughout**, whatever the separation of hands and code. All verification is artificial (§7 disclosure).
- **Label ruling (a marked, swappable assumption, STEERING 03:20Z, applied in every row below):**
  - **PRIMARY** = $D_4$ in any orientation, decided by an orientation-invariant test (R1–R7);
  - **SECONDARY** = box-commensurate $D_4$, meaning any exact $D_4$ orientation the box holds (this is the set the record labeller accepts);
  - **TERTIARY** (descriptive) = the axis-star $D_4$.
  - Swapping the reading changes the counts reported here. It changes no frozen band.

## 1. Verdict and grade table

| Lane | EXP | Final verdict (frozen rule) | Grade / Track / F / I | Verifier |
|---|---|---|---|---|
| FP-PS-5 | 4600 | **CONFIRMED-S5** | **B / Track F / F2 / I1** | VR GO |
| L46-R | 4601 | **ORIENT-SOME**. FP-PS-1 **NOT KILLED** on the blind R2/R3 criterion. Part (b) NOTDONE(b) | C / Track E / F3 / I1 | VR CONDITIONAL GO, conditions met by accepting 107–109 |
| L46-O | 4602 | **AXIS-PREFERRED** ($L=5\pi$ primary). FP-PS-2 counting prior **KILLED (K2)**; K1 not fired | C / Track E / F3 / I1 | VR GO |
| L46-C | 4603 | **STABLE** at both lattice constants; Cauchy sub-band **CAUCHY-HOLDS** | C / Track E / F3 / I1 | VC GO |
| L46-A0 | 4604 | PENDING-PASS-2 (landed, not verified) | — | — |
| L46-A | 4605 | PENDING-PASS-2 (running) | — | — |
| L46-B | 4606 | PENDING-PASS-2 (not started) | — | — |

**G-D3 stays OPEN.** No gap closes in this pass, and the recount stays at the baseline **90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap**.
- None of the four lanes meets a G-D3 closure condition. G-D3 needs a selection mechanism, the barrier's $\varepsilon_r$-law and the seed source.
- L46-R and L46-O re-label and re-count recorded ends. L46-C extends a linear-stability statement about one state from one box to sampled Bloch meshes. FP-PS-5 is algebra about the one-mode wedge edge.

---

## 2. Per-lane rulings

### R1 — EXP-4600 / FP-PS-5: CONFIRMED-S5, **B / F / F2 / I1**

**Why B.** This is a deductive claim (Track F), and its certificate is complete and checkable:
- $P$ is irreducible mod 7 (and mod 11 and 31), with $p\nmid\mathrm{lc}(P)$, so $P$ is irreducible over $\mathbb Q$.
- It has prime degree 5.
- It has exactly 3 real roots. That is three independent counts (msolve, Arb, own Sturm over $\mathbb Q$), plus VR's own exact Sturm.
- So complex conjugation acts as a transposition, and $\mathrm{Gal}=S_5$ by the textbook prime-degree theorem.
- A second, independent argument agrees: 5-cycle Frobenius classes (7, 11, …) together with $(2,1,1,1)$ classes (73, 127, …). These patterns were identical at all 89 good primes $<500$ across Singular, FLINT, a system-Python DDF and VR's own DDF.
- The polynomial itself was re-derived by two elimination routes (Singular `eliminate`, FLINT resultants) and by VR's hand resultants over $\mathbb Z[e]$, each giving $c\,P(u)(3u-1)^3$ exactly. The root matches to $>40$ digits.
- VR is a separate hand with its own pure-integer code, so this is an independent machine route. That meets F2. The negative control $x^5-2$ correctly fails certification, and the positive control $x^5-x-1$ passes.
- The decision script `ps5_verdict.py` was frozen after the tool logs existed. VR showed its rule is equal to or stricter than the EXP, so it cannot have rescued a failure. No grade effect.

**Why not A or F1.**
- Nothing is kernel-checked (no Lean statement or proof).
- The two group-theory facts are imported, not formalised: Jordan's prime-degree theorem and Dedekind/Frobenius.
- VR had read the builder's report before computing, so this is not a blind re-derivation.
- One model family gives I1.

**Allowed wording.**
> Within the one-mode functional $f(A)=\tfrac12(3\eta^2-1)nA^2-|\eta|TA^3+\tfrac Q4A^4$ with star constants $D_4\ (24,192,3384)$ and fcc12 $(12,48,540)$, the lower wedge edge $u=\eta_{lo}^2=0.3216703549\ldots$ ($|\eta_{lo}|=0.56715990244814\ldots$) is a root of the stated quintic $P$, which is irreducible over $\mathbb Q$ with Galois group $S_5$, so $\eta_{lo}$ is not expressible in radicals (B/F2/I1).

**What it does NOT show.**
- Anything about the full-field model. The edge is a one-mode quantity.
- Any physical meaning of non-solvability.
- Anything about selection or G-D3.
- It adds nothing beyond the run-45 DC2 KILL ($\eta_{lo}\neq1/\sqrt3$), which it supports algebraically.

**Carried premises.**
- The star constants $(n,T,Q)$ for $D_4$ and fcc12, taken from the record. They were inputs to the elimination and were not re-derived in this lane.
- The one-mode ansatz.
- The selection of the larger stationary amplitude.
- The two imported textbook theorems.

The upper edge $\eta_{up}^2=141/295$ reproduced (not decision-bearing).

### R2 — EXP-4601 / L46-R: ORIENT-SOME; FP-PS-1 NOT KILLED, **C / E / F3 / I1**

All controls pass and both Pythons agree.
- VR's independent re-implementation agrees on PRIMARY 86/86. Its three "no frame" Procrustes cells (VB10 fail) fall on fields that fail R1/R3 by large margins.
- C6 record reproduction: 0 mismatches.
- C5 flags exactly {s05, s38}.

**Conditions (accepted as corrections 107–109).**
1. The $L=6\pi$ nonD4 ends must be described as 42-mode shell-72 states. They have degenerate tiers $6{:}12{:}24$ at power $1{:}0.435{:}0.177$ and $f_{42}=0.99992$.
   - Their top-24 triad, anisotropy and Procrustes numbers are tie-break artefacts ($P_{25}/P_{24}=1$).
   - The nonD4 label rests on the tie-independent R1 ($f_{24}\approx0.794$) and on no tier being a $D_4$ system.
2. s38's PRIMARY pass is **not blind** on R1 and R4–R7, whose thresholds were set knowing FP-PS-1's s38 numbers. The margins are 2.5–5×.
   - The excess ratio 0.097 is the published $0.903$ ratio restated, so it is not blind either.
   - "FP-PS-1 NOT KILLED" rests on the agenda's blind R2/R3 only: 32 triads, angle deviation $0.020\le0.05$.
3. C1 was redesigned after it failed in the dev run (F-1107), so C1 counts only as a pipeline sanity check.
   - Orientation invariance of PRIMARY holds by construction: $O(4)$-invariant inner products, and Procrustes minimised over $O(4)$.

**Allowed wording.**
> Under the PRIMARY (orientation-invariant) reading, all 40 run-14 P2 ends at $L=5\pi$, $N=32$ are $D_4$, with s38 a box-incommensurate 24-mode $D_4$ on shells 50/52 whose same-box free-energy density lies $9.7\%$ of $|f_{D_4}|$ above the commensurate star (SECONDARY 39/40 and TERTIARY 9/40 unchanged), while the eight recorded $L=6\pi$ nonD4 ends (run 18 $N=32$ s01, s02, s06, s23, s38; $N=48$ s02, s13, s36) are 42-mode shell-72 states that are not $D_4$ in any orientation (C/F3/I1; s38's pass is non-blind except on R2/R3).

**Tallies, unique realisations** (PRIMARY / SECONDARY / TERTIARY):

| Set | PRIMARY | SECONDARY | TERTIARY |
|---|---|---|---|
| run 14 $5\pi$ $N32$ | 40/40 | 39/40 | 9/40 |
| run 18 $6\pi$ $N32$ | 35/40 | 35/40 | 10/40 |
| run 15 $5\pi$ $N48$ | 3/3 | 3/3 | 2/3 |
| run-19 family $6\pi$ $N48$ | 0/3 | 0/3 | 0/3 |

**What it does NOT show.**
- That s38 is a local minimum, or what it would relax to without a box. Part (b) is NOTDONE(b): $\delta_{min}=0.172\gg0.02$, and no commensurate cell exists for $m=5..8$.
- That "strain" is the mechanism. The observation is off-shell occupancy (shells 50/52) plus an energy excess. No strain field was measured.
- Anything about the missing populations: run 13 (including its $3\pi$ 42-mode competitor), run 15 t04–t72, run 16, run 17 D-1, and run 19 except s02/s13/s36.
- Any change to G-D3's recorded fraction. That depends on the swappable label ruling.

**Carried premises.** The label ruling; the R1–R7 thresholds (partly non-blind); the record labeller as SECONDARY ground truth; field-file integrity (sha vs manifest where listed).

**Process.** The orient A1 rerun ran 128 s without the medium lock (113), with no effect on results.

### R3 — EXP-4602 / L46-O: AXIS-PREFERRED; FP-PS-2 KILLED (K2), **C / E / F3 / I1**

**Orientation counts.**
- Exact counts per box: 1, 41, **97**, 41 orientations at $L=\pi,3\pi,5\pi,6\pi$.
- Classes at $5\pi$ are $1{:}12{:}12{:}24{:}48$.
- These were reproduced by three independent enumerators: builder triangle search, builder three-frame, and VR's half-integer frames, all matching Jacobi $r_4$.

**Primary population (n = 42).**
- Class counts are $[11,4,4,16,7]$. The axis share is $11/42$, Wilson 95% $[0.153,0.411]$, which excludes $1/97$.
- $p_{count}=1.8\times10^{-14}$, so the counting prior is rejected for the class distribution.
- $p_{indep}=0.019\le0.2$, so K1 does not fire.
- VR reproduced the tally and the exact p-values to $10^{-13}$ relative. The Wilson bounds differ by $\le1.34\times10^{-9}$ because of the $z$ constant (110), with no band effect.
- The secondary record population ($n=77$, axis 24) and run-18 $6\pi$ ($n=35$, axis 10) point the same way. They are reported only and not pooled.
- The $6\pi$ test re-derives a known record census, so it is not blind.

**Allowed wording.**
> Among the 42 unique saved box-commensurate $D_4$ ends at P2, $L=5\pi$, the axis-star orientation occurs 11 times (Wilson 95% $[0.153,0.411]$) against a counting prior of $1/97$, so end orientations do not follow the box's orientation count and the axis star is dynamically over-represented (C/F3/I1).

**What it does NOT show.**
- The mechanism of the axis preference. Candidates: grid anisotropy of the $N=32/48$ lattice, the IC measure, or nonlinear-stage effects. None was tested.
- That the preference is energetic. The record notes the axis star is the highest-$F$ member at $N=32$ (PS input, not re-checked here).
- Anything in $\mathbb R^4$, where "axis" has no meaning.
- Any statement about phase selection or G-D3.
- Whether the $L=6\pi$ $N=48$ run-19 records also show it: that population is NOTDONE at $n=29<30$.

**Carried premises.** The seed-overlap / realisation rule (one entry per draw, applied after A1); the record labeller's SECONDARY set; independence of runs 14 and 15 draws.

**Process.** A1 is a post-run dedup fix to the secondary population only. VR confirmed the primary population and band are identical across attempts. It is not an F-1107 case, since no check had failed.

### R4 — EXP-4603 / L46-C: STABLE, CAUCHY-HOLDS, **C / E / F3 / I1**

**Builder results.**
- Every guard and control passes: G0–G5, G2s, the 1152 group closure, C+ (4 zeros), C− (melts in 58 steps), and the plant flagged with rc 3, as declared under AM-W53-CR1.
- $\min\lambda_{min}$ is $0.2464$ on Mesh A ($n=10$, contains every box $\mathbf q$) and $0.3090$ on Mesh B ($n=8$) at both lattice constants, against $\tau=1.72\times10^{-7}$.
- All four long-wave inequalities hold. $A_T=2.21$ is the smallest constant.

**Verifier-C.** VC is a separate hand on a different route: dense LAPACK in place of ARPACK, its own Newton started from the record field, and the long-wave ratio taken from small-$\mathbf q$ Bloch eigenvalues rather than strain derivatives.
- It reproduces every decision-bearing number to $\le10^{-12}$.
- It confirms both meshes are orbit-complete (147 and 80 orbits).
- It confirms $H\mathbf q^*$ invariance to $4\times10^{-12}$.
- Two of VC's own sub-bars failed (VB8 degeneracy clause, VB9 Richardson cross-Python) because they were set tighter than LAPACK accuracy on plain $H$. Neither bar was moved and neither is decision-bearing (121).

**D2 and D3 are admissible (VC ruling adopted).**
- The verdict is fixed by the frozen EXP §7 text alone, with margins of about $10^{6}\tau$.
- decide46c.py and chk46c.py have no pre-result hash and are **not** preregistered code (114).
- The pre-D2 run46c.py was not preserved (115). VC reproduced its outputs independently.

**Why C, not B.**
- The frozen cap is C.
- It is a numerical route with carried completeness premises.
- I1 throughout.
- The long-wave ratio has only a 9 pts/$\pi$ value.

**Allowed wording.**
> At P2 the $D_4$ crystal t01 is linearly Bloch–Floquet stable on two independent $W(F_4)$-reduced $\mathbf q$-meshes and 24+6 random full-zone points at both the $q_0$ and the $f$-minimising lattice constant, its long-wave elastic–density stiffness is positive definite with $c_L^2/c_T^2=3.0000067$ (Cauchy relation holding at full field, 9 pts/$\pi$), and the single-box gap 0.44699 is the transverse-acoustic branch at $\mathbf q=0.4e_i$ (C/F3/I1; mesh and truncation completeness carried).

**What it does NOT show.**
- Global or nonlinear stability. P2 is $0.0011$ in $\eta$ from the $D_4$/fcc12 tie.
- Stability between mesh points, beyond two-mesh agreement and smoothness.
- Stability at any other $(\eta,\varepsilon_r)$ point or for any other end state.
- Why $D_4$ is selected.
- Whether the $+6.7\times10^{-6}$ excess of $c_L^2/c_T^2$ over 3 survives refinement. No long-wave truncation study was run.
- Anything about the photon-triads CLM-002 / EXP-004 values. Different object; embargoed.

**Carried premises.**
- Mesh completeness between points.
- 9 pts/$\pi$ truncation. The resolution study at 7/11 pts/$\pi$ covers the fifths representatives, not the long-wave ratio.
- ARPACK lowest-6 completeness at points not covered by VC's dense spectra.
- The fixed-mean-density ensemble. The density-relaxed and fixed ratios differ by $<10^{-7}$, so this premise is immaterial at P2.

**Multiplicity side finding.** The 0.44699 level has box multiplicity 24, not ×4 as the run-45 record lists. That is 8 box $\mathbf q$'s × 3 TA polarisations, confirmed ×3 per $\mathbf q$ to $10^{-14}$ by VC. Grade C/I1, multiplicity only, not sign (120).

**Discretion.** The $c_L/c_T$ values are record-only. Nothing from this lane goes to any external service.

---

## 3. Pattern-seeker dispositions (PROPOSITIONS sha `4ce201a2…6e2`, filed 03:18:52Z before any lane result)

| Prop | Disposition | One-line reason |
|---|---|---|
| PS-R46-1 | **CONFIRMED** | CONFIRMED-S5 on the second tool. Its hand route (3 real roots + irreducible mod 7 ⇒ $S_5$; first transposition prime 73) is exactly the certificate graded B. |
| PS-R46-2 | **PARTIAL** | Confirmed: s38 is PRIMARY D4 / SECONDARY nonD4, 40/40 vs 39/40, Procrustes 0.0122 ≤0.05, angle 0.020 ≤0.03, P1/S0–S3 unchanged, P0 uniform. Killed: "every run-18 end D4 under primary", since 5 run-18 $6\pi$ ends fail PRIMARY decisively. The run-13 sub-prediction was untestable (fields missing). |
| PS-R46-3 | **KILLED** | Predicted COUNTING with 0–2 axis ends and a 48-class plurality. Observed AXIS-PREFERRED, 11/42 axis, 24-class plurality (16), with $p_{indep}=0.019$, not $<0.01$. The $B_4$-orbit-equivalence sub-claim cannot be tested with orbit-level data and is not dispositioned separately. |
| PS-R46-4 | **PARTIAL** | Confirmed: STABLE at both lattice constants, TA ×3 at $0.4e_i$, 0.44699 guard, melt control, ratio at (a) 2.99976 in range. Failed: the "not above 3" clause at (b), where the ratio is 3.0000067 (9 pts/$\pi$ only, both routes agree on the sign). The coefficient symmetry was $3\times10^{-8}$ against the predicted $\le10^{-8}$, at truncation level. The 0.66836 multiplicity "≥6" was not tested. |
| PS-R46-5 | **PARTIAL, provisional (A0 unverified) → final in pass 2** | DC1: BOUND with a $D_4$ endpoint at $n=8,10$, but $n=12$ is NOTDONE (plus branch stalled at the frozen cap), so "every box" is not met and H0-KILL did not fire. DC1b: BOUND at $n=6,7,8$, the 0.55 band, with H0 untestable because the record ladder is non-monotone. |
| PS-R46-6 | **OPEN — carried to pass 2** | L46-A is running. |
| PS-R46-7 | **OPEN — carried to pass 2** | L46-B not started. |
| PS-R46-8 | **OPEN — carried to pass 2** | No certified saddle yet. |
| PS-R46-9 | **OPEN — carried to pass 2 (interim: not killed)** | Its cheapest kill (NO-BOUND at a DC1 box) did not fire at $n=8,10$ (provisional, unverified A0). $n=12$ is NOTDONE. The constrained-barrier reading needs the restricted index and connection at the largest box. Uniqueness is unshown. No change to correction-97 wording from this pass. |
| PS-R46-10 | **CONFIRMED** | The ruling adopted the three readings, and they are different sets: run-14 P2 SECONDARY 39/40 vs TERTIARY 9/40. The 0–2 collapse count it quoted came from PS-R46-3 and was wrong. |
| PS-R46-11 | **CONFIRMED** | VC (VB5): $\lambda(0.2(1,1,1,1))=0.44698950651819$ vs $\lambda(0.4e_1)=0.44698950651401$, diff $4.2\times10^{-12}\le10^{-8}$. Mesh A (tenths) contains the point. |
| PS-R46-12 | **PARTIAL** | Confirmed: counts 41 ($3\pi$/$6\pi$) and 97 ($5\pi$). Consistent: the nonD4 share is higher at fewer orientations ($6\pi$ 5/40 vs $5\pi$ 1/40). Killed at $6\pi$: the capture mechanism, since the $6\pi$ nonD4 ends are 42-mode non-$D_4$ states, not poorly captured $D_4$. The $3\pi$ test is untestable because run-13 fields are lost. |
| PS-R46-13 | **CONFIRMED** (as a hidden-axiom flag) | Duplicates were real and had to be removed: DC4, w-l2 and the run-15 dt005 copies (A1, 82→77). The 152 $N=48$ ends are not available as fields. Run 18 turned out to be $L=6\pi$, so it was never pooled with $5\pi$. |
| PS-R46-14 | **OPEN — carried to pass 2** | No L46-B or envelope test yet. |
| PS-R46-15 | **PARTIAL** | Ensemble dependence KILLED by its own cheapest kill: fixed vs density-relaxed ratio differ by $3.3$–$4.7\times10^{-8}<10^{-6}$, immaterial at P2. The ensemble was frozen in the EXP. The discretion part was ADOPTED and observed (record-only). |

Tally: 15 of 15 have a disposition. 4 CONFIRMED, 1 KILLED, 5 PARTIAL (one provisional), and 5 carried to pass 2 (6, 7, 8, 9, 14). The pass-2 grader must finalise 5–9 and 14.

---

## 4. Record fixes
Rulings on corrections 107–121 are in [RECORD_FIXES_run46.md](sandbox://workspace/swarm/run46/coord/RECORD_FIXES_run46.md). All are ACCEPT or ACCEPT-MODIFIED, and none changes a band or a grade above.

## 5. check_record.py re-run (grader, 08:42–08:43Z, boot 6703ee08)

- Checker: `~/workspace/custom-skills/um-1/scripts/check_record.py`, sha `774071294bf732e87c2ffdd7ebed2a3545c4cba5e736a696cdde8d15aa2b63db`. It is the same file VR and VC used.
- Log: [adj/checkrec_adj.log](sandbox://workspace/swarm/run46/adj/checkrec_adj.log).

| Packet | conda 3.11.16 | /usr/bin/python3 3.12.3 |
|---|---|---|
| w-ps5/review_E-4600a | rc 0 | rc 0 |
| w-r/review_E-4601a | rc 0 | rc 0 |
| w-r/review_E-4602a | rc 0 | rc 0 |
| w-c/review_E-4603a | rc 0 | rc 0 |
| **Tamper** copy of 4601a: `verdict_L46-R.json` band ORIENT-SOME→ORIENT-ALL | **rc 1** | **rc 1** |
| **Tamper** copy of 4600a: first `true`→`false` in `flint__flint.json` | **rc 1** | **rc 1** |

- Both tampers were caught as manifest digest mismatches in the producer's outputs manifest and the checker's inputs manifest.
- Tamper copies were made in `adj/tamper/` and deleted after logging. Nothing else was deleted.
- Known gap, not re-tested: one-byte edits to `binarySha256` or free-text fields inside review.json pass (correction 112).

## 6. Carried for pass 2 / close
- Lanes 4604/4605/4606: verdicts, grades, and final PS-R46-5..9 and 14 dispositions.
- Correction-97 wording stays Brandon's call. PS-R46-9 suggests replacement wording, but it is conditional on A0/A and is not adopted here.
- The FP close review (F-1108) is still required before close.


---

# Pass 2 (GRADER-ADJUDICATOR, lanes EXP-4604, 4605, 4606)

- Written 2026-12-10 ~19:05Z. **Boot at start (19:00:52Z):** `2a964142-b676-48b3-b988-0600dd57c369`; boot at end recorded in §P2.6. No builds re-run. Only records, verifier reports and `check_record.py` were used. Pass-1 text above is unaltered.
- **Inputs read:** this file's pass 1; RECORD_FIXES_run46 (107–121); RECORD_NOTES_run46; CONTEXT46, STEERING_LOG, FREEZE, STATE; EXP-4604 and EXP-4605 (full text); w-a/REPORT_A.md, STATUS.md, verdict_L46-A0.json, verdict_L46-A.json, logs/sysrec.jsonl and per-step SYSREC lines; packets review_E-4604a, review_E-4605a; v46/va0/VA0_REPORT.md; v46/va/VA_REPORT.md; ps/PROPOSITIONS.md.
- **Freeze check:**
  - EXP-4604 sha `523001b5…a9a5` and EXP-4605 sha `f7cf185f…1542` each equal their FREEZE.md lines.
  - PROPOSITIONS.md sha `4ce201a2…6e2` re-verified.
  - Mode is `r--r--r--` (4604) and `r--r-----` (4605). No write bit, so correction 117's intent holds. One note: `exp/SRC_SHA256_A5_AM1.txt` is still group-writable (`rw-rw----`), although its sha equals its FREEZE line (4c41b483). The coordinator should `chmod a-w` it (part of ruling 136 below).
- **check_record.py has changed since pass 1.** Pass 1 used sha `774071…63db`; the current file is `de92cc60…5f54`, which carries AM-W54-CR2 and AM-W54-CR3. Pass-1 rc values were obtained with the old checker. Pass 2 uses the new one (§P2.5).
- **Method:** UM-1 v3.1 with HLRE v5.1. Builder, Builder-A2, VA0 and VA are all one model family, so **I1 throughout**. All verification is artificial (§7 disclosure).

## P2.1 Verdict and grade table (completes pass-1 §1)

| Lane | EXP | Final verdict (frozen rule) | Grade / Track / F / I | Verifier |
|---|---|---|---|---|
| L46-A0 | 4604 | **DC1 ($4\varepsilon_r$) point: NOTDONE.** Boxes n=8 and n=10 BOUND; n=12 NOTDONE (plus branch stalled at the frozen 1500 CPU-s per-branch cap); n=16 gate-skipped. **DC1b ($9\varepsilon_r$) point: BOUND** (n=6, 7, 8). **H0-KILL: not fired** (pre-declared outcome "largest box not run"). CPU overrun ruled in R6. | DC1 point: **no grade** (NOTDONE). DC1b point BOUND: **C / E / F3 / I1, per box only**, with the R6 disclosure attached. Scoped data rows at DC1 n=8 and n=10: **C / E / F3 / I1, per box only**, always stated together with "DC1 point NOTDONE". | VA0 CONDITIONAL GO; conditions met (packet built, corrections 122–132 ruled below) |
| L46-A | 4605 | **G-NOTDONE.** e2 NOTDONE (own-sector negatives 2, which is the eeee-certificate oeee mode, corr 133); e4 NOTDONE (oeee unconverged, corr 137); K-4 NOTDONE (gated); e9 NOTDONE (regime point, not band-bearing). Op control OK; planted pair LIN; all four windows INSIDE; E/form/H-x bands not evaluated; NWS band NOTDONE. | Law band: **no grade** (NOTDONE). Scoped descriptive index data (R7): **C / E / F3 / I1** for the e2 n=10 and e4 n=8 certificates. e9 rows: no grade (builder-only, not re-checked). | VA CONDITIONAL GO; conditions met by rulings 133–140 below |
| L46-B | 4606 | **NOTDONE-DEFERRED.** By coordinator decision at 12:30Z it was never frozen or started, because L46-A was incomplete and the restarts had consumed the budget. Carried to run 47. | **no grade** | — (nothing to verify) |

**Gap movement: none.**
- **G-D3 stays OPEN.**
- **The barrier's $\varepsilon_r$-law stays UNESTABLISHED**, per correction 97. No certified index-1 saddle exists at any off-op point.
- **The recount stays at the baseline: 90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap.**
- Nothing in either lane meets a closure condition:
  - A0 gives per-box upper bounds on a mountain-pass level. It is not a barrier value.
  - L46-A fired G before any law band could be evaluated.
  - L46-B did not run.

## P2.2 Per-lane rulings

### R5 — EXP-4604 / L46-A0

**Verdict as frozen.** VA0 recoded the band rule from the EXP text in its own code and reproduced every box band, both point bands and the H0 outcome under both Pythons. My reading of the frozen text agrees:
- **DC1 point NOTDONE.** The rule is "any box NOTDONE ⇒ point NOTDONE", and n=12 is NOTDONE: the plus branch reached `cpu_s` 1501.1 against the cap of 1500, with rel_res $1.22\times10^{-7}>10^{-8}$ and the plateau test unmet.
- **DC1b point BOUND.** It has ≥3 boxes, all BOUND, and no control failure.
- **H0-KILL not fired.** Its precondition is DC1 BOUND including n=16; n=16 was gate-skipped and the DC1 point is NOTDONE.

**Why C for DC1b BOUND, and only per box.**
- **Logic.** The mountain-pass inequality from an admissible concatenated path is a hand argument (Ambrosetti–Rabinowitz; FP_KILLER §2.1). It is graded B/I1 as logic, and it is imported, not new.
- **Numbers.** The numerical content is single-route where it matters. VA0 independently reproduced:
  - $\Delta F_P$ by a full-grid ψ-functional route at n≤8;
  - $\lambda_0$ by a certified shift-invert route;
  - the endpoint classes from saved fields at DC1b n=6 only.

  VA0 did not re-run the $\pm v_0$ flows, so the path itself is builder-only. The endpoints at n=7 and n=8 rest on JSON summaries (corr 125).
- **Cap.** The frozen numbers cap is C/F3/I1.
- **Not B, because:**
  - there was no independent re-flow;
  - the segment premise was checked at n=6 only (131);
  - the path is a discrete, sampled flow (see the carried premises);
  - I1.

**Allowed wording (DC1b).**
> At $9\varepsilon_r$ ($r=-349/60$, $\bar\psi=-181/150$, $\eta=-0.620988$), for the 6-points-per-$\pi$ $Z_2^4$-even discretisation in each of the boxes $n=6,7,8$, the $H^{-1}$ gradient-flow branches from the DC1b critical point along $\pm v_0$ end at the uniform state and at the box's bulk axis-star $D_4$ crystal, so in each of those boxes separately $\Delta F_{MP}(L)\le\Delta F_P(L)$ (75.7915, 76.5684, 76.6694 respectively). This is a per-box bound only, and not a $\Phi$ value (C/E/F3/I1). The DC1b point is not a saddle: it has $\ge2$ even-sector negative directions (corr 129), and at 8 ppp $\ge19$ in the full space (builder-only). The last box, n=8, was computed partly beyond the lane's 1.5 CPU-h hard cap once the interrupted attempt is counted (R6).

**Allowed wording (DC1 scoped data).**
> At $4\varepsilon_r$ the DC1 point band is NOTDONE (n=12 stalled at the frozen per-branch cap; n=16 not run); in the boxes n=8 and n=10 individually the $\pm v_0$ branches end UNIFORM / bulk axis-star $D_4$, giving $\Delta F_{MP}(L)\le\Delta F_P(L)$ per box (88.0838, 96.9335) (C/E/F3/I1, per box; n=10 endpoint from summary).

**What it does NOT show.**
- Any barrier value, any $\Phi$, any extrapolated $\Delta F^*$, or any $\varepsilon_r$-law. `Phi_box_upper` is a per-box bound only (corr 124, binding).
- **No comparison across boxes.** The per-box numbers (DC1 88.08 → 96.93 → 99.58; DC1b 75.79 → 76.57 → 76.67) are extensive $F$ at different $L$ and carry no meaning as a ladder here.
- That DC1 or DC1b is a barrier (corr 97 stands: both have index >1).
- H0 (EPSFREE) killed or confirmed at $4\varepsilon_r$.
- Anything at n=16 or n=17.
- Where the true index-1 saddle sits, or its value.
- That the n=12 stall is evidence for or against the path. Corr 126: it is a cap outcome. The plus state's energy density equals the bulk crystal's to $2\times10^{-11}$, but the frozen rule says NOTDONE, and it stays NOTDONE.

**Carried premises.**
1. The piecewise-linear path between accepted flow steps does not rise above $F(P)$. Energy was checked at step ends and midpoints only.
2. The straight segment $P\to P\pm\delta v_0$ lies below $F(P)$. VA0 checked the whole segment at DC1 n=8 and DC1b n=6; elsewhere only the segment end was checked (131).
3. The final hop from the near-uniform endpoint ($\max|\varphi|\le10^{-4}$) to $\varphi=0$, and from the near-converged crystal to the exact crystal, does not rise. This is generic, and was not checked.
4. Endpoint classes at DC1 n=10 and DC1b n=7, 8 rest on summaries (125).
5. Statements hold for the discretised functional at 6 ppp, in the even subspace (a path there is a path in the full space).
6. Record inputs reproduce to $\le10^{-9}$, which was verified.

### R6 — EXP-4604 CPU overrun (correction 122): consequence ruled

**Facts.** I re-summed the SYSREC lines in chain order. The interrupted attempts are lower bounds:

| Step | CPU-s | Cumulative CPU-s |
|---|---|---|
| setup-fail | 1.02 | 1.02 |
| prep n8 | 6.85 | 7.87 |
| DC1 n8 | 302.82 | 310.69 |
| ctl 4x | 64.80 | 375.49 |
| ctl 9x | 24.01 | 399.50 |
| DC1 n10 | 939.43 | 1338.93 |
| prep n12 | 54.28 | 1393.21 |
| **interrupted n12 (boot 61904b44)** | **≥1299.8** | ≥2693.0 |
| n12 rerun | 2085.37 | ≥4778.4 |
| DC1b n6 | 103.97 | ≥4882.4 |
| prep n7 | 3.85 | ≥4886.2 |
| DC1b n7 | 232.10 | ≥5118.3 |
| **DC1b n8** | **411.06** | **≥5529.4** |

So the true spend crossed the 5400 s hard cap **inside the last step, DC1b n=8**, about 282 CPU-s into its 411 s. All earlier steps finished below the cap even on the true count.

**Ruling.**
1. **The frozen band stands: DC1b BOUND.**
   - EXP-4604 implements its hard cap through one frozen mechanism only: the gate on n=16/17 ("measured CPU so far plus projection ≤5400"). That gate fired SKIP for both, and it would have fired more strongly on the true count.
   - EXP-4604, unlike EXP-4605, has **no frozen over-cap clause** that prices out mandated boxes.
   - Inventing one now, after the result is known, would be a post-result rule change. That is out of bounds in either direction (F-1107 spirit).
2. **The overrun is a recorded budget breach, not a validity defect.** The cap protects shared machine time, and nothing in the n=8 computation depends on it. The size is ≥129 CPU-s (≥2.4%), and it is a lower bound.
3. **Mandatory disclosure.** Any statement of the DC1b point BOUND carries: "the third box (n=8) was computed partly beyond the 1.5 CPU-h hard cap once the restart-interrupted attempt is counted; the EXP had no over-cap clause."
   - Sensitivity: under a strict truncation reading, which is **not frozen and not applied**, n=8 would be priced out, and DC1b would be NOTDONE (only 2 boxes).
   - This disclosure is part of the C grade. It is not a downgrade below C, because the frozen rule decides and C is already the cap.
4. **The DC1 point is unaffected.** It is NOTDONE regardless.
5. **Lesson.** Every EXP freezes an over-cap clause, and every budget check counts interrupted-attempt CPU (see lessons L-5, L-6).

### R7 — EXP-4605 / L46-A: G-NOTDONE

**Verdict as frozen.** VA re-derived G-NOTDONE in its own band code (byte-identical across interpreters), and each reason holds:
- **e2.** The second negative is certified independently: $\lambda=-1.20991412\times10^{-4}$, with Krylov–Weinstein enclosure $[-1.21055,-1.20928]\times10^{-4}$, entirely below $-\tau=-1.01183\times10^{-4}$.
  - It is the same oeee mode, ×4, already present in the eeee certificate (corr 133).
  - So the eeee total is 5, and e2 is NOTDONE with margin ($|\lambda|/\tau=1.196$).
- **e4.** oeee was unconverged (residual $1.49\times10^{-5}>10^{-5}$). Escalation requires a certificate that fails *only* through odd-axis negatives, so the frozen text demands NOTDONE.
- **K-4.** Gated.
- **Controls.**
  - The op control reproduced the record value to $\le10^{-13}$ on VA's own route.
  - The planted pair reads LIN, and VA's doctored controls flip as expected.

**Scoped descriptive grade: C / E / F3 / I1.** This is index data only. It is not a saddle, barrier, rate or ε statement.
> (a) The e2 critical point found from the radial seed ($\Delta F=80.9158$, n=10, 6 ppp, $2\varepsilon_r$ at fixed $\eta$) has, under the frozen $\tau=10^{-3}|\lambda_0|$ rule, at least 5 negative directions: one in eeee and one oeee mode with multiplicity 4 at $-1.20991\times10^{-4}$, which is negative also without the translation constraint ($-1.21015\times10^{-4}$) and distinct from the discrete translation mode ($+2.56\times10^{-5}$). (b) DC1 at n=8 ($4\varepsilon_r$) has the same structure: eeee $-0.20357$ plus a converged oeee mode at $-0.0125312803$ (61.6 τ) with multiplicity 4 (VA, verifier-observed; the builder's run was unconverged). Both are reproduced by an independent eigen-route under two interpreters (C/E/F3/I1, one box each).

**Why C, and not more.**
- Completeness beyond the computed block is a premise for the subsectors VA did not recheck (ooee, oooe, oooo, and the f-sectors).
- ARPACK convergence from a random start is a premise.
- Each statement covers one box at one resolution.
- The e2 oeee mode sits only $1.2\tau$ deep at $|\lambda|\sim10^{-4}$. Whether it survives larger boxes or finer grids is unknown, and it could be a finite-box effect.
- I1.

**e9 rows.** At n=6 and 8 ppp:
- 17 negatives in eeee;
- in feee, a stationary point of index 4 that fails the guard;
- in fefe, at least 19 negatives with the fefe subsector incomplete;
- method (ii) STRING_FAILED at every e9 search;
- lower stationary points at $\Delta F=73.637$ and $59.096$.

All of this is **builder-only and not re-checked**. It gets **no grade**, and it is reportable only as "builder-observed, unverified, descriptive". The lower stationary points are not saddles (their index and guard results exclude that), and no cross-box reading of them is allowed.

**Windows.** All four are INSIDE. This is builder-only plus the DEV-6 duplicate run, with no VA recheck. It is descriptive and ungraded, and it is a guard, not a result.

**What it does NOT show.**
- That any certified index-1 saddle exists at $2$, $4$ or $9\varepsilon_r$.
- Any $\Phi$ bracket off op. The only bracket in the record is the op value $\Phi_{op}\in[1.8598,1.8608]$, which is the run-45 record and not new here.
- Any law band (E, LIN, SQRT, QUART, NEITHER).
- Any H-x outcome.
- Any NWS outcome.
- That the e2 or e4 objects are "near-saddles" or any other statement about where the saddle lies.
- That non-convergence at e4 hid a certificate. VA's converged value shows e4 would not have been index 1 in any case (138).

**Carried premises.** Those listed above, plus:
- Projection on $\partial_aQ$ is not removal of a discrete zero mode (134).
- The mixed-boot e2 feee certificate (135) is admissible only because VA's single-boot recheck covers the decisive value.

**Amendments and deviations.**
- AM-4605-1 and AM-4605-2 are admissible: resumability only, with VA confirming this from the diffs.
- DEV-6 is a disclosed pre-freeze lane-point computation. It is a guard only and has no band effect (136).
- Disk: DEV-14, 1.73 GB, is above the parent-approved 0.6–1.2 GB and the EXP's priced ≤1.15 GB. This is a process deviation, not a validity issue.
  - The excess comes from the coordinator-ordered checkpoint directories, which were not re-priced before being applied.
  - The prune decision is the parent's; nothing is deleted under run rules.
  - Lesson L-9.

### R8 — EXP-4606 / L46-B: NOTDONE-DEFERRED

- Recorded as **NOTDONE (deferred by coordinator decision 2026-12-10T12:30Z; never frozen, never started; L46-A incomplete; restarts consumed the budget)**. It is carried to the run-47 agenda.
- It gets **no grade**.
- Deferral is not a result. In particular, it does not confirm PS-R46-7's "most likely NOTDONE on ladder length", because the lane never reached a ladder.

## P2.3 Pattern-seeker final dispositions (all 15; PROPOSITIONS sha `4ce201a2…6e2`)

Pass-1 dispositions for 1–4 and 10–13, and for 15, are **confirmed unchanged**. PS-R46-5 is finalised as PARTIAL, with the provisional tag removed now that A0 is verified. 6, 7, 8, 9 and 14 are finalised below.

| Prop | Final disposition | One-line reason |
|---|---|---|
| PS-R46-1 | **CONFIRMED** | (pass 1, unchanged) CONFIRMED-S5; the hand route is the certificate graded B. |
| PS-R46-2 | **PARTIAL** | (pass 1, unchanged) s38 PRIMARY D4 / SECONDARY nonD4 confirmed; "every run-18 end D4" killed; run-13 untestable. |
| PS-R46-3 | **KILLED** | (pass 1, unchanged) AXIS-PREFERRED, 11/42 axis vs predicted COUNTING 0–2. |
| PS-R46-4 | **PARTIAL** | (pass 1, unchanged) STABLE / TA×3 / ratio at (a) confirmed; "not above 3" at (b) failed at 9 pts/π. |
| PS-R46-5 | **PARTIAL (final)** | *Confirmed:* DC1 BOUND with a $D_4$ endpoint at n=8 and n=10, with UNIFORM from $-v_0$ and crystal from $+v_0$ exactly as predicted; DC1b BOUND (its modal 0.55 outcome); monotone guard and controls pass; the DC1b even-sector index >1 (its "index 4 inside the subspace" reasoning is consistent with corr 129, ≥2 verified). *Not met:* "BOUND at every ladder box", since n=12 is NOTDONE at the cap; and **H0-KILL fires (p = 0.75) did not happen**, because n=16 was not run and the DC1 point is NOTDONE. This is unmet, not refuted. *Wrong number:* "$\Phi_9\le1.18$ per box". The per-box upper values are $\Delta F_P/64=1.1842$, $1.1964$, $1.1980$ at n=6, 7, 8, each a per-box bound only (corr 124). |
| PS-R46-6 | **UNTESTED → CARRIED to run 47** (one sub-claim consistent) | G-NOTDONE fired first, so $\Phi_2$, $\Phi_4$, $\Phi_9$, $r_{24}$, $p$, the band and H-x were never evaluated. Its premise $\Phi_4\le1.5702$ (via PS-R46-9 and A0) is not established, because the DC1 point is NOTDONE and n=16 was not run. *Consistent:* η is inside the $D_4$ window at all three off-op points (builder-only, ungraded). *Not testable:* "4ε saddle off-centre along DC1's p1 4-plet". The oeee ×4 negative is indeed that 4-plet, but no saddle exists to locate. Its unconditional NOTDONE probability of 0.45 is noted, not scored. |
| PS-R46-7 | **UNTESTED → CARRIED to run 47** | L46-B was deferred and never ran (R8). Its NOTDONE prediction was about ladder precision, not deferral, so it earns no credit. The kill ($p\notin[1.4,2.5]$) stays live for the run-47 lane. |
| PS-R46-8 | **UNTESTED → CARRIED to run 47** | The frozen NWS band is NOTDONE because no saddle is certified. The ratios recorded on uncertified critical points (e2 9.97 at $L/\xi_\parallel=2.57$; e4 7.14 at 2.91; e9 4.69–4.91) are on non-saddles and none is at the matched $L/\xi_\parallel$ ($2.18\pm15\%$). They test nothing and are not read as support, even though they fall inside the predicted ranges and decrease with $\varepsilon_r$. |
| PS-R46-9 | **PARTIAL — not killed; value claim and corr-97 rewording NOT adopted** | *Cheapest kills did not fire where tested:* DC1 flows are BOUND (not NO-BOUND) at n=8 and n=10. DC1's even-sector (eeee) spectrum has one negative and $\lambda_1>0$ at n=8 (0.1119, builder certificate + VA0) and n=10 (0.1019, VA0 certified). So "restricted index 1 and $U\to D_4$ connection inside the even subspace" holds **per box at n=8 and 10** (C/I1 scoped). *Not established:* the largest-box condition (n=16 not run; n=12 NOTDONE, $\lambda_1$ not reported); uniqueness / lowest-ness of DC1 as the subspace mountain pass (its step 4, assumed); and the value "$\Phi_{sym}(4\varepsilon_r)=1.570$ (−15.6%)", which uses the n=16 record value and an extrapolation, i.e. exactly the kind of cross-box $\Phi$ statement the run rules bar here. Correction 97's wording stays as is, and any change remains Brandon's. The full-space index at n=8 is ≥5 (R7b), consistent with corr 97. |
| PS-R46-10 | **CONFIRMED** | (pass 1, unchanged) |
| PS-R46-11 | **CONFIRMED** | (pass 1, unchanged) |
| PS-R46-12 | **PARTIAL** | (pass 1, unchanged) |
| PS-R46-13 | **CONFIRMED** (as a hidden-axiom flag) | (pass 1, unchanged) |
| PS-R46-14 | **UNTESTED → PARKED, freeze-ready for run 47** | No L46-B and no envelope test ran. Its own cheapest kill (one-mode envelope $A_3$ vs $D_4$ barrier exponent, ≤10 CPU-min, killed if the fitted $A_3$ exponent is $<1.1$) is cheap and should be frozen as a run-47 lane or FP item. The covering-cosine fact ($1/\sqrt2$) is the pattern-seeker's own QC2 check: not re-verified here and not graded. |
| PS-R46-15 | **PARTIAL** | (pass 1, unchanged) |

**Tally:** 15 of 15 have a final disposition.
- 4 CONFIRMED (1, 10, 11, 13).
- 1 KILLED (3).
- 6 PARTIAL (2, 4, 5, 9, 12, 15).
- 4 UNTESTED and carried or parked for run 47 (6, 7, 8, 14), each with a stated reason and a live kill condition. These are not abstentions: their lanes did not produce a decidable result.

## P2.4 Record fixes

Rulings on corrections 122–140 are appended to [RECORD_FIXES_run46.md](sandbox://workspace/swarm/run46/coord/RECORD_FIXES_run46.md) (pass-2 section).
- All are ACCEPT or ACCEPT-MODIFIED.
- None changes a band.
- 122 carries the R6 disclosure.
- 129 is modified to "≥2".

## P2.5 check_record.py re-run (grader, 19:03–19:05Z, boot 2a964142)

- Checker sha `de92cc600c2e9f8d73cf204ce75524a8a6e02ccf345b509bea1cd5cc133e5f54`. `--self-test` gives rc 0 under both Pythons.
- Log: [adj/checkrec_adj_pass2.log](sandbox://workspace/swarm/run46/adj/checkrec_adj_pass2.log).

| Packet | conda 3.11.16 | /usr/bin/python3 3.12.3 |
|---|---|---|
| w-a/review_E-4604a | rc 0 | rc 0 |
| w-a/review_E-4605a | rc 0 | rc 0 |
| **Tamper** T4604 (copy): DC1 n=12 box `band` NOTDONE→BOUND in `verdict_L46-A0.json` | **rc 1** | **rc 1** |
| **Tamper** T4605 (copy): `band` G-NOTDONE→E-EPSFREE in `verdict_L46-A.json` | **rc 1** | **rc 1** |

- T4604 was caught as a digest mismatch in both the run outputs manifest and the va0 inputs manifest.
- T4605 was caught in the run outputs manifest only, because 4605a has no checker row yet (140).
- The tamper copies were made in `adj/tamper2/` and deleted after logging. Nothing else was deleted.
- rc 0 means record consistency only. Packet fields remain claims. The grades are the ones in this file, not the packet `grade` / `outcome` fields (null / inconclusive, as left for the grader).

## P2.6 Carried to close and run 47
- **Run-47 agenda carries:**
  - L46-B (EXP-4606, never frozen).
  - The L46-A law question, which still needs a certified index-1 saddle at ≥2 off-op points.
  - PS-R46-6, 7 and 8 kill conditions.
  - PS-R46-14's ≤10 CPU-min envelope test.
  - The e4 descriptive escalation lost to non-convergence (138).
- **Disk prune (1.73 GB, `work/ck_*`):** the parent's call, after backup.
- **The FP close review (F-1108) is still required before close.**
- Boot at end is recorded in the line below.
- **Boot at end (2026-12-10T19:06:06Z):** `2a964142-b676-48b3-b988-0600dd57c369`, uptime 1744.06 s — unchanged from start.
