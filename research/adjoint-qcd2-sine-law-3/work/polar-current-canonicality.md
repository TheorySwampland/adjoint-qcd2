# Canonical current pairing of a positive tangent joining

Subsequent update, 2026-11-15: [current-fixed-algebra.md](current-fixed-algebra.md) now closes the bounded-current passage using the physical finite mixing-slope bound on a Jones basic-construction state. The domain counterexample below is retained: the symmetric fixed-vector statement alone is still insufficient. The additional slope argument proves the actual unitary-group conclusion without dividing by the density.

Date: 2026-11-15. Status: a new retained-defect argument for positive tangent joinings, within the inherited physical block construction. Iterating one-sided canonicalization forces the smooth-current pairing of every positive tangent joining to equal its intrinsic canonical pairing. The uncontrolled second modulus is retained at every step; its possible loss doubles under iteration and cannot remain nonnegative. This identifies the quarter-density pairing needed by a normal joining-map argument. Extending an unbounded fixed current to its bounded functional calculus still requires a separate domain argument; a concrete conditional-expectation example below prevents treating that extension as automatic. No strict sector separation or sine lower bound is claimed. The derivation awaits independent review.

## Positive joining class with a fixed marginal

Fix an admitted even, anchor-invariant chiral coefficient state \(\varphi\) on the exhausting anchored CAR algebra. Let \(\mathcal P(\varphi)\) consist of translation-invariant neutral tangent states obtained from ensembles of positive ordinary operator amplitudes, whose two reflected chiral marginals are both \(\varphi\). A spatial mixture of translated positive amplitudes belongs to this class. One need not replace that mixture by the square root of its averaged density.

Write \(q_\omega(A,B)\) for the reflected joining of \(\omega\in\mathcal P(\varphi)\), and \(q_\varphi\) for the intrinsic canonical standard-form pairing. The reflected right coefficient includes the fixed Klein convention of the unit. For bounded coefficients,

$$
0\leq q_\omega(A,A)\leq q_\varphi(A,A).
\tag{1}
$$

Here is the comparison needed in (1). At finite circumference, Lieb concavity bounds the ensemble pairing by the canonical pairing of its common marginal density. Restriction to a retained matrix algebra increases the canonical affinity of a unitary \(e^{itA}\). Its uniform bounded-operator expansion at \(t=0\), with the marginal \(A^2\) moment unchanged, gives the corresponding inequality for \(q(A,A)\). Exhausting the anchored algebra gives (1) by the monotone restriction theorem in [canonical-joining-comparison.md](canonical-joining-comparison.md). Polarization supplies the bounded sesquilinear form.

For a Hermitian smooth current packet \(S\), the admitted marginal has \(\varphi(S^2)<\infty\). Both forms obey the bound by this second moment. Spectral truncation therefore extends (1) to \(S\), using the local normal current passage already supplied in [canonical-primary-realization.md](canonical-primary-realization.md). In particular every number appearing below is finite.

## The companion modulus keeps the lost pairing

Apply the actual proper-block extraction to \(\omega\), followed by right-only absorption. At block circumference \(R\), let \(\sigma_R\) be its ordinary output density. Its energy satisfies

$$
\operatorname{Tr}(H_{0,R}^{\rm loc}\sigma_R)
\leq e_*R+C.
\tag{2}
$$

On every protected core the full doubled field state remains the input joining. Its left marginal is the exact channel of \(\varphi\) used by the canonical squeeze. Its right marginal agrees with \(\varphi\) on that core, although its full coefficient state may retain an absorption record. That record is not removed or identified with an independent auxiliary.

Choose an amplitude ensemble \(\{Z_j\}\) for \(\sigma_R\), with probabilities included, and form both one-sided moduli

$$
L_R=\left(\sum_jZ_jZ_j^*\right)^{1/2},
\qquad
R_R=\left(\sum_jZ_j^*Z_j\right)^{1/2}.
\tag{3}
$$

They are normalized positive ordinary neutral amplitudes. The complete two-modulus and RMS inequality gives

$$
0\leq\Delta_R
:=\operatorname{Tr}(H_{0,R}^{\rm loc}\sigma_R)
-\frac{q_0[L_R]+q_0[R_R]}2
\leq\operatorname{Tr}(H_{0,R}^{\rm loc}\sigma_R)-E_*(R)
=o(R).
\tag{4}
$$

For each Hermitian current direction, the retained nonnegative contribution to (4) is

$$
\delta_R(S)
=q_{L_R}(S,S)+q_{R_R}(S,S)
-2\operatorname{Re}q_{\sigma_R}(S,S)\geq0.
\tag{5}
$$

The one-chiral and common scalar terms cancel from this difference. Formula (5) is the ensemble version of the exact polar square: first take each vector's two moduli, then retain the two nonnegative density-mixture remainders. It is a positive quadratic form in the current profile.

For zero-integral profiles, the actual inverse-square electric coefficient extracts the continuously translated packet family from (4), exactly as in [current-ground-restriction.md](current-ground-restriction.md). General compact smooth profiles use the later local Gauss extraction in [current-loop-defect.md, equations (1)--(4)](current-loop-defect.md): the actual direction is \(Q(f)=-E(f')\), with no boundary term because \(f\) vanishes near the interval endpoints. Disjoint enlarged packet intervals have orthogonal electric directions, and a fixed coefficient \(\kappa_f>0\), controlled by \(\|f'\|_2^2\), can be retained for every packet while the residual electric metric stays positive. This extraction does not require \(\int f=0\). The affine connection scalar cancels from the polar/RMS defect, just as it cancels from the vector-current commutator.

Apply this positive quadratic extraction to (5) at a positive density of disjoint packets and average their common placement. The residual polar/RMS defect is nonnegative, so (4) forces the spatially averaged selected defect to tend to zero for either packet class. On the protected bulk, the last pairing in (5) is the input \(q_\omega(S,S)\). The first pairing tends to \(q_\varphi(S,S)\), by the same-state canonical squeeze and its uniform translated-core version. Collar contributions vanish using the construction's fixed local moment bounds; the original current and gauge conditioning are retained throughout. This supplies the nonzero-mean compact-profile passage used in (8), rather than obtaining it from a closure of zero-integral tests.

Take a tangent cluster point \(\omega_1\) of the spatial mixtures of \(R_R\). Both of its reflected marginals are \(\varphi\), because the right marginal in the protected core of \(\sigma_R\) is \(\varphi\). Hence \(\omega_1\in\mathcal P(\varphi)\). Keeping the translation mixture, rather than RMS-merging its density, retains the second pairing of (5). The limiting identity is

$$
\boxed{\qquad
q_{\omega_1}(S,S)
=2q_\omega(S,S)-q_\varphi(S,S).
\qquad}
\tag{6}
$$

No assertion that the companion modulus is canonical was needed. A diagonal subsequence retains a countable current test core; for the next argument it is enough to keep one selected packet.

## Iterating the actual deficit

Set \(d=q_\varphi(S,S)-q_\omega(S,S)\geq0\). Reapply the preceding physical construction to \(\omega_1\), and then to each subsequent companion. Each input is again a translation-invariant positive-joining tangent state with the same marginal \(\varphi\). After any finite number \(n\) of steps,

$$
q_{\omega_n}(S,S)=q_\varphi(S,S)-2^n d\geq0.
\tag{7}
$$

If \(d>0\), a finite \(n\) violates the last inequality. Thus

$$
\boxed{\qquad
q_\omega(S,S)=q_\varphi(S,S)
\quad\text{for every full smooth current packet and every }
\omega\in\mathcal P(\varphi).
\qquad}
\tag{8}
$$

This argument is not an iteration at increasing rate inside one finite circle. Every step first uses the established block and thermodynamic limits, producing another admitted tangent state. Only finitely many such steps are needed to rule out a prescribed positive deficit. It neither requires a uniform inverse density nor discards the possible absorption record.

## Consequence for the normal joining map

Pass to the faithful support corner of the marginal in the common standard representation. The [strong current-support theorem](current-jensen-support.md) makes each full current reduce that corner. Thus the current there is the specified self-adjoint restriction, rather than a merely symmetric compression.

A positive joining with specified normal marginals is separately normal in these corners: every positive slice is bounded by the norm of the other argument times its marginal. The commutant Radon–Nikodym construction of [canonical-joining-comparison.md](canonical-joining-comparison.md) therefore gives a normal state-preserving UCP map \(T\), with

$$
q_\omega(A,B)=q_\varphi(A,T(B)).
\tag{9}
$$

Reflection positivity and (1) make its symmetric \(L^2\) implementation a positive self-adjoint contraction. Equation (8) now implies

$$
\widehat T\,\iota_\varphi(S)=\iota_\varphi(S),
\qquad
\iota_\varphi(S)=h_\varphi^{1/4}S h_\varphi^{1/4}.
\tag{10}
$$

The finite second moment defines this vector. In particular its pairing against any bounded right coefficient agrees with the canonical one. Equation (10) identifies an actual intrinsic quarter-density vector; it is stronger than leaving the limiting positive joining unidentified.

For a charged tangent state, let \(\varphi_P,\varphi_R\) be its two polar modulus marginals and \(\chi\) its joining. Both modulus joinings are in the positive class above. Consequently the vanishing physical current polar defect becomes the intrinsic equality

$$
\boxed{\qquad
\frac{q_{\varphi_R}(S,S)+q_{\varphi_P}(S,S)}2
=\operatorname{Re}\chi(S,S).
\qquad}
\tag{11}
$$

The polar Cauchy–Schwarz bound survives the limit and bounds \(\chi\) by these two canonical norms. Its two normal joining maps are KMS adjoints. Put them in the off-diagonal entries of a UCP map on the direct sum of the two faithful marginal corners, with state \((\varphi_R\oplus\varphi_P)/2\). Its symmetric implementation is a self-adjoint contraction. Equation (11) fixes the doubled smooth-current vector \((S_R,S_P)\) in that \(L^2\) implementation.

## Why the bounded-word conclusion is still separate

A bounded fixed element of a faithful state-preserving UCP map lies in its multiplicative domain. A finite-second-moment unbounded fixed \(L^2\) vector does not automatically have the same consequence. In particular, the existence of a state-preserving conditional expectation onto the bounded fixed-point algebra does not settle the domain of the original unbounded generator.

Here is an operator-level obstruction to that extra inference. It is not a QCD tangent state or a fixed-rank gauge calculation. Let \(S=-i\partial_x\) be the self-adjoint momentum on \(L^2(\mathbb R)\), and let \(e\) be multiplication by the indicator of a bounded interval. On \(e\mathcal H\) and \((1-e)\mathcal H\), choose positive trace-class operators \(X_+,X_-\) of full support whose ranges lie in smooth Dirichlet domains and for which \(SX_+,SX_-\) are Hilbert–Schmidt. Such operators are obtained from orthonormal smooth compactly supported bases by choosing strictly positive eigenvalues decreasing faster than their derivative norms. Put

$$
X=X_+\oplus X_-,\qquad \rho=X^2/\operatorname{Tr}(X^2),
\qquad E(a)=eae+(1-e)a(1-e).
\tag{12}
$$

The state \(\rho\) is faithful, \(\operatorname{Tr}(\rho S^2)<\infty\), and \(E\) is a normal \(\rho\)-preserving conditional expectation. Differentiation preserves the support of each smooth basis vector, so \(SX\) and the symmetric current vector are block diagonal. Hence

$$
\widehat E\,\iota_\rho(S)=\iota_\rho(S).
\tag{13}
$$

Nevertheless \(e\) does not commute with the translation group \(e^{isS}\). Thus \(S\) is not affiliated with the block-diagonal fixed-point algebra, and its bounded unitary group is not fixed by \(E\). Dividing the \(L^2\) vector by the density recovers at most the Dirichlet symmetric restriction; it does not identify its closure with the ambient self-adjoint momentum. The global state support is one, so reduction of that support is not the missing assertion in this example.

The physical current family has additional affine and spatial structure, and (12) is not asserted to realize it. Its role is to isolate why (10) cannot be promoted to bounded current words by a generic unbounded Schwarz or conditional-expectation argument. A domain theorem for the actual whole current family, or a normal polar intertwiner supplying the specified self-adjoint closures, remains necessary.

The finite gauge transports of [polar-transport.md](polar-transport.md) are separate again. Primary-sector normality does not by itself make a limiting charged polar map inner in the coefficient algebra. Accordingly (8) and (11) close the intrinsic current-pairing issue, while bounded-current word equality, full Haar restriction, competing-orbit orientation, and strict charged slopes remain open.
