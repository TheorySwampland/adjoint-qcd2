# Local Pfaffian variation with arbitrary exterior

Date: 2026-10-30. Status: an exterior-volume-independent local inverse theorem, rough compactly supported third variations of the full Pfaffian, and a trace-class comparison of full and fixed-patch first variations. The estimates are polynomial in a norm of the connection on one fixed physical patch. An exact heat-kernel collar comparison and conditional entropy identity isolate the remaining statistical input. A positive normalized conditional weight moment, regulator matching and center-lift comparison remain open; the block Jensen gap is not yet bounded uniformly in exterior volume.

## Fixed patch and massive inverse

Choose a fixed auxiliary two-torus $\Omega$ whose interior contains the physical variation region and its collars. Every cutoff vanishes near the auxiliary seam. Extend the local connection by multiplying it by a fixed smooth cutoff and then extending by zero. This introduces a legitimate massive torus operator and avoids imposing full Dirichlet data on a first-order continuum Dirac operator.

In a unitary local trivialization assume

$$
A\in C^{-\kappa}(\Omega),\qquad
M=\|A\|_{C^{-\kappa}(\Omega)},\qquad
0<\kappa<\frac12,
$$

and write

$$
D_0^{-1}=P^2U,\quad P=(m^2-\Delta)^{-1/4},\quad
K=PU\,i\gamma\cdot A\,P,\quad m>0.
\tag{1}
$$

For $\kappa<s<1/2$ and $t=1/2-s$, the Besov product estimate
$H^s\cdot H^s\subset B^\kappa_{1,1}$ gives

$$
K=(1-\Delta)^{-t/2}B_A(1-\Delta)^{-t/2},
\qquad\|B_A\|\leq CM.
$$

Its high-output tail is at most $CM(1+Q^2)^{-t/2}$. Moreover,
$\operatorname{Re}[U^*(1+K)]=mP^2$. The massive inverse lemma therefore yields

$$
\|(1+K)^{-1}\|\leq C_m(1+M)^{1/t}.
\tag{2}
$$

The local inverse is

$$
R_\Omega=P(1+K)^{-1}UP.
$$

It defines the natural closed realization with domain
$\{f\in H^{1/2}:D_0f+i\gamma\cdot Af\in L^2\}$ and has operator norm at most $1/m$. Since $P\in\mathcal S_{2p}$ for every $p>2$ on a fixed two-dimensional torus,

$$
\boxed{\quad
\|R_\Omega\|_{\mathcal S_p}
\leq C_{m,\Omega,p,N}(1+M)^b,
\qquad p>2.
\quad}
\tag{3}
$$

Here and below $b$ is a finite exponent determined by the chosen rough regularity. The [local-resolvent note](local-resolvent.md) gives the exact free summability factor, the domain proof and the dependence inherited from (2).

Let $D$ be a supplied global operator agreeing with $D_\Omega$ near the support of a smooth cutoff $\chi$, with compatible local domains and
$R=D^{-1}$ satisfying $\|R\|\leq1/m$. The exterior connection and volume can be arbitrary. With the convention $[D,\chi]=D\chi-\chi D$, restriction to the patch and extension by zero give

$$
D_\Omega\chi-\chi D=\gamma\cdot d\chi=:C_\chi,
$$

$$
\boxed{\quad
\chi R=R_\Omega\chi+R_\Omega C_\chi R.
\quad}
\tag{4}
$$

The sign is positive. Hence

$$
\boxed{\quad
\|\chi R\|_{\mathcal S_p}
\leq\|R_\Omega\|_{\mathcal S_p}
\left(\|\chi\|_\infty+\frac{\|\gamma\cdot d\chi\|_\infty}{m}\right),
\qquad p>2.
\quad}
\tag{5}
$$

The adjoint construction gives the right-localized bound. A cutoff transition of physical width $w$ contributes only $C(1+1/(mw))$. No norm of the exterior field, exterior volume or inverse lattice spacing appears in (5).

## Rough third variation of the full determinant

For the simplest common Schatten exponents, take $0<\kappa<s<1/6$ and let $J_s=(1-\Delta)^{s/2}$. The fixed-patch factors $P$ and $J_sP$ lie in $\mathcal S_6$. Applying (4) on both sides gives, for a core cutoff $\chi_0$,

$$
G_A:=J_s\chi_0R\chi_0J_s\in\mathcal S_3,
\qquad
\|G_A\|_3\leq C_{m,\Omega,\chi}(1+M)^b.
\tag{6}
$$

Let $a_j\in C^{-\kappa}$ be supported where $\chi_0=1$. Their affine continuum insertions are forms

$$
V_j=i\gamma\cdot a_j=J_sB_jJ_s,
\qquad \|B_j\|\leq C\|a_j\|_{C^{-\kappa}}.
$$

The full inverse is retained in the trace, and smooth approximation gives

$$
\operatorname{Tr}(RV_1RV_2RV_3)
=\operatorname{Tr}(G_AB_1G_AB_2G_AB_3).
$$

Three Schatten-three factors make this trace class. For the positive Majorana logarithm $F=\log W$ and the affine family $D+\sum_jt_jV_j$,

$$
\boxed{\quad
D^3F(A)[a_1,a_2,a_3]
=\frac12\operatorname{Re}\operatorname{Tr}
[RV_1RV_2RV_3+RV_1RV_3RV_2],
\quad}
\tag{7}
$$

and

$$
|D^3F(A)[a_1,a_2,a_3]|
\leq C_{m,\Omega,\chi}(1+M)^b
\prod_{j=1}^3\|a_j\|_{C^{-\kappa}}.
\tag{8}
$$

This is a nonlinear arbitrary-background estimate with a local rough-norm cost. It controls the full exterior-coupled determinant, not only its flat-background Hessian. It also avoids the divergent $L^\infty$ norm of a mollified rough variation.

Taylor integration therefore bounds the remainder after the linear and quadratic terms by

$$
|\mathcal R_3(A_0,a)|
\leq C\|a\|_{C^{-\kappa}}^3
\bigl(1+\|A_0\|_{C^{-\kappa}(\Omega)}
+\|a\|_{C^{-\kappa}}\bigr)^b.
\tag{9}
$$

The individual first and second random scores still need their actual renormalized interpretation. Equation (9) does not silently replace their centered estimates by a third-order bound.

## A finite comparison of first variations

The local inverse theorem also gives more than (7). Choose nested cutoffs $\chi_0,\chi_2,\chi_1$ with $\chi_1=1$ near $\operatorname{supp}\chi_0$, $\chi_2=1$ near that same support, and $\operatorname{supp}\chi_2$ contained in the region where $\chi_1=1$. Set $C_i=[D_\Omega,\chi_i]$. Then $\chi_2C_1=0$, and two applications of the cutoff identity give exactly

$$
\begin{aligned}
\Delta_0&:=\chi_0(R-R_\Omega)\chi_0\\
&=\chi_0R_\Omega C_1R\chi_0\\
&=\chi_0R_\Omega C_2R_\Omega C_1R\chi_0.
\end{aligned}
\tag{10}
$$

There are now three inverse factors. The weighted ends and the middle factor imply

$$
\boxed{\quad
J_s\Delta_0J_s\in\mathcal S_1,
\qquad
\|J_s\Delta_0J_s\|_1
\leq C_{m,\Omega,\chi}(1+M)^b.
\quad}
\tag{11}
$$

For $a$ supported in the core, $V_a=J_sB_aJ_s$ and the difference of first scores is consequently the finite trace

$$
\boxed{\quad
DF_{\mathrm{full}}(A)[a]-DF_\Omega(A)[a]
=\frac12\operatorname{Re}\operatorname{Tr}
[B_aJ_s\Delta_0J_s],
\quad}
\tag{12}
$$

with absolute value at most $C(1+M)^b\|a\|_{C^{-\kappa}}$. The leading local ultraviolet contribution cancels in this inverse difference, so no new scalar is introduced. Unequal Schatten exponents extend this first-score theorem to every $\kappa<1/2$, as proved in local-resolvent.md.

For a core-supported affine path $A_t=A_0+ta$, integrate (12), using the same patch extension along the path. Whenever the smooth determinant conventions have been matched, this proves

$$
\begin{aligned}
\big|&[F_{\mathrm{full}}(A_0+a)-F_{\mathrm{full}}(A_0)]
-[F_\Omega(A_0+a)-F_\Omega(A_0)]\big|\\
&\leq C\|a\|_{C^{-\kappa}}
\bigl(1+\|A_0\|_{C^{-\kappa}(\Omega)}
+\|a\|_{C^{-\kappa}}\bigr)^b.
\end{aligned}
\tag{13}
$$

This compares a full local logratio with an explicit fixed-patch logratio. The exterior is controlled by a local-norm cost; it has not been deleted from the operator. The bound depends on the fields in the patch and is not the excluded pointwise constant ratio estimate around every background. For rough random fields, compatible lower-order enhancements and determinant normalizations remain necessary before assigning the two individual logarithms.

Full derivations of (6)–(13), including the exact Wilson contact formula, are in [local-pfaffian-variation.md](local-pfaffian-variation.md).

## Canonical-regulator scope

The canonical spatial Wilson inverse has the exact mass bound $1/m$ for arbitrary histories, and its cutoff commutator satisfies

$$
\|[D_a,\chi]\|
\leq\|\partial_\tau\chi\|_\infty
+v\operatorname{Lip}_h(\chi).
\tag{14}
$$

Its free two-dimensional singular-value sum is also uniformly summable for Schatten exponent $p>2$. Thus no exterior-volume or cutoff loss occurs in these two ingredients.

The remaining local regulator input is a uniform multiplier bound, in one specified local gauge,

$$
\|D_{a,\Omega}-D_{0,a}\|_{H_a^s\to H_a^{-s}}\leq M_a.
\tag{15}
$$

Under (15), the local inverse and weighted estimates above transfer with polynomial dependence on $1+M_a$. Smooth bounded local potentials satisfy it. A specified exponentiated scale-$h$ regularization with bounded $C^{-\kappa}$ norm also satisfies it: its link Taylor remainder is at most $Ch^{1-2\kappa}M^2$. This does not identify arbitrary canonical random links with that regularization.

For link-parametrized Wilson variations, differentiation also produces $RD_{123}$ and $RD_iRD_{jk}$ contact terms. They must be retained until their cutoff estimates have been proved. The affine continuum formula (7) does not assert that they vanish for every rough lattice parametrization.

## Exact pure-gauge collar control

There is a useful local measure statement independent of the determinant. Let a disk $C$ lie strictly inside a larger disk $D$, with a collar of positive physical heat time $T_B$. Let $T_C$ be the inner heat time, $T_D=T_C+T_B$, and $u$ the fixed outer holonomy. Integrating the collar gives the cylinder kernel

$$
K_{\mathrm{cyl},T_B}(u,v)
=\int_G K_{T_B}(u h v^{-1}h^{-1})\,dh.
$$

The inner pure-gauge marginal has the exact density

$$
\frac{d\nu_{C\mid u}}{d\nu_C}(A_C)
=\frac{K_{\mathrm{cyl},T_B}(u,H_C)}{K_{T_D}(u)},
\tag{16}
$$

with all irreducible representations retained. Strict positivity of the compact-group heat kernel yields constants

$$
0<a_-:=\frac{\min K_{T_B}}{\max K_{T_D}}
\leq\frac{d\nu_{C\mid u}}{d\nu_C}
\leq\frac{\max K_{T_B}}{\min K_{T_D}}=:a_+<\infty.
\tag{17}
$$

They are independent of refinement, the exterior volume and the boundary lift $u$. This proves uniform pure-gauge core moment bounds whenever the tested observable is a measurable function of the retained core gauge data. A global gauge-fixed norm or a particular GFF-plus-remainder coupling is not automatically such a function.

Let $\pi_1(d\eta)$ be the actual interacting exterior marginal. Integrating the pure conditional block law $\nu_\eta$ against it defines the refreshed law

$$
d\widehat\mu(\eta,A)=\pi_1(d\eta)\nu_\eta(dA).
\tag{18}
$$

The bounds (17) survive this arbitrary mixture. They concern $\widehat\mu$, which resamples the interior from its pure-gauge law. They do not replace the actual interacting interior conditional law. The exact distinction and its consequences are proved in [local-pfaffian-moment.md](local-pfaffian-moment.md).

For unweighted local inverse norms, these facts do give an annealed theorem. Restrict a Chevyrev–Shen representative on one fixed reference torus to the core, and disintegrate this representative over its local gauge class. This supplies a measurable randomized local gauge witness with finite rough-norm moments; it does not assert a conditional GFF decomposition. The complement of the core in that reference torus has partition kernel

$$
\int_{G^2}K_{T_{\rm comp}}(H_C^{-1}[h,k])\,dh\,dk,
$$

which lies between $\min K_{T_{\rm comp}}$ and $\max K_{T_{\rm comp}}$. Hence the reference-torus core law and the free core law are uniformly equivalent. Gauge covariance preserves the unweighted Schatten norm in (5), while its deterministic constant is independent of every supplied exterior extension. Combining this witness with (17) gives, in the continuum natural realization,

$$
\boxed{\quad
\mathbb E_{\widehat\mu}\|\chi R\|_{\mathcal S_r}^{\,u}
\leq C_{r,u,m,N,\mathrm{geometry}},
\qquad r>2,\quad u<\infty.
\quad}
\tag{18a}
$$

The constant is independent of the exterior volume and of the chosen outer law $\pi_1$. The gauge-witness proof and domain qualification are given in local-pfaffian-moment.md. This conclusion applies to the refreshed continuum law and to unweighted gauge-invariant inverse norms. It does not supply moments under the actual interacting core law, turn weighted $J_s$ norms into gauge-invariant observables, or establish the canonical random-link multiplier hypothesis (15).

For fixed bounded compactly supported profiles, (18a) has a direct nonlinear consequence. Use (7) with ordinary bounded insertions and three unweighted localized $\mathcal S_3$ factors. Then

$$
\mathbb E_{\widehat\mu}
|D^3F(A)[a_1,a_2,a_3]|^u
\leq C_u\prod_{j=1}^3\|a_j\|_\infty^u,
\qquad u<\infty.
\tag{18b}
$$

The same moment control applies along a fixed bounded affine source path and hence to its integrated nonlinear Taylor remainder. In each witness gauge the source transforms homogeneously as $a\mapsto gag^{-1}$, preserving its pointwise norm; adding it increases the local $C^{-\kappa}$ norm by at most $C\|a\|_\infty$. Thus no source-coordinate derivative of the rough gauge transformation enters this corollary. The statement remains under the refreshed law and does not estimate the lower-order centered scores or normalized positive weights.

## The remaining positive conditional moment

For the complete exterior-coupled fermion factor, put

$$
z_\eta=\nu_\eta(W_\eta),\qquad
r_\eta=W_\eta/z_\eta.
$$

The actual interacting joint law is $d\mu=r_\eta\,d\widehat\mu$. The relevant scalar-independent positive moment is

$$
\boxed{\quad
\mathcal R_q(D)=\mathbb E_{\pi_1}\nu_\eta(r_\eta^q),
\qquad q>1.
\quad}
\tag{19}
$$

This retains the full Schur factor and the actual exterior marginal. It is not a negative moment of the Pfaffian.

There is an exact entropy reduction using (19). Let $p=q/(q-1)$ and let $c_\eta$ be any exterior-dependent scalar. The sum of the forward and reverse conditional relative entropies equals $\mathbb E_{\widehat\mu}[(r_\eta-1)\log W_\eta]$, since the conditional normalization terms cancel. Dropping the nonnegative forward entropy and applying Holder gives

$$
\boxed{\quad
\mathbb E_{\pi_1}J(\nu_\eta,W_\eta)
\leq\bigl(\mathcal R_q(D)^{1/q}+1\bigr)
\|\log W_\eta-c_\eta\|_{L^p(\widehat\mu)}.
\quad}
\tag{20}
$$

Thus a local centered logarithmic bound plus one normalized positive conditional moment would suffice. Equations (9) and (13) control the nonlinear remainder and the exterior correction whenever their local rough norms have the required moments. The lower-order local random terms and the moment (19) are still needed.

Polynomial local-norm estimates do not automatically bound (19), because exponentiating a polynomial-moment error need not produce an integrable weight. The fixed-torus canonical upper bound from the previous batch is a bound on the whole closed weight; division by $z_\eta$ leaves a conditional normalization that it does not control uniformly. Treating it as a local ratio estimate would reintroduce the earlier gap.

The present result therefore removes exterior volume from the deterministic inverse, third variation and relative first score. What remains is quantitative control of normalized conditional weights under the correct law, together with a compatible local random-field/gauge construction and the inherited regulator identification. Distinct center-lift bridge fibers still contribute the separate discrete entropy $D(q\Vert p)$; the core-supported affine variations here have not identified a center-changing transfer. Those are the remaining steps before a continuum-uniform block Jensen bound or an area law can be concluded.
