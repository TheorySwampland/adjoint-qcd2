# Finite-current control in the source bundle

Status: source-bundle placement of the fixed-spatial-cutoff temporal current control, with its exact quadratic generator, Gauss convention, and a uniform wall-exhaustion estimate. Finite Fourier controls exponentiate to genuine vector-current loop unitaries in every admitted source. The mechanical connection and the positive soft-wall form are retained. This note does not identify a joint spatial/temporal ultraviolet limit or a rotated Euclidean functional.

## Fixed cutoff and the soft backbone

Fix \(N,L,g\), a finite source-module sum, and a hard cutoff \(R\). Choose \(R_0\) beyond every possible covariant soft index on the compact alcove. Retain all modes with a possible wall pole in their original positive form. Write

$$
A_{\mathrm{soft}}
=H_{\mathrm{rot}}+H_{\mathrm{free,cov}}
+V_{\mathrm{soft}}+V_{\mathrm{finite}},
\tag{1}
$$

where the rotor has the inherited mechanical connection, \(V_{\mathrm{soft}}\geq0\) includes every soft inverse-square term, and \(V_{\mathrm{finite}}\) retains the inherited finite scalar potential. The hard-current contribution with \(R_0<n\leq R\) is the only part linearized below. All coefficients of those finitely many modes are bounded on the closed alcove.

The source form construction in [source-bundle.md](source-bundle.md) supplies the closure of (1), after a scalar shift. In the constant-Cartan massless frame the radial connection vanishes. In another admissible frame the same operator has the transported mechanical connection; it is not replaced by a separately selected flat connection.

Keeping \(V_{\mathrm{soft}}\) in (1) avoids introducing a Gaussian coefficient with a wall pole. If desired, its positive heat factors can be separated from the free/rotor factors by the closed-form Trotter construction. No inverse is assigned to an exact covariant zero mode: the corresponding stabilizer charge is imposed through the inherited Gauss/form domain.

## Real vector-current covariance

Let

$$
Q_n^a=J_n^a+\bar J_{-n}^a,
\qquad
(Q_n^a)^*=Q_{-n}^a.
$$

The two affine cocycles cancel, so

$$
[Q_m^a,Q_n^b]=if^{abc}Q_{m+n}^c.
\tag{2}
$$

The real electric covariance must be factored before applying a real Gaussian control. A single complex-mode expression should not silently be identified with that real quadratic form. To make the distinction explicit, put

$$
Q_n=\frac{X_n+iY_n}{\sqrt2},
\qquad
B_n(h)=C_n(h)+iD_n(h),
\tag{3}
$$

where \(X_n,Y_n\) are self-adjoint current smearings, \(C_n\) is real symmetric, and \(D_n\) is real antisymmetric. The real symmetric positive matrix is

$$
\mathbb B_n(h)=
\begin{pmatrix}C_n&-D_n\\D_n&C_n\end{pmatrix}.
\tag{4}
$$

On the common finite-grade core,

$$
\boxed{\quad
Q_{-n}^aB_n^{ab}Q_n^b
=\frac12(X_n,Y_n)\mathbb B_n
\binom{X_n}{Y_n}
-\frac12D_n^{ab}f^{abc}Q_0^c.
\quad}
\tag{5}
$$

Indeed, the average of the \(+n\) and \(-n\) orderings is the real quadratic term in (5), and their difference is \(D_n^{ab}f^{abc}Q_0^c\). In a regular Cartan chart, the coefficient of \(Q_0\) is Cartan-valued: it is invariant under the residual Cartan action. It therefore vanishes on the physical residual-Gauss subspace. If the nonsinglet comparison extension uses the one-sided complex ordering, this finite zero-mode drift must be included there. There is no affine central term in (5).

Factor the complete real hard covariance, including its inherited electric prefactor, as

$$
V_{R}^{\mathrm{raw,real}}
=\frac12\sum_{\ell=1}^{d_R}L_\ell(h)^2,
\qquad
L_\ell(h)=Q(f_\ell(h,\cdot)).
\tag{6}
$$

Here each \(f_\ell(h,x)\) is a real Lie-algebra-valued finite Fourier polynomial in \(x\). Its coefficients are smooth on a regular chart and bounded on the alcove for the hard set under consideration. The source representation affects \(Q\), not the covariance or its square root.

With the paired real convention, the physical cutoff generator is exactly

$$
\boxed{\qquad
H_R=A_{\mathrm{soft}}
+\frac12\sum_\ell L_\ell^2-C_R I.
\qquad}
\tag{7}
$$

The scalar \(C_R\) is the same reference-holonomy hard vacuum subtraction used to define \(H_R\) in [renormalized-trace-tail.md](renormalized-trace-tail.md). In the notation of source-bundle.md, its mode contribution is the inherited electric prefactor times \(c_n(h_*)\), with \(c_n(h_*)=(N/2)n\operatorname{tr}B_n(h_*)\). The finite difference between the contraction at \(h\) and at \(h_*\) remains in (7). It is not subtracted again by the stochastic construction.

## Smooth controls are genuine loop operators

For a real smooth time control \(\eta=(\eta_\ell)\), define

$$
f_\eta(t,h,x)=\sum_\ell\eta_\ell(t)f_\ell(h,x).
\tag{8}
$$

At fixed \(h\), solve the ordinary compact-group equation

$$
\partial_tg_\eta(t,h,x)
=i f_\eta(t,h,x)g_\eta(t,h,x),
\qquad g_\eta(0,h,x)=I.
\tag{9}
$$

The result is a smooth periodic \(\mathrm{SU}(N)\) loop in the spatial variable. Its Fourier expansion need not remain finite after exponentiation; its smoothness is sufficient for the accepted current-loop representation. Vector anomaly cancellation makes \(U_a(g_\eta)\) a genuine unitary in every source \(a\), with the ordinary group multiplication law. No projective chiral phase is appended to (9).

The deterministic controlled heat generator is

$$
-A_{\mathrm{soft},a}
+i\sum_\ell\eta_\ell(t)L_{\ell,a}.
\tag{10}
$$

Each retained \(L_\ell\) is bounded from \(D((K+1)^{1/2})\) to the fiber Hilbert space, uniformly in holonomy at fixed \(R\). The coercive free/current estimate makes the last term an infinitesimal form perturbation of the shifted backbone. Thus on a regular Dirichlet domain it has the common-form controlled evolution used in the fixed-\(R\) temporal approximation. Equivalently, it is realized by the corresponding limit of backbone heat factors interspersed with the loop unitaries (9).

This formulation does not require an individual loop unitary to preserve the soft-wall form domain. The heat factors and the closed-form construction retain that domain. In particular, conjugating away the control and then declaring the wall domain unchanged would be an unnecessary stronger assertion.

## The Gaussian generator and its subtraction

For one self-adjoint direction, the spectral theorem gives the exact identity

$$
\int_{\mathbb R}\frac{e^{-z^2/2}\,dz}{\sqrt{2\pi}}
e^{i\sqrt\delta zL}
=e^{-\delta L^2/2}.
\tag{11}
$$

For several noncommuting directions, averaging one exponential gives the correct infinitesimal generator but is not generally an exact finite-step exponential of the sum:

$$
F_\delta
:=\mathbb E\exp\!\left(i\sqrt\delta\sum_\ell Z_\ell L_\ell\right)
=I-\frac\delta2\sum_\ell L_\ell^2+o(\delta)
\tag{12}
$$

on the interior finite-grade core, for independent standard real \(Z_\ell\). Ordered one-direction versions of (11) give another product approximation with the same quadratic generator. The finite-dimensional temporal approximation must specify its ordering rather than identify these finite-step expressions.

For a smooth approximation to Brownian control with the usual Stratonovich limit, the current-only stochastic equation is

$$
dU=i\sum_\ell L_\ell U\circ dB_\ell
=i\sum_\ell L_\ell U\,dB_\ell
-\frac12\sum_\ell L_\ell^2U\,dt.
\tag{13}
$$

Thus the averaged generator is the negative of the raw real square in (6). The canonical renormalization is the scalar factor \(e^{tC_R}\) in the complete transfer amplitude. Cancellation of the vector affine cocycle removes a projective loop anomaly; it does not remove the vacuum scalar \(C_R\), and it does not justify a new holonomy-dependent subtraction. A different temporal approximation with an additional rough-path area drift would have to retain that drift explicitly; it is not included in (13).

## Gauss restriction and gauge frame

A fixed root-color current insertion need not preserve residual Cartan neutrality. The pathwise loop operator is therefore first represented on the enlarged current-section Hilbert space. Use the same radial, covariant-free, and positive-soft comparison form there, without inventing an inverse for the Cartan zero mode. This extension is a computational auxiliary operator, not a new physical nonsinglet circle.

The hard covariance transforms under the residual compact gauge action, and the real Gaussian law is invariant under the corresponding orthogonal transformation of its control indices. The backbone commutes with that action. Hence the averaged controlled operator preserves the Gauss subspace and can be restricted to it. The finite ordering drift in (5), if retained in the enlarged extension, vanishes on this physical restriction.

It would be incorrect to project onto the Gauss subspace after every infinitesimal step of a fixed smooth colored control and then take that smooth-step limit: this can replace a root current by \(PL_\ell P\) and erase its quadratic return. The physical object is the gauge-covariant averaged evolution with the auxiliary nonsinglet excursions retained, followed by the Gauss restriction.

Changes of source frame use the actual current transition unitaries and mechanical parallel transport. The same finite control family must be transported with them. In particular, define the cutoff in the canonical alcove frame and transport it across a genuine gauge transition, rather than independently imposing the same integer-mode labels in every chart. Independently whitening the covariance in two frames does not preserve a finite colored-time kernel when the whitening matrices depend on a varying holonomy: its two-time covariance acquires \(O(h_t)O(h_s)^T\). Nevertheless, [white-current-frame.md](white-current-frame.md) proves that an orthogonal change among fiber-current controls with the same retained range has the same canonical white-time generator. The explicit positive-root versus covariant-inverse polar rephasing is constant on one open alcove and even preserves its finite-colored law. Neither observation identifies a changed projection range or a simultaneous gauge-patch and rough-field limit.

The finite hard cutoff may fail to commute with the center spectral flow that shifts Fourier labels. A bounded center insertion in its trace remains legitimate, as explained in renormalized-trace-tail.md; it must not be relabeled as a spectral sector restriction of a center-invariant cutoff unless that additional invariance has been arranged.

## Uniform wall exhaustion for colored controls

The fixed-\(R\) regular-domain result can be extended without requiring wall-domain preservation by the loop insertions. In the constant-Cartan frame let \(k_t(h,h')\) be the scalar radial heat kernel and \(k_{t,\Omega}\) its killed kernel on \(\Omega\Subset\mathcal A_{\mathrm{reg}}\). The accepted wall-capacity closure gives increasing interior exhaustion of this scalar rotor.

Along a radial path, the fiber evolution is obtained from current unitaries, positive soft-potential contractions, and free covariant heat factors. The latter satisfy, with constants independent of \(h\),

$$
F(h)\geq cK-C,
\qquad
\operatorname{Tr}e^{-uK}<\infty\quad(u>0)
\tag{14}
$$

for the fixed finite source-module sum. The trace property is the accepted affine heat-trace input, not a consequence inferred from compact resolvent alone.

Consider a time-sliced fiber product with heat durations \(\delta_j>0\), \(\sum_j\delta_j=t\). Schatten Hölder with \(p_j=2t/\delta_j\), followed by min–max comparison for each free factor, gives

$$
\begin{aligned}
\|\mathcal V_\eta[\text{path}]\|_2
&\leq\prod_j\|e^{-\delta_jF(h_j)}\|_{p_j}\\
&\leq e^{Ct}
\left(\operatorname{Tr}e^{-2ctK}\right)^{1/2}
=:M_2(t).
\end{aligned}
\tag{15}
$$

All current and connection transports have norm one; all inserted soft heat factors are contractions. Thus the bound is independent of the control amplitude, its temporal coloring, and the radial path. The regular-domain matrix Feynman–Kac construction in [current-cone.md](../../adjoint-qcd2-sine-law-2/work/current-cone.md), together with its closed-form approximation, extends this bound to the admitted controlled evolution. The finite-dimensional frame change adds only the same unitary mechanical parallel transports.

The full-minus-killed kernel integrates the paths that exit \(\Omega\). Their positive scalar kernel is

$$
r_{t,\Omega}=k_t-k_{t,\Omega}\geq0.
$$

Consequently every deterministic smooth control obeys

$$
\|U_\eta(t)-U_{\eta,\Omega}(t)\|_2
\leq M_2(t)\,
\|e^{-t\Delta_{\mathrm{rad}}}
-e^{-t\Delta_{\mathrm{rad},\Omega}}\|_2.
\tag{16}
$$

The scalar difference on the right tends to zero under the accepted wall exhaustion. It is independent of the temporal cutoff. Averaging over any of the admitted colored laws preserves (16).

For trace norm, split each same controlled evolution into two positive time intervals and telescope the difference of full and killed products. Use (15) for one Hilbert–Schmidt factor and (16) for the other. This gives a trace-norm wall-exhaustion bound uniform in the coloring. The two temporal halves need not be statistically independent: the estimate holds before averaging the deterministic control. The common scalar factor \(e^{tC_R}\) is restored on both sides.

Thus soft-wall removal can be performed uniformly after the fixed-\(R\) regular-domain temporal theorem. This is a gauge-coordinate exhaustion at fixed spatial cutoff. It does not prove uniformity as \(R\to\infty\) for a joint Euclidean regulator.

## Full junction and finite network

Let \(T:a\to b\) be an actual bounded full-field source junction, with its gauge and winding relations as in neutral-source-junction.md. It intertwines every current direction before the covariance coefficient is applied, and is parallel for the same mechanical connection. Therefore

$$
TL_{\ell,a}=L_{\ell,b}T,
\qquad
TU_a(g_\eta)=U_b(g_\eta)T,
\qquad
Te^{-tA_{\mathrm{soft},a}}
=e^{-tA_{\mathrm{soft},b}}T.
\tag{17}
$$

The scalar subtraction is common. Hence every time-sliced controlled source product, its admitted temporal limit, and its wall-exhausted limit retain the same junction identity. Finite bounded coupons can be placed between positive heat segments without changing their full-source meaning. No current-only replacement of a coupon, no omission of its winding action, and no quarter-turn identification is made.

The source placement is therefore compatible with the fixed-\(R\) temporal Gaussian program. The remaining temporal convergence estimate on regular domains belongs to the separate abstract trace argument; the subsequent joint spatial/temporal limit and a common Euclidean network remain separate requirements.
