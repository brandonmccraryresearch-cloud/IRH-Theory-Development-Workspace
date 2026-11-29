# Record fixes — run 15, companion to `IRH_GAP_INVENTORY_2026-11-12.md`

## 1. Run-15 end-of-run record commit (w-rec15e, 2026-11-29)

Branch `run15/record-end`, cut from main `b7a20b2c9f22b6492897033cfdf528128b1e1f9b` (= origin/main after `git fetch`; the v95 paper merges by Brandon's order, inventory unchanged by them, sha256 `912b8d79…` at b7a20b2); not merged. Author w-rec15e (Dragon subagent, I1, same model). Applies only the three adjudicated run-15 rulings in `swarm/run15/adj/` and the coordinator notes named in the brief; each item names its ruling and the ruling file's sha256. Lane deliverables (`G-A12s3.md`, `G-E5f.md`, `G-D3d.md`, the three `V_REPORT.md`, `OUTPUTS.md`, `RESUME.md`, …) are **not edited** (deliverables are never edited after verification); their corrections live here. No `.tex` or PDF is changed. Manuscript-facing candidates are collected in `programme/RUN15_MANUSCRIPT_NOTES.md`. Logs: `swarm/run15/w-rec15e/logs/`. Nothing here raises a grade beyond its ruling; every Status line written is copied from, or a faithful merge of, a ruled status line.

| ruling | sha256 | content |
|---|---|---|
| `a-ge5f_RULING.md` | `59ae456859d88620e6331473c6613f9fd544a24f3dc0c3b2d63b677d371b008a` | EXP-1502: G-E5 $p=5$ OPEN, $[9171,40959]$ not narrowed (C/I1); D-1502 both halves NOT MET; strata lemma B [MV]4D/I1; purity correction |
| `a-ga12s3_RULING.md` | `c5622571a68d2ba8bd7d6e010a284adcf57f4b6dce81ad3e86dcffbfa8700e59` | EXP-1501: G-A12 S2 OPEN; CS-1 and CS-2 CLOSED_SCOPED (B/I1); B-1501 20/20 C/I1; coverage 93.769% ±0.054% stands |
| `a-gd3d_RULING.md` | `2ae876b00d686b0cf720e302860a12c496fdb81f88632a43a97f1273b77c4297` | EXP-1503: G-D3 P2 at $L=5\pi$, $N=48$ "selects $D_4$" at realized $n=72$ (C/F3/I1); per-seed B/F2/I1; member degeneracy CLOSED_SCOPED B/F2/I1 |

### 1.1 a-ga12s3 (EXP-1501), G-A12 S2

- **Inventory G-A12 S2. Applied:** the §R6 proposed wording is the current S2 note (run-14 note relabelled "superseded at the run-15 end-of-run record commit, kept for the record"; run-13 note unchanged). G-A12's first Status line (CLOSED-scoped, run 11) is unchanged, so its recount class is unchanged.
- **CS-1 and CS-2. Applied** as CLOSED_SCOPED scoped findings inside the G-A12 entry, not as new gap ids (the ruling files no new id): CS-1 (B / I1, F2) "The 15 run-14 D-1401 `sing` node boxes contain no point of {$|K|^2=u^2$}. The `sing` failures there were interval overestimation, not real crossings."; CS-2 (B / I1) "The vertex-stabiliser fold for ball 0 q3 / ball 1 q7 has factor 1 (no reduction)."
- **Run-14 reading refuted (R1).** The run-14 reading "q2 straddles 0 on interior surfaces" (recorded UNVERIFIED; RECORD_FIXES_run14 §1.4 F4) is **REFUTED** for the 15 boxes: the zeros of $q_2$ are isolated points $y_K$.
- **Grade ruling (R2).** The verifier's B / I1 for V2 (B-1501) is **rejected**; B-1501 is C / I1, F3. The independent evaluator re-probed 47 of 11,082 leaves: 44 RECERT, 3 UNDECIDED_AMB (node 17; 32, 63, 74 ambiguous peaks, above the route's limit of 5), 0 refuted.
- **R5(a) FALSE.** "v-ga12s3's own vleaf re-certified all 47/47 seeded C leaves" → 44/47 RECERT, 3 UNDECIDED_AMB, 0 refuted (vleaf_B.log:57, sha256 `eac30c09…`).
- **R5(b) TRUE.** Run-14 D-1401 split 15 sing / 5 gradient / 0 degenerate (run-14 diag14.log:33).
- **R5(c) TRUE — record fact confirmed this run: run-14 main chart gap regions = 1003** (in 29 roots; run-13 partial_main_A2.log:1200 `gaps 1003`). "1103" appears in no record and is refuted.
- **Numbering (R3).** The 241 NOT-RUN P2 nodes are job IDs 781–1049 (verifier) = queue index 762–1002 (author): the same set in different numbering.
- **Stale lane file (R4, author fix requested).** `w-ga12s3/G-A12s3.md` (sha256 `cf43e9e518bc…`) §Status still says C-1501 "NOT EVALUATED (disk gate)", "queue 20 NOT RUN", and that the residual "cannot be stated"; written before CH0/CH1 under #75. Correct record: C-1501 **NOT MET**, 29 NOT RUN, residual ball 0 0.4818878173828125 ru (21 gaps), ball 1 0.46485233306884766 ru (8 gaps). OUTPUTS.md, RESUME.md, resume.json and board #79/#82 are correct. Not edited by w-rec15e (deliverable).
- **Unreconciled, not load-bearing (R3).** Author 847,011 P2 leaf lines (wc over /dev/shm) vs verifier 540,482 in certified nodes; the 306,529 difference presumably sits in the 10 timeout partials, unshown. Author to reconcile; changes no verdict.
- **G0-mp incomplete (R4).** Ball 0 5/5 with 0 violations; ball 1 cut at the wall after 1 leaf (no EXIT); balls 3 and 6 NOT RUN. Must be finished before the ball-residual reduction is used above C.
- **Proposed verifier lessons (R8, for the coordinator to number):** (V-a) gate scripts parse kB integers in shell arithmetic and self-test the parse on a known value before the first launch; (V-b) never infer which jobs completed from a `sed` range over driver output — count the per-job logs. Author lessons L15-ga12s3-1..8 ACCEPTED (ruling R8). Not filed here; F/S numbers are the coordinator's.

### 1.2 a-ge5f (EXP-1502), G-E5 $p=5$

- **Inventory G-E5. Applied:** the §R6 proposed wording is the new current $p=5$ bullet; the run-14 bullet is relabelled "superseded as the current $p=5$ note at the run-15 end-of-run record commit, kept"; the first Status line adds "run 15, EXP-1502, ruling a-ge5f: $p=5$ degree OPEN, interval $[9171,40959]$ not narrowed (C/I1)". Class unchanged (OPEN).
- **R4(a) FALSE.** "v-ge5f found (5,2) at affine dim 3 on msolve, engines disagree" → v-ge5f log_M_ST52 `Krull dim = 2` (rc 0, EXIT=0) and log_SING `STRATUM P1 (5,2) … affine dim = 2`; no engine disagrees on any stratum; kill rule not triggered. Any "v-ge5f (5,2) dim 3" phrasing is wrong.
- **R4(b) TRUE.** (1,1) direct check dim 2 on both engines (log_ST11S `#G = 3062 dim = 2`; log_M_ST11 `Krull dim = 2`).
- **R4(c) PARTLY TRUE — wording fix.** "lead files for six strata byte-identical" → "six lead files (five strata + pass 2) byte-identical": (1,6), (2,0), (2,5), (3,9), (5,2) and (2,0) pass 2. Byte identity is evidence the two lanes' msolve inputs are equivalent, not extra binary independence.
- **R5 refuted.** "Run 14 showed T′ leaves $\{\beta=0\}\cap H_\infty$ at projective dim 3" is FALSE: run-14 log_P1d:26–40 (sha256 `42316428…`) gives Krull dim 3 (affine cone) = **projective dim 2**, as the run-14 ruling and the inventory (run-14 fact (c)) already record. No record error attributed to either lane; the claim is not in the author's files.
- **Purity correction (R6, binding).** `w-ge5f/G-E5f.md` §4 alternative "(a) $\bar V\cap H_\infty$ really has 3-dimensional pieces there" is **excluded** by purity ($V(I_5)$ pure dim 3, run 13 A-1, B [MV]4D/I1, F2 ⇒ $\bar V\cap H_\infty$ pure projective dim 2), and its consequence "the codim-3 section route fails as designed" does not follow. The verifier's "decisive test" (does $\bar V$ meet $H_\infty$ in dimension 3) is mis-posed the same way (run-14 lesson L14-age5-3). Recorded in the G-E5 bullet; lane files not edited.
- **68-chart recording rule (R2).** A strata pass is recorded as "all 68 charts ≤2 via the strata lemma (B/I1)", never as 68 per-chart runs. In run 15 half 2 fails on its literal wording (chart (2,0) affine dim exactly 3).
- **Not ruled useful (R7):** arc/Hensel lift tests at generic points of $F_{02}$, $F_{11}$ or $\{\alpha=0\}$; the multiplicity-at-infinity route "if (a) holds". Recorded in the G-E5 next-attack line.
- **Lessons (R8):** L15-v-ge5f-1, -2, -3 ACCEPTED (-3 with the addition: name components of $V(\text{tops})$ only; Jacobian rank in char $p$ in $u=r^p$ where inseparable); adjudicator proposal L15-age5f-1 (purity pre-report check). **L15-ge5f-1…6 NOT FOUND** by the adjudicator (in the author's final handoff only, per run-15 STATE 22:2xZ); the coordinator rules on them in LESSONS_run15. Not filed here.
- **Process (R8):** the coordinator missed the A2b countersign window (#54); A2b was correctly not run; the $\{\alpha=0\}$ recon item carries to run 16. Coordinator-only file access hardening is the coordinator's decision.

### 1.3 a-gd3d (EXP-1503), G-D3

- **Inventory G-D3. Applied:** one merged OPEN-narrowed Status (run-13, run-14 and run-15 rulings) carrying "under prior U\* (Dragon's delegated choice, swappable)" and the box/point scope; the §R7 proposed wording is reproduced as the new "(iii) at $L=5\pi$, $N=48$ (run 15)" sub-bullet; the run-14 status is kept as "Pre-run-15-end status (superseded)"; the run-14 $L=5\pi$ reduced problem and next attack are marked partly answered / partly done. Class unchanged (OPEN).
- **CLOSED_SCOPED item. Applied** as a scoped finding inside G-D3 (not a new gap id): $D_4$ member-type energy degeneracy at $N=48$ and disappearance of the $N=32$ in-grid offset, B / F2 / I1 for the 4 member types seen on both routes; the 5th type $(4,4,3,3)_{16}(7,1,0,0)_8$ author route only, C / F3 / I1. This supersedes, for $N=48$, run-14's C/I1 "member degeneracy at $N=48$ (aliasing)" item.
- **R6(a) FALSE.** "v-gd3d sampled t01–t72 seeds matched the author member type on 7/8" → **8/8** (final_vagg15.log:44 "same_member_type 8/8"; adjudicator's independent orbit mapping 8/8).
- **R6(b) TRUE — record fact confirmed this run: run-14 P2 $N=32$ author route = 39/40** (run14/w-gd3c/logs/agg_final.log, sha256 `eba5cdd1…`, line 12 "POINT P2 n 40 nD4 39 … label mixed").
- **R6(c) TRUE.** $D_4$ member-type split of the 72 author ends 24/10/14/5/19 (histogram order; G-D3d.md lists the same counts sorted 24/19/14/10/5).
- **Label scope (R1, R2).** "Selects $D_4$" at $N=48$ is on the author population $n=72$ only, C / F3 / I1. The combined 80/80 (author t01–t72 + verifier t73–t80, mixed route, Wilson [0.95418, 1.0]) is **data only, no label** (no pooled or two-route rule pre-registered in EXP-1503; run-14 precedent R11 / L14-agd3-5). The verifier's softer reading (V_REPORT:64) is **not adopted**.
- **dt label (R3).** "dt-stable (partial, 8/10)" under A1 §5 is correct; it is **not** EXP-1503's full "dt-stable" (≥9/10), which stays open.
- **Shared IC generator (R2, disclosed F-122 deviation).** No effect on the per-seed F2; a future same-key label-level count shares the IC *sampling* and must disclose it. Independence stays I1.
- **Unverified incident (R9.6).** "/tmp scratch wiped, tooling recovered" is not in the author's written record (G-D3d.md §5, RESUME.md, OUTPUTS.md, board posts read): UNVERIFIED from the records. The author should add a board note; deliverables are not edited.
- **Lessons (R9):** L15-gd3d-1..9 and L15-vgd3d-1..4 ACCEPTED (L15-gd3d-8 to be merged with the author's written L15-gd3d-6, one number); adjudicator proposals L15-agd3d-1 (print worst-case-imputation label at the target $n$) and L15-agd3d-2 (check facts submitted for confirmation against the raw log line). Not filed here.

### 1.4 Coordinator notes (brief items 1–3; not gap changes)

- **Disk-gate change (process note, not a gap change).** Run 15 launched under a new-launch disk gate of "df ≥ 22 GB" (`df -BG / ≥ 22`; board #40, #67, #69). The gate failed at 2026-11-29 00:41Z (df -BG 21; 22,256,775,168 B), not run-15 caused (run-15 tree ≈0.15 GB). Under **Brandon's order of 2026-11-28 21:22 CST** (relayed by the main agent; board #75) the gate was changed to a **chunked rule**: a chunk may launch below the 22 GB gate only if (1) its peak footprint on / and /dev/shm was measured on a first small chunk and posted, (2) the per-chunk / footprint is ≤ 0.5 GB, outputs compressed as they finish and /dev/shm scratch removed after each chunk, and (3) `df -B1 /` ≥ 21,474,836,480 B (20 GiB) and MemAvailable ≥ 25 GB before every launch. Prereg / verifier / adjudicator structure unchanged.
- **Work NOT RUN because of the disk gate, per lane (as listed in the rulings):**
  - G-A12 S2 (a-ga12s3 R3, R4): 241 P2 nodes (job IDs 781–1049 = queue index 762–1002); 29 Phase C queue entries (= the 29 residual ball gap nodes). G0-mp balls 3 and 6 NOT RUN and ball 1 cut at the wall (a-ga12s3 R4; wall, after the gate period).
  - G-D3 (a-gd3d R1, R9.1): 8 author-route seeds t73–t80 and dt pairs t09–t10 — 10 jobs NOT RUN (wall and disk gate; gate block 00:39:49–03:44Z). The $N=48$ Hessian is NOT RUN for memory, not disk.
  - G-E5 (a-ge5f): none attributed to the disk gate. Step 4 was not run because the D-1502 gate closed; A2b was not run for want of a countersign.
- **Planted controls.** Each run-15 audit carried planted false claims as controls (run-15 STATE: P15-A2, P15-B … P15-F, all caught). The false submitted facts the rulings refute (a-ga12s3 R5a, a-ge5f R4a, a-gd3d R6a; the "1103" figure) are recorded above with their correct values; they were never in the inventory. The coordinator-only control file was not opened by w-rec15e.

### 1.5 Recount (frozen `recount.py`, sha256 `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7`)

| point | commit | entries / open / closed / closed-scoped / non-gaps | log |
|---|---|---|---|
| before | b7a20b2 | 90 / 45 / 27 / 14 / 4 | `recount_before_b7a20b2.log` |
| after rulings | 3e0f390 | 90 / 45 / 27 / 14 / 4 | `recount_after_rulings.log` |
| after §0/Appendix | d2cb50b | 90 / 45 / 27 / 14 / 4 | `recount_after_counts.log` |

Moves: none between classes (per-entry class list identical before and after). No new entries. By group: A 35/15/10/10/0; B 9/4/3/2/0; C 23/13/7/1/2; D 12/10/0/1/1; E 11/3/7/0/1. By owner (open, 45): Brandon 18, Co-scientist 13, Local 9, Literature 5 (unchanged). The run-15 CLOSED_SCOPED findings are sub-items inside G-A12 (already closed-scoped by its first Status line) and G-D3 (open), so the frozen first-Status-line rule does not count them separately.
