# VERIFIER51 — distinct spot-check verifier, IRH run 51 (dragon_swarm check 4)

Filed 2026-12-17 ~06:35Z, after W-A/W-B/W-C/W-D heavy verdicts landed.
Role: distinct spot-check verifier — not a proposer (P1–P4), not the grader, not the
pattern-seeker. Same-model, **I1**; no independence beyond that claimed. This file
spot-checks records and arithmetic only: it does **not** adjudicate or grade lanes
(grader, no earlier than 2026-12-17T08:00Z), and nothing here closes/merges/deletes/
backs up/writes Drive/messages anyone. Light desk checks only: no heavy lock taken,
no job over ~1 CPU-min or 300 MB, threads pinned 1 for Python.

Inputs read: `coord/STATE.md`, `FREEZE51.md`, `WINDOWS51.md`, `WB_REPORT51.md`,
`WC_REPORT51.md`, `WD_REPORT51.md` (sha256 `b6c3de2f…`, matches brief),
`PROPOSITIONS.md`, `NOVELTY_TAGS51.md`, `PS_ANSWERS.md`, `exp/EXP-5105-AM4.md`, and
`exp/REPORT_5101/5102/5103/5104C/5104S/5105/5106/5107/5108/D51X1/M5110.md`.
Invariants carried, none moved by this check: recount **90/45/27/14/4** unchanged;
**G-D3 OPEN**; G-D3a SATISFIES-SCOPED C/I1 only; identity capped "candidate";
$\Theta$ free bath parameter, fitted-labelled; $E_6$ a label; FP2 parked, expiry
run-52 close. Withdrawn S5, struck CERT-L13, withdrawn wave-57 $c_7$ quadric: not cited.

Tools: GNU grep 3.11, Python 3.12.3 (`OMP/OPENBLAS/MKL_NUM_THREADS=1`), sha256sum.
Every command below exited 0 unless an exit code is stated otherwise.

## Overall packet verdict

**VERIFIED WITH TWO MINOR CORRECTIONS (I1).** Every load-bearing heavy number sampled
exists in its `done.json`/log at the quoted value; the W-D NOTDONE naming and the
no-3-box-spread conclusion are correct under EXP-5105-AM4; desk verdict wording carries
scope/grade/I1 and the PS-R51-1..4 H answers exist; no report sampled claims beyond
grade. Corrections owed (neither changes any band conclusion; grader to apply):
(C1) WB_REPORT51 SLQ probe-count arithmetic is off by ~8× (§3d);
(C2) WD_REPORT51 cpu/iteration phrasing is imprecise for the it400–437 segment (§1).
Planted controls: both caught (§5) — plant-validated for the arithmetic/grep checks
actually run, at I1 same-model strength only.

## 1. W-D AM4 record vs WD_REPORT51.md — VERIFIED (one wording imprecision, C2)

- `exp/work51heavy/am4_5105.done.json` sha256 `19e26f5a…`, `am4_5105.log` sha256
  `24cd4be3…` — both match WD_REPORT51.md's quoted prefixes. `EXP-5105-AM4.md`
  sha256 `371d8b5d…` matches the frozen-amendment prefix quoted in WD/WC reports.
- Gad end: log line 36 `gad12pi END best rel_res 2.800e-02 dF 71.29929873187304
  it 437 cpu 1203`; done.json lines 10–11 `gad_rel_res 0.027996747216433925`,
  `gad_dF 71.29929873187304`. Matches WD (it437, cpu1203, rel $2.800\times10^{-2}$).
- Newton collapse: log tail `newton12pi-after-gad it 19 dF 2.7214233250187115e-34
  rel 5.070080e-13`; done.json `dF 2.7214233250187115e-34`, `norm_ip 2.91e-18`,
  `shell_amp 5.74e-35`, line 27 `converged_nonuniform: false`. Intermediate Newton
  dF 45.52/42.12/66.55/39.92 in WD match log it1–it4. Banked hole reproduced
  `dF 87.61641959266794 rel 6.1406633060354015e-12` (log head) and 12pi seed
  `dF 48.45244182655478 rel 3.991e-01`, as quoted.
- `PEAK_RSS_KB 2113328` (log line 91), `MEASURED_RC=0 2026-12-17T06:29:00Z`
  (line 92), done.json `wall_s 1689.4712924957275` — all match WD. (Gad-only wall
  1549 s in log vs whole-chunk 1689.47 s: WD keeps the two distinct, correctly.)
- Trajectory identity vs W-C AM3 (Python parse of both logs, exit 0): at **all 18
  shared printed iterations** (it0,25,…,425) the (dF, rel_res, lam) triples are
  identical between `am3_5105.log` and `am4_5105.log`. Spot values: it225
  dF 34.4263398410908 in both; it400 dF 63.16688859301181 in both; it425
  dF 68.74030777730583 in both — as WD quotes. AM3 gad END it564 cpu1202
  rel 2.071e-02 dF 89.6571266514795, also as quoted.
- cpu/iteration (recomputed): overall AM3 1202/564 = 2.131 cpu-s/it, AM4
  1203/437 = 2.753 cpu-s/it — WD's "~2.13 vs ~2.75" is right as an overall rate.
  **C2:** WD phrases it "at it400–437", but that segment alone is
  (1203−1098)/37 = 2.838 cpu-s/it (AM3 segment 2.128). Wording imprecision only;
  the conclusion (frozen 1200 cpu-s cap stopped AM4 at it437, rel 2.80e-02, vs
  AM3 it564) is verified. WD's next-attack pricing (1300–1600 it × ~2.75 =
  3600–4400 cpu-s) recomputes correctly from the overall rate.
- Minor: done.json `note` still says "index scoped eeee+oeee" although no index
  was computed (not converged); WD_REPORT51 states this correctly ("No scoped
  index computed"). Note-field boilerplate, not a claim. Grader may flag for record.

## 2. L51-05 spread packet in full — VERIFIED; NOTDONE naming correct

Re-derived from banked numbers (Python 3.12.3, exit 0):
- 8pi $dF = 87.61641959266794$ (am3/am4 done.json `banked_8pi_dF`, reproduced in
  AM4 log head); 10pi $dF = 88.93111974683856$ (`am3_5105.done.json` boxes.10pi,
  `converged_nonuniform: true`, rel $7.516\times10^{-14}$; sha `7f115a89…` matches
  WC/AM4 quotes).
- $\ln(88.93111974683856/87.61641959266794) = 0.0148937160102703$ (ratio
  1.0150051800824857, diff 1.3147001541706231) — WC/WD's rounded 0.01490 is correct.
  This is a two-box ratio only, explicitly not the frozen 3-box spread in both
  reports; no band verdict drawn from it. Correct.
- No 3-box spread exists: the only 12pi record (AM4) has
  `converged_nonuniform: false`, final dF $2.72\times10^{-34}$ (uniform state).
  EXP-5105-AM4 frozen criterion: spread computed only "if converged non-uniform
  (rel<1e-8, dF>1); else NOTDONE named, no spread". Checked mechanically:
  rel $5.07\times10^{-13} < 10^{-8}$ true but dF $>1$ **false** — criterion fails,
  so NOTDONE (gad cpu_cap; Newton collapsed to uniform) is the correct naming,
  and it is NOTDONE, not KILL: nothing bounds the true 12pi hole dF. Gad itself
  stopped at rel 0.0280, ~2800× above its rel<1e-5 tol, at the frozen cpu cap.
  PS-R51-4 H remains open (WD line 19; WC line 32) and blocks any unscoped
  L51-05 MET — none is claimed anywhere sampled (REPORT_5105: "no band verdict").

## 3. Load-bearing heavy verdicts, exhibition sample — VERIFIED except §3d arithmetic (C1)

(a) **L51-08 rep AGREE count 0 — VERIFIED.** `rep5108.done.json` (sha `7793f259…`,
matches WB): line 4 `predicate AGREE`; `count: 0` for lobpcg/shift_invert/contour
(lines 7/33/59; grep count of `"count": 0` = 3). Nearest lam 0.00010110175844924816
(lobpcg/contour; shift-invert 0.000101101780519422) — WB's 0.00010110176 correct;
nearest residuals ≤1.4977e-07, so "residuals <=1.5e-07" holds; next lam
0.00216375651 present; principal angles in `rep5108.log` lines 55–57 max
5.310335660340092e-07 ≤ WB's 5.4e-07; contour lam list length 2 (rank 2). Sigma
−1.8921191191855627e-04 in done.json matches WB. "Agreement upgrades nothing"
carried in both. Log sha `ca62f79d…` matches WB.

(b) **L51-06 leg N −0.31% inside 10% — VERIFIED.** `legn32_5106.done.json`
(sha `a75aeac3…`, matches WB): `lambda_p_M32 0.002170479812829175`,
`res_M32 2.076e-08`, `relative_variation_RMS_M32_vs_M24 -0.0031179620548175135`
= −0.3118%; recomputed from the two RMS values (−0.31179620548175135%) — identical.
$|\text{variation}| < 10\%$ bar; $\Theta=0.25$ fitted-labelled, $V=398987.637$
in file. Band application left to grader in both file and WB. Correct scope.

(c) **$\Theta_c$ disagreement 0.060 < 0.10 — VERIFIED.** `thetac_5106.done.json`
(sha `a98f9055…`, matches WB): `rel_disagreement_over_A0 0.06020335890843729`,
`tolerance 0.1`, `disagreement: false`; recomputed
$(A_{\rm ordered,mean}-A_{\rm disordered,mean})/A_0$ from file means = same value.
A/A0 ordered 0.17651/0.22063, disordered 0.13628/0.14046 — WB's 0.177/0.221 and
0.136/0.140 are correct roundings. "Both melted at Theta=0.25 under AM1 scheme;
raw Theta_c permanently non-discriminating" carried. No hysteresis flag claimed
beyond that scheme. Correct.

(d) **SLQ SEM vs 0.02 target — numbers VERIFIED, probe-count arithmetic REJECTED (C1).**
`slq_5106.done.json` (sha `b4873b6c…`, matches WB): `Theta_diff_mean
-2.418068574120601`, `Theta_diff_SEM 2.897218366098856`, std 10.036, 12 probes.
Recomputed from the 12 filed diffs (mean/SEM of $0.25\times$diffs): identical to
all printed digits. SEM/target = 2.897218366098856/0.02 = 144.86, so WB's "~145x"
is right as an SEM ratio (its heading says "variance target missed by ~145x" —
strictly the SEM ratio; variance ratio would be ~21000×. Wording, grader to note).
**C1:** WB's "~2e6 probes by 1/sqrt scaling" does not recompute:
$n = 12\times(2.897218366098856/0.02)^2 = 251{,}816 \approx 2.5\times10^5$ probes,
not $\sim2\times10^6$ (off by ~8×). The pricing conclusion is unchanged (plain
coupled SLQ cannot resolve 0.02 at affordable probe count; no prefactor number
quoted; Fourier-preconditioned variant named, not run), but the ~2e6 figure must
not be quoted forward. Deflation negatives in done.json (hole eeee 1 total 1;
bond eeee + 3 single-o total 4) match WB.

(e) **L51-07H returned-to-hole — VERIFIED.** `heavy5107h.done.json`
(sha `00c311d5…`, matches WC): seed centroid axis0 0.9464002263921281, result
centroid 0.0069225264898524624 (WC 0.9464 → 0.00692 correct); result
`dF 87.61642646873682`, `hole_dF 87.61641959266794`, difference recomputed
$6.876\times10^{-6}$ (WC +6.9e-6 correct); rel $3.855\times10^{-7}$;
dist-to-hole Frobenius 1.3455428677631665 (WC 1.346 correct);
`phase_distinct_axis0: false`, `distinct_candidate: false`, `below_hole: false`.
Log: rung1 Newton final dF 87.6164234687776 rel 3.464299e-07 (line 158) triggered
rung2; gad END it2251 cpu1501 rel 5.887e-05 dF 87.63742434192245 (line 251) —
WC's "plateau dF ~87.638, rel ~5.9e-05 at cpu_cap 1500, lam −0.18928" matches
(log lam −1.8928e-01 near end). No index certificate claimed for a non-distinct
result; band left to grader. Correct scope.

## 4. Desk verdict clauses + PS-R51 H answers — VERIFIED (sampled)

- **L51-01 MET(a)-in-form — VERIFIED as worded.** REPORT_5101 title and verdict
  (lines 1, 8–9): "MET(a) … at grade C/I1, form level only", codim compute does
  not freeze until sealing + full-solver tests; "Identity is not thereby decided"
  (line ~10); IRH_scalar ∈ G_K concession stated. PS-R51-1 (H) answered §"PS-R51-1
  (H) — ADOPT-AND-TEST; KILL-TEST RUN" (line 89): max deviation 0.023 tolerance
  units, killed for stated-model box only, wording box-qualified, full-solver
  repeat a compute-freeze condition. Observation for grader: report says sealing
  "pending"; STATE.md 11:11Z records sealing executed by non-fitter hand with
  outcome NO A-PRIORI TUPLE — report predates that entry; form-only scope is
  unaffected, but the pending wording is stale on the record as a whole.
- **L51-02 KILL — VERIFIED as worded.** REPORT_5102 title "KILL, C/I1; gauge capped
  kinematic"; verdict §5 "KILL, C/I1" with exact exhibits B/I1, verdict C on
  stated primitives; $\theta=0$ selected, generic $\{0,\pi\}$; no continuous
  Yang–Mills upgrade. PS-R51-3 (H) answered §4 KILL-TEST RUN: antisymmetric
  invariant subspace dimension 0, proposition confirmed, "verdict is KILL
  regardless" of the H-gate.
- **L51-04C / 04S KILL — VERIFIED as worded.** REPORT_5104C verdict (lines 9–10)
  "KILL (re-description) … grade C/I1", successor leg ABSTAIN named separately;
  PS-R51-2 (H) answered §5 ADOPT-AND-TEST/KILL-TEST RUN (zero-mode census: exactly
  4 translation zero modes, no discrete label), "no MET claimed".
  REPORT_5104S title/verdict "KILL (re-description), C/I1" (§5, exact exhibit B/I1,
  verdict C); PS-R51-2 answered §4 KILL-TEST RUN. $E_6$ stays a label in both.
- **L51-03 MET — VERIFIED as worded.** REPORT_5103 title "MET (enumeration) / text
  drafted, C/I1"; verdict scoped to candidate space with owners/kill tests/explicit
  opens, ToE text drafted only, "not put to Brandon in this run, not ratified",
  "No MET-substance". PS-R51-5 (M) adopted as class 8 with owner + kill test.
  (The verdict sentence itself omits "C/I1"; title + header lines 1–4 carry it.
  Wording nit for grader, scope unambiguous in context.)
- **PS-R51-4 (H)** answered in REPORT_5105 + `coord/PS_ANSWERS.md`: ADOPT-AND-TEST,
  kill test run, single commensurability class confirmed in part, H REMAINS OPEN
  blocking unscoped L51-05 MET — consistent through WB/WC/WD. PS-R51-6/7 answers
  present (REPORT_5108/5106, PS_ANSWERS); PS-R51-8 within-stratum addendum present
  in REPORT_M5110 (desk AUC 0.794, heavy 0.900, pooled 0.833). Dispositions for all
  8 propositions remain owed to lead/grader — not done here, by design.
- **No beyond-grade claim found in sample.** Grep over REPORT_*.md + WB/WC/WD for
  identity-decided / certified-saddle / gap-closed phrasing returned only negated/
  capped forms ("never certified saddle unscoped", "no gap closed", identity
  "candidate"). No unscoped L51-05 MET; no certified saddle; identity not decided;
  $\Theta$ fitted-labelled wherever a number is quoted; recount/G-D3 invariants
  restated unchanged in every report sampled. NOVELTY_TAGS51 counts (NO 6 / AR 2,
  substance pending) are internally consistent with its table; substance calls
  correctly deferred to adjudication.

## 5. Planted controls — BOTH CAUGHT (plant-validated at I1 strength)

- Plant A (arithmetic): deliberately wrong claim $\ln(dF_{10\pi}/dF_{8\pi}) = 0.0250$
  (the frozen spread bar, a plausible confusion). Recomputed value 0.0148937160102703
  differs by 0.010106283989729702, caught at any tolerance ≤1e-4 (Python, exit 0).
- Plant B (grep must-fail): `grep "converged_nonuniform.: true" am4_5105.done.json`
  returned no match, **exit 1** as required — the record does not contain a
  converged-12pi claim for a careless reader to quote.
- Honest scope: these plants validate that the arithmetic and grep checks above
  can fail loudly; they do not validate the underlying heavy computations, the
  desk derivations, or anything beyond record/arithmetic consistency. Same-model
  I1 throughout.

## For the grader (no earlier than 2026-12-17T08:00Z)

Apply bands; settle C1 (~2.5e5 not ~2e6 SLQ probes; "145x" is SEM ratio) and C2
(cpu/it segment wording) as record corrections; note REPORT_5101 sealing-pending
staleness vs STATE 11:11Z and REPORT_5103 verdict-sentence grade omission;
PS dispositions for all 8 propositions and NO-substance recount still owed.
Nothing in this spot-check moves a grade, verdict, or the recount.
