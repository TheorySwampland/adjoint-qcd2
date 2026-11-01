# Ground analyticity and local null propagation

Status: a propagation lemma on the inherited physical local test algebra, and an exact identification of the extra term needed before applying it to a polar current defect. Positive energy propagates a genuine local null vector through a separated timelike tube. It does not by itself turn a sandwiched chiral defect into that null vector, or prove that the tube generates the full physical current/gauge algebra. No local faithfulness theorem for the interacting chiral restriction, current-ground uniqueness, or sine lower bound is claimed.

## Available physical structure

The inherited [local test construction](../../adjoint-qcd2-sine-law-2/work/tangent-local-core.md) supplies a norm-continuous time action \(\alpha_t\), commuting spatial translations, bounded energy-smooth gauge-invariant tests, and a finite physical propagation speed. This locality is derived from the unreduced lattice Hamiltonian and survives the specified continuum limit. The [ground theorem](../../adjoint-qcd2-sine-law-2/work/tangent-ground.md) gives a GNS implementation

$$
U(t)=e^{itK},\qquad K\geq0,\qquad K\Omega=0
\tag{1}
$$

for every tangent ground functional. Local normality identifies the bounded equal-time Wilson–CAR seeds in the same von Neumann closure. It does not identify that algebra with a separately specified complete Haag–Kastler net, and it does not provide a forward-cone condition for the joint energy–momentum spectrum.

Work in a fixed flux sector and with the even observable algebra, so that separated locality is ordinary commutation. The same argument can be arranged with homogeneous graded products and their signs. No boost generator is used below.

## A local cyclic subspace is invariant under time translation

Let \(I_0\) be a proper interval with a positive spatial margin inside \(I\), and let

$$
\mathcal K(I)=\overline{\pi(\mathfrak A(I))\Omega}.
$$

For \(B\in\mathfrak A(I_0)\), finite propagation puts \(\alpha_t(B)\) in \(\mathfrak A(I)\) for \(|t|<t_0\), with \(t_0>0\) determined by that margin. If \(\xi\perp\mathcal K(I)\), then

$$
F(t)=\langle\xi,e^{itK}\pi(B)\Omega\rangle=0
\qquad(|t|<t_0).
\tag{2}
$$

The function \(F(z)\) is bounded and holomorphic for \(\operatorname{Im}z>0\), and continuous at the real boundary, by \(K\geq0\). One-variable uniqueness from an open zero boundary interval gives \(F(t)=0\) for every real \(t\). Consequently

$$
e^{itK}\pi(B)\Omega\in\mathcal K(I)
\qquad(t\in\mathbb R).
\tag{3}
$$

For the inner-additive local seed algebra, the union of the vectors with support in such \(I_0\) is dense in \(\mathcal K(I)\). Hence \(\mathcal K(I)\) is invariant, and therefore reducing, under time translations. If inner additivity is stated only for a chosen core, (3) applies to the cyclic closure of that core. This is a cyclic-subspace conclusion, not an assertion that the operator algebra of \(I\) is time invariant.

## A genuine local null vector propagates through a tube

Let \(A\in\mathfrak A(I)\) be bounded and satisfy

$$
\pi(A)\Omega=0.
\tag{4}
$$

Choose bounded \(B_1,\ldots,B_n\) localized in a proper interval \(J\) at positive distance from \(I\). Finite propagation gives a common \(t_0>0\) for which \(A\) commutes with each \(\alpha_t(B_j)\) whenever \(|t|<t_0\). Thus

$$
\pi(A)\pi(\alpha_{t_1}(B_1))\cdots
\pi(\alpha_{t_n}(B_n))\Omega=0
\quad\text{when all }|t_j|<t_0.
\tag{5}
$$

Set \(t_j=s_1+\cdots+s_j\). The vector in (5) is

$$
\pi(A)e^{is_1K}\pi(B_1)e^{is_2K}\pi(B_2)
\cdots e^{is_nK}\pi(B_n)\Omega.
\tag{6}
$$

For fixed real values of all other variables, every scalar matrix element of (6) is bounded and holomorphic in any one \(s_j\) in its upper half-plane. On the real box \(|s_j|<t_0/n\), it vanishes by (5). Extend successively in \(s_1,s_2,\ldots,s_n\) using one-variable boundary uniqueness. It follows that (6), and hence (5), vanishes for arbitrary real times.

Let

$$
\mathfrak T(J)=
\left(\bigcup_{t\in\mathbb R}
\pi(\alpha_t(\mathfrak A(J)))\right)''
$$

be the timelike tube algebra. Bounded strong approximation of its unit ball then gives

$$
\boxed{\qquad
\pi(A)\,\overline{\mathfrak T(J)\Omega}=0.
\qquad}
\tag{7}
$$

Thus a tube-cyclicity theorem, \(\overline{\mathfrak T(J)\Omega}=\mathcal H\), would imply local separation: \(A\Omega=0\) forces \(A=0\). The analytic propagation (7) uses the available positive-energy ground representation and physical locality. Tube cyclicity is a separate generation statement.

This separation of inputs also occurs in the primary literature. [Strohmaier, math-ph/0002054](https://arxiv.org/abs/math-ph/0002054), Lemma 4.9, obtains time invariance of a local cyclic subspace from ground/KMS analyticity. Its tube-density theorem is established separately using a linear field equation with a c-number hyperbolic principal operator. The general interacting theorem of [Strohmaier–Witten, arXiv:2302.02709](https://arxiv.org/abs/2302.02709), Theorems 5.1 and 5.3, instead assumes microlocal field analyticity and the required graph-dense field generation. The fact that \(K\Omega=0\) makes \(\Omega\) an analytic vector for this one time generator; it is not the microlocal field analyticity in that theorem. Neither source supplies the extra hypothesis for the present interacting gauge test algebra.

## Why the polar estimate is not yet a local null vector

The current polar construction writes \(Z=UP\), \(P=|Z|\), and controls, for a Hermitian current generator \(J\),

$$
d_J^2=
\left\|P^{1/2}\Delta_JP^{1/2}\right\|_2^2,
\qquad
\Delta_J=U^\dagger JU-J.
\tag{8}
$$

The actual Coulomb packet extraction makes (8) vanish in the stated tangent limit. The one-sided norm that would give a null vector in the purification representation is different. On a common finite form core, and then by the corresponding closed-form limit,

$$
\boxed{\quad
\|\Delta_JP\|_2^2
=d_J^2+\frac12\|[P,\Delta_J]\|_2^2.
\quad}
\tag{9}
$$

Indeed, \(\|\Delta_JP\|_2^2=\operatorname{Tr}(P^2\Delta_J^2)\), whereas \(d_J^2=\operatorname{Tr}(P\Delta_JP\Delta_J)\). Their difference is the displayed Wigner–Yanase commutator term. For unbounded currents the statement is used only where both sides have the controlled form meaning; it does not assign a finite value to a separately divergent term.

Thus the sandwiched equality does not yet give \(\Delta_JP=0\). It leaves precisely an exterior-support return term. A support-reduction or conditional transport argument could kill that term, but physical positive-energy analyticity does not remove it from (9).

There is a second distinction. The polar partial isometry \(U\) depends on the whole current–Clifford amplitude and the holonomy. Therefore \(\Delta_J\) is not known to be a fixed bounded local observable in the physical tangent algebra. Even a bound on the full norm in (9) would need an actual local-operator realization before (7) could be invoked.

Equality of the known linear-current/right-algebra correlations at equal time is not enough analytic boundary data. Evolving both factors by the same time leaves that equality true by stationarity, but only on the equal-time diagonal. Analytic continuation needs an open interval for the independently varied time in (2) or (6). The physical current Hamiltonian couples the two chiralities, so the right chiral algebra cannot simply be treated as invariant under that time evolution.

## What the equation of motion presently supplies

At finite lattice spacing the Majorana equation is a nearest-neighbor covariant hopping equation; the on-link electric term commutes with an undressed site Majorana. Iterated commutators can therefore move algebraic information along the finite lattice when all required link and endpoint observables are retained. This observation does not supply a cutoff-uniform continuum tube-generation estimate. Reaching a fixed physical distance requires a number of commutators of order that distance divided by \(a\), while the hopping coefficients scale as \(a^{-1}\).

The inherited compact time smoothing controls the first derivation through \(\|f'\|_1\), and its propagation estimate bounds commutators **outside** a cone. It does not provide a bound on those increasing-order commutators or a reverse observability inequality inside the cone. Finite propagation is therefore not the missing tube-generation proof.

The continuum covariant Dirac equation has a fixed first-order principal part, but its connection is itself an operator-valued gauge field. Squaring or taking matrix elements retains products with that field and the curvature. It does not produce the closed c-number linear PDE used in the stationary free-field tube theorem. The inherited covariant-resolvent calculation likewise retains differentiated inverse and dressing sources; omitting them would not supply unique continuation for the physical correlation hierarchy.

A viable completion of this route must establish either a suitable local operator-valued unique-continuation/generation theorem, or an analytic microlocal/spectrum reconstruction for the actual current/gauge algebra, and must also turn (8) into a genuine local null-vector statement. The available ground analyticity proves the propagation step once that conversion is achieved. It does not justify replacing the missing conversion by local normality or finite-circle faithfulness.
