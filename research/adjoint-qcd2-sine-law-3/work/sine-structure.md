# All-rank positive mass-loop operation

Status: new analytic construction, 2026-11-01; awaiting independent review. Mixed alpha induction constructs the normalized fundamental loop as a positive local operation on the full adjoint-fermion algebra for every \(N\geq2\). Its matter source has an explicit finite current-module envelope and the calibrated center-winding character. This removes the rank-specific positive-character identification left open in the preceding unit. Physical charged tangent maps are constructed separately in [endpoint-descent.md](endpoint-descent.md). A nonzero bulk mass response and sine-law equality remain unresolved.

## Inherited boundary

The preceding unit's [mass matrix](../../adjoint-qcd2-sine-law-2/work/mass-matrix.md) and [bulk response](../../adjoint-qcd2-sine-law-2/work/bulk-response.md) are accepted as starting points. The ordered coefficient \(\alpha_{N,k}\) exists and is finite and nonnegative. At finite circumference, the massless ground response is a positive quadratic Clifford operator, but its independent weights are not fixed by center symmetry.

The previous [local cup](../../adjoint-qcd2-sine-law-2/work/general-cup.md) constructs the full fermionic fundamental operation at a particular rank by identifying a point of a finite hypergroup. Its [current induction](../../adjoint-qcd2-sine-law-2/work/current-cup-induction.md) uses domination by the full canonical expectation to obtain a finite current-circle source. The construction below replaces both steps by one all-rank mixed-induction formula. Extremality of the positive operation is unnecessary.

## Mixed-induction cup

Let \(\iota:B\to A\) be an irreducible finite-index local conformal inclusion. Work in the full unitary DHR category of \(B\), containing the canonical sector and the sector \(\lambda\) to be used. The two alpha inductions satisfy

$$
\alpha^\pm_\lambda\iota=\iota\lambda.
\tag{1}
$$

These are endomorphisms on the directed punctured-circle algebra; they need not be ordinary local sectors of the extension. The extension and charged-field formulas used here are [Bischoff–Del Vecchio–Giorgetti, arXiv:2107.09345v2, Lemma 3.2](https://arxiv.org/html/2107.09345v2#S3); the finite-index framework is [Böckenhauer–Evans–Kawahigashi, arXiv:math/9904109v2, §3.3](https://arxiv.org/html/math/9904109#S3.SS3).

Choose a standard conjugate solution

$$
R_\lambda\in\operatorname{Hom}(\mathrm{id},\bar\lambda\lambda),
\qquad R_\lambda^\dagger R_\lambda=d_\lambda I,
$$

and set

$$
\beta_\lambda=\alpha^+_{\bar\lambda}\alpha^-_\lambda,
\qquad
v_\lambda=\frac{\iota(R_\lambda)}{\sqrt{d_\lambda}},
\qquad
\Phi_\lambda(x)=v_\lambda^\dagger\beta_\lambda(x)v_\lambda.
\tag{2}
$$

Equation (2) is a normal unital completely positive map because \(\beta_\lambda\) is a star endomorphism and \(v_\lambda\) is an isometry. Moreover,

$$
\beta_\lambda(\iota(b))v_\lambda=v_\lambda\iota(b),
\qquad b\in B.
\tag{3}
$$

Thus \(\Phi_\lambda\) fixes \(B\) pointwise and is \(B\)-bimodular. This is an explicit dilation, rather than positivity inferred from a list of proposed eigenvalues.

## Charged-field coefficient

Use braiding \(c_{a,b}:ab\to ba\). For an irreducible branch \(a\) of the extension and a charged field \(\psi\in\operatorname{Hom}(\iota,\iota a)\), alpha induction gives

$$
\alpha^\pm_\lambda(\psi)=\iota(c^\mp_{a,\lambda})\psi,
\qquad c^-_{a,\lambda}=c_{\lambda,a}^{-1}.
\tag{4}
$$

Applying the two inductions and moving the right cup past \(\psi\) gives

$$
\Phi_\lambda(\psi)
=\iota(F_{\lambda,a})\psi,
$$

$$
F_{\lambda,a}
=\frac1{d_\lambda}
R_\lambda^\dagger
\bar\lambda(c_{a,\lambda})
c_{\bar\lambda,a}^{-1}
a(R_\lambda).
\tag{5}
$$

The needed naturality relation is

$$
c_{\bar\lambda,a}^{-1}a(R_\lambda)
=\bar\lambda(c_{\lambda,a})R_\lambda.
\tag{6}
$$

Indeed, the hexagon gives \(c_{\bar\lambda\lambda,a}=c_{\bar\lambda,a}\bar\lambda(c_{\lambda,a})\), while naturality with the cup gives \(c_{\bar\lambda\lambda,a}R_\lambda=a(R_\lambda)\). Consequently

$$
F_{\lambda,a}
=\frac1{d_\lambda}
R_\lambda^\dagger
\bar\lambda(c_{a,\lambda}c_{\lambda,a})
R_\lambda
=\frac{S_{\lambda a}}{d_\lambda S_{0a}}I_a.
\tag{7}
$$

The last equality is the normalized categorical partial trace of monodromy. Its scalar normalization can also be checked by taking the remaining \(a\)-trace: the Hopf link has value \(S_{\lambda a}/S_{00}\), whereas \(d_a=S_{0a}/S_{00}\). This proves

$$
\boxed{\displaystyle
\Phi_\lambda(\psi)=
\frac{S_{\lambda a}}{d_\lambda S_{0a}}\psi.}
\tag{8}
$$

The same scalar acts on each branching multiplicity. Reversing both braiding conventions complex-conjugates the coefficient and reverses the center orientation.

Charged fields and \(B\) generate every local extension algebra. Formula (8), together with bimodularity, therefore makes the compressed map independent of the localization choices used to write (2), compatible under interval inclusion, and covariant under current transport. The endomorphism \(\beta_\lambda\) itself retains its chosen localization and may be solitonic; only its compressed operation is asserted to be a compatible local map.

The normalized maps obey the fusion identity

$$
\Phi_\lambda\Phi_\mu
=\sum_\nu
\frac{N_{\lambda\mu}^{\nu}d_\nu}{d_\lambda d_\mu}\Phi_\nu.
\tag{9}
$$

To prove (9), apply both sides to each charged-field channel using (8) and the Verlinde character product. The coefficients are nonnegative and sum to one by the quantum-dimension fusion identity. No injectivity or extremality of this representation of normalized fusion is required.

## Full fermion descent

Put \(d=N^2-1\), let \(\mathcal F_d\) be the adjoint Majorana net, and let \(\mathcal S\) be one spectator Majorana net. Use the local finite-index inclusion

$$
\widehat B=\mathrm{SU}(N)_N\otimes\mathrm{Ising}
\subset
\widehat A=(\mathcal F_d\widehat\otimes\mathcal S)^{\mathrm{even}}
=\mathrm{Spin}(N^2)_1.
\tag{10}
$$

Take \(\lambda=(\mathrm f,1)\), where \(\mathrm f\) is the fundamental SU(\(N\)) sector. Both \(\beta_\lambda\) and \(\Phi_\lambda\) fix the spectator-even subnet pointwise. The spectator descent from the inherited local-cup note therefore applies to both.

Explicitly, for an odd self-adjoint spectator unitary \(c\), the embedding

$$
\iota_c(a_{\mathrm e}+a_{\mathrm o})
=a_{\mathrm e}\otimes1+i\,a_{\mathrm o}\otimes c
\tag{11}
$$

identifies the full local fermion algebra with a subalgebra of \(\widehat A\). Bimodularity over the spectator-even factor preserves this subalgebra: its even part is the even relative commutant, and its odd part is the intertwiner space for \(b\mapsto cbc\). The result is independent of \(c\), because two choices differ by a spectator-even unitary. Thus \(\Phi_\lambda\) descends to a compatible grading-preserving local UCP map \(\phi_{\mathrm f}\).

The same argument applied to the endomorphism \(\beta_\lambda\), on a punctured circle with a fixed localization interval, yields a graded star endomorphism \(\beta_{\mathrm f}\). The cup \(R_\lambda\) lies in the SU(\(N\)) current subnet and descends unchanged. Hence the descended map has the explicit punctured matter dilation

$$
\phi_{\mathrm f}(a)=v_{\mathrm f}^\dagger
\beta_{\mathrm f}(a)v_{\mathrm f},
\qquad
v_{\mathrm f}=\frac{R_{\mathrm f}}{\sqrt{d_{\mathrm f}}},
\qquad
\beta_{\mathrm f}|_{\mathcal B}=\bar{\mathrm f}\mathrm f.
\tag{12}
$$

Here and below inclusion symbols in the cup are suppressed after identifying the current subnet with its image.

The spectator-encoded physical fermion belongs to the branch \((\mathrm{adj},\psi)\), where \(\psi\) is the Ising fermion. Formula (8) gives

$$
\boxed{\displaystyle
\phi_{\mathrm f}(\psi_L^A(f))
=r_N\psi_L^A(f),
\qquad
r_N=2\cos\frac{\pi}{N}-1,
\qquad
\phi_{\mathrm f}|_{\mathrm{SU}(N)_N}=\mathrm{id}.}
\tag{13}
$$

For the coefficient, set \(\theta=\pi/(2N)\). The fundamental quantum dimension is \(d_{\mathrm f}=\csc\theta\), and its modular character at the adjoint is \(d_{\mathrm f}-4\sin\theta\): the shifted adjoint weight replaces the two extreme vertices of the vacuum root set by their neighboring vertices. Dividing gives \(1-4\sin^2\theta=2\cos(\pi/N)-1\). This is an all-rank character calculation, with no fixed-rank enumeration.

The right algebra can be retained identically. Since the maps preserve grading, their graded tensor product with the right identity is UCP. A bounded, separately smeared left-right bilinear therefore gets the same factor \(r_N\). Passing this statement to the renormalized coincident mass density still requires the mass-source control appropriate to the physical state class; (13) itself concerns bounded CAR observables.

## Current-circle source

Let \(\pi_{\mathrm i}\) be a locally normal input representation on the punctured fermion algebra, with finite positive-energy current content. Equation (12) supplies

$$
\pi_{\mathrm s}=\pi_{\mathrm i}\beta_{\mathrm f},
\qquad
V=\pi_{\mathrm i}(v_{\mathrm f}),
\qquad
V^\dagger V=I.
\tag{14}
$$

This possibly nonminimal Stinespring source suffices. Its current restriction is exactly

$$
\boxed{\displaystyle
\pi_{\mathrm s}|_{\mathcal B}
=(\pi_{\mathrm i}|_{\mathcal B})(\bar{\mathrm f}\mathrm f)
=(\pi_{\mathrm i}|_{\mathcal B})(1\oplus\mathrm{adj}).}
\tag{15}
$$

The last fusion identity holds at level \(N\geq2\). The minimal source is a reducing subrepresentation. Thus there is no need to dominate the operation by the full canonical expectation and no need to compute its Haar weight.

For the Ramond affine module \(V_\rho\), where all \(N\) affine Dynkin labels of \(\rho\) are one, the envelope is \(V_\rho\oplus(V_\rho\star\mathrm{adj})\). There is a uniform explicit description. Index affine coordinates by \(i\in\mathbb Z_N\). Minuscule fundamental fusion moves one unit from \(i\) to \(i+1\); the conjugate fundamental moves one unit from \(j\) to \(j-1\). The first move empties coordinate \(i\), so the second move allows \(j\neq i\). Exactly \(j=i+1\) returns to \(\rho\). Therefore

$$
\rho\star\bar{\mathrm f}\star\mathrm f
=N\rho+
\sum_{i\in\mathbb Z_N}
\ \sum_{j\neq i,i+1}
\bigl[\rho-e_i+e_{i+1}-e_j+e_{j-1}\bigr].
\tag{16}
$$

Repeated labels in this expression retain their path multiplicity. Every displayed affine label is nonnegative and sums to \(N\). This finite module sum, with the unchanged right and multiplicity factors, is an all-rank source envelope. It is not a cutoff on affine grade or compact color.

The punctured current representation in (15) extends to the whole circle as this finite sum of integrable modules. Strong additivity and local normality extend (3) from the punctured current algebra to the whole current net. Hence its canonical Sugawara implementation obeys

$$
e^{itL_{0,\mathrm s}}V=Ve^{itL_{0,\mathrm i}},
\qquad
L_{0,\mathrm s}^{1/2}V=VL_{0,\mathrm i}^{1/2}
\tag{17}
$$

on the relevant domains. This is current-energy control, not an extension of the full source CAR to an ordinary NS or Ramond circle. The source modules contain unbounded compact charges among descendants. Sugawara only gives the moment inequality \(C_2(J_0)\leq2N L_0\), which becomes useful for physical endpoint energy after the endpoint generator has actually been identified.

## Center-winding character

The inherited [collar-normalizer construction](../../adjoint-qcd2-sine-law-2/work/center-cup.md) extends uniformly in rank once (13) is available. Let a smooth PSU(\(N\)) winding-one loop be supported in a collar, and put \(\epsilon=N-1\pmod2\). Its adjoint action winds \(N-1\) complex root planes. Its chiral CAR implementer \(W_\gamma\) therefore has parity \(\epsilon\).

Twisted fermionic duality makes

$$
u_J=W_\gamma\Gamma^\epsilon
\tag{18}
$$

a bounded collar-local unitary. It implements the simple-current spectral flow \(J\) on the current subnet, and lies in its multiplicity-one NS branch. That branch has parity \(\epsilon\); in (10) it is \((J,\psi^\epsilon)\). The normalized fundamental Hopf character is \(\zeta=e^{2\pi i/N}\), after fixing the winding orientation. Consequently

$$
\phi_{\mathrm f}(u_J)=\zeta u_J,
\qquad
\pi_{\mathrm s}(u_J)V=\zeta V\pi_{\mathrm i}(u_J).
\tag{19}
$$

The second relation follows because a unitary mapped to a unitary lies in the multiplicative domain. In the two-chiral CAR representation use total fermion parity, as in the inherited construction. The physical even vector winding operator is

$$
W_{\mathrm{vec}}=\kappa(-1)^\epsilon u_Lu_R,
\tag{20}
$$

where \(\kappa\) is fixed by the actual input gauge implementation. The right map is the identity, so

$$
\pi_{\mathrm s}(W_{\mathrm{vec}})V
=\zeta V\pi_{\mathrm i}(W_{\mathrm{vec}}).
\tag{21}
$$

Periodic SU(\(N\)) transformations are in the current multiplicative domain. Moving the collar or changing the profile therefore preserves (21). The \(N\)th winding lifts to a periodic coroot transformation and \(\zeta^N=1\), so the calibrated coroot relation is retained. The matter-source transition character is \(q\mapsto\zeta^q\).

Equation (21) does not identify the matter normalizer with the unreduced gauge-only electric center. Tensoring \(V\) with the identity on the original gauge links still cannot change link N-ality. A source gauge bundle realizing (21), its electric connection, and a controlled physical reclosure remain required.

## Quantitative sine-residual test

A separate useful consequence of the inherited fusion matrix is a sharp criterion for the dynamical matching still missing. Let

$$
D_t=\sum_{j=1}^{N-1}t_j\left(n_j-\frac12\right),
\qquad
\mathcal T=
2\sum_{j=1}^{N-2}\sigma_j^-\sigma_{j+1}^+
+\sqrt2(\sigma_1^++\sigma_{N-1}^-).
$$

Here \(\mathcal T\) is the folded fundamental fusion matrix, not a spatial-lattice Hamiltonian. For the Dirichlet discrete Laplacian

$$
(At)_j=2t_j-t_{j-1}-t_{j+1},
\qquad t_0=t_N=0,
$$

the same local commutator calculation as in the inherited [category derivation](../../adjoint-qcd2-sine-law/work/interpolation-category.md) gives the general identity

$$
[\mathcal T^\dagger,[\mathcal T,D_t]]=4D_{At}.
\tag{22}
$$

Write \(s_j=\sin(\pi j/N)\), \(\lambda_q=4\sin^2(q\pi/(2N))\), and

$$
\mathcal R_t=
[\mathcal T^\dagger,[\mathcal T,D_t]]
-4\lambda_1D_t.
$$

With normalized matrix trace \(\tau\), one has \(\|D_v\|_{2,\tau}=\|v\|_2/2\). The spectral gap of \(A\) therefore gives, for \(N\geq3\),

$$
\boxed{\displaystyle
\left\|t-\frac{\langle s,t\rangle}{\langle s,s\rangle}s\right\|_2
\leq
\frac{\|\mathcal R_t\|_{2,\tau}}
{2(\lambda_2-\lambda_1)}.}
\tag{23}
$$

At \(N=2\) the weight space already has dimension one. Thus an actual vacuum-response Ward residual \(o(gL)\) forces the finite-circle weights into the sine ray up to \(o(gL)\), provided their response is described by the inherited quadratic Clifford matrix. An extensive positive amplitude and identification with the bulk-first derivative remain separate requirements.

The local UCP mass multiplier (13) does not by itself prove the physical matrix identity \(\mathcal R_t=o(gL)\). It is an encircling relation in the local algebra. Producing the appropriate action on actual bulk vacuum branches requires the source electric construction and dynamical selection or exhaustion of the relevant branch representation. The inherited finite-circle obstruction already forbids promoting this local operation to an exact charged ground-space channel at arbitrary circumference.

## Remaining task

The present advance supplies, at every rank, the positive full-fermion operation, a bounded normalized punctured matter cup, the finite current-circle envelope, and the calibrated matter winding character. The subsequent [source and output construction](endpoint-descent.md) supplies its physical reclosure with a fixed-collar energy estimate. Positive normalized fusion and the mass eigenvalue still do not select a unique physical phase module. A proof of the sine profile must control competing tangent branches and a nonzero mass amplitude. No conclusion \(\alpha_{N,k}>0\), and no value of \(c_N\), is claimed here.

The follow-up [antisymmetric cup calculation](antisymmetric-cup.md) applies the same construction to every \(\omega_k\). Its exact mass coefficient is \(1-2\tan(\pi/(2N))\sin(\pi k/N)\), with winding character \(\zeta^k\). If these operations admit physical tangent reclosure, they give a sine upper envelope in terms of the centered neutral response; saturation remains a separate dynamical requirement.
