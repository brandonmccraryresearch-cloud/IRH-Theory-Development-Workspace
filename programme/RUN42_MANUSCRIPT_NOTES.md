# Run 42: manuscript notes (G-D3)

No manuscript text changes. Notes for the next G-D3 write-up:

- **Two NOTDONE verdicts.** D-42 (stale block, $c_{pre}=0.8$) and D-42b (one-step split) are both NOTDONE and carry no grade.
- **What the stale residual floor is.** It is NOT pure constraint leakage: $F^2=(\lambda_4\|Y^Tx\|)^2+\|P_Yr\|^2$, with the leakage at 19% of $\|r\|^2$.
- **How $c_{pre}$ acts.** Lowering $c_{pre}$ from 1.0 to 0.8 leaves the leakage invariant and multiplies the excess by 1.781; the on-shell preconditioner amplification predicts 1.79. This is a mechanism hypothesis at grade D/I1.
- **Four-way table.** Provenance decides whether a floor exists; $c_{pre}$ sets its size on stale provenance only.
- **Eigenvalue unaffected.** $\lambda_4$ is unchanged to $5\times10^{-17}$.
- **Do not cite yet.** Do not cite the fresh-block METs as closing G-D3 until run 43's projected-preconditioner test ($P_YMP_Y$) resolves.
- **Open review item.** Record correction 72 (a post-result checker-bar change) awaits Brandon's review.
- **Recount.** 90/45/27/14/4, unchanged.
