# RECORD_FIXES_run44.md — record corrections 90–94 (IRH run 44)

## 90: run-44 agenda conflated s13 at $L=6\pi$ with t01 at $L=5\pi$

`RUN44_AGENDA_REFRAMED.md` names "the $D_4$ end state t01 at P2 ($L=5\pi$, $N=48$)" but quotes the run-43 fresh block ($-7.55\times10^{-8}$, …, $\lambda_4=0.0203300408$). That block is from `run43/w-gd3/d43b/hess_tgt43b_c10`. It is computed on `run34/w-gd3/d34c/full/P2_N48_m6_s13.npy`, which is the s13 nonD4 competitor at $L=6\pi$ (m6), 42 occupied modes on $|n|^2=72$. t01 (`run15/w-gd3d/vm/fields/P2_N48_m5_t01.npy.xz`) has no stored eigenvector block locally. Its run-16 spectra were eigenvector-free (`hess16.py`, `return_eigenvectors=False`), and the run-15 k=32 vector attempt died on a MemoryError. Run 44 therefore certified s13, stated in every EXP before launch. The t01 question moves to run 45.

## 91: EXP-4402 even-probe price omitted ARPACK eigenvector extraction

The pricing chunk (`price44_arpack.py`) called `eigsh(..., return_eigenvectors=False)` with maxiter 2 and measured 1.64 GB. The production call at ncv 40 with vectors needs the Lanczos basis ($40\cdot n\cdot8$ B $\approx1.7$ GB) plus the $n\times k$ extraction product. It failed under `ulimit -v 4194304` with `_ArrayMemoryError` (243 MiB request). The outcome was rc 1, NOTDONE, with no value seen. The re-scoped EXP-4403 (ncv 20) was frozen before any value was seen.

## 92: runtime restart between pricing and freeze

Pricing ran in boot `cde44835-be32-4aa6-b3cc-c0906697bf7f` (20:25–20:27Z). The freeze (20:32:59Z) and every lane ran in boot `f49c6e4b-a534-4f7b-b4e3-07b2a4af8577`. No lane step crossed a boot: each JSON's start and end boot ids match. The pricing figures come from the earlier boot on the same hardware class. They were not re-measured, so they are a stated assumption. **Amended (v-rec44 R5):** two uptime records put the start of boot f49c6e4b at 20:25:09.7Z, which overlaps the pricing logs stamped with boot cde44835 (20:25:23–20:27:29Z). The cause (clock skew between cells, or overlapping cells) is unknown. No verdict depends on it: pricing only set caps.

## 93: EXP-4402/4403 probe operator had an artificial null space

$B_Py=P(M^{1/2}HM^{1/2}Py)+10^3\bar y$ annihilates the complementary parity sector. `wire44.py` gives $\|B_Py_c\|/\|y_c\|=2.3\times10^{-14}$ (odd probe) and $1.7\times10^{-16}$ (even probe). The odd sector's four returned values ($|w|\le1.1\times10^{-15}$) are wiring eigenvalues, and the frozen rules turned them into KILL for E-4402a and E-4403a. Both verdicts are recorded as frozen and ruled void as evidence about $H$. EXP-4404 (deflated operator, plus a complement-lift and complement-fraction guard) was frozen after these were seen and before the genuine odd spectrum was computed. Disclosed in R4. **Amended (v-rec44 R6):** run 22's positive odd minimum and PS-R44-8's prediction were on record at freeze, so E-4404a's odd result replicates a known sign and is not a blind test. `wire44` ran 9–24 s after the freeze, so the defect was asserted at freeze and demonstrated afterwards. **Amended (v-rec44 R3):** the E-4402a/E-4403a packets now carry a machine-readable decisionTrace entry and an `adjudication` field recording the void ruling.

## 94: correction-88 tightening of `check_record.py` still not applied

v-rec43 O5 queued a tightening: a control or checker row with nonzero exitCode should fail unless NOTDONE is declared. It is not applied in run 44. Every run-44 row is exitCode 0. The one rc 1 run (EXP-4402 even) is not a row. Its log is archived as an output of the E-4402a target row, with its failure stated in the row note. Carried to run 45.

## 95: `run_chk44.sh` logged a false exit code (v-rec44 R4)

The driver wrote `rc=$?` after two command substitutions (`$(date …)`, `$(cat …boot_id)`), so every logged rc was the substitutions' status, always 0. `coord/chk44.log` rc lines are therefore not evidence. Fix: `run_chk44_v2.sh` captures `rc=$?` into a variable on the line immediately after the command. It was re-run at 21:26–21:27Z in boot f49c6e4b with rc 0 on all four runs and comparison values identical to v1 (`coord/chk44v2.log`). The packets were rebuilt from the v2 outputs (check_record rc 0 under both Pythons, tamper rc 1 on all four). The lane chain scripts capture rc correctly.
