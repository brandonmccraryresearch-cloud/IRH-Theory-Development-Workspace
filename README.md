# IRH Theory-Development Workspace

Research workspace of Brandon D. McCrary (ORCID [0009-0008-2804-7165](https://orcid.org/0009-0008-2804-7165)) on **Intrinsic Resonance Holography (IRH)**. IRH proposes that a simple wave field, whose interference organises itself into a four-dimensional crystal pattern, could underlie spacetime and particle physics. This repository holds the current paper, the verification record behind it, and the list of open problems.

**In one sentence:** the mathematical core is checked, with stated scope. A $D_4$ pattern is selected by the model's own dynamics, and some algebraic structure is ruled out. But **no open gap has been closed**, and the step from that pattern to real-world physics is **not established**.

## Start here: the current paper

**[`paper/IRH_v95_draft.pdf`](paper/IRH_v95_draft.pdf)** is version 95, revision of December 17, 2026, 79 pages. Its LaTeX source, figures, fonts and recomputation scripts are in the same folder, [`paper/`](paper/). To rebuild it:

```bash
cd paper
bash build.sh        # three LuaLaTeX passes, then error/undefined/overfull counts and page count
```

The changes are listed in [`paper/CHANGES_2026-12-17.md`](paper/CHANGES_2026-12-17.md) and [`paper/CHANGELOG.md`](paper/CHANGELOG.md). The validation of this revision is in [`paper/validation/`](paper/validation/).

Version 93.1 is the last edition deposited on Zenodo: [doi:10.5281/zenodo.22821689](https://doi.org/10.5281/zenodo.22821689). Older editions are kept under [`archive/`](archive/).

*Path note:* the paper's text was frozen before this reorganisation. Where it says `programme/v94/` or `programme/v95/validation/`, those folders are now at `archive/papers/v94/` and `paper/validation/`.

## Words used below

- **$D_4$:** a highly symmetric arrangement of points in four dimensions. Its 24 nearest neighbours form the 24-cell, a four-dimensional solid. In IRH it is the crystal pattern the field settles into.
- **Phase-field crystal (PFC):** a standard class of equations in materials science. In these models a smooth field develops a periodic, crystal-like pattern. IRH's field equation belongs to this class. So a central question is whether IRH has anything a generic PFC model does not.
- **$\psi$, $\Theta$:** $\psi$ is the field. Its average value, $\bar\psi$, sets which pattern forms. $\Theta$ is the strength of the random noise, a temperature-like "bath" parameter.
- **$S=\tau^2/q_4=64/141$:** a ratio computed from the geometry of the $D_4$ shells. It measures how strongly $D_4$ is preferred over its nearest rival. It is **not** Perelman's entropy, and IRH's $\tau$ is not Perelman's $\tau$.
- **$SO(8)$, $E_6$:** names of symmetry groups (Lie algebras) proposed as possible particle-physics symmetries. "Excluded" means proved impossible here. "Label" means the name attaches by a correspondence but carries no dynamics.
- **Gap:** an item in the programme's gap inventory, a step the theory needs and does not yet have. Each gap is counted as **open**, **closed**, **closed-scoped** (closed only under stated conditions), or **non-gap** (turned out not to be needed).
- **Run:** one frozen round of verification work. Its tests, pass/fail conditions and kill conditions are written down before anything is computed. The records are in `programme/`.
- **Grades:** every claim carries an evidence grade under Brandon McCrary's HLRE v5 method. A grade has two parts:
  - A **letter A–D** for how strong the evidence is. **A** is fully proved and checked. **B** is exact computation or a complete argument, agreeing across tools. **C** is a partial or single-route check. **D** is a hypothesis or reading not yet checked.
  - An **independence level I0–I4** for how separate the checker was from the builder. **I0** means unchecked. **I1** means the same line of work, for example the same AI model. Higher levels mean more independent checks, up to outside replication.
  - The paper also uses **F1/F2** for numerical results reproduced with a different program, and labels such as DERIVATION / PREDICTION / INPUT / OPEN for each statement's role.
- **Lean / kernel check:** Lean 4 is a proof assistant that checks every step of a proof. The geometric core has Lean modules in `verification/`.

## Where the project stands (December 2026)

| Question | Status |
|---|---|
| Gap count | **90 total: 45 open, 27 closed, 14 closed-scoped, 4 non-gaps.** No gap has closed in the recent runs. |
| Is $D_4$ selected? | **Yes, within the filed model.** $D_4$ is selected dynamically, with $S=64/141\approx0.454$, a shell-combinatorics result. |
| $SO(8)$ as gauge algebra | **Excluded.** |
| $E_6$ | **A label only.** The 24-cell's symmetry group corresponds to $E_6$, but the field's defect charges form an abelian group, so $E_6$ carries no dynamics. |
| Three generations of matter | **Not derived.** They are an input. |
| Noise strength $\Theta$ | **A free parameter.** The attempt to derive it was killed. |
| Is IRH more than a generic $D_4$ phase-field crystal? | **Open.** As filed, IRH sits inside the generic $D_4$ PFC envelope. The question was formally **parked** in December 2026. Parked means set aside for now, **not conceded**. |
| Gap G-D3 | **Open.** |
| A "theory of everything" | **Not established.** Only 27 of the 90 cells have been tested, and wording that covers the whole theory is not licensed. |

The full run records in this repository go up to run 51, plus one run-52 code fix. Later runs are not yet merged here. Runs carried out by research collaborators from December 19 onward are pending a separate audit and are not counted above as results.

## What is where

| Path | What it is |
|---|---|
| [`paper/`](paper/) | **Current paper** (v95, 2026-12-17): LaTeX source, compiled PDF, figures, fonts, validation |
| [`OPEN_PROBLEMS.md`](OPEN_PROBLEMS.md), [`problems/`](problems/) | The open-problem register from v93.1 Part IX, with one research brief per section |
| [`established/CORE.md`](established/CORE.md) | The verified geometric core that new work may build on |
| [`guardrails/`](guardrails/) | Claims the theory excludes or has retracted (`EXCLUDED.md`, not to be revived), and acknowledged inputs (`INPUTS.md`) |
| [`predictions/`](predictions/) | The falsifiable predictions, rewritten as pass/fail test targets |
| [`verification/`](verification/) | The independent verification package: Python checks, simulation code and the Lean 4 modules |
| [`programme/`](programme/) | The run-by-run verification record: gap inventory, audits, run agendas, reports, adjudications and first-principles reviews |
| [`torus-node-comparison/`](torus-node-comparison/) | An independent torus-node model compared with IRH claim by claim |
| [`archive/`](archive/) | Earlier paper editions, the v93.1 source rebuilds and the previous README. Kept for the record; see [`archive/README.md`](archive/README.md). |

Run data (`.npz`, `.csv`, large zips) is kept locally, not in this repository. The reports and scripts in `programme/` record what was run and how to reproduce it. Jacobian-conjecture material is in the separate `2D-Jacobian-Conjecture-Workspace` repository.

Nothing has been deleted from this repository's history. Superseded material lives under `archive/`.
