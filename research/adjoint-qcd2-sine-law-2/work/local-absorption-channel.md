# A blockwise local source-absorption channel

Date: 2026-10-29. Status: exact source dephasing, multiplicity tracing, and a norm-preserving two-collar channel built from physical-local CAR implementing multiplets. This consumes the color environment once and inserts no independent workspace circle or new sharp fermion seam. The channel's quantitative full-energy estimate is isolated below; implementability and a finite vacuum cost alone do not establish that estimate.

## The charged target form

After the two-anchor sewing and the comparison that retains the local scalar subtraction, write the relevant space as

$$
\mathcal H_{\mathrm T}\otimes\mathcal H_{\mathrm e},
\qquad
\mathcal H_{\mathrm e}\simeq
\bigoplus_{\mathbf R}
(V_{R_A}\otimes V_{R_B})\otimes\mathcal M_{\mathbf R},
\quad \mathbf R=(R_A,R_B).
\tag{1}
$$

Here $\mathcal H_{\mathrm T}$ contains the target gauge coordinates and fermions. The environment actions are the genuine commuting endpoint actions $J_A,J_B$. Their representation factors, not an additional copy of the original complementary Fock space, are the sources to absorb.

Let $H_{\mathrm T}^{\mathrm{ch}}$ denote the actual charged-target Hamiltonian. Its environment dependence is through $J_A,J_B$, including their source-frame transports in a reduced description. In an unreduced canonical description the environment enters the Gauss constraints, while the differential and hopping operators act on target variables. The singlet multiplicity in (1) is a spectator.

This statement does not concern the entire transformed incoming Hamiltonian or arbitrary environment/collar interaction terms. Those terms must first be bounded in the sewing comparison. A lower bound for a discarded environment Hamiltonian must be used before forgetting that operator.

## Dephasing is energy preserving here

Let $P_{\mathbf R}$ be the full isotypic projection for the $G_A\times G_B$ environment representation. It may be defined by the two character integrals. Full isotypic labels are needed: inequivalent irreducibles can have the same quadratic Casimir.

Each $P_{\mathbf R}$ commutes with every component of $J_A,J_B$. In the output tensor frame it is independent of all target coordinates. Therefore it reduces the closed charged-target form:

$$
P_{\mathbf R}H_{\mathrm T}^{\mathrm{ch}}
\subset H_{\mathrm T}^{\mathrm{ch}}P_{\mathbf R}.
\tag{2}
$$

The same statement holds for the target Gauss constraints, center-sector projections, target local free-energy forms, and long-core observables. A source-frame connection is a matrix combination of the source generators and hence does not mix isotypic labels.

In the original input variables, the pullback of $P_{\mathbf R}$ depends on the holonomies through the sewing unitary. The pulled-back Hamiltonian has the conjugate connection as well; equation (2) is unchanged. Differentiating that pulled-back projector while omitting the connection would be an inconsistent representation of the same operator.

For a physical charged-target density $\rho$, define

$$
\mathcal D(\rho)=\sum_{\mathbf R}P_{\mathbf R}\rho P_{\mathbf R}.
\tag{3}
$$

The sum converges in trace norm for positive trace-class $\rho$. It preserves normalization, the charged Gauss kernel, the sector, the charged-target energy, and the unconditional expectations of every target local energy functional used in the sewing estimate. It also preserves the source-Casimir moment.

No claim is made that (3) preserves the expectation of an operator acting nontrivially on environment multiplicities or mixing the source labels. Such an operator is not $H_{\mathrm T}^{\mathrm{ch}}$ as specified above.

## Trace only the singlet multiplicity

Within a block, set

$$
\rho_{\mathbf R}
=\operatorname{Tr}_{\mathcal M_{\mathbf R}}
\bigl(P_{\mathbf R}\rho P_{\mathbf R}\bigr).
\tag{4}
$$

This is an unnormalized density on
$\mathcal H_{\mathrm T}\otimes V_{R_A}\otimes V_{R_B}$. Its trace is the block probability. Because $\mathcal M_{\mathbf R}$ is gauge singlet and the target form is the identity on it, (4) preserves every target/source expectation under discussion and remains supported in the charged physical space.

This is where the infinite complementary fermion information is consumed. It was part of $\mathcal H_{\mathrm e}$ in (1); its charged part is retained in $V_{R_A}\otimes V_{R_B}$, and its remaining multiplicity is traced. There is no residual requirement to insert the original $\mathcal F_\perp$ as an independent physical buffer.

## Fixed-source physical-local implementation

For one center-neutral irrep $R$, choose an even physical Dirichlet shift of finite corank in a collar $I$. It acts on both real Majorana components, is color independent, and fixes the physical test functions outside $I$. The [physical-shift calculation](physical-shift.md) proves the Hilbert–Schmidt polarization condition and its energy-weighted version.

The general CAR implementability result gives a Hilbert space of isometries for such an endomorphism; its gauge representation is an exterior defect representation, up to a determinant character. For $\mathrm{SU}(N)$ the character is trivial. These are the relevant conclusions of [Binnenhei, physics/9701009, Theorem 3.3 and Section 4](https://arxiv.org/html/physics/9701009v1) and [Binnenhei, math/9904127, Theorem 2.3](https://arxiv.org/html/math/9904127v1). They provide algebraic implementation, not the full interacting energy estimate below.

Choose an orthonormal implementing multiplet carrying $R$,

$$
V_{R,a}^\dagger V_{R,b}=\delta_{ab}I,
\qquad
U(g)V_{R,a}U(g)^\dagger
=\sum_b D_R(g)_{ba}V_{R,b}.
\tag{5}
$$

The representation embedding may be chosen in an even defect sector, using the parity adjustment in screening-buffer.md. If necessary, enlarge the even shift by a fixed number of orbitals. Its size can obey

$$
J_R^2\leq C_N[1+C_2(R)].
\tag{6}
$$

For physical test fields supported outside the collar, the endomorphism is the identity. Its implementing relation therefore makes an even $V_{R,a}$ commute with the exterior physical field algebra. In the Fock representation it is a bounded operator in the corresponding local von Neumann algebra or its equivalent twisted-duality description. It is not a proper isometry in a finite Clifford algebra.

Define

$$
W_R:V_R\otimes\mathcal H_{\mathrm T}\longrightarrow\mathcal H_{\mathrm T},
\qquad
W_R(e_a\otimes\psi)=V_{R,a}\psi.
\tag{7}
$$

Equation (5) proves that (7) is an isometry and a gauge intertwiner. It preserves arbitrary source/target entanglement; no empty-buffer or Gaussian-state condition is involved. The output is a state on the existing target field algebra, so (7) introduces no sharp tensor-product fermion boundary.

The gauged implementation uses paths inside $I$ from the assigned source anchor. The source frame and the implementing multiplet must be transported together. Exact exterior electric preservation then requires the corresponding local gauge-dependent implementation and its form-domain statement, not just global color covariance of (5).

## Two collars and a trace-preserving channel

For fixed $\mathbf R=(R_A,R_B)$, take disjoint collars and even multiplets at their two anchors. With a fixed order, define

$$
W_{\mathbf R}(e_a\otimes e_b\otimes\psi)
=V^A_{R_A,a}V^B_{R_B,b}\psi.
\tag{8}
$$

The orthonormality in (5) gives $W_{\mathbf R}^\dagger W_{\mathbf R}=I$. Gauge covariance at the separate anchors makes it an intertwiner for both Gauss constraints. The even local implementations commute in disjoint collars.

The full output channel is

$$
\boxed{\quad
\mathcal A(\rho)
=\sum_{\mathbf R}W_{\mathbf R}\rho_{\mathbf R}W_{\mathbf R}^\dagger,
\qquad
\operatorname{Tr}\mathcal A(\rho)=1.
\quad}
\tag{9}
$$

Every summand lies in the uncharged target physical Hilbert space and retains the prescribed center sector. All source representations are center neutral, and the local construction changes no link N-ality.

The ranges for different $\mathbf R$ need not be orthogonal. They form a classical completely positive sum after the energy-preserving dephasing (3). Consequently no source-coherent direct-sum implementing isometry, empty marker orbitals distinguishing different irreps, or estimate of cross-$\mathbf R$ energy matrix elements is needed. Only the within-block isometry (8) is required.

For any exterior target observable $O$ commuting with both local multiplets,

$$
W_{\mathbf R}^\dagger O W_{\mathbf R}
=I_{R_A}\otimes I_{R_B}\otimes O.
\tag{10}
$$

Thus the channel preserves its expectation exactly. Once the local gauged implementation has the corresponding electric-domain property, (10) applies to the long-core electric forms as well.

## Quantitative energy statement

The energy statement for the **actual physical-local implementation**, with constants independent of the circumference and of $R$, is

$$
\begin{aligned}
W_{\mathbf R}^\dagger H_{\mathrm T}^{\mathrm{phys}}W_{\mathbf R}
\leq{}&H_{\mathrm T}^{\mathrm{ch}}(\mathbf R)
+C_{N,m,g,\ell}\bigl[1+C_2(R_A)+C_2(R_B)\bigr]\\
&+C'_{N,m,g,\ell}
\bigl(\mathfrak F_{I_A}+\mathfrak F_{I_B}
+\text{controlled collar mean forms}\bigr).
\end{aligned}
\tag{11}
$$

All quantities on the right are input forms, and the estimate holds for arbitrary within-block source correlations. Its free part is proved in [physical-occupied.md](physical-occupied.md); its covariant electric part, including the mean square and exterior domain, is proved in [absorption-electric.md](absorption-electric.md). A finite vacuum preparation energy for $V_{R,a}\Omega$ alone would be weaker than (11).

The two-anchor source moment and the unconditional local energy bounds control the expectation of the right side after summing over $\mathbf R$. Dephasing does not change those unconditional bounds. Equation (11), including the physical electric mean and the closed-form domain, gives

$$
\operatorname{Tr}\bigl(H_{\mathrm T}^{\mathrm{phys}}\mathcal A(\rho)\bigr)
\leq\operatorname{Tr}\bigl(H_{\mathrm T}^{\mathrm{ch}}\rho\bigr)+C_{N,m,g,\ell}.
\tag{12}
$$

No conditional translation hypothesis remains at this stage.

One can first apply (11) to finitely many source blocks and smooth finite-energy input cores. A common lower bound for the target Hamiltonian then allows monotone/Fatou control of the positive shifted form, and the finite first source-Casimir moment makes the summed bound finite. Closing the form gives the full channel output in its energy domain. The established continuum form core subsequently supplies finite-regulator recovery trial states. A proper Cuntz isometry on every finite Clifford module is neither available nor required by this continuum-first variational argument.

## Current conclusion

Equations (3)–(10) give the exact normalized channel and remove the environment bookkeeping, source-coherence, workspace-reset, and new-fermion-seam obstacles. The complementary fermion space is used once in the genuine representation decomposition, and only singlet multiplicity is discarded.

The companion free and electric estimates now supply (11). Together with the [charged sewing comparison](charged-sewing.md), the channel gives the upper joining inequality used in [continuum-thermodynamic.md](continuum-thermodynamic.md). The complete derivation remains subject to independent review.

