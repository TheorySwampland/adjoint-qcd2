# Uniform Coulomb tail for the finite staggered CAR system

Date: 2026-10-29. Status: analytic finite-cutoff result, not independently reviewed. At frozen trivial holonomy, the actual staggered free-fermion charges obey a cutoff-uniform bound after vacuum subtraction. The bound gives spectral convergence for an auxiliary Coulomb Hamiltonian with the nonzero-mode electric interaction. It does not yet construct the full gauge Hamiltonian with dynamical holonomy or its flux sectors.

## Model and normalization

Write $M=2K$, $a=L/M$, and $d=N^2-1$. Set every spatial adjoint link to the identity for the present calculation. Define

$$
\chi_r^A=M^{-1/2}\sum_{j=0}^{M-1}e^{-2\pi irj/M}\chi_j^A,
\qquad \{\chi_r^A,\chi_s^B\}=\delta^{AB}\delta_{r+s,0\bmod M}.
$$

For $1\leq r<K$, choose annihilators $b_r^A=\chi_r^A$. The two real zero modes at $r=0,K$ give a fixed finite Clifford factor. The massless free excitation Hamiltonian is

$$
F_{M,0}=\frac1a\sum_{r=1}^{K-1}\sum_A\sin\frac{\pi r}{K}\,b_r^{A\dagger}b_r^A.
$$

Define the dimensionless comparison energy and nonzero-mode particle number by

$$
\mathcal E_K=\sum_{r=1}^{K-1}\sum_A w_r b_r^{A\dagger}b_r^A,
\qquad w_r=\min(r,K-r),\qquad
\mathcal N_K=\sum_{r,A}b_r^{A\dagger}b_r^A.
$$

The elementary sine bounds give

$$
\frac4L\mathcal E_K\leq F_{M,0}\leq\frac{2\pi}{L}\mathcal E_K.
\tag{1}
$$

Each positive integer weight has multiplicity at most $2d$. Filling the lowest weights therefore proves the operator inequality

$$
\mathcal N_K^2\leq4d\mathcal E_K.
\tag{2}
$$

Including the finite zero-mode factor changes only a constant in a bound by $\mathcal E_K+1$.

The site charge and its unnormalized Fourier transform are

$$
Q_j^A=-\frac i2f^{ABC}\chi_j^B\chi_j^C,
\qquad Q_n^A=\sum_j e^{-2\pi inj/M}Q_j^A
=-\frac i2f^{ABC}\sum_{r\bmod M}\chi_r^B\chi_{n-r}^C.
\tag{3}
$$

The nonzero-mode Coulomb expression obtained by inverting the periodic difference operator is

$$
V_{C,M}=\frac{g^2L}{8}\sum_{n=1}^{M-1}c_M(n)Q_{-n}\cdot Q_n,
\qquad c_M(n)=\frac1{M^2\sin^2(\pi n/M)}.
\tag{4}
$$

For the original gauge theory the electric zero mode, holonomy, and residual Gauss law must also be retained. Equation (4), acting on the free-fermion Fock space or its total-color-singlet subspace, defines the auxiliary model studied here. It is not asserted to be an invariant restriction of the full circle theory.

Let $\Omega_K$ be the free vacuum, with a fixed color-singlet zero-mode choice, and put

$$
v_K(n)=\langle\Omega_K,Q_{-n}\cdot Q_n\Omega_K\rangle.
$$

The main estimate is

$$
\boxed{\left|\left\langle\psi,
\sum_{R<n\leq K}c_M(n)\bigl(Q_{-n}\cdot Q_n-v_K(n)\bigr)\psi
\right\rangle\right|
\leq\frac{C_N}{\sqrt R}\langle\psi,(\mathcal E_K+1)\psi\rangle,}
\tag{5}
$$

for $R\geq1$, uniformly in $K$. The tail is zero if $R\geq K$. The other half of the Fourier sum has the same bound. Factors such as $g^2L/8$ are outside (5).

## Finite CAR decomposition

For $1\leq n\leq K$, split the summands of (3) according to positive and negative Fourier indices:

$$
Q_n=A_n+P_n+C_n^\dagger+Z_n.
\tag{6}
$$

The notation suppresses the finite color index. The four pieces have the following exact support.

* $A_n$ preserves particle number and shifts an index by $n$ within $\{1,\ldots,K-1\}$. Its one-particle matrix is a partial shift times a fixed color matrix, with operator norm bounded by a constant depending only on $N$.
* $P_n$ annihilates pairs with $r+s=n$.
* $C_n^\dagger$ creates pairs with $r+s=2K-n$.
* $Z_n$ contains a zero Fourier mode. It has only a bounded number of terms, each a bounded CAR monomial, so $\|Z_n\|\leq C_N$ uniformly in $K,n$.

At $n=K$ the two pair supports coincide, which causes no problem. At every fixed $n$, a given nonzero momentum mode belongs to only a bounded number of the pair terms, because its partner is determined and the number of colors is fixed.

By (2), the number-preserving term obeys

$$
\|A_n\psi\|^2\leq C_N\langle\psi,\mathcal E_K\psi\rangle.
\tag{7}
$$

For a pair-annihilation operator $P=\sum_e a_e b_{r_e}b_{s_e}$, Hilbert-space Cauchy–Schwarz gives

$$
\|P\psi\|^2\leq
\left(\sum_e\frac{|a_e|^2}{w_{r_e}+w_{s_e}}\right)
\sum_e(w_{r_e}+w_{s_e})\|b_{r_e}b_{s_e}\psi\|^2.
$$

Since $n_rn_s\leq n_r,n_s$ and every mode occurs in at most $O_N(1)$ edges, the last sum is at most $C_N\langle\mathcal E_K\rangle_\psi$. For the support $r+s=n$, define

$$
F_K(n)=1+\sum_{r=1}^{n-1}\frac1{w_r+w_{n-r}}.
$$

If $n\leq K/2$, all denominators equal $n$, so $F_K(n)\leq2$. If $K/2<n\leq K$, the middle terms have denominator $n$, while the two end portions have denominators $K-n+2s$. Comparing their harmonic sums with an integral yields

$$
F_K(n)\leq C\left[1+\log\frac K{K-n+1}\right].
\tag{8}
$$

Reflection $r\mapsto K-r$ turns the creation support into the same annihilation support and leaves $w_r$ unchanged. Consequently,

$$
\|P_n\psi\|^2+\|C_n\psi\|^2
\leq C_NF_K(n)\langle\psi,\mathcal E_K\psi\rangle.
\tag{9}
$$

The logarithm near $n=K$ is the expected difficulty of a masslike bilinear connecting the two Fermi points. It will be summable with the actual Coulomb kernel; it has not been discarded by replacing the lattice algebra with an affine current algebra.

## Vacuum subtraction before the estimate

For a pair annihilator with skew one-particle kernel $B$, the exact CAR identity has the form

$$
[C,C^\dagger]=\nu-d\Gamma(B^\dagger B),
\qquad \nu=\|C^\dagger\Omega\|^2.
$$

The pairing matrices in (6) are partial reflections times fixed color matrices. Their operator norms are uniformly bounded, and their ranks are $O_N(n)$. Therefore

$$
\nu_n\leq C_Nn,\qquad
\|B_n^\dagger B_n\|\leq C_N,
$$

and

$$
\|C_n^\dagger\psi\|^2-\nu_n\|\psi\|^2
=\|C_n\psi\|^2-\langle\psi,d\Gamma(B_n^\dagger B_n)\psi\rangle.
\tag{10}
$$

This identity cancels the ultraviolet vacuum contribution before any norm estimate. The terms in $Z_n\Omega$ and $C_n^\dagger\Omega$ have different nonzero-mode particle number, so their vacuum cross term vanishes. The remaining zero-mode vacuum scalar is uniformly bounded.

Expanding (6), applying (7)–(10), and bounding the mixed terms by Cauchy–Schwarz gives

$$
\left|\langle\psi,(Q_{-n}\cdot Q_n-v_K(n))\psi\rangle\right|
\leq C_N\left[F_K(n)+\sqrt{nF_K(n)}\right]
\langle\psi,(\mathcal E_K+1)\psi\rangle.
\tag{11}
$$

For example, the potentially largest mixed term is bounded by a constant times
$\sqrt{F_K(n)\langle\mathcal E_K+1\rangle}\sqrt{F_K(n)\langle\mathcal E_K\rangle+n\|\psi\|^2}$. The bounded zero-mode pieces are absorbed by the same expression. No commutator between distinct charge modes is needed.

## Summation with the lattice kernel

For $1\leq n\leq K$, $\sin(\pi n/(2K))\geq n/K$, and hence $c_M(n)\leq1/(4n^2)$. Equations (8) and (11) imply (5). Explicitly,

$$
\sum_{R<n\leq K}\frac{F_K(n)}{n^2}\leq\frac C R,
\qquad
\sum_{R<n\leq K}\frac{\sqrt{F_K(n)}}{n^{3/2}}\leq\frac C{\sqrt R}.
$$

For the lower half these are ordinary convergent tails. For $n>K/2$, use $n\asymp K$ and

$$
\sum_{\ell=0}^{\lfloor K/2\rfloor}\left(1+\log\frac K{\ell+1}\right)\leq CK.
$$

The analogous sum of square roots is also $O(K)$, by Cauchy–Schwarz. Thus the upper half contributes $O(K^{-1})$ and $O(K^{-1/2})$ respectively. This proves uniformity even in the branch-mixing region near lattice momentum $\pi$.

## Exact scalar identity in the branch-mixing region

There is a useful additional simplification. Clifford multiplication and the Lie-algebra Jacobi identity give

$$
\sum_AQ_j^AQ_j^A=C_2(\rho)\,1,
\qquad C_2(\rho)=\frac{N(N^2-1)}8.
\tag{12}
$$

In the Clifford expansion the degree-four coefficient is $f^{A[BC}f^{DE]A}=0$, the degree-two coefficient is symmetric and vanishes on antisymmetric Clifford degree two, and the scalar is $f^{ABC}f^{ABC}/8$. This is also the Casimir of the on-site representation with highest weight equal to the Weyl vector.

Finite Fourier Parseval therefore implies

$$
\sum_{n=0}^{M-1}Q_{-n}\cdot Q_n=M^2C_2(\rho)\,1.
\tag{13}
$$

Replacing $\csc^2(\pi n/M)$ by $\cot^2(\pi n/M)$ in the vacuum-subtracted nonzero-mode sum changes it only by

$$
-\frac{Q_0^2-\langle Q_0^2\rangle_{\Omega_K}}{M^2}.
$$

This is exactly zero on total-color singlets with a singlet vacuum. Without that restriction it is $O(M^{-2})(\mathcal E_K+1)$ as a form, since $Q_0$ is a bounded-color number operator plus a finite zero-mode term and (2) applies. The cotangent kernel vanishes at momentum $\pi$. This identity makes its suppression transparent, although the proof of (5) already handles the original kernel.

## Fixed positive mass

The exact free staggered dispersion is

$$
\epsilon_{M,m}(r)=\sqrt{a^{-2}\sin^2(\pi r/K)+m^2\cos^2(\pi r/K)}.
$$

Diagonalize the free mass term first. The Bogoliubov rotation mixing $r$ with $K-r$ has angle bounded by

$$
|\vartheta_{M,m}(r)|\leq C\min\left(1,\frac{mL}{w_r}\right).
$$

Thus its one-particle difference from the identity is Hilbert–Schmidt uniformly in $M$ at fixed $mL$. Extended by the identity beyond the finite band, it converges in Hilbert–Schmidt norm to the continuum rotation. The finitely many zero modes can be treated separately. The free excitation energies still satisfy the lower bound in (1).

A Fourier charge has a uniformly bounded one-particle matrix. Conjugating it by this rotation changes that matrix by a uniformly Hilbert–Schmidt matrix. Its normally ordered quadratic CAR operator $\Delta Q_n$ consequently obeys

$$
\|\Delta Q_n\psi\|\leq C_{N,mL}\| (\mathcal E_K+1)^{1/2}\psi\|,
\tag{14}
$$

uniformly in $M,n$. For the number-preserving part this follows from (2). For the pair part, canonical skew-block decomposition and CAR give the Hilbert–Schmidt bound by a constant times $(\mathcal N_K+1)^{1/2}$. The color-invariant vacuum has zero charge expectation, so no additional charge scalar is present.

Expanding $(Q_n+\Delta Q_n)^\dagger(Q_n+\Delta Q_n)$ and subtracting its actual massive-vacuum expectation adds terms bounded by

$$
C_{N,mL}\bigl(1+\sqrt{F_K(n)}+\sqrt n\bigr)(\mathcal E_K+1)
$$

as quadratic forms. They have the same summable $O(R^{-1/2})$ tail against $c_M(n)$. Hence (5) also holds at every fixed positive $m$, with its vacuum scalar defined in the massive free vacuum and with a constant depending on $mL$.

This procedure does not add the bare continuum mass bilinear by a common-domain KLMN argument. Such an argument would miss its logarithmic vacuum-energy divergence. The free vacuum energy is subtracted after exact Bogoliubov diagonalization.

## Spectral consequence for the auxiliary model

Embed the finite Fock spaces in one common space by sending $r\leq K/2$ to right-moving mode $r$ and $r>K/2$ to left-moving mode $K-r$, while keeping the finite zero-mode factor. Let $\mathcal E$ be the corresponding infinite comparison energy. It has compact resolvent and finite heat trace at every positive inverse temperature.

At $m=0$, every fixed $Q_n$ agrees exactly on a finite-particle, finite-momentum vector once $K$ is sufficiently large. The number-preserving terms crossing the artificial middle-band cut annihilate its high-mode vacuum. At $m>0$, the same assertion becomes convergence on this core, using Hilbert–Schmidt convergence of the Bogoliubov rotations and their charge-kernel differences. Also $c_M(n)\to1/(\pi^2n^2)$ for each fixed $n$.

Define the vacuum-subtracted auxiliary Hamiltonian

$$
\mathsf H_M=F_{M,m}+V_{C,M}-\langle\Omega_{M,m},V_{C,M}\Omega_{M,m}\rangle.
$$

The free vacuum scalar has already been removed in $F_{M,m}$. Split the Coulomb sum at a fixed large $R$. Its low part is a positive quadratic form minus a uniformly finite scalar. Its tail is bounded by (5). Choosing $R$ sufficiently large, depending on $N,gL,mL$, gives

$$
\mathsf H_M\geq c\mathcal E_K-C
\tag{15}
$$

with $c>0$ and $C<\infty$ independent of $M$. The corresponding continuum low-mode forms plus the norm-convergent form tail define a closed semibounded form with compact resolvent.

For completeness, the spectral convergence argument is as follows. Finite-mode trial subspaces give the upper bound on each fixed eigenvalue by core convergence and the uniform tail estimate. Conversely, any sequence of normalized low-energy eigenvectors has bounded $\mathcal E$ expectation by (15), and therefore a strongly convergent subsequence. For a fixed $R$, testing the charge operators against finite-mode vectors identifies their weak limits; lower semicontinuity of their squared norms gives the lower bound for the positive low-mode form. The uniform tail error is at most $C_R\langle\mathcal E+1\rangle$ with $C_R\to0$. Sending $R\to\infty$ gives the lower bound for the limiting form. The min–max principle then gives convergence of every fixed low eigenvalue, including the ground energy. The argument also applies after projection to total-color singlets, since the embeddings, comparison energy, and charge interaction commute with global color.

Equation (15) gives the cutoff-uniform heat-trace domination

$$
\operatorname{Tr}e^{-\beta\mathsf H_M}\leq e^{\beta C}\operatorname{Tr}e^{-\beta c\mathcal E}<\infty.
$$

The chosen free vacuum is a color-singlet trial state of expectation zero, so the auxiliary ground energy is at most zero. This also bounds its excitation partition function uniformly in $M$. Fixed-eigenvalue convergence and this summable eigenvalue domination imply convergence of the whole auxiliary heat trace for every $\beta>0$ by dominated convergence.

## Local fixed-holonomy extension

The hard-mode estimate is stable under a constant diagonal holonomy in a compact Cartan chart. Write the root shifts as $h_\alpha$, with $|h_\alpha|\leq c_0$ for a fixed finite $c_0$. The covariant Coulomb denominator then has the form

$$
c_M(n+h_\alpha)=\frac1{M^2\sin^2(\pi(n+h_\alpha)/M)}.
$$

Retain the finitely many modes $|n|\leq 2c_0+2$ without normal ordering as positive Coulomb forms. This includes every mode whose denominator can become small at a Weyl wall. No uniform inverse bound is imposed on this soft part.

For the remaining modes the kernel obeys, uniformly in $M$ and the compact chart,

$$
c_M(n+h_\alpha)\leq\frac C{n^2},\qquad
|c_M(n+h_\alpha)-c_M(n)|\leq\frac C{n^3}.
\tag{16}
$$

The second estimate follows by differentiating the sine kernel and using its distance from zero; the region near $|n|=M/2$ is less singular and satisfies the same bound.

In a constant-link gauge the Fourier charge matrices themselves are still bounded partial shifts. It is the free positive-energy polarization that changes. Relative to the massless trivial-holonomy polarization, a bounded holonomy shift changes only finitely many Fermi-boundary modes. Positive fixed mass adds the uniformly Hilbert–Schmidt rotation already used above. Thus the total change of polarization is uniformly Hilbert–Schmidt on a compact chart. Equation (14) applies with a constant uniform on that chart. In particular, the charge-vacuum scalar changes by at most

$$
|v_{K,h,m}(n)-v_{K,0,0}(n)|\leq C_{N,mL,c_0}(1+\sqrt{|n|}).
\tag{17}
$$

The estimate follows by evaluating the quadratic charge difference on the reference vacuum and applying Cauchy–Schwarz to its cross term with $Q_n\Omega$, whose norm is $O(\sqrt{|n|})$.

Equations (16)–(17) show that the hard-mode subtraction can use **one holonomy-independent scalar**: the kernel-shift error times $v_{K,0,0}(n)=O(|n|)$ has an $O(R^{-1})$ tail, and the vacuum-change error has an $O(R^{-1/2})$ tail. The same uniform hard-form estimate follows. The finite soft modes remain positive, with only a finite constant from the chosen common reference subtraction. Their singular denominators have not been converted into an uncontrolled negative potential.

There is also a direct bound for the free vacuum subtraction. For $ma\leq1$, the periodic dispersion $\epsilon_{M,m}(r+h)$ has

$$
\sup_r|\partial_r\epsilon_{M,m}(r+h)|\leq\frac{2\pi}L,
\qquad \operatorname{Var}_{[0,K]}(\partial_r\epsilon_{M,m})\leq\frac C L.
$$

The latter follows from the fixed finite number of extrema of this derivative. Periodic quadrature error, applied to the derivative whose integral over one period is zero, gives

$$
\left|\sum_{r=0}^{K-1}\partial_r\epsilon_{M,m}(r+h)\right|\leq\frac C L.
$$

Integrating over bounded $h$ proves a cutoff-uniform bound on the holonomy-dependent free vacuum-energy difference. Consequently, a common trivial-holonomy free subtraction suffices locally as well. This is a bound, not by itself a proof of the global vacuum-bundle identification.

These estimates concern local charts and hard Fourier modes. They do not determine the transition functions of the physical Fock bundle, the center action on its sections, the electric-rotor connection, or the correct domain at holonomy degeneracies. Those are the remaining global ingredients.

## Remaining step for the input Hamiltonian

Resolution update: the subsequent [same-Hilbert fine/coarse comparison](sector-form-limit.md) uses these estimates, exact blocking, and a small rotor correction to prove the needed sector-energy comparison without constructing a separate global continuum operator. Together with Wilson positivity this [refutes the literal proposition](../output/counterexample.md). The stronger individual-convergence task described below is not required for that negative result.

The result handles finite staggered CAR directly, including the lattice band boundary and positive fixed mass. It therefore fills a specific gap left by a calculation using only continuum affine currents. The full circle theory still has a dynamical holonomy, an electric rotor and a residual Gauss constraint; its N-ality sectors are not encoded by fixing the holonomy to the identity. Extending the estimates to the holonomy bundle and proving that the exact gauge-reduced lattice operator converges to that global form remain necessary. No claim about the required infinite-volume or small-mass limits follows from this auxiliary spectral theorem alone.
