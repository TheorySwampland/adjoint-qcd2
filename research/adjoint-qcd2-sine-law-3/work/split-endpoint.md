# Split localization and endpoint color

Status: an all-rank separation of local symmetry implementation from physical electric-flux calibration. Canonical split implementation supplies a genuine localized color group, but it does not inherit the nontrivial winding character of the induced source. A smooth one-copy current cutoff fails the compact Lie algebra by an explicit collar term. Doubled-copy localization repairs that algebraic defect; its comparison with the actual gauge-electric connection remains necessary. No charged physical tangent map is established here.

## Canonical local implementation

Let \(I\Subset J\) avoid the source puncture. Use a split inclusion of the local adjoint-fermion net, with the usual graded version for full fermions. Equivalently, one may make the standard parity stabilization before using ordinary local factors. The local implementation formula is the one in [Doplicher–Longo, Local aspects of superselection rules II](https://doi.org/10.1007/BF01213216), also stated explicitly in [Fewster, arXiv:1601.06936v2, equation (14)](https://arxiv.org/html/1601.06936v2#S2).

Write \(U(g)\) for the ordinary vacuum implementation of constant vector color and \(S\) for a split tensor-product unitary. Then

$$
W_I(g)=S^*(U(g)\otimes I)S
\tag{1}
$$

is a strongly continuous genuine group representation localized in \(J\). It acts as the color transformation on the inner algebra and trivially on the exterior algebra. For graded fields, the vector-color implementers are even and the same formula is understood with the graded tensor identification.

The ordinary nonchiral adjoint vacuum action factors through \(\mathrm{PSU}(N)\). In particular, for \(z=e^{2\pi i/N}I_N\),

$$
U(z)=I,
\qquad W_I(z)=I.
\tag{2}
$$

The first identity follows directly in the ordinary fermion Fock realization: the adjoint action of \(z\) is the identity on every creation operator and the vacuum is invariant. It is the vector action used here, not an independently chosen chiral-sector lift.

If \(\pi_{\mathrm s}\) is the locally normal punctured source representation, \(\pi_{\mathrm s}(W_I(g))\) remains a genuine local representation and

$$
\pi_{\mathrm s}(W_I(z))=I.
\tag{3}
$$

Thus transferring a canonical split implementer through local normality does not turn (3) into the character \(z\mapsto z^k\) carried by the source winding normalizer. The split unitary implements a constant color automorphism on an inner interval; the winding normalizer implements a spatially varying nonliftable PSU(N) loop. They are different operations.

Local implementation also does not determine a unique collar action. If \(\widetilde W_I(g)\) has the same inner and exterior automorphisms, then

$$
C(g)=\widetilde W_I(g)W_I(g)^*
\tag{4}
$$

lies in the corresponding collar relative commutant. When both are group representations, it obeys the cocycle equation

$$
C(gh)=C(g)\,\operatorname{Ad}W_I(g)(C(h)).
\tag{5}
$$

An arbitrary choice of such a collar cocycle is not a calibration to the original electric center. In particular, local adjoint action alone cannot determine a central scalar that acts trivially by conjugation. The canonical choice (1) fixes the scalar in (2), rather than providing the required physical interval flux.

## The current cutoff defect

Let \(J(X)\) denote the vector current smeared with a smooth \(\mathfrak{su}(N)\)-valued function \(X\). The two chiral levels cancel in its equal-time Lie algebra. Choose a real smooth \(f\), equal to one on \(I\) and zero outside \(J\), and define on the smooth current core

$$
Q_f^A=J(fT^A).
$$

The exact current algebra gives

$$
\boxed{\quad
[Q_f^A,Q_f^B]-if^{ABC}Q_f^C
=if^{ABC}J((f^2-f)T^C).
\quad}
\tag{6}
$$

Even if one works with a single chirality, the central term for these particular smearings is proportional to \(\delta^{AB}\int ff'=0\), so it does not remove the right side. The defect is supported in the collar where \(f\) interpolates between zero and one. It is nonzero for a nontrivial smooth interpolation and a non-Abelian current algebra.

Consequently, the energy estimate for smooth current smearings does not by itself give a family of endpoint SU(N) generators. It controls \(Q_f^A\), which does not satisfy the compact Lie algebra. If an energy-controlled split generator were written on a common invariant core as \(Q^A=Q_f^A+B^A\), its correction would have to satisfy

$$
[B^A,B^B]+[Q_f^A,B^B]+[B^A,Q_f^B]-if^{ABC}B^C
=if^{ABC}J((f-f^2)T^C).
\tag{7}
$$

The corrections act trivially by commutator on the inner algebra. Their domain and Hamiltonian-energy control do not follow merely from existence of (1). Equation (7) is a necessary curvature-cancellation identity for any such controlled realization, not an assumed property of the canonical split generator.

## What a doubled copy repairs

There is a concrete way to replace the scalar cutoff by a genuine projection. On two copies, let \(O(x)\) be a smooth real orthogonal copy rotation, constant outside the mixing collar, and set

$$
P(x)=O(x)^T
\begin{pmatrix}1&0\\0&0\end{pmatrix}O(x).
$$

Then \(P^2=P\). The color transformation

$$
R_g(x)=I+P(x)\otimes(\operatorname{Ad}g-I)
\tag{8}
$$

obeys \(R_gR_h=R_{gh}\) exactly. Its current generators have no \(f^2-f\) defect, because the relevant coefficient is now \(P^2-P=0\). This is the algebraic reason that the two-row CAR construction can carry genuine compact color actions where a one-row smooth cutoff cannot.

When \(O\) is locally implementable and the original source's constant vector action is genuine, one may write the implementer as

$$
\mathcal U_P(g)
=\mathcal U_O^*(U_{\mathrm s}(g)\otimes I)\mathcal U_O.
\tag{9}
$$

This gives the group law directly. For the center-neutral nonchiral source in this unit, \(U_{\mathrm s}(z)=I\), hence \(\mathcal U_P(z)=I\) as well. The smooth local matter-current moments of (8) can be evaluated on the ordinary collar workspace of [source-reclosure.md](source-reclosure.md). This supplies local estimates for the matter contribution; it is not an identification of a gauge-arc electric derivative.

## Required physical comparison

The split and doubled-copy operations may be useful factors in the two-cut construction. They do not eliminate the need to show that the complete compact generators, including the retained Haar derivative and source connection, coincide with the endpoint generators of the original gauge-electric algebra. Their center must then be compared with the actual cut-link N-ality in the same representation.

The precise available conclusion is therefore: local normality and split localization can supply true compact color actions, while a naive scalar current cutoff cannot; neither construction alone transports the induced winding character into physical electric flux. The missing relation is a Wilson–CAR and electric-connection identity, rather than another abstract local-implementation theorem.
