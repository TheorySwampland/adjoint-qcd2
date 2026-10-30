# Encoding a source in an occupied fermion buffer

Date: 2026-10-29. Status: an exact gauge-equivariant CAR isometry and a free-energy bound for translation-invariant input states. This extends the fresh-vacuum representation preparation in [screening-buffer.md](screening-buffer.md) to arbitrary occupied Fock states. The isometry is exactly local in a quasiparticle coordinate and only quasilocal in the physical Majorana field. Its dependence on a dynamical gauge connection, the resulting electric derivative, and the existence of a genuine source distribution with finite Casimir remain separate obligations.

The stronger [local encoding-energy estimate](local-encoding-energy.md) now bounds the free cost for arbitrary source-correlated states using unconditional regional energy. It also controls that regional energy in the smooth CAR-sewn target. The conditional-translation hypothesis used for the simpler estimate below is therefore no longer needed for that application; the electric estimate remains separate.

## Result

Fix a physical buffer $I=(0,\ell)$ in a circle of length $L\geq2\ell$, and $m>0$. Let $F_{m,L}=d\Gamma(\sqrt{-\partial_x^2+m^2})$ be the massive excitation energy in the scalar quasiparticle coordinate described below. Let

$$
\mathcal V=\bigoplus_{R:\,p(R)=0}V_R
$$

be a direct sum of genuine center-neutral source representations, with multiplicities retained in an external factor if necessary. There is an equivariant, fermion-parity-preserving isometry

$$
\boxed{\mathcal W:\mathcal V\otimes\mathcal F\longrightarrow\mathcal F.}
\tag{1}
$$

It preserves arbitrary entanglement with an additional exterior Hilbert space. It fixes the quasiparticle CAR algebra supported outside $I$. It does not require the original buffer modes to be empty.

If the input state is invariant under translations acting on the fermion factor, has massive excitation density $e_m=\langle F_{m,L}\rangle/L$, and has finite expected source Casimir, then

$$
\boxed{
\langle\mathcal W^\dagger F_{m,L}\mathcal W-F_{m,L}\rangle
\leq C_N\left[
\ell e_m+\frac{1+\langle C_2(R)\rangle}{\ell}+m^2\ell
\right].
}
\tag{2}
$$

The bound is independent of $L$ and of a momentum cutoff. Translation invariance is used for the energy estimate, not for the algebraic isometry (1). The source may be correlated with the occupied fermions; no independence is required.

## A scalar positive-energy coordinate

Write the free one-particle symbol as

$$
h_m(p)=p\alpha+m\beta,
\qquad P_+(p)=\frac12\left(1+\frac{h_m(p)}{\sqrt{p^2+m^2}}\right).
$$

Choose a unit spinor $v$ with $v^\dagger\alpha v=v^\dagger\beta v=0$. The map

$$
T f=\sqrt2 P_+(v f)
\tag{3}
$$

is unitary from scalar $L^2$ onto the positive-energy spinor space, separately in every adjoint color. At each momentum, $\sqrt2P_+(p)v$ is a normalized vector spanning the rank-one positive-energy eigenspace. Moreover

$$
T^\dagger\epsilon_m T=\sqrt{-\partial_x^2+m^2}.
$$

Thus all Fock-space norm and energy calculations can be made in the scalar coordinate without applying the physical massless Hamiltonian to a massive vacuum.

## A unilateral interval shift

Let

$$
f_j(x)=\sqrt{\frac2\ell}\sin\frac{\pi jx}\ell,
\qquad j\geq1,
$$

be the Dirichlet basis of $L^2(I)$, extended by zero outside. Define $S_J$ on the full scalar one-particle space by

$$
S_J f_j=f_{j+J},\qquad
S_J|_{L^2(I^c)}=1.
\tag{4}
$$

This is an isometry, with

$$
S_J^\dagger S_J=1,
\qquad
S_JS_J^\dagger=1-P_J,
\qquad
P_J=\sum_{j=1}^J|f_j\rangle\langle f_j|.
$$

It acts identically on color. Its second quantization $\Gamma(S_J)$ is an isometry on the entire occupied Fock space and leaves all $Jd$ modes in $P_J\otimes\mathrm{Adj}$ empty, where $d=N^2-1$.

An even shift is essential for finite physical energy. Define the sine-to-cosine transform $\mathcal H_I f_j=\sqrt{2/\ell}\cos(\pi jx/\ell)$. Then, inside $I$,

$$
S_J f=\cos\frac{J\pi x}\ell\,f
+\sin\frac{J\pi x}\ell\,\mathcal H_I f.
\tag{5}
$$

For a smooth function nonzero at $x=\ell$, an odd $J$ changes its limiting value there by a minus sign while leaving the function outside $I$ unchanged. That jump has infinite $\sqrt{-\partial_x^2+m^2}$ form energy. We therefore use only even $J$. For even $J$, both endpoint values match; the logarithmic endpoint behavior of $\mathcal H_I f$ is multiplied by a vanishing sine.

## An occupation pattern that retains the source label

The screening-buffer construction gives, for each $R$, an embedding $R\subset\mathrm{Adj}^{\otimes q_R}$ with $q_R\leq B_R$, where $B_R^2\leq2N(N-1)C_2(R)$. If $q_R$ is odd, append the adjoint singlet triple carried by $f^{ABC}$. We may therefore choose $q_R$ even, with

$$
q_R\leq B_R+3,
\qquad q_R^2\leq C_N[1+C_2(R)].
\tag{6}
$$

Let $J_R=q_R+2$. Reserve the first $J_R$ orbitals using $\Gamma(S_{J_R})$. In the first $q_R$ of them, insert the chosen representation $R$, with exactly one adjoint particle in every orbital. Leave orbitals $q_R+1$ and $q_R+2$ empty. If $\iota_R^{(q_R)}$ denotes this finite-mode embedding, set

$$
\mathcal W_R(u\otimes\psi)
=\iota_R^{(q_R)}(u)\wedge\Gamma(S_{J_R})\psi.
\tag{7}
$$

The wedge is the canonical graded tensor-product identification between the reserved modes and their orthogonal complement. Since $q_R$ is even, no exterior parity is changed.

For a fixed $R$, (7) is an isometry on $V_R\otimes\mathcal F$. The two empty orbitals also make the direct sum over $R$ an isometry. If $q_{R'}>q_R$, then $q_{R'}\geq q_R+2$ and the larger pattern fills both orbitals that the smaller pattern leaves empty. The two ranges are orthogonal regardless of the state in the shifted tail. If the two values of $q$ agree but $R\ne R'$, the reserved-mode representation spaces are orthogonal. Thus

$$
\mathcal W=\bigoplus_R\mathcal W_R
$$

is the genuine isometry (1), with no projection onto a source sector and no loss of source coherence.

Every factor is equivariant: $S_J$ is color independent and $\iota_R$ is an intertwiner. Hence $(1_{\mathrm{ext}}\otimes\mathcal W)$ preserves invariance and norm for arbitrary vectors in $(\mathcal H_{\mathrm{ext}}\otimes\mathcal V\otimes\mathcal F)^G$. The exterior reduced state is unchanged. A source multiplicity space can be carried along as an additional factor and traced only after this isometric transfer.

## Exact compression of the quadratic energy

Within one source block, the reserved-mode energy compression is a scalar

$$
E_{q_R}=\sum_{j=1}^{q_R}\langle f_j,\epsilon_m f_j\rangle
\leq m q_R+\frac{\pi q_R(q_R+1)}{2\ell}.
\tag{8}
$$

Off-diagonal orbital terms change the one-particle-per-orbital occupation pattern and vanish in its compression. Terms coupling a reserved orbital to the shifted tail change the number of reserved particles by one and also vanish. Between different values of $q_R$, a quadratic Hamiltonian cannot fill both empty marker orbitals of the smaller pattern. Between distinct irreps at the same $q$, color independence and orthogonality give zero. Consequently

$$
\boxed{
\mathcal W^\dagger F_{m,L}\mathcal W
=\bigoplus_R\left[
E_{q_R}I+1_{V_R}\otimes d\Gamma(S_{J_R}^\dagger\epsilon_m S_{J_R})
\right].
}
\tag{9}
$$

There are no off-diagonal source-energy terms hidden in (9).

## Endpoint estimate for the shift

Put $D_J=S_J-1$ on $L^2(I)$ and $d(x)=\min(x,\ell-x)$. Equation (5), $\|\mathcal H_I\|=1$, and evenness of $J$ give

$$
\left\|\frac{D_J f}{d}\right\|_{L^2(I)}
\leq C\frac J\ell\|f\|_{L^2(I)}.
\tag{10}
$$

The reason is elementary: both $[\cos(J\pi x/\ell)-1]/d(x)$ and $\sin(J\pi x/\ell)/d(x)$ are bounded by $CJ/\ell$. An analogous adjoint bound follows by writing $S_J^\dagger$ as the downward sine shift plus its finite-rank correction in modes $1,\ldots,J-1$; the Dirichlet Hardy inequality bounds that correction divided by $d$ by $CJ/\ell$.

These bounds control the apparent boundary singularity of the fractional kinetic operator. Let $A_I$ denote the compression of the circle operator $|D|$ to $I$, and let $D_I=\sqrt{-\partial_x^2|_D}$ be the spectral Dirichlet operator. On an interior test core, the difference $A_I-D_I$ is the sum of endpoint Hankel kernels bounded by

$$
\frac C{(x+y)^2}+\frac C{(2\ell-x-y)^2}
$$

and a kernel bounded by $C\ell^{-2}$. This follows by comparing the periodic fractional kernel with the odd-image kernel for $D_I$. The bound is uniform for $L\geq2\ell$.

Multiplying either endpoint Hankel kernel on the right by $D_J$ gives a bounded operator of norm $CJ/\ell$. For example, use (10) to write $D_Jf(y)=d(y)h(y)$, and apply the weighted Schur test to $y/(x+y)^2$. The weight $x^{-1/2}$ makes both Schur integrals finite. The other endpoint is identical. The bounded remainder contributes $C/\ell$, absorbed by $CJ/\ell$ for $J\geq2$.

Since $S_J^\dagger D_I S_J-D_I=(J\pi/\ell)I$ in the Dirichlet sine basis, this proves the bounded interior form defect

$$
\left|\langle S_Ju,A_I S_Ju\rangle-\langle u,A_Iu\rangle\right|
\leq C\frac J\ell\|u\|^2,
\tag{11}
$$

where, when $u$ has nonzero endpoint values, the difference is interpreted with the same endpoint regularization in both terms. It is the difference, not either separate zero-extended form, that is finite. For $u\in H^1(I)$, the sine coefficients have their usual endpoint $n^{-1}$ terms; shifting by an even $J$ leaves these endpoint values unchanged. The common cutoff difference of the Dirichlet sums tends to $(J\pi/\ell)\|u\|^2$, while the last $J$ coefficients contribute a quantity tending to zero. The Hankel differences converge by (10). This justifies (11) without asserting that the sharp restriction of a smooth global function belongs to the Dirichlet $H^{1/2}$ form domain.

The circle cross kernel between $I$ and its complement has absolute value bounded by $C/\operatorname{dist}(x,y)^2$. In particular,

$$
\int_{I^c}|K_{|D|}(x-y)|\,dx\leq\frac C{d(y)},\qquad y\in I.
\tag{12}
$$

Equations (10)–(12) also control the inside-outside part of the full form defect. They avoid treating a sharply truncated input wavefunction as a finite-energy state.

## Plane-wave energy and translation average

For a normalized circle plane wave $e_p(x)=L^{-1/2}e^{ipx}$, (11) bounds the interior contribution by $CJ/L$. The cross contribution is bounded using (12):

$$
\begin{aligned}
|\text{cross defect}|
&\leq\frac C{\sqrt L}\int_I\frac{|D_Je_p(y)|}{d(y)}\,dy\\
&\leq\frac{C\sqrt\ell}{\sqrt L}\frac J\ell\|e_p\|_{L^2(I)}
\leq\frac{CJ}L.
\end{aligned}
$$

This estimate is uniform in the momentum $p$.

For the mass correction, write $\epsilon_m=|D|+r_m(D)$, where $0\leq r_m(p)=\sqrt{p^2+m^2}-|p|\leq m$. Its real-space kernel is nonnegative and has $L^1$ norm $m$: one can use

$$
r_m(p)=\int_0^m\frac{s\,ds}{\sqrt{p^2+s^2}}
$$

and the positive $K_0$ Fourier kernel, then periodize. The interior and cross terms therefore contribute at most $Cm\ell/L$. Altogether,

$$
\boxed{
\left|\langle e_p,(S_J^\dagger\epsilon_m S_J-\epsilon_m)e_p\rangle\right|
\leq C\frac{J+m\ell}{L},\qquad J\text{ even}.
}
\tag{13}
$$

If a Fock state is translation invariant, its one-particle density matrix is momentum diagonal. Summing (13) against its occupation numbers gives

$$
\left|\langle d\Gamma(S_J^\dagger\epsilon_m S_J-\epsilon_m)\rangle\right|
\leq C(J+m\ell)\frac{\langle\mathcal N\rangle}{L}.
\tag{14}
$$

No Gaussian assumption is used. For a source-correlated state, apply (14) in each diagonal source block. The required conditional blocks are translation invariant whenever the full state is invariant under translations of the fermion factor and the source is unchanged by that action.

The one-dimensional Pauli filling bound gives

$$
\mathcal N^2\leq C_N(LF_{m,L}+1),\qquad m\mathcal N\leq F_{m,L}.
$$

Since the source label commutes with $\mathcal N$, Young's inequality yields, including correlated source blocks,

$$
J_R\frac{\mathcal N}{L}
\leq\frac{J_R^2}{2\ell}+\frac{\ell\mathcal N^2}{2L^2}.
\tag{15}
$$

Use (6), $L\geq2\ell$, (8), and $mq_R\leq[q_R^2/\ell+m^2\ell]/2$. Combining (9), (14), and (15) proves (2).

## Gauge covariance and physical locality

At a supplied spatial adjoint connection $A$, let $D_A$ be its self-adjoint covariant derivative and set

$$
h_A=\alpha D_A+m\beta,
\qquad \epsilon_A=\sqrt{D_A^2+m^2},
\qquad T_A=\sqrt2P_{+,A}(v\otimes1).
$$

The same spinor identity gives $T_A^\dagger T_A=1$ and $T_AT_A^\dagger=P_{+,A}$. Use parallel-transported Dirichlet orbitals from a chosen anchor in $I$. The color-independent shift and the source intertwiner then transform covariantly under gauge transformations, with the source color referred to that anchor. This gives a fiberwise gauge-covariant version of the isometry.

This statement concerns gauge covariance, not the electric energy. Both the polarization $T_A$ and the parallel-transported orbitals depend on the connection. Differentiating the resulting Fock isometry with respect to gauge links produces an electric connection that has not been bounded here. A shared or retained anchor is still required; the isometry does not remove an independent Gauss constraint by itself.

Outside $I$, the scalar quasiparticle CAR algebra is fixed exactly. The physical Majorana algebra is not: $T_A$ contains a positive-energy projection. At fixed positive $m$, its off-diagonal kernel has exponential decay on the scale $m^{-1}$, obtained from the $K_0$ kernel and its derivative in $P_{+,A}$. Thus physical smearings separated from the buffer have exponentially small CAR errors, with the interval projection controlling the error uniformly in $J$. This quasilocality is weaker than an exactly local physical operation and must be included in any sewing estimate.

The translation estimate above was proved in the untwisted free color frame. Bounded fixed holonomy shifts can be treated by the corresponding covariant plane waves and absolute image-kernel bounds. For a dynamical holonomy state with a collar-dependent source decomposition, use [local-encoding-energy.md](local-encoding-energy.md), rather than presuming that its conditional source blocks are translation invariant.

## Remaining use in the gauge problem

The previous fresh-vacuum restriction is removed at the CAR level: occupied modes are shifted into the infinite orbital tail, and the source is inserted in exactly vacant modes with controlled mean free-energy cost. The construction also retains arbitrary source/exterior entanglement and does not require a Gram-matrix projection or postselection.

It does not identify a genuine source irrep with a smoothed current. A finite $\langle C_2(R)\rangle$ for the actual source remains necessary. Nor does it prove a cutoff-uniform finite-lattice implementation for an unbounded source distribution: a finite buffer has only finitely many orbitals, so the unilateral shift is intrinsically a continuum Fock isometry and requires approximation on controlled low-energy/source tails.

The remaining gauge obligations are the source decomposition and its Casimir bound, the electric derivative of the connection-dependent encoding, and the precise sewing or exterior identification. Equation (2) supplies the occupied-fermion energy estimate once those geometric inputs are available; it does not by itself establish the continuum-first thermodynamic limit.
