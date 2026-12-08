# RUN31_MANUSCRIPT_NOTES.md — IRH run 31 (2026-12-08)

Adjudicated run-31 rulings: `swarm/run31/adj/ADJUDICATION.md`
(sha256 `e531b3b3c935f51a1c92da91641d572745635f629de0f99cb0d42baa83e360a0`).
Record verification: `swarm/run31/w-rec31/Vrec31_REPORT.md`
(sha256 `995c778e3f591ab2f0451c91e5b2bd444bb811757f3a493ad387db2ccb96c595`)
(CONDITIONAL GO — four mechanical pre-merge record fixes R1–R4, no
blocking finding, no verdict changes; merge proceeds on the fixed
record).
All five gaps stay OPEN; no gap changes class. Gap counts 90 / 45 / 27 /
14 / 4 (frozen recount, unchanged — eighteenth consecutive run unmoved;
runs 14–31 have closed zero gaps).
**lean-build-4 is gone permanently** (Brandon, 2026-12-05 07:37 CST).
This close rests on LOCAL evidence only; LOST: one item, accounted
for — the E-31b first rescaled control run's per-path records were
never written (JSON crashed on NaN in failed-path diagnostics); the
control was re-run identically and the re-run's log line is filed
(the adjudication's "summary line survives in `e31b_ctrl.log`"
sentence is corrected in `programme/RECORD_FIXES_run31.md`, v-rec31
R3: no first-run (56.7 s) log line survives in any run-31 file; the
56.7 s figure survives only as the reports' own assertion). One machine
restart fell this session, ~08:10 UTC 2026-12-08, before launch;
symlinks were restored and tool versions re-verified before the first
heavy job. **Single-operator caveat (every grade):** the run-31
coordinator ran the lanes, the checkers, the verifier re-runs and the
adjudication — every run-31 grade is same-operator (I1) and caps at
F3; F2 is unreachable in a passing packet this run. How to cite each
run-31 result if the IRH manuscript is updated:

## 1. G-D3 ($D_4$ selection at P2) — adj-r31
- D-3101a (D-31a, $o_q$ concentration at $|q|^2 = 34$, participation
  ratio): KILL (C/F3/I1). "$PR_{34}(\mathrm{j0}) = 9.0591 / 14.8999 >
  8$ and the maximum over all six modes on both seeds; top-2(j0) $=
  0.3255 / 0.2107 < 0.375$ — the frozen rule fires KILL on all three
  legs. The few-vector mechanism is REFUTED as the explanation of the
  (73,73) excess." PS-R31-1 CONFIRMED: top-2 is a $\pm q$ doublet, so
  $PR$ counts PAIRS ($PR/2 = 4.53/7.45$ pairs for j0) and the top-2 leg
  is redundant. PS-R31-2 CONFIRMED: the KILL is $PR$-specific ($n_{90}$
  says j0 on s13 but j2 on s36, $n_{90} = 26$ at $PR = 6.82$).
  PS-R31-3 CONFIRMED: the tightest margin is top-2 on s13 (0.049);
  the max leg makes KILL hostage to j1. **PS-R19-8 is DECIDED on the
  $PR_{34}$ statistic, with these three qualifications** — it no longer
  lives on as an open question (v-rec31 11a: sound with the recorded
  qualifications; the KILL's "most diffuse" reading is about pair
  counts, not vectors). Next attack: a statistic that separates j0;
  s36_j2 tail-heaviness as the next statistic to explain; re-freeze
  questions (strike the top-2 leg; margin-grade the max leg). Checker
  24/24 PASS.
- D-3102a (D-31b, within-shell concentration at $|q|^2 = 73$):
  MET (C/F3/I1). "$PR_{73}(\mathrm{j3}) = 4.7709 / 4.7709 \le 6$;
  suppression ratio 4.7010 (s13) / 4.5705 (s36), each null seed $\ge
  3.5$; $C_{73} = 1.3875$. Within-shell concentration quantitatively
  accounts for the (73,73) excess on BOTH seeds. The excess is a
  DENOMINATOR effect (total amplitude suppressed more than the
  (73,73) channel)." The MET does NOT close G-D3: it confirms the
  concentration mechanism quantitatively. PS-R31-4 CONFIRMED: $C_{73}$
  is capped at 1.85 by the exact degree vector {4:192, 6:256, 8:48,
  12:96}; j3 sits at 0.456 of the ceiling and j4/j5 ($C_{73} = 1.5083$)
  are MORE degree-aligned than j3 — the degree channel alone cannot
  explain why j3 carries the excess. Correction: the pattern-seeker's
  $N_{73} = 496$ is WRONG; $N_{73} = 592$ (v-rec31's independent
  $\mathbb{Z}^4$ brute force; 496 is exactly $N_{61}$). PS-R31-5
  CONFIRMED with a split: power statistics are pair-degenerate, but
  the phase-sensitive statistics SPLIT the (j2,j3) pair — $K_{73}$(j2)/
  $K_{73}$(j3) $= 610\times$ s13 / $1462\times$ s36, and j2's
  suppression ratio (0.349 s13 / 3.487 s36) fails the MET bar where j3
  passes — the excess is a phase effect, j3-specific. PS-R31-6
  CONFIRMED with a qualification: the suppression gap is real (16.6×
  the null-seed spread on s13; 17.4× on s36 against the own-null
  $R$-ratio, 17.9× cross-seed), but on s36 the mode-weights cross
  exceeds the null's own value — the gap is not purely a
  both-below-both self-alignment on s36. Sharpest reduced problem: the
  residual gap, $R$-ratio 5.30/5.39 vs suppression 4.70/4.57. Next
  attack: the self-alignment effect as the run-32 mechanism question;
  j2's s36 suppression (3.487) as the boundary case. Checker 42/42
  PASS.
- D-3103a (D-31c, single-mode re-solve of mode 4): KILL (C/F3/I1)
  **with a narrowed grade — single-mode trajectory only**. "$r_1 =
  2.199978\times10^{-7}$ at iteration 64 is within 10% of the floor
  $F = 2.19992\times10^{-7}$; the frozen rule fires KILL." **The grade
  covers ONLY $r_1$ in-band on mode 4's OWN single-mode trajectory
  (tol $= 10^{-10}$, maxiter 1200, per-mode best-iterate selection,
  best at iteration 64). It does NOT cover a general stagnation claim
  about mode 4 — mode 4 reached $3.45\times10^{-8}$ in the coupled
  3-mode block — and it does NOT retract the run-30 finding that the
  run-30 returned residual WAS a mean-based selection artifact. The
  reason's "selection-artifact refuted" is to be read as "the
  single-mode floor is not explained by mean-based selection", nothing
  wider.** (v-rec31 R1, pinned verbatim in
  `programme/RECORD_FIXES_run31.md` ruling 3.) Mode 4 genuinely stalls
  even alone on its own trajectory; the desk "attained-value" argument
  (single-mode attains the 3-mode $3.45\times10^{-8}$) is refuted by
  the lane. EXP-3103 identity: sha256
  `56e64940d4e3c67a55c2dde692adfbcc51e21af0222636ffd4df7aa742355f50`,
  freeze 2026-12-08 08:10 UTC, baseline `89059a3` — carried in the
  merge record because `d31c_result.json` carries no `freeze_sha256`
  field (do not silently edit the JSON). Gate caveat: the target's
  actual per-iteration rate was ~9.2 s/iter, ~10× the control rate, so
  the projection held only because the iteration count (214) came in
  far below maxiter (2400); the rate extrapolation across tolerances
  is unvalidated (R31-F-1011). Next attack: the
  preconditioner/orthogonalization mechanism, revived by the KILL;
  the NOTDONE-gap attack is pre-registered. Checker 31/31 PASS.

## 2. G-E5 (decomposition / component list) — adj-r31
- D-3105a (E-31b, rescale-then-tighten for paths 135/221): NOTDONE,
  **no grade**. "The rescaled control gate FAILED: 211 distinct
  solutions (need 277); 73 paths `at_infinity`, 6
  `terminated_max_extended_steps`, all 79 failed at the endgame stage.
  The rescaled system is verified correctly built (G(x/s)==F(x) to
  3.15e-16; `F_R_scaled = System([...])`, double-double engages) and
  the seed is fixed, so this is a property of the rescaled tracking,
  not a harness failure: the extremal-geomean rescale breaks
  default-tolerance tracking. The tight solve was NOT run — its premise
  (a trackable rescaled system) is not established. Extremal matching
  by COORDINATE (full complex arithmetic): y135 ABSENT (nearest
  distinct 2.0 away — its mirror image y221), y221 PRESENT (nearest
  1.64e-10, rep path 287); min pairwise full-complex $y$-separation
  2.65e+06." The decide v1 reason was inverted (`.real`-only matching
  + reasoning by rescaled path index) and was fixed and re-run before
  the packet was built. PS-R31-9(b) is PARTLY MOOT and PARKED as a
  run-32 harness question (capturing the pre-conversion TrackerCode
  needs a custom track call). PS-R31-10 REGISTERED as corrected: the
  proposition as literally stated (index membership) is a category
  error. Next attack: the rescale itself — a rescaling that keeps the
  bulk trackable (scales anchored on the full solution set); the frozen
  rescaled-3b attack presupposes a trackable rescale, which does not
  exist. Checker 24/24 PASS (skeleton).

## 3. What did not move
- No gap closes; no grade rises; no B/F2 anywhere (single-operator
  cap). The manuscript's band value (11.5531% full grid) and the
  $D_4$ / $E_6$ readings are untouched by this run. The open fork
  stands: build reading (C), or change the substrate.
- PS-R19-8 is DECIDED on the $PR_{34}$ statistic in run 31 (with
  PS-R31-1/2/3 qualifications) — no longer an open question.
  PS-R18-4 is SETTLED as blocked-by-closure. AM-PENDING-R23-1 still
  QUEUED for Brandon's word.
- The $I_{\le 7}$ component-list question is CLOSED-unaffordable
  (PS-R27-12b), recorded explicitly as "no route known, on estimates".
  Reopen condition (frozen): a route priced ≤ 7200 s producing a
  component list for the full system, or Brandon's word. The
  conditional filing rule (comp anchors 84/126/84) stays a dormant
  record rule.
- The A-31a $B = 10^5$ CF test execution is still a queued loosening
  question for Brandon's word; the CF correction (ball 1
  $8.397\times10^{-11}$, ball 0 $1.163\times10^{-10}$) must be carried
  into the test execution's expected table.
- Lesson prefix for run 32: R32-F-1017 / R32-S-570.
