# The physical angular mass kernel

Status: an explicit calculation of the angular trial operator on the Gaussian-reduced tangent family. Its primary response has a positive matrix-valued pair measure. The cubic curl identity makes that measure a real chord projector away from the angular diagonal; adjoint-pair symmetry makes its diagonal part real as well. Every Clifford-traceless angular mixed response from the scalar input therefore vanishes. Scalarization is variationally exact **inside this angular trial model**. This does not cover the raw exact ground without angular reduction, exhaust the physical tangent class, or prove a nonzero pair measure or sine-law equality. The derivation awaits independent review.

## Actual input and ordered band

Use the positive scalar amplitudes \(X_L=Z_{u_L}\), with \(u_L\to\infty\), \(u_L=o(K_L)\), and \(K_L\asymp_NgL\), constructed in [cubic-angular-instrument.md](cubic-angular-instrument.md). They are physical neutral tangent amplitudes and obey

$$
[D_h,X_L]=0,\qquad
\sum_i\|[S_i,X_L]\|_2^2\leq\frac{r}{2u_L},
\qquad r=N-1.
\tag{1}
$$

Put \(T_L=D_h^{1/2}/K_L\), \(x=(t,s)\), and \(q_i(x)=ts_i\), so \(Q_i/K_L=T_LS_i\). The preserved exact-ground radial moments give a uniform second moment for \(T_L\) and polynomial lower tails. The angular limit is the sphere-supported law \(\mu\) used in [angular-clifford-variation.md](angular-clifford-variation.md).

Fix a physical mass band \(Q\) before taking \(L\to\infty\). Write its Clifford-linear fields as

$$
\mathsf F_{Q,\nu}=\sum_iF_{i,Q,\nu}\otimes c_i.
\tag{2}
$$

Absorb the positive band weight and fixed positive mass normalization into the coefficients. The band retains conjugate modes with equal weights, so \(F_{i,Q,\bar\nu}=F_{i,Q,\nu}^\dagger\). Each coefficient is bounded uniformly in the mode; there are \(O_{N,Q/g}(K_L)\) retained modes. Scalar band multiplication preserves

$$
[D_h,F_{i,Q,\nu}]=-p_\nu F_{i,Q,\nu},\qquad
[Q_i,F_{j,Q,\nu}]=[Q_j,F_{i,Q,\nu}],
\qquad |p_\nu|\leq C_{N,Q/g}K_L.
\tag{3}
$$

No division by \(p_\nu\) will be used. Zero-frequency stabilizers consequently cause no singularity.

## A positive limiting pair measure

For smooth compactly supported scalar tests \(f(x),g(x)\), define

$$
\Gamma_{ij,Q,L}(f,g)
=\frac1L\sum_\nu\int J(h)\operatorname{Tr}
X_L f(T_L,S)F_{i,Q,\nu}
X_L g(T_L,S)F_{j,Q,\nu}^\dagger\,dh.
\tag{4}
$$

This is not being declared a positive measure at finite circumference. Since \(X_L\) commutes with \(T_L\), Fourier calculus in \(s\) and (1) give

$$
\|[f(T_L,S),X_L]\|_2\longrightarrow0
\tag{5}
$$

for each fixed smooth test. For \(f,g\geq0\), with smooth square roots, replace \(X_Lf,X_Lg\) by

$$
P_f=\sqrt f\,X_L\sqrt f,\qquad P_g=\sqrt g\,X_L\sqrt g.
$$

The normalized error in (4) is at most

$$
C_{N,Q/g,f,g}
\bigl(\|[X_L,\sqrt f]\|_2+\|[X_L,\sqrt g]\|_2\bigr)=o(1).
\tag{6}
$$

Each fermion coefficient has a uniform operator norm, and the \(O(L)\) mode count cancels the prefactor \(1/L\). There is no extra occupied-grade factor. After replacement, the matrix with entries
\(\sum_\nu\operatorname{Tr}P_fF_{i,Q,\nu}P_gF_{j,Q,\nu}^\dagger/L\)
is positive: its quadratic form is a sum of squared Hilbert–Schmidt norms.

Thus a common subsequential limit of (4) defines a positive matrix-valued Radon measure \(d\boldsymbol\Gamma_Q(x,x')\). On a compact set, this extension can be constructed using positive partitions of unity in the two variables. Their total trace pairing is bounded by the constant-test pairing; refinements give the positive extension, and polarization gives its matrix entries. No positive joint measure for a noncommuting finite-circle amplitude is assumed.

The radial tails remain controlled after the primary insertions. For a radial cutoff \(f\), Hilbert–Schmidt Cauchy gives

$$
|\Gamma_{ij,Q,L}(f,1)|
\leq C_{N,Q/g}\|X_Lf(T_L)\|_2.
\tag{7}
$$

The preserved lower and upper one-point moments make this small uniformly near \(t=0\) and at large \(t\). The second coordinate has the same bound. Hence the limiting pair measure is finite and tight and has no mass at zero radius. These estimates are made at fixed physical band.

## Radial equality and the weak curl

Because \(X_L\) commutes with \(D_h\), the first Ward identity in (3) gives

$$
\Gamma_{ij,Q,L}(t^2f,g)-\Gamma_{ij,Q,L}(f,t^2g)
=-\frac1{LK_L^2}\sum_\nu p_\nu
\operatorname{Tr}X_LfF_{i,Q,\nu}X_LgF_{j,Q,\nu}^\dagger.
\tag{8}
$$

The right side tends to zero by the band bound on \(p_\nu\). Consequently,

$$
\operatorname{supp}\boldsymbol\Gamma_Q
\subseteq\{t=t'>0\}.
\tag{9}
$$

On compact radial supports, \([Q_i/K_L,X_L]=T_L[S_i,X_L]\) has vanishing Hilbert–Schmidt norm. Move this normalized coordinate through the neighboring \(X_L\) in (4), using (6) to bound the error. The exact curl identity in (3) then gives

$$
\boxed{\quad
(q_i(x)-q_i(x'))\,d\Gamma_{j\ell,Q}
=(q_j(x)-q_j(x'))\,d\Gamma_{i\ell,Q}.
\quad}
\tag{10}
$$

All coordinate factors in the error are bounded on the chosen radial support; tightness removes that restriction. This is a weak identity for the actual measure, not a differential equation on an assumed smooth angular density.

On (9), the vector in (10) is \(t(s-s')\). Away from \(s=s'\), every column of the positive Hermitian matrix measure is parallel to this nonzero real vector. With its trace measure as reference, its density is therefore

$$
\boxed{\quad
G_Q(x,x')=
\frac{(s-s')(s-s')^{\mathsf T}}{|s-s'|^2},
\qquad s\neq s'.
\quad}
\tag{11}
$$

The statement is first proved away from the diagonal. Its diagonal part is retained rather than estimated by dividing by a small angular separation.

## The diagonal part is real

Adjoint pairing and cyclicity give the exact finite-circle exchange relation

$$
\Gamma_{ij,Q,L}(f,g)=\Gamma_{ji,Q,L}(g,f).
\tag{12}
$$

No commutation of \(X_L\) with the tests is needed for (12). The limiting measure satisfies
\(d\Gamma_{ij,Q}(x,x')=d\Gamma_{ji,Q}(x',x)\).
On \(t=t'\) and \(s=s'\), exchange fixes the base point, so the diagonal matrix measure is symmetric. Positivity already makes it Hermitian; it is therefore real symmetric. This eliminates an imaginary bivector measure on the unresolved diagonal without eliminating its scalar mass weight.

Push the measure to its two angular variables. Write its trace measure as \(\pi_Q\) and its matrix density as \(G_Q(s,s')\). Then

$$
G_Q\geq0,\qquad G_Q^{\mathsf T}=G_Q\text{ is real},
\qquad \operatorname{tr}G_Q=1
\quad\pi_Q\text{-almost everywhere}.
\tag{13}
$$

The trace measure is symmetric under exchange, and (11) survives radial integration.

The separate [angular Dirac calculation](angular-dirac-mass.md) also fixes the diagonal direction:

$$
G_Q(s,s)s=0
\tag{14}
$$

on the diagonal component, in the same ordered limits. Indeed the off-diagonal chord map already intertwines \(c(s')\) with \(c(s)\). On the diagonal the remaining Dirac commutator applied to the identity is \(-2c(G_Qs)\); the actual commutation annihilates it. A diagonal contribution is therefore a mixture of reflections in directions tangent to the sphere.

## The physical reflection kernel

For matrix symbols \(A,B\), expand their Clifford coefficients and use (5) to move the coefficient of \(B(S)\) past \(X_L\). The fixed-band mass form becomes

$$
\boxed{\quad
\langle A,M_{{\rm ang},Q}B\rangle
=-\int\pi_Q(ds,ds')\,
\tau\!\left[A(s)^\dagger
\mathcal T_{G_Q(s,s')}(B(s'))\right],
\quad}
\tag{15}
$$

where the physical grading remains explicit:

$$
\mathcal T_G(B)=\sum_{i,j}G_{ij}c_i\alpha(B)c_j.
\tag{16}
$$

For real positive \(G\) of trace one, diagonalize
\(G=\sum_a\lambda_av_av_a^{\mathsf T}\) with real unit vectors. Then

$$
\mathcal T_G(B)=\sum_a\lambda_a c(v_a)\alpha(B)c(v_a),
\qquad\lambda_a\geq0,\quad\sum_a\lambda_a=1.
\tag{17}
$$

Each summand is a trace-preserving star automorphism. Thus this map is unital, completely positive, trace preserving, and contractive in the Clifford Hilbert–Schmidt norm. Away from the diagonal it is the single Pin hyperplane reflection

$$
\mathcal T_{s,s'}(B)
=c\!\left(\frac{s-s'}{|s-s'|}\right)
\alpha(B)
c\!\left(\frac{s-s'}{|s-s'|}\right),
\qquad
\mathcal T_{s,s'}(c(s'))=c(s).
\tag{18}
$$

“Reflection” here means this explicit Clifford automorphism, not an additional spatial reflection-positivity assumption.

Choose the inherited increasing physical bands. Their matrix pair measures increase in the positive-matrix sense; their total trace is the scalar input's positive band Gram. The absolute tangent-response bound makes these trace masses uniformly finite. Their angular pushforwards therefore have a finite positive limit, with trace \(\pi\) and real positive density \(G\). The exchange, chord, and diagonal identities survive. The physical source theorem identifies the limiting form with \(M_{\rm ang}\) of angular-clifford-variation.md. The order is fixed band, circumference limit, then band removal.

## Every angular bivector mixed response vanishes

The real symmetric matrix in (13) obeys

$$
\sum_{i,j}G_{ij}c_ic_j=I.
\tag{19}
$$

Hence \(M_{\rm ang}\) preserves the scalar angular subspace. In particular, every pointwise Clifford-traceless symbol satisfies

$$
\boxed{\qquad
\langle A,M_{\rm ang}\mathbf1\rangle=0.
\qquad}
\tag{20}
$$

This includes every Coxeter-averaged bivector \(i h_{ij}(s)c_ic_j\), both radial and tangential. Such symbols supply no independent nonzero mixed response or first-order improvement on the Gaussian-reduced family. The conclusion uses asymptotic reduction, the cubic curl, and the actual adjoint-pair symmetry together; it does not follow from a CAR norm.

A scalar angular variation can remain. Let \(r(s)\) be the density of the first marginal of \(\pi\) with respect to \(\mu\). This density exists in \(L^2(\mu)\), since the bounded response form makes \(f\mapsto\int f(s)\pi(ds,ds')\) a bounded functional on \(L^2(\mu)\). Then

$$
M_{\rm ang}\mathbf1=-r(s)I,\qquad
-\langle\mathbf1,M_{\rm ang}\mathbf1\rangle
=\int r\,d\mu=\pi(\mathbb S^{r-1}\times\mathbb S^{r-1}).
\tag{21}
$$

The identity input is a neutral angular minimizer exactly when \(r(s)\) is constant almost everywhere. Necessity is the eigenvector stationarity proved in angular-clifford-variation.md. For sufficiency, symmetric marginals \(a\mu\) make the scalar kernel divided by \(a\) a reversible Markov contraction; (17) gives the same bound for the full Clifford form, attained by \(I\). If \(a=0\), the pair measure is zero. The actual row mass is not evaluated here.

## Scalar optimization inside the trial model

For any symbol \(A\), put \(a(s)=\sqrt{\tau(A(s)^\dagger A(s))}\). Equation (17) and Cauchy–Schwarz give

$$
\left|\tau\!\left[A(s)^\dagger\mathcal T_G(A(s'))\right]\right|
\leq a(s)a(s').
$$

Consequently,

$$
\boxed{\quad
\langle A,M_{\rm ang}A\rangle
\geq\langle aI,M_{\rm ang}(aI)\rangle,
\qquad\|aI\|=\|A\|.
\quad}
\tag{22}
$$

If \(A\) has a definite center character, \(a\) is center invariant. Approximate it by the smooth positive symbols
\(\sqrt{\tau(A^\dagger A)+\varepsilon^2}\), taking their physical tangent limits before \(\varepsilon\downarrow0\). Boundedness of \(M_{\rm ang}\) then proves (22) without assigning the original domain estimate to a nonsmooth symbol.

Thus the neutral angular infimum equals its scalar angular infimum. Charged sectors use the same positive pair measure with the Pin transport and the center-character constraint. Their angular minima cannot lie below this neutral angular infimum. This is an actual variational model derived from (1), not a classification of all physical tangent phases.

## Remaining dynamical boundary

The measure \(\pi\) may vanish. Positivity, the chord formula, and scalar optimality give neither its mass nor a positive coefficient. Even if it is nonzero, the charged spectrum depends on the measure's angular support and weights and on the diagonal tangent-reflection mixture. The reflection geometry alone does not impose a sine spectrum.

The proof requires (1). It does not apply to the raw exact ground merely because that state has the same radial moments, and angular observation has not been proved to preserve its mass response. It also does not control circumference-dependent symbols at the critical angular resolution, whose derivative cost can grow beyond the fixed-symbol tangent bound. The finite-energy Clifford obstruction and full-tangent selection problem therefore remain relevant.

For the stated variation, however, the conclusion is exact: fixed smooth Clifford-correlated angular filters do not outperform scalar angular filters on the Gaussian-reduced tangent family. Its remaining target is the positive scalar pair measure and charged Pin-reflection transport, not an undetermined macroscopic bivector mixed response.
