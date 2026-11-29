# Record-computed figures (2026-11-25)

Built from the adjudicated run records (run 12 G-A19; run 13 K-B1, G-D3b/EXP-1312, G-A10, EXP-1320) by figure scripts kept outside this repository with the author's working records; each figure was checked by a claim checker (67 checks, eight planted wrong variants rejected), an 8-pt printed-size floor at `\textwidth`, and a simulated colour-vision check. See `../VALIDATION.md` §8–9.

| file | sha256 |
|---|---|
| fig01_d4_24cell.pdf | 96efc33a060aa1bc73f9c0f05e62bb70a88f153cc62ebc2a2cf3a961211e1f7a |
| fig02_2T_hopf.pdf | c41a77502dd2ca85e090453f8c341e09b126839d9475a0f841e8c0caae0ac426 |
| fig03_d4_field_slices.pdf | 1f2e7384fd8d4e41488d77db09e828212b13df1fa5dbf667690e76286e61b018 |
| fig04_phase_band.pdf | 4ddc7295deca738416578c92d3f40f764063818f5c2a816b226aa007a7fb2dcd |
| fig05_phonons.pdf | f08819775b149f1d83cc2605540c05b91e98db563e557cd37ea25275aa38bbb7 |
| fig06_L3pi_shells.pdf | 74d34194ec1611ab712c15a0665bde7f320dcffb6d454b2f4a7bb7b76ce0d8f9 |
| fig07_nucleation_saddle.pdf | db7efb4a96e076e2fb3bd733c53cda17d762cec5ad160f2ba77de97c1211bbee |
| fig08_hessian_ladder.pdf | ecca9867b67284e64a7890bd91a839a5073df653ae506d9297741aac510ca7c1 |

`fig04.png` (v94 phase diagram) is no longer referenced; `fig01.png` and `fig10.png` were already unreferenced.

## 2026-11-29 — legacy v94 PNGs replaced (outside review, round 2)

`fig02.png`, `fig07.png`, `fig09.png` had no generating script in the workspace, and their baked-in text contradicted the v95 prose. They are replaced by vector PDFs from `figs/src/make_figs_2026-11-29.py` (sha256 `6736b472…e2d5`; seeded, every plotted number recomputed and asserted). The old PNGs are kept but no longer referenced.

| file | replaces | sha256 |
|---|---|---|
| fig02_moment.pdf | fig02.png (legend lacked the factor 2: the 8-term sum is $2\sum_\mu\hat k_\mu^4\in[0.5,2]$) | de1b8190c294b59eba07366c280e1c884bf8e4fb993cb03e247bc6bfa89d9d9e |
| fig07_scaling.pdf | fig07.png (title "why a Swift–Hohenberg substrate is special in 4D") | 961ef4b3d473dca9e4976cdaacf2fb25843411d73bd1e13896d4521fc31330e7 |
| fig09_chain.pdf | fig09.png (internal $S^3$ drawn as part of the substrate; "§V.2"; "⇒ gauge algebra $E_6$"; broken so(8) glyph) | bf34338c4be5a3203a8f80428df8264c1e22dbb7c979da850ecb86ee40f15b52 |

Script checks (Python 3.11.16, numpy 2.4.6, matplotlib 3.11.2, exit 0): $D_4$ sum $=12$ at all 400 directions; hypercubic 8-term sum $=2\sum\hat k_\mu^4$ exactly; 400-sample range $[0.510,1.978]$, CV $0.3210$; $2\times10^6$-sample CV $0.31628$ vs $1/\sqrt{10}=0.31623$; $2T$ closed under the quaternion product (576 products), $Q_8$ normal, cosets $8+8+8$; $S=64/141$.
