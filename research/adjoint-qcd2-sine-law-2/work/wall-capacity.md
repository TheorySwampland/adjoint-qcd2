# Weyl-wall capacity and radial compactness

Date: 2026-10-29. Status: a direct analytic lemma for every fixed rank, derived below. It removes a wall-domain obstacle from a possible continuum-convergence proof. It does not establish convergence of the regulator, its center transition, or the thermodynamic limit.

## Setting

Let $A$ be the open Weyl alcove of $\mathrm{SU}(N)$ in its Euclidean Cartan space, with the metric used for the radial kinetic energy. Write

$$
J(h)=\delta(h)^2,
\qquad
\delta(h)=\prod_{\alpha>0}2\sin\frac{\alpha(h)}2>0,
\qquad h\in A.
$$

An overall positive normalization of $J$ is irrelevant. For each affine face $F$ let $t_F(h)$ be its inward Euclidean distance. The closed alcove is compact, and one factor of $\delta$ vanishes linearly at each face. Consequently

$$
J(h)\leq C_F t_F(h)^2
\tag{1}
$$

throughout the closed alcove. This upper bound remains valid near intersections of faces, where the remaining vanishing factors only decrease $J$.

Let $\mathscr H$ be a separable complex Hilbert space and consider sections $u:A\to\mathscr H$. The maximal weighted radial Sobolev space is

$$
\mathscr W=
\left\{u\in H^1_{\mathrm{loc}}(A;\mathscr H):
\int_A J(h)\bigl(\|u(h)\|^2+\|\nabla u(h)\|^2\bigr)\,dh<\infty\right\}.
$$

Suppose also that $b_h$ is a measurable field of nonnegative closed fiber quadratic forms. It may contain the free excitation form and all positive soft Coulomb forms, including their inverse-square wall denominators. Define

$$
q[u]=\int_A J(h)\left(\|\nabla u(h)\|^2+b_h[u(h)]\right)\,dh
\tag{2}
$$

on the intersection of $\mathscr W$ with its finite-$b$ domain. The assertion below concerns this intersection. It does not assume that the soft terms are bounded relative to the radial or free form.

## Interior support is a form core

**Lemma.** Sections in the domain of (2) whose support has positive distance from every wall are dense in the full domain in the norm $\bigl(q[u]+\|u\|_{L^2(Jdh)}^2\bigr)^{1/2}$.

This is a statement about support, not an automatic assertion that a particular finite-Fock or smooth test class is a core of every possible field $b_h$.

**Proof.** First remove any pointwise amplitude divergence. Set

$$
u_R(h)=u(h)\min\left(1,\frac R{\|u(h)\|}\right),
$$

where the multiplier is one at $u=0$. Radial projection onto the radius-$R$ Hilbert ball is a Lipschitz contraction. The Sobolev chain rule shows that $u_R\in\mathscr W$, $\|\nabla u_R\|\leq\|\nabla u\|$ almost everywhere, and $u_R\to u$ in the weighted radial Sobolev norm. For example, the derivative of $u-u_R$ vanishes where $\|u\|<R$ and is bounded in norm by $2\|\nabla u\|$ elsewhere; dominated convergence applies.

At every point, $u-u_R$ is a scalar multiple $a_R(h)u(h)$ with $0\leq a_R\leq1$ and $a_R\to0$. The linearity of the fiber form domain and quadratic homogeneity give

$$
b_h[u-u_R]=a_R(h)^2b_h[u].
$$

Dominated convergence therefore proves $u_R\to u$ in the full form norm. No commutation of $b_h$ with an internal finite-rank projection is needed.

Choose a smooth scalar function $\eta$ which is zero on $(-\infty,1]$, one on $[2,\infty)$, and lies in $[0,1]$. Define

$$
\chi_\varepsilon(h)=\prod_F\eta\!\left(\frac{t_F(h)}\varepsilon\right).
\tag{3}
$$

It has interior support and tends pointwise to one on $A$. With a constant depending only on the fixed alcove,

$$
\int_A J|\nabla\chi_\varepsilon|^2\,dh
\leq
\frac C{\varepsilon^2}\sum_F
\int_{\{\varepsilon<t_F<2\varepsilon\}}t_F^2\,dh
\leq C'\varepsilon.
\tag{4}
$$

The final bound follows by slicing the bounded polytope parallel to each face. Face intersections do not require a separate estimate.

For fixed $R$, the only derivative error not directly handled by dominated convergence is bounded by

$$
\int_A J\|u_R\|^2|\nabla\chi_\varepsilon|^2\,dh
\leq C'R^2\varepsilon\longrightarrow0.
$$

The $L^2$ error, the term $(1-\chi_\varepsilon)\nabla u_R$, and the positive fiber-form error all tend to zero by dominated convergence. Thus $\chi_\varepsilon u_R\to u_R$ in form norm as $\varepsilon\downarrow0$. Taking $R\to\infty$ and then a diagonal sequence of $\varepsilon$ proves the lemma. $\square$

Equation (4) is the concrete zero-capacity estimate. Its use after amplitude clipping is essential: a bound on the capacity of the wall alone would not justify multiplying every unbounded finite-energy section by an arbitrary fixed cutoff sequence.

## Sector and connection

The center action on an $\mathrm{SU}(N)$ alcove is an affine isometry which permutes the affine faces. Using the same function $\eta$, the same $\varepsilon$, and Euclidean face distances in (3) makes $\chi_\varepsilon$ invariant under that action. Radial amplitude clipping also commutes with every unitary fiber map. Therefore the approximation preserves any already-defined center-sector condition, as well as residual torus invariance. It does not construct that center action or prove that the finite-cutoff and continuum center actions agree.

The lemma also applies to the massive dressed radial derivative used in the earlier work. It is enough to have a common positive fiber form $e_h$ and a connection coefficient satisfying

$$
\|\mathcal A(h)v\|^2\leq C\bigl(e_h[v]+\|v\|^2\bigr)
\tag{5}
$$

uniformly on the alcove. Then the domain and norm obtained from

$$
\|\nabla u\|^2+e_h[u]
\quad\hbox{and}\quad
\|(\nabla+\mathcal A)u\|^2+e_h[u]
$$

are equivalent after adding a sufficiently large multiple of the $L^2$ norm. The preceding approximation in the plain derivative and $e_h$ norm therefore also converges in the connection norm. Additional positive soft forms are carried along by the same dominated-convergence argument. This avoids assuming regularity of an infinite-dimensional connection beyond the explicit bound (5).

If one starts directly with a metric connection having the usual Sobolev chain rule for radial fiber contractions, the same proof can instead be made covariantly. The formulation through (5) is sufficient for the massive-quasiparticle construction and has a transparent hypothesis.

## Exact radial transform

The Weyl denominator is a Dirichlet eigenfunction on the alcove:

$$
-\Delta\delta=\kappa\delta,
\qquad \kappa=\|\rho\|^2,
\qquad \rho=\frac12\sum_{\alpha>0}\alpha.
\tag{6}
$$

Here the norm is dual to the chosen Cartan metric. For $\mathrm{SU}(N)$ this follows directly from the Vandermonde expression: up to a nonzero constant, $\delta$ is $\det(e^{i\rho_a h_b})$, with $\rho_a=(N+1-2a)/2$ and $\sum_bh_b=0$. Every term has frequency a permutation of $\rho$, hence the same Laplacian eigenvalue. In the convention where roots have squared length two, $\kappa=N(N^2-1)/12$.

For an interior-supported smooth Hilbert-valued section, integration by parts gives

$$
\int_A\|\nabla(\delta u)\|^2\,dh
=\int_AJ\|\nabla u\|^2\,dh
+\kappa\int_AJ\|u\|^2\,dh.
\tag{7}
$$

Applying the support-core lemma to the radial form alone, followed by ordinary interior mollification, extends (7) to every $u\in\mathscr W$. In particular,

$$
u\longmapsto\phi=\delta u
$$

is a unitary map from $L^2(A,Jdh;\mathscr H)$ to $L^2(A,dh;\mathscr H)$ and maps $\mathscr W$ exactly onto $H_0^1(A;\mathscr H)$. For the converse, approximate any $\phi\in H_0^1$ by compactly supported smooth $\phi_n$, put $u_n=\phi_n/\delta$, and use (7) to obtain a Cauchy sequence in the weighted Sobolev norm. Its $L^2$ limit is $\phi/\delta$ and its local weak derivative is the weighted Sobolev limit.

Thus the vanishing trace of $\phi$ is a consequence of the inherited radial form. It is not an independent Dirichlet condition imposed on $u$. For example, a constant scalar $u$ is allowed.

## Hardy estimate and wall intersection

Let $d(h)=\operatorname{dist}(h,\partial A)$. Convexity of the alcove implies the standard Hardy estimate, which has a short direct proof here:

$$
\int_A\frac{\|\phi\|^2}{d^2}\,dh
\leq4\int_A\|\nabla\phi\|^2\,dh,
\qquad \phi\in H_0^1(A;\mathscr H).
\tag{8}
$$

Indeed $d$ is the minimum of the affine inward face distances, hence is concave, $|\nabla d|=1$ almost everywhere, and $\Delta d\leq0$ distributionally. For interior test functions, integration against $X=\nabla d/d$ gives

$$
\int\frac{\|\phi\|^2}{d^2}
\leq-\int\|\phi\|^2\operatorname{div}X
=2\operatorname{Re}\int\langle\phi,X\cdot\nabla\phi\rangle
\leq2\left(\int\frac{\|\phi\|^2}{d^2}\right)^{1/2}
\left(\int\|\nabla\phi\|^2\right)^{1/2}.
$$

One can regularize the concave function $d$ on the compact support to justify the distributional step. Density extends the inequality to $H_0^1$. Combining (7) and (8) gives

$$
\boxed{\displaystyle
\int_A J\frac{\|u\|^2}{d^2}\,dh
\leq4\left[\int_AJ\|\nabla u\|^2\,dh
+\kappa\int_AJ\|u\|^2\,dh\right].}
\tag{9}
$$

This controls approach to every wall and every intersection at once. Since $d\leq t_F$, the same right side bounds the integral with $t_F^{-2}$ for each individual face. It does not bound a Coulomb term with an unbounded charge inserted into $u$; that term remains part of $b_h$ unless a separate charge estimate is available.

For $\mathrm{SU}(2)$ in the coordinate $0<x<1$ with $J(x)=\sin^2(\pi x)$, the transform is $\phi(x)=\sin(\pi x)u(x)$ and (7) reads

$$
\int_0^1|\phi'|^2dx
=\int_0^1\sin^2(\pi x)|u'|^2dx
+\pi^2\int_0^1\sin^2(\pi x)|u|^2dx.
$$

Both endpoints have zero weighted form capacity. Their absence from an interior-supported approximation therefore does not discard the constant radial mode or impose a pointwise wall value on the original section.

## Compactness consequence

Let $E\geq0$ be a fixed fiber operator with compact resolvent. A family satisfying

$$
\int_AJ\left(\|u\|^2+\|\nabla u\|^2+\langle u,Eu\rangle\right)dh\leq C
\tag{10}
$$

is relatively compact in $L^2(A,Jdh;\mathscr H)$. Under $\phi=\delta u$, equation (7) converts (10) to a uniform $H_0^1$ bound plus the integrated $E$ bound. If $P_R=\mathbf1_{[0,R]}(E)$, then

$$
\|(1-P_R)\phi\|_{L^2}^2\leq R^{-1}\int_A\langle\phi,E\phi\rangle dh.
$$

The range of $P_R$ is finite-dimensional; Rellich compactness on the bounded alcove applies to $P_R\phi$. First choose large $R$, then extract subsequences in its finite-dimensional fiber. The tail bound proves the claim. Extra positive Coulomb terms only restrict this compact set. A coercive bound by a covariant derivative and $E$ also suffices if it implies (10), for example through (5).

## Consequence for a continuum proof

The lemma separates two formerly entangled issues.

1. For recovery sequences, one may first approximate the limiting form-domain section by one supported strictly inside the alcove, then use local cutoff convergence there. No estimate obtained by dividing an imperfect cutoff charge intertwiner by the distance to a wall is needed for this route.
2. For a lower bound, retain the soft Coulomb terms as positive forms. Prove lower semicontinuity on compact subsets of the regular interior and exhaust the alcove. Positivity permits monotone exhaustion; (10) supplies global strong compactness when the required coercive estimate has been established.

These observations remove a need to prove uniform relative convergence of singular wall operators on all finite-cutoff states. They do not replace local current convergence, scalar-subtraction convergence, a coercive bound, or convergence of the center transition. Nor does the support-core lemma alone guarantee that a chosen smooth finite-particle class is a core of the full interior interaction. Those are the remaining analytic tasks in the proposed application.

The previous unit's [wall comparison](../../adjoint-qcd2-sine-law/work/wall-form.md) correctly warns that a band-edge intertwining error cannot simply be divided by a wall distance. The present argument uses a different route: remove the walls for recovery, and retain their positive singular forms for the lower bound. It is compatible with the positive-mass connection and tail estimates in [the Coulomb-form note](../../adjoint-qcd2-sine-law/work/coulomb-form.md), subject to their stated hypotheses.
