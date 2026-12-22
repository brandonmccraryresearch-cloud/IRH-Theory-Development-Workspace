# Archive: superseded editions and documents

These files were moved here on 2026-12-22, when the repository was reorganised so that the current paper sits at the top level in [`../paper/`](../paper/). Everything was moved with `git mv`. Nothing was deleted, and each file's full history is still in git; use `git log --follow <path>` to follow it.

**Do not cite anything here as current.** For the current paper and project status, start at the [repository README](../README.md).

## Earlier editions of the IRH paper

| Item (path under `archive/`) | What it was | Replaced by |
|---|---|---|
| `papers/v94/` | Version 94 (2026-11-14): LaTeX source, PDF, figures, the v93.1→v94 diff, and the TeX map. The v95 paper cites it as `programme/v94/`, its path before 2026-12-22. | v95 revision of 2026-12-17, in `paper/` |
| `papers/v94-external/` | A clean external-submission build of v94 (2026-11-15). Internal vocabulary was stripped from the body text; there was no scientific change. Its `build_external.py` expects the old path `programme/v94/`, so it will not rebuild from here without adjusting that path. | v95 (2026-12-17) |
| `papers/IRH_v94_root-copy.pdf` | Copy of the v94 PDF that sat at the repository root as `IRH_v94.pdf`. It is byte-identical to `papers/v94/IRH_v94.pdf`. | v95 (2026-12-17) |
| `papers/IRH_v93.1_source_rebuild_2.pdf` | A 33-page rebuild of the v93.1 paper (November 2026). It sat at the root; it was used for the Gemini Sweep 5/6 follow-ups. | v94, then v95. The deposited v93.1 is on Zenodo, doi:10.5281/zenodo.22821689 |
| `papers/v93.1-source-2026-11-05/` | LaTeX sources for v93.1, reconstructed from the PDF because the original `.tex` was not available, with build scripts and the "rebuild" / "rebuild-no-note" trees. Was `source-2026-11-05/`. | v94 and v95 LaTeX sources |
| `papers/v93.1-source-2026-11-05/IRH_v93_1_source_rebuilt.txt` | Plain-text extraction of the v93.1 rebuild. Was `programme/IRH_v93_1_source_rebuilt.txt`. | v95 |
| `papers/v93.1-rebuild-2026-11-04/` | Verification of the v93.1 rebuild: SymPy, a second tool and Singular checks, with logs. Was `rebuild-2026-11-04/`. | Validation under `paper/validation/` (v95) |

## Earlier documents

| Item | What it was | Replaced by |
|---|---|---|
| `docs/README_2026-11.md` | The repository README until 2026-12-22. It was written around v93.1 and the November 2026 programme. Some of its headline wording is now outdated: it describes $E_6$ as the gauge algebra via 2T/McKay, which was demoted to a label in run 50. Its record of the November audits and sweeps is still accurate as history. | The plain-language [README](../README.md) |

## Left in place on purpose

- `programme/` keeps the full run-by-run verification record: agendas, reports, adjudications, first-principles reviews and record fixes. It is the live record, not superseded material, so it was not moved.
- `verification/`, `established/`, `guardrails/`, `predictions/`, `problems/` and `torus-node-comparison/` are current and unchanged.
- `paper/build_lua.sh` contains a hard-coded path from the machine where the paper was built. Use `paper/build.sh`, which builds from its own folder.
