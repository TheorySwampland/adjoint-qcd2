# The square-root current convexity defect

Status: an exact positive formula for the density-convexity defect of the massless current form. It identifies fixed-circle strictness with agreement of modular resolvents on all current generators and with a radial likelihood-ratio condition. The formula supplies no circumference-independent coercivity. In a thermodynamic direct-sum representation, a phase label can lie in the current commutant and give zero defect. No uniqueness of the bulk current restriction is claimed.

The companion [current-ground-restriction.md](current-ground-restriction.md) combines this remainder with the actual Coulomb kernel to extract an entire translated physical-packet family. Its defect tends to zero for translation-invariant scalar tangent pairs. That stronger local weighted statement still does not remove the support/commutant obstruction described here.

## Density mixing in the physical current form

Use the accepted scalar-current realization on $\mathrm{HS}(V_\rho)$, with Cartan holonomy $h$ and Haar measure $J(h)\,dh$. For positive fields $X_i(h)$ put $\rho_i=X_i^2$, and let

$$
p_0=1-t,\quad p_1=t,\quad
\rho_t=p_0\rho_0+p_1\rho_1,\quad Z=\sqrt{\rho_t},
\qquad 0<t<1.
\tag{1}
$$

The construction preserves the residual Cartan condition, center-neutrality, Weyl/coroot transitions, and normalization. The inherited square-root contraction puts $Z$ in the same closed form domain and gives

$$
q_L[Z]\leq p_0q_L[X_0]+p_1q_L[X_1].
\tag{2}
$$

The one-chiral anticommutator, free, scalar-potential, and normal-ordering terms are affine in $\rho$ and cancel from the defect. The remaining terms are the radial Dirichlet form and positive current commutator squares, with the actual nonnegative covariant Coulomb coefficients. Complex current pairs are resolved into Hermitian generators before using the formulas below.

Thus this is a statement about the actual massless current Hamiltonian, with the inherited scalar subtraction, rather than an arbitrary convex functional. Work first on a regular alcove domain with finitely many retained modes. The positive defect has a monotone limit under restoration of the current modes and alcove exhaustion; the accepted closed-form convergence identifies that limit with the difference in (2).

## A positive integral for one current

For a Hermitian current generator $J$ define

$$
\mathcal E_J(\rho)=\|[J,\sqrt\rho]\|_2^2
=2\operatorname{Tr}(\rho J^2)
-2\operatorname{Tr}(\sqrt\rho J\sqrt\rho J).
\tag{3}
$$

Begin with faithful finite-dimensional densities and a bounded $J$. On the Hilbert space of matrices let $L_\rho$ and $R_\rho$ denote left and right multiplication. Set

$$
C_i(s)=L_{\rho_i}+s^{-1}R_{\rho_i},
\qquad
u_i(s)=C_i(s)^{-1}s^{-1}R_{\rho_i}J,
\qquad s>0,
\tag{4}
$$

and use the same definitions with $\rho_t$. Then

$$
\boxed{\quad
\sum_i p_i\mathcal E_J(\rho_i)-\mathcal E_J(\rho_t)
=\frac2\pi\int_0^\infty s^{-1/2}
\sum_i p_i
\bigl\|C_i(s)^{1/2}(u_t(s)-u_i(s))\bigr\|_2^2\,ds.
\quad}
\tag{5}
$$

Here is a direct derivation. The geometric-mean integral is

$$
\sqrt{L_\rho R_\rho}
=\frac1\pi\int_0^\infty
s^{-1/2}(L_\rho^{-1}+sR_\rho^{-1})^{-1}\,ds.
\tag{6}
$$

Its quadratic form on $J$ is the second trace in (3). For positive $A,B$ the parallel-sum quadratic form has the variational expression

$$
\langle J,(A^{-1}+sB^{-1})^{-1}J\rangle
=\min_u\left[
\langle u,Au\rangle+s^{-1}\langle J-u,B(J-u)\rangle
\right].
\tag{7}
$$

The minimizer is $(A+s^{-1}B)^{-1}s^{-1}BJ$. Since $A$ and $B$ depend linearly on $\rho$, evaluating each input quadratic functional at the mixed minimizer and completing its square gives

$$
f_t-\sum_i p_if_i
=\sum_i p_i\|C_i^{1/2}(u_t-u_i)\|_2^2.
\tag{8}
$$

Integrating (8) in (6), and observing cancellation of the first trace in (3), proves (5). This is an exact remainder for Lieb concavity, with no unspecified strictness constant.

For trace-class densities and a current on its form domain, use faithful finite-energy regularizations and the corresponding quadratic forms. The scalar difference (3) should be kept as the commutator norm when individual terms are not separately integrable near a wall. On a regular interior domain each retained current has the usual energy bound; spectral approximation gives the integral identity there. The full physical defect is the positive sum/integral limit described after (2). No separate raw soft-current subtraction is introduced.

Nonfaithful inputs do not require an inverse bound. Let $\rho_*=X_*^2$ be the faithful finite-circle current ground density already supplied by the accepted cone theorem, and replace $\rho_i$ by $\rho_i+\epsilon\rho_*$. Square-root convexity and homogeneity give

$$
q_L[\sqrt{\rho_i+\epsilon\rho_*}]
\leq q_L[\sqrt{\rho_i}]+\epsilon q_L[X_*].
\tag{8a}
$$

Hilbert–Schmidt convergence of the square roots and lower semicontinuity of a common positive shifted form give the reverse limiting inequality. Thus the three energies in the defect converge as $\epsilon\downarrow0$. Their common norm is $1+\epsilon$ when the original densities are normalized; normalization can be restored by that same factor. Equations (5) and (14) therefore extend as exact nonnegative regularized limits. This extension does not preserve any strictly positive lower bound on the inverse densities, and no such bound is used.

## What equality means

For faithful densities define the modular operator

$$
\Delta_{\rho_i}=L_{\rho_i}R_{\rho_i}^{-1}.
$$

Because left and right multiplication commute for the same density, (4) becomes

$$
u_i(s)=(I+s\Delta_{\rho_i})^{-1}J.
\tag{9}
$$

Consequently equality in (5) is equivalent to agreement of these modular resolvents on $J$ for every $s>0$:

$$
(I+s\Delta_{\rho_0})^{-1}J
=(I+s\Delta_{\rho_1})^{-1}J.
\tag{10}
$$

Agreement almost everywhere in $s$ extends to all positive $s$ by resolvent continuity. The spectral calculus then gives agreement of the modular orbits of this generator,

$$
\rho_0^{iu}J\rho_0^{-iu}
=\rho_1^{iu}J\rho_1^{-iu},
\qquad u\in\mathbb R.
\tag{11}
$$

For an unbounded current the statement is read on the common spectral/form core and then for its generated unitary group. Equation (11) is not merely equality of one current expectation.

If equality holds for all current generators in the irreducible finite-circle module $V_\rho$, then $\rho_1^{-iu}\rho_0^{iu}$ commutes with their generated von Neumann algebra. That algebra is $B(V_\rho)$. Therefore

$$
\rho_1^{-iu}\rho_0^{iu}=e^{iuc}I,
\qquad
\rho_0=e^c\rho_1.
\tag{12}
$$

Applied fiberwise, this says that zero current defect between faithful fields forces $\rho_1(h)=a(h)\rho_0(h)$. It does not yet fix the holonomy-dependent scalar $a(h)$. That is the radial part of the argument.

## The radial defect

The radial formula can be obtained without treating the operator square root as operator-Lipschitz. For two nearby holonomy points, parallel transport the second fiber into the first and apply (6)–(8) to

$$
A_i=L_{\rho_i(h)},\qquad B_i=R_{\rho_i(h+\epsilon)}.
$$

The resulting affinity remainder is exactly half the defect in squared Hilbert–Schmidt distances. Divide by $\epsilon^2$ and take the form derivative. At a smooth faithful finite-dimensional approximation, an explicit expression is

$$
v_i(s)=\frac1{1+s}C_i(s)^{-1}\nabla\rho_i,
\tag{13}
$$

$$
\boxed{\quad
\sum_i p_i\|\nabla X_i\|_2^2-\|\nabla Z\|_2^2
=\frac2\pi\int_0^\infty s^{-1/2}
\sum_i p_i
\|C_i(s)^{1/2}(v_t(s)-v_i(s))\|_2^2\,ds.
\quad}
\tag{14}
$$

The covariant derivative is the same on both inputs and their mixture. For the closed radial form, (14) is understood as the limit of these faithful smooth approximations, or equivalently as the infinitesimal limit of the exact nonnegative finite-distance affinity remainder. This retains the inherited radial domain and gauge transition rather than introducing a new boundary condition.

The part needed for strictness has a particularly simple expression. Suppose the current defect has already forced $\rho_1=a\rho_0$. Put $b=p_0+p_1a$ and $w(h)=\operatorname{Tr}\rho_0(h)$. Direct differentiation of $X_1=\sqrt aX_0$ and $Z=\sqrt bX_0$ gives

$$
\boxed{\quad
\sum_i p_i\|\nabla X_i\|_2^2-\|\nabla Z\|_2^2
=\frac{p_0p_1\,w(h)}{4a(h)b(h)}
|\nabla a(h)|^2.
\quad}
\tag{15}
$$

All terms involving $\nabla X_0$ cancel. Thus zero radial defect forces $a$ constant on the connected regular alcove; the inherited wall-capacity closure does not create additional components. Global normalization then makes $a=1$.

Equations (5) and (15) explain the fixed-circle strictness: two different faithful normalized positive current fields have strictly different density-mixing energy unless their difference is invisible to all current modular resolvents and to the radial likelihood ratio. Irreducibility and connectedness exclude that invisibility at fixed circumference. This is consistent with the accepted finite-circle uniqueness theorem; it is not a new claim of volume-uniform Perron–Frobenius control.

## The actual tangent bound

Let $h_L=q_L-E_*(L)\|\cdot\|^2$ be the nonnegative excess form. Define

$$
\mathfrak D_L(X_0,X_1)
=p_0q_L[X_0]+p_1q_L[X_1]-q_L[Z].
$$

For normalized inputs, the common scalar and ground shift cancel. Hence

$$
\boxed{\qquad
0\leq\mathfrak D_L(X_0,X_1)
\leq p_0h_L[X_0]+p_1h_L[X_1].
\qquad}
\tag{16}
$$

If both families are tangent, their defect is $o(L)$. Formula (5), summed with the actual electric coefficients, says exactly which weighted modular-resolvent discrepancy has vanishing *density*. It does not say that its unweighted local norm vanishes, that the density matrices approach one another, or that their local current restrictions coincide.

No lower bound in the opposite direction has been obtained. In particular, the fixed-circle proof contains no bound of the form

$$
\mathfrak D_L\geq c_NL
\left|\omega_0(B)-\omega_1(B)\right|^2
\tag{17}
$$

for a fixed physical-width current test $B$ and all normalized bounded-density fields. Such a bound would be the substantive missing step; strict positivity at each fixed $L$ is weaker.

## The tail obstruction

There is an exact reason not to replace that missing step by finite-circle irreducibility. If two disjoint thermodynamic current representations occur, their direct-sum representation of the *same* current algebra has a central projection $P$ distinguishing them. Every represented local current and the ground dynamics commute with $P$. Positive states supported in the two blocks then obey

$$
\sqrt{p_0\rho_0\oplus p_1\rho_1}
=\sqrt{p_0}\sqrt{\rho_0}\oplus
\sqrt{p_1}\sqrt{\rho_1},
\tag{18}
$$

and all current and radial forms are block diagonal. Their density-convexity defect is exactly zero even when the two blocks give different expectations to a local current observable.

This is not an asserted second ground phase of the specified Hamiltonian or a counterexample to the conjecture. It is the natural representation of a mixture *if* distinct disjoint current restrictions exist. The finite-circle commutant used in (12) can acquire precisely this phase-tail center in the thermodynamic representation. Its existence is the issue a uniqueness proof would need to exclude; it cannot be excluded by applying (12) after the limit.

Equivalently, the right side of (5) measures changes within the current-connected representation. It can lose sensitivity to a classical label that has moved into the thermodynamic commutant. The square-root mixture construction and local energy-extraction theorem do not remove that label: mixtures of ground functionals are again ground functionals.

The exact positive remainder is therefore useful for identifying a dynamical coercivity target and for avoiding a false strict-convexity conclusion. It does not prove equality of ergodic current restrictions, a positive primary affinity, or the sine lower bound.
