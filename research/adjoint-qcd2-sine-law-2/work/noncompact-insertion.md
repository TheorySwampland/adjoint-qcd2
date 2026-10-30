# Mass insertion in complex-gauge coordinates

Date: 2026-10-30. Status: an exact local chiral-decoupling identity for the adjoint Majorana mass insertion, with its residual Grassmann fields, global transition data, and zero-mode Gram factor retained. It explains why positivity of $\operatorname{tr}_{\mathrm{adj}}H$ alone does not lower-bound the condensate. A precise moment-growth condition is isolated; no noncompact-WZW infrared limit or nonzero bulk coefficient is assumed.

## Local decoupling and the actual insertion

Use anti-Hermitian gauge potentials and complex coordinates, with

$$
A_z=-\partial M\,M^{-1},\qquad
A_{\bar z}=M^{\dagger-1}\bar\partial M^\dagger,
\qquad H=M^\dagger M.
\tag{1}
$$

Let $R(G)=\operatorname{Ad}_G$ in an orthonormal real adjoint basis. Complexification preserves the invariant bilinear form:

$$
R(G)^T=R(G^{-1}),\qquad R(G)^\dagger=R(G^\dagger).
\tag{2}
$$

Thus $R(H)$ is positive Hermitian and complex orthogonal. For the two independent Euclidean Majorana chiral variables, set

$$
\psi_z=R(M)\xi_z,\qquad
\psi_{\bar z}=R(M^{\dagger-1})\xi_{\bar z}.
\tag{3}
$$

The covariant operators factor as

$$
D_z=R(M)\partial R(M)^{-1},\qquad
D_{\bar z}=R(M^{\dagger-1})\bar\partial R(M^\dagger).
$$

Equations (2)–(3) therefore remove the gauge field from each chiral kinetic bilinear. Their regulated Berezin Jacobian is retained separately. With the fixed Euclidean phase convention $O=i\psi_{\bar z}^T\psi_z$, the mass insertion becomes

$$
\boxed{\quad O(x)=i\xi_{\bar z}(x)^T R(H(x))\xi_z(x).\quad}
\tag{4}
$$

Reversing the chiral order gives the equivalent expression with $R(H^{-1})$ and the corresponding Grassmann sign. It does not eliminate the two fermion fields.

This structure is also explicit in primary decoupling treatments. [Christiansen, hep-th/9704020, equations (17)–(19) and (23)](https://arxiv.org/html/hep-th/9704020#S3) retains the decoupled fermions in the transformed bilinear and in every correlation function. That paper concerns fundamental Dirac matter; only this structural point is used here, while (2)–(4) are derived directly for the real adjoint representation. [Bhaseen–Caux–Kogan–Tsvelik, cond-mat/0012240v3, §III.B, equations (3.14)–(3.17)](https://arxiv.org/pdf/cond-mat/0012240v3) likewise writes noncompact matrix fields dressed by free fermions. Its determinant cancellation occurs in normalized **quenched** disorder correlators and must not be imported into the annealed gauge-theory measure.

There is a simple frame check. A constant $M=C\in\mathrm{SL}(N,\mathbb C)$ gives $A_z=A_{\bar z}=0$, while $H=C^\dagger C$ can have arbitrarily large adjoint trace. The fermions in (3) transform simultaneously and keep the physical insertion unchanged. Thus $\operatorname{tr}_{\mathrm{adj}}H$ by itself is not the mass operator. Boundary conditions or a holomorphic-frame choice can fix this redundancy, but cannot remove the fermion factor in (4).

## One point and two points are different

First work in a trivial decoupling chart with invertible free chiral kernels and no zero modes. Choose canonical normalization with chiral operators $2\partial$ and $2\bar\partial$. On the plane,

$$
\langle\xi_z^a(z)\xi_z^b(w)\rangle_0
=\frac{\delta^{ab}}{2\pi(\bar z-\bar w)},\qquad
\langle\xi_{\bar z}^a(z)\xi_{\bar z}^b(w)\rangle_0
=\frac{\delta^{ab}}{2\pi(z-w)},
$$

and the cross-chiral contraction vanishes. Hence the conditional one-point insertion is zero for every fixed $H$:

$$
\langle O(x)\rangle_{0,H}=0.
\tag{5}
$$

This is not a statement about a selected infinite-volume vacuum after a mass limit, and it does not exclude a topological zero-mode contribution. It is the finite Gaussian identity in the specified invertible reference problem.

For distinct points, Wick contraction instead gives

$$
\boxed{\quad
\langle O(z)O(w)\rangle_{0,H}
=\frac{1}{4\pi^2|z-w|^2}
\operatorname{tr}_{\mathrm{adj}}\!\left(H(z)H(w)^{-1}\right).
\quad}
\tag{6}
$$

Indeed the color contraction is $\operatorname{Tr}[R(H(z))R(H(w))^T]$, and (2) turns it into the displayed relative matrix. The normalization gives $(N^2-1)/(4\pi^2|z-w|^2)$ at $H=I$. Different fixed normalizations of the original mass source only rescale this coefficient by a fixed positive factor.

For positive Hermitian determinant-one fundamental matrices $H_1,H_2$, the product $H_1H_2^{-1}$ is similar to the positive Hermitian matrix $H_2^{-1/2}H_1H_2^{-1/2}$. Its fundamental eigenvalues $\lambda_i$ are positive. Therefore

$$
\operatorname{tr}_{\mathrm{adj}}(H_1H_2^{-1})
=N-1+\sum_{i\ne j}\frac{\lambda_i}{\lambda_j}
\geq N^2-1.
\tag{7}
$$

This is a valid pointwise trace inequality. Even if an appropriate normalized $H$-measure is positive, it gives only a lower bound proportional to $|z-w|^{-2}$ in (6), which tends to zero. A nonzero plateau requires the stronger dynamical growth

$$
\liminf_{r\to\infty}
\frac{\left\langle\operatorname{tr}_{\mathrm{adj}}
(H(r)H(0)^{-1})\right\rangle}{g^2r^2}>0,
\tag{8}
$$

with the expectation and renormalization chosen to represent the actual theory. Neither (7) nor a positive one-point moment of $\operatorname{tr}_{\mathrm{adj}}H$ proves (8).

Formula (6) assumes a fixed plane frame and boundary normalization with scalar color-diagonal reference propagators. Its isolated relative trace is not invariant under a position-dependent holomorphic-frame change: the free chiral kernels transform as well and restore invariance of the complete contraction. On a nontrivial bundle or with nontrivial holomorphic monodromy, those kernels and zero-mode projectors must be retained as matrices; one cannot substitute (6) unchanged.

There is a useful conditional alternative to proving the growth (8) directly. Suppose a correctly reconstructed, normalized physical mass correlator has positive spectral representation

$$
C(t)=v_0+\int_{[\Delta,\infty)}e^{-Et}\,d\rho(E),
\qquad \Delta>0,
\qquad C(t_0)<\infty,
$$

and suppose the regulator-independent inequality $C(t)\geq c/t^2$, $c>0$, inherited from (6)–(7) is valid for all $t\geq t_0$. With $r_t=e^{-\Delta(t-t_0)}$, the spectral tail gives

$$
\boxed{\quad
v_0\geq\frac{c/t^2-r_tC(t_0)}{1-r_t}>0
\quad\text{for some sufficiently large }t.
\quad}
\tag{7a}
$$

The final strictness follows because a fixed positive power law eventually exceeds the exponential term. Thus a physical mass-channel gap and a surviving power-law lower bound would already force nonzero zero-energy spectral weight. This is an application of the positive-time criterion in [mass-response.md](mass-response.md), not a gap proof or an asserted ultraviolet limit of (7). The chart, spin/sector reconstruction and operator normalization needed to obtain that physical lower bound remain essential. Identifying the zero-energy weight with minimizing tangent responses and excluding competing sector minima remain separate from this spectral observation.

## Transition functions cannot be discarded

On overlapping patches, let $g_{ab}$ be the unitary gauge transition. Two local solutions of (1) differ by

$$
M_a=g_{ab}M_b h_{ab},\qquad \partial h_{ab}=0.
\tag{9}
$$

In these conventions $h_{ab}$ is antiholomorphic, while $h_{ab}^\dagger$ is holomorphic. The transformed fields and metric obey

$$
H_a=h_{ab}^\dagger H_bh_{ab},\qquad
\xi_{z,a}=R(h_{ab}^{-1})\xi_{z,b},\qquad
\xi_{\bar z,a}=R(h_{ab}^\dagger)\xi_{\bar z,b}.
\tag{10}
$$

These transition laws make (4) invariant and preserve the bundle of the original Dirac operator. In a PSU($N$) bundle, lifts of the transition cocycle can fail by central factors; the adjoint fields are well defined, but the holomorphic bundle and its spin boundary conditions still retain that data. A local solution for $M$ does not turn them into ordinary periodic free fields. The need to keep the reference bundle during decoupling is stated explicitly in [Christiansen, §2 and equation (1)](https://arxiv.org/html/hep-th/9704020#S2); no fundamental-matter topology claim from that paper is needed here.

A particularly sharp SU(2) example is already used in [nonzero-overlap.md](nonzero-overlap.md). On the torus take flat transition lifts

$$
U_x=i\sigma_3,\qquad U_t=i\sigma_1,
\qquad U_xU_t=-U_tU_x.
$$

Locally $A=0$, so one may take $M=I$ and $H=I$ in every flat patch. Nevertheless $w_2=1$. With spatial R and temporal NS spin signs, one adjoint color is periodic around both cycles and supplies one constant zero-mode pair; the other two do not. By contrast, a suitable untwisted flat background also has local $H=I$ but no Dirac zero mode. Their mass derivatives are different despite identical pointwise $\operatorname{tr}_{\mathrm{adj}}H=3$. The mod-two spectral facts are those of [Cherman–Jacobson–Tanizaki–Ünsal, arXiv:1908.09858v3, §4.1–4.3 and Appendix A](https://arxiv.org/html/1908.09858v3#S4).

## Zero-mode Gram factor

Suppose a regulated decoupling map is a genuine global congruence between spaces with the prescribed transition and spin data:

$$
R^T K_A R=K_{\mathrm{ref}}.
$$

Here $R$ denotes the full chiral change of Grassmann coordinates, and $\mathcal J_{\mathrm{reg}}$ its regulated Berezin Jacobian. Let the reference kernel have one conjugate chiral pair. Choose its positive-chirality section $s$ normalized in the reference metric. The mapped physical mode is $u=R(M)s$, with Gram factor

$$
G(H)=\int d^2x\,s(x)^\dagger R(H(x))s(x).
\tag{11}
$$

Its conjugate partner has the same norm. The finite Grassmann congruence identity gives

$$
\operatorname{Pf}(K_A+mJ)
=\mathcal J_{\mathrm{reg}}
\operatorname{Pf}\bigl(K_{\mathrm{ref}}+mR^TJR\bigr).
$$

Splitting the reference kernel and its fixed complement shows that its leading coefficient is

$$
\operatorname{Pf}'K_A
=\mathcal J_{\mathrm{reg}}\operatorname{Pf}'K_{\mathrm{ref}}\,G(H),
\tag{12}
$$

where the physical prime is normalized by a constant mass on an orthonormal zero-mode pair. This is a finite congruence/cofactor statement; in the continuum it requires a compatible regulated Jacobian, not an independently assigned formal WZW determinant. For several paired zero modes, the corresponding leading mass coefficient contains the determinant of their Gram matrix.

The local first insertion is consequently

$$
\begin{split}
\left.\frac{\delta\operatorname{Pf}K_A[m]}{\delta m(x)}\right|_0
&=\mathcal J_{\mathrm{reg}}\operatorname{Pf}'K_{\mathrm{ref}}
\,s(x)^\dagger R(H(x))s(x)\\
&=\operatorname{Pf}'K_A\,
\frac{s(x)^\dagger R(H(x))s(x)}{G(H)}.
\end{split}
\tag{13}
$$

The normalized density in the last line integrates to one. At flat $H=I$, a normalized constant mode has $s^\dagger s=1/(\beta L)$ and $G=1$. Choosing instead the unnormalized section $s=1$ makes $G=\beta L$, but introduces a compensating inverse-area factor in the reference zero-coordinate cofactor. That basis change cannot manufacture the required extensive insertion.

The quantity in (11) is a matrix element in the actual zero-mode section, not an adjoint trace. A lower bound on $\operatorname{tr}_{\mathrm{adj}}H$ does not lower-bound it uniformly: positive determinant-one matrices can have arbitrarily small eigenvalues while their trace grows. More fundamentally, the reference section and its transition functions change together with a holomorphic-frame change.

After gauge integration, (12)–(13) are the same reduced-Pfaffian problem isolated in nonzero-overlap.md. They do not bound

$$
\frac{\int_{w_2=1}d\mu(A)\,\operatorname{Pf}'K_A}
{g\beta L\int_{w_2=0}d\mu(A)\,\operatorname{Pf}K_A}.
\tag{14}
$$

The global measure, reference determinants, Gram factor, and relative normalization of the two bundle sectors all remain in (14).

## Renormalization and the formal conformal scaling

The preceding trace inequalities concern smooth classical matrices before removal of a field regulator. They are not inequalities for an arbitrarily normal-ordered noncompact vertex. A multiplicative vertex normalization can tend to zero, and additive mixing with the identity must be tracked in the same mass-source convention. In particular, a pointwise bound $\operatorname{tr}H\geq d$ can become only $Z_\Lambda\operatorname{tr}H\geq Z_\Lambda d$, which has no nonzero limit if $Z_\Lambda\to0$.

There is a useful conditional scaling check. In compact current-algebra level conventions, a formal noncompact continuation at affine level $-3N$ assigns the adjoint primary

$$
h_{\mathrm{adj}}=\frac{C_2(\mathrm{adj})}{-3N+N}=-\frac12.
$$

The primary-weight formula and the necessity of the extra free-fermion dressing can be compared with [Bhaseen et al., Appendix A and §III.B](https://arxiv.org/pdf/cond-mat/0012240v3). If this conformal regime and its nonzero normalized two-point amplitude were established for the annealed Yang–Mills integral, the full adjoint dimension $-1$ would supply the $r^2$ growth required in (8), canceling the free $r^{-2}$ factor. This is a description of the desired mechanism, not a proof that the model flows there. The Yang–Mills term, noncompact zero modes, global bundle sectors, and operator normalization cannot be removed by assigning a formal scaling weight.

The remaining quantitative target is therefore (8) with controlled matching, or the equivalent sector-ratio lower bound (14). Positivity of the noncompact metric alone proves neither a condensate nor a positive small-mass string-tension coefficient.
