# Center-twisted canonical history

Date: 2026-11-15.

Status: the ordinary canonical gauge-history construction extends to an actual electric-center insertion. The radial endpoint is the center-translated alcove coordinate, the positive reference normalization is retained, and the seam is the original nonliftable gauge transition combined with the same current frame. Proper-prefix and wall estimates remain available. This is a gauge-history statement for either periodic or antiperiodic spatial fermions; the relative Pfaffian orientation and mass insertion are supplied separately. The derivation awaits independent review.

## Calibrated endpoint

Use the spatial transport convention \(u(h)=e^{-ih}\) of interval-holonomy-diffusion.md. Define the affine alcove isometry \(\sigma_b\) by

$$
u(\sigma_b h)
=n_b z^b u(h)n_b^{-1},
\qquad z=e^{2\pi i/N},
\tag{1}
$$

where \(n_b\) is the fixed Weyl representative in the calibrated regular alcove chart. This equation fixes the sign of the twist label. The same \(b\) is the bare electric-center pullback \(U_b\) in the input. The relation to the revised center is

$$
U_b=z^{s_Nb}\mathsf C^b.
\tag{2}
$$

No new phase is included in (1). The Weyl/coroot representatives and their fiber implementers are the inherited ones. On an alcove wall the chart is understood through its original zero-capacity closure.

The scalar rotor generator and measure are

$$
\mathcal L_{\rm rad}
=\frac{g^2L}{2}J^{-1}\operatorname{div}(J\nabla),
\qquad \mu(dh)=J(h)dh.
\tag{3}
$$

They are invariant under \(\sigma_b\). If \(k_t(h,h')\) is its heat kernel, the positive bare gauge-reference normalization is

$$
Z_{b,T}^{\rm rad}
=\int_{\mathcal A} k_T(\sigma_bh,h)\,\mu(dh)>0.
\tag{4}
$$

This quantity is not replaced by \(Z_{0,T}^{\rm rad}\). Equivalently it is the pure Yang–Mills torus integral with the specified central multiplier in its commutator relation. The phase in (2) belongs to the represented electric insertion, not to the positive reference measure.

## The actual nonliftable seam

Put \(h_1=\sigma_bh_0\). In Hermitian notation define on the cut spatial interval

$$
r_b(x;h_0)
=e^{-ixh_1/L}n_b e^{ixh_0/L}.
\tag{5}
$$

Equation (1) gives

$$
r_b(0;h_0)=n_b,\qquad
r_b(L;h_0)=z^b n_b.
\tag{6}
$$

Thus \(r_b\) is a genuine PSU(\(N\)) gauge transition with the required center obstruction. Its derivatives in \(x,h_0\) are uniformly bounded on the compact alcove; no inverse wall denominator occurs in (5).

Let \(q_R(t,x)\) be the actual current-driven frame. Gauge closing with \(U_b\) imposes

$$
h_T=\sigma_bh_0,
\qquad
w_{b,R}(x)=q_R(T,x)\,r_b(x;h_0)\,t\,q_R(0,x)^{-1},
\qquad t\in T.
\tag{7}
$$

The residual variable \(t\) has normalized Haar measure on the stabilizer. This follows by the same finite endpoint Haar surgery as in rotor-loop-comparison.md: after recentering each closing vertex variable by its two endpoint frames, the interval transport equations have solution \(r_b(x_j;h_0)t\), and their product gives precisely (1). No current Brownian endpoint is pinned.

For an actual matter amplitude, (7) is implemented by the inherited coweight/winding lift and the original residual Gauss representation. Its spin transition is the supplied spatial spin and ordinary temporal antiperiodicity. It is not permissible to replace that implementer by the adjoint matrix alone: their difference contains the calibrated Fock phase and the parity of the chiral determinant line.

The finite current cutoff need not commute with center spectral flow. At finite cutoff the expression remains the trace with the bounded center insertion, not a sector-restricted heat trace. A chart crossing (7) transports the actual retained range. In an alcove Fourier chart this produces the prescribed bounded integer shifts of the root indices. It is not a fresh independent truncation. Their end-mode differences have the already proved vanishing hard tail, and the local projection/rough-lift estimates apply with those finitely shifted ranges.

## Exact positive reference law

The scalar twisted loop law has finite-dimensional density

$$
\frac1{Z_{b,T}^{\rm rad}}\,
\mu(dh_0)
\prod_{j=1}^n
k_{t_j-t_{j-1}}(h_{j-1},h_j)\mu(dh_j)\,
k_{T-t_n}(h_n,\sigma_bh_0),
\tag{8}
$$

together with the original independent current white noise and the residual Haar variable in (7). The current noise is not conditioned to close.

Relative to the stationary unconditioned rotor/current history, its restriction to a proper prefix \(0\leq s\leq T-\delta\) has the exact density

$$
\boxed{\qquad
\left.\frac{d\mathbb P_b}{d\mathbb P_{\rm st}}\right|_{\mathcal F_s}
=\frac{k_{T-s}(h_s,\sigma_bh_0)}{Z_{b,T}^{\rm rad}}.
\qquad}
\tag{9}
$$

Compact-group heat-kernel positivity and boundedness make (9) uniformly bounded for each fixed omitted duration \(\delta>0\), independently of the current cutoff. Consequently every proper-prefix probability or finite-moment estimate proved for the canonical current history transfers to this twisted law.

Cyclic re-rooting transports \(\sigma_b\), the nonliftable seam, and the cutoff range together. The scalar twisted rotor law is invariant under that operation because (3) commutes with \(\sigma_b\). At a finite current cutoff this statement is not an assertion that an untransported Fourier window is center invariant. The shifted range and the actual fiber seam remain in the recut amplitude.

The stationary wall estimate from rotor-loop-comparison.md and a finite proper-prefix cover therefore give

$$
\mathbb P_b\!\left(\min_{0\leq s\leq T}
\operatorname{dist}(h_s,\partial\mathcal A)\leq d\right)
\leq C_{N,g,L,T,b}\,d.
\tag{10}
$$

Thus the same polynomial wall localization used in the ordinary history is available.

## Local geometry and spin

The curvature drift cancellation, Volterra area calculation, adapted quadratic comparison, and rough axial lift are local statements on the actual current history. They do not depend on whether the external fermions are spatially Ramond or NS. Equations (9)–(10) transfer them to the twisted proper charts. Across the temporal seam, (5) is a smooth compact-parameter transition; the regular-gauge overlap theorem transports it with the shared approximants. The finite spectral-flow range discrepancy is retained as described after (7).

This constructs the canonical probability-level enhanced connection in the actual flux-\(b\) bundle. The gauge-invariant graph law has the heat-kernel plaquette weights with \(z^b\) on the closing relation. The calibrated spin lift is extra data carried by the same seam, not determined by its adjoint holonomy.

For periodic spatial and antiperiodic temporal fermions, the ordinary untwisted free two-dimensional Dirac operator is invertible: the temporal half-integer modes remove the spatial zero modes. Its real momentum-paired cutoff has even \(J\)-complex dimension. The ordinary positive Pfaffian orientation and rough probability construction therefore apply with this spin structure, retaining its Ramond free trace rather than substituting the NS character. In a primitive odd-flux component at even rank, the chiral dimension instead changes parity. Its inserted orientation is the separate statement of primitive-mass-pfaffian-sewing.md.

The result does not identify a rotated electric-sector projector, does not assert positivity of a general center-twined source, and does not remove the relative normalization between flux components. It supplies the actual positive gauge reference and the seam on which that inserted normalization can be fixed.
