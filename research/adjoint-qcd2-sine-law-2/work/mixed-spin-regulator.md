# An odd-site SU(3) regulator for mixed chiral spin

Date: 2026-10-29. Status: a fixed-circle massless auxiliary construction with opposite spatial spin structures for the two chiralities. It is obtained from the same local SU(3) Majorana gauge Hamiltonian at zero mass on odd site counts, with its full gauge-link spaces and Gauss law. The finite-CAR tail and radial closure arguments extend directly as detailed below. Its global center action is inherited from the finite on-site lift. This auxiliary sequence is not substituted for the even-site sequence in the question. There is no globally defined constant off-diagonal mass term on the mixed-spin circle.

## Finite auxiliary Hamiltonian

Fix $N=3$, $d=8$, $L,g>0$, and $M=2K+1\geq3$. Put $a=L/M$. Use the Hamiltonian and Gauss operators of the input with physical mass exactly zero. On the wrap bond choose a scalar sign $\eta=+1$ or $-1$; all other hopping signs are positive. The unconstrained Clifford space has dimension

$$
2^{8M/2}=2^{4M},
$$

so odd $M$ causes no Clifford-module obstruction. Include both total parity sectors, and retain all of $L^2(\mathrm{SU}(3))$ on every link.

The on-site complex Clifford module is the sum of the two Spin(8) spinors. Under the adjoint SU(3) embedding,

$$
\mathbf8_{\mathrm s}\oplus\mathbf8_{\mathrm c}
\downarrow\mathrm{SU}(3)
=\mathbf8\oplus\mathbf8.
\tag{1}
$$

For example, the spin character of either half-spinor is $e^\rho\prod_{\alpha>0}(1+e^{-\alpha})=\chi_\rho$, the SU(3) adjoint character. The affine version is the Spin(8)$_1$/SU(3)$_3$ branching recorded in [Komargodski–Ohmori–Roumpedakis–Seifnashri, Appendix F.2](https://arxiv.org/html/2008.07567v2#A6.SS2).

Every on-site center character is therefore trivial. Gauss law makes the N-alities of neighboring links equal, without an alternating shift. The auxiliary sector is exactly

$$
p(r_j)=k\pmod3\quad\text{on every link}.
\tag{2}
$$

This is the same revised label as in the even-site problem because $s_3=0$. All three sectors are nonempty: one may use representations $r$ with $r\otimes\mathbf8\supset r$ and the appropriate N-ality in a closed spin network. The two copies in (1) supply no extra center charge.

The compact electric Laplacian plus bounded hopping defines the finite self-adjoint operator as usual. The scalar wrap sign commutes with the gauge action and changes neither Gauss law nor (2).

## The two low-energy grids

Write $\eta=e^{2\pi i\alpha}$, with $\alpha=0$ or $1/2$. In constant Cartan gauge, an adjoint weight $\lambda$ has signed free dispersion

$$
\varepsilon_{M,n,\lambda}(h)
=\frac1a\sin\frac{2\pi(n+\alpha)+\lambda(h)}M.
\tag{3}
$$

The first Fermi point gives the continuum grid

$$
p_{0,n}=\frac{2\pi(n+\alpha)+\lambda(h)}L.
$$

Writing $n=K+r$ near the second point gives

$$
\frac{2\pi(K+r+\alpha)+\lambda(h)}M
=\pi+\frac{2\pi(r+\alpha-1/2)+\lambda(h)}M.
$$

Its velocity has the opposite sign and its grid is

$$
p_{\pi,r}=\frac{2\pi(r+\alpha-1/2)+\lambda(h)}L.
\tag{4}
$$

Thus $\eta=+1$ gives $(R,NS)$ and $\eta=-1$ gives $(NS,R)$, up to the naming of the two chiralities. Both chiral currents are integer moded: the bilinear of two fields with either one of these spin structures is periodic. In particular, the gauge charge modes still have denominators $2\pi n+\beta(h)$ for gauge roots $\beta$.

At trivial holonomy there is one real zero mode per color, at the first Fermi point for $\eta=+1$ and at the second for $\eta=-1$. Keep their entire $\mathrm{Cl}_8$ module. For periodic wrap the $K$ positive nonzero lattice momenta for each color supply $8K$ complex annihilators, and

$$
2^{8K}\dim\mathrm{Cl}_8\text{-module}
=2^{8K}16=2^{4M},
$$

which is the required finite dimension. No species or parity factor is lost in the two-grid embedding.

## No global mass polarization is needed

Use the separate massless chiral step polarizations on the two grids. All modes that can change sign under a holonomy in the compact alcove are kept in one fixed finite-dimensional CAR block. The nonzero high modes have fixed signs, and the low Hamiltonian is retained as a finite matrix.

The zero-mode block (1) has no SU(3) singlet vector. Projecting it onto an imagined singlet vacuum would incorrectly eliminate part of the mixed-spin Hilbert space. For contraction estimates one may use its normalized trace; its nonscalar operators remain explicit bounded terms. Physical trial sections can use its Cartan-weight-zero vectors and be supported in a regular alcove patch. The residual Gauss condition there is Cartan neutrality, with the full stabilizer condition inherited at the walls.

There are additional fermion zero crossings when a half-integer grid meets a root holonomy. They cause no new Gauss denominator: they are zeros of a finite low CAR matrix, not new poles of the inverse gauge difference. Keeping the block unpolarized avoids a spurious vacuum-line discontinuity there.

In particular, one must not use a constant $\sigma_1$ reference coupling the two chiralities globally. Their spin bundles differ, so such a term is not a single-valued operator on this circle. Local patch references used for a later sewing estimate are separate constructions.

## Odd-site current tail

At trivial holonomy and periodic wrap take annihilator indices $r=1,\ldots,K$ and define

$$
w_r=\min(r,K+1/2-r),\qquad
\mathcal E_K=\sum_{r,A}w_r b_{r,A}^\dagger b_{r,A}.
$$

The elementary sine bounds give

$$
\frac4L\mathcal E_K\leq F_{M,0}\leq\frac{2\pi}L\mathcal E_K,
\qquad
\mathcal N_K^2\leq C_3(\mathcal E_K+1).
\tag{5}
$$

Each weight has bounded multiplicity, and its smallest value is $1/2$. The zero Clifford block changes only the fixed constant.

The charge decomposition used in the old [finite-CAR tail proof](../../adjoint-qcd2-sine-law/work/lattice-current.md) has the same four parts. For $1\leq n\leq K$, its pair annihilation support is $r+s=n$, while its pair creation support is

$$
r+s=2K+1-n.
$$

The reflection $r\mapsto K+1-r$ converts the latter into a support with sum $n+1$. Its reflected weights and the original $w_r$ differ by at most a factor two. Thus the same harmonic-sum estimate gives

$$
F_K(n)\leq C\left(1+\log\frac{K+1}{K-n+1}\right)
$$

for both pair pieces. Their pairing matrices have bounded one-particle norm and rank $O_3(n+1)$. Subtract the creation vacuum scalar by the exact CAR commutator before estimating. The bounded zero-mode terms do not require a singlet vacuum. With

$$
c_M(n)=\frac1{M^2\sin^2(\pi n/M)},
$$

the same two summable tails then give

$$
\left|\sum_{R<n\leq K}c_M(n)
\langle Q_{-n}\cdot Q_n-v_M(n)\rangle\right|
\leq\frac{C_3}{\sqrt R}\langle\mathcal E_K+1\rangle.
\tag{6}
$$

The antipodal half of the Fourier sum is identical. For antiperiodic wrap, relabel the half-integer fermion indices; the same estimates apply. A bounded holonomy shift changes only a fixed low block and bounded constants. The branch-mixing range near lattice momentum $\pi$ is included in (6), rather than replaced by an affine-current formula. Its state-dependent remainder therefore vanishes in the required tail norm.

## Free scalar check

For one weight channel put $\delta=\lambda(h)$. The Majorana vacuum normalization is

$$
E_{M,\lambda}^{\mathrm{free}}
=-\frac1{4a}\sum_{n=0}^{M-1}
\left|\sin\frac{2\pi(n+\alpha)+\delta}M\right|.
$$

Expanding $|\sin x|$ into its absolutely convergent cosine series and using odd $M$ gives the exact expression

$$
E_{M,\lambda}^{\mathrm{free}}
=-\frac{M^2}{2\pi L}
+\frac{M^2}{\pi L}\sum_{j\geq1}
\frac{\cos[2j(2\pi\alpha+\delta)]}{4M^2j^2-1}.
\tag{7}
$$

Its holonomy-dependent finite part converges uniformly to

$$
\frac1{4\pi L}\sum_{j\geq1}\frac{\cos(2j\delta)}{j^2}
=\frac\pi{2L}\left[
B_2\!\left(\left\{\frac\delta{2\pi}\right\}\right)
+B_2\!\left(\left\{\frac\delta{2\pi}+\frac12\right\}\right)
\right].
\tag{8}
$$

Both values of $\alpha$ give the same expression, as expected for interchanging the two chiralities. Summing over the eight adjoint weights gives the full free scalar. At trivial holonomy the finite value is $8\pi/(24L)$, the sum of one Ramond and one NS chiral Casimir contribution per real color. In a fixed reference polarization the low finite matrix is retained explicitly; (7)–(8) determine the corresponding common high scalar and band correction without imposing an instantaneous low-mode vacuum.

## Inherited center lift

The exact constant-Cartan reduction in the old [holonomy-gluing calculation](../../adjoint-qcd2-sine-law/work/holonomy-gluing.md) does not require even $M$. Its spreading unitary and sawtooth cancellation give the radial form with the same Haar Jacobian and the positive covariant Coulomb coefficients

$$
\frac{g^2L}{2M^2}
\frac1{4\sin^2[(2\pi n+\beta(h))/(2M)]}.
\tag{9}
$$

For a coweight $\xi$ with $e^{2\pi i\xi}=\omega I_3$, the tree-gauge sector condition and spreading map give the exact finite transition

$$
F_c(h+2\pi\xi)
=\omega^kK_{M,\xi}F_c(h),
\qquad
K_{M,\xi}=\exp\left[-2\pi i\sum_j b_j\xi\cdot Q_j\right].
\tag{10}
$$

All on-site lifts in (10) are the actual representations (1). There is no positive-mass dimer calibration on the odd circle and none is used.

There is a direct massless phase calibration. The adjoint map $\mathrm{PSU}(3)\to\mathrm{SO}(8)$ lifts to Spin(8), since its induced homomorphism $\mathbb Z_3=\pi_1(\mathrm{PSU}(3))\to\pi_1(\mathrm{SO}(8))=\mathbb Z_2$ is zero. Equivalently, the SU(3) center acts trivially on both half-spinors in (1). A center-winding adjoint loop is consequently a closed Spin(8) loop.

The two chiral free-fermion current representations have opposite equal-time level-one Spin(8) cocycles. Their vector sum therefore has no loop-algebra central term. Its integrated loop action is fixed by the finite lattice lift. Concretely, for a smooth $\mathfrak{so}(8)$ multiplier $f(x)$, the sampled finite quadratic generator converges on finite-mode vectors to the sum of the two chiral generators. The off-diagonal polarization block has the standard bound $C\sum_n(1+|n|)|\widehat f(n)|^2$, uniformly on the integer and half-integer grids. Number-preserving parts converge on the finite-particle core. The trace of the high-mode color generator vanishes; the entire finite zero-mode action is retained.

Exponentiating along a smooth path of Spin(8) loops gives strong convergence of the corresponding implementers. Path independence follows from the exact finite on-site group representation and cancellation of the two chiral cocycles. There is no undetermined scalar character to attach at the endpoint. The global Spin(8) element $-1$ provides a useful finite check: it acts as $(-1)^M=-1$ on the odd-site Clifford module and as $-1$ on $R\otimes NS$, while it would act as $+1$ on either equal-spin product.

Thus the center-winding loop in (10), together with the required Weyl return, has a strong continuum lift preserving the two separate spin grids. Its cube is the inherited coroot transition, exactly as at finite $M$. The finite center projectors converge strongly, and the label remains the explicit $k$ in (10), with no added shift. This statement fixes the gauge-center lift; a triality map's commutation phase with that lift is a separate calculation.

## Closed mixed-spin form

The limiting fiber is the full mixed chiral Fock space with its residual Cartan-neutral subspace. Use the usual weighted radial Hilbert space over the Weyl alcove. Retain every covariant zero-mode charge as a positive soft form, use (6) for the vacuum-subtracted hard tail, and retain the finite low free matrix. Equations (5) and (9) give the same fixed-$L$ coercivity as in continuum-limit.md.

On compact regular-interior patches, all retained finite modes converge on smooth finite-particle sections. The [wall-capacity lemma](wall-capacity.md) identifies the inherited global closure with this interior closure; no new boundary condition is imposed at either a gauge wall or a fermionic zero crossing. The tail estimate gives closedness and a lower bound, and the radial-plus-fiber coercivity gives compact resolvent. The strong center projectors from (10) permit the same projected recovery and min–max argument in each $k$.

Consequently the odd-site sequence, after a common sector-independent scalar subtraction, supplies a well-defined fixed-circle massless $(R,NS)$ or $(NS,R)$ Hamiltonian with the inherited Gauss and center domain. This is the same dependency level as the unit's other continuum constructions and remains subject to their later independent review.

For subsequent physical sewing, the useful conclusion is that these mixed-spin states are legitimate auxiliary physical states at zero mass, with no hidden N-ality defect. Local gauge-covariant operations may be compared on interior patches and their sources must still be absorbed physically. A constant mass deformation or a global off-diagonal gapped reference on the mixed circle has not been introduced.
