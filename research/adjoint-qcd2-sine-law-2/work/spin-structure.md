# Spatial spin structure and the bulk sector energy

Date: 2026-10-29. Status: an extension of the established physical sewing channel to both spatial spin structures. At every fixed positive mass it gives two-sided comparisons with a fixed circumference shift, hence equality of periodic and antiperiodic bulk sector densities. The same revised center label is preserved at every rank. The inherited sewing and continuum estimates remain subject to later independent review.

## Result

Let $\eta=+1$ denote periodic spatial Majoranas and $\eta=-1$ antiperiodic spatial Majoranas. Include both fermion-parity sectors in either case. Define the antiperiodic finite regulator by multiplying the hopping across one odd link by $-1$; leave its Hilbert space, Gauss law, electric operator, mass sign and sector label unchanged. In particular,

$$
p(r_0)=s_N+k
\tag{1}
$$

defines the same revised sector for both spin structures.

Use one common local scalar convention and write $E_{\eta,k}^{\mathrm{loc}}(L;m,g)$ for the corresponding continuum ground energies. For every fixed $N\ge2$ and $m,g>0$, there are $s>0$, $C<\infty$ and $L_0$ such that, for $L\ge L_0$,

$$
\boxed{\begin{aligned}
E_{-,k}^{\mathrm{loc}}(L+s;m,g)
&\le E_{+,k}^{\mathrm{loc}}(L;m,g)+C,\\
E_{+,k}^{\mathrm{loc}}(L+s;m,g)
&\le E_{-,k}^{\mathrm{loc}}(L;m,g)+C.
\end{aligned}}
\tag{2}
$$

The constants may be chosen common to the finite set of $k$ values. They need not stay bounded as $m\downarrow0$.

The periodic bulk densities have already been constructed in [continuum-thermodynamic.md](continuum-thermodynamic.md). Equation (2) proves existence of the antiperiodic bulk densities and

$$
\boxed{\displaystyle
e_{-,k}(m,g)=e_{+,k}(m,g)
\quad\text{for every fixed }m,g>0\text{ and every }k.}
\tag{3}
$$

Consequently the reference-relative tensions and their small-positive-mass coefficients are identical in the two spin structures:

$$
T_{-,k}(m,g)=T_{+,k}(m,g),
\qquad
\lim_{m/g\downarrow0}\frac{T_{-,k}(m,g)}{gm}
=\lim_{m/g\downarrow0}\frac{T_{+,k}(m,g)}{gm}.
\tag{4}
$$

The limits in the second equality are the finite nonnegative limits supplied by [bulk-mass-bound.md](bulk-mass-bound.md) and [bulk-response.md](bulk-response.md). Equality for each positive mass is enough; no uniform small-mass estimate on the seam constant in (2) is needed.

## Fixed-circle antiperiodic construction

The changes needed before sewing are explicit. In the exact paired-site fermion block, insert the spin sign in the retained odd-link covariant shift. The free momentum grid is then

$$
q_{n,\lambda}=\frac{2\pi(n+\alpha)+\lambda(h)}L,
\qquad
\alpha=0\text{ or }\tfrac12.
\tag{5}
$$

Density currents remain periodic, since they contain two fermion fields. Their covariant momentum transfers and Weyl-wall denominators are unchanged. The finite-CAR bounds, centered-band embeddings, positive-mass free connection estimates, and scalar convergence apply to (5) with a bounded half-integer shift. The free winding expansion acquires a factor $\eta^\ell$ in winding number $\ell$; its ultraviolet scalar is the same local density. Thus the fixed-circle continuum construction and the extensive fixed-positive-mass estimates hold for either $\eta$.

This extension does not identify the massless antiperiodic current modules with the Ramond modules. No such identification is needed in the proof of (3).

The center reference is unchanged. At the exact positive dimer point $m=a^{-1}$, the odd-link hopping vanishes, including the link carrying the spin sign. Its paired vacuum therefore has exactly the same bare link-zero N-ality $s_N$ in both spin structures. More directly, the finite antiperiodic modification changes only a fermion hopping coefficient, not any gauge transformation or link-center action. There is no additional even-rank shift in (1).

## Spin-aware CAR completion

Use the circle cover and smooth collar profiles of [car-sewing.md](car-sewing.md). The sources have lengths $L_1,L_2$, the target has

$$
T=L_1+L_2-2\ell,
$$

and the complementary CAR circle has length $2\ell$. Fix source spin holonomies $\eta_1,\eta_2$ and choose the target holonomy $\eta_t$ arbitrarily.

It is convenient to work in local real frames of the spin line bundles. On the first overlap collar write $c=\cos\theta$, $s=\sin\theta$, with $\theta$ increasing from $0$ to $\pi/2$. Use the two rows

$$
\Psi_t=c\Psi_1+s\Psi_2,
\qquad
\Psi_e=-s\Psi_1+c\Psi_2.
\tag{6}
$$

On the second overlap, with the exchanged profile orientation as in the original construction, use

$$
\Psi_t=\eta_t s\Psi_1+c\Psi_2,
\qquad
\Psi_e=-\eta_1 c\Psi_1+\eta_1\eta_t s\Psi_2.
\tag{7}
$$

The rows are orthonormal at every point. The first collar matrix has determinant $+1$ and the second has constant determinant $\eta_1$. These are smooth orthogonal maps on their local bundle frames; no sign is interpolated through a discontinuous scalar step.

The target transition is $\eta_t$ by construction. To check the complement, its first-collar right endpoint is $-\Psi_1(L_1)=-\eta_1\Psi_1(0)$, exactly its second-collar left endpoint in (7). At the other end, the second-collar complement is $\eta_1\eta_t\Psi_2(L_2)=\eta_1\eta_t\eta_2\Psi_2(0)$. Thus the short environment has spin holonomy

$$
\boxed{\eta_e=\eta_1\eta_2\eta_t.}
\tag{8}
$$

Equivalently, the signs satisfy $\eta_t\eta_e=\eta_1\eta_2$. The target spin is free because the complementary circle retains the compensating sign. For all periodic inputs and target, (8) reduces to the previously checked periodic complement.

The target-to-source map is still an exact real one-particle isometry: its squared coefficient norm is one. The completion (6)–(7) is orthogonal and therefore gives the same unital CAR channel and normalization as before. At finite staggered cutoff, choose cuts on odd links and collars containing whole cells. Apply each row identically to the two cell components and all adjoint colors. A Pin implementation exists on the full Clifford module. Orientation reversal may exchange fermion parities, which is allowed because both parity sectors are present. No parity projection is made.

## Energy and gauge constraint

Only constant signs were added to the original collar matrices. The adjacent-matrix product within either collar has the same cosine diagonal term as before. On a product source state invariant under each source parity, cross-copy bilinears still have zero expectation. Therefore the exact kinetic estimate remains

$$
\left|\left\langle H_{F,t}+H_{F,e}-H_{F,1}-H_{F,2}\right\rangle\right|
\le C_N(1+|m|a)\sum_{\mathrm{collars}}\int|\theta'|^2.
\tag{9}
$$

The formula compares the Hamiltonians with their actual spin transitions. In particular, it does not estimate the norm of changing one sharp hopping term.

The Haar bridge, target link variables, short color transports, and their electric derivatives in [two-anchor-sewing.md](two-anchor-sewing.md) are unchanged. Scalar spin signs commute with every adjoint transport. Target currents have the same diagonal coefficients and at most sign changes in the mixed vector currents. Their norm, covariance, mean-electric and source-Casimir bounds are unchanged.

The genuine source generators are still the combined environment color generators. The complementary spin changes its Hamiltonian and covariance, not its gauge representation. A complete coarse cell has trivial center character, so both endpoint sources remain center neutral. The bosonic center pullback is the original one: both target arcs have character $k$ and the bridge variable has character zero. Consequently the target retains the **same** revised label $k$ for every choice of spin signs. There is no rank-dependent correction hidden in the Pin lift. Gauge equivariance of that lift can introduce no nontrivial continuous character of SU(N), and the explicit link-center transformation is unchanged.

The short environment in (8) is kept until the ultraviolet scalar cancellation has been performed. Its auxiliary current Hamiltonian has a finite lower bound for either spin structure at the fixed length $2\ell$. The finite-CAR high-tail proof applies to both shifted grids in (5). All local vacuum singularities, and hence the common scalar density, are the same. Spin-dependent image terms are smooth on the comparison collars and have bounded massive-image sums at fixed $m>0$. Therefore the shared-subtraction argument of [charged-sewing.md](charged-sewing.md) continues to hold.

Finally apply the existing even physical-local source-absorption channel in the two collars. Its charge intertwiners and center-neutral source representations are unchanged. Its locality, occupied-state free-energy bound, electric bound and domain argument depend on the local covariance singularity and bounds on regular images; either spin structure satisfies them. The channel removes the two genuine sources and leaves a physical target state of spin $\eta_t$ and sector $k$.

These steps prove the spin-general joining inequality

$$
\boxed{\displaystyle
E_{\eta_t,k}^{\mathrm{loc}}(L_1+L_2-2\ell)
\le E_{\eta_1,k}^{\mathrm{loc}}(L_1)
+E_{\eta_2,k}^{\mathrm{loc}}(L_2)+C_{N,m,g,\ell},}
\tag{10}
$$

for sufficiently large input lengths and all eight choices of the three displayed signs. The short environment carries the remaining sign (8). The finite number of spin choices permits taking one common constant. Source ground densities may be averaged over spin-bundle translations and fermion parity without changing their energy or center sector, so the required source hypotheses are available.

## Fixed-length comparison and limit

Choose one fixed source circumference $b$ large enough for (10), and let $s=b-2\ell>0$. Use two periodic sources and choose an antiperiodic target. The source of length $b$ contributes only a finite constant, giving the first line of (2). Use two antiperiodic sources and choose a periodic target to obtain the second line. A common $C$ absorbs the two fixed-circle source energies and the sewing costs.

Now divide the first inequality by $L+s$ and send $L\to\infty$. The existing periodic density gives

$$
\limsup_{R\to\infty}\frac{E_{-,k}^{\mathrm{loc}}(R)}R
\le e_{+,k}.
$$

The second inequality instead gives

$$
\liminf_{L\to\infty}\frac{E_{-,k}^{\mathrm{loc}}(L)}L
\ge e_{+,k}.
$$

Thus the antiperiodic density exists and equals the periodic one. A separate antiperiodic Fekete theorem is unnecessary. The common local scalar cancels on subtracting sector zero, proving (4).

The argument gives comparisons with a fixed circumference shift, not an asserted same-length $O(1)$ estimate. This is sufficient for the bulk equality. It also proves no equality of finite-circle spectra, multiplicities, thermal traces or fixed-circle mass derivatives. Ramond and antiperiodic affine branching can therefore differ while their bulk sector energy functions agree.

## Implication for infrared matching

Any valid identification of the infinite-line sector mass response may use either spatial spin structure, provided it preserves the revised center label and includes both parity sectors. Switching spin structure cannot change the bulk sine-law question or its already constructed finite nonnegative coefficients.

This does not establish the proposed infrared operator map or turn finite-circle antiperiodic vacuum data into the bulk mass response. The equality is obtained by a physical channel and energy comparison, not by assuming a spin TQFT or treating its sectors as interchangeable by definition.
