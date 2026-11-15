# Conditional primitive-flux cap positivity

Date: 2026-11-15. Status: a conditional Gaussian-fiber argument for the actual geometric Yang–Mills cap law, awaiting independent review. At even rank and primitive odd flux, the adjoint torus Dirac operator has exactly one zero-mode doublet almost surely, including after conditioning on almost every exterior. The positive local mass cofactor is therefore strictly positive almost surely once its finite renormalized nonzero-spectrum factor is retained. Its conditional cap integral is positive; finiteness holds wherever the inserted amplitude has the required integrability. This supplies no exterior-uniform lower bound and does not itself identify the geometric cofactor with the specified Hamiltonian mass insertion.

The key noise directions are deterministic Cameron–Martin *curvature* shifts which preserve the complete disk boundary connection. No quasi-invariance under a noise-dependent smooth connection translation is assumed.

## Conditional axial noise

Use a rectangular disk $D=(0,\ell)\times(0,t)$ inside the torus, with coordinates $(x,y)$. The rectangular shape is only a coordinate choice for the cap. In complete axial gauge,

$$
A_y=0,\qquad
A_x(x,y)=\int_0^y \xi(x,s)\,ds,
\tag{1}
$$

with the chosen curvature-sign convention absorbed into $\xi$. The curvature noise has the actual Yang–Mills Gaussian covariance, including $g^2$.

Separate its vertical marginal and orthogonal complement:

$$
W(x)=\int_0^t\xi(x,y)\,dy,
\qquad
\xi(x,y)=t^{-1}W(x)+\xi_\perp(x,y),
\qquad
\int_0^t\xi_\perp(x,y)\,dy=0.
\tag{2}
$$

These are independent Gaussian components. The only nonzero boundary connection in this gauge is the top edge $A_x(x,t)=W(x)$. Its stochastic parallel transport gives the based boundary holonomy. Consequently, the disk Yang–Mills bridge constraint involves $W$ alone. The center-flux clutching changes the prescribed lift of that boundary holonomy, but does not involve $\xi_\perp$.

The exact disk Markov disintegration used in [torus-axial-atlas.md](torus-axial-atlas.md) therefore has the following refinement: after conditioning on the exterior and then on $W$, the remaining variable $\xi_\perp$ is the unchanged Gaussian field on

$$
\mathcal H_\perp
=\left\{
f\in L^2(D,\mathfrak{su}(N)):
\int_0^t f(x,y)\,dy=0
\right\}.
\tag{3}
$$

The boundary identification and its spin and center data can be held fixed under changes of $\xi_\perp$. In a based boundary gauge, the identification may depend on the exterior and on the complete top-edge transport of $W$; these are already conditioned variables. This statement is about the pure-gauge conditional law, before multiplying by a fermion amplitude.

For every smooth compactly supported $\mathfrak{su}(N)$-valued function $h$ in $D$, the shift

$$
f_h=\partial_y h\in\mathcal H_\perp
\tag{4}
$$

is a deterministic Cameron–Martin direction. It changes (1) by

$$
\boxed{\delta A_x=h,\qquad\delta A_y=0.}
\tag{5}
$$

The entire boundary connection, and hence its exact holonomy and clutching, remains unchanged. This is stronger than preserving the endpoint only to first order. Smooth curvature approximation can retain (4) as a derivative of the corresponding compactly supported approximation of $h$, so the finite-cutoff boundary repair is unchanged as well.

## The actual finite-parameter Dirac family

Fix one admitted rough cap realization and its exterior. Take any of its regular unitary gauges, with regular connection $B\in C^{-\kappa}$ and gauge transformation $g$ of positive Hölder regularity $\alpha>\kappa$. In the existing construction one can take $\kappa$ small and $\alpha$ close to $1/2$. Hold this gauge fixed while varying the finitely many directions (5). On its protected chart the transformed perturbation is

$$
v_j=\operatorname{Ad}_g(h_j\,dx)\in C^\alpha.
\tag{6}
$$

There is no differentiated parameter-dependent gauge in (6). The exact smooth gauge identities pass to the admitted approximation, so for real parameters this is the actual Dirac family of the shifted axial curvature.

Its positive-chirality expression is affine in the complexified parameters:

$$
\bar\partial_{B,z}
=\bar\partial_B+\sum_{j=1}^m z_j(v_j)^{0,1},
\qquad z\in\mathbb C^m.
\tag{7}
$$

Regard it as a bounded operator $H^{1/2}\to H^{-1/2}$ on the fixed smooth bundle. The negative-Hölder estimate in [rough-holomorphic-cap.md](rough-holomorphic-cap.md) makes the rough zeroth-order part compact relative to the elliptic principal part; the $C^\alpha$ perturbations have the same property. Thus (7) is an entire holomorphic family of Fredholm operators of index zero. Local finite-dimensional Schur complements describe its kernel dimension through analytic matrix minors, including at rank-changing points.

For primitive odd flux at even $N$, every such holomorphic structure has at least one chiral adjoint zero mode by the torus kernel theorem. The bad locus

$$
\mathcal B=\{z:\dim\ker\bar\partial_{B,z}>1\}
\tag{8}
$$

is therefore a closed complex-analytic rank locus on the connected parameter space $\mathbb C^m$. If one complex parameter is outside it, its real section has Lebesgue measure zero. Indeed, a complex-analytic rank locus containing all of an open real ball would have every defining minor vanish holomorphically; continuation would then make it the entire connected family.

This argument uses analyticity on the whole finite-dimensional family. Analyticity only near almost every random base point would not be sufficient.

## A proper family through every admitted base

The [rough cap theorem](rough-holomorphic-cap.md#smooth-local-perturbation-after-a-rough-extension) supplies a smooth compactly supported regular connection perturbation $a$ for which the chiral kernel has dimension one. For a general primitive representative $1\leq b<N$, use the same construction with a stable rank-$N$, degree-$b$ bundle $F$ and determinant $\mathcal O_X(bp)$. Coprimality gives the stable bundle, and the exterior isomorphism's determinant is corrected to $\sigma^b$, where $\sigma$ is the canonical section of $\mathcal O_X(p)$. Since $N$ is even, $F\otimes S\simeq F$; stability makes its traceless spin-twisted homomorphism space one-dimensional. The metric extension and finite smooth perturbation argument are unchanged. Thus the proper-family input applies to every primitive odd $b$, with its actual center lift retained. The local holomorphic construction, rather than an inverse-density estimate, is the input here.

Its $(0,1)$ component can be approximated by a complex linear combination of the allowed axial directions. In a regular chart, pull the desired coefficient back by the *fixed* $g$. It has positive Hölder regularity. Smooth compactly supported functions approximate it in a slightly weaker positive Hölder norm. Since $dx^{0,1}$ is a nonzero scalar multiple of $d\bar z$, complexifying the real Lie algebra spans every complex traceless $(0,1)$ coefficient. A partition of unity handles the finite collection of regular charts while preserving compact support in the cap.

It follows that for some finite family of real smooth $h_j$ and some $z_*\in\mathbb C^m$, the operator in (7) is as close as needed to the minimal-kernel target. Minimal kernel dimension is open in the Fredholm topology once the obligatory one-dimensional kernel is retained. Therefore

$$
\dim\ker\bar\partial_{B,z_*}=1.
\tag{9}
$$

The complex parameters in this step are an analytic device. They are not asserted to be real curvature shifts or to carry a probability measure. Their role is to prove that the real finite-parameter bad locus is proper. All probability statements below use only the real Cameron–Martin directions (4).

Choose once and for all a countable dense set of real smooth compactly supported $h_j$, with support in a countable exhaustion of the cap. Approximation and openness allow the finite family in (9) to be chosen from this set. Hence every admitted rough base lies in at least one of countably many real finite-dimensional curvature families whose bad locus is proper.

In fact two real directions suffice for each witness. Pull the desired complex $(0,1)$ perturbation back to the fixed axial frame and write its coefficient as $h_1+i h_2$, with $h_1,h_2$ valued in the real compact Lie algebra. Approximate these two functions separately from the countable dense set and use the complex parameter $(1,i)$ in (7). A partition of unity is absorbed into the two global compactly supported functions before approximation. Thus the countable family can consist of spans of at most two real Cameron–Martin directions. The uncontrolled quantitative data are the analytic rank-locus complexity and the relative minor amplitude, not a growing dimension of this witnessing noise space.

## Conditional almost-sure minimality

For clarity, the measure argument is elementary. Let $H_j\subset\mathcal H_\perp$ range over the finite spans just constructed, and let $E_j$ be the set of Gaussian cap realizations whose full affine $H_j$ fiber is not contained in the bad-kernel event. The good set is open along each fiber. Rational parameter witnesses make $E_j$ measurable, and it is invariant under translation along $H_j$.

Split $\xi_\perp$ into its Gaussian projection on $H_j$ and its independent orthogonal complement. On every admitted fiber in $E_j$, the bad section is a proper real-analytic rank locus and has zero finite-dimensional Gaussian measure. Fubini gives

$$
\mathbb P(\text{bad kernel}\cap E_j\mid\text{exterior},W)=0.
\tag{10}
$$

The countable union of the $E_j$ covers the admitted full-measure rough class by (9). Therefore

$$
\boxed{
\mathbb P\!\left(
\dim_{\mathbb C}(\ker D_A,J)=1
\mid\text{exterior},W
\right)=1
}
\tag{11}
$$

for almost every conditioned datum. Integrating out $W$ proves the same statement conditional on almost every exterior alone. The countable proper-fiber lemma, including its complex-witness qualification, is recorded in [gaussian-kernel-zero-set.md](gaussian-kernel-zero-set.md#countable-proper-fiber-criterion).

This proof avoids a global Gaussian zero-one assertion in the presence of holonomy parameters. It also avoids a measurable choice of the exterior-dependent Oka construction: only countably many predetermined noise subspaces appear in the final measurable argument.

## Ordinary component

The same proof applies to the ordinary bundle at every rank $N\geq2$, with minimal chiral kernel dimension zero. For its deterministic completion choose

$$
F=\bigoplus_{i=1}^N L_i,\qquad
\bigotimes_iL_i=\mathcal O_X,\qquad
L_iL_j^{-1}\not\simeq S\quad\text{for all }i,j.
\tag{11a}
$$

There are such degree-zero lines: choose generic points of the Picard torus subject to their one product constraint, avoiding the finitely many proper coincidence conditions. Then $H^0(\operatorname{End}_0F\otimes S)=0$. The Oka isomorphism and metric completion retain the prescribed ordinary exterior and determinant trivialization. The regular-gauge Fredholm argument again provides a proper finite family of boundary-preserving curvature shifts through every admitted base.

Replacing (8) by the locus of noninvertible chiral operators therefore gives

$$
\boxed{
\mathbb P\!\left(\ker D_A=0
\mid\text{ordinary exterior},W\right)=1.
}
\tag{11b}
$$

Once the ordinary amplitude retains its finite centered-quadratic factor and the free-positive orientation for the chosen nontrivial torus spin, it is strictly positive almost surely. This includes both NSNS and RNS; their nontrivial spin lines differ, but the finite avoidance in (11a) applies to either. The statement is at any fixed positive area. Integrability and any absolute normalization match remain separate from this zero-set argument.

## Enhancement and the positive cofactor

The probability argument does not require a small-ball theorem for the numerical value of the centered quadratic factor. It needs that factor to be finite almost surely on the actual coupled enhancement. That property is the local and seam enhancement conclusion of the inherited construction, carried with the fixed spin and center bundle.

The deterministic noise directions used above preserve this class. In a fixed regular gauge, write $B_n$ for the original approximants and $v_n=\operatorname{Ad}_{g_n}(h\,dx)$. The latter converge in a positive Hölder class. The change of the critical quadratic response is

$$
Q(B_n+v_n)-Q(B_n)
=Q(B_n,v_n)+Q(v_n,B_n)+Q(v_n).
\tag{12}
$$

Every term on the right converges without a new subtraction: the order-zero polarization pairs a $C^{-\kappa}$ field with a positive-regularity field of exponent greater than $\kappa$. The mixed Young terms of the geometric curvature lift are retained as part of the same Cameron–Martin translation. Neither an independent quadratic variable nor an altered reference scalar is introduced.

For a nonzero nonnegative smooth mass profile $w$ inside the cap, a nonzero chiral zero mode cannot vanish on the open set where $w>0$. In the rough holomorphic frames this is ordinary holomorphic unique continuation. Thus (11) gives

$$
\langle u_A,w u_A\rangle>0
\quad\text{almost surely}.
\tag{13}
$$

In the positive-mass Pfaffian orientation, the complete cofactor is

$$
C_A(w)=\mathcal N(A)\langle u_A,w u_A\rangle,
\qquad 0<\mathcal N(A)<\infty,
\tag{14}
$$

where $\mathcal N$ is the nonzero-spectrum factor with its finite centered-quadratic normalization. The finite factor in (14) is essential: kernel counting alone would not imply (14). Once the constructed flux component has this matched normalization, its regularized determinant on the kernel complement is nonzero and the finite real quadratic exponential is positive. Equations (11)–(14) prove

$$
\boxed{C_A(w)>0\quad\text{for almost every primitive-flux Yang--Mills connection}.}
\tag{15}
$$

The operator proof and its conditional Gaussian factorization do not rely on a weak-area bound. Integrability of the complete inserted amplitude remains a separate issue. Without that bound its positive conditional integral may be $+\infty$; wherever $C_A(w)\in L^1$ for the matched amplitude, disintegration gives

$$
\boxed{
0<F_1^D(\eta)
=\int C_A(w)\,d\mu_1^\eta(A)<\infty
}
\tag{16}
$$

for almost every flux-one exterior $\eta$, and identically with $1$ replaced by any primitive $b$. The subsequent [canonical primitive-cofactor theorem](canonical-primitive-cofactor.md) supplies the actual component phase, finite normalization, all-area $L^1$ identification, and the physical Ramond mass trace in its stated conventions. Positivity gives $0\leq C_A(w)\leq\|w\|_\infty C_A(1)$, so its full-mass $L^1$ theorem also controls the local profile here. With that matched construction, the finiteness qualification in (16) is fulfilled at each fixed positive torus size and coupling.

## Transfer to the ordinary exterior weight

The last statement must be placed on the exterior measure used by the comparison criterion. Let $a>0$ be the cap area and let $H_\eta$ be its based boundary holonomy in the common exterior lift. Disk Yang–Mills gluing makes the ordinary and flux-$b$ exterior marginals differ, up to their finite normalization constants, by

$$
\frac{K_{g^2a}(\zeta^bH_\eta)}
{K_{g^2a}(H_\eta)}.
\tag{17}
$$

An inverse or conjugate can replace the arguments under the opposite orientation convention; strict positivity is unchanged. The compact-group heat kernel is smooth and strictly positive at every positive time. Its maximum and positive minimum on SU($N$) therefore bound (17) above and below. The two pure-gauge exterior measures are equivalent.

Consequently, the almost-everywhere positivity in (16) also holds for the ordinary exterior law. Reweighting that law by the nonnegative ordinary cap integral $F_0(\eta)$ preserves the null set. If $0<Z_{\rm u}<\infty$ and the inserted amplitude is integrable, the ratio

$$
\frac{F_1^D(\eta)}{F_0(\eta)}
$$

is thus finite and strictly positive for almost every exterior sampled from the ordinary fermion-weighted law, on which $F_0>0$. The heat-kernel equivalence is a statement about the pure gauge exterior marginal; it is not an operator comparison between the two fermion caps.

No positive constant uniform in exterior or torus size follows. In particular, for each fixed finite volume one can find a positive-measure set with a lower ratio bound simply by decomposing the positive random variable into its superlevel sets, but the bound and the set's probability can deteriorate as the volume grows. The bulk nonvanishing criterion still needs their quantitative control.

## Annular transfer and conditional likelihood

This further annular consequence is new and awaits independent review. Fix the torus, a primitive $b$, and nested caps $D_r\subset D_R$. Keep one nonzero nonnegative mass profile $w$ supported in the smallest cap throughout. Localize the center clutching there as well, so the two bundle components have the same identified exterior for every larger cap. Enlarging the cap then integrates a zero-flux annulus; it does not move or add mass insertions.

First, the actual matter transfer across such an annulus preserves its affine channels. At each smooth cutoff its generators are the Sugawara stress and gauge-coupled currents. The actual periodic gauge identifications on the annulus also act within current modules. Thus, with $P_\lambda$ the chiral affine-module projection and with the boundary circles identified in the usual unit-circle convention, every fixed-history transfer obeys

$$
K_A P_\lambda=P_\lambda K_A.
\tag{18}
$$

The opposite chirality has the corresponding relation. Common scalar subtractions do not alter it, and it passes to the admitted transfer limit. In particular, gauge integration retains the support relation

$$
\mathcal T(P_\lambda QP_\lambda)
=P_\lambda\mathcal T(Q)P_\lambda,
\qquad
\mathcal T(Q)=\int K_AQK_A^\dagger\,d\mu_{\rm ann}(A),
\tag{19}
$$

on its admitted positive forms. No unitality or boundedness on every boundary vector is assumed in (19). The ordinary cap occupies $\mathcal V_0$, whereas the one-mass flux cap occupies $\mathcal V_{J^b\star\mathrm{adj}}$, as established in [sphere-cap-selection.md](sphere-cap-selection.md). For $N>2$ these are distinct. Annular positivity improvement within either module therefore cannot create an initially missing inserted-channel component. A boundary-energy upper bound alone does not exclude concentration on the ordinary vacuum face.

The correctly normalized probability statement is separate from this support relation. Write $\Lambda$ for the common deterministic scalar conversion in [canonical-primitive-cofactor.md](canonical-primitive-cofactor.md), and retain its pure-gauge normalizations $Z_b^{\rm rad}$. On their respective full bundle components, define the ordinary probability and the unnormalized positive inserted measure by

$$
d\Pi_0
=\frac{\Lambda Z_0^{\rm rad}}{Z_{\rm u}}F_{A,0}\,d\mu_0(A),
\qquad
d\Xi_{b,w}
=\frac{\Lambda Z_b^{\rm rad}}{Z_{\rm u}}C_{A,b}(w)\,d\mu_b(A).
\tag{20}
$$

Their total masses are $1$ and

$$
M_w=\Xi_{b,w}(1)
=\frac{\mathcal C_b^{\rm can}(w)}{Z_{\rm u}}>0,
\tag{21}
$$

respectively. Here $\mathcal C_b^{\rm can}(w)$ is the matched time-ordered local mass insertion; it is the uniform mass derivative only when $w=1$. Its finiteness follows from $C_A(w)\leq\|w\|_\infty C_A(1)$. The profile in this annular argument is fixed, rather than enlarged with $D_r$.

Push both measures to the common exterior of $D_r$, and call the resulting Radon–Nikodym derivative $L_r$. If

$$
F_{0,r}(\eta)=\mathbb E_{\mu_0}[F_{A,0}\mid\eta],
\qquad
F_{b,r}^{w}(\eta)=\mathbb E_{\mu_b}[C_{A,b}(w)\mid\eta],
$$

then the exact pure-gauge marginal ratio, including its normalizations, gives

$$
\boxed{
L_r(\eta)
=
\frac{K_{g^2|D_r|}(\zeta^bH_\eta)}
{K_{g^2|D_r|}(H_\eta)}
\frac{F_{b,r}^{w}(\eta)}{F_{0,r}(\eta)}.
}
\tag{22}
$$

Indeed, $d\mu_{b,r}/d\mu_{0,r}$ equals $Z_0^{\rm rad}/Z_b^{\rm rad}$ times the heat-kernel ratio in (22); the constants in (20) cancel it. The common $\Lambda$ cancels as well. The raw cap ratio alone is not the likelihood when this heat-kernel factor is omitted.

Let $\mathcal F_r$ be the exterior sigma-algebra, viewed on the ordinary gauge probability space. Since $\mathcal F_R\subset\mathcal F_r$, consistency of the two exterior pushforwards yields

$$
\boxed{
L_R=\mathbb E_{\Pi_0}[L_r\mid\mathcal F_R],
\qquad
\mathbb E_{\Pi_0}L_r=M_w.
}
\tag{23}
$$

For a bounded $\mathcal F_R$-measurable test $f$, both sides of the first identity integrate against $f\,d\Pi_0$ to $\int f\,d\Xi_{b,w}$, which proves it without identifying the two full bundle spaces. Thus these likelihoods form a reverse martingale as the caps grow.

Conditional Jensen contracts convex functions of $L_r$, when their expectations exist. Equivalently, after normalizing the inserted measure by $M_w$, forgetting an annulus contracts the relative entropy of its exterior law against the ordinary fermion-weighted exterior law. No full-mass $L^2$ estimate is needed or inferred. These contractions preserve the total mean (21); they cannot furnish an absolute lower bound on it.

Equations (19) and (23) record the limit of the fixed-width annulus route. It may regularize a component already present and reduce fluctuations of its likelihood. It supplies neither the incoming $J^b\star\mathrm{adj}$ weight nor a lower scale for $\mathcal C_b^{\rm can}(w)/Z_{\rm u}$. The [free-exterior decay](free-exterior-cap-decay.md) is compatible with this conclusion even after any fixed physical collar is included. The missing estimate concerns the actual thermodynamic distribution of that incoming channel, not positivity improvement across affine modules.

## Scope

The actual gain is almost-sure minimal kernel and hence positive conditional primitive-flux cap weight on the admitted geometric law, with the complete finite enhancement retained. It replaces a formal full-support assumption by boundary-preserving Gaussian curvature directions and finite analytic rank loci. It does not replace those curvature directions by arbitrary smooth connection additions.

The [canonical primitive-cofactor construction](canonical-primitive-cofactor.md) supplies the Ramond insertion, relative component phase, and fixed-volume integrability used in (16). The remaining nonvanishing target is an exterior-uniform quantitative comparison on a set of uniformly positive ordinary fermion-weighted probability. Strict positivity at each finite volume is weaker than that target.
