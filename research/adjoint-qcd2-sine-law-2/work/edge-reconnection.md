# Exact edge gluing and the remaining reconnection map

Date: 2026-10-29. Status: exact finite-regulator formulas for normalized open-edge composition, circle closing, and a candidate screened crossing map. They identify a constraint and normalization problem not resolved by the existing smooth-current estimates. No continuum-uniform almost-additivity theorem is proved here.

## Main finding

Matching N-ality is sufficient to permit screening in principle, but is not the condition for directly contracting two boundary representation spaces. Direct isometric gluing matches the full irreducible representation. A smooth copy rotation at a shared anchor preserves only the diagonal gauge group; it does not automatically impose the two separate Gauss constraints of the reconnected intervals.

The exact candidate map is a crossed Gauss projection of the rotated state. Its normalization is governed by a positive Gram operator. That operator can have a kernel at any finite buffer size, even when the exterior labels have the same N-ality. Thus a theorem about all states cannot replace the needed low-energy state construction. This is an obstruction to the proposed proof shortcut, not a counterexample to the thermodynamic limit.

## Open interval as an intertwiner space

Place cuts on odd fine links and take intervals containing whole two-site cells. Every cut representation then has N-ality $k$ in the revised convention. Let $\mathcal F_I$ be the actual finite Clifford module of the fermions in an interval $I$, carrying the diagonal $\mathrm{SU}(N)$ representation induced by its charges.

After tree gauge fixing, the multiplicity space with left representation $a$ and right representation $b$ is

$$
\mathcal W_I(a,b)=\operatorname{Hom}_{G}(V_b,V_a\otimes\mathcal F_I),
\qquad G=\mathrm{SU}(N).
\tag{1}
$$

This is the invariant-space version of the edge-index description in [thermodynamic-limit.md](thermodynamic-limit.md). It retains all representations $a,b$; no gauge representation cutoff has been introduced. Internal electric fields are determined by the boundary generator and the successive matter charges.

Give the intertwiner space the inner product

$$
\langle A,B\rangle=\frac1{d_b}\operatorname{Tr}_{V_b}(A^\dagger B),
\qquad d_b=\dim V_b.
\tag{2}
$$

Schur's lemma implies $A^\dagger B=\langle A,B\rangle I_b$. In particular a normalized intertwiner is an isometry $A:V_b\to V_a\otimes\mathcal F_I$.

For adjacent intervals and matching intermediate representation $b$, define

$$
\mathsf G_b(A\otimes B)=(A\otimes I_{\mathcal F_J})B,
\quad
A\in\mathcal W_I(a,b),\quad B\in\mathcal W_J(b,c).
\tag{3}
$$

The map is an exact isometry. Indeed, for normalized orthogonal bases of intertwiners,

$$
B^\dagger(A^\dagger A'\otimes I)B'
=\delta_{A,A'}\delta_{B,B'}I_c.
$$

Different intermediate irreducibles are orthogonal by Schur's lemma. Complete reducibility therefore gives the unitary decomposition

$$
\boxed{
\mathcal W_{I\cup J}(a,c)
\simeq\bigoplus_b\mathcal W_I(a,b)\otimes\mathcal W_J(b,c).
}
\tag{4}
$$

This is the normalized physical gluing formula. A convention using unnormalized matrix elements instead of (2) places factors of $\sqrt{d_b}$ in the contraction; those factors must not be omitted or interpreted as a probability loss.

The two half-electric boundary energies add to the electric energy of the restored link:

$$
\frac{g^2a}{4}C_2(b)+\frac{g^2a}{4}C_2(b)
=\frac{g^2a}{2}C_2(b).
\tag{5}
$$

All other electric and internal hopping terms intertwine exactly under (3). The only additional operator is the restored hopping across the cut. Equation (4) therefore proves the exact Hilbert-space and electric part of the fixed-spacing gluing argument, but it does not improve that hopping term's $O(a^{-1})$ norm estimate.

## Circle closing and a product-state norm

Take $a=b$ and write $A=\sum_\alpha A_\alpha\otimes|\alpha\rangle$. The circle-closing map in tree holonomy $W$ is

$$
\mathsf C_a(A)(W)=\sum_\alpha\operatorname{Tr}_{V_a}\bigl(D_a(W)A_\alpha\bigr)|\alpha\rangle.
\tag{6}
$$

Intertwining makes this wavefunction gauge equivariant. Peter–Weyl orthogonality gives

$$
\int_GdW\,\|\mathsf C_a(A)(W)\|^2
=\frac1{d_a}\sum_\alpha\operatorname{Tr}(A_\alpha^\dagger A_\alpha)
=\|A\|^2.
\tag{7}
$$

The cut sector decomposes exactly as

$$
\mathcal H_{I,k}^{\mathrm{circle}}
\simeq\bigoplus_{p(a)=k}\mathcal W_I(a,a).
\tag{8}
$$

To concatenate two cut circles while leaving their exterior representation labels unchanged, (3) applies on

$$
\bigoplus_{p(a)=k}\mathcal W_I(a,a)\otimes\mathcal W_J(a,a).
\tag{9}
$$

Let $P_{=}$ project the tensor product of (8) onto (9), and let $\Gamma$ be the isometry obtained from (3) and (6). For normalized product states with cut-label probabilities $p_a$ and $q_a$,

$$
\boxed{\quad
\|\Gamma P_{=}(\psi\otimes\varphi)\|^2=\sum_a p_aq_a.
\quad}
\tag{10}
$$

The common value of $p(a)$ does not bound this norm below. States supported on different irreducibles of the same N-ality give zero. Even identical distributions uniform on $R$ labels give $1/R$. Such finite-cutoff states exist in the full Hilbert space; this observation alone does not say they obey the low-energy density bounds required by the proposed proof.

The pure-gauge subspace makes the normalization transparent:

$$
\int_GdX\,\chi_a(WX^{-1})\chi_b(X)
=\delta_{ab}\frac{\chi_a(W)}{d_a}.
\tag{11}
$$

Multiplication by $d_a$ on each matched block converts the raw convolution to the isometry $\Gamma$. It does not remove the matching projection $P_{=}$. A common center character therefore cannot justify replacing (10) by one.

One can correlate the two cut labels rather than take an independent product. For identical copies, the normalized state $\sum_a\sqrt{p_a}\,\widehat\psi_a\otimes\widehat\varphi_a$ lies in (9). Its one-copy marginal is dephased in the sharp cut representation. The cut Hamiltonian preserves that representation, but the omitted hopping need not. Thus this construction reproduces the old sharp-seam energy loss unless the dephasing is itself replaced by a controlled continuum construction.

## The actual crossed constraint

Consider two buffers with exterior labels $(a,a)$ and $(b,b)$. In a common anchored color frame place both in the enlarged space

$$
\mathcal V=
V_{a,L}\otimes V_{a,R}^*\otimes V_{b,L}\otimes V_{b,R}^*
\otimes\mathcal F_1\otimes\mathcal F_2.
\tag{12}
$$

Let $P_{\parallel}$ be the Haar projector for the original two independent gauge actions: one acts on $a,L$, $a,R$, and $\mathcal F_1$, and the other on $b,L$, $b,R$, and $\mathcal F_2$. Its invariant space is

$$
\mathcal W_1(a,a)\otimes\mathcal W_2(b,b).
$$

Let $P_{\times}$ be the Haar projector for the crossed actions: the first acts on $a,L$, $b,R$, and $\mathcal F_1$, while the second acts on $b,L$, $a,R$, and $\mathcal F_2$. Its invariant space is

$$
\mathcal W_1(a,b)\otimes\mathcal W_2(b,a).
$$

Both projectors lie inside the same diagonal-gauge invariant space. The Wilson-line-dressed rotation from [smooth-gluing.md](smooth-gluing.md) acts there and preserves all center characters. However, commuting with the diagonal gauge group does not make it an intertwiner between $P_{\parallel}$ and $P_{\times}$.

In axial gauge, the first original constraint contains $T_{a,L}-T_{a,R}+Q_1$, whereas the first crossed constraint contains $T_{a,L}-T_{b,R}+Q_1$. The rotated bulk charge differs by

$$
\delta Q_1=\sum_j\left[
\sin^2\theta_j(Q_{2,j}-Q_{1,j})
+\sin\theta_j\cos\theta_j C_j\right].
\tag{13}
$$

There is no identity equating (13) to the difference of the two right boundary generators on the original invariant subspace. In particular, a norm estimate on (13) does not impose the crossed Gauss constraint exactly.

An actual candidate state map is therefore

$$
\boxed{\quad T_\theta=P_{\times}\mathcal U_\theta P_{\parallel}.\quad}
\tag{14}
$$

Its Gram operator and polar normalization are

$$
G_\theta=P_{\parallel}\mathcal U_\theta^\dagger P_{\times}
\mathcal U_\theta P_{\parallel},
\qquad
V_\theta=T_\theta G_\theta^{-1/2}
\tag{15}
$$

on the support of $G_\theta$. Equation (15) gives an isometry on that support, but its domain, kernel and energy action are part of the problem. For a supplied vector, normalizing (14) divides by $\langle G_\theta\rangle^{1/2}$. The existing kinetic and current bounds do not give a lower bound on this quantity or control the action of $G_\theta^{-1/2}$ on the energy form.

Applying a Haar projection after a rotation is not a harmless final step: even when the target Hamiltonian commutes with that projection, the normalized energy is a conditional quotient. An arbitrarily small projection norm can invalidate an energy bound obtained before projection.

## A finite-buffer support obstruction

There cannot be an isometry of the proposed local form on the entire untruncated Hilbert space. For SU(2), every fine site carries spin $1/2$ under its gauge charge, with only spectator multiplicities. A buffer of $J$ fine sites contains total spin at most $J/2$. Hence

$$
\mathcal W_B(a,b)\ne0
\quad\Longrightarrow\quad |j_a-j_b|\leq J/2.
\tag{16}
$$

Choose even $J$ and $j_a,j_b$ of the same N-ality with $|j_a-j_b|>J/2$. The original spaces $\mathcal W_B(a,a)$ and $\mathcal W_B(b,b)$ are nonzero because the buffer has a singlet fermion subspace. Both crossed spaces vanish. Therefore $P_{\times}=0$ on these fixed exterior data and $T_\theta=0$ for every profile.

At general rank the finite fermion module similarly has bounded highest weights, so sufficiently separated exterior highest weights cannot be screened in that finite buffer. The input retains arbitrarily large exterior representations. Any exact local state map must therefore use a low-energy restriction, a channel with an environment, or a controlled screening enlargement rather than an unrestricted isometry preserving every exterior label.

For a fixed physical buffer, $J\sim\ell/a$ grows in the continuum limit, so (16) is not a counterexample to a continuum low-energy construction. It identifies the quantitative task: prove that the needed representation transfer lies in the buffer's screenable part with adequate norm and energy control.

## Screening channel and the sharp source

Recoupling the four exterior color spaces introduces genuine representations

$$
R\subset a\otimes b^*,\qquad p(R)=0.
\tag{17}
$$

Keeping this channel as an auxiliary color edge gives an exact representation-theoretic recoupling. Removing the edge requires screening $R$ by adjoint matter in the buffer. If an isometric embedding $I_R:V_R^*\to\mathcal F_B$ is supplied, the normalized singlet insertion is the coevaluation

$$
|\mathrm{singlet}\rangle_{R,B}
=\frac1{\sqrt{d_R}}\sum_{\alpha=1}^{d_R}
|\alpha\rangle_R\otimes I_R|\alpha^*\rangle_B.
\tag{18}
$$

The prefactor in (18) fixes its norm exactly. It screens the true group representation $R$ and preserves the original N-ality. The [screening-buffer calculation](screening-buffer.md) now proves a free buffer energy bound $C_{N,m,\ell}(1+C_2(R))$. More generally, its intertwining isometry $\iota_R:V_R\to\mathcal F_B$ replaces a genuine source in an arbitrary invariant state by $(I_{\mathrm{exterior}}\otimes\iota_R)\Psi$. This preserves the norm and the exterior reduced state when the buffer modes are freshly prepared. The construction uses local physical-field Wick polynomials, not a claim that positive-energy wavefunctions have compact support.

The two additional requirements are to control the actual channel average of $C_2(R)$ and to reserve or prepare those buffer modes without losing the ultraviolet correlations of the original interacting state. The source-transfer isometry does not apply unchanged to an already occupied buffer. Neither representation existence nor (18) supplies that UV-compatible replacement.

There is a crucial distinction between this genuine source and an averaged electric field. In an axial frame, write

$$
\overline E^A=E_*^A+\sum_j f_jQ_j^A,
$$

where $E_*$ acts on the boundary source and commutes with the matter charges. Then

$$
[\overline E^A,\overline E^B]
=if^{ABC}\left(E_*^C+\sum_j f_j^2Q_j^C\right).
\tag{19}
$$

For a smooth nonconstant weight, (19) is not the Lie algebra relation with $\overline E$ on the right. Thus a finite bound on $\langle\overline E^2\rangle$ cannot be interpreted as a bound on a representation Casimir. Sharp partial sums, whose weights are zero or one, do generate the boundary group; their ultraviolet fluctuations need not satisfy the same finite bound.

The source in (17) is determined by genuine sharp edge representations. Replacing it with a smoothly averaged current would change the Gauss constraint. A screening argument needs a bound on the actual source channel, or a factorization of its common ultraviolet contribution that leaves a genuine finite residual representation. Neither follows from the current-only estimate.

## Gauge link and anchor bookkeeping

Outside the mixing buffer, a full copy exchange must exchange the corresponding gauge links and their electric generators, as well as the fermions. Otherwise the cumulative transferred charge produces an electric difference extending through the rest of the interval. Inside the buffer, a fractional rotation is not an automorphism of $G\times G$; the independent Gauss actions must be treated by (14) or an equivalent screened construction.

The orientation of the Wilson-line dressing matters. For the profile $\theta=0$ at the left end and $\theta=\pi/2$ at the right end, dressing from a common right anchor gives the useful local formula

$$
\delta E_r=\sum_{j\leq r}\delta Q_j
\tag{20}
$$

with the left boundary field held fixed. Dressing from the left instead fixes the right boundary and produces the negative downstream sum. The mean-electric and centered-current estimates must use the matching orientation. Formula (20) is an identity in the anchored space; it does not remove the crossed projector in (14).

The exact composition (3), closing (6), and projector map (14) now specify where every normalization and representation constraint enters. The current bounds control the cost of the rotation before the final physical constraint is imposed. What remains for continuum almost-additivity is a low-energy construction that handles that constraint, preserves norm, and controls the genuine anchor/source channel. Without that construction, no bound uniform in the cutoff for the actual joined-circle ground energy follows from the auxiliary estimates.
