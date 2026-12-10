# v-rec46 — independent verification of IRH run 46

- **Verifier:** v-rec46 (independent; built, verified or graded nothing in this run).
- **Window:** 2026-12-10 22:00–22:08Z. **Boot ID at start:** `1316a121-f62d-4623-a846-6a1595ac2b48` (22:00:14Z). **Boot ID at end:** `1316a121-f62d-4623-a846-6a1595ac2b48` (22:06:56Z) — unchanged, no restart, so no step is NOTDONE.
- **Budget:** ~8 min wall, peak RSS 400 MB, ≤1 GB; no new heavy solves, no lock taken (all checks light: threads 1, `ulimit -v 4194304`, conda Python 3.11.16).
- **Written only to** `v-rec46/` (`VREC46_REPORT.md`, `VREC46_BARS.md`, `logs/`, `checks/`).

## Verdict: CONDITIONAL GO

All verdicts, grades and the recount reproduce. The single failing item is a record-consistency failure on one packet under the current checker (check 1, correction 147 / R1 below): packet 4603a fails `check_record.py` de92cc60 under both Pythons, for a documented, understood reason — the checker's CR2 exit-code provenance rule cannot read a multi-stage chain log. No verdict, grade or recount item fails. The condition for GO is R1 (log correction 147 and route it to the checker maintainer); no lane needs re-running.

## CLAIM and STATUS

**CLAIM.** Run 46 closes as reported: FP-PS-5 CONFIRMED-S5 at B/F2/I1; L46-R ORIENT-SOME, L46-O AXIS-PREFERRED, L46-C STABLE, all C/E/F3/I1; L46-A0 DC1 point NOTDONE with DC1b BOUND per box at C/E/F3/I1 (with the CPU-overrun disclosure); L46-A G-NOTDONE with scoped descriptive index data at C/E/F3/I1; L46-B NOTDONE-DEFERRED, no grade; recount 90/45/27/14/4, G-D3 OPEN; 15/15 pattern-seeker propositions dispositioned; FP close review done and summarised in the close report.

**STATUS.**

| Check (brief §) | Result |
|---|---|
| 1. `check_record` all six packets, both Pythons, `--self-test`, tamper | **PARTIAL** — 5/6 rc 0; **4603a rc 1 both Pythons** (CR2, see §1); self-test rc 0 both; tamper rc 1 both |
| 2. Recount | **PASS** — 90/45/27/14/4, byte-identical below header, rc 0 both Pythons |
| 3. Hinge numbers, own code | **PASS** — quintic root to $4.8\times10^{-41}$; e2 Rayleigh quotient to $1.4\times10^{-12}$, below $-\tau$ at $1.196\tau$; op $\Delta F$ to $1.4\times10^{-14}$ |
| 4. Grade-ceiling scan | **PASS** — nothing above C/F3/I1 except FP-PS-5 B/F2/I1; no barrier/$\Phi$/rate/$\varepsilon$ statement; no cross-box extensive-$F$ comparison; DC1b disclosure present; G-D3 label flagged swappable |
| 5. FP corrections 141–146, 161–164 | **RULED** — all ten ACCEPT (see §5); 147–160 confirmed free |
| 6. FP close review + PS dispositions | **PASS** — review exists (three hands, one boot, no restart), summarised in RUN46_REPORT §5; 15/15 dispositions in ADJ §P2.3 |

## 1. check_record (checker sha `de92cc60…5f54`, log `logs/check_record_vrec46.log`)

| Packet | conda 3.11.16 | /usr/bin/python3 3.12.3 |
|---|---|---|
| w-ps5/review_E-4600a | rc 0 | rc 0 |
| w-r/review_E-4601a | rc 0 | rc 0 |
| w-r/review_E-4602a | rc 0 | rc 0 |
| w-c/review_E-4603a | **rc 1** | **rc 1** |
| w-a/review_E-4604a | rc 0 | rc 0 |
| w-a/review_E-4605a | rc 0 | rc 0 |
| `--self-test` (18 tests) | rc 0 | rc 0 |
| Tamper copy of 4601a (band ORIENT-SOME→ORIENT-ALL) | **rc 1** | **rc 1** |

The tamper was caught as a manifest digest mismatch in both the run outputs manifest and the checker inputs manifest, exactly as in the grader's pass-1 tamper. The tamper copy was deleted after logging.

**The 4603a failure.** The only error, identical under both Pythons:

> `e46c-run: exitCode 0 matches only some wrapper stamps (wrappers disagree) [generic_rc=0@3, generic_rc=0@5, generic_rc=3@7, generic_rc=1@9, generic_rc=0@12, generic_rc=0@13, generic_rc=3@14, generic_rc=0@16, generic_rc=0@18, generic_rc=0@20, generic_rc=0@22, generic_rc=0@24, generic_rc=0@26, generic_rc=0@28]`

Root cause, established from the record file itself (`w-c/review_E-4603a/e46c-run__chain_c.log`, 29 lines): the target row's record is a **multi-stage chain log**, and the CR2 generic fallback treats every bare `rc=N` in it as a wrapper stamp for the target row's exit code. The log legitimately contains three different exit codes:

- `stage plant rc=3` (line 7; also `skip plant … rc=3`, line 14) — the planted known-bad control, its own row `e46c-plant` (exitCode 3, declared `expectedNonzero` with a frozen expectation, which passes CR1);
- `stage lattice_b rc=1` (line 9) — the pre-D2 bracket failure, re-run to rc=0 after the disclosed amendment D2 (line 16);
- all decision stages rc=0, chain DONE (line 29).

So the target row's declared exitCode 0 is truthful for the chain as a whole, but the current checker has no way to express "this record file contains several commands' exits": the CR2 note-escape exists only in the inner-stamp branch, and all stamps here are wrapper-tier `generic_rc`, so **no review.json note can make the current checker pass on this record file as-is**. The fix belongs to the checker (teach CR2 that `stage <name> rc=N` lines are per-stage stamps; the row's exit is the chain's terminal state), or to a packet rebuild with a stage-aware target record — with the original packet kept, per the run's own rebuild rule (corr 140 pattern).

This is a checker-vs-record-format mismatch, **not** a verdict defect: the pass-1 grader ran the old checker (sha `774071…`) and got rc 0 on 4603a; the change is the AM-W54-CR2 tightening, exactly the housekeeping the pass-2 grader flagged as optional ("Re-running the pass-1 packets on de92cc60 is optional housekeeping"). VC independently re-derived STABLE by a dense-LAPACK route under both Pythons (VC_REPORT §GO), so the L46-C verdict does not rest on this packet's rc. I log it as **correction 147** (next free number; 147–160 verified free in §5) and required fix R1.

## 2. Recount (log `logs/recount_vrec46.log`)

- `recount.py` sha `17ff88cd68497ce597325ec7943b2dc05cdf57714424ca92a0921dc1987cd6d7` (matches brief); inventory sha `e54d1127ac10b17b1dcc5fd8c14ee964422cbd8ef03404301d82aa44018d219d` at IRH main `a53fa2c` (matches `recount46.log` header).
- rc 0 under both Pythons; conda and sys outputs byte-identical; body byte-identical to `coord/recount46.log` below its two header lines.
- **90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap.** G-D3 OPEN. No gap closes; 33rd straight run with no change, as reported.

## 3. Hinge numbers, own code (script `checks/vrec46_hinge.py`, log `logs/hinge_vrec46.log`)

The record operator library `ga10core.py` (sha `51430a05…`, as cited by the FP reviewer) was used only as the discretisation definition (Sector transforms, `energy`, `hess_apply`); all arithmetic and comparisons are this script's own. No new solves.

- **Quintic root.** From the coefficients in `w-ps5/ps5_sympy_galois.py`: 5 roots, 3 real (own SymPy `nroots` at 50 digits); Newton-refined in mpmath at 50 digits, $\eta_{lo} = 0.5671599024481396904803982449572219216938$, matching the recorded value to $4.8\times10^{-41}$ ($P(u_{lo}) = 2.5\times10^{-38}$). Irreducible mod 7 by own factorisation over GF(7). Upper edge $\sqrt{141/295} = 0.6913509251421562$. **PASS.**
- **e2 second negative.** From saved `work/Q_e2_eeee.npz` ($\phi$, $n=10$, 6 ppp, $r=-31/30$, $m=-0.39262962868485546$) and `work/eig_e2_eeee_oeee.npz` (stored $w_0=-1.2099141052283942\times10^{-4}$): my Rayleigh quotient $R=-1.2099140914276704\times10^{-4}$, differing from the stored eigenvalue by $1.38\times10^{-12}$ (residual $2.06\times10^{-5}$, consistent with the float32-stored eigenvector). With $\lambda_0=-0.10118273293868182$ from the packet, $\tau=1.0118273293868182\times10^{-4}$; $R<-\tau$ with $|\,R\,|/\tau=1.1958$. Translation overlap from my own spectral derivative (self-test max error $5.3\times10^{-15}$ on $\cos 2x_1$): $-4.75\times10^{-11}$, agreeing with the FP reviewer's $-4.8\times10^{-11}$ and confirming the mode is translation-distinct. **PASS.** (The VA report's "overlap 0.013" is a different overlap convention; both are $\ll1$ — see observation O1. The verifier's shift-invert re-solve was not repeated: the Rayleigh-quotient route on saved fields settles the hinge value within budget.)
- **Op control $\Delta F$.** From saved `work/Q_opctl.npz` ($n=12$, 6 ppp, $r=-0.35$, $m=-0.18$): recomputed $\Delta F=60.16917188162293$, differing from the reproduced $60.169171881622944$ by $-1.4\times10^{-14}$ and from the record $60.169171881622916$ by $+1.4\times10^{-14}$ (float64 rounding). **PASS.**

## 4. Grade-ceiling scan

- Packet `grade` fields: 4600a/4601a/4602a/4603a `F3`, 4604a/4605a `null` — none above F3. (4600a's own field is F3 while the grader awards B/F2/I1; the grade of record is the grader's, consistent with corr 111/116 handling — observation O2, not a defect.)
- No claim above C/F3/I1 anywhere in ADJUDICATION, RECORD_FIXES, the packets, the verifier reports or the EXPs, except FP-PS-5 B/F2/I1 (ADJ R1, RUN46_REPORT §1). ADJ R5's "graded B/I1 as logic" refers to the *imported* Ambrosetti–Rabinowitz hand argument, not a claim grade; the lane grade stays C (observation O4).
- No barrier/$\Phi$/rate/$\varepsilon$-law statement: every $\Phi$ mention in the close records is a denial, a correction, or a NOT-adopted proposal (PS-R46-9's $\Phi_{sym}=1.570$ value claim and corr-97 rewording explicitly NOT adopted, ADJ §P2.3).
- No cross-box extensive-$F$ comparison: ADJ R5 bars it explicitly ("The per-box numbers … carry no meaning as a ladder here"); the FP eigenvalue box-independence checks (1.2% from $n=8$ to $n=10$) compare Hessian eigenvalues, not extensive $F$. `Phi_box_upper` is quoted only as a per-box bound, never compared across boxes (corr 124).
- DC1b BOUND carries the CPU-overrun disclosure wherever it is stated (ADJ R5 allowed wording, ADJ R6, RUN46_REPORT §1/§4/§7).
- G-D3 label choice is flagged as a marked, swappable assumption (ADJ label ruling, CONTEXT46 (b), STEERING 03:20Z, RUN46_REPORT §7.1).

## 5. Rulings on FP corrections 141–146 and 161–164

Numbers 147–160 verified free: no use of 147–160 anywhere in the run tree outside the "free" statements themselves (RECORD_FIXES "Numbers 147–160 are free", RUN46_REPORT §5). All ten proposals are **ACCEPT**; none changes a band, grade or the recount. My own verification is noted per item; where I did not re-derive a single-tool quick-check number, it is carried as measured at the stated grade.

| # | Ruling | Basis |
|---|---|---|
| 141 | **ACCEPT** | Own arithmetic: $1/\lvert\lambda\rvert = 1/1.20991\times10^{-4} = 8265$; $60/8265 = 1/138$; growth $e^{60\times1.21\times10^{-4}} = 1.0073$. The GAD horizon had no power to leave the base. |
| 142 | **ACCEPT** (descriptive, C/I1) | Span fractions 0.998/0.955 carried as reviewer-measured (single tool, Q1). My own translation-overlap check (§3, $-4.75\times10^{-11}$) corroborates the orthogonality half. |
| 143 | **ACCEPT** | Own arithmetic: $1.20991\times10^{-4}/4.41\times10^{-5} = 2.74$. A discretisation origin is not excluded until a resolution check exists. |
| 144 | **ACCEPT** | The only seed constructor in the record (`seed_from_profile`, ga10core.py) fixes the carrier at its maximum 24 at the centre; no $\pi/2$-shifted seed path exists in the search code. Only phase 24 was searched. |
| 145 | **ACCEPT** | Own reduced-form solve (script `checks/vrec46_corr.py`, log `logs/corr_vrec46.log`): $S_{D_4}=64/141$, $S_{fcc}=16/45$, $\kappa=2$ verified from $(n,T,Q)$; solving $h(\eta;S_{D_4})=2h(\eta;S_{fcc})$ gives $\eta_{lo}$ matching the recorded value to $7.3\times10^{-27}$; $\eta_{up}^2=1/(3-2S_{D_4})=141/295$. |
| 146 | **ACCEPT** (wording guard, outside-tree use) | Box quantum $2\pi/5\pi = 0.4$; ADJ R4's wording is already correct ("TA branch at $\mathbf q=0.4e_i$"). |
| 161 | **ACCEPT** | Own enumeration (`checks/vrec46_corr.py`): shell 50 has 744 vectors with triad-degree histogram $\{24{:}720,\ 56{:}24\}$; shell 72 has 312 vectors, $\{20{:}288,\ 32{:}24\}$; the 56-degree vectors are exactly the axis-star type $(\pm5,\pm5,0,0)$. The "dynamically over-represented" wording claims more than the data shows. |
| 162 | **ACCEPT** (wording guard) | The unqualified phrase is in the review brief ("t01 local min at P2"), not in ADJ R4 or RUN46_REPORT wording, which are already scoped. Guard applies to the run report, the FP review and the run-47 agenda. |
| 163 | **ACCEPT** (record note) | Own arithmetic: $(75.79954830547686-75.79146580116428)/75.79146580116428 = 1.066\times10^{-4} \approx 1.07\times10^{-4}$. Identity of the two objects (same critical point at 6 vs 8 ppp) is carried from the record. |
| 164 | **ACCEPT** (record note, R7 "What it does NOT show") | K6 squared overlap 0.62 vs random control $2\times10^{-5}$ carried as killer-measured (C/I1, not re-derived by me); triangulated by reviewer Q1 and pattern-seeker P1, which reach the same identification by independent routes. |

**New correction 147 (v-rec46 finding, ACCEPT):** packet 4603a fails `check_record.py` de92cc60 under both Pythons (CR2 exit-code provenance vs a multi-stage chain log; §1). Log in RECORD_FIXES_run46.md and route to the checker maintainer (same owner as correction 112). No lane re-run needed.

## 6. FP close review and PS dispositions

- FP close review exists: `coord/FP_REVIEW.md` (20:29–20:36Z), `coord/FP_KILLER.md` (20:29–20:37Z), `coord/FP_PATTERNS.md` (20:29–20:45Z), all on boot `2a964142-b676-48b3-b988-0600dd57c369`, start and end unchanged — no restart during the review. Three separate hands; all I1; measured items cap C/I1, readings D/I1.
- RUN46_REPORT §5 summarises the review: the convergent oeee ×4 pinning-mode finding, the reviewer's further items, the killer's landing attacks, the pattern-seeker's FP46-P1–P7, the freeze-ready run-47 lanes, and the proposed corrections 141–146 / 161–164.
- All 15 PS propositions have final dispositions in ADJ §P2.3 (counted from the table): 4 CONFIRMED (1, 10, 11, 13), 1 KILLED (3), 6 PARTIAL (2, 4, 5, 9, 12, 15), 4 UNTESTED and carried/parked for run 47 with live kill conditions (6, 7, 8, 14). PROPOSITIONS.md sha `4ce201a2…6e2` re-verified against FREEZE.md.

## Required fixes

- **R1 — Correction 147: packet 4603a fails the current checker (CR2).** Log correction 147 in `coord/RECORD_FIXES_run46.md` (ACCEPT, as ruled in §5) and route it to the `check_record.py` maintainer: CR2's generic `rc=N` fallback must learn that `stage <name> rc=N` lines in a multi-stage chain log are per-stage stamps, not the target row's own exit (or, equivalently, the packet needs a stage-aware target record, original kept, re-run under both Pythons plus a tamper test). Until the checker or the packet changes, 4603a does not pass the current checker. No verdict or grade depends on this: VC's independent re-derivation of STABLE stands. This is the sole condition on GO.

## Observations (no action required for close)

- **O1.** Translation-overlap conventions differ between hands: VA reports overlap 0.013 for the e2 negative mode with $\partial_1Q$ (VA_REPORT §7), while the FP reviewer and my own spectral-derivative check give $\sim5\times10^{-11}$. Both are $\ll1$ (against 0.99992 for the true translation mode at $+2.56\times10^{-5}$), so "distinct from translation" stands under either convention; the record would benefit from one stated definition.
- **O2.** Packet 4600a's own `grade` field is F3 while the grader awards B/F2/I1 — the packet field is conservative and the grade of record is the grader's (corr 111/116 handling). Not a defect.
- **O3.** Disk: `w-a` seed+work 1.73 GB vs the parent-approved 0.6–1.2 GB, already flagged to the parent in RUN46_REPORT §6–§7.3 under delete-nothing; prune is the parent's call, not v-rec46's.
- **O4.** ADJ R5's "graded B/I1 as logic" for the imported mountain-pass inequality is a grade of imported logic, not a claim grade; the lane grade stays C. No ceiling breach.

## Files written (v-rec46 only)

- `VREC46_REPORT.md` (this file), `VREC46_BARS.md`
- `logs/check_record_vrec46.log` (check 1 + tamper), `logs/recount_vrec46.log`, `logs/recount46_vrec_*.log` (check 2), `logs/hinge_vrec46.log` (check 3), `logs/corr_vrec46.log` (check 5)
- `checks/vrec46_hinge.py`, `checks/vrec46_corr.py` (own code)
- `tamper/` left empty (tamper copy deleted after logging, as the brief requires)
