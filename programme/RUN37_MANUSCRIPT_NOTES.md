# Manuscript notes — IRH run 37 (2026-12-08)

**Verdicts:** D-37 KILL, C/F3/I1, as a returned-residual +
mechanism-identification verdict only; E-37 MET, C/F3/I1, as an
exact-evaluation verdict only. **Recount:** 90/45/27/14/4 UNCHANGED
(twenty-fourth straight run unmoved). G-D3 stays open in the ledger; G-E5's
gap-closure condition is met as frozen (ledger update is a separate parent
action — the inventory file is unedited). No manuscript text changes in this
run; the notes below record what the run establishes for the manuscript
record.

## What run 37 establishes

- **Preconditioner restoration does not move the plateau (D-37 KILL).**
  With $M = Mop$ restored at $c_{\mathrm{pre}} = 1.0$ under the run-34 seed,
  mode 4's own single-mode trajectory still reads $r_1 =
  2.1999928254742363\times10^{-7}$ on $F = 2.199920\times10^{-7}$ ($r_1/F =
  1.0000$, in the KILL band). The D-31c KILL is confirmed on the restored
  lever. **Attribution caveat that must travel with this result:** the lever
  leaves $M$ confounded with $c_{\mathrm{pre}}$ — the KILL attributes to the
  restoration at $c_{\mathrm{pre}} = 1.0$ jointly, not to $M$ alone.
- **Full 277-count placement is done — on the exact rational route (E-37
  MET).** $N_{\mathrm{exact}} = 277$ distinct finite full-coordinate points;
  both extremals matched $\le 10^{-6}$ unique at exact precision (y135
  3.910058570552834e-10 at arg 19, y221 4.253994890713613e-10 at arg 20;
  second distance 3.51e+05). **This MET is exact, not float-cast:** the
  E-36b float-cast qualifier does not apply here — do not conflate the two.
  The run-36 overlap's "full-precision" leg was print-limited (record
  correction 40: 15-digit decimal prints, not full-precision midpoints);
  the true full-precision values are the E-37 exact distances above.
  G-E5's gap-closure condition is met as frozen.
- **A price-gate denominator is the solver's TRUE iteration count (record
  correction 42).** SciPy `lobpcg` slices the returned residual history to
  the best iteration (+2 rows), so `len(hist)` is a truncated length on a
  maxiter-exit. The v1 sliced-denominator rate (7.3033 s/iter) projected a
  spurious priced-infeasible KILL (8799.0 s); the v2 correction (true rate
  1.11375 s/iter, projection 1371.6 s) changes no kill condition, verdict
  band, cap, tolerance, or grade. The correction is a correction, not a
  loosening (v-rec37 11h).

## What stays open

- G-D3: the plateau persists on every lever tried; the next attack is the
  near-zero cluster itself — how many modes sit below 0.02033, and whether
  the $Y$-constraint is complete.
- G-E5: the gap-closure condition is met as frozen; the ledger update
  (inventory edit + recount) is a separate parent action.
- D-34a: no lane frozen; the mechanism question ("what separates the seeds,
  since the tail does not") stays open.

## Record hygiene (for future runs)

- The D-37 close record's "in-lane conda" checker claim was wrong as filed:
  both D-37 checker executions ran under system Python 3.12.3. It was
  corrected at merge by a post-close conda re-run (v-rec37 R1), with the
  original system-Python result preserved as
  `d37b_chk_result.sys-first.json`. A checker re-execution claimed under a
  second binary must be verified from the result JSON's `versions` stamp
  before the close record states it.
- Per-arg partial intermediates (`e37b_exact_partial.json` and its
  `.notdone-v1` twin) are outside the freeze-fields amendment (merge-record
  ruling R3); verdict-bearing result JSONs — including harness-written files
  — all carry the four fields.
- The run-37 reframe agent's unaccounted failed `process.poll` is accounted
  for in the run-37 record (adjudication R37-7 + report), not hidden.
