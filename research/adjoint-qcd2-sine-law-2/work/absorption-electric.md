# Physical electric form after occupied source encoding

Date: 2026-10-29. Status: the physical-local source channel has a controlled full electric cost on the actual source-correlated sewing family. The proof retains pairing, creation leakage, the quadratic Wick contraction, the mean-electric connection, and exact exterior preservation. Its companion occupied-state free-energy and domain estimate is now supplied by [physical-occupied.md](physical-occupied.md). The pre-absorption comparison is recorded in [charged-sewing.md](charged-sewing.md); together these estimates give its uniform joining inequality. The derivation remains subject to later independent review.

## Controlled input

Use the two-anchor sewn family, with genuine compact-group source representations $R_A,R_B$ and fixed encoding collars. Its available estimates are

$$
\langle C_2(R_A)+C_2(R_B)\rangle\leq C,
\qquad
\langle\mathfrak F_I\rangle\leq C,
\qquad
\langle K^\nabla\rangle/L\leq C.
\tag{1}
$$

Here $\mathfrak F_I$ is the unconditional regional free-energy functional in [local-encoding-energy.md](local-encoding-energy.md). It is not the energy of each source-conditioned sector. The source projectors may be correlated with the target fermions and with the holonomies.

The occupied-buffer isometry $\mathcal W$ acts in scalar massive quasiparticle coordinates by reserving finitely many Dirichlet orbitals and inserting the source multiplet. It has

$$
q_R^2\leq C_N[1+C_2(R)]
$$

and is exactly the identity on the quasiparticle CAR outside the encoding interval $I$. Its physical Majorana action has massive-polarization tails. The [local free-energy theorem](local-encoding-energy.md) already controls its free-energy cost on (1).

## Full centered current form

Let

$$
G_I(x,y)=\min(x,y)-xy/\ell,\qquad x,y\in I=(0,\ell),
$$

extended by zero. The physical vector current is used, including both chiral components. Write

$$
V_I^{\mathrm{ren}}
=\left[\frac{g^2}{2}\int dx\,dy\,
G_I(x,y)\rho(x)\cdot\rho(y)\right]_{\Omega_m\text{-sub}}.
$$

The new [local physical-current theorem](local-current-form.md) proves the all-state form estimate

$$
|V_I^{\mathrm{ren}}[\Psi]|
\leq C_{N,m,g,\ell}\sum_{r\geq0}a_r
\langle(\mathcal N_{I_r}+1)^2\rangle_\Psi,
\qquad a_r\leq C e^{-c m2^r\ell},
\tag{2}
$$

where $I_0$ is an enlarged collar, $I_r$ are dyadic enlargements, and the sequence terminates at the full circle. The regional Pauli estimate converts the right side into $C(1+\langle\mathfrak F_I\rangle)$.

The proof is a Wick-kernel argument. The pair-density map satisfies $TT^\dagger\leq C(|D|+1)$. The Dirichlet Green operator makes the pair-to-pair block bounded and the four-creation block Hilbert–Schmidt. Its piecewise linear sections bound the three-creation/one-annihilation block. The quadratic contraction is the bounded kernel $G_I\odot P_m$; its pairing block is Hilbert–Schmidt because the diagonal profile vanishes at the collar endpoints. Exponential decay of separated massive-projection legs gives the dyadic localization. All terms of degree two and four are retained.

Every $I_r$ contains the support of the scalar shift. Therefore its local quasiparticle number is preserved by the shift and increased exactly by the inserted $q_R$ on the encoding range. The identity also holds for its square. Equation (2) consequently gives

$$
\boxed{\quad
\left|\langle\mathcal W^\dagger V_I^{\mathrm{ren}}\mathcal W\rangle\right|
\leq C_{N,m,g,\ell}\left[
1+\langle\mathfrak F_I\rangle+\langle C_2(R)\rangle\right].\quad}
\tag{3}
$$

The same bound applies to the input centered form. Thus their difference is uniformly finite on (1). This is a bound on the full output physical charge square, not the square of $\mathcal W^\dagger Q\mathcal W$. It removes the earlier centered-current obstruction for occupied, source-correlated states.

## Shared vacuum subtraction in the sewing collar

The short environment must be retained with its local scalar subtraction during the electric comparison. Dropping its raw positive electric form would leave an uncanceled scalar proportional to its length times the ultraviolet logarithm.

The leading scalar coefficient can be compared before that step. In one common local color frame, the outgoing target and environment currents have real antisymmetric one-particle color/flavor matrices

$$
A_i(x)=O(x)^T A_i^{(0)}O(x),\qquad i=T,\perp,
$$

where the orthogonal mixing $O$ is smooth across a collar and acts identically on both continuum chiral components. Their universal current-contraction coefficient is proportional to

$$
\sum_i\operatorname{tr}[A_i(x)A_i(y)].
$$

At $x=y$ it equals the sum of the two incoming coefficients exactly. The first separation derivative vanishes because $\operatorname{tr}A_i(x)^2$ is constant. Therefore

$$
\sum_i\operatorname{tr}[A_i(x)A_i(y)]
-\sum_i\operatorname{tr}[(A_i^{(0)})^2]
=O_\theta((x-y)^2).
$$

This factor cancels the inverse-square short-distance current contraction. The diagonal fixed-site contraction is also unchanged by orthogonal CAR mixing. Thus the difference of the completed centered electric vacuum forms is finite on a fixed collar, with a bound depending only on the profile, $m$, $g$, $N$, and its width.

The vector-current spin structure matters: the massive off-diagonal spin covariance contributes logarithmic terms, while its cross term with the leading chiral inverse-distance covariance has vanishing spin trace. The regular finite-circle and holonomy remainder has the Majorana transpose symmetry. At coincident points its antisymmetric part contracts trivially with the symmetric leading matrix; varying the current matrix adds a factor $x-y$. Consequently it creates no additional scalar logarithm. Its remaining contribution is bounded on collars of fixed width for $mL_i\geq1$.

The normal Wick remainder is covered by local-current-form.md, also with the bounded smooth color/flavor coefficient matrices and the finite-rank mean terms. The two-anchor path lift preserves the long-core electric forms, so only these fixed-collar differences remain in this comparison. The common scalar density cancels algebraically because target plus short-environment length equals the sum of source lengths. Only after that cancellation may the renormalized fixed-length environment be bounded below and discarded. This argument does not invoke positivity of its unsubtracted electric energy.

## Localized derivative of the free frame

The global holonomy derivative of the free polarization must be localized before estimating the encoding. In a constant-Cartan chart, a positive-mass diagonalizing angle obeys

$$
|\partial_h\vartheta_m(p)|
\leq\frac{C_Nm}{L(p^2+m^2)}.
\tag{4}
$$

The global squared Hilbert–Schmidt norm is $O((mL)^{-1})$, which is too large for a naive global commutator estimate. The coordinate kernel of (4) is instead a matrix multiple of $L^{-1}e^{-m|x-y|}$, with periodic images. If one leg is restricted to a fixed collar of width $\ell$,

$$
\|1_I\,\partial_h\vartheta_m\|_{\mathrm{HS}}^2
\leq\frac{C_N\ell}{mL^2},
\qquad L\geq\max(2\ell,m^{-1}).
\tag{5}
$$

The same statement holds for the adjoint leg. A leg separated by distance $D$ has an additional $e^{-cmD}$ factor.

Let $\mathcal A_h$ be the quadratic CAR connection of the massive free frame, with the scalar phase fixed as in continuum-limit.md. Terms of $\mathcal A_h$ with both legs outside $I$ intertwine the occupied encoding exactly. Its commutator with $\mathcal W$ therefore contains only terms with at least one collar leg, together with finite reserved-mode terms. Localizing the remaining leg dyadically and using (5) bounds the complete commutator, including components outside the encoding range.

More explicitly, a local quadratic CAR operator with one-particle norm at most $C/L$ and pairing Hilbert–Schmidt norm at most $C/L$ has

$$
\|B_r\Psi\|\leq\frac{C a_r}{L}
\|(\mathcal N_{I_r}+1)\Psi\|.
$$

Apply this to both $B_r\mathcal W\Psi$ and $\mathcal W B_r\Psi$, and use the exact local-number relation of the encoding. The resulting squared norm is bounded by $C/L^2$ times the same local-number-square functional as in (2), plus $q_R^2$.

## Parallel transport and source frame

The scalar Dirichlet shift is transported from the source anchor $x_*$ along paths contained in $I$. In constant gauge this is conjugation by the color multiplier $\exp[-ih(x-x_*)/L]$. Its holonomy derivative is a commutator with $(x-x_*)/L$, whose magnitude on the collar is at most $\ell/L$. The corresponding number-preserving Fock generator is bounded by $(C\ell/L)\mathcal N_I$. Differentiation of the inserted $q_R$-particle tensor adds at most $C\ell q_R/L$ in norm.

The input source frame is differentiated at the same anchor. A constant color rotation at $x_*$ cancels exactly between the source generator and the encoded total color charge, by equivariance. Keeping this cancellation is essential: using the absolute coordinate $x$ separately would produce an erroneous macroscopic source term for a collar far from the coordinate origin.

Combining this transport estimate with (5) gives the covariant intertwining bound

$$
\boxed{\quad
\|(D_h^{\mathrm{out}}\mathcal W
-\mathcal W D_h^{\mathrm{in}})\Psi\|^2
\leq\frac{C_{N,m,\ell}}{L^2}
\left[\|\Psi\|^2+
\langle\mathfrak F_I+C_2(R)\rangle_\Psi\right].\quad}
\tag{6}
$$

It is first an identity and bound on finite-mode smooth sections, then extends by its displayed form bound. The representation label is a genuine environment factor, so no derivative of a source-conditioned momentum cutoff is being introduced. The estimate is compatible with the global gauge and center transitions because the scalar shift, its anchored orbitals, and the source intertwiner were all defined gauge-covariantly.

## Rotor cost on the sewn family

Let $\mathcal M=1+\langle\mathfrak F_I+C_2(R)\rangle$. The rotor coefficient is proportional to $g^2L$. Expanding its squared norm and using that $\mathcal W$ is an isometry gives

$$
\begin{aligned}
|\Delta\langle K^\nabla\rangle|
&\leq C_{N,m,\ell}\left[
 g\sqrt{\frac{\langle K^\nabla\rangle\mathcal M}{L}}
+\frac{g^2\mathcal M}{L}\right].
\end{aligned}
\tag{7}
$$

Equations (1) and (7) give a circumference-independent rotor cost. This estimates the complete covariant derivative, rather than only the derivative of the newly inserted orbitals.

At an enhanced stabilizer, exact gauge equivariance intertwines the covariant-zero-mode charge, including the source. Thus the soft charge defect vanishes at the Weyl wall. The local derivative argument above controls its first variation and supplies the corresponding soft-plus-energy form-domain statement. One must retain this exact cancellation when using a Cartan inverse-Gauss formula; no inverse at a covariant zero mode is defined.

## Why the quasiparticle construction still needs a long-core comparison

Equations (3) and (7) control the centered collar form and the rotor. They do not prove that the rest of the electric form is unchanged. The scalar shift fixes the quasiparticle fields outside $I$; the physical Majorana field contains a massive positive-energy projection and has exponentially decaying tails outside $I$.

The total color defect is exactly neutral after the source is included. This removes an infrared monopole term. It does not justify a pointwise Cauchy–Schwarz estimate against the original electric field: its raw vacuum variance is logarithmically divergent. The electric square and its shared vacuum subtraction must remain combined. A separated or frequency-split Wick-kernel comparison is still needed to turn the quasilocal tail into a uniform full-Hamiltonian cost.

This is a narrower issue than the centered-current problem addressed by (3). The latter is now an unconditional all-state form estimate, whereas the former concerns how the encoded field is attached to the unchanged long core.

## A strictly local physical-CAR alternative

A different isometry would remove the tail issue geometrically. Apply the even Dirichlet shift $S_J$ directly to the real physical two-component Majorana test space, identically on both chiralities, rather than to the positive-energy scalar coordinate. Its defect space has real dimension $2J(N^2-1)$ and it is the identity on physical test functions outside $I$.

An implementability theorem for CAR endomorphisms is available: a real one-particle isometry with Hilbert–Schmidt commutator with the Fock polarization is implemented by a finite-dimensional Hilbert space of Cuntz isometries. Its dimension is $2^{\dim\ker S_J^\dagger/2}$. See [Binnenhei, physics/9701009, Theorem 3.3 and Section 4](https://arxiv.org/html/physics/9701009v1). The gauge representation on that implementing space is a determinant character times the exterior algebra of the half-defect module; see [Binnenhei, math/9904127, Theorem 2.3](https://arxiv.org/html/math/9904127v1). For $\mathrm{SU}(N)$ the determinant character is trivial, and a color-independent defect of this type has half-defect module $J$ copies of the adjoint. It can therefore carry the screening representations of screening-buffer.md.

This supplies an algebraic route to an exactly physical-local charged isometry once the required polarization estimates and finite-energy domain statement are proved for this particular shift. A Hilbert–Schmidt implementability statement alone is insufficient: one also needs its energy-weighted version and bounds growing no faster than $J^2$, so that the available first Casimir moment suffices. Those estimates are investigated in the physical-shift route and are not inferred solely from the endpoint values of $\cos(J\pi x/\ell)$ and $\sin(J\pi x/\ell)$.

The proper implementing isometries belong to the local von Neumann closure in the Fock representation; they cannot be proper isometries in the norm-closed local CAR UHF algebra, which is stably finite. This is not a demand for an impossible isometry on a finite Clifford module. The ordered-limit variational argument can be made directly in the already constructed continuum Hilbert space: once the output is in its closed sector form domain, the established smooth finite-particle sector core gives ordinary finite-cutoff recovery trial vectors. Norm and energy convergence of those vectors is sufficient; a finite-cutoff realization of the complete Cuntz channel is unnecessary.

At a reference holonomy, an exactly local implementing field can be transported by a smooth periodic gauge loop agreeing with the desired anchored transport on the collar. Exact outside-field commutation makes its definition independent of how that loop is extended outside the collar. Strong differentiability and the form-domain bounds must still be proved; the smooth-current commutator and localized massive connection estimates above are the relevant quantitative inputs. This continuum route respects the stipulated continuum-first limit order.

There is a concrete mean-electric simplification for this alternative. For a real scalar charge smearing $w$, the one-particle mean-charge intertwining defect, after subtracting the source action at its anchor, is

$$
B_w=[w,S_J]S_J^\dagger T
+(w-w(x_*))P_JT,
\qquad P_J=1-S_JS_J^\dagger.
\tag{8}
$$

The full charge identity uses this quadratic operator acting on the output; it is not a compression-square identity. If $w$ is the affine mean-field weight, then

$$
[w,S_J]=\sin(J\pi x/\ell)[w,\mathcal H_I].
$$

The factor $w(x)-w(y)$ cancels the Cauchy singularity in the sine-to-cosine kernel, including its endpoint image terms. Hence this commutator has uniformly bounded Hilbert–Schmidt norm. The second term in (8) has bounded operator norm and squared Hilbert–Schmidt norm $O(J)$. Once the physical-local implementation has controlled local quasiparticle number, the full mean-electric defect therefore costs at most $C(1+\mathcal N_{\mathrm{local}}^2+J^2)$. Raw pointwise step charges are deliberately not estimated in this way.

If that physical-local channel has the needed energy domain and source-tail estimates, physical fields and electric derivatives outside $I$ are preserved exactly by its anchored gauge covariance. Combining its mean bound with (3), the local free-energy bound, and the two-anchor source moment would then establish the requested absorption estimate. The implementability and finite-energy step for this specific channel remains a substantive part of that conclusion, not an automatic consequence of CAR algebraic locality.

## Electric absorption for the physical-local channel

The quantitative estimates for the real physical shift are now available in [physical-shift.md](physical-shift.md): for even $J$, its off-diagonal Bogoliubov block obeys

$$
\|\beta_J\|_{\mathrm{HS}}^2\leq C_{N,m,\ell}(J+1),
\qquad
\|\epsilon_m^{1/2}\beta_J\|_{\mathrm{HS}}^2
\leq C_N(J^2/\ell+mJ).
\tag{9}
$$

Its defect Clifford module consists of $2J$ real spin/spatial modes per adjoint color. Choose a source subrepresentation $R$ in its implementing Hilbert space, with $J^2\leq C_N[1+C_2(R)]$. The selected implementing fields must be even. If the vacuum implementer has the opposite parity convention, an invariant adjoint triple changes code parity at the cost of three additional orbitals; the separate parity character is not inferred from the triviality of the $\mathrm{SU}(N)$ determinant character.

Let $\mathcal V_R$ be the resulting gauge-covariant isometry from the source and target state space into the target state space. It is obtained in the continuum Fock representation, with local gauge transport anchored inside $I$. The following electric estimate holds on the input family with finite local-number-square and mean-electric norms:

$$
\boxed{\quad
\Delta\langle H_E^{\mathrm{loc}}\rangle
\leq C_{N,m,g,\ell}\left[
1+\langle\mathfrak F_I+C_2(R)\rangle
+\langle\overline E_I^{\,2}\rangle\right].\quad}
\tag{10}
$$

This is the full electric comparison for this physical-local channel: the exterior electric form is preserved, and the remaining interval form is treated by its exact mean/centered decomposition. It is not obtained from the free-energy compression.

### Output local-number square

Here are the needed details connecting (9) with the local Wick theorem. The Cuntz implementation can be dilated to the tensor product of its finite defect Clifford space and the incoming Fock space. In this description an outgoing massive annihilator is a sum of an incoming annihilator, an incoming creator, and a finite defect field. The creation block has squared Hilbert–Schmidt norm $O(J+1)$ by (9); the defect rank is $O_N(J)$.

Since $S_J-1$ is supported in $I$ in both physical coordinates, every quasiparticle leg separated from $I$ is a massive-projection tail. Consequently the creation block remains Hilbert–Schmidt, with the same $O(J+1)$ bound, after multiplying either leg by the inverse square root of a weight $w$ which equals one on an enlarged collar and decays polynomially outside. The annihilation block is bounded in the corresponding weighted one-particle norm, uniformly in $J$ and $L$. Separated-leg bounds are the same exponential kernel estimates used in local-current-form.md; only the first collar term uses the total Hilbert–Schmidt bound (9).

Expanding an outgoing local number operator in these incoming and defect fields gives a positive number-preserving coefficient, a pairing coefficient of squared Hilbert–Schmidt norm $O(J+1)$, a scalar of magnitude $O(J+1)$, and terms involving at most $O_N(J)$ defect occupations. For the positive number coefficient $A\leq Cw$, the identity

$$
\langle d\Gamma(A)^2\rangle
=\langle d\Gamma(A^2)\rangle
+\operatorname{Tr}(\gamma^{(2)}A\otimes A)
$$

bounds its norm square by $C\langle\mathcal N_w^2+\mathcal N_w\rangle$. This uses tensor-product positivity, not the invalid implication $A^2\leq C^2w^2$ from a one-particle form inequality. For a weighted Hilbert–Schmidt pairing kernel, the CAR bound gives $C(J+1)\langle\mathcal N_w+1\rangle$; Young's inequality bounds this by $C\langle\mathcal N_w^2+(J+1)^2\rangle$. The finite defect and mixed defect/incoming terms satisfy the same bound.

Applying this argument to each enlarged $I_r$ and summing the exponentially weighted estimates proves

$$
\sum_r a_r\langle(\mathcal N_{I_r}+1)^2\rangle_{\mathcal V_R\Psi}
\leq C_{N,m,\ell}\left[
1+\langle\mathfrak F_I\rangle_\Psi+J^2\right].
\tag{11}
$$

No translation invariance or source independence is assumed. Equations (2) and (11) control the full outgoing centered physical electric form. The input centered form includes the point source: its pure source term is $O(g^2\ell C_2(R))$, and its cross term is a current smeared by the continuous piecewise-linear section $G_I(x_*,\cdot)$. That current has finite raw norm and the same local-number bound. Hence the input centered form is bounded by the right side of (10) as well.

### Mean-electric intertwiner

For the affine mean weight, the one-particle defect is exactly (8). Its operator norm is bounded uniformly in $J$, while its squared Hilbert–Schmidt norm is $O(J+1)$. After passage to the massive Fock representation, its full quadratic operator obeys

$$
\|Q(B_w)\Phi\|^2
\leq C_{N,m,\ell}\left[
\langle\mathcal N_w^2\rangle_\Phi+J^2+1\right].
\tag{12}
$$

Indeed, the number term has bounded one-particle coefficient, the pairing term costs at most $C(J+1)\langle\mathcal N_w+1\rangle$, and the finite vacuum scalar is at most $C(J+1)$. At trivial background the scalar vanishes by color trace; in a general constant-Cartan chart its regular covariance remainder gives the stated finite bound. The leading ultraviolet color trace still vanishes.

The source term subtracted in (8) is the genuine source generator, and the identity acts on the full output vector, including any component outside the selected code range. Thus (11)–(12) bound the actual mean-electric intertwining defect by $C(1+\langle\mathfrak F_I+C_2(R)\rangle)$. Expanding the mean squared norm and applying Cauchy–Schwarz gives (10), with its displayed input mean-field term. No raw pointwise electric norm is used.

### Exterior and gauge domain

Even implementing fields commute exactly with physical CAR observables outside $I$. Their anchored gauge-covariant definition uses only Wilson lines contained in $I$. It is therefore independent of every exterior gauge link. The exterior electric derivatives intertwine exactly, as do the physical exterior fermion observables. This proves equality of the long-core electric forms, rather than estimating an exponentially small pointwise field difference against a divergent raw electric variance.

Local gauge covariance intertwines the complete Gauss generator, including the source at its anchor, and preserves the specified center sector because $p(R)=0$. It also supplies the enhanced-stabilizer constraints at Weyl walls. Inside $I$, the completed centered form and the mean form are finite by (10)–(12). Their common scalar subtraction is the same as before encoding because the circumference is unchanged. Thus the electric part of the reconstructed output is in the inherited renormalized form domain. The occupied-state free-energy estimate in [physical-occupied.md](physical-occupied.md) supplies the other part of the Hamiltonian form domain; its finite-energy vacuum column alone would not have sufficed.

### Source mixture

The electric proof may be applied one source irrep at a time and then averaged; the exact channel is recorded in [local-absorption-channel.md](local-absorption-channel.md). In the output two-anchor tensor frame, the genuine source isotypic projectors are independent of the target holonomies and fermions and commute with the source generators. They therefore reduce the charged target Hamiltonian, its Gauss and center conditions, its long-core observables, and its local free-energy forms. After the environment and collar comparison has been bounded, dephasing these source labels leaves all those target expectations unchanged. It retains arbitrary source/target correlation within each block. Averaging (10) then uses only the first moment of $C_2(R)$.

This dephasing statement concerns the charged target form. It does not assert commutation with the full transformed input or an arbitrary short-environment Hamiltonian; those are bounded before the dephasing step.

Use the full isotypic projectors, not merely eigenspaces of the quadratic Casimir, since distinct irreducible representations can share its eigenvalue. For a fixed irrep, choose an even implementing multiplet satisfying

$$
V_{R,a}^\dagger V_{R,b}=\delta_{ab}1,
\qquad
U(g)V_{R,a}U(g)^\dagger
=\sum_b D_R(g)_{ba}V_{R,b}.
$$

Then $W_R(e_a\otimes\psi)=V_{R,a}\psi$ is a literal norm-preserving gauge intertwiner. At the two disjoint collars the even multiplets commute, so their product gives $W_{R_A,R_B}$. After the isotypic dephasing and the trace of singlet multiplicity, the output is

$$
\rho_{\mathrm{out}}
=\sum_{R_A,R_B}W_{R_A,R_B}\rho_{R_A,R_B}
 W_{R_A,R_B}^\dagger,
\qquad
\operatorname{Tr}\rho_{\mathrm{out}}=1.
$$

Ranges belonging to different source irreps need not be orthogonal: this is a sum of positive channel outputs after dephasing. No representation-matching postselection or source-coherent direct-sum Cuntz construction is required.

For an unbounded source distribution, first retain finitely many isotypic blocks and use the same channel on each retained block. The omitted probability tends to zero. The tail of the electric upper estimate tends to zero as well, since the source Casimir, the unconditional local energy, and the mean-field square are integrable in the input. Taking the positive channel sum then gives a normalized mixed state with finite electric form expectation. With the companion estimate in physical-occupied.md, closure of the continuum Hamiltonian form supplies the full output domain. The existing sector core supplies ordinary finite-cutoff variational recovery at each fixed circumference; no finite Clifford module is asked to implement infinitely many source irreps isometrically.

## Current conclusion

The physical-local channel has a controlled full electric cost, including output pairing/leakage, the mean connection, scalar subtraction, exact exterior electric preservation, and the genuine source mixture. Its quantitative implementation is supplied by physical-shift.md, and the required occupied-state free-energy/domain estimate for this same channel is supplied by [physical-occupied.md](physical-occupied.md). Applying both estimates to the charged-target state and moments in [charged-sewing.md](charged-sewing.md) gives the uniform physical joining inequality there, with target circumference $L_1+L_2-2\ell$ and no further length insertion. This conclusion uses the physical-local channel, rather than substituting the older scalar-quasiparticle free estimate for it.
