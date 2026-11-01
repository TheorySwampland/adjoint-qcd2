# Gaussian angular instrument on the actual current ground

Status: a new physical variational construction at every fixed rank. Gaussian dephasing of the bounded commuting cubic coordinates preserves their full one-point distribution and gives a neutral positive scalar-current tangent family with quantitative angular reduction. The actual energy cost is subextensive when its dimensionless strength $u$ grows more slowly than $K\asymp gL$. No primary Gram lower bound follows. The complementary [response estimate](angular-primary-response.md) identifies the unresolved angular scale and retains the distinction between recorded branches and their coherent physical merge.

## Bounded coordinate and two representations of one channel

Use the commuting current operators of [primary-code-energy.md](primary-code-energy.md), with

$$
\sum_{i=1}^rQ_i(h)^2=K_h,\qquad r=N-1,
\qquad
D_h=c+K_h\geq1,
$$

where $c>0$ is fixed so that $D_h\asymp_N1+L_0$. Define

$$
S_i(h)=Q_i(h)D_h^{-1/2}.
\tag{1}
$$

These self-adjoint operators strongly commute, preserve grade and Cartan weight, and obey $\sum_iS_i^2\leq I$. Their vector transforms by the inherited orthogonal Coxeter action under the physical center.

Let $X_L(h)\geq0$ be the normalized exact current ground, $\rho=X_L^2$, and put $s_L=g^2L$, $K=K_L\asymp_NgL$. For a dimensionless strength $u>0$, define

$$
U_t(h)=e^{it\cdot S(h)},\qquad
d\gamma_u(t)=(2\pi u)^{-r/2}e^{-|t|^2/(2u)}dt,
$$

$$
\rho_u=\int U_t\rho U_t^\dagger\,d\gamma_u(t),
\qquad Z_u=\sqrt{\rho_u}.
\tag{2}
$$

This is also the Gaussian measurement channel

$$
A_{z,u}(h)=\left(\frac{2u}{\pi}\right)^{r/4}
e^{-u|S(h)-z|^2},\qquad
\int_{\mathbb R^r}A_{z,u}^2\,dz=I,
$$

$$
\rho_u=\int A_{z,u}\rho A_{z,u}\,dz,
\qquad
Y_{z,u}=\sqrt{A_{z,u}\rho A_{z,u}}.
\tag{3}
$$

Indeed both representations multiply a joint spectral matrix element $(s,s')$ by $e^{-u|s-s'|^2/2}$. More concretely, the operator-valued Kraus families $\sqrt{d\gamma_u/dt}\,U_t$ and $A_{z,u}$ are related by the ordinary unitary Fourier transform in the auxiliary variable. That transform is independent of $h$ and of every physical operator. Consequently the quadratic current and radial Kraus-derivative norms used below agree in the two representations.

All integrals retain the complete chiral current Hilbert space and its holonomy dependence. These are bounded operators at each fixed $u,t,z$; no density eigenvalue is inverted.

## Normalization, moment and center

The construction gives

$$
\int\|Y_{z,u}\|_2^2\,dz=\|Z_u\|_2^2=1.
\tag{4}
$$

Every Kraus operator commutes with $L_0,J_0^H,D_h$ and with all $Q_i(h)$. Therefore, for every bounded joint spectral function $b$,

$$
\operatorname{Tr}(\rho_u b(Q(h)))
=\operatorname{Tr}(\rho b(Q(h))).
\tag{5}
$$

The equality is pointwise in $h$ before the Haar integration. In particular all the exact-ground fractional moments in [current-ground-moment.md](current-ground-moment.md) are preserved, even when $u$ depends on $L$.

The isotropic Gaussian measure is invariant under the Coxeter rotation. The actual center maps $Y_{z,u}$ to the branch with the rotated label and maps $Z_u$ to itself. Periodic gauge and Weyl covariance follow from the covariant $Q_i$ calculus. Thus $Z_u$ is a neutral scalar-current amplitude. An individual recorded branch is not being assigned neutral center charge merely because the total channel is covariant.

## Divided current commutator

The key estimate uses the actual Ward identity rather than a hypothetical local modular Hamiltonian. Let $J_\nu$ be the annihilating member of a covariant current pair, with $p_\nu>0$. It maps an input $D$-eigenvalue $b$ to $a=b-p_\nu$. The Ward relation gives

$$
[J_\nu,Q_i]=\sqrt\kappa\,p_\nu F_{i,\nu},
\qquad \kappa=N/2.
$$

On that input/output block,

$$
\frac{[J_\nu,S_i]}{p_\nu}
=\sqrt\kappa\,F_{i,\nu}D^{-1/2}
-S_iJ_\nu h_{p_\nu}(D),
$$

$$
h_p(b)=\frac1{\sqrt b(\sqrt{b-p}+\sqrt b)}\leq\frac1b.
\tag{6}
$$

Only actual spectral blocks $b-p\geq1$ occur. Since $\sum_iS_i^2\leq I$, (6) implies the operator-form inequality

$$
\sum_i\frac{[J_\nu,S_i]^\dagger[J_\nu,S_i]}{p_\nu^2}
\leq C_N\left[
D^{-1}\sum_iF_{i,\nu}^\dagger F_{i,\nu}
+D^{-2}J_\nu^\dagger J_\nu\right].
\tag{7}
$$

The annihilator sums satisfy

$$
\sum_{\nu:p_\nu>0,i}F_{i,\nu}^\dagger F_{i,\nu}
\leq C_ND^{1/2},
\qquad
\sum_{\nu:p_\nu>0}J_\nu^\dagger J_\nu\leq C_ND.
$$

The first is the free-fermion Pauli filling bound, with finitely many soft modes retained, followed by the normalized Clifford expectation. The second is Sugawara, including the finitely many zero-Fourier root annihilators. Therefore

$$
\boxed{\quad
\sum_{\nu:p_\nu>0,i}
\frac{[J_\nu,S_i]^\dagger[J_\nu,S_i]}{p_\nu^2}
\leq C_ND^{-1/2}.
\quad}
\tag{8}
$$

In particular the exact covariant frequency cancels before any wall estimate. A zero-frequency stabilizer commutes with $S_i$ by continuity of the Ward identity.

For $U_t$, Duhamel's identity and commutation of $U_t$ with $D$ give

$$
\sum_{\nu:p_\nu>0}
\frac{\|[J_\nu,U_t]X_L\|_2^2}{p_\nu^2}
\leq C_N|t|^2 e_L,
\qquad
e_L:=\operatorname{Tr}(X_L^2D^{-1/2}).
\tag{9}
$$

The exact-ground moment theorem at exponent $1/2$ gives $e_L\leq C_N/K$. Integrating (9) over the Gaussian supplies $C_Nu/K$.

## The complete current energy estimate

The inherited [annihilator-only instrument inequality](../../adjoint-qcd2-sine-law-2/work/sign-coherence.md#an-instrument-inequality-for-a-current-pair) applies to the isometry with Kraus operators $A_{z,u}$, retaining all exterior modes. The continuous record is understood as the normal quantum instrument into the classical–quantum algebra with integrated trace. Equivalently, one first uses finite partitions of a bounded outcome region, includes its complementary outcome, and passes to the Gaussian integral using the derivative and second-moment bounds below. No trace-class diagonal operator on an atomless auxiliary $L^2$ space is assumed. For one normal-ordered annihilator pair, put

$$
a_\nu=\int\|[J_\nu,A_{z,u}]X_L\|_2^2\,dz,
\qquad d_\nu=\|[J_\nu,X_L]\|_2^2.
$$

Its energy increase is bounded by $2a_\nu+4\sqrt{d_\nu a_\nu}$. Fourier equivalence of the Kraus families computes $a_\nu$ using the unitary representation in (2). Through the retained physical current band, (9) and the actual electric budget therefore bound the total increase by

$$
C_Ns_L\bigl(ue_L+\sqrt{ue_L}\bigr).
\tag{10}
$$

The infinite raw creation-side budget is not used. For the hard normal-ordered tail, the block estimate (7) and the unitary Duhamel formula give a positive auxiliary density $\rho^\sharp$ with the same $D$ and grade moments as $\rho$, such that, after summing color at positive integer $n$,

$$
a_n\leq C_Nu n^2b_n,
\qquad
b_n=\operatorname{Tr}\rho^\sharp\left[
D^{-1}\sum_{A,i}F_{i,-n}^AF_{i,n}^A
+D^{-2}\sum_AJ_{-n}^AJ_n^A\right].
\tag{11}
$$

One can take $\rho^\sharp$ as the Gaussian average of the intermediate $U_{st}\rho U_{st}^\dagger$, weighted by $|t|^2/(ru)$ and then averaged over $0\leq s\leq1$. The exact coefficient is absorbed in $C_N$; its normalization and moment preservation are explicit.

The two summands in (11) obey

$$
\sum_{n>0}nb_n\leq C_N.
\tag{12}
$$

For fermions this is the ordinary free-energy identity. For currents, an annihilator of index $n$ vanishes on affine grades below $n$; thus on each input grade $\sum nJ_{-n}J_n\leq C_N(1+L_0)^2\leq C_ND^2$. This retains the whole current representation.

For the original ground, $d_n\leq4v_n+C_Nn$, where $\sum_n v_n\leq C_NK^2$. For a hard split $M\asymp K$, (11)–(12) give

$$
\begin{aligned}
\sum_{n>M}\frac{a_n+\sqrt{d_na_n}}{n^2}
&\leq C_N\left[
\frac uM+\sqrt u\left(\frac K{M^{3/2}}+\frac1{\sqrt M}\right)\right]\\
&\leq C_N\left[\frac uK+\sqrt{\frac uK}\right].
\end{aligned}
\tag{13}
$$

The rank-dependent root shifts are uniformly harmless in this tail. Equation (13) estimates a convergent normal-ordered difference and avoids a creation logarithm.

## Radial term and form domain

The exact derivative $\partial_{h^H}Q_i=-\sqrt\kappa F_{i,0}^H$, the bounded zero-mode CAR coefficients, and $|\nabla_hD|^2\leq C_ND$ give

$$
\sum_H(\partial_{h^H}S_i)^\dagger(\partial_{h^H}S_i)
\leq C_ND^{-1}.
$$

Duhamel differentiation of $U_t$ consequently bounds the integrated Kraus derivative error by

$$
a_{\rm rad}
=\int dz\int J(h)\|\nabla_h A_{z,u}X_L\|_2^2dh
\leq C_Nu\operatorname{Tr}(\rho D^{-1})\leq C_Nu/K.
\tag{14}
$$

The unchanged Fourier transform between the two Kraus families justifies the first estimate in the unitary representation. Hellinger contraction under auxiliary-record dephasing and the inherited radial ground budget then bound the radial increase by $C_Ns_L(a_{\rm rad}+\sqrt{a_{\rm rad}})$.

The free covariant coefficient, Cartan normal-ordering drift, and common scalar are preserved exactly: they commute with every Kraus operator and $\int A_{z,u}^2dz=I$ pointwise in $h$.

These calculations begin on the inherited finite-current interior core. The divided current estimate (6) retains the enhanced stabilizer at every soft wall. Equation (14) controls the radial derivative, and (13) controls the hard normal-ordered difference. The same closed-form passage used for the inherited sign instrument therefore puts the outputs in the actual gauge form domain. The Gaussian tails are integrable because the bounds use only its second moment, rather than an exponential moment in $t$. No new boundary condition, spectator electric field, or representation cutoff is introduced.

## Actual tangent family

Combining (10), (13) and (14), then using canonical RMS merging, proves

$$
\boxed{\quad
0\leq\mathfrak h_L[Z_u]
\leq\int\mathfrak h_L[Y_{z,u}]\,dz
\leq C_Ng^2L\left(\sqrt{\frac uK}+\frac uK\right).
\quad}
\tag{15}
$$

The unnormalized branch norms sum to one, so the common ground energy cancels correctly in the integral. The nonnegativity of each branch excess uses the global massless current ground, not an assumed branch-specific vacuum.

Choose any $u=u_L\to\infty$ with $u_L/K_L\to0$. Then $Z_{u_L}$ is a normalized positive neutral scalar-current tangent family. All its joint $Q$ one-point moments, including the occupied-scale fractional inverse moments, equal those of the exact ground by (5).

## Quantitative angular reduction

The measurement representation has the exact mean-square localization identity

$$
\int dz\,\operatorname{Tr}\left(
A_{z,u}\rho A_{z,u}|S-z|^2\right)
=\frac r{4u}.
\tag{16}
$$

For an unnormalized density $\sigma$, Wigner–Yanase skew information is homogeneous and convex, and is bounded above by $\operatorname{Tr}\sigma(S_i-z_i)^2$. Applying it to the decomposition (3) gives

$$
\boxed{\quad
\sum_i\|[S_i,Z_u]\|_2^2\leq\frac r{2u}.
\quad}
\tag{17}
$$

No estimate of inverse eigenvalues of $\rho$ is used. On an occupied radial shell $E_R=\mathbf1_{D\leq RK^2}$, grade/Cartan diagonality gives

$$
\sum_i\|[Q_i/K,E_RZ_u]\|_2^2
\leq\frac{Rr}{2u}.
\tag{18}
$$

The lower and upper shell tails are controlled by the unchanged moments. Thus (17)–(18) provide an actual asymptotic reduction by the normalized cubic coordinates on most of the state. They do not give exact support reduction or a bound on unscaled $[Q_i,Z_u]$ tending to zero.

## Primary response boundary

The instrument preserves the one-point angular distribution and suppresses coherence between distinct $S$ values. It does not fix primary transition weights between those values. Its record has angular resolution $u^{-1/2}$. The energy theorem allows that resolution to tend to zero while remaining larger than $K^{-1/2}$.

The [posterior response estimate](angular-primary-response.md) uses the actual Ward identity with arbitrary noncommuting branch amplitudes. On a fixed occupied radial shell and a fixed physical frequency annulus, it gives

$$
\int\Gamma_{\rm ann}[Y_{z,u}]\,dz
\leq C_N\left(\frac{K^{3/2}}{\sqrt u}+K^{1/2}\right).
\tag{19}
$$

Its upper bound suppresses a mass density in the opposite regime $u\gg K$. The companion note uses the preserved radial tails and trace-norm continuity to extend that recorded-branch conclusion to the full actual ground at every fixed physical band. No sharp radial projection is declared tangent in that argument. Also, the physical RMS merge satisfies $\Gamma(Z_u)\geq\int\Gamma(Y_{z,u})dz$; the recorded branch sum is not an upper bound for the physical mass response.

These scale and merge issues prevent applying the exact-code exclusion to (17). In particular, the anticommutator Ward identity contains $Q_i$ of size $K$, so approximate normalized-coordinate reduction and a subextensive primary Gram do not force the current compression to vanish. The new result is the actual center-covariant angular tangent instrument (15)–(18). A positive occupied-annulus transfer, or a sharper source-specific information estimate on this family, is still required for nonvanishing.
