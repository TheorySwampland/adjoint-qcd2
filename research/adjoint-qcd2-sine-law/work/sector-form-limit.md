# Sector comparison with the coarse Wilson Hamiltonian

Date: 2026-10-29. Status: direct finite-cutoff comparison, pending independent review. For rank two, the displayed fine staggered Hamiltonian and its coarse spatial-Wilson comparator have the same sector energy differences in the continuum limit, with a fixed shift of the bare flux label. This comparison does not require separate existence of either absolute ground-energy limit.

## The comparison to prove

Put $M=2K$, $a=L/(2K)$, and let $E^f_p(K)$ be the input's ground energy with bare link-zero N-ality $p\in\mathbb Z_2$. Let $E^W_q(K)$ be the ordinary coarse Wilson-Majorana Hamiltonian with $K$ sites of spacing $2a$, the identical blocked fermion hopping, and the standard coarse electric energy. Its spatial Wilson parameters are $m>0$ and $c=1-ma>0$; the latter condition holds for every sufficiently large $K$ at fixed $L,m$.

The result established below is

$$
\boxed{\displaystyle
\bigl[E^f_1(K)-E^f_0(K)\bigr]
-\bigl[E^W_0(K)-E^W_1(K)\bigr]\longrightarrow0.}
\tag{1}
$$

The shift is part of the conclusion, not a relabeling of the input. The finite blocking calculation gives $q=p-s_N$ with $s_N=N(N-1)/2\pmod N$; at rank two, $s_2=1$. The geometric identities used here are recorded in [blocked-gauge.md](blocked-gauge.md). The exact comparator ordering is treated in [continuum-positivity.md](continuum-positivity.md).

## Same finite Hilbert space and form core

Gauge-fix each even link and transport its odd-site Majorana to the even endpoint. Write the resulting fermions as $e_r,o_r$, and the retained coarse link as $V_r=U_{2r}U_{2r+1}$. Both fermions at cell $r$ transform in the adjoint under its remaining gauge transformation. Their total cell charge is $Q_{e,r}+Q_{o,r}$.

This is an exact finite change of variables. The two theories being compared act on the same gauge-invariant coarse Hilbert space, with the same residual Gauss law, and have the identical fermion operator. If $E_r$ denotes the canonical coarse electric generator, their electric forms are

$$
H_E^f=\frac{g^2a}{2}\sum_r\bigl[(E_r-Q_{o,r})^2+E_r^2\bigr],
\qquad H_E^W=g^2a\sum_rE_r^2.
\tag{2}
$$

At each finite $K$ the charges are bounded operators. Thus the two electric forms have the same Sobolev form domain on the compact coarse gauge configuration space, restricted to the same Gauss-law subspace. The smooth gauge-invariant core is common. This observation avoids introducing unrelated limiting wall boundary conditions or comparing two separately postulated continuum Fock bundles.

For rank two, pass locally to $W=\operatorname{diag}(e^{i\theta},e^{-i\theta})$, $0\leq\theta\leq\pi$, with Haar weight $\sin^2\theta$. In a common cell fermion frame, the fine radial derivative is the coarse derivative shifted by

$$
\mathcal A_{\rm half,K}=-\frac1{2K}\sum_rQ_{o,r}^{\mathfrak t}.
\tag{3}
$$

The smooth-core and wall-domain statements are inherited from (2). They are not additional choices at $\theta=0,\pi$.

## Exact charge alias relation

Let $q_{e,n}$ and $q_{o,n}$ denote the unnormalized cell Fourier charges. For a root component with holonomy phase $\alpha(h)$, set

$$
s=2\pi n+\alpha(h),\qquad t=s/K.
$$

The fine charge modes in the two aliases are

$$
Q_{f,n}=q_{e,n}+e^{-it/2}q_{o,n},\qquad
Q_{f,n+K}=q_{e,n}-e^{-it/2}q_{o,n},
\tag{4}
$$

while the coarse vector charge is $J_n=q_{e,n}+q_{o,n}$. Hence

$$
J_n=a(t)Q_{f,n}+b(t)Q_{f,n+K},
\quad a(t)=\frac{1+e^{it/2}}2,
\quad b(t)=\frac{1-e^{it/2}}2.
\tag{5}
$$

The corresponding positive kernels, with the common prefactor $g^2L/8$ omitted, are

$$
c_{f,n}=\frac1{4K^2\sin^2(t/4)},\quad
c_{f,n+K}=\frac1{4K^2\cos^2(t/4)},\quad
c_{W,n}=\frac1{K^2\sin^2(t/2)}.
\tag{6}
$$

They obey $c_{f,n}+c_{f,n+K}=c_{W,n}$. More importantly for the soft modes,

$$
Q_{f,n}-J_n=(e^{-it/2}-1)q_{o,n},
\qquad
\frac{c_{f,n}}{c_{W,n}}=\cos^2(t/4).
\tag{7}
$$

The factor multiplying $q_{o,n}$ vanishes at every covariant zero mode $s=0$. Thus the difference of the soft forms has no uncanceled Weyl-wall pole.

## Uniform coarse Coulomb tail

Use the comparison excitation energy $\mathcal E_K$ of [lattice-current.md](lattice-current.md), in the common positive-mass quasiparticle frame. The free hopping is identical in the two models, so this energy and this frame are common. Its constants may depend on fixed $mL$, but are uniform in $K$ and in the compact rank-two Cartan interval.

The direct fine-CAR estimate already proves a vacuum-subtracted Coulomb tail bounded by $C R^{-1/2}(\mathcal E_K+1)$. The same bound holds for the coarse vector charge; it is useful to show why the branch cancellation survives blocking.

For $1\leq |n|\leq K/2$, up to a bounded holonomy shift, the fine low alias has pair-annihilation cost $F_K(n)\leq C$, while its high alias has cost

$$
F_K(K-|n|)\leq C\left[1+\log\frac K{|n|+1}\right].
$$

Equation (5) has $|a|\leq1$ and $|b|\leq C|n|/K$. Therefore the weighted pair-annihilation cost for $J_n$ is bounded by

$$
C\left[1+\frac{n^2}{K^2}\left(1+\log\frac K{|n|+1}\right)\right]\leq C.
\tag{8}
$$

Its pair-creation vacuum norm squared is at most

$$
C\left[|n|+\frac{n^2}{K^2}K\right]\leq C|n|.
$$

The number-preserving and pairing one-particle matrices retain uniformly bounded operator norm. The finite CAR commutator of the pair annihilator with its adjoint is therefore still its vacuum scalar minus a number operator with bounded one-particle coefficient. Repeating the vacuum-subtracted estimate, rather than estimating the two sublattice densities separately, gives

$$
|\langle J_n^\dagger J_n-v_{W,K}(n)\rangle_\psi|
\leq C(1+\sqrt{|n|})\langle\mathcal E_K+1\rangle_\psi.
$$

Summation against $c_{W,n}\leq C/n^2$ yields the required $O(R^{-1/2})$ coarse tail. Positive mass and bounded holonomy shifts add uniformly Hilbert–Schmidt changes of the quadratic charge kernels, controlled by the same estimate as in the fine theory. A fixed number of covariant soft modes is kept positive instead of subtracting their potentially singular vacuum contractions.

## Low-mode and rotor comparison

Fix a finite mode threshold $R$. The odd-sublattice charge satisfies the direct finite-CAR estimate

$$
\|q_{o,n}\psi\|\leq
C_R\left[\sqrt{\log(K+1)}\,\|\mathcal E_K^{1/2}\psi\|
 +\sqrt K\,\|\psi\|\right],\qquad |n|\leq R.
\tag{9}
$$

Indeed, $q_{o,n}$ is one half the difference of the two fine aliases, with a phase. The low alias has bounded pair cost, while the high alias has the logarithmic pair cost and $O(K)$ vacuum norm squared. The massive and holonomy corrections have uniformly bounded Hilbert–Schmidt norm and do not worsen (9).

For bounded $s$, $|e^{-is/(2K)}-1|/|s|\leq1/(2K)$. Equations (7) and (9) therefore give

$$
\left\|\frac{Q_{f,n}-J_n}{s}\psi\right\|
\leq\varepsilon_K(R)\|(\mathcal E_K+1)^{1/2}\psi\|,
\qquad
\varepsilon_K(R)\leq C_R\left[\frac1{\sqrt K}+\frac{\sqrt{\log(K+1)}}K\right]\to0.
\tag{10}
$$

This estimate extends continuously to $s=0$ and is uniform up to both Weyl walls. Together with the kernel ratio in (7), Cauchy–Schwarz proves relative-form convergence of the finite collection of soft and low Coulomb modes, with comparison form equal to their positive coarse form plus $\mathcal E_K+1$.

The same estimate at $n=0$ proves

$$
\|\mathcal A_{\rm half,K}\psi\|
\leq C K^{-1/2}\|(\mathcal E_K+1)^{1/2}\psi\|.
\tag{11}
$$

After any common massive-quasiparticle change of frame, let $D_K$ denote the coarse radial covariant derivative. The fine derivative is $D_K+\mathcal A_{\rm half,K}$ in that frame. Expanding its square and using (11) bounds their rotor-form difference by

$$
C K^{-1/2}\left[\|D_K\psi\|^2+\langle\psi,(\mathcal E_K+1)\psi\rangle\right].
\tag{12}
$$

All estimates are inequalities on the common finite smooth core and extend to its closure. They do not require division by a soft charge or a pointwise boundary value of a section.

## Common subtraction and scalar potential

Choose one regular interior holonomy $h_*$, and use the common free vacuum there to specify the scalar subtraction. Subtract the common free vacuum energy. In each electric model also subtract the vacuum contractions of modes outside a fixed soft set, evaluated at $h_*$. Denote these full scalar subtractions by $C^f_K$ and $C^W_K$. They depend on $K,L,m,g$, but not on the flux sector.

The uniform hard-tail estimates hold with these fixed subtractions. Changing the holonomy in the hard contractions costs at most $O(\sqrt{|n|}+1)$ per mode; changing the sine kernel by a bounded root shift costs $O(n^{-3})$ times an $O(|n|)$ contraction. Their weighted tails vanish uniformly. The free holonomy-dependent vacuum potential is uniformly bounded by the periodic-quadrature estimate in lattice-current.md and is identical in both models.

There is no unaccounted residual scalar potential in the comparison. At a Weyl wall the covariant soft charge is a stabilizer generator and annihilates the positive-mass free vacuum. Its vacuum pair kernel therefore vanishes there. The uniformly Hilbert–Schmidt first derivative of the free positive-energy projector bounds that pair kernel by a constant times the distance to the wall, uniformly in $K$. Hence the coarse soft vacuum form itself stays bounded at the wall. For each fixed $R$, (10) then makes the difference of low-mode vacuum expectations at $h$ tend to zero uniformly, including its soft-pole limit. The same is true at $h_*$. For the remaining modes, the difference of the two subtracted expectations is bounded by the sum of their $O(R^{-1/2})$ tails. Taking $K\to\infty$ first and then $R\to\infty$ gives

$$
\sup_h\left|\bigl[\Delta C_K(h)-\Delta C_K(h_*)\bigr]\right|\longrightarrow0,
\tag{13}
$$

where $\Delta C_K$ denotes the fine-minus-coarse contraction difference in the common local vacuum frame. Exact on-site Casimir scalars arising from expanding (2) are included in $C^f_K-C^W_K$ and cancel from sector differences.

## Uniform energy control

Let $\widehat H^X_K=H^X_K-C^X_K$ for $X=f,W$. Split its Coulomb form at a fixed sufficiently large threshold. The low part is positive minus a uniformly finite scalar. Its hard tail is arbitrarily small relative to $\mathcal E_K+1$. The free excitation energy bounds $\mathcal E_K$ from below. Consequently both theories obey

$$
\widehat H^X_K\geq c\mathcal E_K+K^X_{\rm rotor}-C,
\qquad c>0,
\tag{14}
$$

uniformly in $K$. Here the rotor is the corresponding nonnegative radial form; (12) also permits either rotor to be used after reducing $c$ and changing $C$.

There are uniform trial upper bounds in both rank-two center sectors. Choose a smooth scalar function supported in two regular interior subintervals exchanged by the center reflection, with either required center parity, and multiply it by the common free vacuum section. Its norm is fixed. Its free excitation energy is zero; its vacuum potential is uniformly bounded; finitely many soft charge norms are uniformly bounded away from the poles; the subtracted hard tail is bounded; and its radial derivative is uniformly bounded because positive-mass Bogoliubov derivatives converge in Hilbert–Schmidt norm. The finite blocking map fixes the required parity and does not alter it with $K$.

Thus the ground energies of $\widehat H^f_K$ and $\widehat H^W_K$ are bounded above and below uniformly in each sector. Their normalized ground states have uniformly bounded $\mathcal E_K$ expectation and rotor energy by (14). For any fixed $R$, their positive Coulomb energy below $R$ is also bounded, with a constant that may depend on $R$; this follows by moving the bounded scalar subtraction and the small high tail to the other side of the energy estimate. Equations (10)–(12) transfer these fixed-$R$ low-form and rotor bounds to the other model as well: the kernel ratio is bounded away from zero for sufficiently large $K$, and the additive charge error has vanishing energy-relative norm.

## Min–max transfer of sector ground energy

Evaluate the difference of the two renormalized forms on a normalized ground state of either theory in the same coarse sector. The interaction tails contribute at most $C R^{-1/2}$ by the uniform energy bound. The finite low collection and the rotor contribute a quantity tending to zero as $K\to\infty$, for fixed $R$, by (10)–(12). The scalar-potential remainder is covered by (13).

Using a ground state of each theory as a trial state for the other gives

$$
\limsup_{K\to\infty}
\left|\bigl[E^f_p(K)-C^f_K\bigr]
-\bigl[E^W_{p-1}(K)-C^W_K\bigr]\right|
\leq C R^{-1/2}.
$$

Letting $R\to\infty$ proves convergence of this difference to zero. Subtracting the two values $p=0,1$ eliminates $C^f_K-C^W_K$ and proves (1). The estimates apply to every integer $K$ sufficiently large, including both parities, so the comparison uses the full even-$M$ sequence stipulated in the input.

## Consequence if the exact comparator ordering is used

The positive-mass Wilson comparison has $E^W_0(K)\leq E^W_1(K)$ at every sufficiently fine cutoff, as proved separately in continuum-positivity.md. Equation (1) then implies

$$
\limsup_{\substack{M\to\infty\\M\ {m even}}}
\bigl[E^f_1(M,L;m,g)-E^f_0(M,L;m,g)\bigr]\leq0
$$

for every fixed $L,g,m>0$. This conclusion does not assume that the inner limit exists. If all the inner limits required by the proposition exist, they are nonpositive. Any subsequent tension limit is then nonpositive as well. If a required limit fails, that already violates the proposition's existence clause. Thus this comparison and the exact Wilson ordering establish the [negative resolution](../output/counterexample.md) of the literal bare-link-zero formulation, without using the conditional infrared sine law or proving a nonzero condensate. The combined derivation awaits independent review.
