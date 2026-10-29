# Sign obstruction in the staggered Euclidean representation

The natural Gauss-projected Trotter representation of the exact staggered Hamiltonian has a fermionic weight that is negative on some gauge histories for every $N\geq2$, including the range $0<ma<1$. The obstruction is analytic and persists for every even site count $M$. It comes from independent temporal gauge transport at the two staggered sites of a fermion cell.

This disproves pointwise positivity of that particular fermionic integrand. It does not show that the gauge-integrated twisted trace $W_b=\operatorname{Tr}(U^b e^{-\beta H})$ is negative. A regrouping or reflection-positivity argument could still prove $W_b\geq0$. Therefore the [neutral-sector ordering criterion](sector-positivity.md) remains conditional for the exact regulator.

## Gauge projection and the fermionic weight

Let $G_F(v)$ implement the on-site gauge transformations $v=(v_0,\ldots,v_{M-1})$ on the fermion Hilbert space, and let $G_B(v)$ act on the link Hilbert space. The Gauss projector is

$$
P_G=\int\prod_jdv_j\,G_F(v)G_B(v).
$$

Trotterizing the electric and fermionic terms and inserting link-coordinate states gives a representation of a twisted physical trace with fermionic factor

$$
F[v;U(\tau)]
=\operatorname{Tr}_{\mathcal H_F}\left[
G_F(v)\,\mathcal T\exp\left(-\int_0^\beta H_F(U(\tau))\,d\tau\right)
\right].
$$

The electric link factors are compact-group heat kernels. They are strictly positive at positive Euclidean time, including when the closing link argument is multiplied by a center element for the twist $U^b$. Consequently a negative $F$ is a negative weight of this literal integrand; the bosonic factor does not remove its sign pointwise.

The source's on-site representation is essential. With $\rho$ the Weyl-vector highest weight, the fermion Hilbert space transforms as

$$
\mathcal H_F\cong 2^{M(N-1)/2}\,V_\rho^{\otimes M}
$$

under $\mathrm{SU}(N)^M$. This is the decomposition in [Dempsey et al., section 2.2, equations (2.12)–(2.13)](https://arxiv.org/abs/2409.19164v2). Its dimension is correct because $\dim V_\rho=2^{N(N-1)/2}$ and $\dim\mathcal H_F=2^{M(N^2-1)/2}$.

Already at zero Euclidean time,

$$
\operatorname{Tr}_{\mathcal H_F}G_F(v)
=2^{M(N-1)/2}\prod_j\chi_\rho(v_j),
$$

and $\chi_\rho$ is not a nonnegative function on the group.

## A negative character for every rank

For $v=\operatorname{diag}(e^{i\theta_1},\ldots,e^{i\theta_N})$ with $\sum_i\theta_i=0$, the Weyl character formula simplifies to

$$
\chi_\rho(v)=\prod_{1\leq i<j\leq N}2\cos\frac{\theta_i-\theta_j}{2}.
$$

This follows by dividing the Weyl denominator evaluated at $2\rho$ by the denominator at $\rho$. Take

$$
v_x=\operatorname{diag}(e^{ix},1,\ldots,1,e^{-ix}),
\qquad \frac\pi2<x<\pi.
$$

The first-to-last root contributes $2\cos x<0$. The $2(N-2)$ roots involving one endpoint and one middle entry contribute $2\cos(x/2)>0$, and all middle-to-middle roots contribute two. Thus

$$
\chi_\rho(v_x)<0
$$

for every $N\geq2$. At $x=2\pi/3$,

$$
\frac{\chi_\rho(v_x)}{\dim V_\rho}=-2^{-(2N-3)}.
$$

Taking this temporal gauge transformation at one site and the identity at every other site makes the zero-time fermion trace negative. The following stronger calculation shows that the sign is not confined to zero time.

## Negative weight at every positive Euclidean time

Choose all spatial links at every Trotter slice to be the identity. Then

$$
H_F(\mathbf1)
=-\frac i2\sum_{j,A}\bigl[a^{-1}+(-1)^j m\bigr]\chi_j^A\chi_{j+1}^A
$$

is a sum of independent color-component Majorana chains. Since $M$ is even, each color component has its own fermion-parity operator $P_A$. Every $P_A$ commutes with $H_F(\mathbf1)$ and anticommutes with $\chi_j^A$.

For the torus element $v_x$ at one site $j_0$, the adjoint action decomposes into orthogonal two-planes, one for each positive root, together with fixed Cartan directions. Its spin lift on the fermions is a product of factors of the form

$$
\cos\frac{\theta_i-\theta_j}{2}
+2\chi_{j_0}^{A_{ij}}\chi_{j_0}^{B_{ij}}
\sin\frac{\theta_i-\theta_j}{2},
$$

with a convention-dependent sign on the sine term that will not matter. Distinct root planes use distinct color components. In expanding this product, every nonidentity monomial contains exactly one Majorana of at least one color component $A$, so it anticommutes with $P_A$. Its trace against $e^{-\beta H_F(\mathbf1)}$ vanishes. Only the product of cosine terms survives:

$$
\boxed{
\operatorname{Tr}_{\mathcal H_F}\left[G_{F,j_0}(v_x)e^{-\beta H_F(\mathbf1)}\right]
=\frac{\chi_\rho(v_x)}{\dim V_\rho}\,
\operatorname{Tr}_{\mathcal H_F}e^{-\beta H_F(\mathbf1)}<0.
}
$$

The second trace is strictly positive. The identity holds for every $\beta>0$, every even $M$, and every real $m$, so in particular for $0<ma<1$ when both staggered hopping coefficients are positive.

For a completely explicit check, take $M=2$. At identity links the two kinetic terms cancel and

$$
H_F(\mathbf1)=-im\sum_A\chi_0^A\chi_1^A.
$$

With $D=N^2-1$, its partition function is $(2\cosh(\beta m/2))^D$. The chosen temporal insertion gives exactly

$$
F[v_{2\pi/3};\mathbf1]
=-2^{-(2N-3)}\left(2\cosh\frac{\beta m}{2}\right)^D.
$$

The arbitrary-$M$ proof above ensures that this is not an artifact of the shortest periodic chain. At any finite Trotter discretization, continuity in the link and gauge variables gives a neighborhood with negative real part around the displayed negative configuration. Thus the failure of nonnegativity is not confined to a measure-zero point.

## Why pairing the staggered sites does not give the usual determinant argument

For a two-site cell define complex fermions

$$
f=\frac{\chi_{\rm even}+i\chi_{\rm odd}}{\sqrt2}.
$$

If temporal transport acts by real adjoint matrices $R_e$ and $R_o$ at the two sites, then

$$
f\longmapsto\frac{R_e+R_o}{2}f+\frac{R_e-R_o}{2}f^\dagger.
$$

Equal temporal transport, $R_e=R_o$, is number conserving. Independent transport introduces a Bogoliubov mixing term. A positive free spatial Wilson mass therefore does not turn this general time-dependent staggered problem into the usual determinant of a single positive-mass covariant Dirac operator.

The distinction is visible in the two-site example. If the same gauge transformation acts on both sites, the complex fermions transform by the real orthogonal matrix $R=\operatorname{Ad}(v)$, and the thermal trace takes the number-conserving form

$$
e^{-\beta mD/2}\det(1+e^{\beta m}R).
$$

The eigenvalues of $R$ are real signs or conjugate phase pairs; the latter give factors $1+2e^{\beta m}\cos\theta+e^{2\beta m}>0$ at $m>0$. For an adjoint group element the possible negative real eigenvalues occur with even multiplicity, so the complete expression is positive. The negative example instead transforms only one staggered site and therefore lies outside this argument.

## Center lift at even rank

For even $N$, the on-site representation $V_\rho$ has $N$-ality

$$
\sum_{i=1}^{N-1}i=\frac{N(N-1)}2\equiv\frac N2\pmod N.
$$

Thus a generator $z$ of the center acts on the on-site fermion Hilbert space as $-1$, even though $\operatorname{Ad}(z)=1$ on the Majorana operators. Replacing one temporal lift $v_j$ by $zv_j$ reverses the fermionic trace. The lift and its sign cannot be inferred solely from the adjoint matrices. The fundamental link variables and Gauss projection retain the corresponding information; this is consistent with the alternating link $N$-ality in the source regulator.

Odd rank has no such central sign, but the noncentral example $v_x$ still proves failure of pointwise positivity. Consequently the obstruction is not restricted to the even-rank anomaly.

## Remaining possibility

The signed histories above may be suppressed or cancel after the gauge integral. In a continuum limit, temporal holonomies differing by an order-one group element across adjacent staggered sites describe increasingly rough gauge configurations; their existence at finite cutoff does not contradict a positive continuum Pfaffian on smooth backgrounds with a fixed heavy-mass orientation.

The result rules out a direct proof that treats the literal fermionic factor $F[v;U(\tau)]$ as nonnegative for every history. It leaves open a spatial-reflection inequality after partial gauge integration, a different positive representation with its lift phases correctly accounted for, or a continuum convergence argument that identifies the twisted traces with the positive continuum construction. None follows merely from positive staggered bond coefficients.

Status on 2026-10-29: the negative-weight construction is an exact finite-regulator analytic obstruction to pointwise positivity. The sign of the fully integrated $W_b$ is unresolved, and no violation of neutral-sector ground-energy ordering has been established.
