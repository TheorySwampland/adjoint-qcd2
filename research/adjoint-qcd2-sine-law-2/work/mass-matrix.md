# Exact finite-circle mass matrix

Date: 2026-10-29. This note derives the all-rank Clifford-linear form of the mass operator on the massless Ramond multiplicity, and a positive Gram formula for its finite-circle coefficients. Together with [the current-cone ground theorem](current-cone.md) and [the analytic mass-domain construction](mass-domain.md), it gives a strictly positive right mass slope in every nonreference sector at every fixed circumference. The combined construction uses the previously stated finite-CAR estimates and awaits later independent review. No positive lower bound uniform in circumference, sine weights, or bulk-first mass derivative is proved.

## Adjacent affine channel

Set $r=N-1$ and use the exact massless decomposition from [ramond-current-factor.md](ramond-current-factor.md),

$$
\mathcal F_R\cong
(V_\rho\otimes\overline V_\rho)\otimes\mathcal M,
\qquad \dim\mathcal M=2^r,
\qquad \rho=[1,\ldots,1].
\tag{1}
$$

The chiral free fermion is an affine adjoint primary of weight $1/2$: its current OPE has only the simple adjoint-action pole, and $h_{\mathrm{adj}}=N/(N+N)=1/2$. Its action on a Ramond module is therefore an affine intertwining operator of type $V_\rho\leftarrow V_{\mathrm{adj}}\times V_\rho$.

The dimension of this intertwiner space is

$$
\boxed{N_{\mathrm{adj},\rho}^{\rho}=r.}
\tag{2}
$$

For a general integrable affine weight, the diagonal adjoint fusion coefficient is the number of nonzero affine Dynkin labels minus one; see [Urichuk–Walton, arXiv:1606.03842, §3.1, equation (17)](https://arxiv.org/html/1606.03842#S3.SS1). Every one of the $N$ affine labels of $\rho$ is one, giving (2).

There is also a short SU(N) check using the affine Racah–Speiser formula. Its possible contributions are adjoint weight multiplicities at $w(2\rho)-2\rho$, with affine translations by $(N+h^\vee)Q=2NQ$. In the standard $N$-coordinate realization, $2\rho=(N-1,N-3,\ldots,1-N)$ has all coordinates of the same parity. Permutations and translations by $2NQ$ make every coordinate of the displacement even, whereas an adjoint root has entries $+1,-1$. No root contributes. The displacement zero occurs only for the identity affine Weyl element, since $2\rho$ is in the regular interior of the shifted level-$N$ alcove. Its adjoint multiplicity is $r$.

## Why no higher Clifford monomial occurs

Choose any basis $Y_i^a(z)$, $i=1,\ldots,r$, of the intertwiner space in (2). Since the right current algebra commutes with a left fermion, the left field has the exact decomposition

$$
\psi_L^a(z)=\sum_{i=1}^{r}Y_i^a(z)\otimes A_i
\tag{3}
$$

on its current factor and $\mathcal M$. Initially the $A_i$ are arbitrary matrices on $\mathcal M$; Clifford linearity must be proved, not assumed from the dimension of $\mathcal M$.

Use the exactly center-fixed regular holonomy $h_*$ from the Ramond-factor note. Its free massless Hamiltonian has only the two sets of Cartan zero modes, so its ground space is $2^r$ dimensional. Equation (1) makes the corresponding current-factor free ground one-dimensional. Let $v_*$ be its normalized left chiral vector; the right vector is its contragredient. On this ground space the $r$ operators $\psi_{L,0}^{H}$, for an orthonormal Cartan basis $H=1,\ldots,r$, are the canonical independent Cartan Majorana matrices $\gamma_{L,H}$, normalized by

$$
\{\gamma_{L,H},\gamma_{L,J}\}=\delta_{HJ}I.
$$

Projecting (3) onto the free current ground gives

$$
\gamma_{L,H}=\sum_i
\langle v_*,Y_{i,0}^{H}v_*\rangle A_i.
\tag{4}
$$

The $r$ left sides are linearly independent. Their span is contained in the span of the $r$ matrices $A_i$, so both spans have dimension exactly $r$ and coincide. Changing the intertwiner basis therefore gives the exact field identity

$$
\boxed{
\psi_{L,n}^a=\sum_{H=1}^{r}Y_{H,n}^a\otimes\gamma_{L,H},
\qquad
\langle v_*,Y_{H,0}^{J}v_*\rangle=\delta_{HJ}.
}
\tag{5}
$$

No higher odd Clifford monomial remains. This conclusion uses the fusion **dimension** together with the exact free zero-mode evaluation; either input by itself would be insufficient. The same proof gives right matrices $\gamma_{R,H}$, with all $2r$ Majoranas satisfying the full Clifford algebra on $\mathcal M$. Both physical fermion parities are essential here, including the odd-Clifford factor at even $N$.

Hermiticity of the original fermion modes and independence of the Hermitian $\gamma_{L,H}$ imply

$$
Y_{H,n}^{a\dagger}=Y_{H,-n}^{a}.
\tag{6}
$$

Every fixed mode $Y_{H,n}^a$ is bounded: it can be extracted from the bounded fermion mode by a finite-dimensional partial trace against $\gamma_{L,H}$. Thus the Gram expressions below involve ordinary bounded mode operators, despite the infinite number of modes in the local field.

## Positive current ground and source normalization

The [current-cone result](current-cone.md) supplies a unique normalized current-factor ground field $X_L(h)$ in $\mathrm{HS}(V_\rho)$, with

$$
X_L(h)\geq0,\qquad \ker X_L(h)=\{0\}\ \text{almost everywhere},
\qquad
\int J(h)\,dh\,\operatorname{Tr}X_L(h)^2=1.
\tag{7}
$$

Its current-center character is zero. Hence the complete massless ground space is $X_L\otimes\mathcal M$, with the subset center grading already derived.

Choose the right fermion representation contragredient to the left, and fix its Majorana phases by the positive-mass Cartan zero-mode convention at $h_*$. Then the right current acts on a Hilbert–Schmidt vector by the negative right action, whereas the fermion intertwiner in the mass bilinear acts by right multiplication with $Y_{H,n}^{a\dagger}$. The mass source is normalized as the continuum limit of $\partial_mH_M$, with the free Cartan pair gap equal to $m$. In this convention its integrated bilinear is $V=\int_0^L i\sum_a\psi_L^a\psi_R^a\,dx$; each Fourier field carries $L^{-1/2}$. Using the canonical Majoranas of (5), a diagonal term $i\gamma_{L,H}\gamma_{R,H}$ has eigenvalues $n_H-1/2$. A different bilinear normalization rescales the following matrix by its fixed positive conversion factor, but the input's free dispersion fixes that factor.

The analytic source is not obtained by applying an undefined bare local field directly to the ground. Equation (15) of the current-cone note proves that its restriction is the limit of positive physical-band cutoffs of the bilinear, up to a common scalar. The interaction and rotor derivative corrections vanish as the auxiliary band scale tends to infinity at fixed $N,L,g$. This is the ultraviolet justification used below.

## Gram matrix and strict positivity

For the integrated source, define

$$
K_{HJ}(L,g)=
\int_{\mathcal A}J(h)\,dh\sum_{n\in\mathbb Z,a}
\operatorname{Tr}\!\left[
X_L(h)Y_{H,n}^aX_L(h)Y_{J,n}^{a\dagger}
\right].
\tag{8}
$$

The sum is first taken with the nonnegative covariant physical-band cutoff used in the current-cone result, then the band is enlarged. The matrix for the spatially averaged source is $K/L$. Pairing $n$ with $-n$, or covariantly opposite momentum and color modes, and using (6) makes (8) real symmetric. For a real vector $v\in\mathbb R^r$,

$$
v^TKv=
\int J(h)\,dh\sum_{n,a}
\left\|X_L(h)^{1/2}\left(\sum_Hv_HY_{H,n}^a\right)
X_L(h)^{1/2}\right\|_{\mathrm{HS}}^2\geq0.
\tag{9}
$$

These Hilbert–Schmidt norms are finite for each mode: $X_L\in\mathcal S_2$ gives $X_L^{1/2}\in\mathcal S_4$, and the intervening mode operator is bounded.

In fact the **zero Fourier modes in Cartan color alone** give a positive definite lower matrix $K^{(0)}$. For $v\neq0$, choose $J$ with $v_J\neq0$. Equation (5) shows

$$
\left\langle v_*,\left(\sum_Hv_HY_{H,0}^{J}\right)v_*\right\rangle=v_J,
$$

so this bounded operator is nonzero. If $X$ is positive and faithful, $X^{1/2}YX^{1/2}=0$ for bounded $Y$ implies $Y=0$, because the range of $X^{1/2}$ is dense. Thus the corresponding summand is strictly positive for almost every $h$, and its integral is positive. The finite-dimensional matrix $K^{(0)}$ is therefore positive definite. Every larger physical band adds a positive semidefinite matrix:

$$
\boxed{K(L,g)\geq K^{(0)}(L,g)>0.}
\tag{10}
$$

The limiting matrix is finite by the projected-derivative convergence and the finite analytic response. More explicitly, the matrices $i\gamma_{L,H}\gamma_{R,J}$ are linearly independent and traceless on the faithful $2r$-Majorana module. Their coefficients cannot acquire a divergent common scalar that would be invisible in that convergence. Thus (8) has finite entries and strictly positive eigenvalues at each fixed circumference.

Combining (5), the contragredient right action and (8) gives the exact ground-space matrix

$$
\boxed{
P^{\mathrm{gs}}\mathfrak vP^{\mathrm{gs}}
=b_{N,L,g}I+i\sum_{H,J=1}^{r}
\gamma_{L,H}K_{HJ}(L,g)\gamma_{R,J}.
}
\tag{11}
$$

The scalar depends on the chosen common vacuum subtraction and cancels from every sector difference. Equation (11) is a result about the actual analytic continuum derivative, through the imported physical-band limit, not a replacement of that derivative by a formal normal product.

## Center and finite-circle slope

Let $w$ be the Coxeter action on the real Cartan space. It acts identically on the left and right Majorana vectors. Since the current ground is center invariant and the physical mass source preserves the center, (11) obeys

$$
w^TKw=K.
\tag{12}
$$

The complex Cartan eigenvalues of $w$ are the distinct $\zeta^j$, $j=1,\ldots,N-1$. Thus $K$ diagonalizes in that basis, with real positive eigenvalues $t_j(L,g)$ satisfying $t_j=t_{N-j}$. For the complex multiplicity modes $a_H=(\gamma_{L,H}+i\gamma_{R,H})/\sqrt2$, real symmetry of $K$ gives

$$
i\gamma_L^TK\gamma_R=a^\dagger Ka-\tfrac12\operatorname{tr}K.
$$

After labeling the complex eigenmodes by their center weights, (11) becomes

$$
P^{\mathrm{gs}}\mathfrak vP^{\mathrm{gs}}
=b_{N,L,g}I+
\sum_{j=1}^{N-1}t_j(L,g)\left(n_j-\frac12\right),
\qquad t_j(L,g)>0.
\tag{13}
$$

The empty state is the unique minimizing first-response state and has revised sector $k=0$. The analytic finite-circle response formula therefore yields

$$
\boxed{
\partial_{m+}D_{N,k}(L;0,g)
=\min_{\substack{S\subseteq\{1,\ldots,N-1\}\\
\sum_{j\in S}j=k\ ({\rm mod}\ N)}}\sum_{j\in S}t_j(L,g)>0,
\qquad k\neq0.
}
\tag{14}
$$

In particular,

$$
0<\min_jt_j(L,g)
\leq\partial_{m+}D_{N,k}(L;0,g)
\leq t_k(L,g).
\tag{15}
$$

For every fixed $N,L,g$, the sector differences are therefore strictly positive for all sufficiently small positive masses. The first-response minimizer is nondegenerate, so the full ground state is also unique in sector zero on a sufficiently small fixed-circle positive-mass interval. The interval may shrink with $L$.

## What this does not fix

The center condition (12) leaves $\lfloor N/2\rfloor$ independent positive eigenvalues. At SU(4), for example, $t_1=t_3>0$ and $t_2>0$ are independent at this stage; the sine law requires the additional limiting ratio $t_2/t_1\to\sqrt2$. At higher rank a weighted sector minimum in (14) can also be attained by more than one occupied mode. The sine-weight polygon inequality does not hold for arbitrary positive $t_j$.

The zero-mode lower matrix in (10) proves strictness at each finite $L$, but gives no bound of order $gL$. Faithfulness does not control its smallest eigenvalue uniformly as the Hilbert space effectively grows. In addition, a limit of these fixed-circle derivatives is not the bulk-first mass derivative stipulated by the problem. A successful completion still needs an extensive lower bound and uniform mass-response control, together with the sine-weight identification or an equivalent constraint on the limiting Gram matrix.
