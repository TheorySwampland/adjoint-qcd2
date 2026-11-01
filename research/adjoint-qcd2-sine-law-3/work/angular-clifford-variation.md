# Clifford-correlated angular tangent variations

Status: a general-rank physical variational construction. Smooth matrix-valued functions of the normalized commuting cubic coordinates produce actual tangent vectors, including Clifford-correlated neutral vectors and definite charged vectors. Their response defines a bounded, center-resolved angular trial operator. A scalar neutral minimizer must be stationary for this operator; a nonzero angular mixed response gives an explicit improving tangent trial. The construction neither proves that the scalar family is minimizing nor computes the trial operator. A separate exact result makes scalarization mass preserving within the strongly joint-cubic-reduced class, up to finitely many zero-frequency terms. The available angular family is only approximately reduced, so that result is not promoted to an unrestricted bulk scalarization theorem. These derivations await independent review.

The subsequent [primary-kernel calculation](angular-primary-kernel.md) evaluates the Clifford structure for the Gaussian-reduced input: all its macroscopic bivector mixed responses vanish, and scalar optimization is exact inside that angular model. This refinement does not cover the raw exact-ground input without angular reduction or establish full-tangent exhaustion.

## Input and admissible symbol

Use the actual commuting coordinates from [primary-code-energy.md](primary-code-energy.md):

$$
D_h=c+\sum_{i=1}^{r}Q_i(h)^2\asymp_N1+L_0,
\qquad S_i(h)=Q_i(h)D_h^{-1/2},
\qquad r=N-1.
\tag{1}
$$

Let \(X_L\geq0\) be either the exact current ground or one of the scalar angular amplitudes \(Z_{u_L}\) from [cubic-angular-instrument.md](cubic-angular-instrument.md), with \(u_L\to\infty\) and \(u_L=o(K_L)\), \(K_L\asymp_NgL\). Write \(s_L=g^2L\) and \(h_L=H_{0,L}^{\rm loc}-E_*(L)\). These inputs obey

$$
\|X_L\|_2=1,\qquad h_L[X_L]=o(s_L),\qquad
\operatorname{Tr}X_L^2D_h^{-1/2}\leq C_N/K_L,
\qquad
\operatorname{Tr}X_L^2(1+L_0)\leq C_NK_L^2.
\tag{2}
$$

All traces include holonomy integration. The retained current and radial energy budgets also hold on these inputs. The full physical operator amplitude is initially \(X_L\otimes I\), with normalized Clifford trace \(\tau\).

An admissible symbol \(A(s)\) is a smooth bounded \(\mathrm{Cl}_r\)-valued function on a neighborhood of the closed unit ball, continued smoothly with compact support if Fourier estimates are used. Define

$$
Z_{A,L}=A(S(h))(X_L(h)\otimes I).
\tag{3}
$$

The symbols have no additional explicit dependence on holonomy. Thus their radial variation is through the already controlled \(S(h)\). Each commutes with \(D_h,L_0\), and the residual compact Cartan. Gauge/Weyl covariance is inherited from the joint \(Q_i\) calculus.

The physical center acts jointly on the argument \(s\) and the Clifford generators. Denote this induced symbol action by \(\mathscr C\). A symbol satisfying

$$
\mathscr C A=\zeta^k A,
\qquad \zeta=e^{2\pi i/N},
\tag{4}
$$

gives a physical vector in revised sector \(k\). Projection onto (4) is the finite Coxeter average. Both fermion parities are available; a symbol can additionally be chosen homogeneous in Clifford parity. In particular, neutral even matrix-valued symbols are genuine Clifford-correlated variations within the reference sector.

## Direct-amplitude energy estimate

The output (3) is an operator amplitude, not the square root of a postselected density. This avoids a Sylvester inverse-density derivative. Choose \(a>\|A\|_\infty\) and complete it to two Kraus operators

$$
K_1=A(S)/a,
\qquad
K_2=\sqrt{I-A(S)^\dagger A(S)/a^2},
\qquad
K_1^\dagger K_1+K_2^\dagger K_2=I.
\tag{5}
$$

The strict inequality makes the second symbol smooth. If \(A\) has definite charge \(k\), then \(A^\dagger A\) and \(K_2\) are neutral. The two direct amplitudes \(K_a(X_L\otimes I)\) are therefore in definite physical sectors, and their norms add to one. The common massless ground energy \(E_*(L)\) applies to both.

For one current annihilator \(J\), the exact derivation identity is

$$
[J,K_aX]=K_a[J,X]+[J,K_a]X.
$$

Put \(d_J=\|[J,X]\|_2^2\) and \(a_J=\sum_a\|[J,K_a]X\|_2^2\). Completeness in (5) gives, before normal ordering,

$$
\sum_a\|[J,K_aX]\|_2^2-d_J
=a_J+2\operatorname{Re}
\sum_a\langle K_a[J,X],[J,K_a]X\rangle
\leq a_J+2\sqrt{d_Ja_J}.
\tag{6}
$$

The same identity holds for the radial derivative. The common normal-ordering scalar cancels because the total norm is unchanged. The free covariant term and zero-current drift are preserved in the Kraus sum, because each \(K_a\) commutes with them. This direct-amplitude estimate does not require positivity of the individual amplitudes.

For completeness, the symbol bound is obtained from the divided-current estimate of cubic-angular-instrument.md. Expand a smooth matrix symbol as a Fourier integral in \(s\), with its finite Clifford matrices kept as coefficients. Duhamel's formula for \(e^{it\cdot S}\), followed by weighted Cauchy–Schwarz in the Fourier integral, gives

$$
\sum_{\nu:p_\nu>0,a}
\frac{\|[J_\nu,K_a]\,(X_L\otimes I)\|_2^2}{p_\nu^2}
\leq C_A\operatorname{Tr}(X_L^2D_h^{-1/2})
\leq C_A/K_L.
\tag{7}
$$

One may take \(C_A\) to depend on the first Fourier moments of the two Kraus symbols. Finite Clifford coefficients introduce only rank-dependent constants. All intermediate Fourier unitaries commute with \(D_h\). The hard-tail proof is therefore unchanged: it yields \(a_n\leq C_A n^2b_n\), \(\sum_{n>0}nb_n\leq C_A\), and uses \(d_n\leq4v_n+C_Nn\), \(\sum_nv_n\leq C_NK_L^2\). Splitting at \(M\asymp K_L\) gives a convergent normal-ordered difference bounded by \(C_As_L(K_L^{-1/2}+K_L^{-1})\). No raw creation-side logarithm is inserted.

The radial derivative bound follows from \(\sum_i|\nabla_hS_i|^2\leq C_ND_h^{-1}\) in the same way. The exact covariant frequencies in (7) cancel before wall estimates; zero-frequency stabilizers commute with the symbol. Thus the inherited interior-core closure and wall-capacity argument apply to (3)–(5).

Combining these statements proves

$$
\sum_{a=1}^2 h_L[K_a(X_L\otimes I)]
\leq h_L[X_L]+C_As_L\left(K_L^{-1/2}+K_L^{-1}\right).
\tag{8}
$$

Each term on the left is nonnegative. Consequently

$$
\boxed{\quad
h_L[Z_{A,L}]
\leq a^2h_L[X_L]
+a^2C_As_L\left(K_L^{-1/2}+K_L^{-1}\right)
=o(L).
\quad}
\tag{9}
$$

Here \(g\) is fixed. If \(\liminf_L\|Z_{A,L}\|_2>0\), normalization produces an actual tangent family in sector \(k\). A branch whose norm tends to zero is not silently normalized.

## A selected Clifford filter

A useful neutral example is a smooth Hermitian even symbol \(H(s)\) with \(\tau(H(s))=0\) pointwise and \(\mathscr C H=H\). For \(|\varepsilon|\|H\|_\infty<1\), put

$$
F_\pm(S)=\sqrt{I\pm\varepsilon H(S)},
\qquad
Z_{\pm,L}=F_\pm(S)(X_L\otimes I).
\tag{10}
$$

The Kraus pair is \(F_+/\sqrt2,F_-/\sqrt2\). Its two probabilities are exactly \(1/2\), since the input is scalar in the Clifford factor. Hence \(\|Z_{\pm,L}\|_2=1\), both vectors are neutral, and (9) applies to each. These selected filters can change the Clifford population even when the current amplitude reduces the angular coordinates. They are not the asymptotically trivial operation of merely conjugating a scalar amplitude by a fixed matrix function of coordinates with which it already commutes.

For a fixed physical band, \(F_\pm=I\pm\varepsilon H/2+O(\varepsilon^2)\) in operator norm, so the response has a controlled finite-band expansion. The full response can instead be handled by the bounded trial operator below, without exchanging a density-square-root derivative with the thermodynamic limit.

## The center-resolved angular trial operator

Define the probability measure \(\mu_L\) on the closed unit ball by

$$
\int b(s)\,d\mu_L(s)
=\int J(h)\operatorname{Tr}\bigl(X_L(h)^2b(S(h))\bigr)\,dh.
\tag{11}
$$

For two symbols, their exact vector inner product is

$$
\langle Z_{A,L},Z_{B,L}\rangle
=\int\tau(A(s)^\dagger B(s))\,d\mu_L(s).
\tag{12}
$$

The measure is Coxeter invariant. Pass to a weakly convergent subsequence \(\mu_L\to\mu\). Since \(1-|S|^2=cD_h^{-1}\) and (2) makes its expectation vanish, \(\mu\) is supported on the unit sphere. No finite angular support or orbit is assumed.

Choose a countable dense set of smooth symbols and pass to a further common subsequence for their physical mass-band matrix elements. Equation (9), the common-domain mass form bound, and the complete tangent-source theorem give a well-defined bounded sesquilinear response form on

$$
\mathcal H_{\rm ang}=L^2(\mu;\mathrm{Cl}_r),
\tag{13}
$$

with null-norm symbols quotiented out. Equivalently, define diagonal response limits on the actual normalized tangent families and polarize. The form bound makes a null-norm, \(o(L)\)-energy sequence contribute zero. The ordered band removal is the inherited physical source limit; it is not replaced by an equal-time ultraviolet norm.

Write \(M_{\rm ang}\) for the resulting self-adjoint operator. If \(A_0=-\beta_0\geq0\) is the absolute neutral mass minimum, the inherited absolute tangent-response bound gives

$$
\boxed{\qquad -A_0I\leq M_{\rm ang}\leq A_0I.\qquad}
\tag{14}
$$

It commutes with the induced center and fermion parity. The character subspace \(\mathcal H_{{\rm ang},k}\) consists of symbols obeying (4), and

$$
\boxed{\qquad
\beta_k\leq\inf\operatorname{spec}
\left(M_{\rm ang}|_{\mathcal H_{{\rm ang},k}}\right).
\qquad}
\tag{15}
$$

Every sector has a nonzero reference symbol: the constant Clifford identity supplies sector zero, while the complex Coxeter eigenvectors among the Clifford generators supply every nontrivial character with a fixed positive norm. Equation (15) is a physical variational bound. It asserts neither exhaustion of the tangent class nor equality with its optimized sector response. The trial operator can depend on the chosen scalar input family and subsequence.

## Neutral stationarity and a concrete improvement

Let \(\mathbf1\) be the normalized constant identity symbol and put \(a_X=\langle\mathbf1,M_{\rm ang}\mathbf1\rangle\). If the scalar input family attains the full neutral minimum, then \(a_X=\beta_0\). Positivity of \(M_{\rm ang}-\beta_0I\) gives

$$
\boxed{\qquad
M_{\rm ang}\mathbf1=\beta_0\mathbf1.
\qquad}
\tag{16}
$$

Thus every neutral smooth symbol with \(\int\tau(A)\,d\mu=0\), in particular every pointwise Clifford-traceless angular symbol, must satisfy

$$
\langle A,M_{\rm ang}\mathbf1\rangle=0.
\tag{17}
$$

This is an actual collective tangent stationarity condition. It is stronger than stability under constant Clifford changes, but it does not presume that a scalar neutral minimizer exists.

There is a quantitative version for a scalar family with defect \(\delta_X=a_X-\beta_0\). For any unit neutral symbol \(A\perp\mathbf1\),

$$
\boxed{\quad
|\langle A,M_{\rm ang}\mathbf1\rangle|^2
\leq2A_0\delta_X.
\quad}
\tag{18}
$$

Conversely, let \(b=\langle A,M_{\rm ang}\mathbf1\rangle\neq0\) and \(c_A=\langle A,M_{\rm ang}A\rangle\). The two-dimensional angular trial space gives the explicit physical improvement

$$
\beta_0\leq
\frac{a_X+c_A-\sqrt{(a_X-c_A)^2+4|b|^2}}2
<a_X.
\tag{19}
$$

All fixed linear combinations in this space remain tangent by (9) and positivity of the excess-energy form. No derivative of a small density eigenvalue appears. The mixed element in (17) is the ordered limit of the actual physical-band expression

$$
\frac1L\langle A(S)(X_L\otimes I),
V_{Q,L}(X_L\otimes I)\rangle.
\tag{20}
$$

For a scalar input, only scalar and Clifford-bivector components of \(A\) can couple in (20), because the physical mass map has two Clifford-linear fermion factors. Determining these angular mixed responses is the remaining dynamical calculation. Their nonzero value is not inferred from the finite-grade counterexample in [neutral-mass-instability.md](neutral-mass-instability.md).

## Exact scalarization on a joint-cubic-reduced class

There is a useful positive result that explains which coherence the unrestricted scalarization obstruction requires. Suppose a positive neutral physical amplitude \(P(h)\) strongly commutes with every \(Q_i(h)\otimes I\), and set

$$
R(h)=\sqrt{(\operatorname{id}\otimes\tau)(P(h)^2)}.
\tag{21}
$$

Then \(R\otimes I\) is normalized whenever \(P\) is, has no greater massless energy by the inherited scalar reduction, and also reduces all \(Q_i\).

At fixed holonomy, work first in finite joint spectral blocks. For a nonzero covariant frequency \(p_\nu\), the exact Ward identity gives

$$
E(q)F_{i,\nu}E(q')
=\frac{q_i'-q_i}{\sqrt\kappa\,p_\nu}
E(q)J_\nu E(q').
\tag{22}
$$

Thus the entire Clifford-linear primary on that block is one rectangular current operator times one Clifford vector:

$$
E(q)F_\nu E(q')
=J_\nu(q,q')\otimes c(v),
\qquad
v=\frac{q'-q}{\sqrt\kappa\,p_\nu}.
\tag{23}
$$

When the block is nonzero, \(v\neq0\), and \(c(v)/|v|\) is a Hermitian Clifford unitary. Apply Lieb joint concavity to the pair \(P(q)^2\) and \(c(v)\alpha(P(q')^2)c(v)/|v|^2\), twirling only the Clifford factor and keeping the rectangular current operator fixed. Both marginal expectations are those in (21). Therefore every positive pair contribution obeys

$$
\begin{aligned}
&\operatorname{Tr}_{\tau}
P(q)[J_\nu(q,q')\otimes c(v)]\alpha(P(q'))
[J_\nu(q,q')^\dagger\otimes c(v)]\\
&\hspace{1cm}\leq
|v|^2\operatorname{Tr}
R(q)J_\nu(q,q')R(q')J_\nu(q,q')^\dagger.
\end{aligned}
\tag{24}
$$

The right side is exactly the corresponding scalar-current mass Gram term. Summing proves exact mass-overlap preservation for all nonzero-frequency contributions. No lower bound on \(|p_\nu|\) is used: its appearance in (23) is an exact block identity, not a small-denominator estimate.

At any holonomy only finitely many covariant frequencies vanish, with a rank-dependent bound on their count. Their actual fermion modes are bounded by the CAR. Hence their entire integrated mass-band contribution is bounded by \(C_N\|P\|_2^2\), independent of circumference. Finite-grade Hilbert–Schmidt approximation extends the bounded-band inequality to general reducing amplitudes. Consequently

$$
\boxed{\qquad
m_{Q,L}[R\otimes I]
\leq m_{Q,L}[P]+C_N\|P\|_2^2.
\qquad}
\tag{25}
$$

For a normalized **joint-cubic-reduced tangent family**, the error in (25) vanishes after division by \(L\), followed by the inherited band limit. Thus scalarization is exact for the optimized neutral response restricted to that class. This does not assert existence of such a tangent family. It also does not contradict the earlier finite-grade obstruction: zero-frequency terms and non-reducing coherence were not removed there.

The Gaussian angular construction only controls \([S_i,Z_u]\), with an admissible resolution coarser than \(K_L^{-1/2}\). It does not give strong reduction by the unscaled \(Q_i\). Replacing (25)'s hypothesis by that available estimate would require control of the unresolved near-diagonal angular primary pairs. The new variational space (13) and stationarity test (16) remain valid without making that replacement.
