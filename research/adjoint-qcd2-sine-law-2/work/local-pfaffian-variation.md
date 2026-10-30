# Local nonlinear Pfaffian variation with the full exterior retained

Date: 2026-10-30. Status: an affine-continuum local trace theorem. Third variations are trace class and polynomially controlled by local rough norms; a nested-cutoff identity also compares the full and fixed-patch first scores by a trace-class operator. The full exterior inverse remains present. A finite-Wilson contact formula is kept separately. No field-independent determinant-ratio bound or completed center-conditioned Jensen estimate is claimed.

The companion [local-resolvent construction](local-resolvent.md) gives the underlying parametrix estimates and a stronger first-score regularity range using unequal Schatten exponents. The common $\mathcal S_3$ range used here is sufficient for the third-variation trace.

## Local setup

Let $D_A=m+\slashed\nabla_A$, $m>0$, be the full Euclidean vectorlike Dirac operator on a supplied large domain, with a closed massive realization satisfying

$$
R_A=D_A^{-1},\qquad \|R_A\|\leq m^{-1}.
\tag{1}
$$

The exterior may have arbitrary volume and gauge field. The following constants depend only on a fixed interior patch and its local connection, not on that exterior. For a rough connection the operator is understood through the symmetrized massive construction and smooth approximation described in [pfaffian-remainder.md](pfaffian-remainder.md).

Choose nested cutoffs $\chi_0,\chi_2,\chi_1$ such that $\chi_0$ equals one on the variation support, $\chi_1=1$ on a neighborhood of $\operatorname{supp}\chi_0$, and

$$
\chi_2=1\text{ on }\operatorname{supp}\chi_0,
\qquad \chi_2[D_A,\chi_1]=0.
\tag{2}
$$

All cutoffs and their derivatives are fixed in physical units. Construct a Dirac operator $D_\Omega$ on a fixed auxiliary torus or fixed extension patch, agreeing with $D_A$ wherever $\chi_1$ is nonzero. Its connection is obtained by a fixed local extension. Write $R_\Omega=D_\Omega^{-1}$ and

$$
Z=1+\|A\|_{C^{-\kappa}(\Omega)},\qquad0<\kappa<1/6.
$$

The extension changes this norm by a fixed factor. The exact global boundary or exterior Schur data are not replaced by those of $D_\Omega$; the two inverses are compared explicitly below.

## Local weighted Schatten bound

The fixed-patch factorization is

$$
R_\Omega=P(1+K_\Omega)^{-1}PU,
\qquad P=(m^2-\Delta_\Omega)^{-1/4}.
\tag{3}
$$

The deterministic Schatten and massive inverse estimates in pfaffian-remainder.md give

$$
\|(1+K_\Omega)^{-1}\|\leq C_m Z^b
\tag{4}
$$

for a finite exponent $b$ depending on the chosen rough regularity. Let

$$
J_s=(1-\Delta_\Omega)^{s/2},\qquad \kappa<s<1/6.
$$

Because $J_s\chi P$ and $PU\chi J_s$ have order $-1/2+s$ on a two-dimensional fixed patch, both belong to $\mathcal S_6$. Equation (3) therefore gives weighted $\mathcal S_3$ bounds for the localized patch inverse, with constants polynomial in $Z$.

The geometric resolvent identity is exact:

$$
\chi_1R_A-R_\Omega\chi_1
=R_\Omega C_1R_A,
\qquad C_1=[D_\Omega,\chi_1]=\gamma\cdot d\chi_1.
\tag{5}
$$

The same formula for adjoints controls the right-localized inverse. Using (1) in (5) yields

$$
\|J_s\chi_0R_A\|_3+
\|R_A\chi_0J_s\|_3
\leq C_{m,\chi} Z^{b_1}.
\tag{6}
$$

The maps between the full space and the auxiliary patch are the restrictions and extensions supplied by the cutoffs. The two-sided form also obeys

$$
\boxed{\quad
G_A:=J_s\chi_0R_A\chi_0J_s\in\mathcal S_3,
\qquad \|G_A\|_3\leq C_{m,\chi}Z^{b_2}.
\quad}
\tag{7}
$$

For (7), first use (5) to separate $\chi_0R_A\chi_0$ into the patch inverse and $\chi_0R_\Omega C_1R_A\chi_0$. The patch term has an $\mathcal S_6$ factor at each end. In the second term use the left weighted patch $\mathcal S_3$ estimate and the right estimate in (6); their product is in $\mathcal S_{3/2}$, hence also in $\mathcal S_3$.

All cutoff commutators are bounded multipliers independent of the connection. Thus (6)–(7) retain the full exterior but acquire no exterior-volume norm. They are stronger than an operator-norm locality estimate.

## Rough compactly supported variations

For a Lie-algebra-valued variation $a$ supported where $\chi_0=1$, put $V_a=i\gamma\cdot a$. The product estimate in pfaffian-remainder.md gives

$$
V_a=J_sB_aJ_s,
\qquad
\|B_a\|\leq C_{\kappa,s}\|a\|_{C^{-\kappa}},
\tag{8}
$$

as a form. Smooth bounded variations are a special case. On smooth approximants, cyclicity identifies the localized trace of three resolvent insertions with

$$
\operatorname{Tr}(R_AV_{a_1}R_AV_{a_2}R_AV_{a_3})
=\operatorname{Tr}(G_AB_{a_1}G_AB_{a_2}G_AB_{a_3}).
\tag{9}
$$

The right side is trace class by three $\mathcal S_3$ factors. It defines the rough limit of the left side and satisfies

$$
\boxed{\quad
|\operatorname{Tr}(R_AV_{a_1}R_AV_{a_2}R_AV_{a_3})|
\leq C_{m,\chi}Z^{3b_2}
\prod_{j=1}^3\|a_j\|_{C^{-\kappa}}.
\quad}
\tag{10}
$$

This estimate does not contain the divergent $L^\infty$ norm of a mollified rough variation. It also does not require a free-momentum high-sector gap in an arbitrary gauge background.

## Third derivative of the full Pfaffian

Let $F(A)=\log W(A)$ in the positive Majorana orientation. For an affine family $D_{\boldsymbol t}=D_A+\sum_jt_jV_{a_j}$, the first two derivatives may require their usual ultraviolet normalization, but the third derivative is unambiguously

$$
\boxed{\quad
D^3F(A)[a_1,a_2,a_3]
=\frac12\operatorname{Re}\operatorname{Tr}\left[
R_AV_{a_1}R_AV_{a_2}R_AV_{a_3}
+R_AV_{a_1}R_AV_{a_3}R_AV_{a_2}
\right].\quad}
\tag{11}
$$

The factor $1/2$ is the Majorana half of the Dirac logarithm. For one repeated direction, $F'''(t)=\operatorname{Re}\operatorname{Tr}(R_tV_a)^3$. Equations (10)–(11) give a finite polynomial local-norm bound independent of the exterior volume.

Every $R_A$ in (11) is the full inverse. Equivalently, its interior-interior block is the inverse of the exact exterior Schur complement. An isolated block propagator has not been substituted.

## Wilson contact term

For a finite link-parametrized Wilson matrix, $D_{\boldsymbol t}$ need not be affine. Write $D_i=\partial_iD$, $D_{ij}=\partial_i\partial_jD$, and $D_{123}=\partial_1\partial_2\partial_3D$. Finite-matrix differentiation gives exactly

$$
\begin{aligned}
\partial_1\partial_2\partial_3F
=\frac12\operatorname{Re}\operatorname{Tr}\bigl[&
RD_{123}-RD_1RD_{23}-RD_2RD_{13}-RD_3RD_{12}\\
&+RD_1RD_2RD_3+RD_1RD_3RD_2\bigr].
\end{aligned}
\tag{12}
$$

Thus a Wilson calculation must retain the first four contact terms. They are absent in (11) because that statement deliberately uses the affine continuum connection convention.

There is a useful finite-regulator estimate for bounded smooth profiles. On a fully two-dimensional Wilson lattice with comparable mesh sizes $h$, perturb links by the corresponding unitary flows $e^{th a}U$. Then

$$
\|D_i\|\leq C\|a_i\|_\infty,
\quad
\|D_{ij}\|\leq Ch\|a_i\|_\infty\|a_j\|_\infty,
\quad
\|D_{123}\|\leq Ch^2\prod_i\|a_i\|_\infty.
$$

Suppose the corresponding localized resolvent has a cutoff-uniform $\mathcal S_3$ bound $M$. Its local rank is $r_h\leq C_\Omega h^{-2}$. Schatten comparison on this rank gives

$$
|\operatorname{Tr}RD_{123}|
\leq C h^{2/3}M\prod_i\|a_i\|_\infty,
$$

and

$$
|\operatorname{Tr}RD_iRD_{jk}|
\leq C h^{1/3}M^2\prod_i\|a_i\|_\infty.
\tag{13}
$$

The exponents follow from $\|\chi R\chi\|_1\leq r_h^{2/3}M$ and $\|\chi R\chi\|_2^2\leq r_h^{1/3}M^2$. Hence these contacts vanish under that precise uniform local-Schatten hypothesis for fixed bounded variations. This calculation does not prove the required rough-field lattice hypothesis, nor does it apply a finite-rank argument to continuous Euclidean time. It specifies what must be checked when transferring (11) back to a Wilson parametrization.

## A nested-cutoff first-score comparison

The local trace theorem also controls the difference of first scores, which is more useful than estimating either first trace separately. From (5),

$$
\chi_0(R_A-R_\Omega)\chi_0
=\chi_0R_\Omega C_1R_A\chi_0.
$$

Use (2) and $[\chi_2,R_\Omega]=R_\Omega[D_\Omega,\chi_2]R_\Omega$ to factor the separated left propagation. With $C_2=[D_\Omega,\chi_2]$,

$$
\boxed{\quad
\chi_0(R_A-R_\Omega)\chi_0
=\chi_0R_\Omega C_2R_\Omega C_1R_A\chi_0.
\quad}
\tag{14}
$$

The cutoff placements are material: $\chi_0\chi_2=\chi_0$ and $\chi_2C_1=0$ are exactly what removes the unwanted second term.

After placing $J_s$ at both ends, the right side of (14) is a product of three $\mathcal S_3$ factors and two bounded commutators. Therefore

$$
\boxed{\quad
\|J_s\chi_0(R_A-R_\Omega)\chi_0J_s\|_1
\leq C_{m,\chi}Z^{b_3}.
\quad}
\tag{15}
$$

Together with (8), this proves

$$
\left|DF_{\mathrm{full}}(A)[a]-DF_\Omega(A)[a]\right|
=\frac12\left|\operatorname{Re}\operatorname{Tr}
[V_a(R_A-R_\Omega)]\right|
\leq C_{m,\chi}Z^{b_3}\|a\|_{C^{-\kappa}}.
\tag{16}
$$

The trace in (16) is finite without a new local counterterm. Its leading ultraviolet part is identical in the two operators and has canceled in the resolvent difference. The statement compares the full operator with an explicit fixed-patch operator; it does not discard the exterior Schur complement.

## Integrated local comparison and Taylor remainder

Let $A_t=A_0+ta$ with $a$ supported in the core, and choose the patch extension along the same affine path. Integration of (16) gives

$$
\begin{aligned}
\big|&[F_{\mathrm{full}}(A_1)-F_{\mathrm{full}}(A_0)]
-[F_\Omega(A_1)-F_\Omega(A_0)]\big|\\
&\leq C_{m,\chi}\|a\|_{C^{-\kappa}}
\bigl(1+\|A_0\|_{C^{-\kappa}(\Omega)}
+\|a\|_{C^{-\kappa}}\bigr)^{b_3}.
\end{aligned}
\tag{17}
$$

This is an exterior-volume-independent comparison of two local logratios with an explicit local-norm cost. It is not a field-independent bound on an arbitrary-background determinant ratio. The patch logarithm on the right is a nonlinear determinant, not its flat Hessian.

Separately, Taylor's integral formula gives

$$
F_{\mathrm{full}}(A_0+a)-F_{\mathrm{full}}(A_0)
=DF_{\mathrm{full}}(A_0)[a]
+\frac12D^2F_{\mathrm{full}}(A_0)[a,a]
+\mathcal R_3,
$$

with

$$
\boxed{\quad
|\mathcal R_3|
\leq C_{m,\chi}\|a\|_{C^{-\kappa}}^3
\bigl(1+\|A_0\|_{C^{-\kappa}(\Omega)}
+\|a\|_{C^{-\kappa}}\bigr)^{3b_2}.
\quad}
\tag{18}
$$

For rough random variations the linear and quadratic terms must retain their actual enhanced/Wick interpretation. Equation (18) controls the nonlinear remainder; it does not define or bound those lower-order random traces by itself. Smooth approximation proves the third-order statement because (10) is uniform in the rough norm.

## What follows for a Jensen-gap argument

If the relevant local rough norms have uniform moments of all orders under a specified measure, then (18) gives every polynomial moment of the nonlinear remainder, independent of exterior volume. The same is true of the comparison error in (17). This is a substantive improvement over the cutoff-dependent $\|a_\varepsilon\|_\infty$ estimate.

It still does not complete the centered conditional Jensen bound.

* The first and second scores in the full exterior background need either direct centered estimates or the fixed-patch comparison (17), with the patch's retained collar data included. Flat-background vacuum polarization does not bound an arbitrary-background quadratic score.
* Polynomial moments of the error in (17) do not imply exponential moments of that error. Multiplying a local reference weight by its exponential can change positive-weight moments. One needs an absolute upper-envelope/approximation argument, an appropriate exponential estimate, or a direct conditional normalization comparison.
* The local rough-norm moments must hold under the actual exterior-averaged conditional fractional-Pfaffian law being used. Pure Yang–Mills moments alone do not silently provide them after reweighting and conditioning.
* The argument varies a connection inside a fixed core. Distinct center-lift bridge fibers and their discrete entropy term remain separate unless a genuine center-changing family with the required local gluing is supplied.

Thus the local nonlinear trace and first-score comparison are established in the affine continuum framework. The remaining stochastic issue is now concentrated in lower-order centered scores and positive-weight normalization under the correct conditional law, rather than an uncontrolled third-order ultraviolet trace.
