# Rough axial lift of the canonical current history

Date: 2026-11-15.

Status: the actual canonical current-driven connection converges in the rough-additive topology needed for local Coulomb reconstruction. Its first level and antisymmetric spatial area use the same temporal martingale curvature; the finite-cutoff area contraction is retained and tends to zero. Fractional spatial estimates give the weighted cutoff bounds, rather than inferring a rough lift from finite-graph distributions. The accepted local Coulomb map then supplies the nonlinear regular connection and its quadratic enhancement on the same approximants. This closes the previously missing local geometric comparison. The full torus source-network expectation is not identified in this note. The derivation awaits independent review.

The inputs are [current-driven-curvature.md](current-driven-curvature.md), [adapted-current-enhancement.md](adapted-current-enhancement.md), and [volterra-current-area.md](volterra-current-area.md). Estimates initially hold on a regular rotor domain, with polynomial dependence on its inverse wall distance.

## The actual axial connection

On a protected cylinder, the temporal-gauge connection is exactly

$$
A_{t,R}=0,\qquad
a_R(t,x):=A_{x,R}(t,x)
=\frac{H_0}{L}
+g\int_0^t dM_R(s,x)+\int_0^t b_R(s,x)ds,
\tag{1}
$$

where

$$
dM_R=O_RP_RdW,\qquad P_R\uparrow I,\qquad
\|b_R\|_\infty\leq C_Ng^2/R.
\tag{2}
$$

The projection includes the constant Cartan rotor direction. The rotation is the actual predictable orthogonal current-driven frame, coupled at every cutoff through the same noise and rotor. Its limit gives \(dM=O\,dW\), which is white noise by its deterministic bracket. Neither independence of \(O_R\) and \(W\) nor a Gaussian law conditional on \(O_R\) is assumed.

The initial term can be removed on a protected spatial chart by the time-independent smooth gauge determined by \(H_0\), whose derivatives are uniformly bounded on the compact alcove. Its actual spatial boundary transition is retained; this local gauge is not declared periodic. Alternatively retain the initial term and use ordinary smooth rough-path translation. We first treat the complete axial part with zero initial term and without \(b_R\).

At fixed \(R\), \(a_R\) is continuous in time and smooth in space. Its line integrals and iterated spatial integrals therefore exist. Joint temporal smoothing gives the same objects. The fixed-\(R\) canonical temporal theorem permits choosing that smoothing sufficiently fine before increasing \(R\); no new joint white-time limit is assumed.

## Line kernel and area

Write a right-oriented nonvertical line as

$$
\ell=\{(h(x),x):x\in I\},
\qquad h\text{ affine},\quad 0\leq h\leq T.
\tag{3}
$$

Its first level is

$$
X_R(\ell)
=g\int_0^T\langle f_\ell(s),dM_R(s)\rangle,
\qquad
f_\ell(s,x)=1_I(x)1_{\{0<s<h(x)\}}.
\tag{4}
$$

For equal-horizontal-projection lines \(\ell,\bar\ell\), set

$$
\Delta=\int_I|h-\bar h|dx
=\operatorname{Area}(\ell,\bar\ell),
\qquad
\ell_* = |\ell|\vee|\bar\ell|.
\tag{5}
$$

The test difference has squared \(L^2_{s,x}\) norm \(\Delta\). Since \(O_RP_R\) is a contraction, the martingale inequality gives

$$
\|X_R(\ell)-X_R(\bar\ell)\|_p
\leq C_pg\Delta^{1/2}.
\tag{6}
$$

The second level is the ordered integral

$$
\mathbb X_R^{ab}(\ell)
=\int_{x<y,\ x,y\in I}
a_R^a(h(x),x)a_R^b(h(y),y)\,dx\,dy.
\tag{7}
$$

Its symmetric part is exactly \(X_R(\ell)^{\otimes2}/2\). For an antisymmetric color matrix \(T\), an antisymmetric coordinate is the quadratic with deterministic symmetric spacetime kernel

$$
K_{\ell,T}((s,x),(u,y))
=\operatorname{sgn}(y-x)1_I(x)1_I(y)
1_{s<h(x)}1_{u<h(y)}T.
\tag{8}
$$

Use the normalization \(Q_K=\langle dM_R,KdM_R\rangle/2\); choosing \(T=(E_{ab}-E_{ba})/2\) gives the coordinate \((\mathbb X_R^{ab}-\mathbb X_R^{ba})/2\). The spatial sign and color antisymmetry together make \(K\) symmetric.

The exact temporal Itô product formula splits (8) into an ordered double Itô integral and a predictable diagonal contraction. Two martingale inequalities control the ordered part by the Hilbert–Schmidt norm of \(K\). The kernel difference is supported where at least one argument lies in the strip between the lines. That strip has area \(\Delta\), and the other argument lies in a set of area at most \(T|I|\). Hence

$$
\|K_{\ell,T}-K_{\bar\ell,T}\|_{\mathcal S_2}
\leq C_T(|I|\Delta)^{1/2}
\leq C_T(\ell_*\Delta)^{1/2}.
\tag{9}
$$

The diagonal is a spatial Volterra operator, not the elliptic polarization kernel. Its finite-cutoff contraction is evaluated explicitly in volterra-current-area.md. At noise time \(s\), \(I_s=\{x\in I:s<h(x)\}\) is an interval, and the contraction is a Dirichlet-kernel pairing at zero with

$$
F_{I_s}(z)
=\operatorname{sgn}(z)
\int_{I_s\cap(I_s-z)}
\operatorname{tr}\!\left(T O_R(s,x+z)O_R(s,x)^*\right)dx.
\tag{10}
$$

Orthogonality and \(\operatorname{tr}T=0\) give \(F_{I_s}(0)=0\). For any positive spatial Hölder exponent \(\rho\), the direct interval calculation yields

$$
\|D_R(\ell)-D_R(\bar\ell)\|_p
\leq C_pR^{-\rho/2}\log(2+R)
\left\|\sup_s\|O_R(s)\|_{C_x^\rho}\right\|_{L^p}
(\ell_*\Delta)^{1/2}.
\tag{11}
$$

This estimate retains moving interval boundaries. Specifically, \([F_I]_{C^\rho}\leq C|I|[O_R]_{C^\rho}\), while
\(\|F_I-F_J\|_\infty\leq C|I\triangle J|\max(|I|,|J|)^\rho[O_R]_{C^\rho}\).
Interpolation at exponent \(\rho/2\), followed by the Fourier partial-sum estimate at zero, gives (11), using \(\int|I_s\triangle\bar I_s|ds=\Delta\).

Thus the finite-cutoff area contraction can be nonzero, but its limit is zero. There is no extra antisymmetric area drift. Equations (6), (9), and (11), and the symmetric-part identity, give

$$
\|\mathbb X_R(\ell)-\mathbb X_R(\bar\ell)\|_{p/2}
\leq C_{p,\Omega}(\ell_*\Delta)^{1/2}
\tag{12}
$$

on each regular rotor domain \(\Omega\). Reversal handles left-oriented lines; vertical line integrals vanish.

## Fractional cutoff estimate

Pointwise convergence of line areas is insufficient for the rough-additive norm. The weighted cutoff estimate follows from a slice bound. For \(0<s<1/2\), a step function taking values in a fixed bounded set and supported on at most a fixed number of intervals of total length \(m\leq1\) satisfies

$$
\|f\|_{H^s}^2\leq C_s m^{1-2s}.
\tag{13}
$$

Integrating the fractional difference quotient across each endpoint proves this estimate. The same bound applies to finite sums and differences of such interval indicators.

At fixed noise time, \(f_\ell-f_{\bar\ell}\) is such a step function. Concavity and time integration give

$$
\|\langle D_x\rangle^s(f_\ell-f_{\bar\ell})\|_2
\leq C_{s,T}\Delta^{1/2-s}.
\tag{14}
$$

For \(K_\ell-K_{\bar\ell}\), take a spatial slice in \(x\) at fixed \((s,u,y)\). Its finitely many breakpoints come from the line endpoints, \(x=y\), and the affine line inequalities. Its total support volume is \(O_T(|I|\Delta)\), while the measure of the other variables is \(O_T(|I|)\). Applying (13) on the slice and then concavity gives

$$
\|\langle D_x\rangle^s(K_\ell-K_{\bar\ell})\|_{\mathcal S_2}
+\|(K_\ell-K_{\bar\ell})\langle D_x\rangle^s\|_{\mathcal S_2}
\leq C_{s,T}(\ell_*\Delta)^{1/2-s}.
\tag{15}
$$

Here all spatial intervals are bounded by the fixed observation size; rescaling changes only its fixed constants.

Take \(s<\rho\), so multiplication by \(O_R(t)\) is bounded on \(H_x^s\). The projection tail costs \(R^{-s}\) in (14)–(15), and the other part of the same-noise comparison costs the established supremum rate of \(O_R-O\). The adapted first- and double-Itô estimates therefore yield, for some \(\eta>0\),

$$
\begin{aligned}
\|\Delta_RX(\ell)-\Delta_RX(\bar\ell)\|_p
&\leq C_{p,s,\Omega}R^{-\eta}\Delta^{1/2-s},\\
\|\Delta_R\mathbb X(\ell)-\Delta_R\mathbb X(\bar\ell)\|_{p/2}
&\leq C_{p,s,\Omega}R^{-\eta}(\ell_*\Delta)^{1/2-s}.
\end{aligned}
\tag{16}
$$

Here \(\Delta_R\) means difference from the lift constructed from \(M\), or adjacent-cutoff difference with the same limiting bound. The diagonal term uses (11), absorbing its logarithm into a smaller \(\eta\). The symmetric part uses the first-level estimates. Constants inherit a finite power of inverse wall distance from the compact-group variation formula; no inverse-wall moment is assumed.

## Rough-additive convergence

Choose \(s<1/6\), so \(1/2-s>1/3\). Equations (6), (12), and (16) have the weighted line-difference form of [Chevyrev–Klose–Mohamed, Theorem 2.24](https://arxiv.org/html/2607.22236v1#S2.SS8). Taking a sufficiently high moment and then a strict regularity loss gives, for every fixed \(\beta\in(1/3,1/2)\),

$$
\boxed{\qquad
\|\mathbf A_R-\mathbf A\|_{L^p(\boldsymbol\Omega^1_{\beta\text{-ax}})}
\leq C_{p,\beta,\Omega}R^{-\eta_{p,\beta}},
\qquad \eta_{p,\beta}>0.
\qquad}
\tag{17}
$$

The Chen relation and the geometric symmetric-part identity hold at every cutoff because both levels come from the same ordinary axial connection. They survive (17). Temporal smooth approximation at fixed \(R\) also shows that the limit belongs to the closure of canonically enhanced smooth axial connections. A second level is therefore determined rather than freely assigned to a limiting first-level distribution.

For the white martingale \(M\), these are exactly the Gaussian axial first and second kernels. The temporal Itô construction fixes the antisymmetric area, and its symmetric part is geometric. Thus (17) identifies the actual canonical lift with that of the same white curvature, including its coupling to the shared interval holonomies.

The terms omitted from (1) do not change this conclusion. The initial connection is a uniformly smooth addition, or can be removed by the local smooth gauge. The time integral of \(b_R\) has size \(O(R^{-1})\), with polynomial localized Hölder bounds. Its line primitive has bounded variation, and its mixed second levels with the stochastic primitive are Young integrals. The area estimates in volterra-current-area.md show that these corrections vanish in the same topology after a strict exponent loss. They are retained at finite cutoff and are not moved into a scalar subtraction.

## Nonlinear local Coulomb comparison

The deterministic local Coulomb construction now applies to the actual canonical axial approximants. On a bounded rough-additive stratum, choose common protected charts and the same local solution branch. The accepted local stability theorem gives convergence of the Coulomb gauge and connection with a positive cutoff rate. The quantitative rescaling in rough-gauge-sewing.md makes the chart constants polynomial in the rough-additive control.

Retain the deterministic decomposition already used in [rough-gauge-quadratic.md](rough-gauge-quadratic.md):

$$
B_R=\operatorname{Ad}_{k_R}\zeta_R+\mathcal R_R,
\qquad
\zeta_R=-d^*K*F_R,
\qquad
k_R\in C^\beta,\quad
\mathcal R_R\in C^{3\beta-1}.
\tag{18}
$$

Choose \(\beta\) sufficiently close to \(1/2\), as permitted by (17), and retain all smooth low-mode and boundary terms. The nonlinear gauge \(k_R\) need not be adapted. The transverse field \(\zeta_R\) and its centered polarization have already been constructed by adapted-current-enhancement.md. Under the orthogonal multiplication in (18), their polarization correction is the deterministic continuous expression

$$
\frac12\langle Z_R,O_R'^*[\Pi,O_R']Z_R\rangle
+\langle O_R'Z_R,\Pi\mathcal R_R\rangle
+\frac12\langle\mathcal R_R,\Pi\mathcal R_R\rangle,
\qquad O_R'=\operatorname{Ad}_{k_R},
\tag{19}
$$

with protected cutoffs understood. Its strict regularity conditions are \(\beta>2\kappa\) and \(3\beta-1>\kappa\). The commutator gain and polynomial continuity were proved in rough-gauge-quadratic.md. Thus (18)–(19) transfer the coupled field and quadratic convergence to the actual nonlinear Coulomb representative, without independence of that gauge and the curvature.

The mixed-cutoff polarization theorem also gives the compensated quadratic interpolation. Combined with local stability and the fixed-bundle overlap correction, it retains the polynomial constants required by the local source variation theorem. This closes the local geometric interface left open after the transverse-curvature calculation.

## Torus and source boundary

The [rotor loop comparison](rotor-loop-comparison.md) transfers every protected proper-time-interval construction through its exact bounded density. The rough axial construction is prefix measurable. A protected local Green kernel, with its retained smooth complementary term, can then be used on that chart; a globally nonlocal elliptic kernel is not simply called prefix measurable.

Overlapping proper cyclic intervals use the actual smooth canonical connection at every cutoff, retaining their bundle transition and temporal seam. The regular transition theorem compares the resulting Coulomb representatives. The fixed-graph theorem supplies the corresponding gauge-invariant torus law, while (17) supplies the geometric enhancement that graph distributions alone did not determine.

This note establishes the coupled rough axial lift and local nonlinear enhanced connection, including the conditioned ordinary torus charts through that prefix construction. The subsequent [canonical network assembly](canonical-network-ratio.md) combines these charts with the represented source collar, exact common-factor cancellation, and finite-cover source variation to prove the ordinary NSNS normalized identity. The wall removal uses rotor-loop-comparison.md. No nonzero mass slope, Ramond conversion, or sine equality follows from the local reconstruction or that ordinary-network identity alone.
