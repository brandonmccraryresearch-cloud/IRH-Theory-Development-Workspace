# RUN44_REPORT.md — IRH run 44 (G-D3 symmetry-span certificate + eigenvalue enclosure)

Coordinator: run-44 coordinator (Dragon delegate), 2026-12-09. Baseline IRH main `e2b12dc`. UM-1 v3.1 / HLRE v5.1. Local-compute mode. Lanes ran in boot `f49c6e4b-a534-4f7b-b4e3-07b2a4af8577`, 20:39–21:11Z.

## Scope (correction 90)

The agenda asked about the $D_4$ end state t01 ($L=5\pi$). The block it quoted belongs to the **s13 non-$D_4$ competitor** at P2, $L=6\pi$, $N=48$. Run 44 certified s13. **No statement here is about t01.** t01 has no local eigenvector block and moves to run 45 (L45-2).

## Verdicts

| Claim | EXP | Verdict | Grade |
|---|---|---|---|
| E-4401a symmetry span of the near-null even block | 4401 | **MET** (R1) | C/F3/I1 |
| E-4402a KW enclosure + sign probe | 4402 | **KILL by frozen rule**, adjudicated a wiring-defect KILL, void as evidence about $H$. Part 1 K-MET; even probe NOTDONE (MemoryError) | — |
| E-4403a re-scoped probe (ncv 20) | 4403 | **KILL by frozen rule** (odd inherited from 4402), same ruling; even MET | — |
| E-4404a deflated sign probe | 4404 (frozen after the artefact was seen) | **MET** | C/F3/I1 |

Key numbers:
- $\sin\theta_{\max}=1.083\times10^{-5}$.
- $\theta_0=-7.547\times10^{-8}$, translation-attributed: out-of-span $2.5\times10^{-6}$, $\gamma_{\min}=-7.03\times10^{-8}$.
- An even eigenvalue lies in $[0.0203300271,0.0203300546]$ (Krylov–Weinstein, no gap premise). It is $\lambda_4$, the first non-symmetry value, only under the carried Krylov-completeness premise.
- Deflated even values: $-1.6552\times10^{-7}$, three with $|w|\le3.3\times10^{-12}$, then $0.044538$.
- Deflated odd minimum: $0.37521$ (degenerate pair).

**Allowed wording (C/F3/I1):** given in `adj/RUN44_ADJUDICATION.md` §"Combined". In short: modulo the continuum translation orbit, the computed spectrum shows no negative direction at s13. The lattice state itself has one $-7.5\times10^{-8}$ discretisation-broken translation direction, so it is **not** called a strict local minimum of the lattice functional. Krylov completeness is a carried premise. No gap closes.

## Mechanism finding

By the frozen rule the $-7.55\times10^{-8}$ value is translation-attributed (C/F3/I1). This is the first time the record has dispositioned it. Reading it as grid pinning (Peierls–Nabarro-type) is **grade D**, consistent with the data but untested. Grad rms is $5.8\times10^{-9}$, and non-stationarity contributes about $3.5\times10^{-8}\|g\|$ to $Hg$, up to about 62% of $|\gamma_{\min}|$, so it is not excluded as a contributor.

## Controls, checkers, packets

- **Checker:** `chk44.py`, own complex-fftn operator and own partition code. It agrees with the lane at the frozen bars under conda 3.11.16/NumPy 2.4.6 and system 3.12.3/NumPy 1.26.4. The negative control flips E-4401a to KILL under both. The first checker driver logged a false rc (correction 95); it was re-run as v2 with correctly captured rc 0 on all four runs and identical comparison values, and the packets cite v2.
- **Partitions:** `decide44.py` and `decide44c.py` were re-applied under system Python with identical verdicts. The `decide44c` negative control gives KILL.
- **Wiring demonstration:** `wire44.py`.
- **Packets:** `check_record.py` rc 0 on all four packets under both Pythons. Manifest tamper gives rc 1 on all four (`coord/packets44_all.log`).

## Pattern-seeker

PROPOSITIONS.md was filed at 20:37:55Z, before the first lane started at 20:39:18Z. All ten are dispositioned (adjudication §R6):
- **CONFIRMED:** 5, 6, 7.
- **KILLED:** 4; 2 (rank-one part); 3 (ρ magnitude, rest confirmed); 8 (value, structure confirmed).
- **REGISTERED:** 1 (partly tested).
- **PARKED:** 9 (to run 45).
- **ADOPTED:** 10 (run-45 design rule).

## Recount

90 total / 45 open / 27 closed / 14 closed-scoped / 4 non-gap. Unchanged for the thirty-first straight run (`coord/recount44.log`, frozen `recount.py` sha `17ff88cd…d6d7`, body identical to `recount43.log`). G-D3 OPEN.

## Corrections and lessons

- **Corrections 90–94** (`coord/RECORD_FIXES_run44.md`):
  - 90: agenda conflation;
  - 91: price omitted eigenvector extraction;
  - 92: restart between pricing and freeze;
  - 93: probe operator null space;
  - 94: correction-88 checker tightening still pending;
  - 95: `run_chk44.sh` logged a false rc (v-rec44 R4).
- **Lessons:** R40-F-1095–1099 and R40-S-606–607 (agy-config `LESSONS.md`). Next: R40-F-1100 / R40-S-608.

## Disk

All run-44 outputs are JSON/logs/packets, under about 1 MB of new data excluding packet copies. Run-43 quarantine untouched. One new quarantine dir was not needed: no step was interrupted.

## Needs Brandon

- Physical noise $\Theta$/$\tilde D$, for G-D3 (i). In the new framing he reads it off a $\Theta_c(\eta)$ curve.
- Deleting the run-43 quarantine (about 1.1 GB).
- The standing loosening list.
- Manuscript wording for the band as the $\eta$ wedge.

## Independent verification

v-rec44 (`v-rec44/VREC44_REPORT.md`) returned **CONDITIONAL GO**. It used its own from-scratch operator, which reproduces every number to $\le2\times10^{-10}$. Its other checks:
- the wiring defect, reproduced independently ($5.4\times10^{-15}$);
- the KW logic and $e_{\rm fl}$ (an overestimate by about 6000× of the measured route difference);
- an independent odd-sector Rayleigh–Ritz bound on run 22's stored block (upper bound 0.38935, consistent);
- every partition re-implemented under both Pythons;
- check_record rc 0 on 4/4 packets under both Pythons, with its own tamper rc 1;
- the recount;
- pre-registration timing, boots, scope and grades.

The required fixes R1–R6 were all applied before the commit, and no verdict, grade or number changed:
- R1: KW wording, "an even eigenvalue", "first" only under the completeness premise.
- R2: mechanism reading graded D, and the PS-R44-2 wording.
- R3: the void ruling made machine-readable in the E-4402a/E-4403a packets. The packets were rebuilt, check_record rc 0 under both Pythons, tamper rc 1 on 4/4.
- R4: false-rc checker driver, logged as correction 95 and lesson R40-F-1099. The checkers were re-run with real rc 0.
- R5: correction 92 amended for the boot-overlap timestamps.
- R6: EXP-4404's odd MET is a replication of a known sign, not a blind test, and the wire44 timing is disclosed.

The non-blocking notes go to run 45 with correction 94.

## Close

Run 44 closed on 2026-12-09 at about 21:30Z, in boot f49c6e4b.
- **Verdicts:** E-4401a MET (C/F3/I1); E-4404a MET (C/F3/I1); E-4402a and E-4403a KILL by frozen rule, void as evidence about $H$ (wiring defect, correction 93).
- **G-D3:** stays OPEN. The t01 question is unanswered.
- **Recount:** 90/45/27/14/4, unchanged.
- **Record:** the files are committed to IRH main on branch `run44/record-end` (`--no-ff`) after v-rec44's CONDITIONAL GO with R1–R6 applied.
- **Next:** the run-45 agenda is `research/innovation-sprint-2026-12-02/RUN45_AGENDA_REFRAMED.md`. Its lead is L45-1, the barrier-scaling test at fixed $\eta$, with L45-2, the t01 local-minimum test, beside it.
