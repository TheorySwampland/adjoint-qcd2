# Covariant heat kernels and field-dependent sources

Date: 2026-10-29. Status: an exact fixed-background domination bound for a unitary connection Laplacian, with finite-volume boundary conditions, and an exact finite-dimensional Schwinger–Dyson formula for a field-dependent inverse. The two statements distinguish a massive auxiliary Green kernel from the original field-strength correlation. They do not prove a mass gap or a nonzero condensate in the gauge theory.

## Exact lattice-path bound

Let a finite graph carry symmetric nonnegative edge rates $c_{xy}=c_{yx}$ and unitary transports $U_{xy}=U_{yx}^{\dagger}$ on a fixed finite-dimensional fiber. Define

$$
(-\Delta_U\phi)_x=\sum_yc_{xy}(\phi_x-U_{xy}\phi_y)+\kappa_x\phi_x,
\qquad \kappa_x\geq0.
\tag{1}
$$

The killing rate $\kappa$ includes the missing boundary edges in a Dirichlet discretization. Taking $U_{xy}=I$ defines the scalar comparison Laplacian $-\Delta_0$. Zero killing gives the usual graph Neumann or periodic problem, depending on the graph.

Expand $e^{t\Delta_U}$ in jump times, or apply its Duhamel series relative to the diagonal holding-rate operator. Every path $x=x_0,x_1,\ldots,x_n=y$ has the same nonnegative scalar weight as the corresponding killed continuous-time random walk, multiplied by

$$
U_{x_0x_1}\cdots U_{x_{n-1}x_n}.
$$

That product has operator norm one. Summing path weights therefore gives the exact bound

$$
\boxed{\quad
\|e^{t\Delta_U}(x,y)\|_{\mathrm{op}}
\leq e^{t\Delta_0}(x,y).
\quad}
\tag{2}
$$

No bound on curvature, link variation, holonomy, or graph volume is used. Twisted periodic identifications are just unitary edge transports, so their comparison kernel is the untwisted scalar kernel on the same periodic graph.

For $\mu>0$, Laplace integration yields

$$
\boxed{\quad
\|(-\Delta_U+\mu^2)^{-1}(x,y)\|_{\mathrm{op}}
\leq(-\Delta_0+\mu^2)^{-1}(x,y).
\quad}
\tag{3}
$$

This is an exact finite regulator statement for arbitrary unitary links, before any gauge average or continuum limit.

## Continuum comparison and boundary

For a smooth anti-Hermitian connection $A$ on an adjoint bundle, set $D_\nu=\partial_\nu+A_\nu$ in the corresponding unitary representation and

$$
K_A=-D_A^2+\mu^2.
$$

One can obtain the continuum version directly. If $u$ solves $\partial_tu=D_A^2u$, metric compatibility gives, with $r_\varepsilon=(|u|^2+\varepsilon^2)^{1/2}$,

$$
(\partial_t-\Delta)r_\varepsilon
=-\frac{\sum_\nu|D_\nu u|^2}{r_\varepsilon}
+\frac{\sum_\nu(\operatorname{Re}\langle u,D_\nu u\rangle)^2}{r_\varepsilon^3}
\leq0.
\tag{4}
$$

Letting $\varepsilon\downarrow0$ and applying the scalar heat comparison principle proves $|e^{tD_A^2}f|\leq e^{t\Delta}|f|$. Approximating a point source in a fixed fiber direction gives the kernel version of (2). The same result is the limit of the unitary path expansion above; its stochastic parallel transporter has norm one along every path.

The comparison always uses the **same scalar boundary problem**:

* Dirichlet data give the killed scalar heat kernel, which is also bounded by the whole-plane kernel.
* Covariant Neumann data give the scalar Neumann kernel. Reflection at a boundary can increase that scalar kernel, so the whole-plane bound is not substituted for it without a geometric estimate.
* A torus or unitary-twisted bundle is compared with the untwisted scalar torus kernel, including all winding images.

On $\mathbb R^2$, for $x\ne y$,

$$
\boxed{\quad
\|G_A(x,y)\|_{\mathrm{op}}
\leq G_\mu(x-y)
=\int_0^\infty\frac{e^{-\mu^2t-|x-y|^2/(4t)}}{4\pi t}\,dt
=\frac1{2\pi}K_0(\mu|x-y|).
\quad}
\tag{5}
$$

The coincident two-dimensional kernel diverges logarithmically; (5) is an off-diagonal or smeared statement. At finite volume one uses the scalar Green function just specified, not an infinite-volume approximation outside its regime.

Curvature is not missing from (4): a connection Laplacian contains no additional curvature endomorphism. If a nonnegative Hermitian potential is added, the inequality survives because it contributes a nonpositive term to (4). A Pauli or other curvature potential with no lower sign is a different operator. No bound with the unchanged mass $\mu$ follows merely from unitarity of its connection.

For a positive probability measure on lattice gauge links, (3) can be averaged directly. For a rough continuum gauge field, defining the limiting covariant operator or probe remains part of the limiting construction, but the finite-regulator bound itself does not require pointwise smoothness of the sampled links.

## What the bound actually controls

For a prescribed background-dependent source $J_A$, the pathwise equation $u_A=G_AJ_A$ gives

$$
|\langle u_A(x)\rangle|
\leq\int G_\mu(x-z)\,\langle|J_A(z)|\rangle\,dz.
\tag{6}
$$

Independence of $G_A$ and $J_A$ is unnecessary, but the source must still be controlled. In a two-point application the source includes the insertion at the other endpoint. To deduce decay in $|x-y|$, its averaged absolute value must be localized near $y$ or have its own decay estimate.

The averaged kernel $\langle G_A(x,y)\rangle$ is the Green function of a quenched auxiliary adjoint scalar in the original gauge ensemble. If that scalar were integrated into the measure, its determinant would change the ensemble. Neither version is automatically the correlation of the original field strength $F[A]$. Replacing a straight Wilson line by the heat kernel also replaces it by an ensemble of transported paths; it does not turn the resulting insertion into a source-free neutral observable.

A finite periodic example illustrates the source issue without any ultraviolet difficulty. Take $U=I$, a mean-zero random scalar $Z$ of variance one, and the spatially constant field $e_x=Z$. Then

$$
J_x=(K_0e)_x=\mu^2Z,
\qquad e=G_0J,
\qquad \langle e_xe_y\rangle=1.
\tag{7}
$$

The resolvent obeys the massive bound, but the source correlation is spatially constant, and $\mu^2\sum_zG_0(x,z)=1$. Thus a bound on the inverse alone implies no two-point decay. This example is a logical source test, not a gauge-theory counterexample.

## Exact integration by parts with a variable inverse

Consider first a smooth finite-dimensional measure $Z^{-1}e^{-S(z)}dz$ with vanishing boundary terms, a positive symmetric matrix $K(z)$, and $G(z)=K(z)^{-1}$. Suppose $K(z)e(z)=\nabla S(z)$. Integration by parts gives, for a test observable $O$,

$$
\boxed{\quad
\langle e_iO\rangle
=\left\langle G_{ij}\partial_jO\right\rangle
+\left\langle(\partial_jG_{ij})O\right\rangle,
\qquad
\partial_jG=-G(\partial_jK)G.
\quad}
\tag{8}
$$

The first term is the usual differentiated insertion. The second is present because the inverse was itself used as a field-dependent test function. It is not removed by the equation defining $G$ or by the bound $G\leq\mu^{-2}I$.

The same bookkeeping works on compact gauge-link variables with Haar derivatives. Let $X_a$ be the divergence-free invariant derivatives and let $B_i^{\,a}(z)$ be coefficient functions. If the actual regulated Ward source has the form

$$
(Ke)_i=B_i^{\,a}X_aS-X_aB_i^{\,a}+R_i,
$$

then Haar integration by parts with $F_i=G_{xi}O$ yields

$$
\boxed{\begin{split}
\langle e_xO\rangle={}&
\left\langle B_i^{\,a}G_{xi}X_aO\right\rangle
-\left\langle B_i^{\,a}[G(X_aK)G]_{xi}O\right\rangle\\
&+\left\langle(GR)_xO\right\rangle.
\end{split}}
\tag{9}
$$

All repeated finite-regulator indices are summed. The term $R$ records any remaining contact, anomaly, ordering, or matter source from the actual Ward identity; (9) does not set it to zero. The formula remains valid with an explicitly retained smooth density instead of $\log$ of that density, so possible zeros of a fermion weight need not be divided out in applying integration by parts.

In a covariant-curl gauge Ward identity, $B$ is a local covariant difference operator. Equation (9) still contains the variation of the inverse through $X_aK$. Its two Green factors need not connect the external insertion $O$ to the observation point: $O$ can remain undifferentiated and correlated with the gauge-dependent inverse. Consequently fixed-background domination supplies no separation estimate for this term on its own.

## The inverse-derivative term has no useful universal sign

Take one real variable and

$$
K(x)=\mu^2+c e^{-x^2},\qquad
S(x)=\frac{\mu^2x^2}{2}+\frac c2(1-e^{-x^2}),\qquad c>0.
$$

Then $S'(x)=K(x)x$, $K(x)\geq\mu^2$, and $G(x)=1/K(x)$. With $O=x$, (8) becomes

$$
\boxed{\quad
\langle x^2\rangle
=\langle G\rangle
+\left\langle\frac{2c x^2e^{-x^2}}{K(x)^2}\right\rangle
>\langle G\rangle.
\quad}
\tag{10}
$$

Every integration is finite and the correction is strictly positive. This disproves the step that would replace the correlation by the averaged inverse or assume its derivative correction is nonpositive. It does not assert that this particular one-variable variance exceeds $\mu^{-2}$, nor that the example models the gauge theory.

## A curl-Jacobian simplification

There is a more informative expression when the operator being inverted is built from the differential of the field map. In finite Cartesian coordinates let

$$
C_{ie}=\partial_e e_i,\qquad
K=CC^{\mathsf T}+\mu^2I,\qquad
G=K^{-1},\qquad M=C^{\mathsf T}GC.
$$

Define the inverse-variation feedback

$$
V_l=\sum_{i,e}C_{ie}\partial_eG_{li}.
$$

Using $\partial G=-G(\partial K)G$ and the symmetry of the Hessian of $e$ gives the exact identity

$$
\boxed{\quad
V=-G\left[\operatorname{Hess}(e):M
+\frac12C\nabla\log\det K\right],
\quad}
\tag{11}
$$

where $[\operatorname{Hess}(e):M]_i=\sum_{a,b}(\partial_a\partial_be_i)M_{ab}$. To verify the determinant term, use

$$
\frac12\partial_b\log\det K
=\sum_{i,e}(GC)_{ie}\partial_b C_{ie}.
$$

The second term of (11) is therefore the curl/Jacobian applied to the induced current of a real auxiliary Gaussian field, whose effective action is $\tfrac12\log\det K$. The first term is a separate field-map Hessian contraction. If $\sum_e\partial_e^2 e_i=0$, as for a field strength affine in each of two independent gauge-potential components, Woodbury's identity rewrites it as

$$
\operatorname{Hess}(e):M
=-\mu^2\operatorname{Hess}(e):
(C^{\mathsf T}C+\mu^2I)^{-1}.
\tag{12}
$$

This does not make the Hessian positive. In a covariant field calculation, the contractions in (11)–(12) become regulated coincident kernels. Their locality, cancellations and finite part must be evaluated with that regulator; the inverse kernel bound does not assign them a sign.

There is also a useful bound which **does** follow from positivity. For a bounded smooth change $B=\delta D$ of a unitary connection,

$$
\delta K=B^\dagger D+D^\dagger B,\qquad
\|DG\|\leq\frac1{2\mu},\qquad \|G\|\leq\mu^{-2},
$$

so

$$
\boxed{\quad \|\delta G\|\leq\mu^{-3}\|B\|.\quad}
\tag{13}
$$

The same estimate holds with $C$ in place of $D^\dagger$. Thus smoothed directional derivatives of the inverse are controlled uniformly in the background. The feedback in (11) is different: it contracts over all gauge directions at coincidence. An operator-norm bound for each bounded direction cannot be summed over a continuum delta-function basis without an additional trace or coincidence estimate.

For a sign diagnostic, take SU(2) color vectors $a,b$ and the zero-dimensional field map $e=a\times b$. Its curl Jacobian is $C=(-\operatorname{ad}_b,\operatorname{ad}_a)$, and

$$
K=(\mu^2+|a|^2+|b|^2)I-aa^{\mathsf T}-bb^{\mathsf T}.
$$

When $a=Ae_1$, $b=Be_2$, direct contraction gives

$$
V=-AB\left[\frac4{d^2}
+\frac1d\left(\frac1{\mu^2+A^2}+\frac1{\mu^2+B^2}\right)\right]e_3,
\qquad d=\mu^2+A^2+B^2.
$$

The feedback is nonzero and antiparallel to $e$ in this special example; it does not itself refute a favorable sign for a more specific theory. Conversely, the finite Cartesian map $e=u a+a\times b$, with $u>0$, has at $a=Ae_1,b=0$

$$
V=\frac{2uA}{(\mu^2+u^2)(\mu^2+u^2+A^2)}e_1,
\qquad V\cdot e>0.
\tag{14}
$$

Both operators have the form $CC^{\mathsf T}+\mu^2I\geq\mu^2I$. These are finite field-map tests, not asserted backgrounds of the full two-dimensional gauge theory. Together they show that positivity and the curl-Jacobian factorization alone do not fix the sign of the feedback. A sign or relative bound in the actual theory must use additional properties of its covariant geometry and gauge ensemble.

## Consequence for the anomaly route

The covariant heat kernel removes the need to select one straight transport path, but it does not eliminate the source obligation. To use a covariant anomaly equation for a field-strength correlation, one must first derive its regulated Ward identity, insert the inverse as in (9), and retain both the differentiated endpoint and inverse-derivative terms. A source bound of the type required in (6), or a cancellation specific to that full identity, would then make the fixed-background exponential bound useful. No such cancellation is supplied by connection unitarity or by the operator equation alone.
