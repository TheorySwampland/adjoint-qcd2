# A local convexity constraint on current ground restrictions

Status: a general-rank estimate for the actual scalar-current Hamiltonian. Mixing any two translation-invariant scalar tangent families forces the Wigner–Yanase convexity defect of every fixed physical current packet to vanish. The defect is an explicit positive integral of differences of modular resolvents. At fixed circumference its exact vanishing is rigid under faithfulness; in the thermodynamic limit a current-tail support obstruction remains. No uniqueness of the bulk current ground restriction, nonzero primary affinity, or sine lower bound is claimed.

The additional read-only cache attempt was read through its complete [ATTEMPT.md](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md). Its local current-variance theorem is accepted as a starting result and used below; the source construction already completed in this unit is retained.

## The square-root mixture

Use the accepted massless current-factor realization on positive Hilbert–Schmidt fields $X(h)\geq0$, with the Haar integral included in the norm. The residual Cartan constraint is $[J_0^H,X(h)]=0$. Weyl, coroot and neutral-center transitions act by conjugation and holonomy pullback.

For two normalized positive neutral fields put

$$
\rho_i(h)=X_i(h)^2,\qquad
\rho_t=(1-t)\rho_0+t\rho_1,\qquad
X_t=\sqrt{\rho_t},\qquad 0<t<1.
\tag{1}
$$

The inherited square-root contraction preserves the physical domain, norm and neutral sector. One-chiral anticommutator terms and every common scalar subtraction are linear in $\rho$. Radial and current Dirichlet terms are convex in $\rho$. Thus, for the actual closed current form,

$$
\Delta_L(t):=(1-t)q_L[X_0]+tq_L[X_1]-q_L[X_t]\geq0.
\tag{2}
$$

Let $h_L=q_L-E_*(L)\|\cdot\|^2$. Since $h_L[X_t]\geq0$,

$$
0\leq\Delta_L(t)
\leq(1-t)h_L[X_0]+t h_L[X_1].
\tag{3}
$$

This is an actual energy bound, not a comparison of assumed infrared vacuum energies. In particular, if each input has excess at most $\delta g^2L$, then $\Delta_L(t)\leq\delta g^2L$.

## The positive quadratic defect

For a Hermitian current operator $J$, define the pointwise defect

$$
\delta_J(\rho_0,\rho_1;t)
=(1-t)\|[J,X_0]\|_2^2
+t\|[J,X_1]\|_2^2
-\|[J,X_t]\|_2^2.
\tag{4}
$$

It is nonnegative by Lieb concavity of $\operatorname{Tr}\sqrt\rho\,J\sqrt\rho\,J$. More is true: at fixed $\rho_0,\rho_1,t$, (4) is a positive semidefinite quadratic form in the real vector space of Hermitian $J$. Hence a positive coefficient-space comparison of current kernels can be applied to the defect itself. This avoids subtracting a family of current jumps from the Hamiltonian or estimating a divergent raw electric expectation.

The exact formula in [current-convexity-defect.md](current-convexity-defect.md) makes the positivity quantitative. Write

$$
A_i=L_{\rho_i},\qquad B_i=R_{\rho_i},\qquad
C_i(s)=A_i+s^{-1}B_i,
\qquad
u_i(s)=C_i(s)^{-1}s^{-1}B_iJ .
\tag{5}
$$

Here $L_\rho,R_\rho$ act by left and right multiplication on Hilbert–Schmidt operators. For faithful finite restrictions,

$$
\boxed{\quad
\delta_J
=\frac2\pi\int_0^\infty s^{-1/2}
\sum_{i=0}^1p_i
\left\|C_i(s)^{1/2}\bigl(u_t(s)-u_i(s)\bigr)\right\|_2^2\,ds,
\qquad (p_0,p_1)=(1-t,t).
\quad}
\tag{6}
$$

The source note supplies the closed-form and nonfaithful limit, regularized by the actual faithful fixed-circle current ground density. No bound on an inverse density is assumed uniform in $L$.

Formula (6) identifies the missing strictness: it measures disagreement of current modular resolvents in the state-dependent weighted norm. A norm difference between the density matrices themselves is not present on its right side.

## Extracting an entire physical packet family

Choose a nonzero real smooth profile $f$ of fixed physical width $\ell$, with $\int f=0$. Set

$$
\widehat f(p)=\int_{\mathbb R}f(y)e^{-ipy}\,dy,
\qquad
B_f=\sup_{p\in\mathbb R}p^2|\widehat f(p)|^2<\infty.
\tag{7}
$$

The zero integral removes the covariantly constant Cartan component and makes the ratio harmless at a soft root momentum approaching zero. For a fixed shape $f(y)=f_0(y/\ell)$, $B_f$ is independent of $\ell$.

Let $S_x^A(h)$ be the current smeared with the translate of $f$, with adjoint parallel transport to the packet's anchor. On a constant-Cartan chart its root Fourier momenta are

$$
p_{n,\alpha}(h)=\frac{2\pi n+\alpha(h)}L.
\tag{8}
$$

These packet generators have a genuinely local form domain. The cache's [local-current-variance.md](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/local-current-variance.md), equation (6), bounds $J(f)^2$ by a local QEI-shifted Sugawara stress form and explicit smearing constants. Its normal-representation transfer covers the current source and retains all exterior correlations. This supplies uniform fixed-width second moments and the local spectral regularizations needed here; no new global ordinary-spin CAR representation is being assumed for a source.

The Fourier coefficient of the packet is $L^{-1}\widehat f(p_{n,\alpha})$, with the usual phase locating its anchor. Pair conjugate roots and modes to obtain Hermitian current directions and sum the real color components. Covariant Parseval gives

$$
\int_0^Ldx\sum_A\delta_{S_x^A(h)}
=\frac1L\sum_{n,\alpha}
|\widehat f(p_{n,\alpha}(h))|^2\,
\delta_{J_{n,\alpha}} .
\tag{9}
$$

For complex directions on the right, $\delta$ denotes the corresponding adjoint-paired quadratic defect. The pairing convention is used consistently in the electric form.

The canonical electric coefficient is proportional to $g^2/(Lp^2)$; in the unpaired root convention it is $g^2/(2Lp^2)$. Since (4) is a positive quadratic form, (7)–(9) imply

$$
\boxed{\quad
\Delta_L(t)\geq
c_E\frac{g^2}{B_f}
\int_{\mathcal A}J(h)\,dh
\int_0^Ldx\sum_A\delta_{S_x^A(h)} ,
\quad}
\tag{10}
$$

where $c_E>0$ is the fixed adjoint-pair counting factor of the canonical electric normalization; it can be taken $1/2$ in the unpaired convention above. Its value is independent of $L$, the two input fields and their excess energies.

To justify (10), first retain a finite symmetric current cutoff on a regular alcove subset. Every normal-ordering and zero-current drift term is linear in $\rho$, so it cancels from (2). The remaining current defects are nonnegative. Coefficient domination and Parseval apply before any limit. Remove the cutoff using the inherited current form convergence, then exhaust the alcove using the positive soft forms and wall core. The bound in (7) is uniform in the shifted momenta, so no inverse wall distance is introduced. The radial contribution to (2) is nonnegative and may be discarded.

This extraction is different from retaining finitely many isolated local current directions. It controls the full continuously translated family at its actual Coulomb weight. It uses no finite-rank example or numerical spectral calculation.

## Local modular matching on tangent pairs

Take the input densities to be translation invariant in the current representation. This can be arranged by averaging the squared densities and taking their positive square root; the inherited convexity and scalar-current construction preserve the tangent property. Gauge-covariant translation changes the packet anchor and rotates its color frame, so the color sum in (10) is independent of $x$.

Define the fixed-packet quantity

$$
\mathscr D_{f,L}(X_0,X_1;t)
=\int_{\mathcal A}J(h)\,dh
\sum_A\delta_{S_0^A(h)} .
\tag{11}
$$

Combining (3) and (10) gives the explicit estimate

$$
\boxed{\quad
\mathscr D_{f,L}(X_0,X_1;t)
\leq
\frac{B_f}{c_Eg^2L}
\bigl[(1-t)h_L[X_0]+t h_L[X_1]\bigr].
\quad}
\tag{12}
$$

For two scalar tangent families the right side tends to zero. Thus every fixed physical current packet has vanishing modular-resolvent mismatch in the weighted sense (6). More generally, excess density $\delta g^2$ bounds this packet defect by $B_f\delta/c_E$, uniformly in circumference.

This is a model-specific necessary condition on any two candidate scalar current ground restrictions. It follows from the actual inverse-square electric kernel and square-root energy convexity. It is stronger than saying only that the extensive convexity defect divided by $L$ tends to zero.

For an arbitrary input tangent state the scalar reduction retains the nonvanishing question but can change a detailed current restriction. Therefore (12) is asserted for the scalar positive class to which it applies, not automatically for every full Clifford-correlated minimizing phase.

## Why finite-circle strictness does not prove bulk uniqueness

At fixed circumference, faithful equality in (6) for a generating current family identifies its modular flows. Irreducibility of the full affine current module then makes the two densities proportional pointwise; the radial equality condition makes the ratio constant in holonomy. Normalization gives equality. This recovers a strictness mechanism consistent with the accepted unique faithful finite-circle current ground.

Equation (12) has a weaker thermodynamic conclusion. Its norm is weighted by the densities, which occupy unbounded affine grades as $gL$ grows. It does not prevent weight from escaping regions where a common inverse density or a common support comparison is available. Local normality of the physical limit gives no volume-uniform lower bound on those global chiral densities.

The exact obstruction can be stated without an artificial finite-rank Hamiltonian. If two disjoint infinite-volume current ground representations existed, their direct sum would be an actual representation of the same current observable algebra and dynamics. Its two central phase projections would commute with every represented current and with the energy generator. A square-root mixture supported in those two blocks would have

$$
\delta_J=0
\quad\text{for every represented local current }J,
\tag{13}
$$

while the two component states could have different current expectations. The block identity follows directly from $[J,P_i]=0$: the squared commutator norm of $\sqrt{p_0}\,X_0\oplus\sqrt{p_1}\,X_1$ is the weighted sum of the two norms.

This is not an assertion that such ground representations exist in this model. It identifies the case a uniqueness argument must exclude. Faithful finite-circle irreducibility does not exclude it after taking the thermodynamic limit, because the two limiting supports need not share a faithful global representation. Local energy nonextractability is also compatible with it: each ground component is locally passive and their convex mixture remains a ground functional.

The model's controlled local refresh supplies finite energy cost, not a zero-cost strictly mixing current semigroup on these possible phase supports. Its positive packet witness at positive excess density therefore does not remove the obstruction in (13).

## Relation to screening and the outstanding dynamic question

[Current-primary-screening.md](current-primary-screening.md) proves that every phase within a physical fusion orbit has the same quasilocal current/gauge restriction. Equation (12) applies across scalar tangent families and is therefore a possible tool for comparing *different* such restrictions. Its vanishing weighted defect has now been established; turning it into equality of restrictions requires a dynamical control of the thermodynamic support or modular tail.

Even a uniqueness theorem for the quasilocal current restriction would need an additional argument before becoming a primary-affinity bound. The latter compares the global chiral density with a primary-transformed density and retains conditional exterior information. Neither (12) nor quasilocal equality identifies that square-root purification automatically.

The present result is the uniform physical-packet estimate (12), together with its exact modular content and finite-circle equality condition. It leaves the actual number of ergodic bulk current restrictions and their primary charge absorption unresolved.
