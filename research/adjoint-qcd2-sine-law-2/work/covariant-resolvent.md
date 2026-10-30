# Covariant resolvent and the anomaly source

Date: 2026-10-29. Status: an exact finite-dimensional source identity explains what changes when the covariant anomaly is integrated with a gauge-dependent inverse. Fixed-background heat-kernel domination is valid, but it does not close the field-strength correlation equation. The inverse derivative, dressing derivative, and regulator Ward remainder must be retained. No decay theorem for the actual ground state, neutral mass gap, or nonzero mass coefficient is established.

## A homogeneous operator equation is not a configuration equation

Write $F=F_{12}$ in Euclidean signature and let $\mu_S^2>0$ denote the anomaly coefficient in the convention of [dressed-anomaly.md](dressed-anomaly.md). For a smooth fixed connection,

$$
K_A=-D_A^2+\mu_S^2
$$

is strictly positive with periodic, decaying, or Dirichlet boundary conditions. If one imposed $K_AF[A]=0$ on each gauge configuration, its positive quadratic form would imply $F[A]=0$. That is not the quantum field equation. The weak covariant equation discussed by [Langmann–Semenoff, equations (23)–(25)](https://www.esi.ac.at/preprints/esi110.pdf) becomes a correlation identity with source and ordering contacts. Even the Abelian Schwinger model does not have Euclidean random-field samples satisfying the homogeneous massive equation.

The heat equation below acts on a fixed background connection. Its proper-time parameter is not physical Euclidean time evolution by the gauge-theory Hamiltonian.

## What the fixed-background inverse does prove

For a unitary adjoint connection and a connection Laplacian without an additional indefinite curvature potential,

$$
\|e^{tD_A^2}(x,y)\|_{\mathrm{op}}\leq p_t(x,y).
\tag{1}
$$

The lattice path expansion gives a direct proof: each path carries a unitary transport of norm one, while its positive scalar coefficient is the corresponding scalar random-walk coefficient. The smooth limit gives the connection heat-kernel version. Integrating proper time yields

$$
\boxed{\quad
\|G_A(x,y)\|_{\mathrm{op}}
\leq G_{\mu_S}(x,y),\qquad G_A=K_A^{-1}.
\quad}
\tag{2}
$$

On the plane $G_{\mu_S}(x,y)=(2\pi)^{-1}K_0(\mu_S|x-y|)$. On a finite domain the right side is the scalar Green kernel with the same boundary condition. The proof and its precise exclusions are given in [heat-kernel-source.md](heat-kernel-source.md).

Equation (2) controls a quenched auxiliary adjoint probe. It does not identify the gauge-theory field-strength covariance with $\langle G_A\rangle$. Pointwise field-strength moments also require their own regulator and smearing; their unsubtracted coincident values cannot be assumed uniformly finite.

## Exact regulated Ward notation

Here is a finite-dimensional formulation that keeps the source calculation unambiguous. Let $A_e$ be finitely many real regulator coordinates, $F_i(A)$ a regulated curvature, and

$$
C_{ie}(A)=\partial_eF_i(A).
$$

Indices $i$ include the field-strength position and adjoint color; $e$ includes gauge position, direction, and color. For the continuum curvature variation, $C_Aa=D_1a_2-D_2a_1$, and

$$
C_AC_A^*=-D_A^2.
\tag{3}
$$

Suppose first that the regulated bosonic part is $\|F\|^2/(2g^2)$, with the remaining action denoted by $S_{\mathrm{rest}}$. Keep its gauge derivative $j_e=\partial_eS_{\mathrm{rest}}$ inside the expectation; fermions may remain unintegrated, so no division by a vanishing massless Pfaffian is necessary. Gauge-fixing or measure derivatives, if present in these coordinates, belong to the same remaining derivative.

Let

$$
K_A=C_AC_A^*+\mu_S^2I,\qquad
\mathcal R_i=(\operatorname{div}_A C)_i-(C_Aj)_i
+\frac{\mu_S^2}{g^2}F_i,
\quad
(\operatorname{div}_A C)_i=\sum_e\partial_e C_{ie}.
\tag{4}
$$

Ordinary integration by parts gives the exact identity

$$
\boxed{\quad
\left\langle(K_AF)_i\,\mathcal O\right\rangle
=g^2\left\langle\sum_eC_{ie}\partial_e\mathcal O
+\mathcal R_i\mathcal O\right\rangle.
\quad}
\tag{5}
$$

This is an identity for regulated observables, not a pointwise equation for $F$. In the continuum curl convention, the formal functional divergence of $C_A$ vanishes: a derivative of its connection term contracts an antisymmetric spacetime tensor with equal directions, or a structure constant with repeated color indices. The anomaly condition $(C_Aj)_i=(\mu_S^2/g^2)F_i$ would then make $\mathcal R=0$ on the class of insertions for which that renormalized Ward identity is valid.

No exact continuum anomaly is being assumed at a finite Wilson or finite-mode cutoff. Its axial breaking term, gauge-action discretization, and measure contributions remain in $\mathcal R$. If the chosen finite connection Laplacian differs from $CC^*+\mu_S^2$, its difference acting on $F$, divided by $g^2$, is added to $\mathcal R$. These terms are explicit regulator data.

The same statement is safe on compact gauge-link variables: replace $\partial_e$ by Haar-divergence-free Lie derivatives, and use $\sum_eX_eC_{ie}$ in (4). For the actual Euclidean transfer regulator one may define $j_e=X_eS-g^{-2}(C^*F)_e$; it includes the known difference between the gauge action and the chosen curvature square. The exact Haar version of (5) then holds without changing the regulator. Its more general vector-field form is recorded in heat-kernel-source.md.

## Inverting before taking the expectation

Let $G_A=K_A^{-1}$. In (5), choose the insertion separately for each $i$ as $\mathcal O_i=G_{li}(A)F_m(A)$ and sum over $i$. Since the inverse identity is used before expectation, the result is

$$
\boxed{\quad
\langle F_lF_m\rangle
=g^2\delta_{lm}-g^2\mu_S^2\langle G_{lm}\rangle
+g^2\langle\mathcal V_lF_m\rangle
+g^2\langle(G\mathcal R)_lF_m\rangle,
\quad}
\tag{6}
$$

where

$$
\mathcal V_l(A)=\sum_{i,e}C_{ie}(A)\partial_eG_{li}(A),
\qquad
\partial_eG=-G(\partial_eK)G.
\tag{7}
$$

The first two terms follow from $GCC^*=I-\mu_S^2G$. Thus the local contact is retained. In the Abelian massless Schwinger case, $C$ and $K$ are background independent, $\mathcal V=0$, and the correctly normalized identity is $\langle FF\rangle=g^2\delta-g^2\mu_S^2G_{\mu_S}$. The sign of the separated Euclidean $F_{12}$ correlation differs from that of the Wick-rotated physical electric correlator; a positivity assertion must use its chosen convention.

For a field-dependent non-Abelian $K$, omitting (7) is not justified by (2). It arises because the inverse itself is part of the observable being differentiated. A Ward remainder that vanishes against fixed smooth insertions need not vanish against this cutoff-dependent inverse insertion. That further limit requires a uniform estimate.

## The inverse source has a geometric part and a determinant part

In the finite Cartesian formulation, write $H_{i,ab}=\partial_a\partial_bF_i$ for the Hessian of the curvature map and $M=C^*GC$. Expanding (7), and using symmetry of this Hessian, gives the exact identity

$$
\boxed{\quad
\mathcal V
=-G\left[H:M+\frac12C\nabla_A\log\det K\right],
\qquad
(H:M)_i=\sum_{a,b}H_{i,ab}M_{ab}.
\quad}
\tag{8}
$$

The second term is the curl of an auxiliary scalar-determinant current. It is not the physical Majorana determinant current already used in the anomaly. The first term is the curvature-map Hessian contraction and remains even when $\operatorname{div}C=0$. Indeed,

$$
M=I-\mu_S^2(C^*C+\mu_S^2I)^{-1},
$$

so $\operatorname{div}C=0$ only rewrites that term as
$H:M=-\mu_S^2H:(C^*C+\mu_S^2I)^{-1}$. It does not remove it. The Hessian has no general positive sign. The identity (8) has a corresponding covariant regulator form, with connection and measure terms retained; singular coincident continuum expressions are not defined by dropping those terms.

Smooth variations are not wholly uncontrolled: for $K=-D^2+\mu_S^2$ and bounded $\delta D$, resolvent factorization gives $\|\delta G\|\leq C\|\delta D\|_\infty\mu_S^{-3}$. This operator-norm estimate does not bound the traced or coincident source in (7), nor its correlation with a remote field strength. Those are the quantities needed in (6).

## An exact nonzero-source example

The inverse source is not an artifact of a completely arbitrary matrix $K$. Consider the finite SU(2) adjoint curvature map

$$
F(a,b)=a\times b,\qquad a,b\in\mathbb R^3,
$$

and the ordinary positive measure with action

$$
S(a,b)=\frac{|a\times b|^2}{2g^2}
+\frac{\mu_S^2}{4g^2}(|a|^2+|b|^2).
\tag{9}
$$

Here $\operatorname{div}C=0$ and $C\nabla S=KF/g^2$ exactly, with

$$
K=(\mu_S^2+|a|^2+|b|^2)I-aa^T-bb^T.
$$

Thus (5) has no Ward remainder. At $a=Ae_1$, $b=Be_2$, put $k_1=\mu_S^2+B^2$, $k_2=\mu_S^2+A^2$, and $k_3=\mu_S^2+A^2+B^2$. Direct differentiation gives

$$
\boxed{\quad
\mathcal V_3=-AB\left[
\frac1{k_1k_3}+\frac1{k_2k_3}+\frac4{k_3^2}\right]\ne0.
\quad}
\tag{10}
$$

This model verifies that curvature antisymmetry and a zero functional divergence do not cancel the inverse derivative. It is a finite-dimensional algebraic model, not the specified gauge Hamiltonian. Its displayed source happens to be antiparallel to $F$; it is not a counterexample to a favorable sign that might follow from additional two-dimensional gauge dynamics. Conversely, positivity of $CC^*+\mu_S^2$ alone cannot establish such a sign: the map $F(a,b)=ua+a\times b$ at $b=0$ gives a source parallel to $F$ for $u>0$, as computed in heat-kernel-source.md. Neither example replaces an estimate in the actual gauge measure.

## A physical dressing adds another source

The bare two-index covariance in (6) is gauge covariant, not a separated gauge-invariant observable. Let $W_{lm}(A)$ transport the field at $m$ to $l$, and consider $\langle F_l^TW_{lm}F_m\rangle$. Apply (5) with the insertion $G_{li}^TW_{lm}F_m$. In addition to the terms corresponding to (6), the product rule gives

$$
\mathcal L_W(l,m)
=\sum_{i,e}C_{ie}\,(G_{li})^T
(\partial_eW_{lm})F_m.
\tag{11}
$$

The result contains the contact, $-g^2\mu_S^2\langle\operatorname{Tr}(G_{lm}W_{lm}^T)\rangle$, the inverse source $\langle\mathcal V_l^TW_{lm}F_m\rangle$, the dressing source (11), and the regulator Ward remainder. This is the resolvent version of retaining the path terms in dressed-anomaly.md. Replacing the single path by a heat-kernel average changes $W$ but does not suppress its functional derivative; the Duhamel derivative of that heat kernel supplies it explicitly.

In particular, a source term such as $\langle\mathcal V_lF_m\rangle$ does not necessarily carry a Green kernel joining $l$ to $m$. Differentiating $G$ produces a Green line to the variation point and a local loop or contraction there; its remaining correlation with $F_m$ is a new dynamical correlation. Fixed-background decay of each Green line is therefore not by itself a decay bound in the external separation.

## Consequence and missing estimate

Covariant heat-kernel domination removes the need to estimate the norm of one chosen path transport, but it does not remove the anomaly source problem. One would need a continuum definition and a uniform localized or contractive bound on the complete feedback in (6) and (11), including $G\mathcal R$ for the regulator used. An estimate of $G_A$ alone is insufficient.

For a straight temporal dressing, the intermediate transfer space is the static-adjoint sector already identified in dressed-anomaly.md. A proper-time heat-kernel dressing averages paths that need not be monotone in physical Euclidean time, and it does not automatically have that same spectral representation or an ordinary neutral two-point representation. Even a decay estimate for such a dressed observable would still need a source-channel and completeness comparison before implying a physical bulk gap.

The present result is the exact source formula, not a proof that the feedback can never be controlled. It specifies what a successful covariant-resolvent argument must additionally estimate without treating the weak quantum anomaly equation as a homogeneous c-number PDE.
