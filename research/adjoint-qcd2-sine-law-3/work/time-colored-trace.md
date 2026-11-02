# A time-colored trace limit from current-frame forms

Status: an abstract trace-norm convergence theorem for smooth temporal Gaussian controls at fixed spatial cutoff, 2026-11-01; awaiting later independent review. Uniform convergence of the noise-conjugated drift forms gives operator-norm convergence by an integrated energy estimate. Free-heat Schatten bounds and exterior powers then give trace-norm convergence, with deterministic domination for Gaussian averaging and bounded junction networks. The actual finite-cutoff vector-loop Wong–Zakai theorem, its form-domain Ward estimates, and the physical wall/bundle realization are explicit inputs to be supplied separately. No convergence uniform in the spatial cutoff or rotation of the transfer direction is asserted.

## Free base and scalar convention

Let \(\mathcal H\) be separable; it may be a finite direct sum of infinite-dimensional source Hilbert spaces. Let \(K\geq0\) be self-adjoint and Gibbs:

\[
Z_K(t)=\operatorname{Tr}e^{-tK}<\infty,
\qquad t>0.
\tag{1}
\]

Let \(V_b=V_b^*\) be bounded, and let \(X_1,\ldots,X_m\) be a finite family of self-adjoint current controls. The spatial cutoff is fixed, so \(m\) and all current-energy constants may depend on it. Assume

\[
D(K^{1/2})\subseteq D(X_j),
\qquad
\|X_ju\|\leq C_j\|(K+1)^{1/2}u\|.
\tag{2}
\]

Choose \(\mu\geq\|(V_b)_-\|\), and put

\[
L=K+V_b+\mu\geq K,
\qquad
H_+=L+\frac12\sum_{j=1}^mX_j^2
\tag{3}
\]

as a closed form sum. Its domain is \(D(K^{1/2})\), by (2). The physical Hamiltonian is \(H=H_+-\mu\). No scalar has been discarded: all final propagators and network amplitudes acquire the corresponding factor \(e^{\mu t}\). A fixed-cutoff renormalization scalar is included in \(V_b\), with its prescribed sign and value.

Min–max comparison gives

\[
Z_L(t)\leq Z_K(t).
\tag{4}
\]

This uses \(L\geq K\) in quadratic-form order, not operator monotonicity of the exponential.

## Hypothesis on the noise frame

Work first in one specified Hilbert-space and form realization, for example the regular holonomy domain used in a physical construction. Set \(\mathcal V=D(G^{1/2})=D(L^{1/2})\) for a positive reference \(G\geq1\), with equivalent form norms. Let \(U_n(t)\) be the unitary implementation of the chosen smooth finite-dimensional Gaussian control, and let \(U(t)\) be its white-noise unitary limit. The following are the precise inputs needed on each compact time interval \([0,T]\).

* \(U_n(t)\) and \(U(t)\) map \(\mathcal V\) onto itself. Define the positive symmetric forms

    \[
    a_n(t;u,v)=\langle L^{1/2}U_n(t)u,L^{1/2}U_n(t)v\rangle,
    \qquad
    a(t;u,v)=\langle L^{1/2}U(t)u,L^{1/2}U(t)v\rangle.
    \tag{5}
    \]

* Almost surely, these forms are continuous in \(t\) in \(\mathcal L(\mathcal V,\mathcal V')\), bounded there, and have common constants \(c>0\), \(\kappa\geq0\) such that

    \[
    a_n(t;u,u)+\kappa\|u\|^2\geq c\|u\|_{\mathcal V}^2,
    \qquad
    a(t;u,u)+\kappa\|u\|^2\geq c\|u\|_{\mathcal V}^2.
    \tag{6}
    \]

    The constants may depend on the noise path, the fixed spatial cutoff, and \(T\), but are common to the time approximants along that path.

* The relative form difference tends to zero:

    \[
    \delta_n:=\sup_{0\leq t\leq T}
    \|a_n(t)-a(t)\|_{\mathcal L(\mathcal V,\mathcal V')}
    \longrightarrow0.
    \tag{7}
    \]

* At the endpoints needed below, \(U_n(t)\to U(t)\) strongly-star. Operator-norm convergence of the current implementers is not assumed.

Almost-sure convergence is convenient for the proof. Convergence in probability suffices if every subsequence has a further subsequence on which these hypotheses hold almost surely, with finite common pathwise constants.

The independent Gaussian comparison mesh used below has stepwise-constant frame forms. It is enough for those forms to satisfy the same common bounds and converge uniformly in form norm to the continuous limiting form. Continuity of the approximants themselves is not needed for (8)–(10).

The estimate (2) alone does not prove (5)–(7). In a current theory they are supplied by the actual loop implementation, its spatial and gauge-coordinate Ward formulas, and convergence of the lifted Gaussian paths. In particular, merely smooth approximations of Brownian covariance do not specify the Stratonovich area. The Wong–Zakai input must fix the actual Brownian rough-path lift and exclude an extra commutator drift.

## Integrated form-Duhamel estimate

Let \(T_n(t,s)\) and \(T(t,s)\) be the contraction evolution families of \(a_n\) and \(a\). Their variational solutions lie in

\[
L^2(s,t;\mathcal V)\cap H^1(s,t;\mathcal V')\subset C([s,t];\mathcal H).
\]

Existence and the weak energy identity are the standard common-domain form theorem; a primary account is [Arendt–Dier–Ouhabaz, *Invariance of Convex Sets for Non-autonomous Evolution Equations Governed by Forms*](https://arxiv.org/abs/1303.1167). The estimate needed here is proved directly below and does not use maximal regularity in \(\mathcal H\).

Write \(\tau=t-s\). Positivity of the forms makes both evolution families contractions. The energy identity and (6) give, for \(u(r)=T_n(r,s)x\),

\[
\int_s^t\|u(r)\|_{\mathcal V}^2\,dr
\leq \frac{1+2\kappa\tau}{2c}\|x\|^2.
\tag{8}
\]

The same bound holds for the backward adjoint solution \(v(r)=T(t,r)^*y\). Differentiating their Hilbert pairing in the \(\mathcal V,\mathcal V'\) duality gives

\[
\langle y,(T_n(t,s)-T(t,s))x\rangle
=-\int_s^t
(a_n(r)-a(r))(v(r),u(r))\,dr,
\tag{9}
\]

up to the harmless exchange of the two factors determined by the inner-product convention. The absolute estimate is the same. Cauchy–Schwarz in time and (8) prove

\[
\boxed{\qquad
\|T_n(t,s)-T(t,s)\|
\leq\delta_n\frac{1+2\kappa\tau}{2c}.
\qquad}
\tag{10}
\]

The two current-energy factors are integrated before they are bounded. Thus no nonintegrable short-time factor appears, and no time Hölder exponent greater than \(1/2\) is required. Measurable forms suffice for (8)–(10); continuity is used below to approximate the conjugated forms by frozen ones.

## Deterministic singular-value bound

Let \(\lambda_1(L)\leq\lambda_2(L)\leq\cdots\) be the eigenvalues of \(L\), repeated with multiplicity. For a fixed path and partition \(s=t_0<\cdots<t_q=t\), freeze (5) at a point \(r_i\in[t_{i-1},t_i]\). Its transfer product is

\[
\prod_{i=q}^{1}
\left[U(r_i)^*e^{-(t_i-t_{i-1})L}U(r_i)\right].
\tag{11}
\]

The same formula applies to every \(U_n\). Uniform form continuity and (10) show that these products converge in operator norm to the corresponding form evolution as the mesh tends to zero.

For every \(p\geq1\), Schatten Hölder applied to (11), with exponents \(p\tau/(t_i-t_{i-1})\), gives

\[
\|T(t,s)\|_p
\leq\bigl(\operatorname{Tr}e^{-p\tau L}\bigr)^{1/p},
\tag{12}
\]

and the identical bound for \(T_n\). Passage to the limit uses lower semicontinuity of the Schatten norm. In particular, the bound is independent of the path and of the temporal regulator.

Exterior powers give more than a bound on the total trace norm. For every \(k\), each unitary factor in (11) has exterior-power norm one, whereas

\[
\left\|\bigwedge^ke^{-\Delta tL}\right\|
=\exp\left(-\Delta t\sum_{j=1}^k\lambda_j(L)\right).
\]

Multiplication and the same limit therefore yield

\[
\boxed{\qquad
\prod_{j=1}^ks_j(T_n(t,s)),\quad
\prod_{j=1}^ks_j(T(t,s))
\leq
\exp\left(-\tau\sum_{j=1}^k\lambda_j(L)\right),
\qquad}
\tag{13}
\]

where \(s_j\) denotes decreasing singular values. These estimates also prove compactness: a positive essential norm would contradict the decay of the mean eigenvalue in the exponent. Since \(s_k^k\leq\prod_{j=1}^ks_j\),

\[
s_k(T_n),\ s_k(T)
\leq
\exp\left(-\frac\tau k\sum_{j=1}^k\lambda_j(L)\right)
\leq e^{-\tau\lambda_{\lceil k/2\rceil}(L)/2}.
\tag{14}
\]

Consequently the singular-value tails satisfy the deterministic bound

\[
\boxed{\qquad
\sum_{k>2m}s_k(T_n),\quad
\sum_{k>2m}s_k(T)
\leq2\sum_{j>m}e^{-\tau\lambda_j(L)/2}.
\qquad}
\tag{15}
\]

The right side tends to zero by the Gibbs hypothesis. A uniform trace-norm bound alone would not imply this tail statement or the convergence below.

## Trace-norm convergence and endpoint unitaries

The singular-value inequality for a difference gives

\[
\|A-B\|_1
\leq2M\|A-B\|
+2\sum_{j>M}\bigl(s_j(A)+s_j(B)\bigr).
\tag{16}
\]

Apply (16) with \(M=2m\), (10), and (15). First let \(n\to\infty\) at fixed \(m\), then let \(m\to\infty\). This proves

\[
\boxed{\qquad
\|T_n(t,s)-T(t,s)\|_1\longrightarrow0,
\qquad t>s.
\qquad}
\tag{17}
\]

The propagator in the original current frame is

\[
W_n(t,s)=U_n(t)T_n(t,s)U_n(s)^*,
\qquad
W(t,s)=U(t)T(t,s)U(s)^*.
\tag{18}
\]

Strong-star convergence of the endpoint unitaries suffices. A uniformly bounded strongly convergent sequence converges in trace norm after multiplication by a fixed trace-class operator, on the appropriate side. Insert \(T(t,s)\) in the two endpoint differences and use (17). Therefore

\[
\boxed{\qquad
\|W_n(t,s)-W(t,s)\|_1\longrightarrow0,
\qquad
\|W_n(t,s)\|_1,\ \|W(t,s)\|_1\leq Z_L(\tau).
\qquad}
\tag{19}
\]

This step does not replace strong continuity of a loop-group implementation by false operator-norm continuity.

For random controls, (19) and deterministic domination imply

\[
\mathbb E\|W_n(t,s)-W(t,s)\|_1\longrightarrow0.
\tag{20}
\]

No integrability estimate on the random constants \(c^{-1}\), \(\kappa\), or the form upper bound is needed. Their finiteness proves pathwise convergence; (19) supplies the integrable bound. Convergence in probability is handled by the subsequence criterion and the same deterministic domination.

## Gaussian comparison identifies the annealed generator

The canonical heat identification can be made without differentiating unbounded products or assuming an operator core for the form sum. Alongside the colored approximation, use an independent-coordinate Gaussian mesh on an interval of length \(\tau\). Put \(\delta=\tau/n\), let \(Z_{\ell j}\) be independent standard real Gaussians, and define

\[
R_\ell=\prod_{j=1}^m e^{i\sqrt\delta Z_{\ell j}X_j},
\qquad
W^{\rm mesh}_n
=\prod_{\ell=n}^{1}\bigl(e^{-\delta L}R_\ell\bigr).
\tag{21}
\]

The order of the finitely many current factors is fixed. Spectral calculus, followed by independence, gives the exact one-step mean

\[
\mathbb E e^{i\sqrt\delta ZX_j}=e^{-\delta X_j^2/2},
\qquad
\mathbb E W^{\rm mesh}_n
=\left(e^{-\delta L}\prod_{j=1}^m e^{-\delta X_j^2/2}\right)^n.
\tag{22}
\]

The finite closed-form product theorem applies to the positive generators \(L,X_1^2/2,\ldots,X_m^2/2\). Their common form sum is dense and closed by (2). Consequently

\[
\mathbb E W^{\rm mesh}_n\longrightarrow e^{-\tau H_+}
\quad\text{strongly}.
\tag{23}
\]

A primary source covering a finite number of generators is [Kato–Masuda, *Trotter's product formula for nonlinear semigroups generated by the subdifferentials of convex functionals*, Theorem and its quadratic-form specialization](https://www.jstage.jst.go.jp/article/jmath1948/30/1/30_1_169/_article/-char/en). Only its linear nonnegative-form case is used here. No assertion that the operator sum on a chosen finite-grade core is essentially self-adjoint is needed.

It remains to connect this comparison mesh to the same limiting current frame as the colored histories. This is an explicit part of the finite-control Wong–Zakai input. Let \(G_\ell=R_\ell\cdots R_1\). The exact algebraic identity is

\[
\boxed{\qquad
W^{\rm mesh}_n
=G_n\prod_{\ell=n}^{1}
\left(G_\ell^*e^{-\delta L}G_\ell\right).
\qquad}
\tag{24}
\]

The product on the right is the evolution of the stepwise-constant forms \(q_L(G_\ell\,\cdot\,)\). Independent Gaussian increments realized by coordinate-axis interpolation have the same canonical Brownian rough-path limit as the admitted colored approximation. The extra within-cell antisymmetric areas have mean zero and total variance \(O(\delta)\); there is no deterministic area drift. The physical implementation must retain this lifted convergence and verify (6)–(7) for the corresponding frame forms. Under that input, (10), (15)–(20), applied also to (24), show that \(W^{\rm mesh}_n\) and the colored propagators have the same limit \(W(t,s)\) in expected trace norm.

Its mean therefore agrees with the strong limit (23):

\[
\boxed{\qquad
\mathbb E W(t,s)=e^{-(t-s)H_+}.
\qquad}
\tag{25}
\]

Combining with (20) proves

\[
\boxed{\qquad
\left\|\mathbb E W_n(t,s)-e^{-(t-s)H_+}\right\|_1
\longrightarrow0.
\qquad}
\tag{26}
\]

Multiplication by \(e^{\mu(t-s)}\) restores the physical \(H\) of (3), including its fixed scalar convention. This establishes the annealed generator from exact Gaussian spectral calculus and form products. An unbounded-operator Itô calculation is not a premise of the proof. When written as a stochastic equation, the same transfer is the form-defined Stratonovich evolution \(dW=-LW\,dt+i\sum_jX_jW\circ dB_j\), with Itô drift \(-H_+\).

The Brownian increments here are unconstrained. A Brownian bridge, deletion of the temporal zero mode, or an anomalous rough-path area describes a different limit unless its additional constraint or drift is explicitly accounted for. Smooth Fourier or Ornstein–Uhlenbeck controls are covered when their actual lifted convergence and the common form hypotheses have been verified.

## Bounded junction network

Take a fixed finite direct sum of the source spaces, with block-diagonal \(K,L,X_j\). Let \(J_1,\ldots,J_q\) be arbitrary fixed bounded junction, center, or defect insertions between those spaces, represented as bounded block matrices. Choose positive segment lengths \(\tau_i=t_i-t_{i-1}\), with \(\sum_i\tau_i=T\). No commutation with the currents or heat generator is needed for this trace-limit statement.

The pathwise network amplitude is

\[
\mathcal Z_n
=\operatorname{Tr}\left[
J_qW_n(t_q,t_{q-1})\cdots J_1W_n(t_1,t_0)
\right].
\tag{27}
\]

Trace-norm convergence of each positive-time segment and a finite telescoping expansion give pathwise convergence to the same expression with \(W\). For domination, the \(p\)-version of (12), with \(p_i=T/\tau_i\), gives

\[
\boxed{\qquad
|\mathcal Z_n|,\ |\mathcal Z|
\leq
\left(\prod_{i=1}^q\|J_i\|\right)Z_L(T).
\qquad}
\tag{28}
\]

Thus Gaussian expectations converge as well. The colored segments need not be independent at finite regulator. Use the comparison mesh (21) independently on the fixed time segments. At that mesh, independence factors its mean segment by segment, retaining the fixed junction order. Trace-norm convergence to the common limit and (23) then give

\[
\boxed{\quad
\mathbb E\mathcal Z_n\longrightarrow
\operatorname{Tr}\left[
J_qe^{-\tau_qH_+}\cdots J_1e^{-\tau_1H_+}
\right].
\quad}
\tag{29}
\]

The scalar-restored answer has the factor \(e^{\mu T}\), or the corresponding explicitly specified segment scalars when the source convention differs by block. Zero-length adjacent insertions may first be combined; (29) concerns a fixed finite network and does not claim uniformity when its number of vertices diverges.

## Interface retained

The abstract result requires the colored and independent Gaussian comparison controls to converge to the same actual unitary noise, with a common conjugated form domain and (6)–(7). Once these are checked, unbounded current insertions require no additional grade or operator-core cutoff: the integrated energy estimate, free-heat Hölder bound, exterior-power tail, and exact Gaussian form product supply the full trace limit.

For a fixed spatial cutoff this proves the temporal transfer identification needed in [current-network-rotation.md](current-network-rotation.md). It is distinct from the spatial trace-norm estimate in [renormalized-trace-tail.md](renormalized-trace-tail.md). Neither result supplies a bound uniform in both regulators, a wall/bundle completion not yet checked in the chosen realization, or a quarter-turn identity.
