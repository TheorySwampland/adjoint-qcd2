# Reclosure of a punctured fermion source

Status: a conditional reclosure theorem, together with local matter and complementary-current estimates that do not require its missing hypothesis. The actual induced source does not yet have the required independent cut-endpoint group action or its center calibration. The mechanical associated bundle in [source-bundle.md](source-bundle.md) does not supply them. Consequently this note does not construct a physical charged tangent map. If that endpoint extension is established, the local energy estimates below give ordinary periodic reclosure at bounded cost without a global exotic fermion mode expansion.

Follow-up: [interval-gauge.md](interval-gauge.md) and [endpoint-descent.md](endpoint-descent.md) use a different sufficient construction. Genuine output anchor groups arise directly from the two circle gauge actions, and the retained-core normalizer fixes the actual target electric center. Differentiating those groups in the same local frame supplies the endpoint formulas and moments required by the estimates here. The independent exotic *input* endpoint extension in this note remains unconstructed; it is bypassed, rather than assumed in the resulting physical tangent maps.

## Source datum

Fix $N$, $g>0$, and a collar width $\ell$ of order $g^{-1}$. Let the source circle have length $L$ and one marked point $p$. The required source data are:

* A locally normal graded representation of the full adjoint fermion algebra on every proper interval whose closure avoids $p$. The two chiralities have the usual local CAR and free stress.
* A locally normal SU($N$)$_N$ current representation on the entire circle, including neighborhoods of $p$, in each chirality. On an interval avoiding $p$, its Sugawara stress is the fermion stress. The vector levels cancel.
* The source gauge associated bundle, electric metric, common local scalar convention, and closed current/rotor form of [source-bundle.md](source-bundle.md), with local adjoint gauge covariance of the punctured CAR.
* **Additional endpoint-extension hypothesis:** a compatible two-cut interval representation with two independent genuine endpoint SU($N$) actions, the classical gauge-arc action, and the covariant differentiated identities used in (11). This extension is not proved by the source-bundle construction. Constant-frame covariance and a mechanical connection are insufficient replacements.
* **Additional center-calibration hypothesis:** the center of each endpoint action must agree with actual gauge-arc center multiplication, and the specified source winding operator must equal its gauge-fixed expression. Thus a source sector $k$ must mean the same interval electric N-ality as the ordinary auxiliary and target. Triviality of the constant vector center, or a freely rephased winding operator, does not establish this equality.

The last two conditions are the genuine missing physical input. Once a compatible interval representation exists and the calibration holds on one arc, its adjoint Gauss law and trivial constant vector center transfer the label to the other cut arc. A calibrated nonliftable PSU($N$) winding character in the circle bundle does not, by itself, give this interval representation.

For the induced source considered in this unit, the left current envelope has the form $\pi_{\mathrm i}(1\oplus\mathrm{adj})$ and the right chirality is unchanged. All left summands therefore have the same N-ality as the input left module; the right module has the conjugate N-ality. This proves triviality of the constant vector center, but by itself does not prove the additional gauge-arc calibration.

Let $V_L$ be the normalized source cup and let the source density be $\rho_{\mathrm s,L}=V_L\rho_LV_L^*$. Assume $V_L$ intertwines the whole current circle and the mechanical gauge connection. The input $\rho_L$ is translation averaged and parity even, and has a fixed bound on its smooth-reference free and retained positive electric energy densities. Current, stress, and rotor moments then transfer to the source exactly. The source need not possess an ordinary-spin global fermion Hamiltonian.

## Ordinary collar workspace

Choose a fixed enlarged collar $I^+$ avoiding the puncture, with a smaller region $I$ on which all local current and source-absorption tests will be supported. Let real smooth $\chi,\eta$ obey

$$
\chi^2+\eta^2=1,\qquad \chi=1\text{ on }I,
\qquad \operatorname{supp}\chi\subset I^+.
\tag{1}
$$

On a fixed ordinary periodic workspace, define the extracted field by

$$
\Psi_{\mathrm w}(f)
=\pi_{\mathrm s}(\psi(\chi f))\otimes I
+\Gamma_{\mathrm s}\otimes\psi_{\mathrm v}(\eta f),
\tag{2}
$$

with an independent parity-even ordinary vacuum. This is an exact CAR representation, normal in the ordinary workspace Fock representation. The normality proof in [punctured-extraction.md](../../adjoint-qcd2-sine-law-2/work/punctured-extraction.md) applies: local normality gives an amplified ordinary representation on $I^+$, and the smooth two-copy rotation has a Hilbert–Schmidt polarization commutator. The map fixes the full local algebra on $I$, including its correlations with retained exterior observables.

Point splitting gives the expectation identity, up to the displayed universal finite scalar,

$$
\left|\langle H_{\mathrm{free,w}}\rangle
-\langle T_{\mathrm s}(\chi^2)\rangle
-\langle T_{\mathrm v}(\eta^2)\rangle\right|
\leq C_N\int(|\chi'|^2+|\eta'|^2).
\tag{3}
$$

The cross-copy expectation vanishes by parity. The leading singularity cancels because

$$
\chi(x)\chi(y)+\eta(x)\eta(y)=1+O((x-y)^2).
$$

The current cup intertwines $T_{\mathrm s}(\chi^2)$ exactly with the input smeared stress. Translation averaging was performed before applying the cup. The input density bound consequently gives an $L$-independent bound for this expectation on a collar of fixed width. On the ordinary workspace it is legitimate to use the smooth reference with $b_g(p)=g^3/(p^2+g^2)$. Its trace-class difference from the massless free operator costs $C_N(g+g^2\ell)$. Thus

$$
\boxed{\quad
\langle F_{g,\mathrm w}\rangle
\leq C_N\bigl(g^2\ell+\ell^{-1}+g\bigr),
\quad}
\tag{4}
$$

with dependence on the fixed density bound and collar profiles understood. This is $O_N(g)$ for $g\ell$ fixed. No source Fourier occupation number, global source mass profile, or source-conditioned translation invariance is used.

The workspace is only a device for evaluating local moments. It receives no independent Gauss constraint and is not inserted as a separate physical output circle. The occupied insertion and current-form bounds from [soft-reference-occupied.md](../../adjoint-qcd2-sine-law-2/work/soft-reference-occupied.md), [physical-occupied.md](../../adjoint-qcd2-sine-law-2/work/physical-occupied.md), and [local-current-form.md](../../adjoint-qcd2-sine-law-2/work/local-current-form.md) therefore apply on the actual collar state through (2), including arbitrary correlations with external source labels.

## Two output rows and the inherited puncture

Take an independent ordinary periodic physical auxiliary circle of fixed length $b$, in the same actual gauge-arc sector $k$. Choose it large enough for the fixed collars. Use the two-anchor geometry with output lengths

$$
T=L+b-2\ell,\qquad L_{\mathrm e}=2\ell.
\tag{5}
$$

Place the source puncture in the interior of the short complementary arc, away from both mixing collars. On each collar use the same real two-row rotation in both chiralities, together with the short adjoint gauge transports. In a common color frame its scalar part is

$$
\begin{pmatrix}\psi_{\mathrm t}\\\psi_{\mathrm e}\end{pmatrix}
=
\begin{pmatrix}c&s\\-s&c\end{pmatrix}
\begin{pmatrix}\psi_{\mathrm s}\\\psi_{\mathrm a}\end{pmatrix},
\qquad c=\cos\theta,\quad s=\sin\theta.
\tag{6}
$$

All profiles are flat near their endpoints. The target row uses source fields only on intervals avoiding $p$. It has ordinary periodic spin and gives a normal target CAR representation by the same extraction argument as (2). It is exactly the source field on the retained core of length $L-O(b)$.

The other row defines a punctured complementary CAR representation. Near its inherited puncture it is exactly the original source. There is no assertion that this complementary CAR extends to ordinary periodic or antiperiodic fermion modes.

The smooth color-dependent collar rotations can be implemented locally because both input representations are normal on those collars. Their bounded local CAR group identities transfer from ordinary doubled CAR. Gauge differentiation in a fixed local trivialization involves affiliated smooth currents, whose moments are controlled by (4). These local identities do not construct an independent endpoint SU($N$) action on the two-cut source; that is the separate endpoint-extension hypothesis.

## The complementary current circle

Although its full fermions remain punctured, the complement has currents on the entire circle. For a smooth complement current test $f$, pull its multiplication matrix through (6). Away from the puncture the result is a sum of

$$
J_{\mathrm s}(c^2f),\qquad J_{\mathrm a}(s^2f),
\qquad J_{\mathrm{mix}}(csf),
\tag{7}
$$

with the corresponding exchanged coefficients on the other arc and the short adjoint transports retained. The mixed term is a collar-supported bilinear in the two input copies. On a neighborhood of the inherited puncture the complement current is exactly the source current, which already has a whole-circle extension.

These local definitions agree on overlaps. Each is a normal representation of the same level-$N$ current net: on mixed collars this follows from the ordinary two-row CAR identity and local normality, and near the puncture it is the given source current representation. They therefore define a locally normal current representation on the entire complement. One may equivalently integrate smooth loop generators by fragmentation into these neighborhoods. The level is unchanged; the two chiral vector cocycles cancel as before.

The complementary stress is likewise well defined. On collars it is the local fermion stress; near the puncture it is the source Sugawara stress. The common finite-energy form core can be obtained from source current finite-energy vectors, ordinary auxiliary finite-energy vectors, and smooth local energy regularization. The mixed-current energy bounds needed on this core follow from (4). No field is differentiated through the puncture.

There is a direct lower bound that does not assume finite module multiplicity. Choose finitely many smooth real functions $\chi_a$ on the short complement, each supported in a proper arc of one of the preceding local charts, with $\sum_a\chi_a^2=1$. Local normality transfers the stress inequality of [punctured-stress.md](../../adjoint-qcd2-sine-law-2/work/punctured-stress.md):

$$
T_{\mathrm e}(\chi_a^2)
\geq-\frac{N^2-1}{12\pi}\int|\chi_a'|^2.
\tag{8}
$$

Sum these closed shifted forms on their common core and close the resulting positive form. Since the short length is fixed and the chart cover may be fixed after scaling by $\ell$,

$$
\boxed{\qquad H_{\mathrm{free,e}}\geq-C_N/\ell.\qquad}
\tag{9}
$$

The local Sugawara identity makes this the global current stress form in the inherited cylinder convention. Its finite form domain follows also from the two-row kinetic comparison below. Thus the universal current-tail estimate of [source-bundle.md](source-bundle.md) applies to the complement, with no restriction to finitely many ordinary fermion branches.

For the discarded comparison environment, use the full-current nonsinglet extension of that estimate. Retain finite positive soft/source squares, or drop positive squares when making a lower bound; do not invert an unconstrained zero Cartan Gauss mode. This is a comparison current Hamiltonian on the complementary matter, not an additional physical gauge circle.

## Genuine endpoint action and sector

The gauge coordinate operation is the original two-anchor Haar surgery. It is independent of a global source fermion polarization and preserves each long-core electric derivative. Its accompanying local color matrix can be taken to be

$$
M_Z(\theta)=
\begin{pmatrix}
c\,\operatorname{Ad}Z^{-1}&sI\\
-sI&c\,\operatorname{Ad}Z
\end{pmatrix}.
\tag{10}
$$

This is an exact color-equivariant orthogonal matrix. To promote it to gauge surgery one needs the additional endpoint extension: its action, tensored with the Haar left and right actions, must be a genuine compact-group action and must intertwine the interval Gauss constraints. A based-loop representation plus arbitrary path transport does not prove this. Composition of chosen endpoint paths can differ by a based loop whose source action is nontrivial.

Under that extension and its differentiated covariance, combine the Haar derivative with the derivative of (10) and the interval Gauss law. The required genuine endpoint generator is then the same expression as ordinary sewing. In a common frame it has the form

$$
J_Z(T)=-\int_{\mathrm{collar}} f'(x)\,
\bigl(E_{\mathrm s}(x;T)-E_{\mathrm a}(x;\operatorname{Ad}Z^{-1}T)\bigr)\,dx
+J_{\mathrm{mix}}(cs;T),
\qquad f=c^2.
\tag{11}
$$

The algebraic endpoint terms cancel with the raw Haar derivative. The other source must be the corresponding transported right action. The cancellation is local, so all fields in it avoid the puncture. The vector anomaly cancels between chiralities; the source bundle connection must still be retained in differentiating the implementing matrices. This calculation determines the moment bound once the operators are known to be the actual compact generators. It cannot establish that global identification by itself.

Smooth electric-average moments are inherited through the parallel cup. The mixed-current term is controlled on the ordinary collar workspace by (4). If (11) is established for the genuine endpoint generators, their Casimirs therefore obey

$$
\boxed{\quad
\langle C_2(R_A)+C_2(R_B)\rangle\leq C_N,
\quad}
\tag{12}
$$

for fixed $g\ell$ and the fixed density bound. Their spectra need not be finite. This is a state-dependent Casimir moment estimate, obtained from actual endpoint generators, rather than a bound inferred from statistical dimension or a finite affine primary list.

Under the center-calibration hypothesis the source and auxiliary have equal gauge-arc center character. In the Haar bridge coordinate, multiplication by a center element changes the two input arcs by opposite factors, so these characters cancel. The bridge sources are then center neutral and the target retains sector $k$. One cannot infer this conclusion by saying that the exotic winding stays in the complement: without the interval calibration, that winding may instead account for the apparent sector shift itself.

If only the calibrated circle winding operator is known, the above cancellation is not a proof of physical sector preservation. In particular it gives no identity between a cup's shifted winding eigenvalue and the output target's electric N-ality.

## Energy comparison and physical absorption

The two-row kinetic identity is local. In a parity-even source/auxiliary product, the one-derivative cross-copy expectation vanishes. Orthogonality cancels the leading diagonal singularity, leaving

$$
\langle H_{\mathrm{free,t}}+H_{\mathrm{free,e}}\rangle
\leq\langle H_{\mathrm{free,s}}+H_{\mathrm{free,a}}\rangle
+C_N\int|\theta'|^2+C_N/\ell.
\tag{13}
$$

At the source puncture both sides contain the same source current stress, so it cancels without a fermion point split there. Source stress intertwining and (3) also give a finite, uniformly bounded expectation of the short complement stress, rather than merely its lower bound (9).

For the electric term, preserve both long-core generators exactly and complete the true collar mean squares. The target's centered currents are the diagonal and mixed currents in (7); its point-source/current terms use the actual generators (11). The ordinary-workspace bound (4) supplies all unconditional occupied-state local current estimates. The comparison keeps the complete complementary current Hamiltonian until after the common scalar cancellation.

In particular, if $A_i(x)=O(x)^*A_i^{(0)}O(x)$ are the target and complement color matrices, then

$$
\sum_i\operatorname{tr}[A_i(x)A_i(y)]
-\sum_i\operatorname{tr}[(A_i^{(0)})^2]
=O((x-y)^2).
\tag{14}
$$

This cancels the inverse-square current contraction in the difference. The common local scalar has equal total length because of (5). The complement has the universal lower bound supplied by (9) and the source current-tail estimate. Hence the charged ordinary target satisfies

$$
\langle H_{\mathrm t,k}^{\mathrm{ch,loc}}\rangle
\leq\langle H_{\mathrm s,k}^{\mathrm{loc}}\rangle+C_{N,g,\ell},
\tag{15}
$$

together with uniform unconditional target collar-energy, source-Casimir, and mean-electric moments. These are exactly the inputs of [local-absorption-channel.md](../../adjoint-qcd2-sine-law-2/work/local-absorption-channel.md) and its occupied-state electric estimate. Dephase the full endpoint isotypic labels, trace only their singlet multiplicity, and absorb each center-neutral representation in an existing target collar by the even physical-local implementing multiplet. No independent physical workspace is added.

The Casimir-linear estimate sums over (12) without conditioning on a source label. Form closure then gives a normalized ordinary periodic physical output. Denote the complete channel by $\Phi_L$; it obeys

$$
\boxed{\quad
\operatorname{Tr}\bigl(H_{0,T,k}^{\mathrm{loc}}\Phi_L(\rho_{\mathrm s,L})\bigr)
\leq\operatorname{Tr}\bigl(H_{0,L,k}^{\mathrm{s,loc}}\rho_{\mathrm s,L}\bigr)
+C_{N,g,\ell},
\qquad \operatorname{Tr}\Phi_L(\rho_{\mathrm s,L})=1.
\quad}
\tag{16}
$$

It fixes the joint gauge-invariant algebra of the retained long core, including local mass probes. Its length shift is fixed. Existing ordinary-target continuum form cores give finite-regulator recovery after this continuum construction.

## Scope and remaining check

The reclosure mechanism needs a source current circle and genuine gauge geometry, but it does not need a global ordinary-spin source CAR representation. It also does not need a finite endpoint Hilbert space, a representation cutoff, or a numerical endpoint Casimir bound.

The actual missing construction is a compatible interval-gauge-group extension of the source, with genuine independent endpoint SU($N$) actions. It must prove all of the following identities in the same representation: the interval Gauss constraints; the covariant derivative formula (11) for the actual endpoint generators; and equality of their central characters with both the calibrated circle winding and the target electric N-ality. The associated mechanical connection proves none of these global endpoint identifications on its own.

The unconditional advances here are the local-workspace moment bound (4), the explicit complementary current-circle construction (7), and its fixed-length stress and current-form lower bounds. Equations (11)–(16) show how the established absorption machinery would use a correctly calibrated endpoint extension. Since that extension remains missing, no sector-changing physical tangent map, infrared matching theorem, or positive mass coefficient follows from this note.
