# Regulator and limit analysis

Status: partial analytic progress, 2026-10-29. No counterexample or proof of the continuum conjecture is obtained. This note uses the exact Hamiltonian and limit order in [the input](../input/66-adjoint-qcd2-sine-law.md). No finite-lattice spectral numerics were performed.

## Exact finite-volume reduction

Write $d=N^2-1$ and

$$
B_j=-\frac{i}{2}\chi_j^A U_j^{AB}\chi_{j+1}^B,
\qquad V=\partial_mH=\sum_j(-1)^jB_j.
$$

At fixed link coordinates, put $\eta^A=U_j^{AB}\chi_{j+1}^B$. The $d$ Hermitian operators $i\chi_j^A\eta^A$ commute with one another and each squares to $1/4$. Consequently

$$
\|B_j\|\leq \frac d4,
\qquad \|V\|\leq\frac{Md}{4}.
$$

These bounds survive restriction to the physical sector. The electric operator is an elliptic Laplacian on the compact manifold $\mathrm{SU}(N)^M$, tensored with a finite-dimensional Clifford module. Its resolvent is compact. Adding the bounded hopping term and restricting to a reducing gauge-invariant center sector preserves compact resolvent. Thus the lowest energy in a nonempty sector is an isolated finite-multiplicity eigenvalue, rather than merely an infimum.

Every center sector is nonempty for even $M$. The on-site gauge representation is $R$ with Dynkin labels $[1,\ldots,1]$, which is self-conjugate. Choose an irrep $r$ of N-ality $p$ and any constituent $s\subset r\otimes R$. Reciprocity gives $r\subset s\otimes R$. The alternating link assignment $(r,s,r,s,\ldots)$ therefore supplies an allowed closed gauge-invariant spin network. The representation input and the intertwiner construction are those of [Dempsey et al., §2.2](https://arxiv.org/html/2409.19164v2#S2.SS2).

For each fixed regulator, $E_p(m)$ is concave and globally Lipschitz in $m$:

$$
|E_p(m)-E_p(m')|\leq\frac{Md}{4}|m-m'|.
$$

If $P_p$ is the projector onto the ground eigenspace at $m=0$, ordinary bounded perturbation theory gives the one-sided derivatives

$$
\partial_{m+}E_p(0)=\lambda_{\min}(P_pVP_p),
\qquad
\partial_{m-}E_p(0)=\lambda_{\max}(P_pVP_p).
$$

This supplies an exact finite-cutoff formulation of vacuum selection. It does not justify taking this derivative before the continuum and thermodynamic limits. In particular, the displayed Lipschitz constant divided by $L$ diverges as $a^{-1}$ and cannot supply the required uniform estimate. Also, a difference of two concave energies need not be concave.

## Exact symmetry and scaling

Define

$$
s_N=\frac{N(N-1)}2\pmod N
=\begin{cases}0,&N\text{ odd},\\N/2,&N\text{ even}.\end{cases}
$$

One-site translation sends $H(m)$ to $H(-m)$ and changes the N-ality measured at link zero by $s_N$. Charge conjugation preserves $m$ and reverses N-ality. The exact identities are therefore

$$
E_p(m)=E_{p+s_N}(-m),
\qquad E_p(m)=E_{N-p}(m).
$$

The transformation and center conventions follow [Dempsey et al., §2.3, (2.26), (2.35)–(2.36)](https://arxiv.org/html/2409.19164v2#S2.SS3). For odd $N$, each sector energy is even in $m$, but an even concave function may have a cusp at zero; the identity does not imply a vanishing positive-mass slope. For even $N$, the relation exchanges sectors, so it cannot establish positivity relative to the fixed $p=0$ reference at $m>0$.

There is also an exact dimensional reduction, with no appeal to continuum universality:

$$
H_{N,M,L}(m,g)=g\,H_{N,M,gL}(m/g,1),
$$

where both sides act on the same underlying Hilbert space. Hence, if the stated limits exist at $g=1$,

$$
T_{N,p}(m,g)=g^2T_{N,p}(m/g,1).
$$

The quantifier over all positive $g$ introduces no independent analytic obstacle: the substantive problem is at $g=1$, all positive circumference, and $m$ near zero.

## Even-site subsequence

A candidate elementary obstruction was a possible change of spatial spin structure between $M=0\pmod4$ and $M=2\pmod4$. The unprojected fermion variables do not have this problem. Pair the two sites of a cell by

$$
c_n^A=\frac{\chi_{2n}^A+i\chi_{2n+1}^A}{\sqrt2},
\qquad n=0,\ldots,M/2-1.
$$

The original periodicity gives $c_{n+M/2}=c_n$ for every even $M$, with no additional phase. For trivial fixed links, the two alternating hopping coefficients are $t_\pm=a^{-1}\pm m$. The positive one-particle dispersion is

$$
\epsilon_a(k)=\frac12\left|t_+-t_-e^{ik}\right|
=\sqrt{a^{-2}\sin^2(k/2)+m^2\cos^2(k/2)},
\qquad k=\frac{4\pi n}{M}.
$$

Putting $k=2aq$ gives $q=2\pi n/L$ and

$$
\epsilon_a(q)\longrightarrow\sqrt{q^2+m^2}
$$

for every fixed physical momentum. This also checks that the mass appearing in the regulator has the expected free continuum normalization. It is a diagnostic of the chosen staggering, not a proof for the interacting gauge-projected spectrum. Jordan–Wigner boundary signs or a chosen fermion-parity block must not be substituted for the full periodic Majorana Hilbert space in the question.

## Ultraviolet matching route

The potential four-fermion obstruction can be phrased more sharply by solving Gauss law at nonzero lattice momentum. In a trivial-holonomy axial-gauge chart, use the unitary Fourier convention for the site charge $Q_j$. The nonzero-mode electric energy is

$$
H_C=\frac{g^2a}{2}\sum_{q\ne0}
\frac{Q^A(q)Q^A(-q)}{4\sin^2(q/2)}.
$$

On a circle with arbitrary holonomy the inverse difference operator is covariant and the zero-mode electric degree of freedom remains; the displayed formula must not be used as a global gauge-fixed identity for every sector. It does capture the local large-momentum behavior.

The staggered low-energy expansion has the form

$$
Q_j^A=a\big[J_R^A(x)+J_L^A(x)+(-1)^j B^A(x)\big]+\text{higher derivatives},
$$

up to normalization constants that do not affect power counting. The branch-mixing bilinear $B^A$ carries lattice momentum near $\pi$. At $q=\pi+ak$,

$$
\frac1{4\sin^2(q/2)}=\frac14+O(a^2k^2).
$$

Thus this part of the electric energy scales as

$$
g^2a\sum_j a^2(B^A)^2
\sim g^2a^2\int dx\,(B^A)^2.
$$

It supplies a dimensionless local four-fermion coefficient of order $(ga)^2$, rather than order one. By contrast, modes near $q=0$ give the physical nonlocal Coulomb interaction, because the kernel there is $1/(a^2k^2)$; discarding that interaction would change the theory. This calculation refines the dimensional argument already made in [Dempsey et al., §4.5](https://arxiv.org/html/2409.19164v2#S4.SS5), and should not be advertised as a new nonperturbative theorem.

The relevant matching quantity is the *difference* $\delta\lambda$ between lattice and continuum Wilsonian coefficients at a common scale. Gauge interactions can themselves generate an effective coefficient $O(g^2/\mu^2)$ at a finite physical matching scale $\mu$ in both descriptions; that coefficient is not an unwanted additional deformation.

If ultraviolet matching establishes $\delta\lambda(a^{-1})=O((ga)^r)$ for some $r>0$, a marginally relevant perturbative beta function $d\lambda/d\log(\Lambda/\mu)=b\lambda^2+\cdots$ does not alone amplify that difference to order one before the scale $g$. For the isolated one-coupling flow,

$$
\lambda(g)=\frac{\lambda(a^{-1})}
{1-b\lambda(a^{-1})\log(1/(ga))},
$$

and the denominator tends to one for a power-small initial value. Its formal transmutation scale also vanishes:

$$
\Lambda_{4f}\sim a^{-1}\exp\!\left[-\frac1{b\lambda(a^{-1})}\right]
\longrightarrow0.
$$

This observation addresses a proposed amplification mechanism only under perturbative matching hypotheses. It neither controls the gauge-coupled strong-coupling flow at $\mu\sim g$ nor proves continuity of its vacuum-energy minima in $\delta\lambda$. The analytical restoration problem remains explicitly open in [Dempsey et al. (2026), §5](https://arxiv.org/html/2601.16262v1#S5).

A power-small coefficient is also not a small operator-norm estimate. Bare local four-fermion densities have ultraviolet-sized matrix elements; a coefficient of order $a^2$ can multiply a density of order $a^{-2}$. Identity mixing and other allowed local renormalizations must be treated before estimating the normal-ordered residual interaction. This is why the local power counting cannot by itself imply convergence of the sector ground energies.

## Remaining analytic requirement

The most promising next regulator result would be a fixed-circumference comparison theorem between the staggered Hamiltonian and a continuum Hamiltonian obtained by current algebra plus the holonomy electric mode. It must allow subtraction of a scalar ultraviolet vacuum energy common to all center sectors, retain the original mass parameter, and prove convergence of the lowest eigenvalue in each sector. A possible framework is sector-compatible convergence of quadratic forms with compactness sufficient to exclude spurious low-energy states. Resolvent convergence without control of the bottom of the spectrum is insufficient.

After that, an independent argument must establish thermodynamic energy-density limits and the one-sided small-mass response of their minima. Perturbative absence of an independent marginal deformation is only one input to this program. The finite-cutoff estimates above do not provide the required uniformity in $a$ or $L$, and the exact symmetries do not determine the nonzero condensate scale or the sine profile.
