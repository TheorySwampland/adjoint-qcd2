# A local current bound from translation averaging

Date: 2026-10-29. Status: analytic local-kernel estimates for the auxiliary massless and massive adjoint-current Fock theories. They bound the connected-current seam response using only the corresponding free-excitation energy density, without a pointwise bound on a four-point function. The positive-mass extension uses the new weighted-CAR estimate in [extensive-stability.md](extensive-stability.md); it does not substitute massive energy into a massless energy bound. Gauge-edge reconnection, the identification of its buffer state, and the anchor electric response remain unproved.

## Result and role

The [smooth exchange calculation](smooth-gluing.md) leaves an electric response integrated against the cumulative-charge kernel

$$
B_\ell(x,y)=\ell-\max(x,y),\qquad 0\leq x,y\leq\ell,
\tag{1}
$$

multiplied by smooth functions of the rotation profile. The relevant response involves a connected four-point function. Pointwise control of that function would be sufficient but is stronger than necessary.

Let $\omega$ be a translation-invariant state of the massless adjoint Majorana current theory on a circle of length $L\geq2\ell$. Suppose its free excitation energy per length is $e_L<\infty$. For a fixed-shape rotation profile in a buffer of width $\ell$, the connected-current contribution obeys

$$
\boxed{
|\text{connected electric response}|
\leq C_Ng^2\left[\ell^3\left(e_L+\frac{C_N}{L^2}\right)
+\ell^2\sqrt{e_L+\frac{C_N}{L^2}}\right].
}
\tag{2}
$$

The constants also depend on the total variation of the fixed profile, but not on the circumference or a current-mode cutoff. If $e_L=O_N(g^2)$ and $\ell$ is of order $g^{-1}$, the bound is $O_N(g)$. Adding the explicit quasifree response and the kinetic bound from the smooth-exchange record gives the expected finite surface scale in this auxiliary setting.

The massless proof has two ingredients: translation invariance keeps only the diagonal Fourier transform of the two-variable kernel, and the positive-frequency current energy bound controls the resulting weighted current sum. Neither ingredient requires pointwise current correlation functions. At fixed positive mass, the last section proves a uniform finite bound of the same required local type, with a constant depending on $m$ and $\ell$.

## Current convention

Use the two commuting chiral current algebras from the old unit's [Coulomb-form derivation](../../adjoint-qcd2-sine-law/work/coulomb-form.md):

$$
[J_m^A,J_n^B]=if^{ABC}J_{m+n}^C+\kappa m\delta^{AB}\delta_{m+n,0},
\qquad\kappa=\frac N2,
$$

and the same relation for $\bar J_n$. Let

$$
Q_n=J_n+\bar J_{-n},\qquad
\rho(x)=\frac1L\sum_{n\in\mathbb Z}Q_ne^{2\pi inx/L}.
$$

Write $E=L_0+\bar L_0$. The free Sugawara identity gives

$$
\sum_{n>0,A}\|J_n^A\psi\|^2\leq N\langle L_0\rangle_\psi,
\qquad
\sum_{n>0,A}\|\bar J_n^A\psi\|^2\leq N\langle\bar L_0\rangle_\psi,
\tag{3}
$$

and $Q_0^2\leq4NE$ as a quadratic-form inequality. The unshifted conformal free energy is $(2\pi/L)E$. If a sector's finite Ramond lowest weight is subtracted to define the excitation energy, add $C_N/L$ to the physical energy in applying (3). This accounts for the harmless $C_N/L^2$ term in (2).

For $n>0$ set

$$
a_n=\sum_A\|J_n^A\psi\|^2,
\qquad b_n=\sum_A\|\bar J_n^A\psi\|^2.
$$

The vacuum-subtracted vector-current summand is

$$
Q_{-n}\cdot Q_n-\kappa d n
=A_n+B_n+C_n+C_n^\dagger,
\qquad d=N^2-1,
$$

with $\langle A_n\rangle=a_n$, $\langle B_n\rangle=b_n$, and

$$
|\langle C_n\rangle|\leq\sqrt{a_n}\sqrt{b_n+\kappa dn}.
\tag{4}
$$

Equation (4) follows by Cauchy–Schwarz and reordering one current. It is valid for arbitrary vectors in the free-energy form domain. Mixed states follow by the same argument in a purification, or by linearity followed by concavity of the square root.

## A general averaged kernel estimate

For a real symmetric two-variable kernel $K$ supported in the buffer, define

$$
k(p)=\int dx\,dy\,K(x,y)e^{ip(x-y)},
\qquad p_n=\frac{2\pi n}{L}.
\tag{5}
$$

Translation invariance implies $\omega(Q_m\cdot Q_n)=0$ unless $m+n=0$. Consequently, with a finite mode cutoff first,

$$
\omega\left(\int dx\,dy\,K(x,y)\rho(x)\cdot\rho(y)\right)
=\frac{k(0)}{L^2}\omega(Q_0^2)
+\frac2{L^2}\sum_{n>0}k(p_n)\omega(Q_{-n}\cdot Q_n).
\tag{6}
$$

For a nonsymmetric real kernel, replace it by its symmetric part; only that part contributes to the real energy form. A translated kernel $K_b(x,y)=K(x-b,y-b)$ has the same expectation. Thus (6) can equivalently be obtained by averaging the location of the buffer before evaluating the state.

Subtract the central vacuum contraction in the positive modes. Its divergent scalar is

$$
\frac{2\kappa d}{L^2}\sum_{n>0}n\,k(p_n).
$$

No assertion that this scalar is finite is needed. The following estimate proves convergence of the vacuum-subtracted expectation. Set

$$
B_0=\sup_p|k(p)|,\qquad
B_{1,L}=\frac{2\pi}{L}\sum_{n>0}p_n|k(p_n)|^2.
\tag{7}
$$

If $B_0,B_{1,L}<\infty$, equations (3)–(4) imply

$$
\boxed{
|\omega(V_K^{\mathrm{sub}})|
\leq C_N\left[B_0\,e_L^*+\sqrt{B_{1,L}}\sqrt{e_L^*}\right],
\qquad
e_L^*=\frac{2\pi}{L^2}\omega(E).
}
\tag{8}
$$

The zero mode is included using $Q_0^2\leq4NE$; subtracting a chosen finite zero-mode vacuum expectation changes only the already allowed $C_NB_0/L^2$ term.

For clarity, write $w_n=2k(p_n)/L^2$. The excitation part of (4) is bounded by

$$
2\sup_n|w_n|\sum_{n>0}(a_n+b_n).
$$

The vacuum cross term is bounded by

$$
2\sqrt{\kappa d}\left(\sum_{n>0}a_n\right)^{1/2}
\left(\sum_{n>0}n|w_n|^2\right)^{1/2},
$$

and

$$
\sum_{n>0}n|w_n|^2=\frac{B_{1,L}}{\pi^2L^2}.
$$

Substitution of (3) proves (8). This calculation is why the bound uses the energy density rather than the total energy: the kernel coefficients carry $L^{-2}$, while the current-energy sum is of order $L$ times the physical energy.

## Brownian kernel and profile coefficient

The kernel (1) has the positive factorization

$$
B_\ell(x,y)=\int_0^\ell ds\,\mathbf1_{0\leq x\leq s}\mathbf1_{0\leq y\leq s}.
$$

Its diagonal Fourier transform is therefore

$$
\begin{aligned}
k_B(p)
&=\int_0^\ell ds\left|\int_0^s e^{ipx}\,dx\right|^2\\
&=\frac{2\ell}{p^2}-\frac{2\sin(p\ell)}{p^3},
\qquad k_B(0)=\frac{\ell^3}{3}.
\end{aligned}
\tag{9}
$$

In particular,

$$
|k_B(p)|\leq C\min(\ell^3,\ell p^{-2}).
\tag{10}
$$

Multiplication by the profile functions preserves the needed decay. For

$$
K_{fg}(x,y)=f(x)B_\ell(x,y)g(y),
$$

one has

$$
k_{fg}(p)=\int_0^\ell ds
\left(\int_0^s f(x)e^{ipx}\,dx\right)
\left(\int_0^s g(y)e^{-ipy}\,dy\right).
\tag{11}
$$

For absolutely continuous $f$, integration by parts bounds the first factor by

$$
\min\left(s\|f\|_\infty,
\frac{2\|f\|_\infty+\int_0^\ell|f'|}{|p|}\right).
$$

Thus (10) holds with a constant depending only on the sup norms and total variations of $f,g$. The seam coefficients $f=\cos^2\theta$, $\sin^2\theta$, and $\sin\theta\cos\theta$ have uniformly bounded values and variations for a fixed-shape profile.

For $L\geq2\ell$, the elementary discrete sums following from (10) give

$$
B_0\leq C\ell^3,
\qquad B_{1,L}\leq C\ell^4.
\tag{12}
$$

To verify the second bound, split physical momentum at $|p|=\ell^{-1}$. Below that scale, $p|k(p)|^2\leq C\ell^6p$; above it, $p|k(p)|^2\leq C\ell^2p^{-3}$. Their discrete integrals are $O(\ell^4)$ uniformly in the mesh $2\pi/L\leq\pi/\ell$. Equations (8) and (12) prove the local scale appearing in (2).

The kernel has sharp endpoint indicators, so a bound on its full two-variable Fourier matrix can be unnecessarily divergent. Translation averaging is material here: only the diagonal transform (9) is required, and it has the sufficient $p^{-2}$ decay without discarding any endpoint term.

## Connected correlation without a pointwise estimate

Let $\omega_{\mathrm q}$ be the quasifree state with the same full fermionic two-point covariance as $\omega$. Positivity of a CAR covariance gives such a state. It inherits translation invariance and color invariance. Since the free Hamiltonian is quadratic,

$$
\omega_{\mathrm q}(H_{\mathrm{free}})=\omega(H_{\mathrm{free}}).
\tag{13}
$$

The connected current correlation needed by the smooth rotation is precisely the difference between the current two-point function of $\omega$ and its Wick contraction in $\omega_{\mathrm q}$. All spin and chirality indices are retained in making this statement. The scalar ultraviolet subtraction is identical for the two states and cancels. Applying (8) to each state yields

$$
\left|\int dx\,dy\,K(x,y)
\bigl[\omega(\rho(x)\cdot\rho(y))-\omega_{\mathrm q}(\rho(x)\cdot\rho(y))\bigr]\right|
\leq2C_N\left[B_0e_L^*+\sqrt{B_{1,L}e_L^*}\right].
\tag{14}
$$

This proves the connected-current part of (2) for the profile kernels in (11). It does not assume that the connected four-point function exists pointwise, has a fixed sign, or satisfies a pointwise logarithmic bound.

## Positive-mass extension

Equation (8) uses the massless Sugawara energy form. The positive-mass free vacuum has Bogoliubov amplitudes of order $m/|p|$ at high physical momentum. Its physical massless free-excitation energy therefore has the logarithmic integral $\int^\Lambda dp\,m^2/p$. It is not in that energy-form domain after the cutoff is removed. Replacing $e_L^*$ in (8) by the massive excitation density would be invalid.

The [weighted-CAR derivation](extensive-stability.md) supplies a different argument. It defines auxiliary chiral currents on the massive quasiparticle annihilators themselves. Their oscillator energy is bounded by $C_NL F_{m,L}$, where $F_{m,L}$ is the nonnegative massive free excitation operator. The physical vector current equals the sum of these auxiliary currents plus a quadratic correction containing one momentum-smoothed fermion field. Its squared smoothing norm is $O_N(1+mL)$.

For the local kernel, choose a fixed

$$
\Lambda_0\geq\max(m,\ell^{-1}).
$$

If (10) holds with constant $A$, the bilateral Lorentzian weight

$$
w(p)=\frac{2A\ell^3}{1+(p/\Lambda_0)^2}
\tag{15}
$$

majorizes $|k_{fg}(p)|$ at every physical momentum. Its periodic Fourier kernel is a positive periodization of an exponential. The weighted-CAR bound therefore controls the correction square by $C_{N,m,\ell}L(\langle\mathcal N\rangle+L)$, with $m\mathcal N\leq F_{m,L}$. The auxiliary current terms use Sugawara. Moving the auxiliary creation current past the correction isolates a scalar commutator, which cancels in the massive-vacuum subtraction; the remaining normal commutator has the same extensive bound.

The signs of $k_{fg}$ cause no monotonicity assumption after subtraction. The correction square is bounded in absolute value by weighted raw norms in the state and in the vacuum, using $|k_{fg}|\leq w$. Mixed terms use this majorant in Cauchy–Schwarz. The auxiliary pair term instead uses the already finite sum $B_{1,L}$. These are the separate estimates recorded in equations (30)–(31) of extensive-stability.md.

Combining that result with the Fourier identity (6) and the zero-mode estimate gives the positive-mass local theorem:

$$
\boxed{
|\omega(V_K^{m,\mathrm{sub}})|
\leq C_{N,m,\ell}\left(1+e_{m,L}+\sqrt{e_{m,L}}\right),
\qquad
e_{m,L}=\frac{\omega(F_{m,L})}{L},
\quad L\geq\max(2\ell,m^{-1}).
}
\tag{16}
$$

Here $\omega$ is a translation-invariant state in the massive quasiparticle Fock representation, and the scalar subtraction is that of the massive free vacuum. The constant includes the profile's bounded values and total variations. It need not remain bounded as $m\downarrow0$.

The quasifree state with the same covariance also has the same massive quadratic energy. Subtracting its instance of (16) proves

$$
\boxed{
\left|\int dx\,dy\,K(x,y)
\bigl[\omega(\rho(x)\cdot\rho(y))-\omega_{\mathrm q}(\rho(x)\cdot\rho(y))\bigr]\right|
\leq2C_{N,m,\ell}\left(1+e_{m,L}+\sqrt{e_{m,L}}\right).
}
\tag{17}
$$

Thus the interacting connected-current part of the smooth-seam response is controlled for supplied states satisfying these hypotheses. A bounded massive excitation density is sufficient; no pointwise four-point estimate is required.

## Gauge scope

The position-space identification (6) has been written in an untwisted, translation-invariant color frame. The weighted-CAR estimate itself allows bounded holonomy shifts, but a dynamical gauge ground state and an anchored open-buffer state must still be related to the appropriate covariant Fourier expression. Color and chirality covariance indices must be kept when taking the quasifree state; they cannot be replaced by a scalar covariance merely because the original state is gauge invariant.

The extensive stability bound supplies a global massive excitation density bound for the circle ground state. It does not automatically prove that the state produced by an edge reconnection has the local current representation used in (17), or control correlations of the transferred charge with the anchor electric operator. A full gluing map also has to relabel the gauge variables outside the buffer when it exchanges the copies, so that no long electric tail remains.

The proved advance is the finite positive-mass connected-current bound (17), with an explicit buffer-kernel calculation and a physical-energy proof. The geometric and anchor steps remain necessary before it can establish the continuum-first thermodynamic limit.
