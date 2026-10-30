# Gaussian current path and a local entropy criterion

Date: 2026-10-29. Status: exact finite-CAR path and trace identities, together with a conditional fixed-time criterion for a nonzero mass Gram density. The criterion retains the exterior in its normalization and avoids a modular bound on individual infinite-time trajectories. Its required endpoint control and local tilted-entropy estimate are not proved for the physical current Hamiltonian. No positive bulk coefficient follows yet.

## The Gaussian path representation

Use a finite current-mode cutoff and a regular holonomy domain first; finite CAR matrices can be used for the algebraic calculation. Before splitting electric commutator squares into killing and jumps, the current Hamiltonian has the schematic form

$$
H=K_{\mathrm{rad}}+\{h_{\mathrm f}(h),\cdot\}
+\frac12\sum_j\kappa_j(h)\operatorname{ad}_{B_j}^2+c(h),
\qquad \kappa_j(h)>0.
\tag{1}
$$

Here $h_{\mathrm f}$ and every Hermitian current quadrature $B_j$ are quadratic in Majoranas; scalar and linear-current normal-ordering terms can be included in $h_{\mathrm f}$ and $c$. Adjoint-paired complex currents are resolved into Hermitian quadratures. The normal-ordered one-chiral killing operator of [current-cone.md](current-cone.md) also contains $J^\dagger J$ and is generally quartic in fermions. That latter split must not be used to claim Gaussian trajectories.

Each factor of the Trotter product for (1) has a positive Gaussian realization:

$$
e^{-t\{h_{\mathrm f},\cdot\}}(Z)=e^{-th_{\mathrm f}}Ze^{-th_{\mathrm f}},
\qquad
e^{-t\kappa\operatorname{ad}_B^2/2}(Z)
=\mathbb E\bigl[e^{i\sqrt{\kappa}W_tB}Ze^{-i\sqrt{\kappa}W_tB}\bigr].
\tag{2}
$$

The rotor supplies a positive heat-path kernel, including killed paths on the regular domain. Thus finite products are positive averages of $V_\omega ZV_\omega^\dagger$, with $V_\omega$ a product of quadratic Gaussian operators. Starting with a positive Gaussian seed gives positive Gaussian endpoints. Positive scalar path weights include the common normal-ordering conversion; dropping them would change the model and its large-circle normalization.

At a fixed current cutoff, the current unitaries act on the full Ramond Fock space as implementable quadratic transformations, and (2) follows from the spectral theorem on its Hilbert–Schmidt space. The established current-form limits identify these semigroups with the physical current semigroup after retaining the same scalar conversion. Consequently Gaussian-mixture statements can be passed as statements about limits of positive operator integrals. This does not, by itself, construct a cutoff-independent probability measure on individual continuum Gaussian paths: the common scalar and the individual path normalizations can diverge. Finite CAR calculations below are algebraic identities; their use in the continuum requires the displayed estimates uniformly in the approximation, rather than an assumption that an arbitrary finite CAR truncation already has the required form convergence.

Gauss averaging, when needed, is a positive average of quadratic gauge conjugations. The full Ramond CAR realization is useful here. Lifting a scalar current amplitude by the identity on its chiral multiplicity makes the normalized full-fermion Gram pairing a fixed sum of current-intertwiner pairings. The Clifford trace removes the unequal intertwiner indices. This supplies the summed scalar-current target in [mass-saturation.md](mass-saturation.md), not a lower bound in every separate higher-rank intertwiner direction.

## An exact two-path kernel

Let $\{\gamma_i,\gamma_j\}=2\delta_{ij}$, and let $u$ be a real unit vector, so $U=\gamma(u)$ is a Hermitian unitary. Write two faithful positive Gaussian operators as

$$
Y_\omega=c_\omega e^{-H_{A_\omega}},
\qquad H_A=\frac i4\gamma^TA\gamma,
\qquad A^T=-A\ \text{real},
\qquad R_\omega=e^{iA_\omega}.
\tag{3}
$$

The matrix $R_\omega$ is positive Hermitian and complex orthogonal. Direct CAR commutation gives $[H_A,\gamma]=-iA\gamma$, hence $Y\gamma Y^{-1}=R\gamma$.

For $Z=Y_\omega Y_\nu$, its conjugation matrix is $R_Z=R_\nu R_\omega$. Define

$$
F_{ij}=\frac{\operatorname{Tr}(Z\gamma_i\gamma_j)}{\operatorname{Tr}Z}.
$$

Cyclicity and the CAR give $F=R_ZF^T=R_Z(2I-F)$, and therefore $F=2R_Z(I+R_Z)^{-1}$. Moving $Y_\nu$ past the first insertion proves

$$
\boxed{
r_{\omega\nu}(u):=
\frac{\operatorname{Tr}(Y_\omega UY_\nu U)}{\operatorname{Tr}(Y_\omega Y_\nu)}
=2u^T(R_\omega^{-1}+R_\nu)^{-1}u.
}
\tag{4}
$$

This proof uses only the finite CAR and the trace. It also applies to an odd-dimensional irreducible Clifford representation; an artificial parity-complete doubling is unnecessary for (4). In odd dimension $A$ has a zero eigenvalue, giving a unit-affinity direction for a single Gaussian endpoint. The direction can depend on the endpoint and on the circle size.

In particular,

$$
r_{\omega\omega}(u)=u^T\operatorname{sech}(iA_\omega)u.
\tag{5}
$$

Scalar Gaussian normalizations cancel from (4), but they do not disappear from the probability law used to average it.

## The pair law retains the exterior

Suppose $X=\int Y_\omega\,d\mu(\omega)$ is a positive Hilbert–Schmidt operator. Set

$$
d\pi(\omega,\nu)=
\frac{\operatorname{Tr}(Y_\omega Y_\nu)}{\operatorname{Tr}X^2}
\,d\mu(\omega)d\mu(\nu).
\tag{6}
$$

This is a positive symmetric probability measure, and

$$
\frac{G_X(U)}{\operatorname{Tr}X^2}
=\mathbb E_\pi r_{\omega\nu}(u),
\qquad G_X(U)=\operatorname{Tr}(XUXU).
\tag{7}
$$

For holonomy fields, insert the integral $\int J(h)\,dh$ in the numerator and denominator of (6), pairing only endpoints at the same $h$. All statements then hold with that enlarged probability space. No partial trace over the exterior has been taken.

An explicit sufficient estimate follows from matrix Cauchy–Schwarz. Put

$$
C_\omega(u)=u^T\cosh(iA_\omega)u.
$$

Because the odd part of $e^{iA}$ has zero real quadratic form,

$$
r_{\omega\nu}(u)\geq\frac{2}{C_\omega(u)+C_\nu(u)}.
$$

Symmetry of $\pi$ and Jensen's inequality therefore give

$$
\boxed{
\mathbb E_\pi C_\omega(u)\leq C
\quad\Longrightarrow\quad
\frac{G_X(U)}{\operatorname{Tr}X^2}\geq C^{-1}.
}
\tag{8}
$$

For $r$ orthonormal real directions $u_a$, the averaged hypothesis $\mathbb E_\pi\sum_a C_\omega(u_a)\leq Cr$ similarly gives $\sum_aG_X(\gamma(u_a))/\operatorname{Tr}X^2\geq r/C$. A physical band containing $r\asymp gL$ directions would therefore have a positive density, with the fixed Majorana and intertwiner normalization restored.

Equation (8) is an overlap-weighted modular-cosh bound. A free-energy bound on $X^2$ is not this estimate. Moreover, positive imaginary-time Gaussian trajectories can approach pure states as the projection time grows. Their nonzero modular eigenvalues then diverge, even when their mixture has a faithful limit. Requiring (8) uniformly along the entire projection time can thus be unnecessarily strong.

## A fixed-time relative-path criterion

There is an alternative which does not bound the absolute modular matrix. It applies to any positive endpoint mixture, including a finite time window acting on a non-Gaussian positive input.

Assume a measurable change of paths $T$ realizes

$$
Y_{T\omega}=UY_\omega U,
\qquad
r_T=\frac{d(T_*\mu)}{d\mu}.
\tag{9}
$$

Any scalar discrepancy in the first relation must be included in the transformed measure. Then

$$
UXU=\int r_T(\nu)Y_\nu\,d\mu(\nu),
\qquad
\boxed{
\frac{G_X(U)}{\operatorname{Tr}X^2}
=\mathbb E_\pi r_T(\nu).
}
\tag{10}
$$

In particular, an almost-everywhere lower bound $r_T\geq c$ gives $UXU\geq cX$. The weaker entropy condition suffices for the Gram form:

$$
\boxed{
\mathbb E_\pi[-\log r_T(\nu)]\leq C
\quad\Longrightarrow\quad
\frac{G_X(U)}{\operatorname{Tr}X^2}\geq e^{-C}.
}
\tag{11}
$$

This is Jensen's inequality applied to (10). It uses the pair-overlap marginal of the controlled path, not the untilted noise law.

For a normalized exact current ground $X_L$, the finite-window identity is

$$
X_L=e^{tE_*(L)}e^{-tH_L}X_L.
\tag{12}
$$

Its positive path representation retains $X_L$ as the input and the full exterior in (6). A bound in (11) for $t\asymp g^{-1}$ would therefore yield a uniform physical-width Gram bound without an error $e^{-cL}$. Alternatively, use Gaussian seed approximations to (12), apply the estimate to their two-path law with the earlier trajectory retained, and pass to the ground limit after establishing uniformity. The final window alone need not turn the ground input into a Gaussian operator.

## A precise local noise estimate that would suffice

Suppose the endpoint transformation in (9) is obtained by a Cameron–Martin shift of a selected local Gaussian noise, with action

$$
\mathcal A=\int_0^t|a(s)|^2\,ds,
$$

and the logarithm of its density has the form

$$
\log r_T=\int_0^t a(s)\,dW_s-\frac{\mathcal A}{2}+\Delta.
\tag{13}
$$

The sign of the stochastic integral can be reversed without changing the following bound. Let $Q$ be the marginal of the pair law (6) on this local noise, and $P$ its Gaussian reference law. Assume

$$
D(Q\|P)\leq D_0,
\qquad
\mathbb E_\pi|\Delta|\leq B.
\tag{14}
$$

For $Z=\int a\,dW$, the Gaussian exponential moment is $\log\mathbb E_Pe^{\lambda Z}=\lambda^2\mathcal A/2$. The elementary entropy inequality $\lambda\mathbb E_QZ\leq D(Q\|P)+\log\mathbb E_Pe^{\lambda Z}$, applied with both signs and optimized over $\lambda$, gives

$$
|\mathbb E_QZ|\leq\sqrt{2\mathcal A D_0}.
$$

Equations (11)–(14) prove the conditional estimate

$$
\boxed{
\frac{G_{X_L}(U)}{\|X_L\|_2^2}
\geq\exp\left[-\frac{\mathcal A}{2}
-\sqrt{2\mathcal A D_0}-B\right].
}
\tag{15}
$$

Every constant can concern a fixed spatial cell and a fixed physical time. A global path relative entropy, which may be extensive, would not suffice. Likewise a bounded unweighted Cameron–Martin action alone does not control (14): the current ground and the exterior alter the noise law through the overlap factor in (6). Current extraction in [current-refresh.md](current-refresh.md) does give local noise directions with rate of order $g$, but neither the endpoint identity (9) nor the local tilted-entropy bound (14) follows from that extraction.

## Why endpoint control is a real requirement

There are two elementary restrictions on an attempted universal construction of (9).

First, on an even finite CAR algebra every quadratic trajectory commutes with total parity. An input supported in one parity block remains there under every positive Gaussian path mixture. Its Gram form for every odd $U$ is zero. Faithful Gaussian inputs approaching a pure state in that block rule out an input-independent positive constant even if one insists on faithful inputs. The odd irreducible Ramond Clifford factor avoids this particular two-block obstruction, but supplies no uniform control cost by itself.

Second, conjugation by a single Majorana is the orthogonal transformation

$$
U\gamma(v)U=\gamma\bigl((2uu^T-I)v\bigr).
\tag{16}
$$

In odd dimension this is a proper rotation, so an unrestricted finite spin group can implement it. It reverses every direction perpendicular to $u$, however. For a packet supported in one interval it acts as minus the identity on all fermion tests outside that interval. A word of equal-time current gauge unitaries acts instead by pointwise adjoint rotations. No adjoint group element acts as minus the identity on a non-Abelian simple Lie algebra, since preservation of the Lie bracket would require both $[X,Y]$ and $-[X,Y]$ to agree. Thus a local equal-time gauge-noise shift is not automatically the endpoint transformation (16). Kinetic propagation and a more general change of trajectories must be analyzed if they are to overcome this restricted obstruction.

Even for an endpoint unitary that is an allowed current rotation, inserting it at the final time is not automatically a change of Brownian paths with bounded density. Moving it through the free quadratic killing conjugates $h_{\mathrm f}$. The changed drift, scalar weight and holonomy condition must all be retained in (9) and (13).

## Exact-ground normalization for a genuine bounded subchannel

A useful independent observation identifies the normalization needed by a future local path event. Suppose a self-adjoint bounded CP map $\Phi$ is an actual removable jump subchannel, so that $H'=H+\Phi$ also has a cone-preserving semigroup and the Dyson expansion gives $e^{-tH}X\geq e^{-tH'}X$ for positive $X$. If $HX=EX$, $X\geq0$ and $\|X\|_2=1$, put $Y=e^{tE}e^{-tH'}X$. Then

$$
X\geq Y\geq0,
\qquad
\boxed{\|Y\|_2\geq e^{-t\|\Phi\|_{2\to2}}.}
\tag{17}
$$

Indeed, spectral Jensen gives $\langle X,e^{-t(H'-E)}X\rangle\geq e^{-t\langle X,\Phi X\rangle}\geq e^{-t\|\Phi\|}$, and Cauchy–Schwarz bounds this overlap by $\|Y\|_2$. There is no extensive ground-energy error. If a local refresh could be retained below $Y$, this would be the needed return-norm bound.

The hypothesis that $\Phi$ is an actual removable subchannel matters. At finite dimension, $\operatorname{Ad}_J-\operatorname{Ad}_B$ is CP only if the vectorized $B$ is proportional to the vectorized $J$; this follows from the rank-one Choi matrix. For several currents a dominated Kraus operator must lie in their Kraus span. A finite-mode compression of a multiplication current generally fails that condition, as detailed in current-refresh.md. Equation (17) therefore does not justify discarding its signed leakage and exterior cross terms.

The concrete new target is (9) and (14) for a fixed physical window, or a genuine removable local channel to which (17) applies. Equations (4), (11), and (15) specify how such information would imply a local mass Gram bound while preserving its exterior normalization. The existing finite-circle faithfulness and physical energy estimates do not yet provide those hypotheses, and the separate passage from a finite-circle lower bound to the bulk tangent coefficient remains necessary.
