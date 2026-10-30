# Supercharge reconstruction from a current-word pairing

Date: 2026-10-30. Status: an exact physical-band supercharge inequality gives a nonzero mixed mass/current-word pairing on the actual SU(2) sign-coherent tangent class. The proof uses the cancellation of the affine and fermion central terms, so no ultraviolet-tail or zero-mode capture assumption is needed. With the actual Coulomb weights its guaranteed size is only of order one after a fixed physical heat time, rather than extensive. Neither a uniform packet Gram bound nor a bulk mass coefficient is established.

## The mixed pairing retained by a positive branch

Let $X\geq0$ be Hilbert–Schmidt with $\|X\|_2=1$. All formulas can include the holonomy integral. For a CP map $\Phi(Z)=\sum_iw_iB_iZB_i^\dagger$ and a finite adjoint-paired fermion family $F_\alpha$, its mixed mass pairing is

$$
\begin{split}
\mathcal C(X;\Phi)
&=\sum_\alpha\operatorname{Tr}
\bigl(XF_\alpha\Phi(X)F_\alpha^\dagger\bigr)\\
&=\sum_{\alpha,i}w_i
\left\|X^{1/2}F_\alpha B_iX^{1/2}\right\|_2^2.
\end{split}
\tag{1}
$$

Every term is nonnegative. In a finite regularization, the positive mixture $X+t\Phi(X)$ therefore has mass Gram at least $2t\mathcal C(X;\Phi)$, before normalization. An actual dominated heat branch would retain an analogous cross term. Equation (1) does not assert that the unbounded instantaneous $\Phi(X)$ is a Hilbert–Schmidt vector on every ground state, or that it is dominated by the ground with coefficient $t$; those are separate dynamical questions in [current-control.md](current-control.md).

More generally, a two-step CP mixture has Kraus words $W_i$, including their intervening heat factors. For $Z=\sum_i p_iW_iXW_i^\dagger$, its exact Gram expansion is

$$
G_Z(F)=\sum_{i,j}p_ip_j
\left\|X^{1/2}W_i^\dagger F W_jX^{1/2}\right\|_2^2.
\tag{1a}
$$

Thus no cancellation between positive branches is available: a useful construction must exhibit a sufficiently large sandwiched odd word, keep its coefficient, and control $\|Z\|_2$. The analysis below supplies a concrete odd word combination and identifies the quantitative loss in reconstructing it from the actual current channels.

For SU(2), use the conventions of [supercharge-support.md](supercharge-support.md):

$$
J^a=-\frac i2\epsilon^{abc}:F^bF^c:,
\qquad G=-i:F^1F^2F^3:.
$$

The equal-color product has no fermion-current contraction, and $[F_m^a,J_n^a]=0$. Thus on the finite-grade core,

$$
G_0=\frac13\sum_{a,n\in\mathbb Z}F_{-n}^aJ_n^a,
\qquad G_h=G_0-hF_0^3.
\tag{2}
$$

The sum is finite on each grade after annihilation terms are placed to the right. The factor $1/3$ follows because each of the three fields $:F^aJ^a:$ equals $G$.

## The actual weighted inequality

Choose an interval $I=\{R,\ldots,M\}$ with $2\leq R\leq M$ and put

$$
Q_I=\frac13\sum_{a,\,|n|\in I}F_{-n}^aJ_n^a,
\qquad
\Phi_I(Z)=\sum_{a,\,|n|\in I}w_nJ_n^aZJ_{-n}^a,
\qquad w_n=\frac{b_0g^2L}{n^2}.
\tag{3}
$$

A fixed sufficiently small $b_0>0$ gives a pointwise CP subform of the covariant current jump form: for $|n|\geq2$, the bounded holonomy shifts leave its coefficient matrix bounded below by this isotropic inverse square. This extraction retains the full current operators. It is not a compression to finitely many fermion orbitals.

The sharp unshifted annulus and $Q_I$ are auxiliary operators in a Cartan frame. They need not themselves obey spectral-flow gluing as physical insertions. We use only their fiberwise form identities integrated against the physical $X$; no holonomy derivative of $Q_I$ enters. A slightly enlarged smooth covariant physical band contains every term in (3), because root-grid shifts have magnitude at most one. Its genuine CP current channel dominates this auxiliary positive sum. No globally admissible charged trial or Kraus operator is being asserted for $Q_I$.

Take a physical mass band whose nonnegative cutoff is one on the indices in (3), and denote the corresponding quantity (1) by $\mathcal C_I(X)$. Retaining only the terms with $F_\alpha=F_{-n}^a$ gives

$$
\mathcal C_I(X)\geq
\sum_{a,\,|n|\in I}w_n
\left\|X^{1/2}F_{-n}^aJ_n^aX^{1/2}\right\|_2^2.
\tag{4}
$$

Weighted Cauchy–Schwarz in the direct sum of Hilbert–Schmidt spaces now proves

$$
\boxed{
\mathcal C_I(X)\geq
\frac{9\left\|X^{1/2}Q_IX^{1/2}\right\|_2^2}
{\displaystyle\sum_{a,\,|n|\in I}w_n^{-1}}
=\frac{3b_0g^2L}
{2\displaystyle\sum_{n\in I}n^2}
\left\|X^{1/2}Q_IX^{1/2}\right\|_2^2.
}
\tag{5}
$$

The proof also holds for positive fields and covariant coefficients, by including holonomy in the Hilbert–Schmidt direct sum. The common lower coefficient in (3) makes the denominator independent of holonomy. Equation (5) is an extended nonnegative inequality if its left side is infinite; finiteness of the actual mixed moment must still be established before using it as a normalized branch.

## An exact band anticommutator supplies the numerator

The actual comparison in [sign-coherence.md](sign-coherence.md) supplies positive grade-diagonal tangent amplitudes commuting with $G_h$. On that class,

$$
\left\|X^{1/2}G_hX^{1/2}\right\|_2^2
=\operatorname{Tr}(X^2G_h^2)
\asymp(gL)^2
\tag{6}
$$

by the upper stability bound and the lower occupation result. A band anticommutator transfers the lower occupation directly to the sandwiched $Q_I$.

Let $\mathcal N_n=\sum_aF_{-n}^aF_n^a$ and $\mathsf j_n^3=-i\epsilon^{3bc}F_{-n}^bF_n^c$. For $n\ne0$ the covariant Ward identities give

$$
\{G_h,F_n^a\}=J_n^a,
\qquad
[G_h,J_n^a]=-nF_n^a-ih\epsilon^{3ac}F_n^c.
\tag{7}
$$

Using $\{G,FJ\}=\{G,F\}J-F[G,J]$, adding the two signs of $n$, and summing color yields

$$
\boxed{
\{G_h,Q_I\}
=\frac23\sum_{n\in I}
\bigl(A_n+n\mathcal N_n-h\mathsf j_n^3\bigr)
\geq\frac23\sum_{n\in I}A_n.
}
\tag{8}
$$

The current central term is $\kappa dn$, while the CAR contributes $-dn$. They cancel because the physical SU(2) convention here has $\kappa=1$ and $d=3$. The holonomy term is $-2h\mathsf j_n^3$ before the factor $1/3$. The operator inequality follows from $|\mathsf j_n^3|\leq\mathcal N_n$, $0\leq h\leq1$, and $n\geq2$. This is why the covariant linear term in $G_h$ must be kept.

The grade-preserving $Q_I$ has finite first-form moments on the stated class. In particular each $F_{-n}^aJ_n^a$ and its adjoint applied to $X$ are Hilbert–Schmidt, since equal-color $F$ and $J$ commute and the fermion is bounded. The inequality

$$
\|X^{1/2}AX^{1/2}\|_2^2
\leq\frac12\bigl(\|AX\|_2^2+\|XA\|_2^2\bigr)
$$

then defines its sandwich. Finite-grade compression proves the following form identity and passes it to the limit. Because $[X,G_h]=0$,

$$
\left\langle G_hX,X^{1/2}Q_IX^{1/2}\right\rangle
=\frac12\operatorname{Tr}\bigl(X^2\{G_h,Q_I\}\bigr)
\geq\frac13\sum_{n\in I} a_n.
$$

Choose $M=K_L\asymp gL$ and $R=\lceil\eta K_L\rceil$, where $\eta>0$ is the fixed constant in the good-mode argument of [current-occupation.md](current-occupation.md). On a good mode, $q_n\leq c_0n/2$. Its reverse-triangle bound implies $a_n\geq c_0n/8$: divide by $c_0n$ and solve $\sqrt{x+1}-\sqrt x\leq1/\sqrt2$. The good modes satisfy $\sum_{n\in I,\,\mathrm{good}}n\geq c_\eta K_L^2$. Consequently $\sum_{n\in I}a_n\geq c(gL)^2$ on this physical annulus. Together with $\|G_hX\|_2\leq CgL$, Cauchy–Schwarz proves the actual band estimate

$$
\boxed{
\left\|X^{1/2}Q_IX^{1/2}\right\|_2^2
\geq c(gL)^2,
\qquad I=I_L=[\lceil\eta K_L\rceil,K_L].
}
\tag{9}
$$

No estimate of $G_h-Q_I$ is needed. In particular neither a zero-current contribution nor a high-frequency tail has been silently discarded.

There is a sharper sign statement. Let $P_\sigma$ be the spectral sign projections of $G_h$, with its isolated kernel included separately, and put $Q_I^{\mathrm{diag}}=\sum_\sigma P_\sigma Q_IP_\sigma$. The vector $G_hX$ is sign diagonal. The preceding pairing therefore sees only

$$
\left\langle G_hX,X^{1/2}Q_IX^{1/2}\right\rangle
=\left\langle G_hX,X^{1/2}Q_I^{\mathrm{diag}}X^{1/2}\right\rangle.
$$

The same lower bound (9) consequently holds for $\|X^{1/2}Q_I^{\mathrm{diag}}X^{1/2}\|_2^2$. The occupation witness can lie entirely in same-sign cubic sandwiches. The extensive fermionic response in sign-coherence.md, by contrast, requires cross-sign single-fermion affinity. These are different block data.

This distinction persists inside an individual two-step word. Writing $X_\sigma=P_\sigma XP_\sigma$ and $F^{\sigma\tau}=P_\sigma FP_\tau$, one has

$$
P_\sigma FJ P_\sigma
=F^{\sigma\sigma}J^{\sigma\sigma}
+F^{\sigma,-\sigma}J^{-\sigma,\sigma}.
\tag{9a}
$$

The second term visits the opposite sign space but does not insert the actual opposite branch $X_{-\sigma}^{1/2}$ there. Its reflected norm can therefore be nonzero without controlling $\|X_\sigma^{1/2}F^{\sigma,-\sigma}X_{-\sigma}^{1/2}\|_2$, which is the desired cross-sign affinity. An exterior-overlap estimate would be needed to replace that missing branch factor. The inverse-supercharge weights in [cross-sign-affinity.md](cross-sign-affinity.md) describe the same distinction in the exact energy cross form.

## The guaranteed word pairing is subextensive

Equations (5) and (9) give a lower bound of order $g$ for $\mathcal C_I(X)$, since

$$
\sum_{a,\,|n|\in I}w_n^{-1}
\asymp\frac{M^3}{g^2L}
\asymp_N gL^2.
\tag{10}
$$

Thus the concrete conclusion is

$$
\boxed{\mathcal C_{I_L}(X)\geq c g.}
\tag{11}
$$

At a physical time $t\asymp g^{-1}$, the guaranteed mixed contribution $t\mathcal C_I$ is only of order one. Dividing this bound by $L$ gives no positive density. A possible growth of the branch norm would weaken the normalized estimate further. Even granting uniform branch domination and harmless normalization, this particular reconstruction inequality would not reach the requested extensive mass pairing. Equation (11) does not assert that the actual mixed pairing is at most of order $g$.

The coefficient loss is exact for this Hilbert-space reconstruction. Given vectors $A_i$ and positive $w_i$, the linear map $(A_i)_i\mapsto\sum_iA_i/3$ has squared norm $\frac19\sum_iw_i^{-1}$ when its domain norm is $\sum_iw_i\|A_i\|_2^2$. Equality is attained by collinear vectors $A_i=w_i^{-1}V$. Hence Cauchy–Schwarz cannot improve the power of $L$ without additional structure of the actual sandwiched current words. A unitary mixing of the Kraus family preserves this coefficient norm; merely rewriting or averaging that family does not remove it. This sharpness statement concerns the reconstruction inequality, not realizability of every collinear family by a physical ground amplitude.

## The instantaneous form is not a retained heat branch

The annular reconstruction requires order $gL$ Fourier current directions. Its removed-jump expectation is extensive. Set $b_n=\sum_a\operatorname{Tr}(XJ_n^aXJ_{-n}^a)\geq0$. Then

$$
\langle X,\Phi_IX\rangle=2\sum_{n\in I}w_nb_n.
$$

On the good modes used above, $b_n\geq c_0n/4$ and their harmonic weight is bounded below. This gives the lower bound $cg^2L$. Conversely, $b_n\leq\sqrt{a_n(a_n+c_0n)}\leq a_n+c_0n/2$, $n\geq\eta K_L$, and $\sum a_n\leq C(gL)^2$ give the upper bound. Thus

$$
\boxed{
c g^2L\leq\langle X,\Phi_{I_L}X\rangle\leq Cg^2L.
}
\tag{12}
$$

These expectation estimates apply also to the exact translation-invariant positive ground, without assuming that it commutes with $G_h$. The slightly enlarged smooth covariant annular channel has the same upper and lower scaling: it dominates (3), and the enlarged indices remain of order $gL$. A sufficiently small fixed extraction fraction makes that genuine channel removable by the form argument in current-control.md. Applied to the exact ground, its Jensen return estimate has exponent $t\langle X,\widetilde\Phi_IX\rangle$ of order $gL$ at $t\asymp g^{-1}$. This is a loss in the available lower bound, not a proof that the actual return norm decays exponentially.

The fixed-local-profile channel of current-control.md instead has expectation $O(g)$ and a uniform return bound. It does not realize the coherent annular reconstruction above without another estimate. Moreover the sign-coherent input in (9) is a constructed tangent amplitude, whereas the exact-ground Jensen identity applies to the original ground. No equivalence of those two inputs has been assumed. Equation (11) is therefore an instantaneous mixed-form witness, not a uniformly weighted actual heat contribution.

## Literal zero and density zero differ

There is nevertheless an exact algebraic consequence. Suppose $[X,G_h]=[X,L_0]=0$, $\operatorname{Tr}(X^2G_h^2)<\infty$, and every first-current-word pairing $\|X^{1/2}F_{-n}^aJ_n^aX^{1/2}\|_2$ vanishes, including the zero-mode terms and the covariant single-fermion correction. Compress to a finite grade. Equation (2) is then a finite identity and forces $G_hX$ to vanish on that grade. Exhausting the grades gives $G_hX=0$.

The covariant supercharge kernel is absent except for the isolated primary crossing, so a normalized physical Hilbert–Schmidt field cannot satisfy this conclusion. Thus some mixed pairing must be nonzero. The grade at which it occurs, its current index, and its size can depend on $L$. This statement is fully compatible with every fixed physical mass density tending to zero.

The reconstruction route therefore identifies a real odd witness among the current-word cross terms, but does not make it extensive. To obtain a uniform physical-packet lower bound one needs additional information controlling the alignment of those word vectors, their exterior-conditioned weights, or the cross-sign branch overlap. The occupation and sign-coherence inputs alone do not supply that information.
