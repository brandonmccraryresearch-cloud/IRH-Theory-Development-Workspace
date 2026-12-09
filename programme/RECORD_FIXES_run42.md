# Run-42 record corrections 71–77

Numbers are allocated from the carried range. Run 41 ended at correction 70. Every item is file-evidenced; paths are relative to `swarm/run42/`.

## 71: the D-42 result mislabels an above-band $r_1$ as "gap"

`w-gd3/d42b/d42b_result.json` files:
- `r1_band` as "gap (1.1e-7, 1.98e-7)";
- `reason` as "r1 = 3.653479e-07 in the pre-registered gap".

The value $3.65\times10^{-7}$ is ABOVE the KILL band $[1.98,2.42]\times10^{-7}$. EXP-4201 (d)4 names only three regions: MET, KILL, and the gap $(1.1,1.98)\times10^{-7}$. A value above $2.42\times10^{-7}$ is therefore NOTDONE by exclusion. The filed verdict NOTDONE is correct and stands; only the label is wrong.

Cause: `d42b_decide.py`'s final `else` branch carried the run-41 label text verbatim.

The result JSON is NOT edited. This correction is the record. The checker re-derived NOTDONE independently.

PS-R42-7 had named this unnamed region before the result.

## 72: D-42b checker v1 failed its own bar; v2 is a post-result checker-bar change (FLAGGED)

**v1.** `d42c_chk.py` v1 required $10^{-6}$-relative agreement on both pairs.
- Under system Python 3.12.3 / NumPy 1.26.4 the fresh-pair residual differed by $7.54\times10^{-6}$ relative ($5.8\times10^{-16}$ absolute, on a value of $7.65\times10^{-11}$), so v1 exited 1.
- The stale pair agreed to $6\times10^{-9}$.
- v1's outputs are preserved:
  - `d42c_chk_sys.v1.log`
  - `d42c_chk_result_sys.v1.json`
  - `d42c_chk_conda.v1.log`
  - `d42c_chk_result.v1.json`
  - the script, as `d42c_chk_v1.py`

**v2.** v2 keeps $10^{-6}$ on the decisive stale pair. On the fresh pair it applies the FROZEN EXP-4202 (d)1 control tolerance of $10^{-3}$ relative, which the fresh pair meets with a 130× margin.

This is a loosening of an UNFROZEN checker bar made after seeing the result. It does not touch any frozen kill condition, and the verdict is unaffected: the fresh pair enters the rule only through $\|r\|<1.1\times10^{-7}$ and the $10^{-3}$ reproduction. It is flagged for Brandon's review. If he rejects it, the D-4202a packet's checker row falls back to v1 FAIL. The packet then fails `check_record.py`, and D-4202a stays NOTDONE with no change of verdict.

**Second v2 change (v-rec42 R2):** v2 also changed the FFT calls to pass explicit `axes=(0, 1, 2, 3)` (silences a NumPy-2 deprecation). No numerical effect: v1 and v2 system-Python outputs are bit-identical. `d42c_chk_v1.py` (mtime 16:01) is a copy of the v1 script taken at the v2 edit; the v1 outputs date from 15:16.

Cosmetic: v2 still names its per-pair flag `agree_1e-6`. The flag means "agrees at that pair's tolerance".

## 73: the agenda's residual definition, corrected before the freeze

`RUN42_AGENDA_REFRAMED.md` §2 wrote $r=Ax_4-\lambda_4Mx_4$. Every filed G-D3 residual is computed by the `d37b_target.py` assembly line `rj = Happ(Xv[:, j]) - float(w_sorted[jj]) * Xv[:, j]`. That is plain $Hx-\lambda x$: no parity operator, and no $M$, which is a preconditioner and not a mass matrix (B=None).

EXP-4202 used the filed definition, and the control reproduced the filed residuals bit-exactly. PS-R42-4 found the same trap independently.

## 74: a restart after CHAIN DONE

**Last lines in the old boot.** `coord/chain42.log` wrote its last line, "CHAIN DONE", at 15:59:34 UTC in boot `50481963-7b54-43a9-b0d6-08311394efa9`, uptime 7248.99 s.

**New boot.** The next observation, at 15:59:57 UTC, found boot `fbbece77-2dcd-4a2e-9c6d-8c85db739540` with uptime 50.84 s. That implies a boot time of about 15:59:06, which is 28 s BEFORE the old boot's last line. The discrepancy is UNVERIFIED; candidates are a VM clock offset and uptime counting from VM start rather than guest wall time.

**No step killed.** Every lane output was complete: both `.done` markers carry boot 50481963, and the result JSONs record `boot_after` = 50481963.

**Background waiter killed.** The waiter `proc_1d6f5a371fb7` was killed by the restart (SIGTERM). State was established from boot_id, uptime, the chain log and the sentinels, per R40-F-1085.

**What ran in the new boot.** Checkers, negative controls, packets and adjudication ran in fbbece77. They are deterministic re-derivations and changed-input controls, not solver re-runs, so the PS-R39-5 rule (control and target in one boot) is met for the filed solves.

**Do not re-run the chain on these markers.** The new boot guard would, by design, quarantine the dead-boot `.done` markers and re-run the solves.

## 75: the host CPU changed across the restart

| | Before | After |
|---|---|---|
| `sysrec.jsonl` rows | 1–6 | 7–8 |
| Boot | 50481963 | fbbece77 |
| CPU | "AMD EPYC 9D64 88-Core Processor" | "AMD EPYC 9D25 126-Core Processor" |
| Flags sha256 | `8c38c1e7…dd26` | `d7900904…8e0e` |

In both boots OpenBLAS 0.3.34 reports architecture "Cooperlake", and the new boot's `OPENBLAS_VERBOSE=2` probe prints "Core: Cooperlake".

This is the first file-evidenced host change across a restart. It bears on correction 70, the run-41 cross-boot non-reproducibility, but does not settle it, because that run's boots were not recorded.

## 76: the coordinator's desk predictions were wrong on both lanes

- EXP-4201 (b) predicted D-42 KILL, reasoning from pure in-span leakage. The result was NOTDONE, above the band.
- EXP-4202 (b) predicted D-42b MET, with the in-span part dominant. The result: in-span is 0.437 of the norm, 19% of $\|r\|^2$.

The mechanism reading behind both predictions, "the floor is stale-$Y$ leakage the iteration cannot touch", is refuted as the whole story. The pattern-seeker's split (leakage plus preconditioner excess) predicted both outcomes. The miss is recorded as is; no prediction was revised after a result.

## 77: pattern-seeker timing

`ps/PROPOSITIONS.md` was first filed at 14:59:36 UTC (pattern-seeker's account) and written again: its actual mtime is 14:59:55.69 UTC (v-rec42 R3). It was first written 90 s AFTER `w-gd3/d42c/d42c_result.json` existed (14:58:06 UTC). The pattern-seeker disclosed this itself and states it did not open the file.

Its D-42b predictions (PS-R42-1/2/4) are therefore not provably blind. Its D-42 predictions (PS-R42-5..8) are provably pre-result: they precede the D-42 control start at 15:00:39 UTC.

Cause: the coordinator launched D-42b (14:57:45) before the pattern-seeker's file landed. See lesson R40-F-1090.
