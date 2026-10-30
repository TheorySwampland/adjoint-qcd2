# Physical local tests for tangent ground functionals

Date: 2026-10-29. Status: bounded gauge-invariant test operators, cutoff-uniform energy smoothing, and a finite physical propagation bound are obtained from the unreduced local regulator. Their fixed-circle limits give an explicit energy-smooth local test algebra for the tangent-state argument. This does not identify that algebra with every observable in a complete infinite-line gauge-field net.

## A bounded local seed

Fix an interval $I$ that does not wrap around the spatial circle and an anchor $x_*\in I$. On the finite lattice, parallel-transport each Majorana to the anchor along a path inside $I$ and smear:

$$
\chi_a^A(f;x_*)=\sqrt a\sum_{j\in I}f(x_j)
\operatorname{Ad}(U_{x_*\leftarrow x_j})^{AB}\chi_j^B.
\tag{1}
$$

For the paired continuum components use the corresponding even/odd coarse-cell fields and the appropriate normalization; the argument is identical. Because the transports are orthogonal multiplication operators commuting with the fermions,

$$
\{\chi_a^A(f;x_*),\chi_a^B(g;x_*)\}
=\delta^{AB}a\sum_j f(x_j)g(x_j).
\tag{2}
$$

Thus the norm of a smeared field is controlled by its one-particle norm uniformly in $a$. A finite color-invariant polynomial in fields (1), with smooth compactly supported smearing functions, is a bounded gauge-invariant local operator. The anchor dependence cancels from an invariant color contraction. Paths remain inside $I$, and all transports are adjoint, so the operator preserves the exact flux sector.

Even polynomials are ordinary local observables. A homogeneous odd gauge-invariant polynomial can also be used as an odd Kraus operator in a parity-preserving channel; the Hamiltonian and its channel energy defect are even. Both fermion-parity sectors are present in the problem.

Include the coarse center operator $Z$ as a local central seed. It can be represented on any coarse link, commutes with the Hamiltonian and all contractible gauge-invariant tests, and has eigenvalue $\zeta^k$ in the revised sector. Its strong continuum action is already constructed in continuum-limit.md. This retains the flux label in the test algebra rather than assuming it can be read from fermion correlators alone.

## Locality before gauge reduction

Write the finite Hamiltonian as $H_a=H_{E,a}+\sum_jh_{a,j}$. The electric part is a sum of commuting self-adjoint on-link operators. The bounded hopping terms have physical range $a$ and satisfy

$$
\|h_{a,j}\|\leq\frac{N^2-1}{4}(a^{-1}+|m|).
\tag{3}
$$

Pass to the interaction picture of $H_{E,a}$. Its local unitaries preserve the support and norm of each hopping term. The resulting time-dependent interaction has the same finite range and norm bound. Norm continuity of the on-link electric evolution is not required: strong operator integrals suffice for the Dyson series and its norm estimates.

An iterated commutator connecting two supports at physical distance $r$ must contain at least $r/a-O(1)$ overlapping hopping terms. Counting paths in the one-dimensional incidence graph and bounding the ordered time integrals gives, for bounded even tests,

$$
\|[\alpha_t^a(A_X),B_Y]\|
\leq C_N|X_a|\|A_X\|\|B_Y\|
\exp\!\left[-\mu r/a+C_{N,\mu}|t|/a\right].
\tag{4}
$$

For odd fields use the graded commutator. Here $|X_a|=O(a^{-1})$ for a fixed physical interval. At fixed rank and bounded physical masses, $v_N=C_{N,\mu}/\mu$ is finite and independent of the lattice spacing and electric representation. The electric coupling does not enter the propagation estimate.

For $r>v_N|t|$, the right side tends to zero as $a\to0$. Restricting to the physical Hilbert space cannot increase it. Thus locality is inherited from the actual unreduced Hamiltonian; no assertion that the gauge-fixed Coulomb expression is a local interaction is used.

The same path argument compares full evolution with evolution truncated to an interval containing $X$ and a physical margin $r$. Until a commutator path reaches the truncation boundary the two expansions agree. Their difference is bounded by the same exponentially small remainder, with a polynomial prefactor in $a^{-1}$.

## Energy smoothing that remains local at finite cutoff

Let $A_a$ be a seed of uniformly bounded norm, let $f\in C_c^\infty(-\tau,\tau)$, and choose a larger interval $I_R$ whose boundary is farther than $v_N\tau+\varepsilon$ from the seed support. Let $H_{a,I_R}$ contain all electric terms on that interval and the hopping terms wholly inside it. Every retained term is gauge invariant.

Define

$$
A_{a,f}^{R}
=\int f(t)\,\alpha_t^{a,I_R}(A_a)\,dt.
\tag{5}
$$

It is exactly supported in $I_R$, preserves gauge and flux, and obeys $\|A_{a,f}^{R}\|\leq\|f\|_1\|A_a\|$. For $\delta_a=i[H_a,\cdot]$,

$$
\delta_a(A_{a,f}^{R})
=-\int f'(t)\alpha_t^{a,I_R}(A_a)\,dt
+i[H_a-H_{a,I_R},A_{a,f}^{R}].
\tag{6}
$$

Only the finitely many boundary hoppings contribute to the last term. Their norms are $O(a^{-1})$, while (4) bounds their commutators with the evolved seed by an exponentially small factor. Hence

$$
\|\delta_a(A_{a,f}^{R})\|
\leq\|f'\|_1\|A_a\|+\varepsilon_a,
\qquad
\varepsilon_a\leq C a^{-p}e^{-c/a}\longrightarrow0.
\tag{7}
$$

The commutator itself is exactly supported in $I_R$ enlarged by one lattice bond. This is useful for the tiling argument: different translated channel energy defects can have exactly disjoint supports already before the continuum limit.

Equation (5) differs from the full time-smearing
$\int f(t)\alpha_t^a(A_a)dt$ by a norm tending to zero. Its full commutator differs from the derivative of that full time-smearing by a norm tending to zero as well. Thus (5) supplies local recovery tests for an energy-smooth continuum operator, without requiring an unbounded commutator of the original seed.

A compact spatial convolution may be included:

$$
A_{a,f,\eta}
=2a\sum_r\eta(2ar)\,\sigma_{2ar}(A_{a,f}),
\qquad \eta\in C_c^\infty(\mathbb R).
\tag{8}
$$

Use coarse-cell translations so the flux label and staggered mass convention are preserved. This guarantees uniform norm continuity under translations in the limit, independently of any norm-continuity claim for unsmeared Wilson paths. Its support grows only by the fixed support of $\eta$.

## Fixed-circle operator limit

The form lower bound and recovery argument in continuum-limit.md, extended through $m=0$ by mass-domain.md, imply generalized strong-resolvent convergence under the stated Fock embeddings. One can obtain this directly by minimizing the strictly convex resolvent functional: the form lower limit gives the lower bound, recovery gives its upper bound, and uniqueness identifies the minimizer. The uniform semibound then gives strong convergence of unitary evolution on compact time intervals.

The seeds (1) have bounded strong limits, with their adjoints, in the same coordinates. On a regular holonomy patch, their one-particle smearing functions are ordinary Riemann-sum approximations multiplied by smooth bounded adjoint phases. The finite free-frame maps converge on each retained mode; approximation of a smooth smearing by finitely many modes gives strong convergence. Uniform operator norms extend this from the finite-particle core to the Hilbert space. The walls have measure zero for bounded-operator convergence and do not require division by a soft denominator.

Consequently the full time-smearings and their bounded derivatives converge strongly:

$$
A_{a,f,\eta}\longrightarrow A_{L,f,\eta},
\qquad
\delta_a(A_{a,f,\eta})\longrightarrow\delta_L(A_{L,f,\eta}).
\tag{9}
$$

The scalar subtraction in the Hamiltonian has no effect on either automorphism or commutator. Equation (7) bounds the limiting derivative in operator norm. Equation (4) and the exactly local approximation (5) give its physical localization in a fixed enlarged interval.

Every such operator belongs to the norm-generator domain of the finite-circle dynamics. A bounded operator with bounded Hamiltonian commutator preserves the operator domain and the energy form domain. Products, adjoints, local unitaries generated by self-adjoint members, and analytic functional calculus with a fixed spectral margin preserve this property. In particular, for $\epsilon\|A\|^2<1$,

$$
K_1=\sqrt\epsilon A,\qquad
K_0=(1-\epsilon A^\dagger A)^{1/2}
\tag{10}
$$

are legitimate local Kraus operators with bounded energy defect. This domain statement is about the actual continuum Hamiltonian, not a formal current commutator.

## The thermodynamic test algebra

For a chosen cofinal sequence of circumferences, use the direct sum of all finite-circle flux sectors and regard a uniformly constructed local test as the family $(A_L)_L$. A sector-$k$ state is then a state on this common algebra with $Z=\zeta^k$ in its representation. Products and adjoints use the actual finite-circle operators. Give these families the asymptotic norm

$$
\|A\|_{\mathrm{test}}=\limsup_{L\to\infty}\|A_L\|,
\tag{11}
$$

quotient the zero seminorm ideal, and complete the algebra generated by the compact spacetime-filtered seeds and $Z$. Coordinatewise time evolution gives a norm-continuous automorphism group on this algebra: a time shift translates $f$, and its norm continuity follows from the $L^1$ translation continuity of $f$. The spatial convolution in (8) gives the analogous continuous spatial action. The filtered products form a dense invariant derivation core.

The support labels define local subalgebras. Disjoint even subalgebras commute by (4) and (9). This construction is sufficient for local weak limits and the completely positive tiling argument: the tests and their bounded energy defects have a fixed physical support and uniform bounds, and the time derivation is the one induced by the actual finite-circle Hamiltonians.

There is a reconstruction limitation. The current fixed-circle proof does not by itself establish norm convergence or a canonical infinite-line identification for **every** bounded electric observable. Nor does it prove that this test algebra equals the entire gauge-invariant Haag–Kastler net, has a chosen duality property, or is independent of every asymptotic representation choice. The tangent argument may claim algebraic ground functionals on the explicit test algebra (11). Extending that claim to a separately postulated full net requires an additional generation or reconstruction theorem.

An alternative broader formulation uses all uniformly bounded local gauge-invariant microscopic families, compact spacetime smoothing, and a scaling-limit GNS quotient. The same locality and tiling estimates apply. Its identification with the already constructed continuum field net is a separate statement; it should not be silently substituted for (9).

## Filtered physical mass probes

The physical-band source in tangent-mass-source.md is included in the norm closure of the local seed algebra. At fixed physical band $Q$, factor its nonnegative multiplier as $S_Q^2$ and use

$$
A_Q(x)=i\sum_a(S_Q(D_A)\psi_L)^a(x)
(S_Q(D_A)\psi_R)^a(x).
\tag{12}
$$

Each smoothed field has norm $O(\sqrt Q)$, so $\|A_Q(x)\|\leq C_NQ$. The kernel is Schwartz at scale $Q$. Truncating its two legs to a physical radius $R$, with Wilson transport to $x$, gives bounded gauge-invariant local CAR polynomials and an error bounded by

$$
C_{N,p}Q(QR)^{-p}
\tag{13}
$$

for every fixed $p$, uniformly in the gauge configuration because adjoint transport is unitary. Periodic images are harmless once the circle is larger than the retained neighborhood.

A compact time filter makes these probes energy smooth. For a stationary limiting functional and a filter with integral one, time filtering leaves their expectation unchanged. The independent uniform ultraviolet comparison in tangent-mass-source.md then identifies the ordered $Q\to\infty$ expectation with the tangent mass response. That identification is not inferred from locality or weak convergence alone.

## Scope

The essential new point is that the local CP maps needed by the tangent argument can be realized on a physical, gauge-invariant energy core. Their bounded commutators and spatial localization follow from the unreduced local regulator and survive the specified fixed-circle continuum limit. The nonlocal-looking Coulomb gauge formula is not used to assume locality.

The full-net reconstruction qualification above remains. It does not prevent the mass probes (12), the central flux observable, or the local energy-smooth tests from supporting a genuine C*-dynamical ground-state criterion.

