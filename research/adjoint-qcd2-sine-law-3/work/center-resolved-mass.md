# Center resolution of the induced mass matrix

Status: new all-rank center decomposition, source rigidity, and sector trial estimate, 2026-11-01; awaiting independent review. The antisymmetric source-current multiplicity has an explicit cyclic-subset center action. For the fundamental cup, each center character occurs once. This determines the source mass block and removes its scalar-vacuum leakage exactly. The subsequent oriented-cap theorem makes the leakage coercive in the deviation of \(t_j/\sin(\pi j/N)\) from a constant. Consequently stationarity of the charged scalar cup forces sine weights. Global neutral stability does not imply that stationarity. Scalar-current inputs are kept distinct from the general matrix-valued neutral minimum.

## Input

The physical reclosure in [endpoint-descent.md](endpoint-descent.md), the complete source response map in [source-mass-channel.md](source-mass-channel.md), and the inherited current–Clifford factorization are used as starting points.

The later read-only attempt's [entry](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md) and its joint-selection.md and defect-response.md were also read. Its conditional-expectation adjoint identity and distinction between kernel constraints and physical branch selection are retained. No fixed-rank kernel classification is repeated here.

Write \(\zeta=e^{2\pi i/N}\), \(\rho=[1,\ldots,1]\), and

$$
E_k=\operatorname{Hom}(\rho,\rho\bar\omega_k\omega_k),
\qquad 1\leq k<N.
\tag{1}
$$

The right current module and the entire multiplicity
\(\mathcal M=\bigwedge^\bullet\mathbb C^{N-1}\) are unchanged. The cup vector \(e_k\in E_k\) has the physically calibrated source shift \(k\).

## Antisymmetric path and center

Minuscule fusion gives a multiplicity-free sum over all \(k\)-element subsets \(I\subset\{1,\ldots,N\}\):

$$
\rho\star\omega_k=\bigoplus_{|I|=k}\mu_I.
\tag{2}
$$

In orthogonal finite-weight coordinates,

$$
(\mu_I)_i=\rho_i+\chi_I(i)-\frac{k}{N},
\qquad
\rho_i=\frac{N+1-2i}{2}.
$$

Its affine Dynkin labels are cyclically

$$
(\mu_I)^{\mathrm{aff}}_i
=1+\chi_I(i)-\chi_I(i+1).
\tag{3}
$$

They are nonnegative and sum to \(N\), so every classical minuscule summand lies in the allowed alcove. Distinct fixed-cardinality subsets have distinct labels: equality of their cyclic differences would make their indicator functions differ by a constant, and equal cardinalities make that constant zero.

Frobenius reciprocity identifies

$$
E_k\cong\operatorname{End}(\rho\star\omega_k),
\qquad
\boxed{\dim E_k=\binom Nk.}
\tag{4}
$$

Choose normalized path vectors \(|I\rangle\). The cup coefficients are

$$
e_k=\sum_{|I|=k}
\sqrt{\frac{d_{\mu_I}}{d_\rho d_{\omega_k}}}\,|I\rangle.
\tag{5}
$$

Every coefficient is positive. For reference, the dimension ratio is explicitly

$$
\frac{d_{\mu_I}}{d_\rho}
=\prod_{i<j}
\frac{\sin\!\left[\frac{\pi}{2N}
\bigl(2(j-i)+\chi_I(i)-\chi_I(j)\bigr)\right]}
{\sin\!\left[\frac{\pi}{N}(j-i)\right]}.
\tag{6}
$$

It is constant on a cyclic orbit of subsets, because the simple current preserves quantum dimensions.

Current spectral flow rotates \(I\) cyclically. Its unitary on \(E_k\) therefore permutes the path lines, initially with possible phases. The calibrated relation \(Z_{E_k}e_k=\zeta^k e_k\) fixes those phases on every orbit: the cup has a nonzero component in every path line, and equal magnitudes along a cycle. In the positive path gauge of (5),

$$
\boxed{\displaystyle
Z_{E_k}=\zeta^k S_k,\qquad
S_k|I\rangle=|I+1\rangle.}
\tag{7}
$$

Reversing the winding orientation reverses both cyclic rotation and charge labels. No independent source-center phase is introduced in (7).

Let \(m_k(\ell)\) be the multiplicity of \(\zeta^\ell\) in \(S_k\). A rotation by \(q\) has \(\gcd(N,q)\) cycles, each of length \(N/\gcd(N,q)\). Counting its invariant \(k\)-subsets and taking the finite Fourier transform gives

$$
\boxed{\displaystyle
m_k(\ell)=\frac1N
\sum_{d\mid\gcd(N,k)}
\binom{N/d}{k/d}\,c_d(\ell),}
\tag{8}
$$

where \(c_d(\ell)=\sum_{\substack{1\leq a\leq d\\(a,d)=1}}
e^{-2\pi i\ell a/d}\) is a Ramanujan sum. In particular, for the fundamental source,

$$
\boxed{m_1(\ell)=1\quad(\ell\in\mathbb Z_N).}
\tag{9}
$$

Thus its current-path multiplicity is the regular cyclic representation, shifted by the physical cup charge one. Its cup is the unique Fourier-zero vector. At general \(k\), the Fourier-zero multiplicity equals the number of cyclic \(k\)-subset orbits, and the cup is only one vector in that subspace.

## Actual sector block

For a current-center-neutral scalar current amplitude, write

$$
W_{\mathcal M}|S\rangle
=\zeta^{p(S)}|S\rangle,\qquad
p(S)=\sum_{j\in S}j\pmod N.
$$

The source block of revised charge \(q\) is exactly

$$
\boxed{\displaystyle
\mathcal V_{k,q}
=\bigoplus_{S\subseteq\{1,\ldots,N-1\}}
E_k[q-k-p(S)]\otimes|S\rangle.}
\tag{10}
$$

Here \(E_k[\ell]\) is the \(\zeta^\ell\) eigenspace of \(S_k\). In particular every fundamental-source sector has dimension \(2^{N-1}\) within this repeated-current block. The current-path multiplicity is even; the total fermion parity in (10) is the parity of \(|S|\). The mass matrix preserves that parity.

For a general matrix-valued amplitude, retain its finite current-component span \(\mathscr S\), with current-center unitary \(Z_{\mathscr S}\). The exact projector is

$$
\boxed{\displaystyle
\Pi_{k,q}
=\frac1N\sum_{a=0}^{N-1}\zeta^{-qa}
\bigl(\zeta^kS_k\bigr)^a
\otimes Z_{\mathscr S}^{\,a}
\otimes W_{\mathcal M}^{\,a}.}
\tag{11}
$$

Thus the general response is the concrete center compression

$$
\mathbb M_{k,q}
=\Pi_{k,q}
(\operatorname{id}_{\mathscr S}\otimes\mathcal C_{\omega_k})
(\mathbb M_0)
\Pi_{k,q}.
\tag{12}
$$

All cross-current tensors of the positive matrix amplitude are retained in \(\mathbb M_0\). Equation (12) is not obtained by replacing that amplitude with a scalar one.

The global order bound proved previously applies before (11). It cannot replace (12) by the input sector-\(q\) block: the path representation in (7) contributes genuine center charge.

## Fundamental recoupling in Fourier coordinates

Choose complex Cartan labels \(b,h\in\{1,\ldots,N-1\}\), of Coxeter weights \(b,h\). Write \(|\ell\rangle\) for the fundamental path Fourier basis, with \(e_1=|0\rangle\). Covariance of the actual Cartan zero modes at the center-fixed background gives

$$
S_1 C^{bh}S_1^\dagger=\zeta^{b-h}C^{bh}.
$$

Since every Fourier eigenspace is one-dimensional,

$$
\boxed{\displaystyle
C^{bh}|\ell\rangle
=c^{bh}_\ell\,|\ell+b-h\rangle.}
\tag{13}
$$

The cup-column coefficients are \(c_{bh}=c^{bh}_0\). The one-point identity and the uniqueness of the Fourier-zero line imply more than an expectation value:

$$
\boxed{C^{bb}e_1=r_1e_1,\qquad
r_1=2\cos(\pi/N)-1.}
\tag{14}
$$

For a scalar positive current amplitude, let the physical-band Gram eigenvalues be \(t_b=t_{N-b}\geq0\). Its source mass matrix is

$$
M_{\mathrm s}(t)
=i\sum_{b,h}t_b\,C^{bh}
\otimes\gamma_{L,h}\gamma_{R,N-b}.
\tag{15}
$$

Identify the sector-\(q\) basis with the Clifford basis by
\(|S\rangle\mapsto|q-1-p(S)\rangle\otimes|S\rangle\). Its exact entries are

$$
\boxed{\displaystyle
(M_{1,q})_{S,T}
=i\sum_{b,h}t_b\,
c^{bh}_{q-1-p(T)}
\langle S|\gamma_{L,h}\gamma_{R,N-b}|T\rangle.}
\tag{16}
$$

All indices on \(c_\ell^{bh}\) are cyclic. Equation (16) displays where the charge dependence lies: the same Clifford transition samples a different recoupling coefficient at different current-path Fourier labels.

## Exact empty-state leakage

Put \(a=\frac12\sum_bt_b\), and let \(\Omega\) be the empty Clifford state. The normalized vector \(e_1\otimes\Omega\) lies in source sector one and has mass mean \(-r_1a\).

The Clifford expansion is

$$
i\gamma_{L,h}\gamma_{R,N-b}\Omega
=-\frac12
\left(\delta_{hb}\Omega+a_h^\dagger a_{N-b}^\dagger\Omega\right).
\tag{17}
$$

Equation (14) makes the entire vacuum component of (15) equal to
\(-r_1a\,e_1\otimes\Omega\). There is no orthogonal empty-Clifford leakage. For a pair \(u<v\), the remaining amplitude is

$$
-\frac12
\left(t_vc_{N-v,u}-t_uc_{N-u,v}\right)
|-u-v\rangle\otimes a_u^\dagger a_v^\dagger\Omega.
\tag{18}
$$

Every term has total source charge one and even parity. If \(u+v=N\), its path label is zero; (14) and \(t_u=t_v\) make its coefficient vanish. Thus only pairs with nonzero total Coxeter charge can leak, with a unique compensating path charge.

The exact variance within the repeated-current mass matrix is therefore

$$
\boxed{\displaystyle
\mathcal L_\rho(t)=
\|(M_{1,1}+r_1a)(e_1\otimes\Omega)\|^2
=\frac14
\sum_{\substack{u<v\\u+v\ne N}}
\left|t_vc_{N-v,u}-t_uc_{N-u,v}\right|^2.}
\tag{19}
$$

This is a resolved mass-channel calculation. It is not an arbitrary stochastic kernel or a numerical rank example.

## Sine-ratio form of the leakage

The [categorical mass-metric calculation](categorical-mass-metric.md) fixes the Cartan normalization of the canonical unitary current pairing. Its reflected current cap is a positive Hom Gram matrix. The inherited canonical Cardy minima then force its eigenvalues to be proportional to \(s_j=\sin(\pi j/N)\). The canonical fundamental cup from the neutral minimum has one mass value, yielding the recoupling identity

$$
s_vc_{N-v,u}=s_uc_{N-u,v}.
\tag{20}
$$

This uses canonical unitary categorical sewing to identify numerical recoupling constants; it assumes no physical infrared matching. The reflected-sewing identification remains an explicit premise of that algebraic normalization result.

Define \(d_{uv}=s_vc_{N-v,u}=s_uc_{N-u,v}\). Equation (19) becomes

$$
\boxed{\displaystyle
\mathcal L_\rho(t)=
\frac14\sum_{\substack{u<v\\u+v\ne N}}
|d_{uv}|^2
\left|\frac{t_v}{s_v}-\frac{t_u}{s_u}\right|^2.}
\tag{21}
$$

Thus this source leakage is a graph Dirichlet form in the physical sine-normalized weights. In particular it vanishes on the sine ray.

The new [oriented mass cap](oriented-mass-cap.md) proves the additional nonzero bound needed for the converse. With \(\theta=\pi/(2N)\), it retains both monodromy orientations and proves

$$
|d_{uv}|^2+|d_{-u,-v}|^2
\geq8\sin^4\theta\,s_us_v
\qquad(u\ne v,\ u+v\not\equiv0\pmod N).
\tag{21a}
$$

Thus the graph is complete after the exact identification \(u\sim N-u\). Individual oriented edge weights may still vanish; the reflected pair cannot. Summing the reflected pairs in (21) gives the quantitative estimate

$$
\boxed{\displaystyle
\mathcal L_\rho(t)
\geq\sin^4\theta\left[
C\sum_j\frac{t_j^2}{s_j}-T^2
\right]
=\sin^4\theta\,C
\sum_j\frac{(t_j-\eta s_j)^2}{s_j},}
\tag{21b}
$$

where \(C=\cot\theta=\sum_js_j\), \(T=\sum_jt_j=2a\), and \(\eta=T/C\). In particular,

$$
\boxed{\mathcal L_\rho(t)=0
\quad\Longleftrightarrow\quad
t_j=\eta\sin(\pi j/N)\ \text{for every }j.}
\tag{21c}
$$

The one-conjugation-class cases are included: their center-compatible weight space already is one dimensional. Equations (21a)–(21c) retain the reflected categorical pairing premise used in (20). They do not set the physical Gram matrix equal to that pairing.

The separate [fundamental cap calculation](fundamental-cap-kernel.md) gives evaluated parallel Hecke caps. Those caps are not substituted for \(|d_{uv}|^2\). The oriented proof instead uses the exact Hermitian part of fundamental–adjoint monodromy and a typed Yang–Baxter identification of its inverse orientation, including the cup phase.

## A stronger charged-sector trial bound

The global scalar order bound gives \(M_{\mathrm s}(t)\leq aI\). Let \(b_{1,\rho}(t)\) be the least eigenvalue of the actual source sector-one matrix (16). Applying
\((M_{1,1}-b_{1,\rho})(a-M_{1,1})\geq0\)
to the cup vector and using (19) gives, for \(N\geq3\) and \(a>0\),

$$
\boxed{\displaystyle
b_{1,\rho}(t)
\leq-r_1a
-\frac{\mathcal L_\rho(t)}{a(1+r_1)}.}
\tag{22}
$$

This improves the one-point trial value whenever the explicitly resolved leakage is nonzero. It is an exact finite mass-matrix bound; it requires no inference from a spectral gap.

Inserting (21b) makes this a strict shape-dependent improvement:

$$
\boxed{\displaystyle
b_{1,\rho}(t)
\leq-r_1a
-\frac{\sin^4\theta\,C}{a(1+r_1)}
\sum_j\frac{(t_j-\eta s_j)^2}{s_j}.}
\tag{22a}
$$

For the actual cup-to-minimum defect
\(\delta_\rho=-r_1a-b_{1,\rho}(t)\geq0\), set
\(\varepsilon^2=C\sum_jt_j^2/(T^2s_j)-1\). Then

$$
\boxed{\displaystyle
\frac{\delta_\rho}{a}
\geq\frac{4\sin^4\theta}{1+r_1}\varepsilon^2,
\qquad
\sum_j\left|\frac{t_j}{T}-\frac{s_j}{C}\right|
\leq
\sqrt{\frac{(1+r_1)\delta_\rho}{4a\sin^4\theta}}.}
\tag{22b}
$$

The second inequality uses weighted Cauchy–Schwarz. This controls the scalar weight profile when the charged cup defect is small, at fixed rank.

Now take a normalized scalar positive current tangent family with
\(t_j(L)/L\to\kappa_j\) along a subsequence and
\(a/L\to A_X>0\), in the inherited ordered physical-band limit. Its repeated-current source vectors have the same massless energy and moments, so the established source reclosure supplies actual target tangent trials. Equation (22) yields

$$
\boxed{\displaystyle
\beta_1
\leq-r_1A_X
-\frac{\mathcal L_\rho(\kappa)}{A_X(1+r_1)}.}
\tag{23}
$$

Here \(A_X\leq-\beta_0\). Equality with the optimized neutral amplitude is not assumed at general rank. Thus (23) is a stronger bound from this particular microscopic tangent family; it need not improve the already optimized neutral upper envelope.

Its explicit correction is at least

$$
\frac{\sin^4\theta}{A_X(1+r_1)}
\left[C\sum_j\frac{\kappa_j^2}{s_j}
-\left(\sum_j\kappa_j\right)^2\right].
\tag{23a}
$$

Writing \(A=-\beta_0\), this scalar-family estimate beats the optimized neutral cup mean \(-r_1A\) only when the correction in (23) is larger than \(r_1(A-A_X)\). No exact higher-rank scalar minimizing reduction is assumed.

For a general positive matrix amplitude, use (11)–(12) and its full current-component response matrix instead. The same elementary spectral-variance bound applies to its cup vector inside the correct sector, with the actual matrix variance and upper spectral bound. Formula (21) is the scalar specialization and is not promoted to an expression for that general matrix variance.

## Charged stationarity is the relevant premise

Let \(\psi=e_1\otimes\Omega\), \(\mu=-r_1a\), and suppose \(\mathcal L_\rho(t)>0\). The normalized direction

$$
w=\frac{(M_{1,1}-\mu)\psi}{\sqrt{\mathcal L_\rho(t)}}
$$

is orthogonal to \(\psi\), has the same actual center and parity, and remains in the same current-amplitude block. For
\(\psi_\epsilon=(\psi-\epsilon w)/\sqrt{1+\epsilon^2}\),

$$
\left.\frac{d}{d\epsilon}
\langle\psi_\epsilon,M_{1,1}\psi_\epsilon\rangle
\right|_{\epsilon=0}
=-2\sqrt{\mathcal L_\rho(t)}<0.
\tag{24}
$$

These source vectors have identical massless current and rotor energy. On a tangent family their reclosed physical vectors have the same vanishing excess density, with only the established bounded collar cost. Consequently a scalar charged cup that is stationary under these allowed mass-response variations must have \(\mathcal L_\rho(t)=0\), and (21c) forces the sine ray. If \(a/L\to A_X>0\), an asymptotic stationarity residual \(L^{-1}\|(M_{1,1}-\mu)\psi\|\to0\) forces the corresponding normalized shape error to vanish. A vanishing amplitude supplies no normalized shape conclusion.

This stationarity is a condition on the *charged cup image*. The global neutral no-improvement inequality

$$
M_{\mathrm s}(t)\geq-aI
$$

holds automatically for every positive \(t\), by [complete order domination](source-mass-channel.md). It is compatible with a nonzero direction (24), because the cup mean \(-r_1a\) lies above \(-a\). Thus global neutral stability does not force sine weights.

Conversely, sine weights make this particular cup vector an eigenvector. That alone does not prove it is the lowest vector in the sector, or exclude another physical tangent branch with a lower response. Even stationarity of a scalar fundamental cup does not establish minimization of every antisymmetric cup. The conjecture's coefficient is unspecified, so an envelope deficit does not by itself refute a sine profile with a smaller coefficient.

## Remaining calculation

The center representation, every block projector, and the allowed fundamental pair-leakage channels are explicit at arbitrary rank. Canonical reflected sewing supplies the sine-weighted reciprocity, and the oriented cap supplies folded completeness and the quantitative rigidity (21b). The resulting sector trial and stability estimates are (22)–(24).

What is still missing is physical charged-cup stationarity or minimization, an appropriate treatment of the general matrix-valued neutral optimum, and exclusion of competing target minima. Individual oriented recoupling coefficients remain unevaluated, but they are no longer needed for folded connectivity or the stated coercive bound. The full matrix-valued response and inequivalent-current source ground channels remain present. No equality of the physical coefficients or nonzero common coefficient is claimed.
