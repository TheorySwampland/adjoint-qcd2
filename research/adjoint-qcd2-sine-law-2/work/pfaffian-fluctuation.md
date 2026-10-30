# Nonlinear Pfaffian fluctuation at a fixed physical scale

Date: 2026-10-29. Status: two nonlinear advances. First, the actual canonical continuous-time Wilson Pfaffian admits an exact low-factor entropy reduction, uniform in refinement and arbitrary exterior histories. Second, a mollified fixed representative of the pure Yang–Mills measure on a fixed torus has a finite full nonlinear renormalized Pfaffian Jensen gap, including actual-law averages of conditional Jensen gaps on that torus. Identification with the inherited lattice/gauge limit, independence of the rough representative, and uniformity in growing exterior volume remain open. No center-block contraction or positive string tension is claimed.

## Actual canonical low-factor theorem

Let $D_a$ be the canonical massive coarse Wilson history operator, with positive closed Majorana weight $W_a$:

$$
D_a=\gamma_0\partial_\tau+v\gamma_1\nabla_x+m+vW_x,
\qquad v=1-ma\in(0,1),\qquad m>0.
\tag{1}
$$

Its temporal domain has the physical antiperiodic gauge twist. Both $D_a$ and $D_a^*$ are accretive with lower bound $m$. Fix a physical spacetime rectangle $I$ and a frequency $Q>0$. On that rectangle, take the Dirichlet scalar covariant Laplacian $-\nabla_\tau^2+\Delta_x$, with the spatial Dirichlet diagonal retained. Extend its spectral projection below $Q^2$, tensored with spin, by zero to the full cylinder; call the resulting finite-rank projection $P_a$.

The killed Brownian/walk diamagnetic trace and the scalar energy identity give

$$
\operatorname{rank}P_a\leq R_{I,Q}
=\frac{(N^2-1)e}{4}\ell_\tau\overline\ell_xQ^2,
$$

$$
\|(D_a-m)P_a\|,\ \|(D_a^*-m)P_a\|
\leq cQ,
\qquad c=1+\sqrt2.
\tag{2}
$$

These are full-space bounds: hopping from the block to its exterior is included. They require neither a curvature bound nor an exterior-volume bound.

With $\overline P_a=1-P_a$, eliminate the entire complementary space. The high compression $F_a=\overline P_aD_a\overline P_a$ is closed, both it and its adjoint remain accretive, and $\|F_a^{-1}\|\leq1/m$. Its finite Schur matrix $S_a$ satisfies

$$
\operatorname{Re}S_a\geq m,
\qquad
\|S_a\|\leq m+cQ+c^2Q^2/m.
\tag{3}
$$

This preserves the complete exterior self-energy. The projection range lies in both operator domains, so the off-diagonal blocks are bounded and finite rank; this is what justifies the unbounded-operator compression.

The relative reference $mP_a\oplus F_a$ differs from $D_a$ by finite rank. Its Fredholm determinant is exactly $\det(S_a/m)$. Define the positive factors

$$
W_{\mathrm{lo},a}=\det(S_a/m)^{1/2},
\qquad W_{\mathrm{hi},a}=W_a/W_{\mathrm{lo},a}.
$$

No independent infinite-dimensional high determinant is introduced. Any common canonical scalar stays in $W_{\mathrm{hi},a}$. Equations (2)–(3) give

$$
\boxed{\quad
0\leq\log W_{\mathrm{lo},a}\leq B_{I,Q,m},
\qquad
B_{I,Q,m}=\frac{R_{I,Q}}2
\log\left(1+\frac{cQ}m+\frac{c^2Q^2}{m^2}\right).
\quad}
\tag{4}
$$

Consequently, for every gauge-history probability law for which the Jensen gap is defined,

$$
\boxed{\quad
|J(\nu,W_a)-J(\nu,W_{\mathrm{hi},a})|
\leq B_{I,Q,m}.
\quad}
\tag{5}
$$

The same holds under the actual exterior average. Rank changes of the adaptive projection cause no problem, and no independence between factors is used. This is an exact nonlinear result for the canonical regulator. Its proof, the finite-Euclidean version, and the domain details are in [pfaffian-low-mode.md](pfaffian-low-mode.md).

The remaining high factor cannot simply be expanded by a geometric series at scale $Q$. Strong-field Dirac low modes may have large scalar-Laplacian energy, and therefore remain in that factor. A raw Fourier split is even less suitable: a periodic pure gauge can move physical low modes to arbitrarily large free momenta while keeping the entire Pfaffian unchanged. Both statements have explicit same-regulator constructions in the same note. They do not contradict the bounded adaptive low factor (4).

## A useful nonlinear inverse mechanism

There is a different way to control the remaining determinant logarithm after a rough gauge representative has been fixed. For a massive free Dirac operator, write

$$
D_0^{-1}=P^2U,
\qquad P=(m^2-\Delta)^{-1/4},
\qquad K(A)=PU\,i\gamma\cdot A\,P.
\tag{6}
$$

The finite-dimensional color matrices can be adjoint. For smooth real gauge potentials, $U^*(1+K)=PD_AP$ has real part $mP^2$. The identity passes to operator-norm limits.

If $E_Q$ is the free physical-frequency projection, the [inverse lemma](determinant-inverse.md) gives

$$
\|(1-E_Q)K\|\leq\frac12
\quad\Longrightarrow\quad
\|(1+K)^{-1}\|\leq4\sqrt{m^2+Q^2}/m.
\tag{7}
$$

The threshold may depend on the field. It is not a claim that all backgrounds are perturbative above one fixed frequency.

A deterministic Besov estimate makes this mechanism quantitative. For $0<\kappa<1/6$, multiplication by $A\in C^{-\kappa}$ defines the form needed in (6), and factorization through fractional free Sobolev multipliers gives

$$
\|K(A)\|_3\leq C\|A\|_{C^{-\kappa}},
\qquad
\|(1-E_Q)K(A)\|_3
\leq C Q^{-\delta}\|A\|_{C^{-\kappa}}
\tag{8}
$$

for some $\delta>0$. The proof uses $H^s\cdot H^s\subset B^\kappa_{1,1}$ for $s>\kappa$, then Schatten Hölder. It is supplied in [pfaffian-remainder.md](pfaffian-remainder.md).

Thus a rough norm with every finite moment gives a field-dependent threshold with every finite moment, and (7) supplies polynomial inverse moments. The regularized determinant inequality

$$
|\log|\det_4(1+K)||
\leq\left(\frac{56}3+16\log^+\|(1+K)^{-1}\|\right)\|K\|_4^4
\tag{9}
$$

then controls the full nonlinear logarithm. Along straight real-potential interpolations,

$$
\frac{d}{ds}\log\det_4(1+K_s)
=-\operatorname{Tr}[(1+K_s)^{-1}K_s^3\dot K_s],
\tag{10}
$$

which gives quantitative approximation bounds. The cubic trace is retained: it is trace class by (8) and need not vanish in a non-Abelian representation. The only remaining divergent low trace is the usual quadratic vacuum-polarization term.

## Nonlinear theorem in a specified Yang–Mills representative

The needed stochastic decomposition is now available for pure Yang–Mills on a fixed torus. [Chevyrev–Shen, Corollary 2.21](https://arxiv.org/pdf/2302.12160v3) supplies a coupling

$$
A=\Psi+B,
\qquad \operatorname{Law}([A])=\mu_{\mathrm{YM}},
\tag{11}
$$

where $\Psi$ has independent zero-mean Lie-algebra-valued Gaussian-free-field components and $B$ has every finite $C^{1-\kappa}$ norm moment. Independence of $B$ and $\Psi$ is not assumed. This is an unconditioned fixed-torus statement on the trivial bundle.

Mollify this particular representative, $A_\varepsilon=\rho_\varepsilon*A$. Let $W_{\mathrm{sm}}(A_\varepsilon)>0$ be the full smooth-background canonical adjoint-Majorana functional divided by its free value. All fermion modes are retained. Write $\mathcal Q_m$ for the physical quadratic term in $-\log W_{\mathrm{sm}}$, and set

$$
c_\varepsilon=\mathbb E\mathcal Q_m(\Psi_\varepsilon),
\qquad
f_\varepsilon=\log W_{\mathrm{sm}}(A_\varepsilon)+c_\varepsilon.
\tag{12}
$$

The scalar satisfies $|c_\varepsilon|\leq C_0+C_1\log(\varepsilon^{-1})$. Its finite part has no effect on the Jensen gap.

The free polarization operator has order zero. Its quadratic term splits into a Wick-centered Gaussian quadratic form, a pairing between $\Psi$ and the smoother $B$, and an ordinary quadratic form in $B$. These all have finite moments and a positive mollifier rate. The mixed pairing requires no independence. Equations (8)–(10) control the cubic term and the full regularized determinant remainder. The resulting nonlinear statement is

$$
\boxed{\quad
f_\varepsilon\longrightarrow f\text{ in every finite }L^p,
\qquad
\|f_\varepsilon-f\|_{L^p}\leq C_p\varepsilon^\eta,
\qquad \eta>0.
\quad}
\tag{13}
$$

This uses the smooth determinant's fixed vector-gauge-invariant normalization. Its precise Fredholm decomposition and the quadratic trace argument are given in pfaffian-remainder.md. Equation (13) is a full logarithmic estimate; no higher determinant term is discarded as a small-field error.

## Positive moments from a canonical upper envelope

The negative logarithm is controlled by (7)–(13). The positive exponential moments can be controlled without assuming that the smoother remainder in (11) is Gaussian or independent.

At finite spatial regulator, divide Euclidean time into $n$ slices. The closed canonical fermion factor is the trace of unitary temporal transports and positive factors $e^{-\beta H_F(U_j)/n}$. Schatten Hölder bounds its absolute value by

$$
\prod_{j=1}^n
\left[\operatorname{Tr}e^{-\beta H_F(U_j)}\right]^{1/n}.
\tag{14}
$$

Each fixed-time spatial gauge field is gauge-equivalent to one free holonomy. The uniform free-holonomy vacuum bound and the convergent fermion thermal product therefore give an absolute bound relative to the free closed factor, uniform under spatial refinement at fixed $m,\beta,L$. Passing through the supplied smooth-background limit gives

$$
0<W_{\mathrm{sm}}(A)\leq C_{N,m,\beta,L}
\tag{15}
$$

for every smooth history. This is an upper bound relative to the free field, not the forbidden lower ratio around every background.

Equations (12) and (15) give $f_\varepsilon\leq C_0+C_1\log(\varepsilon^{-1})$. For large $t$, choose a comparison scale $\varepsilon_t=\exp[-t/(2C_1)]$. The envelope bounds $f_{\varepsilon_t}$ by $3t/4$ after adjusting fixed constants. Markov's inequality and (13) then imply, for any finite $p$,

$$
\sup_\varepsilon\mathbb P(f_\varepsilon>t)
\leq C_p t^{-p}\exp[-p\eta t/(2C_1)].
\tag{16}
$$

For $\varepsilon\geq\varepsilon_t$ the envelope suffices; for finer $\varepsilon$, use the two-scale version of (13). Since $p$ is arbitrary, (16) proves

$$
\boxed{\quad
\sup_\varepsilon\mathbb E e^{r f_\varepsilon}<\infty
\quad(r>0),
\qquad e^{f_\varepsilon}\to e^f\text{ in every finite positive }L^r.
\quad}
\tag{17}
$$

Thus the full nonlinear Jensen gap converges finitely under the unconditioned pure-Yang–Mills law in (11):

$$
\log\mathbb E e^{f_\varepsilon}-\mathbb E f_\varepsilon
\longrightarrow \log\mathbb E e^f-\mathbb E f<\infty.
\tag{18}
$$

The same estimates give a uniform variance bound under the globally fractional laws proportional to $e^{s f_\varepsilon}$, $0\leq s\leq1$. This follows from Holder's inequality, the fourth logarithmic moment, the second positive moment, and $\mathbb E e^{s f_\varepsilon}\geq e^{-\sup_\varepsilon\mathbb E|f_\varepsilon|}$. Negative exponential moments have not been required or established.

The earlier constructive Gaussian results of [Ito](https://doi.org/10.1007/BF01208715) provide an independent fixed-box benchmark. The new inverse argument upgrades their quantitative Schatten and positive-moment inputs to full logarithmic integrability; the detailed imported hypotheses are isolated in [determinant-inverse.md](determinant-inverse.md). The actual-Yang–Mills representative result above uses (11) and the deterministic estimate (8), rather than identifying the Yang–Mills measure with that Gaussian ensemble.

## The correct conditional exterior average on a fixed torus

A general information-theoretic identity transfers the global moments to the **actual** interacting exterior average on the same fixed torus. It avoids replacing that exterior law by a globally fractional law.

Let $\nu$ be the law in (11), put $W_\varepsilon=e^{f_\varepsilon}$ and $Z_\varepsilon=\nu(W_\varepsilon)$, and choose any retained-data sigma-algebra $\mathscr E$, possibly depending on the cutoff. Define

$$
Z_{\varepsilon,\mathscr E}=\nu(W_\varepsilon\mid\mathscr E),
\qquad
J_{\varepsilon,\mathscr E}
=\log Z_{\varepsilon,\mathscr E}
-\nu(f_\varepsilon\mid\mathscr E).
$$

The actual interacting marginal $\pi_{1,\varepsilon}$ has density $Z_{\varepsilon,\mathscr E}/Z_\varepsilon$ with respect to the pure retained-data marginal. Hence, exactly,

$$
\mathbb E_{\pi_{1,\varepsilon}}J_{\varepsilon,\mathscr E}
=\frac1{Z_\varepsilon}\mathbb E_\nu
\left[Z_{\varepsilon,\mathscr E}\log Z_{\varepsilon,\mathscr E}
-Z_{\varepsilon,\mathscr E}\nu(f_\varepsilon\mid\mathscr E)\right].
\tag{19}
$$

Use $z\log z\leq z^2$, contraction of conditional expectation in $L^2$, and Cauchy–Schwarz to obtain

$$
\boxed{\quad
0\leq\mathbb E_{\pi_{1,\varepsilon}}J_{\varepsilon,\mathscr E}
\leq\frac{
\|W_\varepsilon\|_2^2+
\|W_\varepsilon\|_2\|f_\varepsilon\|_2}
{Z_\varepsilon}.
\quad}
\tag{20}
$$

Jensen gives $Z_\varepsilon\geq\exp(\mathbb E f_\varepsilon)$. Equations (13) and (17) therefore bound (20) uniformly under mollification, independently of the choice of $\mathscr E$. The determinant in this statement is the full coupled determinant; no exterior determinant has been dropped. It also bounds the correctly averaged conditional fractional-variance **integral**, by the conditional cumulant identity. It does not assert a bound at every fractional parameter after conditioning.

The constant in (20) can depend on the entire torus. This does not yet give a fixed-block constant uniform as exterior volume grows. Moreover, a proposed center-lift mixture must be an actual disintegration of this measure before $\mathscr E$ can be used to identify it; an auxiliary twist ensemble is not automatically that disintegration.

## Remaining physical identification

The nonlinear estimates above have separated three issues that were previously bundled together.

* The canonical low factor is controlled exactly by (4)–(5), even with arbitrary exterior histories. Its high factor remains to be bounded under the target gauge law.
* The full mollified fixed-representative determinant has a bounded nonlinear Jensen gap, and (20) retains the correct interacting exterior marginal on a fixed torus. Its constants have not been made local in the size of the resampled block.
* This mollifier construction has not been identified with the inherited simultaneous lattice/gauge limit or shown independent of the rough gauge representative. The source provides a continuum GFF-plus-smooth-remainder coupling and, separately, lattice rough-gauge bounds; it does not provide the joint determinant matching needed here.

The distinct square gauge-fixing theorem of [Chevyrev–Klose–Mohamed](https://arxiv.org/abs/2607.22236) supplies useful approximation and moment control but explicitly does not supply the decomposition (11). Neither source gives the needed prescribed-exterior or nontrivial center-background version.

Finally, the exact decomposition $J=D(q\Vert p)+\sum_zq_zJ_z$ from [pfaffian-entropy.md](pfaffian-entropy.md) still applies. Tangent-gradient bounds within bridge fibers cannot remove its discrete center term. Even an exterior-volume-uniform completion of the Jensen estimate would still require the separate, composable center-transfer theorem before producing an area exponent. The present result advances the nonlinear fluctuation estimate without claiming those remaining identifications.
