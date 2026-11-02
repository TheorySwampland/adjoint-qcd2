# A coupled axial atlas on the torus

Status: a probability-level construction of one smooth approximating torus bundle connection with compatible local axial rough-additive-function limits. An explicit endpoint repair retains the exact boundary holonomy and the initially selected torus holonomies; no inverse commutator differential is needed. The seam's critical quadratic enhancement is supplied separately by the coupled Brownian commutator construction. The resulting atlas is suitable as geometric input to the [rough gauge sewing construction](rough-gauge-sewing.md). Identification of its renormalized fermion integrals with the specified canonical regulator and a global uniform-integrability estimate remain separate. The derivation awaits independent review.

## One joint probability space

Work first with ordinary \(G=\mathrm{SU}(N)\), \(N\geq2\), on a fundamental rectangle of a fixed torus. Let \(\nu_T\) be the complete axial white-curvature law on that rectangle, with total heat-kernel time \(T>0\). Its based boundary holonomy \(C\) has density \(K_T(C)\,dC\). Use the convention

$$
\mu(U,V)=V^{-1}U^{-1}VU.
\tag{1}
$$

This is a commutator with an immaterial inversion/relabeling relative to the usual convention. The standard pure Yang–Mills gluing formula gives the torus holonomy density

$$
Z_T^{-1}K_T(\mu(U,V))\,dU\,dV.
\tag{2}
$$

The disk gluing and positive-area collar statements used here are the accepted ones in [local-pfaffian-moment.md](../../adjoint-qcd2-sine-law-2/work/local-pfaffian-moment.md); this construction does not infer a coupled atlas from their marginal comparison alone.

There is a convenient exact realization of (2). The pushforward of Haar probability on \(G^2\) by \(\mu\) has a nonnegative central \(L^2\) density

$$
f(C)=\sum_{\lambda\in\widehat G}\frac{\chi_\lambda(C)}{d_\lambda},
\qquad
\|f\|_2^2=\sum_\lambda d_\lambda^{-2}<\infty.
\tag{3}
$$

The character coefficient follows by two applications of matrix-element orthogonality. To see convergence at every rank without an enumeration, the Weyl dimension formula gives \(d_\lambda\geq\prod_{i=1}^{N-1}(\lambda_i+1)\). Thus the last sum is at most \(\zeta(2)^{N-1}\). Equation (3) describes the actual pushforward density by its Fourier coefficients, so it is nonnegative even though individual character terms need not be.

Weight the axial white-curvature law by

$$
\frac{f(C)}{Z_T},
\qquad
Z_T=\int_G K_T(C)f(C)\,dC,
\tag{4}
$$

and, conditionally on \(C\), draw \((U,V)\) from a regular conditional Haar law given \(\mu(U,V)=C\). This gives (2) exactly. In particular, \(C\), \(U\), \(V\), all local fields, and all ensuing gauge transformations live on one probability space.

The weight in (4) preserves all polynomial moments already available for Gaussian rough-field functionals. Indeed,

$$
\mathbb E_{\nu_T}f(C)^2
\leq\|K_T\|_\infty\|f\|_2^2<\infty,
\tag{5}
$$

so Cauchy–Schwarz transfers each finite moment after increasing its order. No pointwise bound on \(f\) is needed. A selected center lift changes the fixed boundary relation and the argument of \(f\); it must be retained in that relation. Nothing below freely relabels the physical electric sector.

## Exact boundary correction at finite smoothing

Let \(\xi_\varepsilon\) be the smooth curvature approximants on the same white-noise space, and let \(A_\varepsilon\) be their complete axial connections. Denote their boundary holonomy by \(C_\varepsilon\). The accepted rough-path Wong–Zakai construction gives \(C_\varepsilon\to C\), jointly with the axial rough additive functions.

The holonomies \(U,V\) can be held fixed. Let \(H_\varepsilon\) be the top-edge parallel transport, with \(H_\varepsilon(0)=1\), \(H_\varepsilon(1)=C_\varepsilon\), and \(H'_\varepsilon=H_\varepsilon a_{{\rm top},\varepsilon}\). Choose a measurable bounded minimal Lie-algebra logarithm

$$
d_\varepsilon=\log(C_\varepsilon^{-1}C),
\qquad e^{d_\varepsilon}=C_\varepsilon^{-1}C.
\tag{6}
$$

For a bi-invariant metric on the compact group this can be chosen with \(|d_\varepsilon|\) bounded by a constant times \(d_G(C_\varepsilon,C)\). The local logarithm is the usual smooth one near the identity; its arbitrary measurable continuation at the cut locus causes no loss of this norm bound. Hence \(d_\varepsilon\to0\) with every finite-moment Wong–Zakai rate supplied for the endpoint.

Choose a fixed smooth scalar \(\rho(x)\), zero near zero and one near one, and set

$$
\widetilde H_\varepsilon(x)
=H_\varepsilon(x)e^{\rho(x)d_\varepsilon},
\qquad
\widetilde H_\varepsilon(1)=C.
\tag{7}
$$

The corrected top connection is exactly

$$
\widetilde a_{{\rm top},\varepsilon}
=\operatorname{Ad}_{e^{-\rho d_\varepsilon}}
a_{{\rm top},\varepsilon}+\rho'd_\varepsilon.
\tag{7a}
$$

Take \(\chi(y)\) zero near the bottom and one near the top, and add \(\chi(y)(\widetilde a_{{\rm top},\varepsilon}-a_{{\rm top},\varepsilon})\,dx\) to the axial connection. It retains \(A_2=0\), the zero bottom connection, and has exact boundary holonomy \(C=\mu(U,V)\) at every cutoff. The correction tends to zero in the axial rough-additive topology, by the coupled edge-driver estimates and the smooth \(x,y\) coefficients in (7a).

There is also a useful stronger bound on its curvature correction. The top coefficient is one-dimensional white noise in \(x\); therefore, for every \(\kappa>0\),

$$
\|\delta F_\varepsilon\|_{C^{-1/2-\kappa}}
\leq C|d_\varepsilon|
\bigl(1+\|a_{{\rm top},\varepsilon}\|_{C^{-1/2-\kappa}}\bigr).
\tag{7b}
$$

The order \(-1\) transverse reconstruction sends this to a vanishing \(C^{1/2-\kappa}\) remainder, after a slight exponent loss for the cutoff rate. Thus the endpoint repair does not add a critical quadratic counterterm. A smooth finite-dimensional factor \(e^{\rho d_\varepsilon}\) in the edge rotation is included by the uniform parameter version of [brownian-rotation-commutator.md](brownian-rotation-commutator.md).

The finite family is an approximation on the continuum probability space (4). It is not asserted to have a law obtained by replacing \(f(C)\) with \(f(C_\varepsilon)\). Since \(f\) is only known in \(L^2\), that replacement needs its own argument; almost-sure holonomy convergence does not justify it. Below \(a_\varepsilon,H_\varepsilon\) denote the endpoint-repaired quantities, so their endpoint is \(C\).

## The actual seam connection

For simplicity use unit coordinate lengths. Write

$$
A_\varepsilon=a_\varepsilon(x,y)\,dx,
\qquad a_\varepsilon(x,0)=0.
$$

The repaired edge transport satisfies \(dH_\varepsilon=H_\varepsilon a_\varepsilon(x,1)\,dx\), \(H_\varepsilon(0)=1\), and \(H_\varepsilon(1)=C\). The horizontal seam transition is

$$
v_\varepsilon(x)=V H_\varepsilon(x).
\tag{8}
$$

It sends the top tangential connection to the bottom one under the convention \(A^g=gAg^{-1}-dg\,g^{-1}\). The vertical seam transition is the originally selected constant \(U\). The corner relation is

$$
v_\varepsilon(0)U
=U v_\varepsilon(1),
\tag{9}
$$

which is exactly (7) in the convention (1).

Across the horizontal seam the same connection, expressed in the bottom frame, is

$$
\widetilde a_\varepsilon(x,y)
=\operatorname{Ad}_{v_\varepsilon(x)}
\bigl(a_\varepsilon(x,1+y)-a_\varepsilon(x,1)\bigr),
\qquad y<0.
\tag{10}
$$

For \(y>0\) it is \(a_\varepsilon(x,y)\). Thus the tangential value at the seam is zero on both sides and the connection remains in axial gauge. Across the vertical seam, its axial coefficient is continued by the constant adjoint action of \(U\). At a corner, (9) makes the two descriptions agree as bundle data. These are overlapping descriptions of one connection, not independent local samples.

At a fixed \(\varepsilon\), the resulting coefficient can have a normal-component jump across a seam before a final smoothing. Such a jump is a bounded zeroth-order Dirac coefficient. The matching tangential connection and the exact transition exclude a delta-function curvature at that interface. It is therefore legitimate to treat the intermediate object as a piecewise smooth bundle connection. Smooth global connections can be obtained by an arbitrarily fine secondary smoothing in a fixed smooth bundle realization, as described below; no seam jump is silently called smooth.

## Rough-additive-function convergence across a seam

The horizontal seam has a useful stochastic description. Let

$$
W(x)=\int_0^x\int_0^1\xi(ds,dy)
\tag{11}
$$

be the Brownian driver of the top-edge holonomy. On a thin seam strip, the upper curvature is \(\xi(x,y)\), while the lower curvature is its orthogonal color rotation by \(v(x)\), taken from \(y\) near one. For a fixed initial \(V\), the nonconstant part of \(v\) is adapted to the horizontal filtration of \(\xi\).

The Stratonovich-to-Itô correction in this rotated strip curvature vanishes. In an orthonormal Lie-algebra basis, it is proportional to

$$
\sum_a[T_a,T_a]=0.
\tag{12}
$$

The rotation is orthogonal, and the upper and lower thin strips use disjoint vertical noise bands. The resulting cylindrical martingale has the deterministic white-noise covariance on the seam chart. Lévy's characterization therefore gives the local white-curvature law for fixed initial holonomies before the torus reweighting. This observation is also useful for bounds, but the approximation argument uses the coupled drivers rather than a replacement of the noises in law.

For a nonvertical line \(\ell\) in that chart, its integrated axial coefficient is an iterated stochastic integral driven jointly by \(W\) and the white-noise integral over the strip below \(\ell\). Both are linear Gaussian martingales with deterministic covariance. Their mixed second levels are the canonical Stratonovich integrals. These mixed levels are essential: the edge gauge is controlled by this **joint** driver and need not be controlled by the lower-strip connection alone.

The following direct extension of the Gaussian rough-additive estimates supplies the needed convergence. The first-level difference for two lines with the same horizontal projection is the white-noise integral over their symmetric-difference strip. Its variance is the area of that strip. Mixed second levels with \(W\) are second-chaos kernels supported on the corresponding ordered horizontal pairs; the isometry bounds their differences by the same strip-area factors used in the unrotated construction. The canonical mollifier differences of these kernels have a positive power rate in every finite \(L^p\). The rough-additive Kolmogorov argument then applies to this finite-component joint lift, with a slightly reduced exponent \(\alpha<1/2\).

The map sending the joint lift to \(v\), the rotated line integral, and its second level is a finite-dimensional rough differential equation with smooth coefficients. On bounded joint rough-norm sets it is locally Lipschitz. The line-length and strip-area weights are retained: over a short line the edge driver is restricted to the same horizontal interval, and for equal horizontal projections its initial gauge value and edge driver are identical. Thus the rough differential equation estimate preserves precisely the weighted continuity needed for the axial rough-additive norm. This proves convergence of the smooth seam constructions (8)–(10) in that norm on bounded strata, and hence in probability. It is the same Wong–Zakai mechanism used for holonomy in [Chevyrev–Klose–Mohamed, Sections 2.2 and 2.5](https://arxiv.org/html/2607.22236v1#S2), with the mixed Gaussian driver explicitly retained.

The dependence on the initial \(U,V\) is continuous and uniformly smooth on the compact group. The almost-sure continuity statements may consequently be chosen simultaneously for these initial values. Their later dependence on the endpoint in (4)–(7) does not require treating them as adapted constants. The change of measure (4) preserves the probability-one convergence event. Vertical seams require only a constant color rotation; corner charts are finite concatenations of these same constructions with the exact relation (9).

## A smooth global approximation and its atlas

Fix a finite interior cover of the torus, including seam and corner charts. At each positive \(\varepsilon\), the preceding bundle data are piecewise smooth with compatible tangential traces and a fixed bundle class. Choose a smooth reference realization of that class and smooth the connection there on a secondary scale \(\eta\). For fixed \(\varepsilon\), this tends back to the piecewise connection in each local axial rough-additive norm after local reaxialization.

One can see the relevant approximation directly at a normal jump: the difference of a line integral and its smoothing is supported in a strip of width \(\eta\), and the normal differential in the connection contributes at most that strip width. The first-level error is bounded by a fixed-\(\varepsilon\) coefficient bound times \(\min(|\ell|,\eta)\); the corresponding iterated-integral errors follow by the smooth finite-variation Chen formula. Tangential traces already match, so no uncontrolled tangential line integral remains. The finite cover gives a common secondary scale. Equivalently, one may use smooth bundle mollification and its local gauge-covariant version in these finitely many charts.

Choose a measurable diagonal \(\eta=\eta(\varepsilon)\) so small that all local rough-additive errors are at most \(\varepsilon^2\). The secondary approximation can retain the finite-cutoff fermion amplitude as well: at fixed \(\varepsilon\), the piecewise connection is bounded, and smoothing converges in \(L^q\), \(q\geq3\), in a fixed smooth bundle frame. Its symmetrized Dirac perturbation converges in \(\mathcal S_3\), and its finite quadratic response converges by \(L^2\) continuity. The ordinary unnormalized determinant amplitude is consequently continuous, including at zeros. Impose in addition that its smoothing error is at most \(e^{-c_\varepsilon}\varepsilon^2\), where \(c_\varepsilon\) is the retained quadratic scalar. Then the renormalized amplitude error is at most \(\varepsilon^2\). One may likewise impose the finitely many local quadratic errors needed for sewing. Such a diagonal selection uses fixed-cutoff continuity and asserts no moment bound for the smoothing scale. The resulting connection is genuinely smooth on the torus, retains its actual bundle transition, and has the same limiting atlas and enhanced amplitude as the piecewise construction.

Apply the deterministic local Coulomb map to these coupled axial charts. Its continuity on bounded rough-additive-function sets gives

$$
B_{i,\varepsilon}\longrightarrow B_i
\quad\text{in }C^{-\kappa},
\qquad
h_{ij,\varepsilon}\longrightarrow h_{ij}
\quad\text{uniformly},
\tag{13}
$$

with every transition coming from the same global smooth connection. Their smooth compatibility equation

$$
dh_{ij,\varepsilon}
=h_{ij,\varepsilon}B_{j,\varepsilon}
-B_{i,\varepsilon}h_{ij,\varepsilon}
\tag{14}
$$

then gives \(C^{1-\kappa}\) transition control in slightly weaker exponents, by the regular-gauge bootstrap in the sewing construction. Thus the finite atlas and its exact cocycle are the geometric output; they are not extra independent assumptions at this probability level.

## Limit of what has been obtained

This construction supplies a coupled finite interior atlas for a pure Yang–Mills torus class and a sequence of smooth global connections approximating it. Its local overlap and boundary data are exact before the limit. It does not yet provide all inputs for a canonical fermion-network theorem.

* The approximating sequence uses the continuum weight \(f(C)\), the explicit endpoint repair, and a possibly random secondary smoothing. It is not the prescribed finite lattice or colored canonical measure. Replacing its law by one using \(f(C_\varepsilon)\), or comparing its integral to that measure, remains a separate problem.
* Rough-additive convergence alone does not control the critical quadratic fermion product. That additional step is supplied in [seam-quadratic-enhancement.md](seam-quadratic-enhancement.md), using the same coupled driver and independent Gaussian pieces before smoothing.
* Endpoint repair avoids the inverse commutator Jacobian entirely. The present geometric theorem is a probability-level statement; the separate [polynomial cutoff-stratum argument](rough-gauge-sewing.md#polynomial-cutoff-stratum) controls the local Coulomb constants and removes those strata under a weak-area margin, giving the corresponding global amplitude \(L^p\) bound. No unrestricted-coupling uniform-integrability theorem is inferred here.
* Center lifts and spin signs stay in the exact edge cocycle. The construction does not identify a temporal source corner or its rotated partner, and does not determine a Pfaffian orientation.

The proved contribution is the joint geometric approximation and finite-atlas input, with exact endpoint repair and the finite-cutoff law distinction retained. Together with the separate seam enhancement it supplies a probability-level ordinary amplitude on this approximation. It does not close the canonical-transfer comparison by naming the limiting gauge class.
