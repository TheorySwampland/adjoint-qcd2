# Occupied-state energy of the physical local shift

Date: 2026-10-29. Status: a free-energy insertion bound for the physically local even-shift endomorphism, including source-correlated occupied inputs. Localization through a fixed short workspace avoids conditional translation invariance. The previously established vacuum estimate is used, not reproved. The gauged electric form is a separate input.

## Result

Fix a physical interval $I$ of width $\ell$ and $m>0$. Use the physical two-component real isometry $S_J$ from [physical-shift.md](physical-shift.md), with even $J$. Choose an even finite-defect code for a genuine center-neutral source irrep $R$, with

$$
J_R^2\leq C_N[1+C_2(R)].
\tag{1}
$$

The adjoint-tensor construction in screening-buffer.md supplies such a code, with an even-parity singlet appended if needed. The defect polarization is color invariant. In each source block there is an implementing source-transfer isometry $\mathcal V_R$ whose occupied-state free-energy cost satisfies

$$
\boxed{\quad
\langle\mathcal V_R^\dagger F_{m,L}\mathcal V_R-F_{m,L}\rangle
\leq C_{N,m\ell}\left[
\langle\mathfrak F_{I^+}\rangle
+\frac{1+C_2(R)}\ell+m^2\ell
\right].\quad}
\tag{2}
$$

Here $I^+$ is a fixed enlargement of the buffer and $\mathfrak F_{I^+}$ is the positive regional-neighborhood energy of local-encoding-energy.md, evaluated in the original scalar positive-energy coordinate. The same inequality holds after summing source blocks, replacing $C_2(R)$ and the regional energy by their unconditional expectations. The source may be entangled with the occupied fermions and with an exterior system. No translation invariance inside a source block is assumed.

For the actual smooth CAR-sewn input family, the unconditional regional expectation has the uniform bound proved in [local-encoding-energy.md](local-encoding-energy.md). Thus a finite mean source Casimir gives a finite free insertion cost, uniform in the long circumferences. This statement does not replace the physical electric estimate.

## Quadratic compression

Let $P=P_m$, $Q=1-P$, and $h=h_m=\alpha D+m\beta$ on the physical self-dual one-particle space. Since $S_J$ acts identically on spin and color,

$$
A_J:=S_J^\dagger hS_J-h
=\alpha S_J^\dagger[D,S_J],
\qquad
A_J=\mathbf1_I A_J\mathbf1_I,
\qquad \|A_J\|\leq C J/\ell.
\tag{3}
$$

The mass term cancels exactly. The support and bounded-commutator statements are those established in physical-shift.md.

The full physical CAR space splits into the range of $S_J$ and its finite real defect. An implementing Hilbert space identifies the corresponding Fock representation with input Fock space tensored with the finite defect factor. Choose the source code inside one even-parity defect subspace. Every quadratic term with one defect field and one range field then has zero compression, even when the source and input are entangled: it changes defect parity. The color-invariant quadratic defect energy is scalar on the irreducible source code by Schur's lemma.

Consequently the exact compressed free Hamiltonian has the form

$$
\mathcal V_R^\dagger F_{m,L}\mathcal V_R-F_{m,L}
={:}\mathcal Q(A_{J_R}){:}_{P_m}+c_R,
\tag{4}
$$

where the scalar is calibrated by evaluation on the input vacuum. The vacuum and defect-energy estimates in physical-shift.md give

$$
0\leq c_R\leq C_N(J_R^2/\ell+mJ_R).
\tag{5}
$$

Normal ordering in (4) is important. Its off-diagonal pair kernel need not be Hilbert–Schmidt without an energy weight; a bounded physical one-particle matrix does not imply a bounded quadratic Fock operator.

If the charged target state is dephased into genuine source isotypic blocks before transfer, the same construction can be used separately in each block and the resulting normalized states summed. The energy comparison is then the sum of (4); no assertion of orthogonality between differently chosen implementing ranges is required. This is compatible with the source decomposition used in two-anchor-sewing.md, where the charged Hamiltonian reduces those blocks.

## A fixed-workspace bound

First put the physical shift on a circle of fixed length $L_{\mathrm w}=c\ell$, with a fixed $c>2$. Its buffer is separated from the workspace cut. Let $F_{\mathrm w}=d\Gamma(\epsilon_m)$ and $k_0=C(J/\ell+m+\ell^{-1})$.

We use two earlier estimates:

$$
S_J^\dagger\epsilon_mS_J\leq\epsilon_m+k_0,
\tag{6}
$$

from the localized scalar one-particle defect in local-encoding-energy.md, and

$$
E_\beta:=\|\epsilon_m^{1/2}PS_JQ\|_{\mathrm{HS}}^2
\leq C_N(J^2/\ell+mJ),
\tag{7}
$$

from physical-shift.md. If $mL_{\mathrm w}<1$, the same finite-workspace estimate follows with constants depending on $m\ell$; no uniform small-mass assertion is needed.

Write the Bogoliubov blocks as $U=PS_JP$ and $V=PS_JQ$, identifying $Q$ with conjugate particle space. The number coefficient in the normal quadratic form (4) has norm at most $C J/\ell$ by (3). Its expectation is therefore bounded by $C(J/\ell)\langle\mathcal N\rangle$. Pauli filling on the fixed workspace gives

$$
\mathcal N^2\leq C_N(\ell F_{\mathrm w}+1),
$$

and Young's inequality yields

$$
\frac J\ell\mathcal N
\leq C_NF_{\mathrm w}+C_N(1+J^2)/\ell.
\tag{8}
$$

The pair coefficient can be written as the antisymmetrization of $K=U^\dagger\epsilon_mV$. Only $K$ needs to be estimated, since antisymmetrization merely changes the fixed convention factor in the pair creation form.

Split the first particle index into $\epsilon_m\leq k_0$ and $\epsilon_m>k_0$, with projections $P_{\mathrm l},P_{\mathrm h}$. The low subspace has rank

$$
r\leq C_N(1+L_{\mathrm w}k_0)\leq C_N(1+J+m\ell).
$$

Equation (6) implies $\|\epsilon_m^{1/2}UP_{\mathrm l}\|\leq C\sqrt{k_0}$. Hence

$$
\|P_{\mathrm l}K\|_1
\leq\sqrt r\,\|P_{\mathrm l}K\|_{\mathrm{HS}}
\leq C\sqrt{r k_0E_\beta}
\leq C_N\left[(1+J^2)/\ell+m^2\ell\right].
\tag{9}
$$

The anomalous covariance of any CAR state has operator norm at most one, so this trace norm bounds the low-index pair expectation. No Gaussian assumption is used.

On the high subspace, (6) instead gives

$$
\|\epsilon_m^{1/2}UP_{\mathrm h}\epsilon_m^{-1/2}\|\leq C.
$$

Consequently

$$
\|\epsilon_m^{-1/2}P_{\mathrm h}K\|_{\mathrm{HS}}^2
\leq C E_\beta.
\tag{10}
$$

For completeness, the pair-form Cauchy–Schwarz estimate is the CAR identity

$$
\left|\sum_{p\in\mathrm h,q}K_{pq}\langle b_p^\dagger b_q^\dagger\rangle\right|
\leq\langle F_{\mathrm w}\rangle^{1/2}
\|\epsilon_m^{-1/2}P_{\mathrm h}K\|_{\mathrm{HS}}.
\tag{11}
$$

The second norm follows by summing the squared norms of the corresponding creation operators: their occupation correction is nonpositive, so the sum is at most the Hilbert–Schmidt trace. Thus (10)–(11) and Young's inequality bound the high-index pair term by $C F_{\mathrm w}+C E_\beta$.

Combining (5), (8), (9), and (11) proves, on the fixed workspace and for arbitrary occupied/source-correlated states,

$$
\boxed{\quad
\langle\mathcal V_R^\dagger F_{\mathrm w}\mathcal V_R-F_{\mathrm w}\rangle
\leq C_N\langle F_{\mathrm w}\rangle
+C_{N,m\ell}\left[(1+J_R^2)/\ell+m^2\ell\right].\quad}
\tag{12}
$$

The low/high split avoids a spurious logarithm from weighting every low particle mode by $\epsilon_m^{-1}$, and avoids multiplying the energy of the entire long circle by a fixed constant.

## Localize the state, not the source

Choose a smooth real angle on a fixed neighborhood $I^+$, equal to $\pi/2$ on $I$ and zero near the boundary of $I^+$. Introduce one auxiliary free-vacuum circle of fixed length $L_{\mathrm w}$ and rotate the physical fields of the long system and auxiliary circle through that angle on the common patch. Outside the patch use the identity. This is the smooth CAR construction of car-sewing.md in a local-swap configuration.

After the rotation, restrict to the workspace field algebra. This defines a normalized quantum channel on the long-system state. It acts as the identity on all physical fields smeared inside $I$, because the workspace field there equals the original field exactly. It is applied only to the fermion factor; the source and every exterior factor are carried along unchanged. Therefore it preserves all source correlations with the local quadratic form in (4).

Let $\Lambda_I$ denote this channel. Since $A_J$ is supported in $I$,

$$
\langle{:}\mathcal Q(A_J){:}_{P_L}\rangle_{\rho}
=\langle{:}\mathcal Q(A_J){:}_{P_{\mathrm w}}\rangle_{\Lambda_I(\rho)}
+\sigma_{J,L},
\tag{13}
$$

where only the normal-ordering scalar changes. The two vacuum covariances have the same local singularity. On $I$, separated from either circle cut, their difference is a smooth image kernel with uniformly bounded derivatives. Inserting a smooth cutoff equal to one on $I$ makes it trace class with a uniform fixed-buffer trace-norm bound. Equation (3) therefore gives

$$
|\sigma_{J,L}|\leq C_{N,m\ell}J/\ell.
\tag{14}
$$

This is bounded by the right side of (2), and no holonomy-dependent subtraction is being made to the target Hamiltonian.

## Unconditional workspace energy

The workspace channel has annihilation and creation blocks $\mathsf A,\mathsf B$ relative to the incoming and outgoing massive polarizations. For an arbitrary incoming state, including one with anomalous covariance,

$$
n_{\mathrm w}\leq2\mathsf A n_{\mathrm{in}}\mathsf A^\dagger
+2\mathsf B\mathsf B^\dagger.
\tag{15}
$$

The second term has finite energy $C_{N,m\ell}/\ell$. This follows by evaluating the exact smooth-rotation kinetic estimate on the product free vacua: the two circumference lengths are unchanged, so their common vacuum scalars cancel, and the sum of the two outgoing nonnegative excitation energies bounds the workspace term.

The first term is a local positive quadratic form. The following localization estimate identifies a sufficient unconditional regional bound:

$$
\mathsf A^\dagger\epsilon_{\mathrm w}\mathsf A
\leq C_{m\ell}\left[A_{I^+}+(m+\ell^{-1})M_w\right],
\qquad
w(x)=\left(1+\operatorname{dist}(x,I^+)/\ell\right)^{-2}.
\tag{16}
$$

Here $A_{I^+}$ is the regional fractional operator extended by zero outside the enlarged interval. The placement of a slightly larger fixed interval on the right is harmless.

A direct kernel proof of (16) is useful. In the scalar positive-energy coordinate, the incoming annihilation map is $T_{\mathrm w}^\dagger\chi T_L$, with smooth cutoff $\chi$ supported in $I^+$ and equal to one on $I$. Projection onto outgoing positive energy does not increase the scalar $\epsilon_{\mathrm w}$ form. The massive half-projection multiplier $T_L$ commutes with $\epsilon_L$. Write

$$
\chi T_L=T_L\chi+[\chi,T_L].
$$

The compactly supported first term is bounded by the regional fractional form plus $C(m+\ell^{-1})M_w$, using the positive $|D|$ kernel and the smooth cutoff. The difference between the two circle image kernels is smooth on this patch and contributes the same bounded local number term.

For the commutator, its nontrivial kernel is $(\chi(x)-\chi(y))K_m(x-y)$, where the multiplier kernel is of order $(x-y)^{-1}$ near zero and decays exponentially at large distance for $m>0$. The apparent singularity cancels. Its first output derivative also has cancellation between the differentiated cutoff and differentiated kernel. Weighted Schur estimates therefore give

$$
\|[\chi,T_L]M_w^{-1/2}\|\leq C_{m\ell},
\qquad
\|D[\chi,T_L]M_w^{-1/2}\|\leq C_{m\ell}/\ell.
$$

Near the diagonal these follow from bounded first and second cutoff derivatives; in the exterior the polynomial weight is dominated by the massive exponential tail. Interpolation, or $\langle v,\epsilon_mv\rangle\leq m\|v\|^2+\|v\|\|Dv\|$, proves the required energy bound for the commutator term. This establishes (16) uniformly in the long circumference.

Second-quantizing (16) and using (15) yields

$$
\langle F_{\mathrm w}\rangle_{\Lambda_I(\rho)}
\leq C_{N,m\ell}\left[
\langle d\Gamma(A_{I^+})\rangle
+(m+\ell^{-1})\langle\mathcal N_w\rangle+\ell^{-1}\right].
\tag{17}
$$

The regional-neighborhood Pauli estimate from local-encoding-energy.md gives

$$
\mathcal N_w^2\leq C_N[1+\ell\mathfrak F_{I^+}].
$$

Young's inequality in (17) therefore proves

$$
\boxed{\quad
\langle F_{\mathrm w}\rangle_{\Lambda_I(\rho)}
\leq C_{N,m\ell}\left[
\langle\mathfrak F_{I^+}\rangle+\ell^{-1}+m^2\ell\right].\quad}
\tag{18}
$$

This is an unconditional bound. The channel is applied to the target state before evaluating or conditioning on any source block. Consequently the same workspace energy expectation bounds the sum of source-block contributions in (12).

## Finish the occupied estimate

Apply (12) to the localized joint source–workspace state, use (13)–(14) to return to the original local quadratic expectation, and substitute (18). Equation (1) then proves (2). For a distribution of source irreps, sum the inequalities after source dephasing. The result depends only on $\langle\mathfrak F_{I^+}\rangle$ and $\langle C_2(R)\rangle$, not on their product or on a higher Casimir moment.

The implementing map is exactly local on the physical CAR algebra, unlike the scalar-quasiparticle shift. Even defect parity is used to remove defect/range quadratic cross terms. This free-energy estimate can therefore be combined with a separately established physical electric-form comparison; it does not itself prove that comparison or the final thermodynamic joining inequality.
