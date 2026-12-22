# Twisted Haar adjoint and the flux algebra

Status: exact all-rank twisted-Haar identity and a new physical mass-moment constraint, 2026-11-01; awaiting independent review. The winding normalizer converts the local conditional-expectation adjoint identity into a twisted identity for every Haar Fourier component. Its phase cancels the actual flux shift. The [physical bundle realization](physical-defect-adjoint.md) now supplies the required Wilson–CAR/electric test core, giving detailed balance on actual phase orbits. Orthogonality of simple-current-translated mass characters then fixes equal sectorwise mass second moments for every \(N\neq3\). No tensor-product decomposition of the gauge theory or nonzero mass amplitude is assumed.

## Imported input

The additional [research-atlas-cache attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md), read in full, is an authoritative continuation input under this unit's [input guide](../input/README.md). Its [joint-selection note](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/joint-selection.md) proves the local conditional-expectation-valued adjoint identity and identifies its physical flux-lift requirement. Its fixed-rank kernel classification is not repeated here.

The present unit supplies the [all-rank mixed-induction operations](sine-structure.md), their calibrated local winding normalizer, and the [physical tangent maps](endpoint-descent.md). Write

$$
\chi_\lambda=\zeta^{p(\lambda)},\qquad
\zeta=e^{2\pi i/N},
\qquad
w_\lambda=\frac{d_\lambda^2}{\mathcal D},
\qquad
\mathcal D=\sum_\lambda d_\lambda^2.
\tag{1}
$$

The label set is the finite integrable SU(\(N\))\(_N\) fusion set. A bar denotes the conjugate label. Thus \(\chi_{\bar\lambda}=\chi_\lambda^{-1}\) and \(w_{\bar\lambda}=w_\lambda\).

## Local adjoint at every rank

Let \(B\subset M\) be a proper-interval current/fermion inclusion, using the spectator stabilization and descent when necessary. Its normalized local operations obey

$$
\Phi_\lambda\Phi_\mu
=\sum_\nu
\frac{N_{\lambda\mu}^{\nu}d_\nu}{d_\lambda d_\mu}
\Phi_\nu,
\qquad
\Phi_\lambda|_B=\mathrm{id}.
\tag{2}
$$

Their Haar average

$$
E=\sum_\lambda w_\lambda\Phi_\lambda
\tag{3}
$$

is the current expectation. One can see its range directly on the charged-field decomposition: the coefficient of branch \(a\) is

$$
\sum_\lambda
\frac{d_\lambda^2}{\mathcal D}
\frac{S_{\lambda a}}{d_\lambda S_{0a}}
=\delta_{a0}.
\tag{4}
$$

Here \(\mathcal D=S_{00}^{-2}\), \(d_\lambda=S_{0\lambda}/S_{00}\), and \(S^2\) is charge conjugation. In the stabilized inclusion the spectator is fixed; descent removes it as in the construction of the local cups. Equation (4) leaves precisely the current vacuum channel.

The vacuum implementing contraction of \(\Phi_\lambda\) is diagonal on the current branches with those Hopf coefficients. Conjugating \(\lambda\) complex-conjugates them. Thus the cache's conditional-expectation-valued adjoint lemma applies at every rank:

$$
\boxed{\displaystyle
E(x\Phi_\lambda(y))
=E(\Phi_{\bar\lambda}(x)y),
\qquad x,y\in M.}
\tag{5}
$$

Equation (5), rather than its vacuum expectation alone, is the imported input. Unchanged right-moving or gauge factors are included in \(B\) when present; the nontrivial Haar expectation acts on the selected chiral extension.

## Winding twists the Haar components

Let \(W\) be the actual even local vector-winding normalizer, placed in a proper retained-core interval before Gauss descent. Its normalization is the one calibrated against the original regulator in [interval-gauge.md](interval-gauge.md). The local cup identity is

$$
\Phi_\lambda(W)=\chi_\lambda W.
\tag{6}
$$

Both sides are unitary, so \(W\) is in the multiplicative domain of every \(\Phi_\lambda\). No claim that \(W\) is gauge invariant or central is needed at this stage.

Define bounded linear Haar Fourier components

$$
E_r(a)=\sum_\mu w_\mu\chi_\mu^r\Phi_\mu(a),
\qquad r\in\mathbb Z/N\mathbb Z.
\tag{7}
$$

They need not be positive. Multiplicative-domain covariance gives the exact useful form

$$
\boxed{\displaystyle
E_r(a)=W^{-r}E(W^r a).}
\tag{8}
$$

In particular, inserting \(W^r x\) into (5) proves

$$
\begin{aligned}
E_r(x\Phi_\lambda(y))
&=W^{-r}E(W^r x\Phi_\lambda(y))\\
&=W^{-r}E(\Phi_{\bar\lambda}(W^r x)y)\\
&=\chi_\lambda^{-r}
W^{-r}E(W^r\Phi_{\bar\lambda}(x)y).
\end{aligned}
$$

Thus

$$
\boxed{\displaystyle
E_r(x\Phi_\lambda(y))
=\chi_\lambda^{-r}
E_r(\Phi_{\bar\lambda}(x)y).}
\tag{9}
$$

The order of \(W^r\), \(x\), and \(y\) has been retained throughout. In particular, (9) does not use an invalid commutation of the winding normalizer with a charged matter field.

Changing the winding profile multiplies \(W\) by the corresponding periodic current/gauge implementer. Since those implementers are fixed by all cups, formula (7) and hence (9) are profile independent. Formula (8) is a convenient derivation of the intrinsic map (7), not a new choice of winding phase.

There is also an exact range identification. The simple-current character relation \(\chi_\lambda^r=S_{\lambda,J^r}/S_{\lambda,0}\), together with \(S^2=C\), gives

$$
\frac1{\mathcal D S_{0a}}
\sum_\lambda d_\lambda\chi_\lambda^rS_{\lambda a}
=\delta_{a,J^{-r}}.
\tag{9a}
$$

Thus \(E_r\) projects onto the \(J^{-r}\) charged-field channel. Since \(W\) is its unitary normalizer,

$$
\operatorname{ran}E_r=W^{-r}B.
\tag{9b}
$$

The physical Haar range on a flux monomial consequently lies in \(Z^rW^{-r}B\), with the order retained before Gauss descent. This is the current/gauge-transport fixed algebra selected by the actual winding construction, not an asserted independent current-times-flux factor.

## Actual flux cancellation

Let \(Z\) now denote the actual calibrated one-form center operator on the Gauss-invariant physical test algebra. It obeys \(Z^N=I\) and is central there. It is distinct from the gauge-covariant matter operator \(W\) used in (6)–(9).

The physical realization in [physical-defect-adjoint.md](physical-defect-adjoint.md) supplies an actual spanning test core of finite sums of products

$$
Z^p x,
\tag{10}
$$

where the proper-interval Wilson–CAR/electric tests \(x\) have the local cup action and adjoint identity just constructed, transported in their true gauge bundle. The physical maps obey their established flux covariance on that same core:

$$
\widehat\Phi_\lambda(Z^p x)
=\chi_\lambda^p Z^p\Phi_\lambda(x).
\tag{11}
$$

The symbols in (10) need not be independent. The core is a span inside the actual physical algebra, rather than an asserted tensor product \(M\otimes C(\mathbb Z_N)\). If it has relations, the physical maps in (11) already respect them. The local calculation of (9) is performed before gauge invariance is imposed; the same identity is then restricted to the gauge-invariant core. The cited bundle proof retains the actual kernel composition, both orientations of current parallel transport, periodic chart changes, and the calibrated nonliftable transition \(Z=\mathsf T_zW\).

Let \(\widehat E=\sum_\mu w_\mu\widehat\Phi_\mu\). Equation (11) gives

$$
\widehat E(Z^p x)=Z^pE_p(x).
\tag{12}
$$

For two actual monomials \(X=Z^p x\), \(Y=Z^q y\), centrality after Gauss descent and (9) give

$$
\begin{aligned}
\widehat E(X\widehat\Phi_\lambda(Y))
&=\chi_\lambda^q Z^{p+q}
E_{p+q}(x\Phi_\lambda(y))\\
&=\chi_\lambda^{-p}Z^{p+q}
E_{p+q}(\Phi_{\bar\lambda}(x)y)\\
&=\widehat E(\widehat\Phi_{\bar\lambda}(X)Y).
\end{aligned}
$$

Therefore

$$
\boxed{\displaystyle
\widehat E(X\widehat\Phi_\lambda(Y))
=\widehat E(\widehat\Phi_{\bar\lambda}(X)Y).}
\tag{13}
$$

The cancellation is \(\chi_\lambda^q\chi_\lambda^{-(p+q)}=\chi_\lambda^{-p}\). It retains the winding character instead of replacing a local matter adjoint by a phase-space adjoint without its flux factor.

Equation (13) extends from a norm-dense bounded test core by continuity. A bounded strong/state-norm completion can instead be used in an invariant GNS representation once the contractions in the next section have been constructed. Proper-interval gauge covariance and the true electric test action are required for this extension; a formal independent central variable would not prove them.

There is a precise useful extension rule for the noncentral gauge part. Suppose actual local transport unitaries \(U_g\) are fixed by the cups, normalize the coefficient algebra by \(\alpha_g\), and satisfy \(\alpha_g\Phi_\lambda=\Phi_\lambda\alpha_g\). They lie in the multiplicative domain. On actual finite sums \(aU_g\), the coefficientwise maps obey

$$
\begin{aligned}
E\!\left[(aU_g)\Phi_\lambda(bU_h)\right]
&=E\!\left[a\Phi_\lambda(\alpha_g(b))\right]U_{gh}\\
&=E\!\left[\Phi_{\bar\lambda}(a)\alpha_g(b)\right]U_{gh}\\
&=E\!\left[\Phi_{\bar\lambda}(aU_g)(bU_h)\right].
\end{aligned}
\tag{13a}
$$

This calculation retains the crossed multiplication rather than replacing the electric algebra by a tensor factor. Any compatible relations or represented quotient are harmless. Application requires the actual fixed transport action furnished by the parallel source bundle; it does not assert that the charged cup fixes the global electric center. The inherited [tangent test algebra](../../adjoint-qcd2-sine-law-2/work/tangent-local-core.md) only needs Wilson-dressed CAR seeds, their compact spacetime filters, and \(Z\), not a reconstruction of every bounded electric observable. Compatible local current/gauge evolution and the finite-propagation core then supply the corresponding time-filtered extension.

The physical Haar projection is a conditional expectation onto its common fixed algebra: idempotence and the positive identity summand \(\widehat E\geq w_0\mathrm{id}\) make its fixed elements satisfy equality in Schwarz. This is the same positive-idempotent argument already used in the inherited finite-orbit analysis; it needs no faithful interacting reference state.

## Consequence for the physical phase kernels

Once (13) holds on the separating physical test algebra, the cache's phase-limit lemma applies directly. On a finite physical fusion orbit \(\mathcal O\), use its actual Haar-invariant state

$$
\Omega=\sum_{x\in\mathcal O}\nu(x)\,\omega_x.
\tag{14}
$$

The GNS contractions

$$
T_\lambda\pi(A)\Omega_{\mathrm{GNS}}
=\pi(\widehat\Phi_\lambda(A))\Omega_{\mathrm{GNS}}.
\tag{15}
$$

satisfy, by (13),

$$
T_\lambda^\dagger=T_{\bar\lambda}.
\tag{16}
$$

The accepted phase-selector compression, including actual flux selectors, therefore gives

$$
\boxed{\displaystyle
\nu(x)K_\lambda(x,y)
=\nu(y)K_{\bar\lambda}(y,x),
\qquad x,y\in\mathcal O.}
\tag{17}
$$

The cache already proves this compression argument using bounded selector approximants and domination by the finite Haar mixture. The new content here and in physical-defect-adjoint.md is the twisted actual-core identity that supplies its missing premise. In particular the commuting fusion kernels are normal in \(L^2(\mathcal O,\nu)\); character multiplicities and conditional Haar atoms remain dynamical.

## Equal sector second moment

Let \(f\) be the centered physical mass functional restricted to one finite orbit. It satisfies

$$
K_\lambda f
=r_{\lambda,\mathrm{adj}}f,
\qquad
r_{\lambda,a}
=\frac{S_{\lambda a}}{d_\lambda S_{0a}}.
\tag{18}
$$

Let \(\mathsf Z\) multiply a phase function by \(\zeta^{k(x)}\), where \(k(x)\) is its revised flux. Exact support of the charged kernel gives

$$
K_\lambda\mathsf Z^q
=\chi_\lambda^q\mathsf Z^qK_\lambda.
$$

The simple-current modular identity consequently gives

$$
\boxed{\displaystyle
K_\lambda(\mathsf Z^q f)
=r_{\lambda,J^q\mathrm{adj}}\mathsf Z^q f.}
\tag{19}
$$

By physical detailed balance the commuting \(K_\lambda\) are normal, so distinct simultaneous characters are orthogonal. Their modular characters are distinct whenever their labels are distinct.

For \(N\geq4\), the adjoint affine Dynkin labels are
\((N-2,1,0,\ldots,0,1)\); their unique \(N-2\) entry makes the simple-current orbit have length \(N\). At \(N=2\), the labels \((0,2)\) also have a full orbit. At \(N=3\), however, the adjoint labels are \((1,1,1)\), and the adjoint is fixed by \(J\). Thus for every \(N\neq3\),

$$
\langle f,\mathsf Z^q f\rangle_\nu=0,
\qquad 1\leq q<N.
$$

Fourier inversion proves

$$
\boxed{\displaystyle
\int_{\mathcal O\cap X_k} f^2\,d\nu
=\frac{B_{\mathcal O}^2}{N},
\qquad
B_{\mathcal O}^2:=\int_{\mathcal O}f^2\,d\nu,
\qquad N\neq3.}
\tag{20}
$$

Each sector has Haar probability \(1/N\), by stationarity and the fundamental kernel's charge shift. Hence its *conditional* second moment is exactly \(B_{\mathcal O}^2\).

For every \(N\geq3\), none of \(J^q\mathrm{adj}\) is the vacuum label. Orthogonality with the constant function in (19) also gives
\(\int_{\mathcal O\cap X_k}f\,d\nu=0\) for every sector. Thus (20) is equality of conditional variances when \(N\geq4\). A nonzero mass channel then requires at least two phase points in every sector, so
\[
f\not\equiv0,\quad N\geq4
\quad\Longrightarrow\quad
|\mathcal O|\geq2N.
\tag{21}
\]

At \(N=2\), (20) remains true but sector means need not vanish: \(J\mathrm{adj}\) is the vacuum character. At \(N=3\), sector means vanish, but all \(\mathsf Z^qf\) belong to the same adjoint character space and (20) does not follow. These are genuine fixed-point distinctions, not large-rank approximations. The possibility \(f\equiv0\) is retained throughout.

## Paired amplitude constraint

Write the actual global sector minima as

$$
\beta_k=-A_k,\qquad
A_0=A,\qquad
g\alpha_{N,k}=A-A_k.
\tag{22}
$$

For \(N\geq4\), the zero sector means just proved imply \(A_k\geq0\). The chiral mass-sign transformation gives the global maximum in sector \(k\) as \(A_{k+s_N}\); this statement does not require that the transformation preserve a particular fusion orbit. Thus on the sector-\(k\) part of any orbit,

$$
-A_k\leq f\leq A_{k+s_N}.
$$

Average the nonnegative function
\((f+A_k)(A_{k+s_N}-f)\) with that sector's conditional Haar probability. Its mean-zero property and (20) give the new actual bound

$$
\boxed{\displaystyle
A_kA_{k+s_N}\geq B_{\mathcal O}^2,
\qquad N\geq4.}
\tag{23}
$$

In tension variables this reads
\[
(A-g\alpha_{N,k})(A-g\alpha_{N,k+s_N})
\geq B_{\mathcal O}^2.
\tag{24}
\]

At odd \(N\geq5\), \(s_N=0\), so \(A_k\geq B_{\mathcal O}\) and
\(\alpha_{N,k}\leq(A-B_{\mathcal O})/g\). At even rank, (23) instead constrains paired sectors. None of these inequalities supplies a positive *lower* bound on the tension.

There is an explicit link to a minimizing atom. If an orbit contains a neutral minimizing phase \(x_0\) with \(f(x_0)=-A\), let
\(p=N\nu(x_0)\) be its conditional neutral Haar weight. If \(A>0\), zero conditional mean forces \(p<1\), and Cauchy–Schwarz on the other neutral atoms gives

$$
\boxed{\displaystyle
B_{\mathcal O}^2\geq A^2\frac{p}{1-p}.}
\tag{25}
$$

The global range \([-A,A]\) also gives \(p\leq1/2\). Equations (23)–(25) connect actual phase weights to all sector amplitudes. The weights and \(B_{\mathcal O}\) are not evaluated here, and no nonzero \(A\) is inferred from the ultraviolet field or from normality of the kernels.

The [matrix-cover Haar bound](haar-index-bound.md) transports the local CP identity summand through the same flux twist. It gives \(p\geq N/D_N\), with \(D_N=\sqrt{\operatorname{Dim}\mathrm{SU}(N)_N}\), and hence the explicit version \(A_kA_{k+s_N}\geq A^2N/(D_N-N)\) for \(N\geq4\). It supplies a lower atom bound, not atom saturation.

## Boundary of the result

The cache correctly separates local vacuum adjointness from a physical phase adjoint. Equations (8)–(13) supply the missing flux algebra mechanism at arbitrary rank: the same local winding normalizer that calibrates the charged source twists the Haar components by exactly the inverse phase needed for (13).

The physical interface is supplied by physical-defect-adjoint.md: its proper-interval unreduced kernel calculation is followed by Gauss descent, the actual nonliftable transition, and bounded completion on the established test algebra. This is the additional multiplication statement required beyond the already constructed one-point local maps and flux shifts.

The resulting (17), (20), and (23) do not fix the realized orbit representation, mass-character multiplicity, conditional Haar atoms, competing orientations, or overall mass amplitude. The cache's exact classification already demonstrates that detailed balance alone is weaker than sine saturation. No sine equality or nonzero coefficient is inferred here.
