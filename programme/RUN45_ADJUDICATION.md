# Run 45 adjudication (coordinator, 2026-12-10 ~02:05Z, boot a1b0f2e4-c5df-46db-bf3e-5bebe9bc28fc)

Frozen rules applied as written. Builder reports: w-l2 (Builder-A), w-l1b/RESULTS_45b.md (Builder-B), w-dc4/REPORT_DC4.md (Builder-C), adj/ADOPTED_L1_L4.md (adopted DC lanes). Recount: coord/recount45.log, frozen recount.py sha 17ff88cd…d6d7, inventory sha e54d1127…, body identical to recount44 → **90 / 45 / 27 / 14 / 4, unchanged (32nd straight run). G-D3 OPEN.**

| Lane | EXP | Verdict (frozen rule) | Grade |
|---|---|---|---|
| L45-1 = DC1 ($4\varepsilon_r$ barrier) | EXP-DC1 f7d0386d | **NOTDONE** (intermediate band) — see R1: object not a single saddle | none |
| R45-DC1b ($9\varepsilon_r$) | EXP-4501b fecef657 | **NOTDONE** (G3 index guard and G4 monotonicity failed) | none |
| R45-DC5 ($\eta=-0.60$) | EXP-4505 ee58a1da | **KILL** of PS-DC-6 ($\hat R=0.157\pm0.025$ vs $0.51\pm0.15$) | C/F3/I1 |
| L45-2 (t01 local min) | EXP-4502 95e82166 | **MET** (row M) | C/F3/I1, Krylov completeness carried |
| R45-DC4 (same-realisation cross-$N$) | EXP-4504 11e1ff76 | **MET** (3/3 agree, s38 nonD4 on both grids) | C/F3/I1 |
| L45-4 = DC2 (lower edge $=1/\sqrt3$?) | EXP-DC2 2faa181f | **KILL** (thin margin $1.9\times10^{-4}$) | C/I1 |

## Rulings

**R1 (DC1 object index).** Builder-B's extra all-sector check of DC1's $4\varepsilon_r$ field at $n=10$ (`w-l1b/logs/x_t2_4x_n10.log`, rc 0) finds a translation-constrained negative eigenvalue $-0.012677$ in the $p1$ class (class multiplicity 4), besides $p0$'s. EXP-DC1's G3 checked $p0$ only, so DC1's guard passed as frozen; the frozen verdict stays NOTDONE (unchanged). But the object is not an index-1 critical droplet, so **$\Phi=1.570$ is not a barrier value and may not be used in any scaling statement.** Consequence: the claim "the barrier is NOT $\varepsilon_r$-free (DC1)" is **unsupported** — the $\varepsilon_r$-dependence of $\Phi$ at fixed $\eta$ is unestablished, neither confirmed nor refuted. The only certified-index-1 barriers are the op point (now certified in all sectors, $n=12$) and DC5. Correction 97. The parent must correct the MEMORY line and the applied v95 patch text if it states the $\varepsilon_r$-dependence as established (check; do not edit from here).

**R2 (DC1b).** NOTDONE. $\hat\Phi=1.177\pm0.019$ is descriptive only, on a multi-negative critical point; neither correction form is tested. Sharpest next problem: a constrained/mountain-pass (string or nudged-elastic-band) saddle search at $4\varepsilon_r$ and $9\varepsilon_r$ that certifies index 1 in all sectors (FP review lane).

**R3 (DC5).** All guards pass incl. all-sector index 1. Ratio computed with both barriers from the same short ladder ($X_{op}=126.75\pm3.83$, $n\le18$); the record's long-ladder op value is $119.06\pm0.03$ ($n\le32$). The short-ladder op extrapolation is biased high; the ratio uses a common method, and with $119.06$ the ratio is $19.909/119.06=0.167$, still KILL. $X_5=19.909\pm1.894$ carries a short-ladder bias of unknown sign; KILL survives any bias below ~25%. Correction 100 records the discrepancy. $\Phi(-0.60)\approx0.31$ ($19.909/64$; builder's 0.292 is in op-relative units).

**R4 (L45-2).** MET. Replication of run-16's sign (disclosed prior); the KW enclosure $[0.446989506424,0.446989506435]$ on saved vectors and the Galerkin quartet are new. First non-symmetry value is in the **odd** sector. Quartet sign unresolved within $\varepsilon_{LL}$ — consistent with translations. Allowed wording: modulo the continuum translation orbit, the computed spectrum of t01 at P2, $L=5\pi$, $N=48$ has no negative direction; Krylov completeness carried; says nothing about other $L,N$, seeds. G-D3's local-minimum item is answered for this state at C/F3/I1; G-D3 stays OPEN (seed source, barrier).

**R5 (DC4).** MET, for these three realisations at P2, $L=5\pi$. Not a population statement. Record fixes: run-17 "GRID drives selection for s38" → realisation effect (correction 98); GD3_RELABEL §6 $(32/48)^2$ factor holds $\sigma$, not $\tilde D$ (correction 99, file in dimensionless-conversion dir, parent's call to edit).

**R6 (DC2).** Adopted KILL as in ADOPTED_L1_L4.md.

## Pattern-seeker dispositions (PROPOSITIONS.md sha a646814e…8b64e, filed 21:39:22Z before any lane result)
- PS-R45-1 **KILLED** (index-1 prediction failed; value untested on a valid object).
- PS-R45-2 **PARKED** (rests on DC1's object, now invalid as a barrier).
- PS-R45-3 **REGISTERED** (seed failure recurred, frozen fallback used; decay length untestable on the invalid object).
- PS-R45-4 **CONFIRMED** (Builder-A re-measured).
- PS-R45-5 **CONFIRMED** (quartet $1.7\times10^{-10}$, no pinning mode).
- PS-R45-6 **ADOPTED** (design, pre-freeze).
- PS-R45-7 **CONFIRMED in value, sector wrong** (odd, not even) — registered with correction.
- PS-R45-8 **PARKED** → FP review lane (soft cluster vs fcc12 direction).
- PS-R45-9 **REGISTERED** (superseded by 15).
- PS-R45-10 **PARKED** (untested).
- PS-R45-11 **REGISTERED** (post hoc, matches DC2).
- PS-R45-12 **REGISTERED** as hidden assumption → FP review.
- PS-R45-13 **KILLED** (index not 1).
- PS-R45-14 **KILLED** ($0.157\notin[0.33,0.55]$).
- PS-R45-15 **CONFIRMED** (3/3 agree).
All 15 dispositioned.

## Packets
check_record.py (correction-96 version) rc 0 under conda 3.11.16 and system 3.12.3 on E-4502a, E-4504a, E-4501b, E-4505a; manifest-tamper rc 1 on each (logs: coord/packets45_l2.log, coord/packet_E-4504a.log, w-l1b/packets45b_*.log). DC1/DC2 are adopted lanes with the DC verifier's checks (no run-45 packet; stated).

## Disk (needs Brandon/parent, not deleted)
w-l1b/work 704 MB + 56 MB quarantine (over priced 140/250 MB); w-l2/smoke ~297 MB non-result smoke data; run-43 quarantine ~1.1 GB untouched. 70 GB free.

## Amendment A1 (2026-12-10, after v-rec45; correction 101)
The heading "filed 21:39:22Z before any lane result" is amended to: filed before any lane result **that feeds a decision rule**; Builder-A's L45-2 setup (`sym45.py`) and two price-mode solves ran 21:35–21:39Z, before the filing, and recorded no eigenvalues. Verdicts unchanged.
Amendment A2: PS-R45-1's disposition "KILLED (index-1 prediction failed)" is amended to "UNTESTED — no valid index-1 object at $4\varepsilon_r$ or $9\varepsilon_r$" (it made no index prediction; v-rec45 observation).
