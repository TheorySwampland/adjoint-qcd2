# Free holonomy vacuum potential in the full cutoff sequence

Date: 2026-10-29. Status: analytic calculation for the exact staggered dispersion at fixed positive mass and circumference. This proves convergence of the free scalar term needed in the dynamical-holonomy construction; it does not by itself prove convergence of the interacting Hamiltonian. The derivation is new to this research record and awaits independent review.

## Result

Write $M=2K$, $a=L/(2K)$, and let $e^{ih}$ be a spatial holonomy. Let $E^{\mathrm{free}}_K(h)$ be the ground energy of the quadratic fermion Hamiltonian in this background, before adding the electric form. For every fixed $m,L>0$ and reference holonomy $h_*$,

$$
E^{\mathrm{free}}_K(h)-E^{\mathrm{free}}_K(h_*)\longrightarrow
\frac m\pi\sum_{\ell=1}^{\infty}\frac{K_1(mL\ell)}\ell
\left[\chi_{\mathrm{adj}}(e^{i\ell h})-\chi_{\mathrm{adj}}(e^{i\ell h_*})\right].
\tag{1}
$$

Here $K_1$ is the modified Bessel function. Convergence is uniform with the first two Cartan derivatives on every bounded Cartan set, in particular on the closed Weyl alcove. Both parities of $K$ are included. The right-hand side is Weyl invariant and center invariant. The subtraction is one scalar common to all flux sectors; it does not alter any stipulated energy difference.

## Exact one-color sum

For one adjoint weight with $\alpha(h)=2\pi\eta$, the $K$ positive one-particle energies are

$$
f_K(n+\eta)=\sqrt{\left(\frac{2K}{L}\right)^2\sin^2\frac{\pi(n+\eta)}K
+m^2\cos^2\frac{\pi(n+\eta)}K},\qquad n\pmod K.
\tag{2}
$$

The Majorana ground energy is minus one half their sum. This counts $K(N^2-1)$ positive modes, as required by the finite Clifford module. At $m=a^{-1}$, (2) is constant and gives the exact dimer ground energy $-K(N^2-1)/(2a)$.

Set $\omega=2\pi/L$ and choose any centered set $I_K$ of $K$ consecutive integer representatives. Define

$$
S_K(\eta)=\sum_{n\in I_K}f_K(n+\eta),\qquad D_K(\eta)=S_K(\eta)-S_K(0).
$$

The function $f_K$ is $K$-periodic and even. Consequently $S_K$ is $1$-periodic and even, independently of the parity of $K$, and $D_K(0)=D_K'(0)=0$.

Differentiating the square root gives the exact useful identity

$$
f_K''(s)=\frac{\omega^2m^2}{f_K(s)^3}-\left(\frac\pi K\right)^2f_K(s).
\tag{3}
$$

The second term must be retained when summing over all modes. Its contribution survives the continuum limit even though its coefficient tends to zero.

## Uniform second derivative

For $\eta$ in any fixed bounded interval, the first term of (3) is bounded by $C_{m,L,H}(1+|n|)^{-3}$ outside a fixed finite set, uniformly for large $K$ and $n\in I_K$. This follows from $|\sin x|\geq c|x|$ on the principal half-period; the finitely many low modes are controlled by fixed $m>0$. Pointwise convergence and summable domination imply

$$
\sum_{n\in I_K}\frac{\omega^2m^2}{f_K(n+\eta)^3}
\longrightarrow
\sum_{n\in\mathbb Z}\frac{\omega^2m^2}{[\omega^2(n+\eta)^2+m^2]^{3/2}}
\tag{4}
$$

uniformly in $\eta$. Uniformity of the finite set follows from smooth convergence of (2).

For the second term, write $\mu_K=mL/(2K)$. The inequality

$$
\left|\sqrt{\sin^2 x+\mu_K^2\cos^2 x}-|\sin x|\right|\leq\mu_K
$$

reduces the calculation to a shifted Riemann sum. Since $\int_{-1/2}^{1/2}|\sin\pi x|\,dx=2/\pi$,

$$
\left(\frac\pi K\right)^2S_K(\eta)\longrightarrow\frac{4\pi}{L}=2\omega
\tag{5}
$$

uniformly on the same bounded interval. Therefore

$$
D_K''(\eta)\longrightarrow
G(\eta):=\sum_{n\in\mathbb Z}\frac{\omega^2m^2}{[\omega^2(n+\eta)^2+m^2]^{3/2}}-2\omega.
\tag{6}
$$

Integrating twice from $0$ with the exact initial conditions proves uniform $C^2$ convergence of $D_K$ to the unique function $D$ with $D(0)=D'(0)=0$ and $D''=G$. The periodicity of every $D_K$ is inherited by the limit. This proof never restricts to a parity subsequence.

## Identification of the limit

The symmetric continuum expression

$$
R(\eta)=\lim_{J\to\infty}\sum_{n=-J}^{J}
\left[\sqrt{\omega^2(n+\eta)^2+m^2}-\sqrt{\omega^2n^2+m^2}\right]
$$

has $R(0)=R'(0)=0$ and second derivative equal to the sum in (6). Pairing $n$ with $-n$ makes this difference and its first two derivatives convergent on bounded intervals. Hence the actual lattice limit is

$$
D(\eta)=R(\eta)-\omega\eta^2.
\tag{7}
$$

The quadratic term is essential: the symmetric continuum mode subtraction alone is not periodic in $\eta$. It satisfies $R(\eta+1)-R(\eta)=\omega(2\eta+1)$. The high lattice modes in (5) supply exactly the correction that restores large-gauge periodicity. This is a term in the limit of the specified free spectrum, not an added counterterm.

For completeness, Fourier transformation gives a periodic closed expression. Away from $x=0$, the proper-time representation of the square root and a Gaussian integral give

$$
\int_{\mathbb R}\frac{dp}{2\pi}\,e^{ipx}\sqrt{p^2+m^2}
=-\frac{m}{\pi|x|}K_1(m|x|).
$$

Applying Poisson summation to the second derivative in (6), which is absolutely integrable, and then imposing $D(0)=0$, yields

$$
D(\eta)=-\frac{2m}{\pi}\sum_{\ell=1}^{\infty}\frac{K_1(mL\ell)}\ell
\bigl[\cos(2\pi\ell\eta)-1\bigr].
\tag{8}
$$

The exponential decay of $K_1(mL\ell)$ at fixed positive $mL$ justifies all Cartan derivatives of this expression. Summing $-D/2$ over the adjoint weights and subtracting its value at $h_*$ gives (1).

As a normalization check only, the one-color massless limit of (8) on $0\leq\eta\leq1$ is $D(\eta)=(2\pi/L)\eta(1-\eta)$. Its Majorana vacuum-energy difference at $\eta=1/2$ is $-\pi/(4L)$, the periodic-to-antiperiodic Casimir difference. The proof above uses fixed $m>0$ and does not assert bounds uniform in the small-mass limit.

## Use in the interacting construction

The old [finite-CAR record](../../adjoint-qcd2-sine-law/work/lattice-current.md) supplied a uniform bound on the free holonomy potential. Equations (1)–(6) upgrade that input to actual uniform convergence and fix the finite periodic part uniquely. This removes the free-scalar ambiguity from a fixed-circle Mosco or min–max convergence argument. Convergence of the interacting charge forms, rotor connection, and exact center-sector action still has to be supplied separately.
