# Validation report: IRH v95 revision of 2026-12-17 (runs 46–50 + decisions of 2026-12-16)

**Same-model validation, I1.** I am a separate subagent from the writer, but I am the same model family, so this check is independence level I1. Nothing here raises a grade. I edited nothing: not the paper, not any record file. No git operations and no contact with anyone.

- **Scope:** every added or changed (+) line of `paper_diff.patch`, as regenerated 04:23Z. That includes the new abstract sentence beginning "Among them:".
- **Locators:** line numbers refer to `IRH_v95_draft_REVISED_snapshot.tex`, also the 04:23Z regeneration.
- **Record paths:** abbreviated as follows.
  - `P/` = `~/workspace/research/IRH-Theory-Development-Workspace/programme/`
  - `S/` = `~/workspace/swarm/`
- **Arithmetic:** recomputed in Python 3. Hashes were recomputed with `sha256sum`.
- **Bibliography:** checked by web search on arXiv listings (title and authors only).

Verdicts: SUPPORTED / WRONG / UNSUPPORTED / OVERSTATED / UNCHECKABLE. The rows marked "(minor)" are wording problems; nothing found changes a number, a grade, or the recount.

## Table

| # | Locator / short quote | Verdict | Record source | Fix needed |
|---|---|---|---|---|
| 1 | l.229 date "revised December 17, 2026" | SUPPORTED | (editorial) | — |
| 2 | l.238 "runs 41 to 50; none of them closes a gap" | SUPPORTED | P/RUN50_ADJUDICATION.md:2 (90/45/27/14/4 unchanged) | — |
| 3 | l.238 **two consecutive summary sentences**, "Among them: …" (new) and "Among the additions: …" (older), repeat the same five results. The closing "Whether anything distinguishes…" repeats the last clause of the new sentence. | WRONG (editorial duplication) | — | Delete the whole "Among the additions: … first gauge-shaped object to test." sentence and the final "Whether anything distinguishes … is open." sentence. If the U(1) clause is wanted, move it into the new sentence. |
| 4 | l.238 new sentence: "quintic with Galois group $S_5$, checked on three routes" | SUPPORTED | S/run46/adj/ADJUDICATION.md:42–43 (the polynomial came out the same three ways: Singular eliminate, FLINT resultants, VR hand resultants); verdict_FP-PS-5.json | — |
| 5 | l.238 new: "$A_2\oplus A_2$ is the runner-up among one-mode states and, constrained to its symmetry, an index-two saddle in the full field" | SUPPORTED | S/run47/adj/ADJUDICATION.md:12; S/run48/exp/REPORT_4804.md:19–29; P/RUN49_ADJUDICATION.md:6 | — |
| 6 | l.238 old sentence: "a two-triangle product crystal … in the full field, an index-two saddle" | OVERSTATED | REPORT_4804.md:19–29: the unconstrained seed collapsed to $D_4$, so the index-2 result is for the constrained state only | Resolved by deleting the sentence (row 3). If it is kept instead, add "constrained to its symmetry". |
| 7 | l.238 new: index "one at the hole centring under a stated probabilistic standard, which gives no barrier value" | SUPPORTED | P/RUN48_ADJUDICATION.md:82–93 | (optional) say "at $4\varepsilon_r$" |
| 8 | l.238 new: "noise strength is a free bath parameter" | SUPPORTED | P/run50_exp/REPORT_5002.md | — |
| 9 | l.238 new: "defect charges … form an abelian group acted on by the point group, so $E_6$ carries no dynamics" | SUPPORTED | REPORT_5009.md ("Burgers vectors … abelian fusion × point-group (Frank) action"; "E6 DEMOTED to label unless (C)/substrate supplies internal space") | (minor) Use one phrasing throughout. The paper says "acted on by" (l.238), "extended by" (l.238, older sentence) and "abelian times the point group" (l.1199). Suggested wording: "Burgers-vector charges with the point group acting on them". |
| 10 | l.238 new: identity question "is open" | SUPPORTED | P/RUN50_ADJUDICATION.md:20–23 | — |
| 11 | l.242 about-box: runs 46–50 added; report files named; "run 51 … none of its results is used" | SUPPORTED | Files exist under P/. A grep of all (+) text found no run-51 number. The run-51 "−0.31% on λ_p" figure in the decisions file was correctly left out. | — |
| 12 | l.259 SSRN version used "maximal cymatic complexity", got dimension 8; v93.1 uses $S=\tau^2/q_4$ and gets $D_4$; stated as a change of principle | SUPPORTED | S/run52/coord/DECISIONS_BRANDON_DELEGATED_2026-12-16.md (G-D9) | — |
| 13 | l.259 "which is a Landau ordering criterion" | SUPPORTED (writer's gloss) | Consistent with l.236 ("A Landau argument …"). It describes the criterion and does not invent a motive, so the decision's "no reason is invented" rule holds. | — |
| 14 | l.528 bcc result reworded as "recovers the Alexander–McTague prediction"; Klein cited | SUPPORTED | Decisions G-D8 | — |
| 15 | l.528 Klein: an AM crystal "is not stable … argument characterises the unstable nucleating droplet near a spinodal" | SUPPORTED | arXiv:cond-mat/0104342 abstract and introduction (web search) | (minor, optional) Klein's statement is "near the pseudo-spinodal in near-mean-field systems". Add that qualifier. |
| 16 | l.528 run 16 "no negative eigenvalue in the computed low spectrum … \grade{C/F3/I1, multiplicities not certified}", not a stability proof | SUPPORTED | Decisions G-D8 | — |
| 17 | l.616 L46-R counts 40/40, 35/40; 39/40, 35/40; 9/40, 10/40; \grade{ORIENT-SOME, C/E/F3/I1} | SUPPORTED | S/run46/coord/RUN46_REPORT.md:10 | — |
| 18 | l.616 "$s38$ of run 45 is a strained $D_4$ with 32 closed triads"; part (b) not done | SUPPORTED (minor) | S/run46/w-r/REPORT_R.md:28–34, 46 | (minor) The object is run 14's $s38$ ($L=5\pi$, $N=32$), re-examined in run 45 (R45-DC4). Suggested wording: "the competitor $s38$ (run 14, examined in run 45)". |
| 19 | l.616 "changes the counts by up to a factor of four" | WRONG (minor) | 40/9 = 4.44 (run 14); 35/10 = 3.5 | Write "by more than a factor of four" or "by a factor of up to about 4.4". |
| 20 | l.616 L46-O: 42 realisations (39 + 3), 11 axis, Wilson [0.153,0.411], prior 1/97, 97 orientations, \grade{AXIS-PREFERRED, C/E/F3/I1} | SUPPORTED | REPORT_R.md:56–60 | — |
| 21 | l.616 triad channels 56 vs 24 at $5\pi$, 32 vs 20 at $6\pi$; correction 161 wording | SUPPORTED | S/run46/coord/FP_KILLER.md:16, 36; RECORD_FIXES_run46.md:94, 109 | — |
| 22 | l.616 K-O1 triad-load law killed in run 47, verdict NEITHER | SUPPORTED | S/run47/adj/ADJUDICATION.md:13 | — |
| 23 | l.677 "Run 46 (lane FP-PS-5, EXP-4600) made this exact" | SUPPORTED | RUN46_REPORT.md:9 | — |
| 24 | l.678–681 the three elimination equations in $e,a_1,a_2$ | SUPPORTED | S/run46/w-ps5/ps5_elim.sing lines 3–6 (g1, g2, f1−f2), identical coefficients 24/576/3384, 12/144/540, 12/192/846, 6/48/135 | — |
| 25 | l.682 "$P(e^2)(3e^2-1)^3$, spinodal factor extraneous" | SUPPORTED | verdict_FP-PS-5.json (`E1_extraneous_only_3e2-1`) | — |
| 26 | eq. Pquintic, the six coefficients | SUPPORTED | ps5_target.sing:3; EXP-4600.md:7 (digit-identical) | — |
| 27 | root ball [0.321670354944983 ± 3.31e-16]; $\lvert\eta_{lo}\rvert$ = 0.5671599024481396904803982449572219216938… | SUPPORTED | verdict_FP-PS-5.json (`u_lo_root_interval_flint`, `eta_lo`) | — |
| 28 | "recomputed independently in python-flint" | SUPPORTED | verdict json `E2_flint_equals_P` | (minor) This is engine independence, not hand independence. The hand-independent route was verifier VR's resultants. Optionally add it. |
| 29 | irreducible (Singular, FLINT, mod 7, 11, 31) | SUPPORTED | verdict json `mod_p_irreducibility_certificate_primes` [7,11,31] | — |
| 30 | three real roots (msolve, Arb, Sturm) | SUPPORTED | verdict json `msolve_nreal`, `flint_arb_nreal`, `sturm_nreal_checker` = 3 | — |
| 31 | Galois argument: irreducible quintic with exactly two non-real roots ⇒ $S_5$ (transitive of prime degree ⇒ 5-cycle; conjugation = transposition; together they generate $S_5$) | SUPPORTED (mathematically correct) | Standard. For prime $p$, any $p$-cycle and any transposition generate $S_p$. Three real roots means exactly two non-real roots. | — |
| 32 | "the Frobenius cycle types at 89 primes **match those of $S_5$** with no mismatch" | WRONG (minor, mis-described) | `G1_pattern_mismatches` counts disagreements *between tools*: build_packet_ps5.py:50, "own DDF Frobenius patterns identical to Singular and FLINT at all 89 primes (0 mismatches)". Every cycle type occurs in $S_5$, so "match $S_5$" is vacuous. | Replace with: "the factorisation patterns modulo 89 primes agree between Singular, FLINT and an independent checker with no mismatch, and include 5-cycles (p = 7, 11, 31, 67, 79, 151) and transpositions (p = 73, 127, 137, 193, 251, 277)". |
| 33 | 5-cycle primes and transposition primes; discriminant not a square | SUPPORTED | verdict json `G1_5cycle_primes`, `G1_transposition_primes`, `disc_square: false`. The discriminant is negative, consistent with two non-real roots. | — |
| 34 | upper edge gives $295e^2-141$ | SUPPORTED | verdict json `upper_edge_295e2-141` | — |
| 35 | \grade{CONFIRMED-S5, B/F/F2/I1; SymPy not counted as independent} | SUPPORTED | RUN46_REPORT.md:9; EXP-4600.md:20 | — |
| 36 | sha256 prefixes d9839c8b, fe644cbc, 77ead183, ceccf48c | SUPPORTED | recomputed `sha256sum` on S/run46/w-ps5/* | — |
| 37 | $\eta_{hi}^2=1/(3-2S)$; $\eta_{lo}$ fixed by $(64/141, 16/45, 2)$; $\kappa=(1728/2304)/(13824/36864)=2$; correction 145 \grade{C/I1, 30 digits, 7.3e-27} | SUPPORTED | S/run46/coord/FP_REVIEW.md:28, 37; RECORD_FIXES_run46.md:92, 107. Arithmetic: 0.75/0.375 = 2. | — |
| 38 | "On this reading \grade{D, I1}, the wedge is $D_4$'s larger $S$ … against the larger prefactor of fcc12" | SUPPORTED | FP_REVIEW.md:107 (D/I1) | — |
| 39 | l.695 "eight recorded non-$D_4$ end states at $L=6\pi$ (five at $N=32$, three at $N=48$, among them $s13$) are one crystal" | OVERSTATED (minor) | FP_PATTERNS.md:30 lists 8 *saved* ends. But REPORT_R.md:47, 66 shows the run-19 $N=48$ records hold 9 non-$D_4$ ends, with fields saved only for s02, s13, s36. | Write "the eight non-$D_4$ end states at $L=6\pi$ whose fields were saved". |
| 40 | l.695 run 47: two tools to 5.6e-17 over 159 values; margin +0.00029 at 0.69 (verifier +0.0002897949); below fcc12 on [0.584,0.676]; \grade{RUNNER-UP, C/F3/I1} | SUPPORTED | S/run47/adj/ADJUDICATION.md:12; S/run47/coord/fp/PS_REVIEW.md:207; kl1.json:307 (0.0002897948727) | — |
| 41 | l.695 completeness only inside the one-mode-star universe | SUPPORTED (scope preserved) | S/run47/coord/fp/ASSUMPTIONS.md:33 | — |
| 42 | l.695 L48-04: $4\varepsilon_r$, $L=3\pi$, gaps +0.0031307190 / +0.0026533913, errors 1.0–1.4e-5; \grade{KILL at these two points only, C/I1}; unconstrained seed collapsed to rotated $D_4$ | SUPPORTED | S/run48/exp/REPORT_4804.md:2–29; S/run48/coord/fp/ASSUMPTIONS.md:317–318 | — |
| 43 | l.695 L49-02: $N=24$, eigenvalues −0.225361, −0.024597; $D_4$ control +0.631050 | SUPPORTED | S/run49/exp/REPORT_4902.md:8 | — |
| 44 | l.695 "readings that treated it as a competing phase or a wetting layer are killed \grade{C/I1; interpretation D/I1}" | OVERSTATED (minor) | P/RUN49_ADJUDICATION.md:6: "phase/ghost-as-phase KILL, wetting-v2-as-frozen KILL" | Write "the competing-phase reading and the wetting reading as frozen (v2) are killed". |
| 45 | l.697 "results of runs 46 to 49 … leave the $\varepsilon_r$-dependence unestablished" | SUPPORTED | P/RUN48_ADJUDICATION.md:§2.4 (G-D3b unmeasured) | — |
| 46 | l.774 "run 46 then removed the box from that last question" | SUPPORTED | RUN46_REPORT.md:12 | — |
| 47 | l.828 "$s38$ is a strained $D_4$ … counts as $D_4$ under the primary label" | SUPPORTED | REPORT_R.md:29–34 | — |
| 48 | l.830 L46-C parameters $r=-0.5475$, $\bar\psi=-0.2$, $q_0^2=8$; congruent form/Sylvester; two meshes + 24 random points; only 4 translation zeros; stiffness positive definite; $k=0.99998q_0$, $\delta^*=-2.04\times10^{-5}$; \grade{STABLE, C/E/F3/I1} with premises | SUPPORTED | S/run46/w-c/REPORT_C.md:10–12, 27, 70–73, 129 | — |
| 49 | l.830 "**an independent** dense-LAPACK checker re-derives the verdict" | OVERSTATED (minor) | REPORT_C.md:210: "same agent wrote target and checker … route separated … hands are not, so this is I1" | Write "a dense-LAPACK checker on a separate numerical route (same hands)". (Verifier-C, a separate hand, also gave GO: RUN46_REPORT.md:22. Cite that if independence is wanted.) |
| 50 | l.830 planted sign error in the cubic term caught | SUPPORTED | REPORT_C.md:61; S/run46/v46/vc/VC_REPORT.md:75 | — |
| 51 | l.830 0.44699 = TA branch ×3 at $\mathbf q^*=0.4e_i$; Bloch value 0.44698950656; within 1.2e-10; corrections 146 and 120 (multiplicity 24) | SUPPORTED | REPORT_C.md:41–52; RECORD_FIXES_run46.md:24, 93 | — |
| 52 | l.830 "$P_2$ sits 0.0011 in $\eta$ from the tie"; $c_L^2/c_T^2\approx3$ record-only | SUPPORTED | REPORT_C.md:12; RUN46_REPORT.md:12 | — |
| 53 | l.872 UV cutoff = grid spacing, lattice as substrate, no continuum limit, non-converged results not quoted, FFS/AMS from 119.06, Langer uncontrolled, kill condition | SUPPORTED | Decisions G-A10 | — |
| 54 | l.872 "convergence between $M=24$ and $M=32$ **grid points per box side**" | UNCHECKABLE (minor) | The decisions file says only "M=24 and M=32". In the record, M=24 at $L=8\pi$ goes with $dx=\pi/6$ (S/run48/exp/EXP-48B02.md:12; EXTRACTION_4803_4806.md:14), i.e. a reduced symmetric domain. So "per box side" is not established. | Write "between grid resolutions $M=24$ and $M=32$", or state the exact meaning of $M$ from the code. |
| 55 | l.872 window $\Theta=\varepsilon/64\in[4.6875\times10^{-4},9.375\times10^{-4}]$; $\Theta=0.25\leftrightarrow\varepsilon=16$ (N-01); outside by a factor ≈267; $\Phi_b/\Theta=7.44$ | SUPPORTED. **The writer's flag is confirmed.** | Conversion table l.1604–1608: N-01 16 ↔ 0.25 (16/64); N-02 0.04828 ↔ 0.000754375 (= /64); N-05 0.04602 ↔ 0.000719062. 0.03/64 = 4.6875e-4; 0.06/64 = 9.375e-4; 0.25/9.375e-4 = 266.7; N-01 gives Φb/Θ = 7.44125. The decisions file's "Θ = 0.25 … is marked on the curve" is inconsistent with the window. | (optional) "outside it by a factor of at least about 267 (533 relative to the lower end)". The decision record itself needs a correction note at the run-52 commit. That is not a paper fix. |
| 56 | l.872 "Nothing in this subsection has been computed" | SUPPORTED | — | — |
| 57 | l.895 L46-A: e2 $r=-31/30$, $n=10$; e4 $r=-12/5$, $\bar\psi=-52/75$, $n=8$; $\eta=-0.620988$ | SUPPORTED | S/run46/w-a/REPORT_A.md:52–53; ADJUDICATION.md:290 (fixed η) | — |
| 58 | l.895 e2 oeee −1.20991e-4 ×4, enclosure [−1.21055, −1.20928]e-4, −τ = −1.01183e-4, overlap 0.013; e4 −0.0125313 ×4 (verifier); index 5; \grade{G-NOTDONE …; C/E/F3/I1 descriptive} | SUPPORTED | RUN46_REPORT.md:14, 22 | — |
| 59 | l.895 L46-A0 DC1b BOUND n=6,7,8 with CPU-overrun disclosure; DC1 NOTDONE (n=8,10 bounds, n=12 stall); corrections 124 and 141 ($T=60$ vs 8.3e3) | SUPPORTED | RUN46_REPORT.md:13, 18; RECORD_FIXES_run46.md:48–50, 88, 103 | — |
| 60 | l.897 registry mode, three hands; 0.998/0.955; orthogonal to 1e-10; 1.2% vs 56%; \grade{C, I1}; corrections 143 (2.7×) and 144 | SUPPORTED | S/run46/coord/FP_REVIEW.md:20–22, 70–79; RECORD_FIXES_run46.md:90–91, 105 | — |
| 61 | l.897 "translation pinning at **6 points per period**" (also l.899, "6 points per period") | SUPPORTED (minor, clarify) | The record unit is "6 ppp" = 6 points per $\pi$, the conventional-cell period; it equals 4.24 points per carrier wavelength (S/run46/coord ASSUMPTIONS A6). | Write "6 points per $\pi$ (the cell period)" so it is not read as per carrier wavelength. |
| 62 | l.897 $V(\mathbf s)=\sum\cos(\mathbf k\cdot\mathbf s)$ over 24 vectors; "five classes of sizes 1, 12, 32, 24 and 3 **in order of Morse index**, alternating sum 0" | WRONG (minor, ordering) | FP_PATTERNS.md:58–66: site (index 4) has 1; bond/quarter (index 3) 12; index 2: 32; index 1: 24; holes (index 0) 3. The sizes run in *decreasing* index. | Write "of sizes 1, 12, 32, 24 and 3 for Morse indices 4, 3, 2, 1, 0 of $V$ (site, bond, …, hole)". |
| 63 | l.897 hole at $(\pi/2)(e_i+e_j)$ predicted index 1; bond predicted 4; site 1+4; \grade{prediction D, I1} | SUPPORTED | FP_PATTERNS.md:61–64, 94, 110 | — |
| 64 | l.899 run 47 L47-FP2: ΔF_hole 87.61641959266794, ΔF_site 88.08383325924657, 1.6e-16, log sha 81818848; one negative, four single-odd subsectors stalled at ≈+0.0021637, res 2.1e-5 vs 1e-5; NOTDONE parked | SUPPORTED | S/run47/adj/ADJUDICATION.md:23–26; sha256 of a5s_hole_e4.json recomputed = 81818848…; REPORT_A.md:72 (site) | — |
| 65 | l.899 run 48 L48-01b: λ0 = −0.18921191191855968, τ = 1.8921e-4, margin 111.25 at +0.002163712, site control index 5, six representations | SUPPORTED (numbers) | S/run48/exp/REPORT_4801b.md:27–36 | — |
| 66 | l.899 "**the count of eigenvalues below threshold is established probabilistically**" and "no other negative direction in any of the six representations" | OVERSTATED (scope omission) | REPORT_4801b.md:37–45 and P/RUN48_ADJUDICATION.md §2.2 item 6. Threshold counts were made only in eeee and single-odd. In eeoo/eoeo/eooo/oooo, completeness stays a carried premise. The ruling requires that this premise be "carried in every quotation". | After "established probabilistically", add "in the two deciding representations (eeee and single-odd); in the other four, which have no located eigenvalue below 0.0245, completeness remains a carried premise". |
| 67 | l.899 G-D3a SATISFIES-SCOPED wording: not a certified saddle unscoped, not rigorous, not a barrier value; other centrings unsearched; no εr-law | SUPPORTED (scope preserved) | P/RUN48_ADJUDICATION.md:82–93; P/RUN50_ADJUDICATION.md:3–5 | — |
| 68 | l.899 run 49 L49-01: accept ≥30, refuse 10–30, probabilistic stated; hole 111.25 and site 825.38 pass; rigorous upgrade declined | SUPPORTED | S/run49/exp/REPORT_4901.md:2–3; P/RUN49_ADJUDICATION.md:5 | — |
| 69 | l.905 bond ΔF 87.703076848047 uncertified (L48-07 INCONCLUSIVE); L49-04 index 4, 3+1, λ0 −0.190896, margin 202.61, symmetric only; agreement C/I1, reading D/I1 | SUPPORTED | S/run48/exp/REPORT_4807.md:46, 55; RUN48_ADJUDICATION.md:42; S/run49/exp/REPORT_4904.md:1–6 | — |
| 70 | l.907 spread 0.4674 and 0.4674/87.6164 = 0.5335%; bond − hole ≈ 0.0867; 5.3% slip caught by the run-49 review | SUPPORTED | REPORT_5003.md; S/run49/coord/fp/kill/CHECK_CANDIDATES_B.md:37. Arithmetic: 0.467414; 0.53346%; 0.086657 | — |
| 71 | l.907 L50-03 band $\lvert\ln\rvert\le0.05$ as design; no freeze until hole spread across boxes < band/2; \grade{D/I1; arithmetic C/I1} | SUPPORTED | REPORT_5003.md | (optional) The record also allows "or band re-justified from that spread". |
| 72 | l.909 L50-02: two readings never combined; coarse-grained reading → no substrate spectrum, FDT makes Θ the bath temperature; ensemble reading → width by hand; γ is no temperature; no non-equilibrium primitive; \grade{KILL …, D/I1}; Θ = 0.25 fitted; reopen condition | SUPPORTED | REPORT_5002.md | — |
| 73 | l.913 L50-10 definition of $\Theta_c(\eta)$ (half of $A_0$, box class at freeze); Θ = 0.25 a marked axis point; defined not computed \grade{D/I1}; raw curve non-discriminating | SUPPORTED (scope preserved) | REPORT_5010.md | — |
| 74 | l.1199 K-B4a: Noether second theorem / Hydon–Mansfield; L48-08 desk proof, SymPy + Singular; no nontrivial local identity at finite order for $F$ and the evolution laws incl. inertial; \grade{PASS, D/I1}; "not 'no gauge fields'", closes no part of T2 | SUPPORTED (scope preserved) | P/RUN48_ADJUDICATION.md:47; S/run48/exp/REPORT_4808.md:1–25 | (optional) The proof covers the three laws plus the conserved-inertial (MPFC) law (amendment PS-R48-5). "All three … including the inertial one" is true but understates. |
| 75 | l.1199 L50-09 charge algebra abelian × point group \grade{negative result, D/I1}; $E_6$ demoted to label unless (C)/substrate supplies internal space; holonomy candidate dead in scalar sector; U(1) defect current first, by elimination | SUPPORTED | REPORT_5009.md | — |
| 76 | l.1227 G-C5 hypothesis: strongly first-order suppression; no inflation dilution; test against relic bound once the rate curve exists \grade{D}; Preskill cited (ref33 = 1984 Annu. Rev. review) | SUPPORTED | Decisions part2 (G-C5 cites "Preskill 1979"; the paper cites the 1984 review instead) | (optional) Also cite Preskill, PRL 43 (1979) 1365, as the decision record names it. |
| 77 | l.1296 "on 2026-12-13 we decided to pursue both"; (C) working for G-D4/G-D5, conditional; kill test = internal space fixed by selected $D_4$; no winner without construction | SUPPORTED | Decisions G-C8; part2 G-D4/G-D5 | — |
| 78 | l.1298 L50-12: "cannot yet state its defect variables and equations, a mechanism for Lorentzian signature …, or one rigid quantity …; **it scores 0 of 3**" | WRONG (minor, conflation) | REPORT_5012.md: (i)–(iii) are the kill-test items. "0/3" is the fork *scorecard* (construction NO, rigid quantity NO, generations NO/obstruction NO). | Write "none of the three kill-test items can yet be stated; on the fork scorecard (construction, one rigid quantity, a generations mechanism or obstruction) it scores 0 of 3". |
| 79 | l.1298 "lane returned no verdict … next question … defect variables and fusion rules \grade{no verdict, D/I1}"; defects supply only U(1)-shaped gauge structure at this order | SUPPORTED | REPORT_5012.md (ABSTAIN); P/RUN50_ADJUDICATION.md:19 | (optional) Use the record term "ABSTAIN" next to "no verdict". |
| 80 | l.1298 L50-13: substrate change = law choice within generic MPFC; γ free; no candidate predicts γ; next question; \grade{no verdict, D/I1} | SUPPORTED | REPORT_5013.md | — |
| 81 | l.1298 "substrate … cannot oscillate" was wrong, retracted, never in this paper | SUPPORTED | S/run49/coord/fp/kill/CHECK_AUDIT.md:62 (KILL, "the formalism can oscillate"); research/substrate-change-claude-conversation/AUDIT.md:58. `git show main:programme/v95/IRH_v95_draft.tex` has 0 hits for "cannot oscillate". | (minor) It was killed by the run-49 first-principles check of the audit; "retracted there" can stay. |
| 82 | l.1300 twistor T-1/T-2/T-3, grade D, popular source not evidence; T-2 first candidate for the (C) kill test | SUPPORTED | S/run52/coord/INPUT_twistor_video_2026-12-16.md; Decisions G-C8 | — |
| 83 | l.1368–1369 α ansatz "relabelled", kept as a numerical coincidence \grade{D}; $R=2589$ withdrawn, $2589=2592-3$ | SUPPORTED | Decisions part2 G-C10, G-C11 | — |
| 84 | l.1376 "27 parts per billion"; G-C10/G-C11 | SUPPORTED | 3.645e-6/137.036 = 26.6 ppb ≈ 27; decisions part2 "27 ppb" | — |
| 85 | l.1386 T0.1 pursued with substrate change, both without construction after run 50; forward models conditional on (C) | SUPPORTED | REPORT_5012/5013; Decisions G-C8 | — |
| 86 | l.1390 T1.1 counts depend on the label; axis over-representation not separated from a box effect; T1.3 index-one only at one centring under a probabilistic standard | SUPPORTED | rows 17–21, 67 | — |
| 87 | l.1394 T2.2 demoted to label; no local gauge identity; abelian × point group; U(1) first; monopole suppression as hypothesis | SUPPORTED | rows 74–76 | — |
| 88 | l.1414 identity question open, not conceded; L50-01 three candidate classes; first dead, second killed | SUPPORTED | REPORT_5001.md; P/RUN50_ADJUDICATION.md:20–23 | — |
| 89 | l.1414 L50-06: $K=4$ coefficients (cubic/quartic ratio, second-shell weight, sixth-order coefficient, mobility/inertia); held-out $V$ = (0.1855, (1,4,5), 9.162, 1.2190, 0.4539, 0.3468); \grade{design D/I1; nothing computed} | SUPPORTED | REPORT_5006.md. Arithmetic: 0.225361/0.024597 = 9.1621; 0.69135/0.56716 = 1.2190; 0.0867/0.25 = 0.3468; 0.0867/0.4674 = 0.18549 (from unrounded values, 0.18540) | — |
| 90 | l.1416 FP review: cannot decide as filed, repairable; S on both sides; wedge ratio a function of the fit; shared 0.0867 numerator; $K_{\rm eff}=3$; codimension $3-(4-3)=2$, or 3; in-family trap → pre-loaded criterion not adopted; no exhaustiveness (selection principle, measure on initial data, boundary data, quantisation) | SUPPORTED | P/RUN50_FP_FP_REVIEW.md:164–222 | — |
| 91 | l.1416 "The chirality test (T-1) … one further candidate, filed and not run" | SUPPORTED | twistor input file | — |
| 92 | l.1420 recount "unchanged for the 37th consecutive run (32nd at run 45, plus runs 46 to 50)" | SUPPORTED | S/run46/coord/RUN46_REPORT.md:§2: "33rd straight run … (run 45 was the 32nd)". Runs 47–50 recounts unchanged (each adjudication: 90/45/27/14/4) → 37th. | — |
| 93 | l.1444 decisions "close no gap, count stays 90/45 … not used as evidence" | SUPPORTED | Decisions headers (both files) | — |
| 94 | Table tab:decisions, rows G-A10, G-C8, G-C16, G-D8/D9, G-A8, G-D1, G-D2, G-C5, G-C10/C11, G-A22, G-A9, G-C14/C15, G-B2/B3/B4 | SUPPORTED | Decisions file and _part2.md (each row checked line by line). G-D11, G-D4/D5 (in text), G-E6 and G-E7 are omitted, which is acceptable. | — |
| 95 | l.1482 conclusion: $E_6$ carries no dynamics, noise free, identity rests on repaired codimension test / (C) / substrate; open, not conceded | SUPPORTED | P/RUN50_ADJUDICATION.md:20–23 | — |
| 96 | l.1511 Corrections 120/146; 124/126; 141/143/144; 161; 5.3% slip; R2589/α; oscillate retraction; Klein/SSRN | SUPPORTED | RECORD_FIXES_run46.md:24, 48, 50, 88–94 | — |
| 97 | l.1514 bullet "**Correction 145**: both edges depend on the selection data alone. **The quintic of the lower edge is now graded B on three routes**" | WRONG (minor, attribution) | Correction 145 is only the selection-data sentence (RECORD_FIXES_run46.md:92). The B grade comes from lane FP-PS-5 (EXP-4600; RUN46_REPORT.md:9). | Split into two bullets: "Correction 145: …" and "Run 46 (FP-PS-5, EXP-4600): the quintic of the lower edge is graded B/F/F2/I1; the grading 'C, I1; SymPy only' is replaced." |
| 98 | l.1880 "Runs 41 to 50 … ran on a local machine" | SUPPORTED | RUN46_REPORT.md:3 (local-compute mode); VM gone 2026-12-05 | (optional) The software list omits python-flint 0.8.0 (EXP-4600.md:13), which the new FP-PS-5 text relies on. Add it. |
| 99 | l.1928 bib Hydon & Mansfield, "Extensions of Noether's second theorem: from continuous to discrete systems", arXiv:1103.3267 (2011) | SUPPORTED | arXiv abs listing (web search): title and authors match | (optional) Published as Proc. R. Soc. A 467 (2011) 3206–3221, doi:10.1098/rspa.2011.0158 |
| 100 | l.1951 bib W. Klein, "The instability of Alexander–McTague crystals and its implication for nucleation", arXiv:cond-mat/0104342 (2001) | SUPPORTED | arXiv PDF listing (web search): title and author match | (optional) Published as Phys. Rev. E 64 (2001) 056110 |

## Summary count (100 rows)

| Verdict | Count |
|---|---|
| SUPPORTED (includes the "minor, clarify/gloss" rows 13, 18, 28, 61 and the scope-preserved rows) | 88 |
| WRONG | 6 (rows 3, 19, 32, 62, 78, 97) |
| OVERSTATED | 5 (rows 6, 39, 44, 49, 66; row 6 disappears when row 3 is fixed) |
| UNSUPPORTED | 0 |
| UNCHECKABLE | 1 (row 54) |

No grade in the revision exceeds its record grade. No run-51 result appears. The mandated scoped wordings all hold: G-D3a SATISFIES-SCOPED, the one-mode-universe limit on $A_2\oplus A_2$ completeness, K-B4a not read as "no gauge fields", and the $\Theta_c$ curve defined but not computed. The single exception is row 66, where the uncounted-representation premise is dropped.

**Writer's known flag, confirmed.** Using the paper's own table, $\Theta=\varepsilon/64$ (N-01 16 → 0.25; N-02 0.04828 → 0.000754375). The window $\varepsilon\in[0.03,0.06]$ is therefore $\Theta\in[4.6875\times10^{-4},9.375\times10^{-4}]$. $\Theta=0.25$ is about 267 times the upper end. The decision record's "Θ = 0.25 is marked on the curve" cannot be carried out on that curve. The paper's statement is correct; the decision file needs a correction note at the next record commit.

## Must fix or remove

1. **Row 3:** remove the duplicated "Among the additions: …" sentence and the duplicated final sentence of the abstract (l.238). Removing them also clears row 6.
2. **Row 66 (l.899):** after "established probabilistically", add the scope: threshold counts only in eeee and single-odd, and completeness in the other four representations carried as a premise. The run-48 ruling requires this in every quotation.
3. **Row 32 (l.693):** replace "Frobenius cycle types at 89 primes match those of $S_5$ with no mismatch" with "factorisation patterns modulo 89 primes agree across Singular, FLINT and an independent checker with no mismatch, and include …".
4. **Row 62 (l.897):** state that the class sizes 1, 12, 32, 24, 3 correspond to Morse indices 4, 3, 2, 1, 0.
5. **Row 78 (l.1298):** separate the three kill-test items from the 0/3 scorecard (construction, rigid quantity, generations).
6. **Row 97 (l.1514):** split the correction-145 bullet from the FP-PS-5 regrading.
7. **Row 19 (l.616):** change "up to a factor of four" to "more than a factor of four" (40/9 = 4.4).
8. **Row 49 (l.830):** change "an independent dense-LAPACK checker" to "a dense-LAPACK checker on a separate route, same hands". Optionally cite Verifier-C GO.
9. **Row 44 (l.695):** "wetting layer" becomes "the wetting reading as frozen (v2)".
10. **Row 39 (l.695):** change "eight recorded" to "eight … whose fields were saved". The run-19 $N=48$ records hold 9 non-$D_4$ labels.
11. **Row 54 (l.872):** drop "grid points per box side" unless the meaning of $M$ is verified from code.

Optional polish (not errors): rows 7, 9 (pick one phrasing for the charge algebra), 15, 18, 28, 55, 61, 71, 74, 76, 79, 98, 99, 100.

## Flags for the parent

- The decision record DECISIONS_BRANDON_DELEGATED_2026-12-16.md (G-A10) is internally inconsistent: it says to mark Θ = 0.25 on an ε ∈ [0.03, 0.06] curve. It needs a correction note at the run-52 commit. I did not edit it.
- The memory note "no msolve locally" conflicts with run 46's use of msolve (verdict json `msolve_nreal`). That is a record and memory matter, not a paper matter.
- Same-model validation, I1. This check moves no grade.
