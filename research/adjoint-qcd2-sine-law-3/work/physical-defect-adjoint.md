# The physical defect adjoint identity

Status: the local conditional-expectation-valued adjoint relation now extends to the actual gauge-invariant tangent test algebra, including its calibrated electric flux. Consequently the physical conjugate fusion kernels satisfy detailed balance on every finite Haar phase orbit. The argument uses the source connection and output reclosure already constructed in this unit. It neither identifies the physical algebra with an independent matter/flux tensor product nor assumes that a matter winding normalizer is gauge invariant. The derivation and the inherited physical construction await independent review.

## Imported local identity and the physical interface

The read-only cache's [joint-selection.md](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/joint-selection.md), equations (22)–(28), supplies the local adjoint relation and its phase-compression argument. Those results are accepted here without repeating their proof.

For the all-rank local cups in the present unit, let

$$
\mathscr E=\sum_\mu w_\mu\Phi_\mu,\qquad
w_\mu=\frac{d_\mu^2}{\operatorname{Dim}},\qquad
\operatorname{Dim}=\sum_\mu d_\mu^2.
\tag{1}
$$

On a proper local matter interval the Haar map is the current conditional expectation, with the unchanged right algebra retained, and

$$
\mathscr E(x\Phi_\lambda(y))
=\mathscr E(\Phi_{\bar\lambda}(x)y).
\tag{2}
$$

The all-rank local form and the elementary twisted-Haar calculation are recorded in [twisted-adjoint.md](twisted-adjoint.md). The additional issue here is physical: the arguments $x,y$ needed by phase selection contain Wilson dressing, current/electric transport, compact spacetime filtering, and the actual central flux $Z$.

The source map is parallel for the *inherited* gauge connection, intertwines the current generators, and uses the same calibrated winding implementer as the input. The output construction identifies its charge with the ordinary target electric sector at bounded reclosure cost. These are the inputs from [source-bundle.md](source-bundle.md), [interval-gauge.md](interval-gauge.md), and [endpoint-descent.md](endpoint-descent.md). A generic local UCP operation without these properties would not suffice.

## Proper-interval gauge kernels

Fix a proper physical interval containing the supports under discussion, with a margin for the chosen compact time filters. Place the source puncture and reclosure collars outside this interval. Work first on a regular gauge chart, retaining the actual gauge bundle transition functions.

In a common local current frame, a bounded gauge kernel with local matter coefficients has the form

$$
(K\Psi)(h)=\int K(h,h')\,a(h,h')\,\Psi(h')\,d\mu(h'),
\tag{3}
$$

initially with smooth compact chart support and finite kernel rank. The local coefficient $a(h,h')$ belongs to the proper-interval CAR/current algebra. The parallel transports entering a physical kernel are current implementation factors between its two local frames.

The parallel cup relation

$$
P_{\mathrm s}(h,h')V(h')
=V(h)P_{\mathrm i}(h,h')
\tag{4}
$$

holds with the same electric connection, including its current part. Both orientations of (4) hold. Therefore such current transport factors are in the fixed multiplicative domain of the cup and Haar maps. In this frame the extension of a local map acts on the coefficient in (3); the gauge kernel and its fixed current transport remain in their original order.

The two-sided identity (2) extends under actual kernel multiplication. For finite sums, the product has coefficient

$$
\int K_1(h,u)K_2(u,h')\,
a(h,u)\,\Phi_\lambda(b(u,h'))\,d\mu(u).
\tag{5}
$$

Apply (2) to the two local coefficients inside the integral. Fixed current factors may be moved only through the maps by bimodularity, not commuted past $a$ or $b$. This gives exactly the coefficient of $\mathscr E(\Phi_{\bar\lambda}(K_1a)\,K_2b)$.

Equivalently, in a trivial chart this is the normal extension $\mathrm{id}_{\mathrm{gauge}}\otimes\Phi_\lambda$ on operator-valued kernels, together with its current-valued transition functions. This is a *local chart calculation*. It is not an assertion that the entire physical gauge algebra splits in this way, or that the charged map fixes every global gauge operator.

Finite kernel rank, bounded spectral regularizations and chart support can be removed in the local normal representations already used by source extraction. The identity is an equality of bounded local operators and hence survives these normal limits. Weyl and periodic coroot changes of chart are fixed current gauge transports, so the calculation agrees on overlapping regular charts. The inherited interior exhaustion handles the chart boundary. No untracked Berry phase or new electric domain is introduced.

## Compact gauge transport, Gauss law and time filtering

The same extension covers genuine compact endpoint or local gauge transports, rather than only multiplication kernels. Let $U_g$ implement an actual connected gauge transport and let $\alpha_g$ be its action on the local matter algebra. Gauge covariance gives

$$
\Phi_\lambda\alpha_g=\alpha_g\Phi_\lambda,\qquad
\mathscr E\alpha_g=\alpha_g\mathscr E,
\tag{6}
$$

while the current multiplicative domain fixes $U_g$. On actual finite words $aU_g$ use their existing multiplication relation $U_gb=\alpha_g(b)U_g$. Then

$$
\begin{split}
\mathscr E\bigl((aU_g)\Phi_\lambda(bU_h)\bigr)
&=\mathscr E\bigl(a\Phi_\lambda(\alpha_g(b))\bigr)U_{gh}\\
&=\mathscr E\bigl(\Phi_{\bar\lambda}(a)\alpha_g(b)\bigr)U_{gh}.
\end{split}
\tag{7}
$$

This proves the adjoint identity for the transport extension. The relations are those of the genuine output gauge groups constructed by Haar pullback; an arbitrary parallel-transport path assignment is not substituted for $U_g$. Compatible relations or quotients of this algebra preserve (7).

Connected gauge covariance also preserves the Gauss-invariant subalgebra. Thus the identity restricts to the actual physical Wilson–CAR operators. It may be proved before Gauss restriction with noninvariant intermediate coefficients; it is the final arguments and outputs that must be physical.

For the explicit tangent test algebra, use the bounded Wilson-dressed CAR seeds and compact spacetime filters of [tangent-local-core.md](../../adjoint-qcd2-sine-law-2/work/tangent-local-core.md). A smooth local Hamiltonian agreeing with the original Hamiltonian on an enlarged support is built from the current stress, the same electric connection and gauge-current coefficients. Its closed form and bounded spectral functions are affiliated with the fixed gauge/current subalgebra of the chart/transport construction. Consequently its time-evolution unitaries belong to the fixed multiplicative domain.

The local dynamical seed and its compact time smearing therefore remain in the same normally represented gauge/current–CAR algebra, where (2), (5) and (7) hold for arbitrary pairs of elements. The inherited finite physical propagation estimate replaces the auxiliary local evolution by the full evolution on the chosen test, with vanishing error as the supporting margin is increased. Spatial convolution, products and adjoints preserve the identity.

This step concerns the established separating test algebra and its bounded local approximants. It makes no reconstruction claim for every bounded electric operator of a separately postulated infinite-line field net.

## The nonliftable transition is retained

The remaining transition is a center-winding PSU(N) transformation. Choose its support in a proper interval inside the retained core. Let $W$ be its actual even local matter normalizer. With $a_\lambda=p(\lambda)\in\mathbb Z_N$ and $\chi_\lambda=\zeta^{a_\lambda}$, the source construction gives

$$
\Phi_\lambda(W)=\chi_\lambda W,\qquad W^*W=WW^*=I.
\tag{8}
$$

Thus $W$ lies in the multiplicative domain. It is not assumed gauge invariant. Formula (8) is used in the unreduced local chart algebra before Gauss restriction.

Define the twisted sums

$$
\mathscr E_r=\sum_\mu w_\mu\chi_\mu^r\Phi_\mu
=W^{-r}\mathscr E(W^r\,\cdot).
\tag{9}
$$

The local adjoint identity gives

$$
\mathscr E_r(x\Phi_\lambda(y))
=\chi_\lambda^{-r}\,
\mathscr E_r(\Phi_{\bar\lambda}(x)y).
\tag{10}
$$

No commutation of $W$ with $x$, $y$ or an electric coefficient is used. The factor is obtained by applying (2) to $W^rx,y$ and using $\Phi_{\bar\lambda}(W^rx)=\chi_\lambda^{-r}W^r\Phi_{\bar\lambda}(x)$.

The physical electric center is already calibrated as the action of that same nonliftable transformation on the connection and matter:

$$
Z=\mathsf T_z W .
\tag{11}
$$

This is the regulator-derived identity in interval-gauge.md. The two-anchor surgery preserves the actual local $W$ and its connection change in the retained core. Hence the physical maps obey, on the actual flux-extended test algebra,

$$
\widehat\Phi_\lambda(Z^p x)
=\chi_\lambda^p Z^p\Phi_\lambda(x),
\qquad Z^N=I.
\tag{12}
$$

Here $Z$ is central only after Gauss restriction. Equation (12) is a statement about the original electric-sector generator, not a freely added bookkeeping variable.

Every polynomial in the physical contractible test core and $Z$ is a finite sum of the actual monomials $Z^p x$. They need not be linearly independent. The maps in (12) already arise from normalized physical source/reclosure maps, so all relations among these monomials are preserved. No tensor-product decomposition is needed.

## Physical adjointness

Let $\widehat{\mathscr E}=\sum_\mu w_\mu\widehat\Phi_\mu$ be the physical Haar map. On $Z^p x$ and $Z^q y$, its two-sided adjoint relation follows from (10): the phase from $\widehat\Phi_\lambda(Z^q y)$ is $\chi_\lambda^q$, while the twisted Haar sum has index $r=p+q$. Their product is $\chi_\lambda^{q-r}=\chi_\lambda^{-p}$, exactly the phase from $\widehat\Phi_{\bar\lambda}(Z^p x)$.

Thus on the actual separating physical test core, and by bounded completion,

$$
\boxed{\qquad
\widehat{\mathscr E}
\bigl(X\widehat\Phi_\lambda(Y)\bigr)
=
\widehat{\mathscr E}
\bigl(\widehat\Phi_{\bar\lambda}(X)Y\bigr).
\qquad}
\tag{13}
$$

The gauge-interface proof is the combination of (4)–(7) and the calibrated nonliftable transition (11), not the formal phase cancellation alone. All its local tests can be placed far from the finite reclosure collars. The fixed-support identity is therefore preserved by the physical tangent maps, just as their mass and fusion identities are.

The full Haar map is UCP and idempotent by physical fusion. It is not necessary here to identify its global range as a separately reconstructed von Neumann conditional-expectation algebra.

## Detailed balance and scope

On a finite physical phase orbit let

$$
\Omega=\sum_{x\in\mathcal O}\nu(x)\omega_x
$$

be its Haar-invariant mixture. Invariance and (13) give the state adjoint relation for every pair of tests in its GNS representation. The cache's phase-selector compression argument now applies to the actual algebra containing $Z$, rather than to an auxiliary matter/flux tensor algebra. Uniformly bounded selector approximants converge in all orbit states because their positive Haar weights give domination by $\Omega$.

The resulting kernels satisfy

$$
\boxed{\qquad
\nu(x)K_\lambda(x,y)
=\nu(y)K_{\bar\lambda}(y,x).
\qquad}
\tag{14}
$$

This holds at every rank and for every integrable label whose physical cup was constructed. It concerns the phase-selector subspace; no claim that it exhausts all spatially invariant vectors is required.

Equation (14) is stronger than positive normalized fusion and stronger than merely adding a commuting mirrored cup. It makes conjugate kernels actual adjoints in $L^2(\mathcal O,\nu)$ and constrains the realized mass-character representation. It still does not fix that representation's multiplicities, the relevant Haar atom weights, the nonzero mass amplitude, or the minimizing branch in each flux sector. None of those dynamical conclusions is inferred from detailed balance alone.

## Completely positive bounds through the same interface

The interface also transfers an actual local CP inequality, not merely adjointness. Suppose the local Haar expectation has $\mathscr E-c\,\mathrm{id}$ completely positive. It remains current-bimodular. Gauge-kernel amplification, current-valued chart conjugation, and restriction to Gauss-invariant coefficients preserve that CP difference.

The finite matrix untwisting in [haar-index-bound.md](haar-index-bound.md) then realizes the flux-twisted operation on the auxiliary cover $\mathfrak A_{\mathrm{contr}}\otimes C^*(S)$. This cover maps surjectively to the actual algebra generated by contractible tests and central $Z$; independence of its monomials is unnecessary. The already constructed physical Haar map makes the cover map preserve the quotient kernel. Its CP difference from $c\,\mathrm{id}$ preserves that kernel too. Positive matrix lifts through a C*-quotient therefore prove

$$
\widehat{\mathscr E}-c\,\mathrm{id}\geq_{\mathrm{CP}}0
\tag{15}
$$

on the actual physical test algebra. The winding unitary may be used in the larger unreduced matrix algebra before restriction; it need not be physical by itself, and its $N$th power need not be the identity. The precise local CP constant is an additional source input, supplied in haar-index-bound.md by the identity CP summand of the canonical local expectation. A Pimsner–Popa positive-order bound alone would not justify the amplification step.
