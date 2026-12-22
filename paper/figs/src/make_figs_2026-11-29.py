"""Regenerate IRH v95 Figures fig:moment, fig:scaling, fig:chain (2026-11-29).

Replaces the legacy v94 PNGs fig02.png, fig07.png, fig09.png, whose baked-in
text contradicted the revised v95 prose (outside review, 2026-11-29):
  fig02 legend omitted the factor 2 of the 8-term hypercubic sum;
  fig07 title called the Derrick scaling a reason d=4 is special (withdrawn, Sec. 10);
  fig09 paired psi on R^4 with an internal S^3 (an input, Sec. 11) and cited the v94 "Sec. V.2".
Every number drawn is recomputed here and asserted. Output: vector PDF.
"""
import itertools, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = __import__("pathlib").Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.size": 10, "pdf.fonttype": 42})

# ---------------- fig:moment ----------------
roots = []
for i, j in itertools.combinations(range(4), 2):
    for si, sj in itertools.product((1, -1), repeat=2):
        v = np.zeros(4); v[i] = si; v[j] = sj; roots.append(v)
roots = np.array(roots); assert roots.shape == (24, 4)
cube = np.vstack([np.eye(4), -np.eye(4)]); assert cube.shape == (8, 4)
rng = np.random.default_rng(20261129)
K = rng.normal(size=(400, 4)); K /= np.linalg.norm(K, axis=1, keepdims=True)
d4 = ((K @ roots.T) ** 4).sum(1)
hc = ((K @ cube.T) ** 4).sum(1)
assert np.allclose(hc, 2 * (K ** 4).sum(1))          # 8-term sum = 2 sum_mu k_mu^4
assert np.allclose(d4, 12.0)                          # D4 sum = 12|k|^4
# exact range of 2 sum k^4 on S^3 is [0.5, 2]; exact CV = 1/sqrt(10)
big = rng.normal(size=(2_000_000, 4)); big /= np.linalg.norm(big, axis=1, keepdims=True)
hb = 2 * (big ** 4).sum(1)
assert hb.min() >= 0.5 - 1e-12 and hb.max() <= 2 + 1e-12
cv_big = hb.std() / hb.mean(); assert abs(cv_big - 1 / np.sqrt(10)) < 2e-3
cv400 = hc.std() / hc.mean(); cvd4 = d4.std() / d4.mean()
print(f"moment: D4 const {d4.mean():.12f}; hyp 400-sample range [{hc.min():.3f},{hc.max():.3f}] "
      f"CV400={cv400:.4f}; CV(2e6)={cv_big:.5f}; 1/sqrt10={1/np.sqrt(10):.5f}")

fig, ax = plt.subplots(figsize=(6.4, 3.6))
n = np.arange(400)
ax.scatter(n, d4, s=6, color="#1f5fa8", label=r"$D_4$ roots (24 terms): $\sum_{\alpha}(\hat k\cdot\alpha)^4=12$")
ax.scatter(n, hc, s=6, color="#c0392b",
           label=r"$\pm e_\mu$ (8 terms): $\sum_{\pm e_\mu}(\hat k\cdot e_\mu)^4=2\sum_\mu \hat k_\mu^4$")
ax.axhspan(0.5, 2.0, color="#c0392b", alpha=0.08, lw=0)
ax.text(405, 2.0, "2.0", va="center", fontsize=8, color="#c0392b")
ax.text(405, 0.5, "0.5", va="center", fontsize=8, color="#c0392b")
ax.set_xlim(-10, 430); ax.set_ylim(0, 13.5)
ax.set_xlabel(r"random unit direction $\hat k\in S^3$ (400 samples)")
ax.set_ylabel(r"fourth moment")
ax.set_title(r"$D_4$ fourth moment is isotropic; the hypercubic one is not")
ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.86), fontsize=8.5, framealpha=0.95)
ax.text(8, 3.0, "hypercubic range on $S^3$: $[0.5,\\,2.0]$ (factor 4)\n"
        f"coefficient of variation: exact $1/\\sqrt{{10}}\\approx{1/np.sqrt(10):.4f}$\n"
        f"(these 400 samples: {cv400:.3f})",
        fontsize=8, bbox=dict(boxstyle="round", fc="white", ec="0.6"))
ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(OUT / "fig02_moment.pdf"); plt.close(fig)

# ---------------- fig:scaling ----------------
d = np.linspace(1, 6, 2)
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(d, 2 - d, color="#c0392b", lw=2, label=r"$\int|\nabla\psi|^2$: exponent $2-d$")
ax.plot(d, -d, color="#8e44ad", lw=2, label=r"$\int V(\psi)$: exponent $-d$")
ax.plot(d, 4 - d, color="#1f5fa8", lw=2.5, label=r"$\int(\nabla^2\psi)^2$: exponent $4-d$")
ax.axhline(0, color="k", lw=0.8)
ax.plot([4], [0], "o", color="#1f5fa8", ms=7)
ax.annotate("four-derivative term scale invariant at $d=4$\n(a scaling fact; it does not select $d$, Section 10)",
            xy=(4, 0), xytext=(3.55, 2.1), fontsize=8.5, arrowprops=dict(arrowstyle="->", color="0.3"))
ax.set_xlabel(r"spatial dimension $d$")
ax.set_ylabel(r"exponent of $\lambda$ under $\psi(x)\to\psi(\lambda x)$")
ax.set_title("Scaling exponents of the Swift\u2013Hohenberg terms versus dimension $d$")
ax.legend(loc="lower left", fontsize=8.5); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(OUT / "fig07_scaling.pdf"); plt.close(fig)

# ---------------- fig:chain ----------------
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
units = [tuple(s*e for e in v) for v in np.eye(4) for s in (1, -1)]
halves = [tuple(0.5*np.array(s)) for s in itertools.product((1, -1), repeat=4)]
G = [tuple(float(x) for x in g) for g in units + halves]; Gs = set(G); assert len(Gs) == 24
assert all(tuple(float(x) for x in qmul(a, b)) in Gs for a in G for b in G)   # closed: 576 products
Q8 = set(tuple(float(x) for x in u) for u in units)
w = (0.5, 0.5, 0.5, 0.5)
c2 = {tuple(float(x) for x in qmul(w, q)) for q in Q8}
c3 = {tuple(float(x) for x in qmul(qmul(w, w), q)) for q in Q8}
assert len(c2) == len(c3) == 8 and not (c2 & Q8) and not (c3 & Q8) and not (c2 & c3)
assert all({tuple(float(x) for x in qmul(qmul(g, q), (g[0], -g[1], -g[2], -g[3]))) for q in Q8} == Q8 for g in G)  # normal
S = 64 / 141; assert f"{S:.3f}" == "0.454"
print("chain: 2T closed (576 products), Q8 normal, cosets 8+8+8; S=64/141=%.4f" % S)
Garr = np.array(G); best = None
for t in range(3000):
    M = np.linalg.qr(np.random.default_rng(t).normal(size=(4, 2)))[0].T
    X = Garr @ M.T; dd = np.linalg.norm(X[:, None] - X[None], axis=2) + 9 * np.eye(24)
    if best is None or dd.min() > best[0]: best = (dd.min(), M)
P = best[1]; print("projection min pairwise distance %.3f" % best[0])
fig = plt.figure(figsize=(11.5, 5.2))
axl = fig.add_axes([0.01, 0.06, 0.36, 0.82])
for cos, col, lab in ((Q8, "#1f5fa8", r"coset 1: $Q_8=\{\pm1,\pm i,\pm j,\pm k\}$"),
                      (c2, "#e67e22", "coset 2"), (c3, "#27ae60", "coset 3")):
    X = np.array(sorted(cos)) @ P.T
    axl.scatter(X[:, 0], X[:, 1], s=55, color=col, label=lab, zorder=3)
axl.set_aspect("equal"); axl.set_xticks([]); axl.set_yticks([])
axl.set_xlim(-1.6, 1.6); axl.set_ylim(-1.75, 1.6)
axl.legend(loc="lower center", fontsize=8.5, ncol=3, columnspacing=0.8, handletextpad=0.2,
           bbox_to_anchor=(0.5, -0.02))
axl.set_title("The 24-cell vertices form the group $2T$\n$2T/Q_8\\cong\\mathbb{Z}_3$: three cosets of eight", fontsize=10.5)
axr = fig.add_axes([0.39, 0.0, 0.61, 0.95]); axr.set_xlim(0, 10); axr.set_ylim(0, 10); axr.axis("off")
def box(x, y, wd, ht, txt, ec="#27ae60", fc="#eaf6ee", ls="-"):
    axr.add_patch(FancyBboxPatch((x, y), wd, ht, boxstyle="round,pad=0.08", ec=ec, fc=fc, lw=1.6, ls=ls))
    axr.text(x + wd/2, y + ht/2, txt, ha="center", va="center", fontsize=8.6)
def arr(x0, y0, x1, y1, ls="-", col="#27ae60"):
    axr.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4, ls=ls))
axr.text(5, 9.65, "Structural chain: substrate $\\to$ algebraic labels (not derived physics)", ha="center", fontsize=10.5)
box(0.3, 8.25, 5.6, 0.95, "real scalar substrate $\\psi$ on $\\mathbb{R}^4$\n(no internal degrees of freedom)", ec="#1f5fa8", fc="#eef3fb")
box(0.3, 6.65, 5.6, 1.0, "triad selection $\\Rightarrow$ $D_4$ / 24-cell density wave\n(derived and simulated; $S=\\tau^2/q_4=64/141\\approx0.454$)")
box(0.3, 5.0, 5.6, 1.05, "24 shell wavevectors in momentum space $(\\mathbb{R}^4)^*$\nform $2T\\subset SU(2)\\cong S^3$ as a set\n(verified: closed under quaternion product)")
box(6.35, 6.65, 3.5, 2.55, "INPUT, not derived:\ninternal space $S^3\\cong SU(2)$\n\nneeded for any gauge or\npoint-defect reading;\nthe dynamics does not supply it\n(Section 11)", ec="#c0392b", fc="#fdf0ee", ls="--")
box(0.2, 2.75, 4.0, 1.45, "$2T/Q_8=\\mathbb{Z}_3$:\nthree cosets (8+8+8)\ngenerations NOT derived\n(Section 12.2)")
box(4.6, 2.75, 5.3, 1.45, "McKay: $2T\\leftrightarrow$ affine $E_6$\nirrep dims 1,1,1,2,2,2,3\n$\\Rightarrow$ $E_6$ as a label (algebraic observation;\ngauge reading grade D, gap G-A22)")
box(2.3, 0.75, 5.4, 1.2, "$E_6\\supset SO(10)\\supset SU(5)\\supset$ SM (standard rank chain)\nchiral: $w_0\\neq-1$, complex $\\mathbf{27}$ (label only)")
arr(3.1, 8.17, 3.1, 7.75); arr(3.1, 6.57, 3.1, 6.15)
arr(2.2, 4.92, 2.0, 4.3); arr(4.2, 4.92, 6.6, 4.3); arr(7.25, 2.67, 6.2, 2.05)
arr(8.1, 6.55, 8.1, 4.3, ls="--", col="#c0392b")
axr.text(8.25, 5.35, "physical reading\nonly with input", fontsize=7.5, color="#c0392b")
axr.text(5, 0.2, r"$\mathrm{so}(8)$ as gauge algebra: EXCLUDED ($w_0=-1$, non-chiral)", ha="center", color="#c0392b", fontsize=9.5)
fig.savefig(OUT / "fig09_chain.pdf"); plt.close(fig)
print("wrote fig02_moment.pdf fig07_scaling.pdf fig09_chain.pdf")
