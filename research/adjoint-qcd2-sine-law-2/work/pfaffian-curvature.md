# Pfaffian curvature and the missing block fluctuation bound

Date: 2026-10-29. Status: exact finite-regulator identities separate the continuous bridge fluctuation from the discrete center contribution, retain the full exterior Schur complement, and identify the Ward cancellation required by a Poincare approach. The actual free-background Pfaffian Hessian has a square-summable whitened response, making the quadratic ultraviolet cancellation quantitative. No uniform nonlinear Jensen-gap bound for the specified Pfaffian is proved here.

## The target has two parts

Use the block ensemble of center-block.md:

$$
\nu_u=\sum_z q_z\nu_{z,u},\qquad
W_\eta>0,\qquad
f=\log W_\eta,\qquad
\mu_{\eta,u}=W_\eta\nu_u/\nu_u(W_\eta).
$$

Write $Z_z(s)=\nu_{z,u}(e^{sf})$, $Z(s)=\sum_zq_zZ_z(s)$, and

$$
q_z(s)=q_zZ_z(s)/Z(s),\qquad
\nu_{s,z}=e^{sf}\nu_{z,u}/Z_z(s),\qquad
\nu_s=\sum_zq_z(s)\nu_{s,z}.
$$

At the finite regulator these are ordinary positive probability measures, including the full exterior-dependent fermion weight. The variance decomposition is exact:

$$
\operatorname{Var}_{\nu_s}f
=\sum_zq_z(s)\operatorname{Var}_{\nu_{s,z}}f
+\operatorname{Var}_{q(s)}\bigl(\nu_{s,z}(f)\bigr).
\tag{1}
$$

The corresponding reverse-entropy chain rule is even more direct. If $p_z=q_z(1)$ and $\mu_z=\nu_{1,z}$, then

$$
\boxed{\quad
J(\nu_u,W_\eta)
=D(q\Vert p)+\sum_zq_zJ(\nu_{z,u},W_\eta).
\quad}
\tag{2}
$$

Thus a within-bridge fluctuation estimate addresses only part of the required Jensen gap. The first term is exactly the change in the center distribution that the proposed confinement argument needs to control.

## A geometric obstruction to a tangent-gradient Poincare argument

For a fixed quotient boundary holonomy $u$, the fiber is the disjoint union of the constraints

$$
U_1\cdots U_n=zu,\qquad z\in Z_N.
$$

Each product fiber is diffeomorphic to $G^{n-1}$, but distinct lifted products are disconnected components of this fixed-quotient fiber. A continuous tangent vector field preserving the quotient boundary data cannot change $z$.

Consequently any Dirichlet form built only from such tangent gradients vanishes on every function $F(U)=c_z$ that is constant on each component. Unless all $c_z$ agree, its variance under $\nu_s$ is positive. No Poincare or log-Sobolev inequality controlling the full variance on $\nu_s$ can hold for that gradient form alone.

This is an obstruction in the actual block geometry, not a counterexample using an arbitrary replacement weight. It means that a successful two-scale proof must contain a discrete center jump/transport term, or separately estimate $D(q\Vert p)$ in (2). Center blindness of the microscopic adjoint links does not remove it: the conditional bridge averages of the full Pfaffian can depend on $z$, as the exact adjoint example in center-transfer.md already shows.

## What the unconditioned pure heat kernel does give

For comparison, the unconditioned product heat-kernel measure has a clean physical gradient scale. With $\partial_tP_t=\Delta P_t$ and nonnegative Ricci curvature,

$$
\begin{aligned}
\operatorname{Var}_{P_t(x,\cdot)}F
&=2\int_0^tP_s\bigl|\nabla P_{t-s}F\bigr|^2(x)\,ds\\
&\leq2tP_t(|\nabla F|^2)(x).
\end{aligned}
$$

The last step uses the heat-semigroup gradient contraction. Tensorization therefore gives

$$
\operatorname{Var}_{\prod_pK_{t_p}dU_p}F
\leq2\sum_pt_p\,\nu(|\nabla_pF|^2).
\tag{3}
$$

The associated log-Sobolev bound has $4\sum_pt_p\nu(|\nabla_pF|^2)$ on the right for $\operatorname{Ent}_\nu(F^2)$. These statements do not condition on a fixed product fiber.

At a finite regulator, bounded-perturbation comparison transfers such an inequality to $e^{sf}\nu/Z(s)$ with an oscillation factor at most $e^{s\operatorname{osc}f}$. The common scalar in $f$ cancels from this factor, but nothing established here bounds its remaining oscillation uniformly under refinement. A mass gap of the fermion matrix alone does not give that bound.

A new relevant primary result is [Piazza–Shen, arXiv:2610.35286v1, Theorem 1.1](https://arxiv.org/pdf/2610.35286v1). It proves a volume-uniform log-Sobolev inequality for the **pure** two-dimensional SU($N$) Wilson measure at every fixed inverse coupling. Its constant depends on that coupling. The proof's block disintegration in §3 uses conditional independence and exact group convolution. It neither includes a Pfaffian tilt nor supplies a continuum-uniform constant as the inverse coupling grows. It is useful structural precedent, not the missing inequality for (1).

## Exact closed-Pfaffian derivative

Let $D(U)$ be a finite fermion matrix with the canonically positive Majorana orientation and

$$
f(U)=\tfrac12\operatorname{Re}\operatorname{Tr}\log D(U).
$$

For a smooth finite-regulator variation $X$, set $R=D^{-1}$. Then

$$
Xf=\tfrac12\operatorname{Re}\operatorname{Tr}(R\,XD),
$$

and

$$
\boxed{\quad
X^2f=\tfrac12\operatorname{Re}\operatorname{Tr}
\left[R\,X^2D-R(XD)R(XD)\right].\quad}
\tag{4}
$$

The first term is the contact/second-vertex term. It cannot be discarded for a link-valued regulator or a nonlinear plaquette flow.

For a pure gauge variation $D_s=e^{s\Omega}De^{-s\Omega}$,

$$
XD=[\Omega,D],\qquad X^2D=[\Omega,[\Omega,D]].
$$

Cyclicity of the finite trace gives

$$
Xf=0,\qquad
\operatorname{Tr}\left[R[\Omega,[\Omega,D]]
-R[\Omega,D]R[\Omega,D]\right]=0.
\tag{5}
$$

This is the exact regulator Ward cancellation. A rank or Schatten estimate of the two terms separately loses it. It also explains why the largest-singular-value resolvent estimate $\|R\|\leq m^{-1}$ does not automatically give a useful continuum curvature estimate.

For the desired variance, the score is the full $Xf$ in (4), projected onto the relevant non-gauge directions. The finite matrix identity alone does not prove that its weighted square is uniformly integrable under the fractional Pfaffian measures.

## Exterior Schur complement retained

Split the finite fermion space into block interior and exterior:

$$
D=\begin{pmatrix}A&B\\ C&E\end{pmatrix},
\qquad K=A-BE^{-1}C.
$$

When the exterior links are fixed, their determinant factor is constant in the block. The actual varying logarithm is therefore $\tfrac12\operatorname{Re}\log\det K$, not the isolated $A$ determinant. If $XE=0$,

$$
XK=XA-(XB)E^{-1}C-BE^{-1}(XC),
$$

and

$$
X^2K=X^2A-(X^2B)E^{-1}C
-2(XB)E^{-1}(XC)-BE^{-1}(X^2C).
\tag{6}
$$

The boundary derivatives in (6) enter (4) with $D$ replaced by $K$. In particular, even a purely local link variation can probe the exterior through $E^{-1}$.

Accretivity is retained by the Schur complement. If $\operatorname{Re}D\geq m$ and $E$ is the corresponding compression, take $v=-E^{-1}Cu$. Then

$$
\operatorname{Re}\langle u,Ku\rangle
=\operatorname{Re}\left\langle\binom uv,D\binom uv\right\rangle
\geq m(\|u\|^2+\|v\|^2)\geq m\|u\|^2.
\tag{7}
$$

Thus $\|K^{-1}\|\leq m^{-1}$, and $K^{-1}$ is the interior block of the full inverse. This is a genuine all-exterior finite-regulator bound. It still does not control the traces in (4), whose effective boundary rank grows with the regulator. The spatial resolvent locality in determinant-seam.md remains useful only after those trace structures and contact terms are retained.

## An actual finite Gaussian curvature warning

The exact complex-adjoint Gaussian trace at SU(2) is

$$
W_x(\theta)=(1+x)(1+2x\cos\theta+x^2),\qquad0<x<1.
$$

Its logarithm has

$$
f_x''(0)=-\frac{2x}{(1+x)^2},
\qquad
f_x''(\pi)=\frac{2x}{(1-x)^2}.
\tag{8}
$$

Thus a positive massive fermion factor is not globally log-concave in a compact gauge coordinate. At $x=e^{-m\tau}$, the second value grows as $2/(m\tau)^2$ as the elementary time interval shrinks. A uniform favorable Bakry–Emery curvature cannot be inferred from positivity and the mass alone.

This trace is a concrete fermionic factor, not an arbitrary test weight. It does not disprove a fixed-physical-block estimate for the full field. In particular, the canonical trace is not a product of independently normalized factors (8) at every time step. Its significance is that any curvature proof must use the full block and its cancellations rather than an elementary-factor convexity claim.

## The free-background Hessian is square summable

There is a positive ultraviolet result for the actual determinant response at zero background. Use a gauge-invariant continuum regulator for a massive adjoint Majorana on the plane. The color trace is $T(\mathrm{Adj})=N$, and the Majorana loop is half a Dirac loop. Feynman parametrization of the transverse two-point loop gives

$$
-\log W[A]\big|_{A^2}
=\frac{N}{4\pi}\sum_a\int\frac{d^2p}{(2\pi)^2}
|F_{12}^a(p)|^2 R_m(p^2),
$$

where

$$
R_m(\lambda)=\int_0^1
\frac{x(1-x)}{m^2+x(1-x)\lambda}\,dx.
\tag{9}
$$

The transverse structure follows from (5), with the regulator contact term retained before its removal. The Abelian Dirac polarization used here is also given in [Dalmazi–de Souza Dutra–Hott, hep-th/9912269, equations (2)–(4)](https://arxiv.org/html/hep-th/9912269v1#S2); the displayed group and Majorana factors are the conversion to this problem. This is the exact second derivative at the free background, not a quadratic formula for the full non-Abelian determinant.

The response has the useful bound

$$
\boxed{\quad 0\leq R_m(\lambda)\leq\frac1{\lambda+6m^2}.\quad}
\tag{10}
$$

To prove it, the function $a\mapsto a/(m^2+\lambda a)$ is concave for $a\geq0$, and $\int_0^1x(1-x)dx=1/6$. Jensen's inequality gives (10), including its value at $\lambda=0$.

For a spectral quadratic comparison induced by (9) on a fixed compact region, write $F=gX$ in an orthonormal Laplacian basis, so the comparison gauge Gaussian has unit covariance in $X$. This does not identify finite-volume boundary-image terms of the actual fermion loop. The comparison log-weight is $-\tfrac12\sum_j a_jX_j^2$ with

$$
a_j=\frac{Ng^2}{2\pi}R_m(\lambda_j).
$$

For any spectral cutoff $P_\Lambda$,

$$
\sum_{j\leq\Lambda}a_j^2
\leq C_Ng^4\operatorname{Tr}(-\Delta+6m^2)^{-2}<\infty
\tag{11}
$$

in two dimensions, uniformly as the cutoff is removed on a fixed region. Consequently the quadratic approximation has

$$
J_{\mathrm{quadratic},\Lambda}\leq\tfrac14\sum_{j\leq\Lambda}a_j^2.
\tag{12}
$$

This attaches the square-summable-response mechanism in center-block.md to the actual free-background Pfaffian Hessian. The potentially divergent first trace has canceled in (12). The calculation does not control higher derivatives on rough non-Abelian fields, center bridge sectors, or the exterior Schur term. Nor is (11) a proved uniform estimate for the full staggered/Wilson regulator under its interacting gauge measure.

## Fractional tilt and the exterior marginal

There is one further distinction when attempting to import a global log-Sobolev inequality. Let $\pi_1$ be the actual retained-exterior marginal at full fermion weight, as in center-block.md. Its annealed target is

$$
\int\pi_1(d\eta\,du)\int_0^1(1-s)
\operatorname{Var}_{\nu_{s,\eta,u}}f_{\eta}\,ds.
\tag{13}
$$

A global ensemble reweighted by $W^s$ generally has a different exterior marginal $\pi_s$. A variance estimate averaged under $\pi_s$ therefore does not immediately bound (13). Their Radon–Nikodym ratio contains the exterior-dependent conditional normalizations $Z_{\eta,u}(1)/Z_{\eta,u}(s)$. Controlling that ratio is another moment/Schur-complement estimate, not a scalar vacuum subtraction.

This does not rule out a global concentration proof. It specifies the measure under which the proof must close, and prevents silently changing the annealed exterior law during interpolation.

## Next rigorous target

A Poincare-based proof would need all of the following data in one compatible measure and boundary convention:

* a within-component estimate for the fractional Pfaffian bridge measures, with a refinement-uniform weighted score moment for the full expression (4)/(6);
* a discrete center transport or a separate bound for the center entropy in (2);
* control of the retained exterior marginal when applying the fractional interpolation.

The finite Ward and Schur identities above are exact inputs. The free-background result (10)–(12) shows that ultraviolet square summability is plausible at the correct centered level. The present analysis does not supply the nonlinear uniform moment needed for the actual $J$, and it gives no positive string-tension conclusion.
