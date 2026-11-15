# Spatial projection of a rotated current noise

Date: 2026-11-15.

Status: a quantitative comparison of two spatial cutoff placements on one coupled white-noise space. The rotation may depend on an independent rotor path and need have no temporal regularity, but it must be uniformly smooth in the spatial coordinate. The regular field and its centered quadratic enhancement have the same limit, and the recut introduces no finite scalar anomaly. A transported omitted Cartan mode remains explicit. This is a local analytic input to canonical-history matching; it does not identify the global torus history law or supply its rotor completion.

## Common noise and two cutoff placements

Work on a fixed auxiliary two-torus with coordinates \((t,x)\), and let \(\xi\) be real white noise with values in a finite-dimensional Euclidean color space. Let \(P_R\) be the orthogonal projection onto spatial Fourier modes \(|n|\leq R\), acting as the identity in time. A harmless smoothing of the spatial cutoff is also possible, but the statement below includes the sharp projection.

Let \(O(t,x)\) be orthogonal. Initially it is deterministic, merely measurable in \(t\), and smooth and periodic in \(x\), with uniform bounds on the spatial derivatives used below. All conclusions are consequently valid conditionally when \(O\) depends on an auxiliary variable independent of \(\xi\), such as a specified independent rotor path. No conditioning on a functional of the same current noise is used.

Let \(L\) be a fixed classical operator of order \(-1\), with its low-frequency prescription included. Let \(\chi\) be a protected smooth cutoff, and let \(\Pi\) be the self-adjoint polarization operator used in [rough-gauge-quadratic.md](rough-gauge-quadratic.md). Set

$$
Q(z)=\frac12\langle\chi z,\Pi\chi z\rangle,
\qquad A=L^*\chi\Pi\chi L.
\tag{1}
$$

The operator \(A\) has order \(-2\) and color-scalar principal symbol. Its lower-order terms, including finite geometry and spin corrections, are retained. Define

$$
z_R^{\mathrm c}=L O P_R\xi,
\qquad z_R^{\mathrm a}=L P_R O\xi,
\qquad z=L O\xi.
\tag{2}
$$

Thus the first regulator cuts the current before the spatial gauge rotation, while the second recuts the rotated noise. They are not asserted equal at finite \(R\). They are coupled using the same noise and the same rotation.

For every \(0<\kappa<1\), \(0<\eta<\kappa\), and finite \(p\),

$$
\|z_R^{\mathrm c}-z\|_{L^p(C^{-\kappa})}
+\|z_R^{\mathrm a}-z\|_{L^p(C^{-\kappa})}
\leq C_{p,\kappa,\eta,O}R^{-\eta}.
\tag{3}
$$

The constant depends on finitely many uniform spatial derivatives of \(O\), and not on its temporal modulus of continuity.

To prove this, apply a two-dimensional Littlewood–Paley block \(\Delta_j\). For the first error its conditional variance at an observation point is the squared \(L^2\) norm of

$$
(1-P_R)O^*L^*\Delta_j^*\delta_{(t,x)}.
$$

Spatial differentiation of this kernel costs \(2^j\) on the elliptic kernel and only the uniform spatial derivative bound on \(O\). For any fixed \(0<s<1\), the variance is therefore bounded by

$$
C_s\min\{1,R^{-2s}2^{2js}\}.
\tag{4}
$$

The same estimate for the second error follows directly from orthogonality of \(O\). Gaussian moments, spatial-temporal Bernstein on the output block, and summation with weight \(2^{-j\kappa}\) prove (3): take an auxiliary moment exponent \(q\) large enough that \(\kappa-2/q>\eta\), then choose \(s>\kappa-2/q\). No time derivative falls on \(O\).

## The centered quadratic limit

At finite spatial cutoff the two quadratic forms in (1) are well-defined: temporal frequencies have the summable order \(-2\) tail. Their white-noise kernels are

$$
K_R^{\mathrm c}=P_R O^*A O P_R,
\qquad K_R^{\mathrm a}=O^*P_R A P_R O,
\qquad K=O^*A O.
\tag{5}
$$

Every \(K\) is Hilbert–Schmidt. For \(0<s<1\),

$$
\||D_x|^s A\|_{\mathcal S_2}<\infty,
\qquad
\||D_x|^s O^*A O\|_{\mathcal S_2}
\leq C_{s,O}\|\langle D_x\rangle^s A\|_{\mathcal S_2}.
\tag{6}
$$

Indeed, an order \(-2+s\) operator is Hilbert–Schmidt in two dimensions for \(s<1\), and multiplication by the spatially smooth \(O\) is bounded on the corresponding anisotropic spatial Sobolev space. The same argument applies to the adjoint. Hence

$$
\|K_R^{\mathrm c}-K\|_{\mathcal S_2}
+\|K_R^{\mathrm a}-K\|_{\mathcal S_2}
\leq C_{s,O}R^{-s}.
\tag{7}
$$

Conditional Gaussian second-chaos isometry and hypercontractivity now give

$$
\left\|
\bigl(Q(z_R^{\mathrm c})-\mathbb E_\xi Q(z_R^{\mathrm c})\bigr)
-\bigl(Q(z_R^{\mathrm a})-\mathbb E_\xi Q(z_R^{\mathrm a})\bigr)
\right\|_{L^p_\xi}
\leq C_{p,s,O}R^{-s}.
\tag{8}
$$

Both centered sequences converge to the same quadratic Wiener functional with kernel \(K/2\). Thus the comparison includes the critical enhancement, not just convergence of the underlying negative-regularity field.

## The mean has no recutting anomaly

For the second regulator, orthogonality gives

$$
c_R:=\mathbb E_\xi Q(z_R^{\mathrm a})
=\frac12\operatorname{Tr}(P_R A P_R),
\tag{9}
$$

independent of \(O\). The difference of the means is

$$
2\bigl(\mathbb E_\xi Q(z_R^{\mathrm c})-c_R\bigr)
=\operatorname{Tr}\bigl[P_R(O^*A O-A)P_R\bigr].
\tag{10}
$$

This trace has a useful one-dimensional description that avoids imposing temporal derivatives on \(O\). Restrict the integral kernel of \(A\) to equal times. The resulting spatial operator \(B_t\), with kernel \(A(t,x;t,y)\), has order \(-1\): in a local symbol realization it is obtained by integrating the order \(-2\) symbol over the temporal frequency. Its principal symbol is color scalar. Consequently

$$
D_t=O_t^*B_t O_t-B_t
\tag{11}
$$

has spatial order \(-2\), uniformly in \(t\), and is trace class. Its trace is zero. One way to see this without invoking a trace of \(B_t\) itself is to inspect its kernel: the scalar logarithmic singularity is multiplied by \(O_t(x)^*O_t(y)-I=O(|x-y|)\), which vanishes on the diagonal. The remaining continuous diagonal is changed by a finite-dimensional orthogonal conjugation, which preserves its color trace.

Using \(\operatorname{Tr}D_t=0\) in (10), the spatial Fourier diagonal of an order \(-2\) operator gives

$$
\left|\mathbb E_\xi Q(z_R^{\mathrm c})-c_R\right|
\leq C_O R^{-1}.
\tag{12}
$$

All lower-order terms of \(A\) are retained in this argument. Combining (8) and (12), the same subtraction \(c_R\) works for both regulators, and

$$
\boxed{\quad
Q(z_R^{\mathrm c})-c_R
\quad\text{and}\quad
Q(z_R^{\mathrm a})-c_R
\text{ converge to the same limit in every finite }L^p.
\quad}
\tag{13}
$$

Their difference is \(O(R^{-s})\) for every \(s<1\). The mean comparison is specific to recutting the same orthogonally rotated noise. It does not equate unrelated finite reference normalizations or remove a physical zero-mode contribution.

## The omitted Cartan direction

The canonical nonzero-current range of [white-current-frame.md](white-current-frame.md) excludes the constant Cartan kernel. Let \(P_0\) be that fixed finite-rank spatial projection in the calibrated current frame, and set \(Q_0=I-P_0\). Assume \(P_0P_R=P_0\), as holds after the fixed low modes have been included. The appropriate comparison is

$$
z_{R,0}^{\mathrm c}=L O(P_R-P_0)\xi,
\qquad
z_{R,0}^{\mathrm a}=L P_R OQ_0\xi.
\tag{14}
$$

Both converge to \(L OQ_0\xi\). Equations (3), (7), and (8) remain valid after the corresponding \(Q_0\) compressions. The covariance of the limiting rotated noise is \(OQ_0O^*\), not the identity.

The matched mean of the second regulator is now

$$
c_{R,0}(O)=c_R-b_R(O),
\qquad
b_R(O)=\frac12\operatorname{Tr}
\bigl[P_0O^*P_R A P_R OP_0\bigr].
\tag{15}
$$

The finite quantity \(b_R(O)\) converges to

$$
b(O)=\frac12\operatorname{Tr}\bigl[P_0O^*A OP_0\bigr].
\tag{16}
$$

The trace is finite because the input has finitely many smooth spatial modes and the temporal order is \(-2\). Uniform spatial smoothness of \(O\) controls its additional Fourier tails. More explicitly, the first mean in (14) is exactly \(\mathbb E_\xi Q(z_R^{\mathrm c})-b(O)\), since \(P_RP_0=P_0\). Its difference from (15) is therefore the sum of the vanishing mean difference (12) and \(b_R(O)-b(O)\). The latter is a finite-mode spatial Fourier tail and decays with every fixed power permitted by the spatial smoothness bounds. The precise finite term (16) must be retained until the rotor supplies the omitted direction. It need not be independent of the rotor path.

Thus a change of spatial cutoff range is a controlled ultraviolet operation, while filling the omitted Cartan direction is a separate physical operation. The former cannot justify the latter.

## Application boundary

The constant-Cartan to axial transition on a protected interior spatial chart is smooth in \(x\), uniformly for \(h\) in the compact alcove. Its temporal dependence may be as rough as the rotor path. The local comparison above therefore applies after the actual transition and cutoff placements have been realized on the same noise space with the stated conditional independence. Uniform bounds permit averaging over that independent rotor path; a subsequent density with an established finite Hölder-conjugate moment is also allowed.

Globally, \(\exp(-xh(t)/L)\) changes the spatial boundary condition. It is not a periodic gauge multiplier on the original circle. A protected-chart extension, or the actual twisted bundle with its seam and corner data, must be used. No periodic extension is silently identified with that global transition. Likewise, a gauge rotation built from the same current noise requires the coupled stochastic commutator analysis of [brownian-rotation-commutator.md](brownian-rotation-commutator.md), rather than conditioning on it as if it were independent.

This note removes a local spatial-recutting ambiguity, including its critical quadratic product. It leaves the joint rotor/current lift, transported Cartan zero mode, torus endpoint conditioning, and actual source/corner sewing as requirements for a canonical normalized-source ratio identity.
