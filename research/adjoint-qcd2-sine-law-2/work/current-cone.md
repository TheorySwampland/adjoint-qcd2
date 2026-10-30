# Positive current cone and the finite-circle ground space

Date: 2026-10-29. This note derives uniqueness and faithfulness of the massless **current-factor** ground state at every fixed circumference, within the current-form construction identified in [mass-domain.md](mass-domain.md) and [ramond-current-factor.md](ramond-current-factor.md). The proof retains positive finite current words while removing the ultraviolet cutoff; it does not assume that strict positivity survives an arbitrary strong limit. Together with the exact Ramond multiplicity, it fixes the finite-circle vacuum count. A separate fixed-circle estimate identifies the projected analytic mass derivative with the bare physical-band limit. None of the constants below is uniform in circumference, and no nonzero bulk condensate follows yet. The combined proof chain awaits later independent review.

## Current Hilbert space and cone

The Ramond factorization supplies

$$
\mathcal H_{0,\mathrm{phys}}\cong\mathscr K\otimes\mathcal M,
\qquad
H_0=H_{\mathrm{cur}}\otimes I_{\mathcal M},
\qquad \dim\mathcal M=2^{N-1}.
\tag{1}
$$

Because the affine weight $\rho=[1,\ldots,1]$ is self-conjugate, identify the paired current module with $\mathrm{HS}(V_\rho)$. On the regular Cartan alcove, current-factor sections are Hilbert–Schmidt operator fields $X(h)$ satisfying

$$
[J_0^H,X(h)]=0
$$

for each residual Cartan generator. The left-right vector current is $Q_nX=[J_n,X]$. The cone is

$$
\mathscr P=\{X:X(h)\geq0\ \text{for almost every }h\}.
\tag{2}
$$

It is self-dual in the Cartan-neutral Hilbert space with measure $J(h)\,dh$. Cartan neutrality simply makes each positive operator block diagonal in its Cartan weights. Weyl and periodic-gauge transitions act by unitary conjugation on $X$, so (2) is a global cone. No positivity condition is imposed on the multiplicity factor $\mathcal M$.

Strict cone positivity means $X(h)$ is faithful almost everywhere. If its kernel were nonzero on a set of positive measure, a measurable rank-one positive field in that kernel would have zero inner product with $X$. Conversely, faithfulness almost everywhere makes its pairing with any nonzero positive field strictly positive.

## Local normal-ordered split

First restrict the holonomy coordinate to a connected domain $\Omega$ compactly contained in the regular alcove, with a Dirichlet boundary. This is a cut in a finite-dimensional gauge coordinate, not a new physical spatial boundary. All covariant inverse-square coefficients are then bounded, and the original scalar subtraction is unchanged.

For a complex current mode $J$ and its adjoint, a symmetric electric pair has the Hilbert–Schmidt action

$$
\frac12\left(\operatorname{ad}_{J^\dagger}\operatorname{ad}_J
+\operatorname{ad}_J\operatorname{ad}_{J^\dagger}\right)X
=\left\{\frac{J^\dagger J+JJ^\dagger}{2},X\right\}
-J^\dagger XJ-JXJ^\dagger.
\tag{3}
$$

All coefficients multiplying these pairs are nonnegative. At trivial holonomy and positive Fourier index,

$$
\operatorname{ad}_{J_{-n}^a}\operatorname{ad}_{J_n^a}X
-\kappa nX
=\{J_{-n}^aJ_n^a,X\}
-J_{-n}^aXJ_n^a-J_n^aXJ_{-n}^a.
\tag{4}
$$

Thus the logarithmic scalar is canceled before the split is used. At nontrivial holonomy, normal ordering also produces convergent zero-current and scalar terms; their hard-mode coefficients are $O(n^{-3})$. Keep every soft mode in its raw symmetric form and normal order only the hard part.

The resulting local operator can be written

$$
H_{\mathrm{cur},\Omega}=K_\Omega-\Phi_\infty,
\qquad
K_\Omega=K_{\mathrm{rad},\Omega}+\{h_\infty(h),\cdot\},
\tag{5}
$$

where real scalar potentials may be included as half-scalars in $h_\infty$. Its one-chiral operator consists of the free covariant Sugawara operator, the positive normal-ordered sum $\sum wJ_{-n}J_n$, the raw positive soft terms, and the convergent normal-ordering drift. It preserves affine grade. On $\Omega$,

$$
c_\Omega L_0-C_\Omega
\leq h_\infty(h)\leq C'_\Omega(L_0+1),
\qquad c_\Omega>0.
\tag{6}
$$

The linear zero-current terms are absorbed using the Sugawara bound on $J_0^2$ and an arbitrarily small multiple of $L_0$. The positive quadratic sums obey the upper bound by the same current-energy identity.

The map $\Phi_\infty$ is the increasing sum of completely positive current jumps,

$$
\Phi_R(X)=\sum_{\nu\in\mathcal I_R}w_\nu(h)
\left[J_\nu XJ_\nu^\dagger+J_\nu^\dagger XJ_\nu\right],
\qquad w_\nu(h)>0,
\tag{7}
$$

where adjoint pairs and all soft modes are retained. Each jump preserves the Cartan-neutral operator space. The precise positive coefficient is inherited from the electric form; its value is irrelevant for the strictness argument, while its positivity and inverse-square decay are essential.

Keep $K_\Omega$ fixed and truncate only (7): $H_R=K_\Omega-\Phi_R$. This is different from changing the kinetic part together with every cutoff. Relative to the usual partially renormalized current Hamiltonian, it adds the omitted positive annihilation sum, together with a uniformly controlled convergent drift tail. The old current-tail estimate therefore gives common coercivity and, after one sufficiently large scalar shift,

$$
H_R+\lambda\geq c(K_\Omega+\lambda),\qquad c>0,
\tag{8}
$$

uniformly in $R$. The high-current tails tend to zero in the common energy-form norm. This is the same fixed-circumference estimate used in the massless current closure; no new thermodynamic bound is asserted.

## Positivity that survives the ultraviolet limit

The semigroup of $K_\Omega$ preserves (2). Its rotor part has a positive killed heat kernel. Along a holonomy path, the one-chiral evolution acts by a congruence $X\mapsto VXV^\dagger$. Finite-grade approximations make this an ordinary matrix Feynman–Kac statement; the grade bound (6) and closed-form convergence preserve cone positivity. Consequently $(K_\Omega+\lambda)^{-1/2}$ also preserves the cone by its Laplace representation.

Define the bounded form sandwich

$$
B_R=(K_\Omega+\lambda)^{-1/2}\Phi_R(K_\Omega+\lambda)^{-1/2}.
$$

It is self-adjoint and cone preserving. Equation (8) gives $B_R\leq(1-c)I$ as an ordinary form inequality. Cone positivity controls its negative spectral edge too. For a self-adjoint Hilbert–Schmidt field $Z=Z_+-Z_-$,

$$
|\langle Z,B_RZ\rangle|
\leq\langle |Z|,B_R|Z|\rangle,
\qquad \||Z|\|_2=\|Z\|_2.
$$

The same bound applies to real and imaginary parts. Hence $\|B_R\|\leq1-c$ uniformly. The current-tail convergence gives norm convergence $B_R\to B_\infty$. Every $B_R$ and its limit preserve the cone, and their resolvent Neumann series consist of cone-positive terms:

$$
(H_{\mathrm{cur},\Omega}+\lambda)^{-1}
=(K_\Omega+\lambda)^{-1/2}
\sum_{j=0}^\infty B_\infty^j
(K_\Omega+\lambda)^{-1/2}.
\tag{9}
$$

Moreover $B_\infty-B_R$ is cone preserving. Equation (9) therefore retains, with a positive coefficient, every finite jump word formed from any fixed collection of current modes. This is the ultraviolet-stable ingredient: strict contributions are not inferred merely from strictness at each finite cutoff.

## Ergodicity from affine-current words

Let $X,Y$ be two nonzero positive fields on $\Omega$. To obtain positive finite-rank inputs below them, use rank-one pieces from their spectral decompositions. It would be incorrect to use $P_EX P_E\leq X$ for finite-grade projections; that operator inequality is generally false.

Positive rotor heat propagation connects the holonomy supports of the chosen rank-one pieces. A positive heat interval for $h_\infty$ is injective and exponentially smooths affine grade by (6). The resulting vectors are analytic for each fixed finite Fourier current, using the usual current energy bound and the fact that $J_n$ shifts grade by $n$.

The representation $V_\rho$ is irreducible. Currents with Fourier indices $1,-1$, with all color components, generate the affine algebra: their commutators give the zero modes and then all higher modes. Thus some finite current word has a nonzero matrix element between the two heat-smoothed vectors. Otherwise every polynomial word, and hence every current-unitary word by analyticity, would have zero matrix element, contradicting irreducibility.

Insert small positive heat intervals between the factors of this word. Its nonzero matrix element persists by continuity. The corresponding term of (9), expanded using the positive heat integral for each inverse power of $K_\Omega+\lambda$, has a strictly positive contribution. In the holonomy-dependent problem the killed rotor paths can be restricted to a neighborhood of a chosen interior path. Their weight is positive, and current coefficients are bounded and positive there. The finite smoothed word remains nonzero on a set of positive integration measure. Therefore

$$
\langle X,(H_{\mathrm{cur},\Omega}+\lambda)^{-1}Y\rangle>0
\quad(X,Y\in\mathscr P\setminus\{0\}).
\tag{10}
$$

The argument uses only positive finite words of the actual current generators. It works at every rank and makes no reference to a proposed infrared boundary condition.

## Alcove exhaustion and the global ground

Enlarge the regular Dirichlet domain $\Omega$. The killed rotor path representation includes all paths from a smaller domain, and every inserted jump map is cone positive. Thus the larger-domain kernels and resolvents dominate the smaller-domain ones in cone order. This comparison uses the same local scalar subtraction; cutting only the holonomy coordinate creates no new ultraviolet spatial seam.

The [wall-capacity core](wall-capacity.md) identifies exhaustion by these interior domains with the inherited global current-form closure. Consequently the full semigroup preserves the cone, and its resolvent retains the strictly positive pairing (10) from any connected interior domain containing nonzero parts of both supports. This proves cone ergodicity of $H_{\mathrm{cur}}$.

The fixed-circle construction gives compact resolvent, so its lowest spectral value is an eigenvalue. The Perron–Frobenius–Faris theorem for self-dual cones now gives a simple strictly positive ground vector. A convenient precise formulation is [Miyao, arXiv:1402.5202v4, Appendix A, Theorem A.2](https://arxiv.org/html/1402.5202): cone ergodicity of a self-adjoint positivity-preserving semigroup with a ground eigenvalue is equivalent to a unique strictly positive ground. Its abstract theorem is used here after establishing the current-model hypotheses; no Holstein–Hubbard dynamics is imported.

Thus there is a unique normalized current-factor ground field $X_L(h)$, with

$$
\boxed{X_L(h)\geq0\ \text{and}\ \ker X_L(h)=\{0\}
\quad\text{for almost every }h.}
\tag{11}
$$

The current center operator acts by holonomy pullback and unitary conjugation, with the phase calibrated on the positive free current ground at the center-fixed holonomy. It preserves the cone. Simplicity forces it to act on $X_L$ by a phase, and positivity makes that phase $+1$.

Combining this with the multiplicity center action in [ramond-current-factor.md](ramond-current-factor.md) gives the exact fixed-circle ground-space statement

$$
\boxed{
\dim P^{\mathrm{gs}}=2^{N-1},\qquad
\dim P_k^{\mathrm{gs}}=d_N(k),\quad
d_N(k)=\#\{S\subseteq\{1,\ldots,N-1\}:\sum_{j\in S}j=k\pmod N\}.
}
\tag{12}
$$

This fixes a finite-circle vacuum multiplicity. It does not assert a uniform gap or rule out additional zero-energy-density branches in an infinite-volume limit.

## Projected derivative as a physical-band limit

To apply (11) to the mass response, the bare bilinear must be related to the analytic derivative of [mass-domain.md](mass-domain.md). One must not simply discard the infinite high-mode conjugation commutator: its individual terms need not exist on the ground-state form domain.

Instead send the auxiliary high/low split scale $Q$ to infinity **at fixed $N,L,g$**. Let $K_Q$ be the one-particle derivative of the high-mode rotation. Its symbol is $O(1/q)$ above $Q$, and hence

$$
\|K_Q\|\leq C/Q,
\qquad
\|K_Q\|_{\mathrm{HS}}\leq C_{N,L}Q^{-1/2}.
\tag{13}
$$

The divided soft-charge correction and the radial connection derivative have the stronger bounded-operator estimate $C_{N,L}/Q$, because their symbols contain a momentum derivative $O(q^{-2})$. On any fixed ground eigenspace the corresponding response forms therefore tend to zero, by Cauchy–Schwarz against its finite soft and radial form norms.

For a hard charge mode, the one-particle derivative is a commutator of its bounded shift/color matrix with $K_Q$. Its operator and Hilbert–Schmidt bounds are those in (13), uniformly in the current index. Quadratic CAR and Pauli filling consequently give

$$
\|\delta Q_{n,Q}\psi\|
\leq C_{N,L}Q^{-1/2}\|(\mathcal E+1)^{1/2}\psi\|.
\tag{14}
$$

Here $\mathcal E$ is the fixed massless free comparison energy. The reference charge obeys

$$
\|Q_n\psi\|\leq\sqrt{a_n}+\sqrt{b_n}
+\sqrt{\kappa dn}\,\|\psi\|,
\qquad \sum_n(a_n+b_n)\leq C_N\langle\mathcal E+1\rangle.
$$

Multiplying the cross response by $n^{-2}$ is summable: the excitation terms use weighted Cauchy–Schwarz, and the vacuum term uses $\sum_{n\geq1}n^{-3/2}<\infty$. Thus the hard interaction response on a fixed bounded-energy ground space is $O_{N,L,g}(Q^{-1/2})$.

The high free vacuum scalar has zero first derivative at zero mass. Scalar terms from a finite nonchiral zero-mode reference block must still be tracked: once $Q$ exceeds that block, a charge contraction linking it to the high rotation requires a current index of order $QL$. Its weighted tail tends to zero by (13)–(14). Any remaining holonomy-independent scalar derivative is common to all sectors. The holonomy-dependent residual tends to zero.

Changing one finite split to another changes the analytic derivative by a valid bounded finite-mode form commutator, which vanishes on the ground eigenspace. Therefore its restriction is split independent, and the preceding estimates prove

$$
\boxed{
P^{\mathrm{gs}}\mathfrak vP^{\mathrm{gs}}
=\lim_{Q\to\infty}P^{\mathrm{gs}}V_Q^{\mathrm{low}}P^{\mathrm{gs}}
+b_LP^{\mathrm{gs}},
}
\tag{15}
$$

in norm on this finite-dimensional space. The common scalar $b_L$ cancels from sector slopes. Equation (15) is obtained from convergent derivative forms; it is not an application of an undefined continuum commutator to a ground vector.

## Strict SU(2) fixed-circle response

For SU(2), [the Ramond CAR calculation](current-gluing-response.md) identifies the projected physical-band mass **density** $V_Q^{\mathrm{low}}/L$ with the two eigenvalues of $S=i\gamma_L\gamma_R$ times

$$
\sigma_{L,Q}=
\frac1L\int_{\mathcal A}J(h)\,dh
\sum_{|n|\leq QL/(2\pi),a}
\operatorname{Tr}\left[X_L(h)F_n^aX_L(h)F_n^{a\dagger}\right],
\tag{16}
$$

where the display uses unshifted Fourier notation. In a Cartan background, replace its sharp indicator by the nonnegative covariant weights $1-\chi(q_{n,\alpha}(h)/Q)$ inherited from $V_Q^{\mathrm{low}}$, pairing conjugate root modes. These weights increase to one and include every zero-mode matrix once $Q$ exceeds the bounded holonomy shift. This is the smooth cutoff version used in (15). Each unweighted summand is

$$
\|X_L(h)^{1/2}F_n^aX_L(h)^{1/2}\|_{\mathrm{HS}}^2\geq0.
$$

Faithfulness (11) makes a nonzero zero-mode summand strictly positive almost everywhere. Thus a fixed finite band already gives $\sigma_{L,Q}>0$. Choosing increasing cutoff functions, every further mode contributes nonnegatively. Equation (15) and the finite analytic response imply that the increasing limit is finite:

$$
0<\sigma_L:=\lim_{Q\to\infty}\sigma_{L,Q}<\infty.
\tag{17}
$$

The source's fixed normalization multiplies (16) by its fixed positive conversion factor if a different continuum bilinear convention is used; it does not affect strictness. The two integrated derivative eigenvalues are therefore $b_L\pm L\sigma_L$ in this normalization. The center calibration and positive-mass sector ordering fix which sign is the revised reference sector. Consequently

$$
\boxed{\partial_{m+}D_{2,1}(L;0,g)>0\qquad(L,g>0).}
\tag{18}
$$

The analytic fixed-circle family then has $D_{2,1}(L;m,g)>0$ for sufficiently small positive $m$ at that fixed $L$. The allowed interval and the positive slope may deteriorate with $L$. In particular, (18) does not prove a positive string tension, an extensive slope, or the input's bulk-first small-mass limit.

For higher rank the same faithful current ground applies, but the mass field has $N-1$ adjoint intertwiner channels. Their finite Gram matrix can be analyzed using (15) and (11); its normalization, center covariance and Clifford action are treated in the separate mass-matrix route. No sine weights are inferred from current-ground uniqueness alone.
