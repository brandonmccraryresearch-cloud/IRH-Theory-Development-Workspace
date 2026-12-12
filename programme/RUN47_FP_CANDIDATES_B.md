# CANDIDATES_B — IRH run-47 FP close review, object-hypothesizer B (formal/computational)

- Written alone; no other hypothesizer's output read. All candidates D/I1; quick-check
  numbers C/I1 (single tool, same agent). Nothing here changes a verdict, grade or recount.
  FP2 stays NOTDONE/PARKED, P4 RUNNER-UP C/F3/I1, G-D3 OPEN, recount 90/45.
- Adjudicated facts taken as given: hole $\Delta F=87.6164<$ site $88.0838$; hole
  certificate stalled twice bit-identically (fixed seed 4605), four single-o subsectors at
  maxiter 400, eig0 $\approx+0.0021637$, res0 $\sim2.1\times10^{-5}$ vs the $10^{-5}$ bar,
  total_negative 1, converged_all False; reopen = a certificate method that converges the
  single-o near-zero mode; same signature as run-46 e4 site cert.

## Quick checks run (light, no heavy lock, threads 1)

1. **Residual trajectory (from `w-fp2/logs/chunk2_hole_cert_e4.log`).** oeee res0 was
   $2.15\times10^{-5}$ at iteration 26 and $2.12\times10^{-5}$ at iteration 400; eig0 was
   already $0.00216371234$ (9 digits) at iteration 26. This is a **floor, not slow
   convergence**: 374 iterations bought a 1.4% residual reduction. Larger maxiter alone
   is therefore futile at any plausible cap — the adjudication's "larger maxiter with a
   frozen bar" candidate is dead on this evidence unless the floor's cause is removed.
2. **Gap arithmetic (from `logs/a5c_hole_e4.json`).** Single-o eig0 $=+0.0021637$,
   eig1 $=+0.16594$, gap $0.16377$; $\tau=1.892\times10^{-4}$. Residual interval
   $[\theta_0-\mathrm{res}_0,\theta_0+\mathrm{res}_0]=[0.002143,0.002185]$ lies entirely
   above $-\tau$, with res0 only $0.9\%$ of the distance $\theta_0+\tau=0.002353$.
   Kato–Temple scale res0$^2$/gap $\approx2.7\times10^{-9}$. The sign question the
   certificate exists to decide is settled by the existing numbers with a factor-$\sim$100
   margin; the absolute $10^{-5}$ residual bar, not sign uncertainty, is what blocks.
   (What the interval does **not** prove: that no eigenvalue below $\theta_0$ was missed —
   Ritz values bound $\lambda_{\min}$ from above only. See B-02.)
3. **Operator symmetry.** $\langle x,Ay\rangle-\langle Ax,y\rangle\sim10^{-14}$ on random
   and preconditioner-smoothed vectors in oeee and eeee (conda Python, exit 0). The floor
   is not operator asymmetry in u-space.
4. **$V$ symmetry group.** $V=\mathrm{potential}(Q_{hole})$ is invariant (rel. diff
   $\sim10^{-12}$) under axis swaps $(01)$ and $(23)$ only — a Klein four-group, not $S_4$
   (plain permutations; $Q$ range $[-0.944,2.795]$, $V$ range $[-0.333,11.31]$). Yet all
   four single-o spectra agree to $\sim10^{-12}$, including across the pair exchange the
   plain-permutation group does not contain. Some larger action (signed permutation /
   half-period translation) is at work and is currently unproved in the record.
5. **Tool availability.** SciPy `eigsh` (ARPACK) present (system 1.17.1 / conda);
   Julia 1.11.7 present with Arblib installed, no KrylovKit/Arpack packages. The
   certificate currently runs a hand-written LOBPCG (`lean_lobpcg`, `a46sad.py:215`) while
   SciPy's `lobpcg` is already imported elsewhere in the same tree (`ga10solve.py:47`)
   and never used for certificates.
6. **Cost anatomy.** Single-o sectors: $\sim$516 s of the certificate's $\sim$780 s
   subsector CPU (attempt 1), each burning 400 iterations at $\sim$0.32 s/iter after
   reaching its floor by iteration $\sim$26. Search 2499.57 s vs 930 s priced (2.69×);
   certificate 1122.10 s vs 515 s priced (2.18×); pair 2.51×.

---

## B-01 — Replace the absolute residual bar with a frozen sign-decision interval

- **Idea.** The certificate's job is a count of eigenvalues below $-\tau$, not eigenvector
  accuracy. Freeze the convergence criterion as: for each Ritz pair that decides the count,
  the residual interval $[\theta_i-\mathrm{res}_i,\theta_i+\mathrm{res}_i]$ must be disjoint
  from the decision boundary $-\tau$ by a frozen margin factor (e.g. res$_i\le
  \tfrac{1}{10}|\theta_i+\tau|$), **and** completeness is supplied by B-02's count, not by
  `converged_all`. On run-47 numbers the margin factor is $\sim$111, so this criterion
  would have decided the single-o sectors at iteration 26.
- **Why it matters.** The $10^{-5}$ absolute bar is dimensionally arbitrary against
  $\tau=1.9\times10^{-4}$ and eig0 $=2.2\times10^{-3}$; it converted a decided sign into
  NOTDONE twice (run 46, run 47) and parked the lane. A decision-scaled bar is the
  mathematically honest criterion for an index certificate.
- **Kill test.** Exhibit a sector in the record where the interval criterion and a fully
  converged ($10^{-6}$) recomputation disagree on the count below $-\tau$; or show the
  interval bound fails because the Ritz pair is not isolated (gap $<$ res) in a sector
  that matters.
- **Lane sketch (run 48, desk + one sector).** Freeze EXP: criterion as above, margin
  factor 10, applied retrospectively to run-46 e4 site and run-47 hole cert records
  (desk, minutes), then prospectively on one single-o sector with B-02's count.
  **Kill condition:** any retrospective disagreement with the recorded converged counts,
  or margin factor $<10$ on the prospective sector → criterion dead, absolute bar stands.

## B-02 — Completeness by spectral count below $-\tau$ (shift-invert / rational filter), not by block convergence

- **Idea.** Count eigenvalues below $-\tau$ directly: shift-invert Lanczos
  (`scipy.sparse.linalg.eigsh`, sigma $=-\tau$, inner solves by preconditioned MINRES —
  already in the tree, `a46sad.py:392`) or a rational-filter projector
  $r(A)\approx\mathbf 1_{(-\infty,-\tau)}$ applied via partial-fraction MINRES solves,
  rank read off a randomized range finder with a frozen oversampling and a planted
  control (site point, where the count must return $1+4$). This supplies the
  no-missed-eigenvalue half that B-01's intervals cannot.
- **Why it matters.** Every certificate to date proves completeness only by "the block
  converged and $w_{k-1}\ge-\tau$", which is exactly the step that stalls. A count at the
  threshold is the quantity actually needed and is insensitive to how slowly the
  near-zero eigenvector converges.
- **Kill test.** On the site control the count must return exactly 5 (eeee 1 + single-o 4)
  and on the hole point exactly 1; any other integer, or MINRES inner solves failing to
  reach frozen rtol within cap, kills the method as priced.
- **Lane sketch.** One e4 point, both controls, cap 1 CPU-h measured-cost priced.
  **Kill condition:** wrong count on either control, or inner-solve cost $>$ cap →
  count route dead; FP2 reopen falls back to B-03/B-04.

## B-03 — Deflated warm restart: lock converged Ritz pairs, iterate only the near-zero mode, checkpoint vectors

- **Idea.** `lean_lobpcg` already accepts `X0` (`a46sad.py:215`) but `index_certificate`
  never passes it, and only negative eigenvectors are saved (`a46sad.py:500`), so the
  single-o Ritz vectors were thrown away and the "retry" restarted from the same random
  block. Freeze instead: checkpoint all $k$ Ritz vectors per subsector; on stall, lock
  pairs with res $\le10^{-5}$ (eig1–eig5 already qualify) into the constraint basis $Y$
  alongside the translation, and continue $k=1$ from the saved eig0 vector. Also align
  solver `tol` ($10^{-6}$) with the certificate bar ($10^{-5}$): eig1 (res $8.9\times10^{-6}$)
  currently keeps the whole block "active" for 400 iterations after passing the bar.
- **Why it matters.** The floor may be block-coupling / Gram-truncation
  (`keep = gw > 1e-10*gw.max()`, `a46sad.py:244`) discarding the small correction
  direction each iteration; a deflated $k=1$ continuation removes that mechanism and is
  the cheapest method change that can move the residual at all.
- **Kill test.** One single-o sector, warm-started and deflated, 200 further iterations:
  if res0 does not fall below $10^{-5}$ (or below half its floor), deflation is dead and
  the floor is in the preconditioner (→ B-05).
- **Lane sketch.** Code change + one sector, cap 600 s. **Kill condition:** res0
  $\ge10^{-5}$ after 200 deflated iterations → B-03 dead, do not re-freeze.

## B-04 — Analytic seed vector: carrier-phase derivative as $X_0$ for the single-o mode

- **Idea.** Run 46 identified the single-o mode as relative carrier–envelope translation.
  Its analytic approximation — derivative of the seed family with respect to carrier
  phase $\sigma$ at the hole value, projected orthogonal to the translation constraint —
  is available from `fp2_seed.py`'s $\sigma$ parameter by finite difference, at desk cost.
  Seed LOBPCG ($k=1$ or $2$) with it instead of a random block.
- **Why it matters.** A random start spends its iterations discovering a mode the programme
  already has a formula for; a near-exact seed either converges immediately (certificate
  unblocked) or its Rayleigh quotient/residual measures how far the census picture is from
  the true mode — either outcome is information.
- **Kill test.** Compute the seed vector's residual $\|Au-\theta u\|$ directly (one
  operator apply): if $\ge2.1\times10^{-5}$ (no better than the stalled Ritz vector) the
  analytic-seed claim is dead before any iteration is bought.
- **Lane sketch.** Desk construction + one apply, then at most 100 seeded iterations,
  cap 300 s. **Kill condition:** seed residual $\ge$ floor, or seeded run stalls at the
  same floor → B-04 dead.

## B-05 — $V$-aware / shell-deflated preconditioner

- **Idea.** The preconditioner is the uniform operator only,
  $P=(L_k+F_2+0.05)^{-1}$ in Fourier space (`ga10solve.py:35-38`); it ignores
  $V(x)\in[-0.33,11.31]$, i.e. precisely the droplet well that localises the near-zero
  mode. Candidates, in increasing invasiveness: (i) tune the shift $0.05\to$ smaller
  frozen values; (ii) two-level deflation — exact solve on the shell subspace
  ($k^2\approx8$ modes) plus $P$ on the complement; (iii) $P$ built from a smoothed
  $V$ (low-pass $V$, diagonal-plus-Fourier splitting via a few MINRES inner iterations,
  i.e. shift-invert in disguise → B-02).
- **Why it matters.** Quick check 1 shows a floor, and quick check 3 clears asymmetry;
  the remaining suspects are preconditioner quality and subspace truncation (B-03).
  B-05 is the preconditioner half of that diagnosis.
- **Kill test.** One single-o sector per variant, 100 iterations each: a variant that
  does not beat res0 $=2.15\times10^{-5}$ at iteration 26 by a factor 2 is dead.
- **Lane sketch.** Three variants × 100 iters × 0.32 s $\approx$ 100 s + setup, cap 900 s.
  **Kill condition:** no variant beats the floor by 2× at iteration 100 → preconditioner
  route dead; the floor is then a property of the discretised operator's near-null space
  and B-01/B-02 become the only reopen routes.

## B-06 — Retry must vary the method, not just the seed; determinism checks priced as themselves

- **Idea.** Replace the frozen one-retry rule (EXP-4703 §2 step 5) with a frozen
  **method ladder**: attempt 1 = LOBPCG as now; attempt 2 = a named different method
  (B-02 count, or B-03 deflated continuation, or B-04 seeded run); attempt 3, if any, =
  another named method. Seed variation alone is explicitly **not** a retry: with a
  method-intrinsic floor (quick check 1) a new seed is predicted to reproduce the floor,
  so it buys the same information as the fixed-seed retry did (517 s to confirm
  determinism, shared board COORD-R47-4). Stop rule 2 counts distinct methods failed,
  not attempts. If a determinism check is wanted, the EXP states and prices it as one.
- **Why it matters.** The current rule spent a heavy window and triggered a lane stop on
  an outcome recorded in advance as certain. A retry that cannot change the outcome is
  not a second attempt; counting it as one for stop-rule purposes converts a solver
  floor into a lane death.
- **Kill test.** Desk: exhibit a certificate stall in the record where seed variation
  alone (same method, same maxiter) changed the converged/unconverged outcome. If none
  exists, seed-only retry is dead as a rule.
- **Lane sketch.** Methodologist amendment + one seed-varied single-o sector as the
  controlled experiment (cap 200 s) to test the floor prediction.
  **Kill condition:** seed-varied run converges below $10^{-5}$ → floor is seed-dependent,
  B-06's premise dead, seed-varying retry reinstated as sufficient.

## B-07 — Plateau abort: stop a sector when the residual floors, bank the iterations

- **Idea.** Freeze an abort rule inside the eigensolver: if res0 improves by $<5\%$ over
  50 consecutive iterations while eig0 is stable to 9 digits, abort the sector and record
  `plateau` with the floor value. On run-47 numbers this fires at iteration $\sim$76,
  banking $\sim$324 of 400 iterations ($\sim$104 s/sector, $\sim$415 s across the four
  single-o sectors — most of the retry's 517 s).
- **Why it matters.** Measured-cost pricing (B-09) is only half the fix; the other half is
  not buying iterations that quick check 1 proves are worthless. Plateau abort also
  produces the floor as a recorded quantity, which is the input B-01/B-05 need.
- **Kill test.** Replay the rule on recorded residual histories (run 46 + run 47 cert
  logs): if it aborts any sector that later converged below the bar, the thresholds are
  wrong.
- **Lane sketch.** Desk replay on logs + code change. **Kill condition:** one false abort
  in the replay → thresholds re-frozen once; a second false abort → rule dead.

## B-08 — Symmetry reps: prove the sector-equivalence group, certify representatives only

- **Idea.** `index_certificate` supports `reps` (one representative per permutation class)
  but run 47 ran all 16 subsectors explicitly. Quick check 4: plain-permutation symmetry
  of $V$ is only the Klein four $(01),(23)$, yet all four single-o spectra agree to
  $10^{-12}$. Find and prove the full action (candidate: signed permutations composed
  with half-period translations, the $D_4$ Weyl group acting on the carrier) that maps
  sectors to sectors; then freeze reps with the group action cited per class.
- **Why it matters.** Single-o sectors are 516 s of $\sim$780 s subsector CPU; reps cut
  the certificate to roughly a third and, more importantly, remove three redundant chances
  to stall. It does not fix convergence — it stops paying for the same stall four times.
- **Kill test.** Desk group search on $V$: if no action beyond the Klein four maps
  oeee$\to$eeoe exactly (rel. diff $<10^{-10}$), the $10^{-12}$ spectral agreement is
  accidental/approximate and reps beyond the Klein classes are dead.
- **Lane sketch.** Desk (minutes) + certificate re-freeze with reps table.
  **Kill condition:** no exact action found → reps limited to Klein classes (still a
  $\sim$2× saving), cross-pair reps dead.

## B-09 — Measured-cost pricing: price at the iteration cap, extrapolate from the first chunk, carry the uncertainty

- **Idea.** Three frozen pricing rules. (i) Eigensolver chunks are priced at
  **maxiter × measured per-iteration cost**, not at expected convergence: the run-47
  certificate priced 515 s against a 400-iteration cap whose single-o cost alone was
  $\sim$516 s. (ii) Search chunks are priced from the measured first chunk's rate
  (flow steps/sec, string images) extrapolated over remaining chunks, with the
  extrapolation published before the long lock hold. (iii) Every price carries a frozen
  uncertainty multiplier derived from the last two runs' priced-vs-measured ratios
  (run 47: 2.69× search, 2.18× certificate) until two consecutive lanes land within
  1.25×. Caps are set from the priced-with-multiplier number, so a cap breach is a
  pricing failure recorded as such, not discovered mid-window.
- **Why it matters.** At actual rates the remaining FP2 chunks could not have fit the
  14400 s cap (adjudication re-pricing flag); the lane was saved from a cap breach only
  by stopping earlier on stop rule 2. Pricing from L46-A times understated a different
  point's lane by 2.5×.
- **Kill test.** Retrospective: re-price run-46 L46-A and run-47 FP2 chunks under the
  three rules from information available at freeze; if either still under-prices by
  $>1.25\times$, the rules are insufficient as stated.
- **Lane sketch.** Desk, methodologist-owned; applies to every run-48 freeze.
  **Kill condition:** retrospective under-price $>1.25\times$ on either lane → multiplier
  re-derived once; second failure → pricing rule dead, caps set by measured first chunk
  only with lane re-freeze after chunk 0.

## B-10 — Independent second tool for the certificate: ARPACK shift-invert + Julia/Arblib interval enclosure

- **Idea.** Two genuinely independent checks, neither sharing `lean_lobpcg`'s code path:
  (a) SciPy `eigsh` (ARPACK Lanczos) in shift-invert mode at sigma $=-\tau$ for the
  single-o count (shares the operator action, not the eigensolver); (b) Julia + Arblib
  interval enclosure of the $6\times6$ Rayleigh–Ritz projected problem plus residual
  bounds, giving a validated sign statement for eig0 from exported Ritz data. A stronger
  variant re-implements the operator action in Julia (FFTW DCT/DST) and cross-checks
  $\langle x,Ax\rangle$ on the Ritz vector — a second implementation of $A$ itself.
- **Why it matters.** The certificate currently rests on one hand-written eigensolver;
  its stall was indistinguishable from physics until the trajectory was read. Computation
  gate: a load-bearing index claim above CLAIMED needs a second tool, and at present
  there is none for certificates.
- **Kill test.** ARPACK count on hole single-o must return 0 below $-\tau$ and on the
  site control 1 per single-o sector; Arblib enclosure must exclude $-\tau$. Disagreement
  between tools kills the cheaper claim, not the tools — and is itself the finding.
- **Lane sketch.** Cap 1 CPU-h, measured-cost priced; exports frozen by sha.
  **Kill condition:** ARPACK inner solves fail to converge within cap, or tools disagree
  irreconcilably → second-tool route re-priced once, then parked with signature.

## B-11 — Exact-rational enclosure is the wrong object; validated bounds on the projected problem are the right one

- **Idea.** Do not pursue exact rational arithmetic on the $359375$-dof discretised
  operator: its entries involve DCT normalisations and a float64 $Q$, so "exact" would
  certify a different operator than the one discretised. The certifiable objects are
  (i) residual intervals (B-01), (ii) threshold counts (B-02), (iii) interval enclosure
  of the small projected problem (B-10b). Freeze that trio as the certificate standard
  and record exact-rational as considered-and-rejected with this reason, so it is not
  re-proposed each run.
- **Why it matters.** Prevents a priced-out lane (dense rational linear algebra at
  $3.6\times10^5$ dof) from entering the run-48 agenda under a rigour banner.
- **Kill test.** Desk: exhibit a rational/interval method whose cost at this dof fits the
  local-compute caps and whose enclosure is tighter than B-01's interval. If one exists,
  B-11 is dead and it becomes a candidate.
- **Lane sketch.** Desk note in the run-48 freeze. **Kill condition:** as stated.

## B-12 — Record the floor as a quantity: per-sector residual-floor registry

- **Idea.** Every certificate record gains `res_floor` and `floor_iter` per subsector
  (from B-07's detector), and the programme keeps a registry across runs: sector, point,
  eig0, floor, gap. Run 46 e4 site (res $\sim1.5\times10^{-5}$) and run 47 hole
  ($\sim2.1\times10^{-5}$) are its first two rows. The registry turns "same signature"
  from a judgement call into a table lookup for stop rule 2, and gives B-05 a target:
  a preconditioner variant must move the registered floor, not just one run's residual.
- **Why it matters.** Stop rule 2 fired twice on signature recognition done by hand;
  the loop detector's failure-signature condition deserves machine-readable input.
- **Kill test.** Desk: if the two existing rows cannot be expressed in the schema without
  losing the distinction that mattered (converged vs floored), schema is wrong.
- **Lane sketch.** Desk + record-schema amendment. **Kill condition:** as stated.

---

## Sharpest three

1. **B-01 + B-02** — the sign is already decided by interval arithmetic with a
   factor-$\sim$100 margin; what is missing is a threshold count for completeness.
   Together they reopen FP2 without needing the eigenvector to converge further.
2. **B-06** — a retry that cannot change the outcome must not count as the second
   attempt; method-ladder retries or it is a determinism check priced as one.
3. **B-03/B-05** — the floor's cause (block truncation vs $V$-blind preconditioner) is
   decidable for $\sim$100–600 s on one sector; until it is decided, every future
   certificate at a near-zero mode is a coin flip against the same stall.
