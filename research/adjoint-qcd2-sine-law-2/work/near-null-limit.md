# A fixed-momentum near-null limit

Date: 2026-10-29. Status: a derived fixed-momentum small-spacelike-circle limit within the closed massless current Hamiltonian constructed in this unit. Its surviving operator is an explicit finite matrix with a positive current-square form and an invariant-mass lower bound uniform in the momentum integer. This is a gap ingredient for a near-null compactification. Identification of its subsequent large-resolution limit with the original spacelike infinite-volume spectrum remains open. No vacuum mass-overlap conclusion is inferred.

## Geometry and the operator to limit

Let $s$ be the proper spatial circumference and let $R>0$ be a fixed null-coordinate circumference. A boost with $e^\eta=\sqrt2R/s$ changes the identification vector to

$$
(\Delta x^+,\Delta x^-)=\left(\frac{s^2}{2R},-R\right).
$$

For energy and momentum relative to the spacelike vacuum,

$$
P_\eta^+=\frac{s}{2R}(H_s-E_0(s)+P_s),
\qquad
P_\eta^-=\frac Rs(H_s-E_0(s)-P_s).
\tag{1}
$$

These kinematic formulas are the small-spacelike-circle construction associated with [Seiberg, hep-th/9710009](https://arxiv.org/abs/hep-th/9710009). That source is not a theorem identifying this QCD Hamiltonian's null and infinite-line spectra.

In the massless constant-Cartan current frame, the physical translation generator is

$$
P_s=\frac{2\pi}{s}(L_0^R-L_0^L).
\tag{2}
$$

The gauge contribution to canonical momentum vanishes for spatially constant gauge field; the compensating constant-gauge transformation contributes $h\cdot Q_0/s$, which vanishes by the residual Cartan Gauss law. Both chiral modules are $V_\rho$, so their common primary weight cancels in (2). Thus $P_s=2\pi q/s$, with integer $q$. Fix $q\geq0$ throughout the small-circle limit and define

$$
B_{s,q}=\frac Rs\left(H_s-E_0(s)-\frac{2\pi q}s\right).
\tag{3}
$$

Every common scalar convention cancels from (3). In particular, a circumference-dependent vacuum scalar must be canceled at this step rather than interpreted as a physical null energy.

The spatial cutoff has already been removed at each fixed $s$ using mass-domain.md. The following limit is $s\downarrow0$ for that continuum family; it does not exchange the spatial cutoff and volume limits of the proposition.

## Exact fast chiral form

Use long-root-squared-length-two current normalization, so the affine level is $N$. Let $a=h/(2\pi)$ in the fundamental alcove, and let $c=(N^2-1)/2$ be the chiral central charge. The gauge-covariant free expression, including the finite quadratic holonomy term, is

$$
H_s^F=\frac{2\pi}{s}
\left[L_0^R+L_0^L+a\cdot(J_0^R-J_0^L)+N\|a\|^2-\frac c{12}\right].
$$

On $J_0^R+J_0^L=0$, equations (2) and this expression give

$$
H_s^F-P_s=\frac{4\pi}{s}F_L(a),
\qquad
F_L(a)=L_0^L-a\cdot J_0^L+\frac N2\|a\|^2-\frac c{24}.
\tag{4}
$$

This retains the holonomy term; omitting it would produce the wrong fast problem.

Inside the regular alcove, the current-factor ground of the chiral covariant free operator is the grade-zero highest-weight vector $v_\rho$. Its horizontal weight is $\rho$. The identities

$$
h_\rho=\frac{N^2-1}{16},
\qquad
\|\rho\|^2=\frac{N(N^2-1)}{12},
\qquad
a_*=\rho/N
$$

give the exact ground-band value

$$
F_L(a)v_\rho=\frac N2\|a-a_*\|^2v_\rho.
\tag{5}
$$

The center-fixed holonomy $h_*=2\pi\rho/N$ is regular. The corresponding quadratic vacuum potential agrees with [Dempsey et al., arXiv:2406.17079, equations (2.8)–(2.9)](https://arxiv.org/html/2406.17079#S2.SS1). Here (4) follows from the exact massless current form; a zero-momentum low-energy effective action is not being applied to momentum $q/s$.

The current-factor ground vector in (5) is unique. The Cartan fermion zero-mode multiplicity has already been separated as $\mathcal M$ in ramond-current-factor.md; it is not an additional current-factor band.

## Separation of the fast band

The vector $v_\rho$ is independent of $a$ within the regular alcove. Every other chiral free state costs at least the smallest positive covariant fermion frequency. In a ball about $a_*$ of radius $1/(2N\sqrt2)$, every simple-root and affine-root frequency is at least $1/(2N)$. Outside that ball, the ground-band potential in (5) is at least $1/(16N)$. Thus there is a fixed $d_N>0$ such that

$$
F_L(a)\geq \frac N2\|a-a_*\|^2P_L+d_N(1-P_L),
\qquad P_L=|v_\rho\rangle\langle v_\rho|.
\tag{6}
$$

The same free occupation formula and the color-versus-grade bound in bulk-gap.md also give

$$
F_L(a)\geq c_N(n_L+1)(1-P_L)
\tag{7}
$$

with a smaller positive constant. At large $n_L$, the linear holonomy charge is only $O_N(\sqrt{n_L+1})$ and is absorbed by the affine grade; the finitely many lower grades are handled by (6).

In the momentum-$q$ space, $n_R=q+n_L$. On the band $P_L$, the residual Cartan constraint fixes the right weight to $-\rho$. The surviving fermionic space is therefore

$$
\boxed{\quad
\mathcal V_q=V_\rho[q]_{-\rho}\otimes\mathcal M.
\quad}
\tag{8}
$$

It is finite dimensional for each fixed $q$. No assertion that an unrestricted equal-time ground had finite chiral-color support is used: the large coefficient in (4) dynamically selects this band in the new limit.

## The two fast scales

Set $\varepsilon=gs$. Up to a common scalar, the dimensionless boosted operator is

$$
\frac{B_{s,q}}{g^2R}
=\frac{4\pi}{\varepsilon^2}F_L(h/(2\pi))
+\mathcal K_{\mathrm{rad}}+\mathcal V_C
-\text{vacuum value}.
\tag{9}
$$

Here $\mathcal K_{\mathrm{rad}}$ is the fixed positive radial form and $\mathcal V_C$ is the dimensionless renormalized current Coulomb form. Their coefficients and domains no longer depend on $s$; a mode-based common scalar can be used because it cancels in (3).

Equation (7) puts the unwanted left-current bands at scale $\varepsilon^{-2}$. On $P_L$, the holonomy potential is quadratic and the radial kinetic term is fixed. Rescaling $h-h_*=\sqrt\varepsilon\,y$ gives a harmonic oscillator at scale $\varepsilon^{-1}$. Its width is $O(\sqrt\varepsilon)$ and its excited levels separate by $c_N/\varepsilon$. The source's leading small-circle oscillator is consistent with this second scale, but its perturbative expansion is not needed to replace (9).

The weighted radial-to-flat transformation from wall-capacity.md adds only a common finite scalar. Since $h_*$ is a positive distance from every wall, the harmonic ground can be cut off in a fixed regular neighborhood with exponentially small error.

## Why the fixed-$q$ form limit is controlled

The following estimates follow directly from the dimensionless current form already used in the fixed-circle construction.

* Globally on the alcove, retain the singular soft modes positive. The renormalized hard part satisfies
  $$
  \mathcal V_C\geq-\eta(n_L+n_R+1)-C_{\eta,N}
  \tag{10}
  $$
  for every fixed $\eta>0$. This is the common current-tail estimate after rescaling to unit circumference. Equations (7) and $n_R=q+n_L$ absorb this negative part for small $\varepsilon$.

* On a fixed regular neighborhood of $h_*$, $\mathcal V_CP_L$ is a bounded map from the finite right grade-$q$ fiber into the full fiber, with bound $C_{N,q}$. The only infinite tail creates one current on each chirality. Its mode-$n$ norm is $O_{N,q}(n)$, while its coefficient is $O(n^{-2})$; different output left grades are orthogonal, so its squared norm is bounded by $C_{N,q}\sum n^{-2}$. Holonomy derivatives have still faster tails. Thus $P_L\mathcal V_CP_L$ is a smooth finite matrix there, and the off-band coupling is uniformly bounded.

* A fixed holonomy IMS partition has bounded radial localization error. On its annulus, (5) costs $c/\varepsilon^2$. A state with energy in the harmonic-ground window has annulus probability $O_{N,q}(\varepsilon)$, by (9)–(10). Consequently the IMS error is $o(1)$ in that window. The exterior piece lies above it by a divergent amount; singular wall terms remain positive.

These estimates give the variational reduction in two steps. First eliminate $1-P_L$ by completing the off-diagonal square against its $c_N/\varepsilon^2$ gap; the error is $O_{N,q}(\varepsilon^2)$. On the surviving band, eliminate excited holonomy oscillator states against their $c_N/\varepsilon$ gap. The matrix potential is bounded and its expectation in the ground oscillator tends to its value at $h_*$. This error is $o_{N,q}(1)$.

The matching upper trial vectors are the cut-off oscillator ground times an arbitrary vector of (8). Lower bounds use the same partition and the two gap estimates. Min–max therefore proves convergence of all the bounded shifted eigenvalues, with multiplicities, to the finite matrix obtained by compressing $\mathcal V_C$ at $h_*$ and subtracting its $q=0$ value. All additional eigenvalues leave every bounded shifted window. Equivalently, the associated low-energy compressed resolvents converge to those of this finite matrix. No uniform-in-$q$ estimate for this convergence error is asserted.

## Explicit positive electric compression

Write the currents below in the level-$N$ normalization of bulk-gap.md. The input-normalized physical current is $J/\sqrt2$, so the inherited positive-mode coefficient is $1/[2(2\pi n+\alpha(h))^2]$ in these coordinates.

Project the left factor onto $v_\rho$. Nonzero-mode left expectations vanish, and its quadratic contractions are scalar in the right fiber. They are the same in the $q=0$ vacuum and hence cancel in the relative energy. For the root zero modes, the right band has Cartan weight $-\rho$. Pairing opposite roots and using their commutator writes the symmetric zero-mode square as a positive lowering norm plus a scalar; that scalar also agrees with the $q=0$ value.

The resulting matrix, acting on (8), is

$$
\boxed{
W_q=
\frac12\sum_{n=1}^{q}\left[
\sum_H\frac{J_{-n}^HJ_n^H}{(2\pi n)^2}
+\sum_{\alpha\in\Delta}
\frac{J_{-n}^{-\alpha}J_n^\alpha}
{(2\pi n+\alpha(h_*))^2}
\right]
+\frac12\sum_{\alpha>0}
\frac{J_0^\alpha J_0^{-\alpha}}{\alpha(h_*)^2}.
}
\tag{11}
$$

The final root term uses the convention that $v_{-\rho}$ is the grade-zero right lowest-weight vector. Reversing the chiral orientation reverses both the root convention and the holonomy signs and gives a unitarily equivalent form. The operator is the identity on $\mathcal M$ before the center projection. Every term in (11) is positive, and $W_0=0$.

With the physical normalization of the stipulated Hamiltonian, the fixed-$q$ limit is

$$
B_{s,q}\ \longrightarrow\ g^2R\,W_q
\tag{12}
$$

in the low-energy spectral sense just described. Center and Weyl actions preserve the entire construction. Thus the statement may also be restricted to the inherited revised center sector; there is no postulated null-circle sector relabeling.

## Uniform bound for the limiting matrices

Every root phase satisfies $|\alpha(h_*)|<2\pi$. Hence

$$
W_q\geq\frac1{32\pi^2}
\sum_{n>0}\frac{J_{-n}^aJ_n^a}{n^2}
=\frac1{32\pi^2}\mathcal C.
\tag{13}
$$

The omitted terms with $n>q$ annihilate the grade-$q$ fiber, and the root-zero term is positive. The all-color theorem in bulk-gap.md applies even though the remaining right fiber has fixed Cartan weight $-\rho$ rather than being a color singlet. Since its $L_0=h_\rho+q$,

$$
q\mathcal C\geq\frac1{n_*(1+h_\rho)},\qquad q\geq1.
\tag{14}
$$

The limiting positive null momentum is $P^+=2\pi q/R$. Combining (12)–(14) gives

$$
\boxed{\quad
2P^+P^-\geq
\frac{g^2}{8\pi\,n_*(1+h_\rho)}
\quad(q\geq1)
\quad}
\tag{15}
$$

for these limiting matrices. The coefficient tracks the level-$N$ versus input-current normalization explicitly. A change of light-cone coordinate convention rescales $P^\pm$ inversely and leaves their product unchanged.

This is uniform in the discrete momentum integer of the limiting family. It is not a uniform bound for the approximation error in (12).

## What this does and does not identify

The construction supplies an explicit domain-based way to remove the fast chirality and holonomy excitations at each fixed positive momentum. It does not use the critical charge-square substitution of the historical null model. Its residual primary/root-zero term is retained in (11), rather than set to zero by hand.

A further step is still needed to identify the large-$q$ limit of this near-null compactified family with the source-free, infinite-spacelike-circle spectrum. One needs a spectral convergence map for positive $P^+$, showing that no physical low-mass states escape the selected family. A uniform bound such as (15) passes through a justified limit, but cannot establish that identification itself.

The vacuum mass response is even more separate. The Cartan zero-mode mass splitting on a small spacelike circle is $O(m)$; the boost factor $R/s$ magnifies it. Its vacuum subtraction and the order of small-mass and near-null limits therefore cannot be imported from (12). The zero-momentum multiplicity survives, but neither an extensive condensate nor the sine-law coefficient has been computed here.

