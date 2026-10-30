# Nonlinear Pfaffian control for a fixed Yang–Mills representative

Date: 2026-10-29. Status: a deterministic Schatten estimate and a nonlinear mollifier result for a specified gauge-fixed representative of pure Yang–Mills measure on a fixed torus. The argument goes beyond the flat Hessian. It does not identify this regularization with the simultaneous canonical lattice/gauge limit, prove independence of the representative, or supply the exterior-conditioned center-bridge estimate. Those distinctions are retained below.

## Precise source input

[Chevyrev–Shen, arXiv:2302.12160v3, Corollary 2.21](https://arxiv.org/pdf/2302.12160v3) constructs, on the fixed two-dimensional torus, a coupling

$$
A=\Psi+B,
\qquad \operatorname{Law}([A])=\mu_{\mathrm{YM}},
\tag{1}
$$

where the two components of $\Psi$ are independent, zero-mean Lie-algebra-valued Gaussian free fields, and $\|B\|_{C^{1-\kappa}}$ has every finite moment for every $\kappa>0$. Independence of $B$ and $\Psi$ is not asserted. Its Theorem 9.1 supplies uniform rough-gauge moments for suitable lattice gauges, including Villain and Wilson actions, but does not assert a lattice coupling $A_a=\Psi_a+B_a$ with a uniformly almost-Lipschitz remainder.

The distinct [Chevyrev–Klose–Mohamed, arXiv:2607.22236v1, Theorem 1.2](https://arxiv.org/pdf/2607.22236v1) works on the unit square. It gives a representative in $\Omega^1_\beta$ with $L^p$ norm bounded by $C_{\beta,\delta}p^{(2+\beta)/2+\delta}$, and almost-sure/$L^p$ convergence with a positive mollifier rate for suitably gauged smooth axial-white-noise approximations. That paper explicitly does not prove a GFF-plus-smooth-remainder decomposition. Neither result supplies a prescribed exterior or center-lift conditional law, or a Pfaffian-weighted law.

The following calculation uses exactly the fixed-torus coupling (1), not an inferred conditional version of either theorem.

## Symmetrized Dirac perturbation

Fix $m>0$ and one of the periodic/antiperiodic free spin structures on the torus. Write

$$
D_0^{-1}=P^2U,
\qquad P=(m^2-\Delta)^{-1/4},
\qquad K(A)=PU\,i\gamma^\mu A_\mu\,P.
\tag{2}
$$

The matrices $A_\mu$ are Hermitian after the conventional factor of $i$ is extracted. The color representation is fixed and finite dimensional, in particular it may be the adjoint. For smooth $A$,

$$
U^*(1+K(A))=PD_AP,
\qquad \operatorname{Re}(U^*(1+K(A)))=mP^2.
\tag{3}
$$

For the real adjoint representation the Majorana orientation is chosen continuously from positive mass. No zero of the smooth massive operator can change it.

## A deterministic Schatten estimate

Let $0<\kappa<s$. On a compact two-dimensional torus, Bony decomposition and $L^2\cdot L^2\subset L^1$ give

$$
\|uv\|_{B^\kappa_{1,1}}
\leq C_{\kappa,s}\|u\|_{H^s}\|v\|_{H^s}.
\tag{4}
$$

For the low–high terms, sum $2^{\kappa j}\|\Delta_jv\|_2$ using $s>\kappa$. For the resonant terms, the output scales at most the input scale and the sum is bounded by the $\ell^2$ product of the two $H^s$ sequences; $2s>\kappa$ suffices there. Duality with $C^{-\kappa}=B^{-\kappa}_{\infty,\infty}$ therefore bounds multiplication by $A$ as a form on $H^s\times H^s$.

Choose $r>2$ and

$$
0<\kappa<\frac12-\frac1r,
\qquad \frac1r<t<\frac12-\kappa,
\qquad R_t=(1-\Delta)^{-t/2}.
$$

The operator $B_A=R_t^{-1}K(A)R_t^{-1}$ is bounded by (4), since the two adjacent factors map $L^2$ into $H^{1/2-t}$ and $1/2-t>\kappa$. Also $R_t\in\mathcal S_{2r}$, because $2rt>2$. Schatten Hölder gives

$$
\boxed{\quad
\|K(A)\|_r\leq C\|A\|_{C^{-\kappa}}.
\quad}
\tag{5}
$$

If $E_Q=1_{\{-\Delta\leq Q^2\}}$, the same factorization gives

$$
\boxed{\quad
\|(1-E_Q)K(A)\|_r
\leq C Q^{-\delta}\|A\|_{C^{-\kappa}},
\qquad \delta=t-1/r>0.
\quad}
\tag{6}
$$

Indeed, the $\mathcal S_{2r}$ norm of $(1-E_Q)R_t$ is $O(Q^{1/r-t})$. This is a physical-frequency tail estimate, obtained after fixing a rough gauge representative. It is not a gauge-uniform assertion about an arbitrary free-momentum split; the pure-gauge obstruction in [pfaffian-low-mode.md](pfaffian-low-mode.md) remains valid.

In particular one may use $r=3$ and any sufficiently small $\kappa<1/6$. Then $K(A)^3$ is trace class. This avoids relying on an Abelian Furry cancellation in a non-Abelian calculation.

## The non-Abelian third trace

[Ito, *Communications in Mathematical Physics* 83 (1982), Theorems II–III](https://doi.org/10.1007/BF01208715), proves Schatten-four convergence and convergence of centered low traces in a Gaussian vector-potential setting. The proof of Theorem III uses the Abelian cancellation of the cubic trace. A finite-color extension must not discard that term: adjoint color traces contain an antisymmetric three-generator part.

Equation (5) supplies a direct repair:

$$
|\operatorname{Tr}K(A)^3|\leq\|K(A)\|_3^3,
$$

and

$$
|\operatorname{Tr}(K_1^3-K_2^3)|
\leq C(\|K_1\|_3+\|K_2\|_3)^2\|K_1-K_2\|_3.
\tag{7}
$$

Thus the cubic trace has every finite moment under (1) and converges with the operator approximation. For purely Gaussian colors, the same fact can be seen directly from the triangle kernel: the product $|x-y|^{-1}|y-z|^{-1}|z-x|^{-1}$ is locally integrable in the four relative dimensions, while Gaussian contractions add only logarithms. The cubic mean may vanish for a centered Gaussian field, but the cubic functional is generally not identically zero.

Finite color matrices do not change (4)–(7), except for constants. This is the specific extension needed here, rather than an attribution of a non-Abelian heat-kernel-measure theorem to Ito's Gaussian construction.

## Mollifiers and inverse moments

Let $A_\varepsilon=\rho_\varepsilon*A$ in the fixed representative (1). Choose $0<\kappa_0<\kappa<1/6$. There is a random variable $Z$ with every finite moment such that

$$
\sup_{\varepsilon\leq1}\|A_\varepsilon\|_{C^{-\kappa}}\leq CZ,
\qquad
\|A_\varepsilon-A\|_{C^{-\kappa}}
\leq C\varepsilon^\eta Z
\tag{8}
$$

for some $\eta>0$. One may take $Z$ to dominate the $C^{-\kappa_0}$ norm of the GFF and the $C^{1-\kappa_0}$ norm of the remainder. The usual Besov mollifier estimate proves (8).

Equations (5)–(6) give uniform $\mathcal S_3$ moments and a deterministic high-output threshold $Q\leq C(1+Z)^{1/\delta}$ at which the operator norm of the tail is at most $1/2$. The [massive inverse lemma](determinant-inverse.md), applied to (3), then yields

$$
\boxed{\quad
\sup_{\varepsilon\leq1}\|(1+K(A_\varepsilon))^{-1}\|
\leq C_m(1+Z)^{1/\delta}.
\quad}
\tag{9}
$$

It also applies to every straight interpolation between two real mollified potentials, with the same enlarged $Z$. Consequently every finite inverse-power moment is bounded. This is a field-dependent threshold argument; it does not assert smallness of the nonlinear field at a fixed momentum scale.

For $K_s$ on such an interpolation, the regularized determinant derivative is

$$
\frac{d}{ds}\log\det_4(1+K_s)
=-\operatorname{Tr}\bigl[(1+K_s)^{-1}K_s^3\dot K_s\bigr].
\tag{10}
$$

Schatten Hölder and (9) bound its absolute value by $\|(1+K_s)^{-1}\|\|K_s\|_4^3\|\dot K_s\|_4$. Combining (8)–(10) with the regularized-determinant bound in determinant-inverse.md proves convergence of $\log|\det_4(1+K(A_\varepsilon))|$ in every finite $L^p$, with a positive power rate in $\varepsilon$. No independence between $\Psi$ and $B$ is used.

## The only divergent low trace

Fix the usual vector-gauge-invariant normalization of the smooth massive determinant. Its linear trace is zero. The third trace is the ordinary trace in (7). Its quadratic term is a bilinear form

$$
\mathcal Q_m(A)=\frac12\langle A,\Pi_m A\rangle,
\tag{11}
$$

where $\Pi_m$ is the free massive vacuum-polarization operator on the fixed torus. It is a pseudodifferential operator of order zero, with the usual transverse high-frequency symbol; spin-structure and toron corrections are finite fixed-geometry terms. The plane curvature symbol is computed in [pfaffian-spectrum.md](pfaffian-spectrum.md). On a torus the same local singularity is obtained by periodizing the free propagators.

Set

$$
c_\varepsilon=\mathbb E\mathcal Q_m(\Psi_\varepsilon).
$$

Then $|c_\varepsilon|\leq C_0+C_1\log(\varepsilon^{-1})$. Expanding the quadratic expression gives

$$
\mathcal Q_m(A_\varepsilon)-c_\varepsilon
=:\!\mathcal Q_m(\Psi_\varepsilon)\!:
+\langle\Psi_\varepsilon,\Pi_m B_\varepsilon\rangle
+\mathcal Q_m(B_\varepsilon).
\tag{12}
$$

The Gaussian Wick term converges in every $L^p$ with a positive power rate: the covariance of the GFF has order $-2$, so the quadratic response covariance is Hilbert–Schmidt in two dimensions. The mixed pairing is continuous because $\Pi_m B$ retains positive regularity greater than $\kappa$, while $\Psi\in C^{-\kappa}$. The last term is ordinary. Hölder's inequality and the moments in (1) give all finite moments and convergence rates for the last two terms even when $B$ depends on $\Psi$.

Thus the centered first-three-trace combination has all finite moments and a positive mollifier rate. The dominant Gaussian quadratic scalar is the only divergent subtraction in this fixed normalization. An uncanceled non-Abelian cubic term has not been hidden in it.

## Nonlinear logarithmic convergence

Let $W_{\mathrm{sm}}(A)>0$ be the smooth canonical/vectorlike adjoint-Majorana determinant relative to the free determinant in the chosen fixed box. With the quadratic term (11) and the same regularization convention, its Fredholm decomposition is

$$
\log W_{\mathrm{sm}}(A)
=\frac12\operatorname{Re}\log\det_4(1+K(A))
-\mathcal Q_m(A)+\frac16\operatorname{Re}\operatorname{Tr}K(A)^3.
\tag{13}
$$

The factor $1/2$ is the Majorana half. Equation (13) fixes the smooth determinant normalization by its first three loop terms and the regularized remainder. For fixed smooth fields it is the standard Gaussian determinant identity; the nonlinear rough limit is the statement proved next, not an assumption in (13).

Define

$$
f_\varepsilon=\log W_{\mathrm{sm}}(A_\varepsilon)+c_\varepsilon.
$$

Equations (7), (10), and (12) prove

$$
\boxed{\quad
f_\varepsilon\longrightarrow f
\text{ in every finite }L^p,
\qquad
\|f_\varepsilon-f\|_{L^p}\leq C_p\varepsilon^\eta
\quad}
\tag{14}
$$

for a possibly smaller positive $\eta$. In particular $f$ is finite almost surely. This controls the full nonlinear determinant logarithm in this regularization, rather than only its Hessian.

## Absolute upper envelope and positive moments

An absolute upper bound is available for the canonical smooth-history normalization. Divide Euclidean time into $n$ slices. The closed fermion factor is a trace of a product of unitary temporal transports and positive factors $e^{-\beta H_F(U_j)/n}$. Schatten Hölder bounds its absolute value by

$$
\prod_{j=1}^n\left[\operatorname{Tr}e^{-\beta H_F(U_j)}\right]^{1/n}.
\tag{15}
$$

In one spatial dimension every fixed spatial link field is gauge-equivalent to a free fermion Hamiltonian with one compact holonomy. The [free-holonomy calculation](free-holonomy-limit.md) bounds its vacuum-energy difference uniformly in spatial mesh at fixed $m,\beta,L$, and the massive thermal excitation product is uniformly finite. After division by the free closed factor, (15) therefore gives

$$
0<W_{\mathrm{sm}}(A)\leq C_{N,m,\beta,L}
\tag{16}
$$

for every supplied smooth history. The continuum statement uses the same smooth-background limit and normalization as (13). This is an absolute upper bound relative to the free field; it is not a lower ratio bound around an arbitrary background.

Consequently

$$
f_\varepsilon\leq C_0+C_1\log(\varepsilon^{-1}).
\tag{17}
$$

A Nelson-type tail argument now needs no Gaussian independence of $B$. For large $t$, choose $\varepsilon_t=\exp[-t/(2C_1)]$, adjusting constants if $C_1=0$. The envelope puts $f_{\varepsilon_t}\leq3t/4$. Markov's inequality and (14) give, for every finite $p$,

$$
\mathbb P(f>t)
\leq C_p t^{-p}\exp[-p\eta t/(2C_1)].
\tag{18}
$$

The same estimate is uniform in $\varepsilon$: for $\varepsilon\geq\varepsilon_t$ use (17), and for $\varepsilon<\varepsilon_t$ compare $f_\varepsilon$ with $f_{\varepsilon_t}$ using the two-cutoff version of (14). Since $p$ is arbitrary,

$$
\boxed{\quad
\sup_{\varepsilon\leq1}\mathbb E e^{s f_\varepsilon}<\infty
\quad\text{for every }s>0,
\qquad e^{f_\varepsilon}\to e^f\text{ in every finite }L^s.
\quad}
\tag{19}
$$

Combining (14) and (19) proves a finite nonlinear Jensen gap for this fixed pure-Yang–Mills representative and its mollifications:

$$
\log\mathbb E e^{f_\varepsilon}-\mathbb E f_\varepsilon
\longrightarrow\log\mathbb E e^f-\mathbb E f<\infty.
\tag{20}
$$

The fractional-weight variance estimate from determinant-inverse.md then holds uniformly for $0\leq s\leq1$ under the globally reweighted laws proportional to $e^{s f_\varepsilon}$. Negative exponential moments of the Pfaffian have not been proved or needed.

## Exact transfer to a conditional exterior

The global moment bounds do imply an annealed conditional estimate on the same fixed torus, with the correct interacting exterior marginal. Let $\mathscr E_\varepsilon$ be any sub-$\sigma$-algebra, possibly depending on the cutoff, and write

$$
W_\varepsilon=e^{f_\varepsilon},\qquad
Z_{\varepsilon,\mathscr E}
=\mathbb E[W_\varepsilon\mid\mathscr E_\varepsilon],
\qquad Z_\varepsilon=\mathbb EW_\varepsilon.
$$

The conditional pure-law Jensen gap is

$$
J_{\varepsilon,\mathscr E}
=\log Z_{\varepsilon,\mathscr E}
-\mathbb E[f_\varepsilon\mid\mathscr E_\varepsilon].
$$

The actual exterior marginal after weighting by $W_\varepsilon$ has density $Z_{\varepsilon,\mathscr E}/Z_\varepsilon$ relative to the unweighted exterior law. Denote it by $\pi_\varepsilon$. Therefore the exact identity is

$$
\mathbb E_{\pi_\varepsilon}J_{\varepsilon,\mathscr E}
=Z_\varepsilon^{-1}\mathbb E\left[
Z_{\varepsilon,\mathscr E}\log Z_{\varepsilon,\mathscr E}
-Z_{\varepsilon,\mathscr E}\mathbb E[f_\varepsilon\mid\mathscr E_\varepsilon]
\right].
$$

Using $z\log z\leq z^2$, conditional $L^2$ contraction, and Cauchy–Schwarz gives

$$
\boxed{\quad
\mathbb E_{\pi_\varepsilon}J_{\varepsilon,\mathscr E}
\leq Z_\varepsilon^{-1}
\left(\|W_\varepsilon\|_2^2
+\|W_\varepsilon\|_2\|f_\varepsilon\|_2\right).
\quad}
\tag{21}
$$

Also $Z_\varepsilon\geq\exp(\mathbb Ef_\varepsilon)$. Equations (14) and (19) thus bound (21) uniformly in the mollifier and in the choice of conditioning algebra on the fixed torus. The formula holds with the full fermion functional and retains its conditional exterior dependence. It does not replace the actual outer marginal by the marginal of a globally fractional weight.

The constant in (21) still depends on the entire torus through its global moments. It is not an exterior-volume-uniform local block bound.

## Remaining identification

Equations (14)–(20) concern the mollified coupling (1) on one fixed torus. Their constants may depend on that torus, its masses, its coupling and the chosen smooth determinant convention. The argument uses the entire smooth fermion operator, not a determinant cut at a block boundary.

Three steps remain before this can be used as the requested center-block result.

* The renormalized limit must be shown independent of the rough gauge representative and compatible with the vector gauge action. Smooth gauge invariance alone does not compare independently mollified rough representatives without a continuity argument.
* The coupled heat-kernel lattice gauge fields and the specified canonical/staggered fermion regulator must be matched to this mollifier limit, with the same scalar subtraction. The source's separate lattice rough-gauge moments and continuum decomposition do not already give that joint determinant convergence.
* Equation (21) now gives the conditional Jensen bound with the actual interacting exterior marginal on the fixed torus, for any supplied conditioning algebra. One must still identify that algebra and the resulting conditional pure law with the required center-lift bridge, and make the bound uniform when the exterior volume grows. The global norms in (21) do not provide that locality estimate.

The square theorem cited above provides a different possible approximation mechanism, but it supplies no GFF-plus-smooth remainder and no prescribed-boundary version of (1). The present nonlinear fixed-representative result therefore advances the ultraviolet fluctuation problem while leaving those three physical identifications explicit.
