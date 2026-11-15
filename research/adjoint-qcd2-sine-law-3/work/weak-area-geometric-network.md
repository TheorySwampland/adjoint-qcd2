# A weak-area geometric network identity

Status: an integrated rotation identity for the constructed continuum Yang–Mills network in its common weak-area domain. It uses the actual same-sign source, the calibrated smooth spin sewing, the enhanced gauge-orbit comparison and the global source \(L^p\) estimate. The ordinary denominator is strictly positive, so the normalized geometric source ratio is defined. The subsequent [canonical network comparison](canonical-network-ratio.md), dated 2026-11-15, supplies the ordinary NSNS canonical ratio matching and its stated continuation. Center-twisted, Ramond, and odd-cap extensions remain outside that comparison.

## Fixed continuum law and source

Work first on the ordinary SU(\(N\)) bundle over an oriented flat NSNS torus of circumferences \((L,T)\). Let \(\mu_{L,T,g}\) be the normalized continuum Yang–Mills law realized by the coupled atlas in [torus-axial-atlas.md](torus-axial-atlas.md). Its endpoint repair preserves the exact boundary holonomies on one probability space. The law is the specified continuum law throughout; it is not relabelled as a finite canonical current-cutoff law.

Choose an actual same-sign source \(Y=X^\dagger\otimes_F X\), or a finite network of the same-sign words and full reducing junctions covered by [calibrated-spin-rotation.md](calibrated-spin-rotation.md). Denote its unnormalized smooth matter amplitude by \(F_{\mathcal N}[A]\). Free character factors, ordinary q-type multiplicity, the represented junction matrices and the parametrized spin collars are included in \(F\). In particular, it is not divided by a source-dependent free partition function.

For an admitted smooth coupled gauge approximation \(A_\varepsilon\), put

\[
Z_{\mathcal N,\varepsilon}^{\rm E}(L,T)
=\mathbb E_{\mu_{L,T,g}}
\left[e^{c_{\rm ref,\varepsilon}}F_{\mathcal N}[A_\varepsilon]\right].
\tag{1}
\]

Use the common rotation-symmetric quadratic reference of the gauge construction, including its specified finite covariance-trace terms. Its leading logarithmic coefficient is the same for every source because the current level is unchanged. The global source estimate in [local-source-amplitude.md](local-source-amplitude.md), together with the quantitative cutoff-stratum construction in [rough-gauge-sewing.md](rough-gauge-sewing.md), gives a finite limit of (1) when \(a<\eta\). Here \(a\) is the coefficient in the reference bound \(c_{\rm ref,\varepsilon}\leq a\log\varepsilon^{-1}+C\), and \(\eta>0\) is the supplied comparison rate. At fixed rank, \(a\) is proportional to \(g^2LT\).

## Enhanced gauge-orbit comparison

The limit must retain the quadratic enhancement, not merely the distributional connection. For two regular representatives related by an admitted gauge transition \(h\), the independent-mollifier comparison in rough-gauge-sewing.md gives

\[
(A_\varepsilon)^{h_\varepsilon}
-\rho_\varepsilon(A^h)
\longrightarrow0\quad\text{in }C^r,
\qquad \kappa<r<1-2\kappa,
\tag{2}
\]

with a positive rate on the controlled strata. The same note supplies the finite quadratic gauge cocycle and its compatible overlap law. Apply the actual source variation theorem to (2), in the transported collar and fixed-bundle charts. Smooth vector gauge covariance cancels pure-gauge variations of the **complete** amplitude. The quadratic term and the remainder are not separately declared gauge invariant.

The polynomial-stratum argument then makes the renormalized amplitude difference tend to zero in \(L^1\), provided

\[
a<\min(\eta,\rho),
\tag{3}
\]

where \(\rho>0\) is a common gauge/mollifier comparison rate. Mixed quadratic enhancements give the corresponding comparison between the admitted approximation families. Thus the limit in (1) descends to the enhanced regular gauge orbit with its fixed subtraction convention. This statement does not assert continuity under an arbitrary weak convergence of gauge fields with no enhancement control.

All finite boundary insertions use the same normal sewing collar as the smooth theorem. The local source CAR chart can be chosen with its puncture outside a larger interval, and its nested Dirac cutoffs strictly inside that collar. Its actual center or spin seam is the transported boundary star isomorphism. No old fixed-time adjoint is held unchanged during rotation.

## Rotation before and after the limit

Let \(\mathcal R\) exchange the two cycles and rotate the connection as a one-form, while transporting the spin frame, source corner and parametrized collars. For every smooth approximant, the calibrated spin theorem gives

\[
F_{\mathcal N}[A_\varepsilon]
=F_{\mathcal R\mathcal N}[\mathcal R A_\varepsilon].
\tag{4}
\]

The reference scalar is symmetric under the same exchange. The pure Yang–Mills law is invariant under the corresponding isometry of the two flat tori. The enhancement is transported with the field, and the comparison above identifies a rotated atlas with the admitted atlas in the other orientation. Uniform integrability permits passage to the expectation and the cutoff limit in (4). Hence

\[
\boxed{\qquad
Z_{\mathcal N}^{\rm E}(L,T)
=Z_{\mathcal R\mathcal N}^{\rm E}(T,L),
\qquad a<\min(\eta,\rho).
\qquad}
\tag{5}
\]

For a horizontal annular insertion \(D_X^\dagger D_X\), its rotated object is the actual source \(X^\dagger\otimes_F X\) identified in [same-sign-network-source.md](same-sign-network-source.md). Equation (5) uses that full field identification, not a replacement by an object with the same current character.

The ordinary uninserted amplitude is nonnegative by [massless-pfaffian-orientation.md](massless-pfaffian-orientation.md). The positive-denominator argument in rough-gauge-sewing.md also proves

\[
0<Z_1^{\rm E}(L,T)<\infty
\tag{6}
\]

in the common weak-area domain. Its positive-probability event lies near a small smooth connection with regular boundary holonomies and \(\|K(A)\|<1\); the finite enhanced quadratic factor does not destroy strict positivity there. This is a statement about an ordinary torus denominator, not positivity of every inserted source amplitude.

Dividing (5) by the ordinary case gives the normalized geometric identity

\[
\boxed{\qquad
\frac{Z_{\mathcal N}^{\rm E}(L,T)}{Z_1^{\rm E}(L,T)}
=\frac{Z_{\mathcal R\mathcal N}^{\rm E}(T,L)}
{Z_1^{\rm E}(T,L)}.
\qquad}
\tag{7}
\]

Any finite scalar common to the source and ordinary amplitude in one geometry cancels in (7). Therefore a later canonical comparison for this ratio need not first identify an absolute finite vacuum scalar across transfer directions. A source-dependent normalization, a different measure, or a nonscalar change does not cancel.

## Canonical and twisted boundary

The fixed-spatial-cutoff theorem in [fixed-current-time-limit.md](fixed-current-time-limit.md) concerns another specified family: smooth temporal controls in the canonical current frame. The [white-current frame theorem](white-current-frame.md) allows the stated fiber-current frame changes and identifies the calibrated curvature polar rephasing. It does not identify every complete-axial torus approximation with that family, recover an omitted rotor mode, or prove a joint spatial/temporal limit.

Consequently neither (5) nor (7) is yet the canonical relation

\[
\frac{\operatorname{Tr}(D_X^\dagger D_X e^{-T H(L)})}
{\operatorname{Tr}e^{-T H(L)}}
\stackrel{?}{=}
\frac{\operatorname{Tr}e^{-L H_{X^\dagger X}(T)}}
{\operatorname{Tr}e^{-L H(T)}}.
\tag{8}
\]

The missing comparison is the actual gauge-history/curvature law and enhanced normalization, allowing a common scalar in each ratio. Once (8) is established on a nonempty weak-area interval, [weak-area-continuation.md](weak-area-continuation.md) extends the cross-multiplied canonical trace identity to every positive aspect ratio at fixed coupling.

Equation (5) is asserted above for the ordinary torus law and the admitted neutral network. A center-twisted extension requires its actual bundle law and lift to be among the jointly controlled data. The smooth theorem and local source estimate retain a specified center seam, but that fact alone does not construct every global twisted law. If such a component is supplied, the same proof applies componentwise; the electric-sector Fourier sum is then taken with the rotated twists. It is never replaced by the same untwisted sector projector.

The geometric identity does not select bulk minimizing phases, remove intermediate source-support return, or prove a nonzero mass coefficient. Those remain the dynamical parts of the original proposition.
