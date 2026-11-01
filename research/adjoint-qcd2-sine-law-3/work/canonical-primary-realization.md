# Physical realization of the canonical primary pairing

Status: a physical realization theorem for the canonical primary affinity of the limiting anchored chiral state. The proper-block coefficient channel and right-only absorption now identify its target affinity with the actual gauge-conditioned mass Gram of positive ordinary tangent amplitudes. A nonzero canonical affinity for one compact primary packet therefore proves neutral nonvanishing. Conversely, a zero neutral mass minimum forces an exact global primary-detecting support in every such lifted chiral state. This is stronger than a vanishing finite-circle Gram density, but the exclusion of that support remains dynamical. No positive coefficient or sine equality is claimed. The derivation awaits independent review.

## Physical block and its coefficient state

Let \(\omega\) be a translation-invariant neutral tangent state, on the inherited physical test algebra and its bounded local field extension. Use the actual lift from [anchored-coefficient-algebra.md](anchored-coefficient-algebra.md),

\[
\varphi=\varphi_\omega^{\rm anc}
\quad\text{on}\quad
\mathfrak C=\operatorname{CAR}\bigl(L^2(\mathbb R;\mathfrak{su}(N))_{\mathbb R}\bigr).
\tag{1}
\]

Both parity and residual anchor color are averaged as in that construction. This is the actual proper-interval coefficient state of \(\omega\), not a chosen purification or a state conditioned on a separately retained circle holonomy.

At fixed block circumference \(R\), [proper-block-extraction.md](proper-block-extraction.md) supplies a unital CP map from the target coefficient algebra to a finite proper interval of \(\mathfrak C\), after taking expectation in the fixed independent auxiliary and Haar bridges:

\[
T_R:\mathfrak D_R\longrightarrow\mathfrak C(I_R),
\qquad
\eta_R=\varphi T_R,
\qquad
T_R(\iota_R(a))=a
\quad(a\in\mathfrak C(I_R^0)).
\tag{2}
\]

The retained cores \(I_R^0\) exhaust the line. The target algebra includes its actual gauge-coordinate multiplication and cut-circle left CAR. The exact bridge identity removes the complementary input arc and original circle holonomy from (2). Right-only source absorption preserves this entire target left coefficient state.

Let \(\sigma_R\) be the resulting ordinary physical block density. The fixed-block many-output estimate gives

\[
\operatorname{Tr}(H_{0,R}^{\rm loc}\sigma_R)
\leq e_*R+C,
\tag{3}
\]

after the input circumference limit at fixed \(R\). Its construction and the shared scalar convention are those of [chiral-absorption.md](chiral-absorption.md). The finite-circle compactness in the inherited extraction theorem supplies an actual trace-class density, rather than only a singular functional on its bounded local subalgebra.

Write a physical amplitude decomposition of this density as \(\{Z_j(A)\}\), with probabilities included in the amplitudes, and define

\[
\rho_R(A)=\sum_jZ_j(A)Z_j(A)^*,
\qquad X_R(A)=\sqrt{\rho_R(A)}.
\tag{4}
\]

The normalized Clifford trace and the actual Haar measure are retained. The one-sided canonicalization theorem proves that \(X_R\) is an ordinary positive neutral physical amplitude and

\[
0\leq h_R[X_R]
\leq2\bigl[\operatorname{Tr}(H_{0,R}^{\rm loc}\sigma_R)-E_*(R)\bigr]
=o(R).
\tag{5}
\]

Here (3) and \(E_*(R)/R\to e_*\) are sufficient; a bounded finite-size ground-energy correction is not assumed. The state in (2) is precisely the left coefficient marginal with density (4).

## The target affinity is the physical conditioned Gram

There is no additional purification identification to assume on the finite target. The coefficient marginal is normal on the represented algebra of gauge multiplication and bounded left operators. In a measurable gauge frame this algebra has the direct-integral form

\[
\mathcal N_R=\int_G^\oplus\mathcal B_{\chi,A}\,d\mu(A),
\qquad
\eta_R(a)=\int_G\operatorname{Tr}_\tau\bigl(\rho_R(A)a(A)\bigr)\,d\mu(A).
\tag{6}
\]

The fiber is the represented one-chiral type-I algebra, with both Clifford summands retained when necessary. The same formula in a radial chart includes its Haar Jacobian and bundle transitions. No global trivialization of the associated Fock bundle is required.

The canonical standard form of (6) is the direct integral of the Hilbert–Schmidt standard forms. Its positive state vector is exactly \(\rho_R(A)^{1/2}\). Both \(\eta_R\) and its conjugate by a bounded target field belong to this normal folium. Hence their intrinsic standard-form affinity on \(\mathfrak D_R\) is the affinity computed in (6). Passing to the normal representation does not add or discard a central component of either state.

For a real normalized primary packet \(U=\sqrt2\,\psi_L(f)\) in a fixed core, let \(U_R=\iota_R(U)\). It is Hermitian and unitary. Functional calculus gives

\[
\sqrt{U_R\rho_RU_R}=U_RX_RU_R.
\]

Consequently

\[
\boxed{\quad
\Gamma_{\eta_R}(U_R)
=\int_G\operatorname{Tr}_\tau
\bigl(X_R(A)U_R(A)X_R(A)U_R(A)\bigr)\,d\mu(A).
\quad}
\tag{7}
\]

The state \(\eta_R\) is parity invariant: the input lift, auxiliary, extraction, and right absorption all preserve grading. Thus \(\alpha(X_R)=X_R\). With the Klein phase in [chiral-reflection-pairing.md](chiral-reflection-pairing.md), the right side of (7) is exactly the physical primary reflection diagonal of \(X_R\). It is the positive term used by the mass Gram witness, with its existing fixed normalization.

An individual anchored color field is not declared gauge invariant. Equation (7) is computed in the actual coefficient field algebra; summing its color components gives the physical gauge-invariant pairing. The target gauge coordinate is conditioned before integration throughout (6)–(7). Replacing \(\rho_R(A)\) by its gauge average would compute a different affinity.

## Actual canonical limit

The retained unitary in (2) belongs to the multiplicative domain of \(T_R\), so

\[
(\varphi\circ\operatorname{Ad}U)T_R
=\eta_R\circ\operatorname{Ad}U_R.
\]

The monotone squeeze of [canonical-joining-comparison.md](canonical-joining-comparison.md) therefore applies to the same input state at every block size:

\[
\boxed{\qquad
\Gamma_\varphi(U)
\leq\Gamma_{\eta_R}(U_R)
\leq\Gamma_{\varphi|\mathfrak C(I_R^0)}(U),
\qquad
\Gamma_{\eta_R}(U_R)\longrightarrow\Gamma_\varphi(U).
\qquad}
\tag{8}
\]

Its upper endpoint converges because compactly supported test functions exhaust the anchored CAR algebra in norm. This is the proper-block algebra proved in (1)–(2); no omitted full-circle holonomy has been adjoined to that algebra.

Equations (5), (7), and (8) realize the canonical primary pairing by actual ordinary tangent amplitudes. A bounded-unitary argument also extends the result to the full bounded chiral reflection form, without assuming a thermodynamic commutant-duality theorem.

## Extension to bounded chiral pairs

The squeeze uses only unitarity and the retained multiplicative-domain identity. It therefore holds for every bounded retained unitary, including \(e^{itA}\) for a fixed bounded Hermitian chiral coefficient \(A\). Write \(q_R\) for the conditioned canonical form of \(X_R\), and \(q_\varphi\) for the canonical standard-form pairing of \(\varphi\).

For any state and bounded Hermitian \(A\), the norm-convergent exponential series gives

\[
\Gamma_\varphi(e^{itA})
=1-t^2\bigl[\varphi(A^2)-q_\varphi(A,A)\bigr]
+O\bigl(t^4\|A\|^4\bigr).
\tag{8a}
\]

The remainder is uniform over normalized states for \(|t|\|A\|\leq1\). The same expansion holds for \(\eta_R\) and its embedded coefficient. The odd powers vanish because the diagonal canonical pairing of \(e^{itA}\) is unchanged by \(t\mapsto-t\). The retained marginal makes the two \(A^2\) expectations identical. Applying (8) at each fixed \(t\), then letting \(t\to0\), proves

\[
q_R(\iota_R(A),\iota_R(A))\longrightarrow q_\varphi(A,A).
\tag{8b}
\]

Canonical pairings of two Hermitian coefficients are real and symmetric: their symmetric standard-form embeddings are fixed by the modular conjugation. Real polarization, followed by complex linearity, consequently gives

\[
\boxed{\qquad
q_R(\iota_R(A),\iota_R(B))\longrightarrow q_\varphi(A,B)
\quad(A,B\text{ bounded anchored CAR coefficients}).
\qquad}
\tag{8c}
\]

The physical Klein phases are applied separately to the homogeneous parity components. Cross-parity terms vanish in both forms. Simultaneous anchor-color averaging leaves (8c) unchanged because \(\varphi\) is color invariant; it turns the paired tests into physical bounded observables.

There is a controlled local-normal extension. For either canonical pairing,

\[
q(a,a)\leq\tfrac12\varphi(a^*a+aa^*).
\tag{8d}
\]

On a fixed retained local algebra the marginal is exactly \(\varphi\). Bounded strong-star approximation of a local current unitary or spectral function therefore has an error in (8d) that is uniform in \(R\). The inherited local normality extends (8c) to those operators. For a Hermitian smooth current packet with \(\varphi(J^2)<\infty\), spectral truncation and (8d) give the same conclusion for its quadratic pairing. The local current-variance theorem supplies this finite second moment. No inverse-density estimate is used.

Translation averaging can retain this joining. At any fixed distance \(r\) from the collars, the upper endpoint in (8) is bounded by the same translated core-restriction affinity, using (9) below. The collar fraction is \(O(r/R)\). First let \(R\to\infty\) at fixed \(r\), then let \(r\to\infty\), and use (8a)–(8d). A physical tangent cluster point thus realizes the canonical bounded chiral joining and its controlled current pairings. This does not identify untested off-diagonal gauge kernels or assert equality of the physical right algebra with the entire left commutant. Those are separate representation statements.

## Translation and an extensive witness

The anchored state \(\varphi\) is translation invariant. To see this without treating the anchor as a physical defect, first average a CAR polynomial over its global anchor color and parity. Translating its physical dressed representative moves both the fields and the anchor. Reanchoring to the original point conjugates every dressed field by the same open Wilson matrix. The invariant color contraction is unchanged pointwise, even when that matrix is a gauge-coordinate operator. Translation invariance of \(\omega\) then gives

\[
\varphi(\tau_x a)=\varphi(a),\qquad
\Gamma_\varphi(\tau_xU)=\Gamma_\varphi(U).
\tag{9}
\]

Suppose one smooth packet of fixed width \(\ell\) has

\[
c:=\Gamma_\varphi(U)>0.
\tag{10}
\]

Choose \(M_R\geq c_1R/\ell-O(1)\) disjoint translates inside the retained block core. Their real one-particle profiles are orthonormal. Equations (8)–(9) give the same lower bound \(c\) for each actual output packet at every sufficiently large block size; no uniform rate of convergence in (8) is needed.

The fixed-band argument in [primary-refresh-energy.md](primary-refresh-energy.md) now applies to this family. Smooth packet tails are uniformly small in the physical covariant momentum cutoff. Choose one band \(Q\), depending on \(c\) and the fixed packet shape but not on \(R\), so that its projection retains a fixed fraction of each Gram. Bessel's inequality for the projected orthonormal profiles and positivity of the one-particle Gram form give

\[
\boxed{\qquad
\liminf_{R\to\infty}\frac{\Gamma_{Q,R}(X_R)}R
\geq b_{N,f}\frac c\ell>0.
\qquad}
\tag{11}
\]

The coefficient \(b_{N,f}>0\) only records the established field normalization and packet placement. Color averaging retains a positive witness; residual SU(\(N\)) invariance can also be used to equate the color-diagonal pairings. Translation averaging of the squared positive amplitude does not raise the massless energy and does not decrease the integrated positive Gram. If scalar-current amplitudes are desired, the inherited all-rank scalar reduction retains at least the fixed factor \(1/(N-1)\).

The physical tangent mass-source theorem therefore proves

\[
\boxed{\qquad
\Gamma_{\varphi_\omega^{\rm anc}}(U)>0
\quad\Longrightarrow\quad \beta_0<0.
\qquad}
\tag{12}
\]

This establishes neutral nonvanishing from a canonical primary overlap. It does not establish a positive difference \(\beta_k-\beta_0\) in any charged sector.

## Zero response forces an exact global primary code

Take the contrapositive of (12). If \(\beta_0=0\), then every anchored lift of a translation-invariant neutral tangent state obeys

\[
\Gamma_\varphi(U)=0
\quad\text{for every compact normalized real primary packet }U.
\tag{13}
\]

Let \(s_\varphi\in\mathfrak C^{**}\) be its state support. In the common standard form the state is faithful on its support corner. The canonical quadratic pairing is injective on that corner, so

\[
\Gamma_\varphi(U)=0
\quad\Longleftrightarrow\quad s_\varphi U s_\varphi=0.
\]

Thus

\[
\boxed{\qquad
\beta_0=0
\quad\Longrightarrow\quad
s_\varphi\psi_L(f)s_\varphi=0
\quad\text{for all compact real }f.
\qquad}
\tag{14}
\]

The support is that of one actual infinite-volume coefficient state. It is not obtained by converting a small finite-circle Gram density directly into an approximate finite-dimensional code. The canonical realization and the extensive packet construction are what justify (14).

Equation (14) detects one-primary errors only. It does not imply that the support reduces the current algebra, that two-primary returns vanish, or that the state is faithful on the whole chiral representation. Its CAR complement still satisfies

\[
s_\varphi U(1-s_\varphi)Us_\varphi=s_\varphi
\]

for every normalized real packet. Excluding such an actual global support by the current ground dynamics, or proving a nonzero primary compression by another argument, is the remaining nonvanishing problem. Canonicalization has closed the joining interface for this primary test; it has not supplied that dynamical exclusion.
