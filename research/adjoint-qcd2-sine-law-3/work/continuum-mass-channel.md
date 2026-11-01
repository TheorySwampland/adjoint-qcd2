# Null current control and the occupied chiral background

Status: an exact continuous-current estimate with its representation hypotheses exposed, and a quantitative obstruction to identifying its annihilation currents with the unchanged equal-time currents of the actual scalar tangent family. The obstruction uses the accepted positive electric budget at every rank. It does not prove a physical invariant-mass gap or a positive mass response. A companion [spectral calculation](null-spectral-bridge.md) specifies the vacuum information that even a successful nonzero-null-momentum estimate would leave to determine.

## What the continuous current argument would prove

Let \(P\geq0\) be a null translation generator in a proposed infinite-line representation. Suppose measurable current lowering kernels \(j_a(p)\), \(p>0\), have the exact spectral-transfer property

$$
j_a(p)E_P(dq)=E_P(d(q-p))j_a(p).
\tag{1}
$$

This notation is interpreted on a common current form core, followed by spectral and momentum integration; an operator-valued distribution is not evaluated at a point without that interpretation. Define positive forms

$$
S=\sum_a\int_0^\infty j_a(p)^*j_a(p)\,dp,
\qquad
\mathcal C=\sum_a\int_0^\infty\frac{j_a(p)^*j_a(p)}{p^2}\,dp.
\tag{2}
$$

Assume their closures commute with \(P\), as follows from (1) when the products exist. On a fiber of positive total null momentum \(q\), (1) and positivity of \(P\) imply that \(j_a(p)\) vanishes for \(p>q\). Thus

$$
q^2\mathcal C_q\geq S_q.
\tag{3}
$$

Integrating over the spectral fibers gives \(P^2\mathcal C\geq S\). One may first restrict to \(\varepsilon\leq P\leq R\) and finite momentum ranges; monotone form closure then removes these restrictions. No compactification momentum integer or uniform finite-integer approximation is used.

If the complete physical generators obeyed

$$
P=a_NS,\qquad P^-=b_Ng^2\mathcal C,
\qquad a_N,b_N>0,
\tag{4}
$$

on the positive-\(P\) part of the mass-channel space, then

$$
\boxed{\qquad
2PP^-\geq\frac{2b_N}{a_N}g^2I
\quad\text{on }\{P>0\}.
\qquad}
\tag{5}
$$

The constants in (4) must be fixed by the actual current and light-cone normalization; no identification with the stipulated Hamiltonian is made here. The current form used in [Delmastro–Gomis–Yu, §4.1](https://arxiv.org/html/2108.02202v2#S4.SS1) motivates (2)–(4). The inherited [descendant estimate](../../adjoint-qcd2-sine-law-2/work/bulk-gap.md) gives a different, discrete representation-theoretic bound. Equation (5) is useful only after (1) and the complete generator identities have been established in the physical representation.

## A remainder-sensitive version

The precise place where zero-mode, vacuum-subtraction, or dressing information enters can be retained algebraically. Suppose instead that the actual identities on the channel are

$$
P=a_NS+Z,\qquad P^-=b_Ng^2\mathcal C+R,
\tag{6}
$$

with \(Z,R\) commuting with \(P\), on the required common form domain. The symbols \(Z,R\) denote the complete remainders, rather than assumed positive corrections. Equations (3) and (6) imply

$$
\boxed{\quad
2PP^-\geq
\frac{2b_N}{a_N}g^2\bigl(I-P^{-1}Z\bigr)+2PR
\quad\text{on }\{P>0\}.
\quad}
\tag{7}
$$

For example, channel bounds \(Z\leq(1-\delta)P\) and \(2PR\geq-rg^2I\), with \(2b_N\delta/a_N>r\), would give a positive invariant-mass bound. These estimates would suffice on the cyclic mass-channel subspace; they need not hold on all states. They have not been proved for the canonical QCD2 source.

Equation (7) avoids treating a critical charge subtraction or an omitted primary term as harmless. In particular, positivity of \(S\) alone does not bound \(P^{-1}Z\) away from one. The inherited near-null construction retains precisely such primary and holonomy information at fixed compactification momentum, but does not identify its large-resolution limit with the physical infinite-line spectrum.

Even (5) controls only \(\{P>0\}\). An opposite-moving massless ray with \(P=0\), \(P^->0\) is not excluded by it. A statement about the full physical mass channel needs an independent treatment of that null ray and of the joint zero-momentum space.

## Actual annular occupation at every rank

There is a concrete obstruction to using the unchanged equal-time chiral currents as the kernels in (1)–(4). Take the inherited scalar positive tangent class, with normalized amplitude \(X_L(h)\geq0\). The holonomy integral is included in all traces. Put

$$
c_0=\frac{N(N^2-1)}2,
\qquad
a_n=\sum_a\operatorname{Tr}(X_L^2J_{-n}^aJ_n^a),
\qquad
q_n=\sum_a\|[J_n^a,X_L]\|_2^2.
$$

The physical low-current estimate from [current-occupation.md](../../adjoint-qcd2-sine-law-2/work/current-occupation.md), with its common local scalar convention, gives

$$
\sum_{n=2}^{K_L}\frac{q_n}{n^2}\leq C_{\mathrm{soft}},
\qquad K_L\asymp_N gL.
\tag{8}
$$

Its equal-color affine commutator and reverse-triangle estimate are

$$
q_n\geq
\left(\sqrt{a_n+c_0n}-\sqrt{a_n}\right)^2.
\tag{9}
$$

Call \(n\) good when \(q_n\leq c_0n/2\). Then (9) implies

$$
\sqrt{a_n+c_0n}+\sqrt{a_n}\geq\sqrt{2c_0n},
\qquad
\boxed{a_n\geq c_0n/8.}
\tag{10}
$$

For the other modes, (8) gives

$$
\sum_{\substack{2\leq n\leq K_L\\n\text{ not good}}}\frac1n
\leq\frac{2C_{\mathrm{soft}}}{c_0}.
\tag{11}
$$

Choose

$$
\eta=\exp\!\left[-2-\frac{4C_{\mathrm{soft}}}{c_0}\right],
\qquad R_L=\lceil\eta K_L\rceil.
$$

For sufficiently large \(K_L\), \(R_L\leq2\eta K_L\), and the harmonic weight of good modes in \([R_L,K_L]\) is greater than one. Since \(n\geq R_L\), (10) yields the fixed-annulus bound

$$
\boxed{\quad
\sum_{n=R_L}^{K_L}a_n
\geq\frac{c_0\eta^2}{8}K_L^2.
\quad}
\tag{12}
$$

Both physical momentum endpoints \(2\pi R_L/L\) and \(2\pi K_L/L\) stay at positive multiples of \(g\). Thus this occupation cannot be assigned solely to a vanishing physical zero-momentum band. No fixed-rank enumeration enters the proof.

For a grade-diagonal positive amplitude, as permitted by the inherited scalar reduction, choose a complex Schwartz current packet whose Fourier transform is supported in a slightly enlarged positive physical momentum annulus and bounded below on the annulus in (12). At scale \(g\), its circle coefficients have modulus at least \(c/(gL)\) there. Grade diagonality removes unequal Fourier indices. Therefore

$$
\boxed{\quad
\sum_a\int J(h)\,dh\,
\operatorname{Tr}
\bigl(X_L(h)^2J^a(f;h)^*J^a(f;h)\bigr)
\geq c_N>0
\quad}
\tag{13}
$$

uniformly for large \(L\). The covariant root momentum shifts are bounded by \(O(L^{-1})\); choosing the enlarged band with fixed margins preserves the packet lower bound uniformly in the alcove. The sum over anchored colors is retained. Equation (13) is a statement about positive-frequency **current occupation**, not primary-fermion affinity or a mass condensate.

## Why a direct vacuum identification fails

In a representation satisfying the positive Sugawara identity (4), a physical vacuum vector \(\Omega\) has \(P\Omega=0\). Positivity then gives

$$
j_a(f)\Omega=0
$$

for every positive-frequency packet. A bridge which identifies these kernels with the unchanged equal-time packets of (13), preserves their quadratic forms, and sends the physical scalar ground family to \(\Omega\), is therefore incompatible with (13).

The required current change is nontrivial at a fixed physical scale. If a proposed isometric identification writes its mapped packet as a null annihilator plus a correction, the correction's action on the vacuum must retain a nonzero total norm at least as large as the lower bound in (13). It cannot be an error tending to zero in those current form norms.

This conclusion is deliberately formulated at the form level. Weak convergence of bounded local observables alone need not preserve an unbounded current second moment. Such a limit could lose (13) through failure of uniform integrability. That possibility is another datum a physical null-form identification must control; it is not permission to replace a positive occupied current form by zero. The argument does not assert that every locally normal infinite-line tangent GNS representation is the same as the free chiral representation.

The distinction is consistent with the algebraic account of [Herrmann–Polyzou](https://arxiv.org/abs/1502.01230): dynamics can reside in the map from the local observable algebra into a null algebra. That general observation does not provide the needed QCD2 map or its current form bounds.

## Frequency transfer is a dynamical identity

There is also a direct algebraic reason that the equal-time current label cannot be treated as the physical null energy-transfer label. On the retained finite-current core, let \(Q_n=J_{n,R}+J_{-n,L}\), and write one electric quadratic part as

$$
H_E^{(R)}=\frac12\sum_{|n|\leq R}
Q_{-n}^A B_n^{AB}(h)Q_n^B
\quad\text{with its common scalar subtraction}.
$$

Its commutator is exactly

$$
[H_E^{(R)},J_q^C]
=\frac12\sum_{|n|\leq R}
\left[Q_{-n}^AB_n^{AB}[Q_n^B,J_q^C]
+[Q_{-n}^A,J_q^C]B_n^{AB}Q_n^B\right].
\tag{14}
$$

The affine brackets on the right contain both the central term and the structure-current term. In particular, the Cartan part with \(B_n^{HH}\propto n^{-2}\) contributes a term proportional to \(-Q_q^H/q\), while the remaining part contains quadratic current operators. A common scalar subtraction does not change this commutator. Restoring physical momentum, these are interaction terms of order \(g^2/p\) and the corresponding non-Abelian convolution; at \(p=O(g)\) there is no small circumference factor.

Thus the physical generator \(P^+=(H+P_x)/\sqrt2\), if constructed, does not obtain (1) merely from the free equal-time relation with \(L_0\). A dynamically dressed null current or an exact characteristic-surface construction is required. Equation (14) is a finite-core identity; it is not an attempt to define unsmeared infinite-line products by omission of their domain or zero-mode terms.

## Consequence for the mass channel

The [companion spectral note](null-spectral-bridge.md) proves a useful channel-specific fact without a boost hypothesis: the inherited stationary ground disintegration puts the spatially averaged cup mass vector in the joint zero-energy/momentum space. Under actual strongly continuous positive-energy Poincaré covariance, the same identification holds for the entire spatial-invariant subspace. A physical invariant-mass gap can isolate the vacuum projection with a low-null-momentum filter, with an explicit error bound. It cannot prove that the mass channel has zero coupling to additional ground vectors, or that a neutral vacuum matrix element is nonzero.

The continuous-current route therefore has two distinct outstanding tasks. First, construct the actual local-to-null representation map and control the nontrivial current polarization, its remainders in (6), the null boundary ray, and the relevant form convergence. Second, determine the resulting vacuum mass projection. The annular estimate (12) rules out a near-identity replacement of the occupied equal-time currents by null annihilators. Neither that obstruction nor the abstract estimate (5) supplies the desired positive sine coefficient.
