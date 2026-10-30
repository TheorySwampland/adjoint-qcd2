# A local cubic trial in the odd current-center sector

Date: 2026-10-29. Status: an explicit bounded construction gives an $O(g)$ upper bound for the lowest current-center-odd excitation at SU(2), uniformly at sufficiently large circumference. A diagonal sequence of these trials has vanishing excess energy density and reverses the scalar current mass density. A square-root commutator estimate extends this construction from exact ground vectors to arbitrary scalar positive tangent sequences, without a second energy moment. The proof uses the physical local seed algebra, its energy smoothing, and fixed-block compactness; it does not assume a gap or a thermal ground. The physical local operator itself preserves flux. Its current-factor component changes current center because the separated Clifford factor carries the compensating center character.

## A unitary odd local seed

Choose a real smooth wavepacket $f$ supported in a contractible interval $I$, with $\|f\|_2=1$, and transport every left chiral field to one anchor inside $I$ along an adjoint Wilson path. Write the resulting three Hermitian color components as $c^a$, $a=1,2,3$. The exact lattice and continuum CAR construction in [tangent-local-core.md](tangent-local-core.md) gives

$$
\{c^a,c^b\}=\delta^{ab}I.
$$

Using the same packet and path for each color is essential for this identity. The bounded operator

$$
U=2\sqrt2\,i\,c^1c^2c^3
\tag{1}
$$

obeys $U^\dagger=U$ and $U^2=I$. The adjoint SU(2) rotation at the anchor has determinant one, so the invariant cubic is gauge invariant. It is odd in fermion parity and supported in $I$. Every Wilson path is contractible and adjoint, so it preserves the exact revised flux sector. Both parity sectors are included in the Hilbert space of the problem.

No coincident-point cubic distribution is used in (1): this is a product of three separately smeared bounded CAR fields, with three independent integration variables in $I^3$. It is not the single integral of a normal-ordered cubic density. Its raw Hamiltonian commutator need not be bounded. The construction below never assumes that it is.

## Current and Clifford factor

Let $\gamma_L,\gamma_R$ be the SU(2) multiplicity Majoranas, with $\gamma_L^2=\gamma_R^2=1/2$, and put

$$
\Gamma_L=\sqrt2\gamma_L,\qquad P=2i\gamma_L\gamma_R.
$$

Both $\Gamma_L$ and $P$ are Hermitian unitaries, and $\Gamma_LP\Gamma_L=-P$. The exact field factorization of [mass-matrix.md](mass-matrix.md) gives $c^a=\sqrt2 C^a\otimes\gamma_L$, where the transported current-factor fields $C^a$ satisfy the same three-generator CAR. Thus

$$
U=\mathcal U\otimes\Gamma_L,\qquad
\mathcal U=2\sqrt2\,i\,C^1C^2C^3,\qquad
\mathcal U^\dagger\mathcal U=I.
\tag{2}
$$

The operator $\mathcal U$ includes the holonomy dependence of the Wilson transport. It is an operator on the full current-factor Hilbert space, with the inherited gauge transitions. Since $U$ commutes with the physical center and $\Gamma_L$ has center character $-1$, $\mathcal U$ is current-center odd. Holding the neutral multiplicity vector fixed therefore makes $\mathcal U X_L$ a genuine state in the nontrivial physical sector. This is not the action of the local physical operator $U$, which flips the multiplicity factor at the same time and remains flux neutral.

At zero mass the complete Hamiltonian is $H_{\mathrm{cur},L}\otimes I$. Consequently compact time filtering preserves this factorization:

$$
U_{\tau,L}=\int f_\tau(t)\alpha_t(U_L)\,dt
=\mathcal U_{\tau,L}\otimes\Gamma_L,
\qquad
f_\tau(t)=\tau^{-1}f_1(t/\tau),
\tag{3}
$$

where $f_1\geq0$ is smooth, compactly supported, and has integral one. One may also include the compact spatial smoothing used to define the test algebra. The filtered current operator need not act by left multiplication on Hilbert–Schmidt amplitudes; no such restriction is imposed.

The local-core construction gives

$$
\|U_{\tau,L}\|\leq1,\qquad
\|[H_{0,L},U_{\tau,L}]\|\leq\|f_\tau'\|_1
=\frac{\|f_1'\|_1}{\tau}.
\tag{4}
$$

These bounds are uniform in the ambient circle and follow before Gauss reduction. The support is contained in $I$ enlarged by the fixed propagation distance $v\tau$ and the spatial-smearing margin. Every rotor, electric contact and current term is included in the time evolution; none has been discarded in obtaining (4).

## A uniform lower bound for the filtered norm

Let $\Omega_L=X_L\otimes v_-$, with $Pv_-=-v_-$, be the actual neutral massless ground. It is translation invariant and has bounded energy density in the physical local scalar convention. Apply the aligned fixed-block construction of [local-normal-tangent.md](local-normal-tangent.md) to a circle of fixed length $R$ containing the propagation region of (3).

The resulting density $\sigma_{L,R}$ preserves the expectations of every product of $U$, $U_\tau$ and their adjoints inside that region. It has

$$
\operatorname{Tr}(\sigma_{L,R}K_R)\leq C_R,
\qquad K_R=H_{0,R}^{\mathrm{loc}}-E_*(R)+I,
\tag{5}
$$

uniformly for all sufficiently large $L$. The fixed-circle operator $K_R$ has compact resolvent. Put $P_E=1_{[1,E]}(K_R)$ and $D_{\tau,R}=U_{\tau,R}-U_R$. The finite-rank estimate gives

$$
\|(U_{\tau,L}-U_L)\Omega_L\|^2
\leq 2\|D_{\tau,R}P_E\|^2+8C_R/E.
\tag{6}
$$

The first term tends to zero as $\tau\downarrow0$ at fixed $E$, by strong continuity on the fixed circle. Therefore

$$
\lim_{\tau\downarrow0}\limsup_{L\to\infty}
\|(U_{\tau,L}-U_L)\Omega_L\|=0.
\tag{7}
$$

This step supplies the volume-uniform normalization that ordinary strong continuity at each separate $L$ would not supply. It uses compactness of a fixed physical block, not a many-body gap. The estimate is even in fermion parity, so the odd seed causes no change to the parity-invariant state construction.

Since $\|U_L\Omega_L\|=1$, choose a fixed sufficiently small $\tau_*>0$. For all sufficiently large $L$,

$$
p_L:=\|U_{\tau_*,L}\Omega_L\|^2
=\|\mathcal U_{\tau_*,L}X_L\|^2\geq\frac14.
\tag{8}
$$

## A bounded current-center excitation cost

The normalized current state

$$
Y_L=\frac{\mathcal U_{\tau_*,L}X_L}{\sqrt{p_L}}
\tag{9}
$$

is current-center odd and lies in the actual energy form domain. The ground equation and (4) give

$$
\begin{split}
q_L(Y_L)
&=\frac{\langle\Omega_L,
U_{\tau_*,L}^\dagger[H_{0,L},U_{\tau_*,L}]\Omega_L\rangle}{p_L}\\
&\leq\frac{4\|f_1'\|_1}{\tau_*}.
\end{split}
\tag{10}
$$

Thus the lowest current-center-odd excitation obeys

$$
\boxed{\quad
\Delta_{\mathrm{cur},-}(L,g)\leq Cg
\quad\text{for all sufficiently large }gL.
\quad}
\tag{11}
$$

For the displayed scaling, choose the seed width and filter time at fixed values in units of $g^{-1}$ and use the exact scaling already established for the Hamiltonian. The construction does not compute the dimensionless constant $C$ or give a positive lower gap bound.

In particular, a lower bound $q_L(Y)\geq c g^2L\|Y\|^2$ on the entire current-center-odd form domain is false for any fixed $c>0$. The proposed scalar-amplitude conductance barrier in [root-coercivity.md](root-coercivity.md) concerns a restricted family and is not refuted by (11). The new trial uses the internal current operator and Wilson dependence retained in (2).

## The mass sign carried by the current component

Let $V_{Q,L}$ be a bounded physical-band mass source at fixed physical band $Q$, with its common scalar removed. The SU(2) factorization is

$$
V_{Q,L}=\mathsf M_{Q,L}\otimes P,
\qquad \|\mathsf M_{Q,L}\|\leq C_Q L.
\tag{12}
$$

The favorable multiplicity vector has physical mass expectation $-\langle X_L,\mathsf M_{Q,L}X_L\rangle$. There is an exact finite-rank identity stronger than an exterior-locality estimate. Regard the three transported packets as orthonormal real one-particle vectors $f_a$. The Clifford volume $\mathcal U$ commutes with their three current fields and anticommutes with every left current fermion orthogonal to their span. Therefore

$$
\mathcal U^\dagger F_L(v)\mathcal U
=F_L((-I+2P_f)v),\qquad
P_f=\sum_{a=1}^3|f_a\rangle\langle f_a|.
\tag{13}
$$

It commutes with the right current action. Write $K_Q$ for the real one-particle contraction defining the positive physical mass band. Applying (13) to its left leg gives

$$
\mathcal U^\dagger\mathsf M_Q\mathcal U
=-\mathsf M_Q+2\mathsf R_{Q,f},\qquad
\mathsf R_{Q,f}=\sum_{a=1}^3
\mathsf L_{F(f_a)}\mathsf R_{F(K_Qf_a)},
\qquad \|\mathsf R_{Q,f}\|\leq\frac32.
\tag{14}
$$

Every factor has CAR norm at most $1/\sqrt2$. The right multiplication in (14) includes the same real gauge transport as the left packet. The estimate is uniform in the band and circumference. In particular

$$
\boxed{\quad
\|\mathcal U_L^\dagger\mathsf M_{Q,L}\mathcal U_L
+\mathsf M_{Q,L}\|\leq3.
\quad}
\tag{15}
$$

As the band is removed, $K_Qf_a\to f_a$ and the finite-rank remainder converges in norm. For the positive ground, its limiting expectation is

$$
r_f=\sum_{a=1}^3\|X_L^{1/2}F(f_a)X_L^{1/2}\|_2^2,
\qquad 0\leq r_f\leq\frac32.
$$

Thus the unfiltered state's current mass Gram has a well-defined band limit and obeys the exact relation $\mathcal M_L(\mathcal U X_L)=-\mathcal M_L(X_L)+2r_f$. This is a statement about its Gram limit; membership of the unfiltered state in the energy form domain was not assumed.

For strictly exterior compactly supported mass tests the anticommutation is exact. It is the current component that reverses the mass sign; the multiplicity flip in the full local operator cancels that reversal and preserves the physical exterior mass. This distinguishes the construction from a physical local channel that changes a bulk phase.

Equation (7), the norm bound in (12), and normalization give

$$
\lim_{\tau\downarrow0}\limsup_{L\to\infty}
\frac1L\left|
\frac{\langle\mathcal U_{\tau,L}X_L,
\mathsf M_{Q,L}\mathcal U_{\tau,L}X_L\rangle}
{\|\mathcal U_{\tau,L}X_L\|^2}
+\langle X_L,\mathsf M_{Q,L}X_L\rangle
\right|=0.
\tag{16}
$$

No spatial ergodicity of this particular finite-circle ground sequence is needed: it follows by approximation to the exactly unitary seed, not by replacing a local postselection with an unconditional state.

Choose the filter scale sufficiently slowly along a cofinal sequence, $\tau_L\downarrow0$, so that $\tau_L^{-1}=o(L)$ and (7) holds for all retained bands in a countable exhaustion. Equations (10) and (16) then give a genuine current-center-odd tangent sequence whose physical-band current mass densities are the negatives of those of the original neutral ground sequence. The established uniform mass-source approximation can subsequently remove the physical band. With the same favorable multiplicity held fixed, its mass response has increased by twice the neutral current mass density whenever that density is nonzero.

Translation and parity averaging, if needed for the chosen tangent convention, preserves the flux, energy and integrated mass expectations. Thus it puts this sequence in the stated tangent class without altering these conclusions.

This does not identify the neutral finite-circle ground sequence with the minimizing bulk tangent, and it supplies no positive lower bound for its mass density. If that density is zero, both responses in this particular construction are zero. If it is nonzero, the cheap current-center excitation comes with the extensive mass loss allowed by the energy–mass tradeoff. Neither case settles the sine-law coefficient.

## Extension to a scalar positive tangent sequence

The ground equation is not necessary for tangent preservation. Let $K\geq0$ be any self-adjoint operator, let $A$ be bounded, and suppose $[K,A]$ extends to a bounded operator. Put $a=\|A\|$ and $c=\|[K,A]\|$. The resolvent formula

$$
\sqrt K=\frac1\pi\int_0^\infty
\lambda^{-1/2}K(K+\lambda)^{-1}\,d\lambda
$$

and the two bounds

$$
\|[K(K+\lambda)^{-1},A]\|
\leq\min\{2a,c/\lambda\}
$$

give, on splitting the integral at $\lambda=c/(2a)$,

$$
\boxed{\quad
\|[\sqrt K,A]\|\leq\frac{4\sqrt2}{\pi}\sqrt{ac}.
\quad}
\tag{17}
$$

The resolvent calculation first holds on an operator core and then extends by its bounded right side. In particular $A$ preserves $D(\sqrt K)$. Apply it to $K_L=H_{\mathrm{cur},L}-E_L$ and the contraction $A=\mathcal U_{\tau,L}$. For every normalized current vector $Z_L$ in the form domain,

$$
\boxed{\quad
q_L(\mathcal U_{\tau,L}Z_L)
\leq2q_L(Z_L)
+\frac{64\|f_1'\|_1}{\pi^2\tau}.
\quad}
\tag{18}
$$

This controls the actual form energy. It does not require $K_LZ_L$ to exist, a bound on its norm, or a mixed electric moment. The same proof with $Z_L$ replaced by the Hilbert–Schmidt square root of a density matrix gives the corresponding mixed-state estimate.

Now let $Z_L\geq0$ be normalized scalar current amplitudes, neutral under current center, with $q_L(Z_L)=o(L)$. These include the positive scalar minimizing sequences supplied by [mass-saturation.md](mass-saturation.md). Use the fixed favorable multiplicity factor. If the input is translation invariant, the fixed-block estimate directly gives

$$
\lim_{\tau\downarrow0}\limsup_{L\to\infty}
\|(\mathcal U_{\tau,L}-\mathcal U_L)Z_L\|=0.
\tag{19}
$$

Translation invariance of each individual amplitude is not required. Apply fixed-block compactness to its translation-averaged density. Then (19) holds for the spatial average of the squared norm on its left. Choose one packet anchor in each circle with error at most that average. The commutator bound (18) and finite-rank mass identity (14) are uniform in the anchor, so this selection does not change either estimate. The selected output may subsequently be translation averaged.

Choose a slow diagonal $\tau_L\downarrow0$ so that $\tau_L^{-1}=o(L)$ and

$$
\delta_L:=\|(\mathcal U_{\tau_L,L}-\mathcal U_L)Z_L\|
\longrightarrow0.
$$

For the normalized odd current state $W_L=\mathcal U_{\tau_L,L}Z_L/\|\mathcal U_{\tau_L,L}Z_L\|$, equations (18)–(19) imply

$$
q_L(W_L)
\leq\frac{2q_L(Z_L)+64\|f_1'\|_1/(\pi^2\tau_L)}{(1-\delta_L)^2}
=o(L).
\tag{20}
$$

The output is therefore tangent for every such scalar positive input, rather than only for a sequence of exact finite-circle ground vectors. Its norm never depends on a rare postselection event.

For a fixed physical band, $\|\mathsf M_{Q,L}\|\leq C_QL$ and the distance from $W_L$ to $\mathcal U_LZ_L$ is at most $2\delta_L/(1-\delta_L)$. The exact reflection identity consequently gives

$$
\boxed{\quad
\frac{|\langle W_L,\mathsf M_{Q,L}W_L\rangle
+\langle Z_L,\mathsf M_{Q,L}Z_L\rangle|}{L}
\leq\frac{4C_Q\delta_L}{1-\delta_L}+\frac3L
\longrightarrow0.
\quad}
\tag{21}
$$

A countable exhaustion of physical bands can be included in the same slow diagonal. The passage from those band values to the complete renormalized tangent response uses the existing uniform source-tail theorem in [tangent-mass-source.md](tangent-mass-source.md); (21) does not claim a new ultraviolet tail estimate. The output satisfies that theorem's near-ground energy-density hypothesis by (20).

Thus the current sign reversal is available on the actual scalar positive minimizing tangent class. It increases the favorable-multiplicity physical mass response by twice the input Gram density when that density is positive. It remains compatible with a zero Gram density, and does not show that this charged output minimizes its own sector response.

## Relation to the integrated supercurrent

The covariant zero mode $Q_z$ in [covariant-supercurrent.md](covariant-supercurrent.md) is unbounded and has a special square equal to the covariant free energy. Its positive Ward identity measures the complete mass Gram and an additional ground-commutator energy. The local cubic (1) is a bounded unitary made from one physical packet; it has no analogous free-energy-square identity. Time filtering and fixed-block compactness instead give its controlled normalization and energy cost.

The two constructions answer different questions. The integrated operator supplies the exact Ward decomposition. The local bounded operator proves that unrestricted current-center charge can be created at nonextensive energy cost, and locates its accompanying mass sign in the separated Clifford factor. A tension proof must control that mass loss or classify the minimizing tangent family; an extensive barrier on the full current-center-odd domain is unavailable.
