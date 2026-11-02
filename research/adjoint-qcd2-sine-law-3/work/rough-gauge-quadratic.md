# The quadratic current response in a controlled Coulomb gauge

Status: a local quadratic-renormalization theorem on the actual smooth axial approximants supplied by the accepted rough-gauge construction. Its local Coulomb formula is a color rotation of a linear Gaussian field plus a positive-regularity remainder. Orthogonality of that rotation and a pseudodifferential commutator reduce the only divergent quadratic response to a Gaussian Wick quadratic. This gives a local massless determinant-amplitude limit through zeros. It does not identify the cutoff connection with the full original axial connection, sew the torus boundary, or establish the required global source-network integral. The derivation awaits independent review.

## The additional structure in the accepted gauge theorem

The scope of the two rough Yang–Mills sources is already recorded in the preceding unit's [Pfaffian remainder](../../adjoint-qcd2-sine-law-2/work/pfaffian-remainder.md). No stronger global decomposition is being attributed to either source here.

The useful additional input is the local formula in [Chevyrev–Klose–Mohamed, Lemma 3.38, equation (109)](https://arxiv.org/html/2607.22236v1#S3.SS5). For the small-norm local Coulomb construction, its output satisfies

$$
B_i=\sigma\operatorname{Ad}_{g}\zeta_i+R_i,
\qquad
\zeta=-\mathrm d^*K*F^{A},
\qquad
R_i=-f_i g^{-1}.
\tag{1}
$$

Here \(K\) is the truncated Laplace Green kernel used in that construction. On a protected interior rectangle, if \(\alpha\in(4/9,1/2)\), the gauge coefficient is \(C^\alpha\), while the remainder is \(C^r\) with

$$
r=3\alpha-1>0.
\tag{2}
$$

The paper's notation \(\alpha=1/2-\kappa_0\) gives the equivalent remainder regularity \(1/2-3\kappa_0\). The factor \(\sigma\) in (1) will be included in \(\zeta\) below.

For smooth mollifications of the same axial white curvature, \(\zeta_\varepsilon\) is a *linear* Gaussian field. It is not necessary for \(g_\varepsilon\), \(R_\varepsilon\), and \(\zeta_\varepsilon\) to be independent. The model stability and local solution stability used in Theorem 6.1 give coupled convergence of

$$
O_\varepsilon=\operatorname{Ad}_{g_\varepsilon},
\qquad \zeta_\varepsilon,
\qquad R_\varepsilon
\tag{3}
$$

in slightly weaker versions of the respective \(C^\alpha,C^{-\kappa},C^r\) topologies. The dependence is locally Lipschitz on bounded rough-additive-function sets. The stochastic estimates in Theorem 1.2 and its proof then give positive mollifier rates in every finite \(L^p\), on each bounded rough-additive-function stratum and each fixed protected local chart used there. Boundary distances and the stratum radius enter the constants. This is a local assertion; uniform constants for one globally prescribed chart are not inferred from the random patch construction.

The adjoint representation is orthogonal for the invariant color inner product. Thus

$$
O_\varepsilon(x)^T O_\varepsilon(x)=I
\tag{4}
$$

pointwise. The cancellation below uses this fact before removing the mollifier.

## A color-rotation identity for the polarization form

Choose a smooth scalar cutoff \(\chi\) supported in the protected chart, and place its support in a fixed auxiliary flat torus with an invertible free NSNS Dirac operator. The auxiliary torus only supplies a convenient fixed pseudodifferential realization. Let

$$
Q(a)=\frac12\langle a,\Pi a\rangle,
\tag{5}
$$

where \(\Pi\) is the self-adjoint free vector-current polarization operator in the chosen smooth-background normalization. Its order-zero principal part is color scalar. In the massless case it is the fixed affine-level coefficient times the transverse projector; smooth spin and geometry corrections are retained in \(\Pi\). The argument also allows a lower-order color-dependent term of order at most \(-1\).

For smooth fields write

$$
Z=\chi\zeta,
\qquad R_\chi=\chi R,
\qquad \chi B=OZ+R_\chi.
$$

Since \(O^TO=I\) on the support of \(Z\),

$$
\begin{aligned}
Q(\chi B)-Q(Z)
={}&\frac12\langle Z,O^T[\Pi,O]Z\rangle\\
&+\langle OZ,\Pi R_\chi\rangle
+\frac12\langle R_\chi,\Pi R_\chi\rangle.
\end{aligned}
\tag{6}
$$

One may extend \(O\) as an ordinary \(C^\alpha\) matrix outside a neighborhood of \(\operatorname{supp}\chi\); it need not be a global group-valued gauge transformation. Only its orthogonality on the support enters (6). The nonlocal kernel of \(\Pi\) is retained throughout.

The first term in (6) is not obtained by multiplying two arbitrary \(C^{-\kappa}\) distributions. The commutator improves its second factor. For

$$
0<2\kappa<\alpha<1,
$$

the usual dyadic commutator estimate for an order-zero operator with color-scalar principal symbol gives

$$
\|[\Pi,O]Z\|_{C^{\alpha-\kappa}}
\leq C\|O\|_{C^\alpha}\|Z\|_{C^{-\kappa}}.
\tag{7}
$$

For clarity, the high–low part is estimated using the kernel difference \(O(y)-O(x)\), contributing the factor \(|x-y|^\alpha\). In the low–high and comparable-frequency terms, the output at scale \(2^j\) is bounded by \(2^{-j(\alpha-\kappa)}\|O\|_{C^\alpha}\|Z\|_{C^{-\kappa}}\). The order \(-1\) remainder in \(\Pi\) is smoother and obeys the same, or a stronger, estimate. This proves (7) by summation. The same decomposition gives the local Lipschitz difference estimate when \(O\) or \(Z\) changes.

Consequently \(Z\) can be paired with \(O^T[\Pi,O]Z\): the regularities sum to \(\alpha-2\kappa>0\). The mixed term is also well-defined if \(r>\kappa\). In particular, the expression

$$
\mathcal R_\chi(O,\zeta,R)
:=\frac12\langle Z,O^T[\Pi,O]Z\rangle
+\langle OZ,\Pi R_\chi\rangle
+\frac12\langle R_\chi,\Pi R_\chi\rangle
\tag{8}
$$

is a continuous, locally Lipschitz function of

$$
(O,\zeta,R)\in C^\alpha\times C^{-\kappa}\times C^r,
\qquad \alpha>2\kappa,\quad r>\kappa.
\tag{9}
$$

Its bound is polynomial in these three norms. Dependence among the random factors therefore causes no additional renormalization or probabilistic independence requirement.

## Gaussian Wick subtraction on the same approximation

The linear field \(Z_\varepsilon=\chi\zeta_\varepsilon\) is obtained from white curvature by an operator of order \(-1\), followed by the fixed cutoff. Its covariance has order \(-2\). Let

$$
c_{\chi,\varepsilon}=\mathbb E Q(Z_\varepsilon),
\qquad
\widehat Q_{\chi,\varepsilon}
=Q(Z_\varepsilon)-c_{\chi,\varepsilon}.
\tag{10}
$$

The centered quadratic is a second Wiener chaos. In white-noise coordinates its kernel is

$$
\frac12 L_\varepsilon^*\chi\Pi\chi L_\varepsilon,
\tag{11}
$$

where \(L\) has order \(-1\). The limiting kernel has order \(-2\), hence is Hilbert–Schmidt in two dimensions. Its mollifier differences converge in Hilbert–Schmidt norm with a positive power rate, after choosing a slightly smaller Sobolev order. The second-chaos isometry and Gaussian hypercontractivity consequently imply, for every finite \(p\),

$$
\widehat Q_{\chi,\varepsilon}\longrightarrow
\widehat Q_\chi
\quad\text{in }L^p,
\qquad
\|\widehat Q_{\chi,\varepsilon}
-\widehat Q_{\chi,\delta}\|_p
\leq C_p(\varepsilon^\eta+\delta^\eta)
\tag{12}
$$

for some \(\eta>0\). The corresponding deterministic mean has at most logarithmic divergence. No inverse Dirac operator occurs in this step.

Combining (6)–(12) gives the new local result:

$$
\boxed{\quad
Q(\chi B_\varepsilon)-c_{\chi,\varepsilon}
\longrightarrow
\widehat Q_\chi+
\mathcal R_\chi(O,\zeta,R).
\quad}
\tag{13}
$$

It holds in probability on the coupled local Coulomb construction, and with a positive \(L^p\) cutoff rate on the bounded strata and protected charts specified after (3). The same smooth axial approximants are used on both sides. This is stronger than a consequence of \(B_\varepsilon\to B\) in \(C^{-\kappa}\), which by itself would not control (5).

The local cutoff does not hide a new leading scalar. Commutators of \(\Pi\) with smooth scalar cutoffs have order \(-1\), so changing between the usual local quadratic placements affects only convergent terms. The logarithmic counterterm is therefore the Gaussian one in (10), with the appropriate \(\chi^2\) localization.

## Relation to the canonical two-current scalar

The logarithmic coefficient agrees with the canonical axial calculation. At the level of its local principal Fourier symbol, let \(k=(\omega,p)\), and write the axial curvature field as

$$
A_0(k)=\frac{\xi(k)}{ip},\qquad A_1(k)=0.
$$

The transverse projector has \((P_T)_{00}=p^2/|k|^2\). Thus the axial inverse-square covariance and the vector-current polarization give

$$
\frac{(P_T)_{00}(k)}{p^2}
=\frac1{|k|^2},
\tag{14}
$$

which is precisely the covariance contraction of the transverse field \(\zeta=-\mathrm d^*\Delta^{-1}\xi\). The finite-color affine coefficient and coupling multiply both sides identically. Constant modes and global holonomies are not included in this principal-symbol identity.

Equation (14) identifies the logarithmic coefficient, not every finite scalar. The exact local subtraction is \(c_{\chi,\varepsilon}\) in (10). Comparison with the specified canonical two-cutoff scalar still retains any finite collar, kernel, spin, or zero-mode term. If two matched local Gaussian covariance kernels have a trace-class difference after application of \(\chi\Pi\chi\), their finite scalar difference is explicitly

$$
\frac12\lim_{\varepsilon\downarrow0}
\operatorname{Tr}
\bigl[\chi\Pi\chi
(C^{(1)}_\varepsilon-C^{(2)}_\varepsilon)\bigr].
\tag{15}
$$

The trace exists, for example, when the covariance difference is of order strictly less than \(-2\) and converges in that trace-class norm. Such a comparison must be supplied for the actual two regulators; matching the leading logarithm alone does not prove it.

## An interpolation that preserves the cancellation

The amplitude derivative estimate can use an orthogonal interpolation rather than a linear interpolation of the rotated fields. For two sufficiently close smooth gauges on the protected chart, put

$$
g_s=g_\varepsilon
\exp\bigl(s\log(g_\varepsilon^{-1}g_\delta)\bigr),
\qquad O_s=\operatorname{Ad}_{g_s},
\tag{16}
$$

and interpolate \(\zeta_s=(1-s)\zeta_\varepsilon+s\zeta_\delta\) and \(R_s=(1-s)R_\varepsilon+sR_\delta\). The logarithm is taken within the fixed group injectivity neighborhood; coupled gauge convergence ensures this for sufficiently small comparable cutoffs on every bounded stratum. Define

$$
B_s=O_s\zeta_s+R_s,
\qquad c_s=\mathbb E Q(\chi\zeta_s).
\tag{17}
$$

Every \(B_s\) is a smooth real connection when the endpoints are smooth, and \(O_s^TO_s=I\) exactly. The local Lipschitz estimates give the same cutoff rate for \(\dot O_s,\dot\zeta_s,\dot R_s\). Differentiating (6) along (16)–(17), including \(\dot c_s\), proves the corresponding positive-rate bound for the *centered* quadratic derivative. The Gaussian part is the centered bilinear second-chaos kernel of \(\zeta_s\) and \(\zeta_\delta-\zeta_\varepsilon\); the remaining terms are derivatives of the continuous polynomial expression (8).

A linear interpolation \((1-s)O_\varepsilon+sO_\delta\) is generally not orthogonal and must not be used while retaining the cancellation (4). Likewise \(c_s\) is the covariance trace of the actual Gaussian interpolation, not automatically the linear interpolation of endpoint counterterms.

## Local determinant consequence and remaining sewing

Choose \(\kappa<1/6\) so that the inherited Schatten-three estimate applies to the local cutoff field \(\chi B_\varepsilon\). Its symmetrized Dirac perturbations then converge in \(\mathcal S_3\). The [rough Dirac domain theorem](rough-dirac-domain.md) also gives a direct operator realization and a wider deterministic range, but no improvement of that range is needed here. Combining the continuity of \(\det_3\) with (13) and the smooth determinant identity yields convergence in probability of the local modulus

$$
\boxed{\quad
\left|\det{}_3(1+K(\chi B_\varepsilon))\right|^{1/2}
\exp\bigl[-Q(\chi B_\varepsilon)+c_{\chi,\varepsilon}\bigr].
\quad}
\tag{18}
$$

This statement is valid through determinant zeros and needs no inverse moment. It concerns the cutoff regular connection \(\chi B_\varepsilon\) on the fixed auxiliary NSNS geometry. It is not equality with the determinant of the original uncut axial connection: multiplication by \(\chi\) changes the collar field and breaks that direct gauge comparison. Uniform integrability of (18) is a separate estimate, such as a properly matched local version of the [massless amplitude bound](massless-determinant-amplitude.md).

The local construction now supplies a critical quadratic enhancement that was absent from mere \(C^{-\kappa}\) compactness. The following global data remain explicit:

* The local Coulomb decomposition must be patched with its transition functions while retaining the global determinant and its finite scalar. The rough-gauge theorem's local Dirichlet normalization is not a proof that the globally patched gauge is the identity on an externally prescribed fermion boundary.
* The unit-square construction does not by itself sew torus spin structures, center-lift transitions, or source corners. Those data must be transported along the actual gauge transitions before taking a trace or sector Fourier projection.
* Smooth gauge equivalence at each cutoff and the norm-resolvent transport theorem can define the rough axial operator on the transported domain. They do not identify the enhanced quadratic normalization for two independently selected rough representatives.
* A Majorana sign or Pfaffian-line orientation, and integrability of the full source-inserted network, are not fixed by convergence of the modulus in (18).

No new global GFF-plus-independent-remainder decomposition is asserted. The new result is the local cancellation (6), its coupled Wick limit (13), and the same-approximation massless amplitude consequence (18).
