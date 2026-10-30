# Energy-density stationarity for smooth mass coordinates

Date: 2026-10-29. Status: a uniform low-energy commutator estimate for fixed smooth gauge-covariant Bogoliubov generators. It applies to approximate ground states in energy density, without a spectral gap or convergence to a finite-circle ground projection. The proof uses the established hybrid stability and electric-response bounds and retains the order: fix the high scale, then send the excess density to zero.

## Result

Fix $N$, $g>0$, a physical high scale $Q\ge g$, and a smooth cutoff $\chi_Q(p)=\chi(p/Q)$ which vanishes for $|p|\le Q$ and equals one for $|p|\ge2Q$. Use the common massless continuum Hamiltonian $H_{0,L}^{\mathrm{loc}}$ and its local subtraction at scale $g$. Write $E_{0,k}(L)$ for its sector ground energy.

The two mass-coordinate generators to compare have one-particle coefficients

$$
k_g^{\mathrm{rat}}(p)=\frac p{2(p^2+g^2)},
\qquad
k_Q^{\mathrm{high}}(p)=\frac{\chi_Q(p)}{2p}.
$$

Define

$$
r_Q(p)=k_Q^{\mathrm{high}}(p)-k_g^{\mathrm{rat}}(p),
\qquad
G_{g,Q}=\mathbb Q\big(-i\sigma_2r_Q(D_h)\big),
\tag{1}
$$

where $\mathbb Q$ is the anti-Hermitian quadratic CAR lift in the fixed hybrid reference. Conjugate momentum blocks have the inherited Majorana pairing. A mass-independent reference-frame rotation can be included on both sides; the statements are unchanged.

For any $L\ge g^{-1}$ and normalized sector-$k$ density $\rho$ satisfying

$$
\rho(H_{0,L}^{\mathrm{loc}}-E_{0,k}(L))\le\delta g^2L,
\qquad\delta\ge0,
\tag{2}
$$

the form commutator is well defined and obeys

$$
\boxed{\displaystyle
\frac{|\rho([H_{0,L}^{\mathrm{loc}},G_{g,Q}])|}{L}
\le C_N(Q/g)\,g\,\big(\sqrt\delta+\delta\big).}
\tag{3}
$$

The notation on the left means the derivative of the exact unitary form orbit, specified below. It agrees with the usual commutator on the common smooth finite-mode core. The constant is independent of $L$, $k$, and $\rho$. At $g=1$, (2)–(3) have the requested form with excess energy $\delta L$ and bound $C_N(Q)(\sqrt\delta+\delta)$.

The same conclusion holds for any fixed smooth generator whose coefficient has a $p^{-3}$ high tail and the regularity used below. In particular it covers finite-band smooth changes of the mass coordinate. No assertion is made for an unsmoothed limiting generator with a $1/p$ tail.

## Bounded generator and global domain

The difference in (1) is smooth through $p=0$ and has

$$
r_Q(p)=\frac{g^2}{2p^3}+O(p^{-5}),\qquad |p|\ge2Q.
\tag{4}
$$

Thus $r_Q(D_h)$ is trace class at every fixed $L$, uniformly over the compact holonomy alcove. Its CAR lift is a bounded anti-Hermitian operator on the fixed-circle Hilbert space, though its norm can grow proportionally to $L$ and with $Q/g$. That extensive norm is not used to estimate the commutator.

The gauge and center compatibility is the same as in [mass-domain.md](mass-domain.md). The coefficient is a function of the covariant spatial momentum, and its spin direction is $-i\sigma_2$. The reference polarizations and their finite transition differences lie in the $\sigma_1$–$\sigma_3$ plane, so the normal-ordering transition scalar vanishes. Therefore $G_{g,Q}$ preserves the physical Gauss space and commutes with the mass-independent revised center projectors.

It also preserves the massless form domain.

* Its commutator with the free energy has trace-class coefficient $p\,r_Q(p)$, by (4), and hence is a bounded quadratic CAR operator at fixed $L$.
* Its holonomy derivative has absolutely summable coefficients, so the radial derivative of $G_{g,Q}$ is bounded.
* For a soft root charge, $[D_h,A_s]=(s/L)A_s$. Dividing $[Q_s,G_{g,Q}]$ by $s$ gives a momentum divided difference of $r_Q$, which is trace class and bounded after CAR lifting. There is no Weyl-wall pole left.
* The remaining hard Coulomb form is controlled by the common free-energy form.

These statements hold on the inherited regular-interior core and extend by closure. They show directly that $G_{g,Q}$ is bounded on the fixed-circle form domain equipped with its graph norm; they do not infer domain preservation merely from Hilbert-space implementability.

Let

$$
F_{g,Q}=gG_{g,Q},\qquad
\mathcal U_s=e^{sF_{g,Q}},\qquad
q_s[\psi]=q_0[\mathcal U_s\psi],
\quad |s|\le s_0,
\tag{5}
$$

with fixed dimensionless $s_0>0$. This is an exact isospectral unitary orbit within each sector, with one common form domain. The scalar subtraction is carried along unchanged. In particular,

$$
q_s[\psi]\ge E_{0,k}(L)\|\psi\|^2
\tag{6}
$$

for every sector-$k$ vector, at every $s$ in the interval.

## Two-resolvent representation for a smooth cutoff

The compact cutoff in (1) need not be replaced by a rational profile. Its divided difference still admits the same two-smoothed-field estimates used in [electric-mass-response.md](electric-mass-response.md).

For brevity write $r=r_Q$, and define

$$
R(p)=\frac1{p-ig},\qquad
u(p)=(p-ig)r(p),\qquad
v(p)=(p-ig)^2r(p).
$$

Then $u$ is bounded and $v\in H^2(\mathbb R)$; the latter has a $1/p$ high tail, with square-integrable derivatives. The exact algebraic identity is

$$
\frac{r(x)-r(y)}{x-y}
=R(x)R(y)\left[
-u(x)-u(y)+\frac{v(x)-v(y)}{x-y}
\right].
\tag{7}
$$

Using the Fourier transform of $v$,

$$
\frac{v(x)-v(y)}{x-y}
=\frac1{2\pi}\int d\xi\,i\xi\widehat v(\xi)
\int_0^1e^{it\xi x}e^{i(1-t)\xi y}\,dt.
\tag{8}
$$

Its total coefficient is finite because

$$
\int|\xi\widehat v(\xi)|d\xi
\le\left(\int\frac{\xi^2}{(1+\xi^2)^2}d\xi\right)^{1/2}
\|(1+\xi^2)\widehat v\|_2<\infty.
\tag{9}
$$

Equations (7)–(9) express the divided difference as a convergent integral of products of one resolvent on each leg, multiplied by bounded or unitary momentum symbols. After scaling $p=gx$, its coefficient norm depends only on $Q/g$ and the fixed cutoff profile.

Consequently the first electric connection along the orbit (5) is a sum or convergent integral of bilinears in two smoothed fields. The second connection is its commutator with the bounded one-particle symbol $g r_Q$, and has the same estimates with a changed constant. In the dimensionless parameter $s$, denote these fields by $B_{1,s}(x)$ and $B_{2,s}(x)$. CAR and the shifted-grid resolvent sum give

$$
\|B_{j,s}(x)\|\le C_N(Q/g),\qquad j=1,2,
\tag{10}
$$

uniformly in $L\ge g^{-1}$, $h$, and $|s|\le s_0$. Their Fourier kernels obey the corresponding bounds

$$
\|b_{j,n}\|\le\frac{C_N(Q/g)}{g+|q_n|},
\qquad
\|b_{j,n}\|_{\mathrm{HS}}^2
\le\frac{C_N(Q/g)\,gL}{g^2+q_n^2}.
\tag{11}
$$

The surrounding orbit unitaries are momentum multipliers and preserve these bounds. This supplies the needed trace and Fourier control for the compact smooth cutoff, rather than estimating a growing number of current modes separately.

## Uniform second orbit derivative

The free part is especially simple here. Its first and second one-particle orbit derivatives have sizes bounded by

$$
Cg|p\,r_Q(p)|,
\qquad Cg^2|p\,r_Q(p)^2|,
$$

respectively. Both are integrable in momentum because of (4), and shifted mesh summation gives trace norms at most $C_N(Q/g)g^2L$. Hence the free orbit derivatives are bounded quadratic CAR operators with this extensive norm. All finite normal-order scalars are included. There is no varying logarithmic vacuum counterterm along an exact unitary orbit.

For the electric term, apply the proof of [electric-mass-response.md](electric-mass-response.md) with smoothing scale $g$ and the bounds (10)–(11). The low electric cross term is estimated against the retained positive form. The high term is expanded into auxiliary annihilation currents, the one-smoothed-field current correction, and the creation-current commutator. Its normal quadratic part and its actual vacuum scalar have the convergent bounds supplied by (11). The second derivative also contains the positive square of $B_{1,s}$, bounded by $C_N(Q/g)g^2L$.

The current polarization along this fixed orbit has squared Hilbert–Schmidt distance at most $C_N(Q/g)gL$ from the auxiliary chiral step. Thus the weighted-CAR estimate has the same uniform volume dependence as before. Its constants may grow with the fixed ratio $Q/g$, which is permitted here.

Let $\mathcal R_L$ be the common massless reference form in [bulk-mass-bound.md](bulk-mass-bound.md). The bounded electric connection also compares the retained positive form at $s$ with that at zero. Combining the free, rotor, low-electric and high-electric bounds gives

$$
\boxed{\displaystyle
|q_s''[\psi]|
\le C_N(Q/g)\big(\mathcal R_L[\psi]+g^2L\|\psi\|^2\big),
\qquad |s|\le s_0.}
\tag{12}
$$

This estimate is uniform in circumference and sector. It is a bound for the complete orbit form, including the electric derivative and the scalar convention, not just for the free one-particle rotation. The first derivative has the analogous bound. Polarization and closure extend it from the smooth finite-mode core to the common form domain and to density matrices with finite reference energy.

## Positivity discriminant

Hybrid stability and the sector ground-energy bound give, for a state satisfying (2),

$$
\rho(\mathcal R_L)+g^2L
\le C_N(1+\delta)g^2L.
\tag{13}
$$

Set

$$
a=\left.\partial_s\rho(q_s)\right|_{s=0}
=\rho([H_{0,L}^{\mathrm{loc}},F_{g,Q}]),
\qquad
\epsilon=\rho(H_{0,L}^{\mathrm{loc}}-E_{0,k}(L)).
$$

Taylor's theorem, (12)–(13), and isospectral positivity (6) imply

$$
0\le\rho(q_s)-E_{0,k}(L)
\le\epsilon+sa+	frac12C_N(Q/g)(1+\delta)g^2Ls^2.
\tag{14}
$$

Choose $s$ with sign opposite to $a$. For every $0<t\le s_0$,

$$
\frac{|a|}{g^2L}
\le\frac\delta t+	frac12C_N(Q/g)(1+\delta)t.
\tag{15}
$$

Taking $t$ of order $\sqrt\delta$ when small, and a fixed $t\le s_0$ otherwise, proves

$$
\frac{|a|}{g^2L}
\le C'_N(Q/g)(\sqrt\delta+\delta).
$$

Since $F_{g,Q}=gG_{g,Q}$, this is (3). The proof applies directly to mixed states because both the energy and the orbit expectation are linear in the state. No overlap with a ground eigenvector, no finite-volume gap estimate, and no differentiation of a chosen ground state are used.

## Use for mass-tangent states

For each fixed $Q/g$,

$$
\lim_{\delta\downarrow0}
\sup_{\substack{L\ge g^{-1},\ k,\ \rho\ \mathrm{satisfying}\ (2)}}
\frac{|\rho([H_{0,L}^{\mathrm{loc}},G_{g,Q}])|}{gL}=0.
\tag{16}
$$

Thus two renormalized mass-coordinate responses differing by this commutator have the same limiting density on any mass-tangent family with vanishing massless excess density. One may first fix $Q$, apply (16), and only afterward use a separately proved high-$Q$ response-tail estimate to identify the physical mass-band functional.

The order is material. Constants in (3) may grow with $Q/g$, and the unsplit $1/p$ mass generator need not preserve the massless energy-form domain. Equation (16) does not authorize discarding that infinite commutator. It gives the needed stationarity only for each fixed smooth coordinate difference, with its complete electric and scalar response retained.
