# Electric heat and a filtered mass channel

Status: exact current-derivation identities identify the electric commutation available for a complete finite CAR mass channel and the leakage retained by a physical band. Even in the commuting case, normalized imaginary-time evolution is governed by an energy–mass covariance with no established sign. These identities constrain a proposed heat comparison; they do not prove that the cooled fixed-band Gram vanishes or that the conjecture is false.

The target remains the actual refreshed and cooled scalar family in [refresh-cooling.md](refresh-cooling.md). A fixed physical band must be retained before the circumference limit.

## A finite common CAR identity

At a finite common CAR/current core, let $\gamma_i$ be normalized Hermitian Majoranas,

$$
\{\gamma_i,\gamma_j\}=2\delta_{ij}I.
$$

For a real symmetric one-particle kernel $K$, define the self-adjoint Hilbert–Schmidt-space map

$$
\mathcal M_K(X)=\sum_{i,j}K_{ij}\gamma_iX\gamma_j .
\tag{1}
$$

It is completely positive when $K\geq0$. It need not be positive as an operator on arbitrary Hilbert–Schmidt vectors. The positive-amplitude Gram is
$\Gamma_K(X)=\langle X,\mathcal M_KX\rangle\geq0$ for $X\geq0$.

Let $J$ be a Hermitian quadratic current. Write its real one-particle rotation as

$$
e^{itJ}\gamma(f)e^{-itJ}=\gamma(R_t f),
\qquad R_t=e^{tA},\quad A^T=-A,
$$

and put $j=-iA$. Conjugating (1) gives

$$
e^{it\operatorname{ad}J}\mathcal M_K
e^{-it\operatorname{ad}J}
=\mathcal M_{R_tKR_t^T}.
$$

Differentiation proves

$$
\boxed{\quad
[\operatorname{ad}J,\mathcal M_K]
=\mathcal M_{[j,K]} .
\quad}
\tag{2}
$$

The formula is extended complex linearly when the commutator kernel is not real. Consequently

$$
[(\operatorname{ad}J)^2,\mathcal M_K]
=\operatorname{ad}J\,\mathcal M_{[j,K]}
+\mathcal M_{[j,K]}\operatorname{ad}J .
\tag{3}
$$

These statements do not depend on rank, on affine multiplicity, or on a low-rank example.

For the *complete* kernel $K=I$, every commutator in (2) vanishes. Thus $\mathcal M_I$ commutes with all quadratic-current double commutators and with an electric rotor in a frame where that complete kernel is constant. Equivalently, the coincident continuum mass bilinear is locally gauge invariant and contains no Wilson path on which a canonical electric derivative can act.

This is not an assertion that the original finite staggered hopping mass term commutes with its electric Hamiltonian. That mass term contains a link transporter. The identity here concerns a complete common CAR channel in the continuum current representation; the relation to the stipulated derivative still uses the accepted regulator and physical-band construction.

## The physical band is not the complete kernel

In a regular constant-Cartan chart, a physical band has one-particle kernel

$$
K_Q=\eta(\mathsf d_h/Q),
\qquad 0\leq\eta\leq1,
\tag{4}
$$

where $\mathsf d_h$ is the one-particle covariant momentum operator, not the many-particle occupied-grade weight. Retain the Majorana reality condition and the conjugate root modes. A current mode $\nu$ shifts one-particle covariant momentum by its physical frequency $q_\nu$ (including the root holonomy shift). Its kernel commutator has the explicit entries

$$
[j_\nu,K_Q]_{p+q_\nu,p}
=(j_\nu)_{p+q_\nu,p}
\left[\eta(p/Q)-\eta((p+q_\nu)/Q)\right].
\tag{5}
$$

For a smooth cutoff the difference is spread across its transition band. For a projection it is a band-edge block. It is generally nonzero even though the complete kernel has zero commutator.

The actual electric form contains the weighted sum of current squares. Equation (3), with its coefficients, therefore retains

$$
\sum_\nu w_\nu(h)
\left[
\operatorname{ad}J_\nu\,\mathcal M_{[j_\nu,K_Q]}
+\mathcal M_{[j_\nu,K_Q]}\operatorname{ad}J_\nu
\right].
\tag{6}
$$

A root frequency approaching a wall is not a license to discard its term. The corresponding soft domain and covariant numerator must be treated together, as in the accepted current form.

There is also a radial contribution. For a derivation-valued connection $\nabla$, define the one-particle covariant derivative by
$\nabla\mathcal M_K-\mathcal M_K\nabla=\mathcal M_{\nabla K}$.
The product rule gives, on the common core,

$$
[-\nabla^2,\mathcal M_K]
=-\mathcal M_{\nabla^2K}
-2\mathcal M_{\nabla K}\nabla .
\tag{7}
$$

Here $\nabla K$ includes both the derivative of the covariant spectral filter and the connection commutator. In an unreduced description these are the electric derivatives of the filter's parallel transports. Gauge invariance of the *whole* mass-band observable means commutation with Gauss generators; it does not mean commutation with each electric derivative.

The common ultraviolet scalar commutes with every $\mathcal M_K$. It cancels from (2)–(7), but this does not remove the unbounded current and radial factors multiplying the band leakage.

## Commutation still does not sign normalized cooling

Even grant an electric operator $E$ strongly commuting with a bounded complete-core $\mathcal M_I$. For a normalized initial positive amplitude $P$, set

$$
Y_s=e^{-sE}P,\qquad
Z(s)=\|Y_s\|^2,\qquad
R(s)=\frac{\langle Y_s,\mathcal M_IY_s\rangle}{Z(s)}.
$$

The exact normalized derivative is

$$
\boxed{\quad
R'(s)
=-2\left[
\langle E\mathcal M_I\rangle_s
-\langle E\rangle_s\langle\mathcal M_I\rangle_s
\right].
\quad}
\tag{8}
$$

Thus commutation replaces a mixed expression by a joint covariance; it does not remove it. A scalar shift in $E$, including the common normal-ordering scalar, cancels from (8).

The complete finite CAR channel makes the issue explicit without introducing a numerical model. On a homogeneous Clifford monomial of degree $r$ in $D$ Majoranas,

$$
\mathcal M_I(\gamma_{i_1}\cdots\gamma_{i_r})
=(-1)^r(D-2r)\,
\gamma_{i_1}\cdots\gamma_{i_r}.
\tag{9}
$$

Quadratic-current derivations preserve Clifford degree. Electric heat therefore reweights the energy distribution in these mass-eigenvalue blocks. The joint spectral measure is positive, but its mass coordinate in (9) is not a monotone function of electric energy supplied by the current algebra. Complete positivity ensures nonnegative Gram on the positive amplitude cone; it does not establish the covariance sign in (8).

This argument does not say that both signs occur on the specific refreshed scalar family. It identifies the additional dynamical statement that would be needed to use electric commutation there. Inferring a sign solely from $[E,\mathcal M_I]=0$ would omit that statement.

For the full cooling operator $h_L$, the free term and the finite-band leakage remain, and the exact rate is the unsigned expression already recorded in refresh-cooling.md. Splitting a Trotter product into an electric and a kinetic step consequently supplies no signed comparison by itself.

## Why sending the band to infinity is not a repair

The complete-channel formula at finite CAR rank cannot be substituted for the fixed-$Q$ physical observable. Its norm grows with the number of retained fermion modes. In the continuum, the coincident mass is defined through the physical-band and mass-form identification, not as a bounded map $\mathcal M_I$ on the entire Hilbert–Schmidt space.

The corresponding bare mass rotation also changes the ultraviolet kinetic principal symbol. The inherited [mass-reflection calculation](../../adjoint-qcd2-sine-law-2/work/mass-reflection.md) retains its cutoff-divergent kinetic cost. Thus neither formal electric commutation nor a formal zero derivative of the identity kernel justifies interchanging the band, cooling, and volume limits.

For a retained finite physical band, (5)–(7) are the actual terms. A useful lower comparison must control their contribution together with the energy–mass covariance on the cooled states, or exhibit a protected mass-channel component by another argument. The occupied-grade bounds constrain one-point current occupation; they do not supply this covariance sign or identify the primary pair measure.

The conclusion is limited but concrete: the complete electric mass-channel commutation is real on its common core, while the proposed route from that commutation to fixed-band imaginary-time retention fails at two identifiable places—band leakage and normalized covariance. No nonzero bulk mass response follows from this calculation alone.
