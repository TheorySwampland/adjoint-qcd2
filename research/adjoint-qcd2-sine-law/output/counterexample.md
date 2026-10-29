# Negative resolution of the specified sine law proposition

Date: 2026-10-29. **The proposition as written is false already for $N=2$.** The derivation below is complete within this research record and awaits independent review.

The obstruction is the stipulated reference sector: the problem fixes bare link-zero N-ality $p=0$, while the positive-mass center orientation selected by the regulator is shifted by one at rank two. The argument retains the literal Hamiltonian, its untruncated gauge Hilbert space, and its specified order of limits. It does not retune the mass or relabel the input.

## Decisive inequality

For every fixed $L,g,m>0$, the displayed Hamiltonian in the input obeys

$$
\boxed{\displaystyle
\limsup_{\substack{M\to\infty\\M\ \mathrm{even}}}
\left[E_{2,1}(M,L;m,g)-E_{2,0}(M,L;m,g)\right]\leq0.}
\tag{1}
$$

If the input's inner continuum limits exist, they are therefore nonpositive at every $L$. Dividing by positive $L$ preserves that sign. Any subsequent infinite-circumference tension limit is also nonpositive. This contradicts the demanded $T_{2,1}(m,g)>0$ throughout a small positive mass interval. A failure of a required limit already violates the proposition's existence clause.

Thus no choice of $\delta_2>0$ can satisfy the stated proposition. No proof of a nonzero condensate, no interchange of limits, and no extrapolation from heavy mass is needed for this contradiction.

## Exact blocking and the sector shift

Write $M=2K$. Gauge-fix each even link and retain the coarse link

$$
V_r=U_{2r}U_{2r+1}.
$$

Transport the odd Majorana to its even endpoint, giving two real components $e_r,o_r$ at each coarse site. The remaining Gauss charge is $Q_{e,r}+Q_{o,r}$. This is an exact Haar-unitary transformation of the physical Hilbert space, including all gauge representations.

Let $E_r$ be the retained link's canonical electric generator. In these variables the original electric form is

$$
H_{E,f}=\frac{g^2a}{2}\sum_r\left[(E_r-Q_{o,r})^2+E_r^2\right].
\tag{2}
$$

Define a comparison Hamiltonian on the **same finite physical Hilbert space** by keeping the identical fermion operator and replacing (2) with

$$
H_{E,W}=g^2a\sum_rE_r^2.
\tag{3}
$$

The paired fermion operator is exactly a spatial Wilson-Majorana operator at spacing $2a$, mass $m$, and velocity $v=1-ma$. At fixed $m,L$, $v>0$ for all sufficiently large $K$.

The retained links are the original odd links. Gauss law changes the link N-ality by $s_N=N(N-1)/2\pmod N$ between adjacent fine sites. Therefore the coarse center label is exactly

$$
q=p-s_N\pmod N.
\tag{4}
$$

For $N=2$, the input's bare $p=1$ is coarse $q=0$, and bare $p=0$ is coarse $q=1$. This relation holds on the entire physical Hilbert space, rather than only on a free-vacuum line. The [blocking derivation](../work/blocked-gauge.md) includes the reconstruction map, electric identity, common form domain, and center action.

## Exact ordering of the comparison model

For every coarse gauge history the Wilson fermion trace is positive at $m>0$. Its spatial matrices can be written as a real antisymmetric derivative $\mathsf D$ and a real symmetric mass matrix

$$
\mathsf M=mI+vW\geq mI,
\qquad W\geq0.
$$

Temporal gauge transport acts identically on the two real components through $R\in\mathrm{SO}(K(N^2-1))$. The finite Gaussian trace is real. Its squared determinant identity shows that a zero would produce an antiperiodically twisted zero mode of a Euclidean operator congruent to

$$
\gamma_0\partial_\tau+\gamma_1\mathsf D(\tau)+\mathsf M(\tau).
$$

Its derivative part is skew-adjoint and its Hermitian part is at least $mI$, so such a zero mode is impossible. Scaling the spatial derivative and Wilson term to zero preserves nonvanishing. At the resulting onsite endpoint the trace is

$$
e^{-\beta mn/2}\det(I+e^{\beta m}R)>0,
\qquad n=K(N^2-1),
$$

because the nonreal eigenvalues of $R$ occur in conjugate pairs and its $-1$ eigenvalue has even multiplicity. This fixes the sign for every history, including time-dependent noncommuting links.

The electric heat kernel and Haar Gauss projection have positive weights. Consequently all center-twisted comparison traces satisfy

$$
W_b^W(\beta)=\operatorname{Tr}_{\mathrm{phys}}(Z_W^b e^{-\beta H_W})>0.
$$

Fourier projection onto coarse sectors gives $Z_q^W\leq Z_0^W$, and hence

$$
E_q^W(K)\geq E_0^W(K).
\tag{5}
$$

The [canonical positivity proof](../work/continuum-positivity.md) supplies the exact trace identity, spin-matrix congruence, boundary condition, and finite-cutoff Feynman–Kac argument. It invokes no continuum universality assumption. The original fine-site pointwise Trotter integrand need not be positive; its signs are not used to establish (5).

## Transfer to the original regulator

The electric forms (2) and (3) are different at nonzero cutoff. Their equality in the required sector differences is proved by direct finite-CAR estimates, rather than presumed from their classical continuum actions.

After common, sector-independent vacuum subtractions, both Coulomb interactions have a high-momentum form tail bounded by

$$
C_{g,L,m}R^{-1/2}(\mathcal E_K+1)
$$

uniformly in $K$. Here $\mathcal E_K$ counts free excitation energy with weights comparable to physical momentum. At fixed low covariant momentum $s$, their charge difference is

$$
Q_{f,n}-J_n=(e^{-is/(2K)}-1)q_{o,n}.
$$

The prefactor cancels the inverse-derivative pole even at a Weyl wall. The remaining low-mode form difference tends to zero. The radial derivative differs by $-Q_{o,\mathrm{tot}}^{\mathfrak t}/(2K)$, whose norm is $O(K^{-1/2})(\mathcal E_K+1)^{1/2}$; its rotor-form contribution also tends to zero. The holonomy-dependent difference of the vacuum scalars vanishes uniformly, leaving only a sector-independent scalar.

Positivity of the retained low Coulomb modes and the uniform high-tail estimate provide coercive lower bounds. Smooth trial states supported away from the walls give uniform upper bounds in both center sectors. One can therefore use each normalized ground state as a trial state for the other model. First take $K\to\infty$ at fixed mode threshold $R$, then $R\to\infty$. This yields

$$
\boxed{\displaystyle
\left[E^f_1(K)-E^f_0(K)\right]
-\left[E^W_0(K)-E^W_1(K)\right]\longrightarrow0.}
\tag{6}
$$

All constants here are allowed to depend on fixed $L,g,m>0$. Both parities of $K$ are included. No electric-representation cutoff is introduced. The subtractions cancel in (6) and do not modify the Hamiltonian appearing in the proposition.

The [sector comparison](../work/sector-form-limit.md) contains the full argument, using the [finite-CAR estimate](../work/lattice-current.md) and [exact blocking geometry](../work/blocked-gauge.md). Combining (5) with (6) proves (1).

## Scope of the resolution

The source convention discrepancy explains why this counterexample arises. The original SU(2) paper uses a center generator with an extra minus sign relative to bare link-zero N-ality. The later source drops that sign but reverses even/odd link parities when citing the positive-heavy-mass calibration. The input fixes the later bare label explicitly. See the [equation-by-equation comparison](../work/sector-convention.md).

The result resolves that fixed candidate formulation. It does not disprove a sine law defined relative to the actual positive-mass vacuum, and it does not establish the individual continuum or thermodynamic limits. The conditional all-rank infrared spectrum obtained earlier remains a separate result in [infrared-result.md](infrared-result.md).

The essential verification is the chain of exact blocking, canonical Wilson positivity, uniform sector comparison, and the logical contradiction above. The argument is analytic; no lattice diagonalization, DMRG, tension fit, or assumption of mass adiabatic continuity is used. Independent review of the derivation remains outstanding.
