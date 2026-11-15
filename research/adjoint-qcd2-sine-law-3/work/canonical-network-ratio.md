# Canonical ordinary source ratio and rotation

Date: 2026-11-15.

Status: a normalized comparison between the actual canonical massless source traces and the ordinary NSNS Euclidean network, initially on a nonempty weak-area interval. The completed current-driven curvature, its rough axial lift, the actual torus seam, and polynomial source variation now supply the comparison. The entire common cutoff normalization cancels before the limit; no source-relative normalization is changed. The calibrated smooth rotation then gives the ordinary canonical normalized rotation identity. For the fixed networks covered by the existing holomorphy theorem, that identity extends to all positive sizes. Center-twined, Ramond, and odd-mass-cap amplitudes are outside this result. The derivation awaits independent review.

## Object and statement

Fix \(N\geq2\), \(g>0\), an ordinary SU(\(N\)) bundle, and NS boundary conditions on both Euclidean cycles. Keep both fermion parities and every q-type identity multiplicity. Let \(\mathcal N\) be one of the finite neutral same-sign source networks and full bounded junctions admitted by [calibrated-spin-rotation.md](calibrated-spin-rotation.md). All heat segments have positive length, and source collars have fixed positive width.

Write \(Z_{\mathcal N}^{\rm can}(L,T)\) for its canonical temporal trace, and \(Z_1^{\rm can}(L,T)=\operatorname{Tr}e^{-T H_{\rm NS}(L)}\) for the ordinary trace. Let \(Z_{\mathcal N}^{\rm E}\) be the already constructed Euclidean amplitude in [weak-area-geometric-network.md](weak-area-geometric-network.md), with its actual full source, corners, and ordinary spin gluing. There is a nonempty weak-area domain, possibly smaller than the previously constructed geometric one, on which

$$
\boxed{\qquad
\frac{Z_{\mathcal N}^{\rm can}(L,T)}
{Z_1^{\rm can}(L,T)}
=
\frac{Z_{\mathcal N}^{\rm E}(L,T)}
{Z_1^{\rm E}(L,T)}.
\qquad}
\tag{1}
$$

The same comparison holds for a horizontal closure when its smooth functional is the calibrated rotation of such a temporal source. In particular, for the actual horizontal \(D_X^\dagger D_X\) and \(Y=X^\dagger\otimes_F X\),

$$
\boxed{\qquad
\frac{\operatorname{Tr}\!\left(D_X^\dagger D_Xe^{-T H_{\rm NS}(L)}\right)}
{\operatorname{Tr}e^{-T H_{\rm NS}(L)}}
=
\frac{\operatorname{Tr}e^{-L H_Y(T)}}
{\operatorname{Tr}e^{-L H_{\rm NS}(T)}}.
\qquad}
\tag{2}
$$

Equation (2) is first proved on the weak-area interval. Its extension is stated separately below. The \(Y\) in (2) is the same-sign full source identified in same-sign-network-source.md, not the mixed-induction mass-cup auxiliary source.

## Exact cutoff history

Let \(H_{\mathcal N,R}\) be the actual canonical current cutoff, with every soft mode retained. Use the full real linearization and its inherited connection from [current-control-bundle.md](current-control-bundle.md). The paired-real ordering agrees with the physical operator after the residual Gauss restriction; no nonexistent Cartan inverse is introduced.

The fixed-cutoff temporal theorem identifies the white-time history with its canonical heat evolution, including finite full junctions. Applying the ordinary rotor Feynman–Kac disintegration and the actual residual Gauss projection gives

$$
Z_{\mathcal N,R}^{\rm can}
=
Z_T^{\rm rad}\,e^{T C_R}\,
\mathbb E_{\rm loop}\,F_{\mathcal N}[A_R].
\tag{3}
$$

Here \(C_R\) denotes the common hard reference subtraction, with any prescribed deterministic convention included consistently. The scalar reference law is the radial rotor loop times the original independent current white noise. Its normalization \(Z_T^{\rm rad}\) is the one in [rotor-loop-comparison.md](rotor-loop-comparison.md). The residual compact variable is also averaged with its normalized Haar measure.

All holonomy-dependent finite terms remain inside the actual smooth-current functional \(F_{\mathcal N}\). In particular, (3) does not replace a holonomy potential by a constant. Free characters, branching multiplicities, junction matrices, and both parities remain inside \(F_{\mathcal N}\). No source-dependent free partition function divides it.

At finite \(R\), \(A_R\) may be defined by its canonical temporal smoothing limit. The pathwise trace envelope and the fixed-\(R\) theorem justify that limit. One may instead choose a common sufficiently fine temporal smoothing for each \(R\), for the finite collection of networks under consideration, with error at most \(R^{-2}\) in the relevant expectations and local geometric estimates. This is a diagonal realization of the established time-first limit. It changes neither the Hamiltonian nor the order of its limits.

Equation (3) holds with the same prefactor for the ordinary network:

$$
\frac{Z_{\mathcal N,R}^{\rm can}}{Z_{1,R}^{\rm can}}
=
\frac{\mathbb E_{\rm loop}F_{\mathcal N}[A_R]}
{\mathbb E_{\rm loop}F_1[A_R]}.
\tag{4}
$$

Every source-relative datum that could obstruct (4) is already fixed by the same-sign state-space unitary and the full-field source construction. The scalar measure and its electric metric are representation independent.

## The actual closing seam

Writing the endpoint current frame as \(q_R\), ordinary gauge closing imposes \(h_T=h_0\) and retains

$$
w_R(x)=q_R(T,x)\,t\,q_R(0,x)^{-1},
\qquad t\in T,
\tag{5}
$$

with normalized Haar measure on the residual stabilizer. This is exactly the represented residual-Gauss seam in (3). It does not condition the current Brownian noise to have zero endpoint.

At every finite cutoff, \(q_R(x)\) is a genuine smooth periodic SU(\(N\)) loop. Thus its action on the actual source and its full junctions is already defined. Gauge transport of a coupon uses that action and its adjoint; the spin collar and its parametrization travel with it. Passage to a rough limit is made through these smooth amplitudes and their local full-field variation estimate. No new representation of an arbitrary rough loop on the source Hilbert space is required.

The smooth same-sign sewing unitary identifies the temporal source and horizontal closure with their actual two-point normalization. The calibrated winding element is retained wherever it occurs in the collar. Restricting the present theorem to the ordinary bundle does not license rephasing this datum; it simply avoids constructing a new center-twisted probability law.

## Completed local gauge comparison

The following established results apply to the actual history in (3).

* [current-driven-curvature.md](current-driven-curvature.md) reconstructs temporal gauge and computes its diagonal contraction. The complete cotangent sum equals \(\nabla\log J\) and cancels the Haar-rotor drift. With the constant Cartan noise restored,
  \(F_R^{q_R}=g\,dM_R+b_Rdt\), \(dM_R=O_RP_RdW\), \(\|b_R\|_\infty=O(R^{-1})\).
* [volterra-current-area.md](volterra-current-area.md) retains the finite antisymmetric area contraction and proves that it tends to zero with the correct line-area weights.
* [current-axial-rough-lift.md](current-axial-rough-lift.md) proves same-noise convergence in the rough-additive topology, including both levels. It then applies the deterministic local Coulomb construction to these actual approximants.
* [adapted-current-enhancement.md](adapted-current-enhancement.md) identifies the transverse curvature polarization by ordered Itô integrals and a spatial trace estimate. Its mixed-cutoff calculation supplies the compensated interpolation. The deterministic orthogonal-rotation formula in rough-gauge-quadratic.md carries that enhancement to the nonlinear local Coulomb representative.
* [interval-holonomy-diffusion.md](interval-holonomy-diffusion.md) identifies the ordinary Yang–Mills law on every fixed rectangular graph. The rough lift supplies the compatible local geometric enhancement rather than assigning it from those graph distributions alone.
* [rotor-loop-comparison.md](rotor-loop-comparison.md) gives the exact bounded density on every proper cyclic time interval and the \(O(d)\) probability of approaching an alcove wall within distance \(d\).

These assertions use one coupled canonical history. In particular, the color frame is not conditioned on as an independent Gaussian rotation. On a regular rotor domain, all required comparison constants have polynomial dependence on inverse wall distance, by the exact compact-group parameter variation.

The limiting local curvature is the same white curvature with its canonical rough and quadratic enhancements. Under the bounded proper-prefix density, it has the corresponding conditioned Yang–Mills law. The graph closing fixes the global seam and holonomies. This identifies the ordinary enhanced gauge orbit with the one used by the geometric torus construction: on a proper cylinder it is the canonical white-curvature construction, and the heat-kernel closing disintegration is the same. There is no separate freely chosen local lift or endpoint probability law.

## Counterterm and comparison regulator

Choose one common geometric quadratic convention for source and ordinary amplitudes, and denote its deterministic cutoff subtraction by \(c_R\). Use the actual covariance-trace conversion in rough-gauge-quadratic.md and rough-gauge-sewing.md; random finite atlas and overlap terms remain in the enhanced quadratic functional, not in \(c_R\). Its growth has the form

$$
c_R\leq a\log R+C,
\qquad a=A_N g^2LT,
\tag{6}
$$

with the fixed current normalization understood. Every admitted source has the same \(a\), because its affine level is unchanged.

A concrete comparison sequence on the limiting white-curvature space is obtained by ordinary spatial projection of the same white martingale \(M\), followed by temporal smoothing. The canonical and reference martingale coefficients are respectively \(O_RP_R\) and \(P_RO\). Their first and ordered second kernels converge by the same adapted estimates. The cross diagonal can be controlled without independence. For a scalar positive order-\(-1\) reference multiplier \(b(D_x)\),

$$
\begin{aligned}
&\bigl\|b(D_x)^{1/2}(OP_R-P_RO)\bigr\|_{\mathcal S_2}^2\\
&\qquad
=\sum_k\|O_k\|_{\rm HS}^2
\sum_n b(n+k)
\bigl|1_{\{|n|\leq R\}}-1_{\{|n+k|\leq R\}}\bigr|^2\\
&\qquad
\leq C_sR^{-s}\log(2+R)\|O\|_{H^{s/2}}^2,
\qquad 0<s<\min(2\rho,1).
\end{aligned}
\tag{7}
$$

The frequency difference is supported at the two cutoff boundaries. For shifts at most \(R/2\), its weighted sum is \(O(|k|/R)\); for larger shifts it is \(O(\log R)\). This proves (7). A general smooth matrix order-\(-1\) kernel is controlled by its order-\(-1\) positive elliptic envelope and the matrix-symbol trace estimate. The replacement \(O_R-O\) costs its supremum convergence rate times \(\log R\).

Equation (7), the ordinary diagonal comparison, and polarization give the same finite reference for the mixed quadratic interpolation. Thus the canonical sequence and the ordinary smoothing of its limiting white curvature are compared on the same enhanced space, including cross terms. The old geometric endpoint repair and independent regular-gauge mollifier comparison can then be applied to the latter. This identifies the source limit with the existing Euclidean one, rather than merely constructing a second functional with the same first-level field law.

For normalized traces, no separate computation of \(TC_R-c_R\) is necessary. Multiplying numerator and denominator in (4) by \(e^{c_R}\) leaves (4) exact. This cancellation is valid already at finite cutoff, whether or not the common difference has yet been evaluated. It removes no source-dependent or field-dependent factor.

## Finite atlas and the source estimate

The remaining application of the existing source theorem has concrete inputs. On a bounded rough-additive stratum, use the common small squares and protected collars from rough-gauge-sewing.md. The number of charts, inverse widths, local solution bounds, and transition bounds are polynomial in that control. Consecutive canonical approximants and the comparison geometric approximants have the same smooth bundle origin. The near-identity cocycle correction therefore puts them in one fixed bundle before interpolation.

The full-field local Dirac estimate in local-source-amplitude.md applies on this fixed bundle. Puncture relocation changes only the auxiliary CAR chart; it leaves the represented current functional and actual coupon unchanged. On a sewing collar, use the original full-field chart and transport its actual boundary star isomorphism. A cyclic change of time origin transports the spin framing and the residual seam (5) together. Proper-prefix estimates therefore control seam-crossing charts as well as interior charts.

The completed field and quadratic comparisons give positive-rate estimates for that fixed-bundle interpolation. The compensated quadratic derivative is supplied by the mixed-cutoff theorem and (7), together with the deterministic nonlinear correction. All finite localization and gauge-cocycle terms stay inside the quadratic functional. Applying the existing finite-cover variation proof gives, for some finite \(M\) and positive \(\eta\),

$$
\mathbb E_{\rm loop}\!\left[
|W_{2R}^{\mathcal N}-W_R^{\mathcal N}|
\,1_{\{\min d(h)\geq d\}}\right]
\leq C_{\mathcal N}d^{-M}R^{a-\eta},
\qquad
W_R^{\mathcal N}=e^{c_R}F_{\mathcal N}[A_R].
\tag{8}
$$

The same estimate compares the canonical sequence with the geometric reference sequence just specified. To see why no all-moment wall assumption is hidden in (8), first fix \(d>0\). The rough-additive and quadratic controls have all finite moments with polynomial \(d^{-1}\) constants. The polynomial-grid and cutoff-stratum argument of rough-gauge-sewing.md then uses only finitely many of those moments. Its good-stratum variation and bad-stratum smooth envelope both retain a finite power of \(d^{-1}\). Reducing \(\eta\) once gives (8). The powers come from fixed regularity margins and a finite network; they do not require a uniform source gap or an inverse Dirac operator.

The smooth source envelope remains

$$
|W_R^{\mathcal N}|\leq C_{\mathcal N}R^a.
\tag{9}
$$

It also holds for the horizontal network by its exact smooth rotation to the admitted temporal source. Applying the latter's local variation after rotation controls its interpolation. No local Dirac equation is assumed for an arbitrary current-commuting horizontal operator.

On the complementary wall event, the exact \(O(d)\) loop bound and (9) give \(CR^ad\). Taking \(d=R^{-\theta}\) yields

$$
\mathbb E|W_{2R}^{\mathcal N}-W_R^{\mathcal N}|
\leq C_{\mathcal N}
\left(R^{a-\eta+M\theta}+R^{a-\theta}\right).
\tag{10}
$$

Both exponents are negative for

$$
a<\theta<\frac{\eta-a}{M}.
\tag{11}
$$

Thus \(a<\eta/(M+1)\), together with the existing geometric weak-area restrictions, supplies a nonempty sufficient domain. The dyadic sequence is Cauchy in \(L^1\), hence uniformly integrable. No independent integrability assertion remains in this ordinary-network assembly.

For fixed \(N,g,L\), the regularity exponents and polynomial powers can be selected once; geometric aspect ratio changes their finite constants but not their cutoff powers. Since \(a=A_Ng^2LT\), there is consequently a nonempty interval \(0<T<T_0\) on which this proof applies. No uniform bound on the constants as \(T\downarrow0\), and no uniformity in \(N\), is asserted.

## Identification of the ratio

The shared enhanced orbit and the cross-regulator source comparison prove, in that weak-area domain,

$$
e^{c_R}\mathbb E_{\rm loop}F_{\mathcal N}[A_R]
\longrightarrow Z_{\mathcal N}^{\rm E},
\qquad
e^{c_R}\mathbb E_{\rm loop}F_1[A_R]
\longrightarrow Z_1^{\rm E}>0,
\tag{12}
$$

up to the same deterministic geometric reference factor if a different common finite convention is retained. It cancels in the quotient.

The canonical renormalized trace-tail theorem independently gives

$$
Z_{\mathcal N,R}^{\rm can}\longrightarrow Z_{\mathcal N}^{\rm can},
\qquad
Z_{1,R}^{\rm can}\longrightarrow Z_1^{\rm can}>0.
\tag{13}
$$

Passing to the limit in the exact quotient (4), using (12)–(13), proves (1). This argument does not need an absolute source trace normalization match. In fact, once both ordinary limits in (12)–(13) are known, their quotient determines the limiting common absolute factor if desired.

Apply (1) also to the horizontal closure through its calibrated smooth rotation, and use the already established ordinary Euclidean network rotation. This proves (2) on the stated weak-area interval. Its source identification is the actual same-sign one, including full summand projectors and q-type multiplicities.

## Continuation and scope

For fixed \(g,L>0\), the horizontal operator \(D_X^\dagger D_X\) is bounded and fixed under the unit-circle identification. The temporal source Hilbert space, grading, connection, and full junction data satisfy the hypotheses of [weak-area-continuation.md](weak-area-continuation.md). Its four traces in the cross-multiplied version of (2) are holomorphic in the right half-plane of the exchanged time/circumference variable. They agree on the nonempty real interval just constructed. The identity theorem and positivity of the ordinary real-time denominators therefore extend (2) to every \(T>0\).

The same extension holds for a fixed finite network when its insertion fractions, positive heat segments, source objects, and collars are transported by the analytic unit-circle convention of that theorem. It is not asserted for a family in which these data change discontinuously. Nor does the continuation construct an all-area integrable Euclidean source functional; it continues the canonical identity.

The result is ordinary NSNS rotation and normalized source comparison. It does not identify a center-Fourier projection with a positive rotated projector, construct an odd-index cap amplitude, or convert the original Ramond spectral problem into NSNS without its spin sewing. It does not select the minimizing source-ground branch or show that the neutral mass amplitude is nonzero. Those remain dynamical requirements of the sine-law proposition.
