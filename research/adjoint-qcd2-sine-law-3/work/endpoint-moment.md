# A compact collar action and its charge moment

Status: a genuine center-neutral SU(N) action can be constructed on the punctured source together with an ordinary auxiliary, using the smooth two-row CAR allocation. Its generator is a quadratic current expression with an idempotent copy-space coefficient, not a smooth scalar multiple of one current generator. The corresponding electric/current moment estimate is available once the gauge-coordinate compensation identifies this action with a physical bridge endpoint. This note does not supply the missing charged interval electric lift in [source-bundle.md](source-bundle.md).

Follow-up: the actual output group and center are constructed in [interval-gauge.md](interval-gauge.md). [Endpoint descent](endpoint-descent.md) differentiates that same gauge/CAR action and obtains the compensated electric-average formula needed for the moment estimate below. The neutral matter action here remains a constituent of that construction; it is not reinterpreted as a charged endpoint by itself.

## Why an idempotent coefficient matters

Let \(R(x)\) be the smooth real two-row rotation used to allocate the two input CAR fields to the target and the retained complement. In a common color frame put

$$
P(x)=R(x)^*
\begin{pmatrix}1&0\\0&0\end{pmatrix}
R(x),\qquad P(x)^2=P(x)=P(x)^*.
\tag{1}
$$

For \(g\in\mathrm{SU}(N)\), define the one-particle orthogonal operation

$$
u_P(g;x)=P(x)\otimes\operatorname{Ad}(g)
+(1-P(x))\otimes I_{\mathrm{adj}}.
\tag{2}
$$

This is an exact group homomorphism:

$$
u_P(g;x)u_P(h;x)=u_P(gh;x).
\tag{3}
$$

Equation (3) follows from \(P(1-P)=0\). It would fail for the scalar interpolation \(I+f(x)(\operatorname{Ad}g-I)\), unless \(f\) were a projection. Likewise the isolated current \(J(fT)\) with a nonconstant real \(f\) is not an endpoint SU(N) generator, because its commutator contains \(f^2\).

Writing \(P\) on a mixing collar as

$$
P=
\begin{pmatrix}c^2&cs\\cs&s^2\end{pmatrix},
\qquad c^2+s^2=1,
\tag{4}
$$

the mixed entries in (4) are precisely what repair that failure. The construction works for every rank and uses the same copy-space projector in the two chiralities.

For unequal input circumferences, \(P\) is understood as the projection on the target summand pulled back by the smooth CAR gluing isometry between the two input and two output one-particle spaces. Formula (4) is its expression on either mixing collar. On each retained arc it is the constant projection onto the row assigned to the target. It is a projection on the complete input one-particle direct sum, so (3) remains exact.

## Transfer to the punctured source

Start in the ordinary doubled reference CAR representation, using the same spin choices and smooth gluing profiles as the physical sewing construction. Let \(U_P(g)\) implement (2). Equivalently, conjugate the target's ordinary global color action by the smooth CAR gluing implementer. This chooses phases so that \(U_P\) is a genuine strongly continuous SU(N) representation.

Let \(U_{\mathrm a}(g)\) be the ordinary auxiliary's global nonchiral color action, acting trivially on the source reference copy. Choose the arc allocation so that the source puncture belongs to the complement, while a nonempty auxiliary arc belongs to the target. Then

$$
D_g=U_P(g)U_{\mathrm a}(g)^{-1}
\tag{5}
$$

acts trivially on a neighborhood of the source puncture and on an auxiliary arc. In the ordinary reference representation, locality and even twisted duality put \(D_g\) in the product of proper source and auxiliary interval algebras. Both intervals can contain the mixing collars; the source interval may also contain the long retained core. The assertion is locality of the bounded unitary, not a uniform bound on its energy.

The group law gives the exact local cocycle identity

$$
D_g\,\alpha_{\mathrm a,g}(D_h)=D_{gh},
\qquad
\alpha_{\mathrm a,g}=\operatorname{Ad}U_{\mathrm a}(g).
\tag{6}
$$

Now represent the source interval algebra in its given locally normal punctured representation and retain the ordinary auxiliary representation. Denote the resulting product representation by \(\pi\). Since the auxiliary global action implements \(\alpha_{\mathrm a,g}\) in that representation, set

$$
\boxed{\quad
\widetilde U_P(g)=\pi(D_g)U_{\mathrm a}(g).
\quad}
\tag{7}
$$

Equations (6) and (7) prove \(\widetilde U_P(g)\widetilde U_P(h)=\widetilde U_P(gh)\). Local normality transfers strong continuity of the bounded family \(D_g\); hence (7) is a genuine strongly continuous compact-group action on the source-plus-auxiliary Hilbert space. No ordinary global source CAR extension is used.

This argument also avoids a hidden scalar cocycle. The phases in (5) come from actual ordinary nonchiral color representations before applying the source representation. The two chiral vector anomalies cancel, and the exact equality (6) is an equality of bounded local operators.

## Exact center

For \(z\in Z(\mathrm{SU}(N))\), ordinary nonchiral adjoint matter with both total parities has

$$
U_{\mathrm a}(z)=I,\qquad U_P(z)=I.
\tag{8}
$$

The second equality follows from the conjugated target global action. Thus \(D_z=I\), and the same local algebra identity survives in every punctured source representation:

$$
\boxed{\quad \widetilde U_P(z)=I.\quad}
\tag{9}
$$

All compact irreducibles in (7) consequently have zero N-ality. This is not the source cup's charge-\(k\) winding character. The construction is a neutral matter repair and does not convert that winding character into ordinary electric flux.

In particular, a reclosure argument cannot identify (9) with a desired charged endpoint merely by moving the source puncture into the discarded complement. A genuine gauge-arc representation must separately determine where the cup's calibrated winding character is carried.

## The actual generator

On the common finite-energy local current core, differentiate (7). With \(t^A\) the adjoint Lie algebra generator, the generator is the point-split vector current with one-particle coefficient \(P(x)\otimes t^A\). In collar coordinates it has the form

$$
Q_P^A
=Q_{\mathrm s}^A[c^2]+Q_{\mathrm a}^A[s^2]
+Q_{\mathrm{mix}}^A[cs],
\tag{10}
$$

with the constant arc pieces and the corresponding color transports included. The relative signs depend on the row convention in (1); they do not affect any norm bound below.

The diagonal pieces in (10) alone do not generate SU(N). The full expression does, by (7), and its infinitesimal commutator is

$$
[Q_P^A,Q_P^B]=if^{ABC}Q_P^C.
\tag{11}
$$

At the current level, (11) uses \(P^2=P\), while the nonchiral vector Schwinger terms cancel. Equation (7) supplies the integrated compact-group statement, which a formal commutator alone would not guarantee.

All terms in (10) are defined away from the source puncture. Source diagonal currents are smeared smooth whole-circle current operators; mixed terms are confined to the fixed mixing collars. The local workspace construction in [source-reclosure.md](source-reclosure.md) therefore controls their domains on the source cup states and the ordinary auxiliary.

## The moment after gauge compensation

The remaining gauge-coordinate problem must identify an actual bridge action with the appropriate compensated version of (7). When that identification is made, differentiate the genuine compact action and use the interval Gauss law before estimating it. The required result is an identity of the form

$$
\mathcal J^A
=-\int_{\mathrm{collar}}f'(x)
\left[E_{\mathrm s}^A(x)
-(\operatorname{Ad}Z^{-1}E_{\mathrm a}(x))^A\right]dx
+Q_{\mathrm{mix}}^A[cs],
\qquad f=c^2.
\tag{12}
$$

The raw Haar derivative and the unsmeared endpoint charges must cancel in deriving (12). Merely replacing \(Q_P\) by the right side and declaring it to be an SU(N) generator would reverse the logic. Its compact-group status must come from the gauge-compensated action.

Once (12) is established for that action, the Casimir bound is immediate and retains all source correlations. Define the positive smooth-electric moments

$$
B_{\mathrm s}^2=
\sum_A\left\|
\int f'(x)E_{\mathrm s}^A(x)\,dx\,\Psi
\right\|^2,
\qquad
B_{\mathrm a}^2=
\sum_A\left\|
\int f'(x)(\operatorname{Ad}Z^{-1}E_{\mathrm a}(x))^A\,dx\,\Psi
\right\|^2,
\tag{13}
$$

and \(B_{\mathrm mix}^2=\sum_A\|Q_{\mathrm{mix}}^A[cs]\Psi\|^2\). Then

$$
\boxed{\quad
\langle C_2(\mathcal J)\rangle_\Psi
\leq3(B_{\mathrm s}^2+B_{\mathrm a}^2+B_{\mathrm mix}^2).
\quad}
\tag{14}
$$

The same bound applies to a mixed density by summing an unnormalized vector decomposition. No conditional normalization or representation projection is used.

The source cup preserves the current/electric form and its smooth electric moments. On translation-averaged tangent input families, the inherited smooth-electric estimate supplies a circumference-independent bound for (13). One must use the smooth positive mean-square estimate, not a bound on the unsmeared electric density, whose ultraviolet vacuum term diverges; see [averaged-electric.md](../../adjoint-qcd2-sine-law-2/work/averaged-electric.md) and its fixed-\(g\) massless use in the current reclosure construction.

For the mixed term, the ordinary collar workspace has bounded smooth-reference free energy at fixed physical width, as in source-reclosure.md, equation (4). The physical vector-current kernel bound, including pair creation, then gives \(B_{\mathrm mix}^2\leq C_N\) for fixed \(g\ell\) and fixed input density bound. Hence (14) is \(O_N(1)\), independently of the long circumference. Its representation spectrum can remain infinite.

## Scope

The new unconditional result is the compact matter action (7), its exact neutral center (9), and its differentiated idempotent-current structure. It supplies a precise matter factor for a prospective gauge-coordinate compensation. The subsequent Casimir estimate (14) is a valid state-dependent estimate once that compensation proves (12) for the true endpoint generator.

Neither finite statistical index nor a finite affine primary list is used to bound the Casimir. Conversely, this matter construction does not close the interval electric lift or show that the source winding charge equals the target electric N-ality. Those remain the crossed gauge-coordinate tasks in the endpoint descent route.
