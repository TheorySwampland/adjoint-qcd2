# Cartan unfolding with the Haar wall and root exchange

Date: 2026-10-29. Status: an exact charge/holonomy unfolding of the Cartan part of the massless current form, with its inherited Haar-wall domain. At SU(2), the zero-mode form and a root-current compression can be written explicitly for every circumference. The Cartan zero-mode operator has low gaps of order $L^{-1}$ at large $L$ because its periodic walls remain; the root-current exchange and its off-subspace couplings cannot be discarded. No uniform gap for the full Hamiltonian is claimed.

## Heisenberg and parafermion decomposition

Use long roots of squared length two and affine level $k=N$. The current module has the decomposition

$$
V_\rho=\bigoplus_{\mu\in\rho+Q}
\mathcal F_\mu^{\mathrm H}\otimes\mathcal P_{[\mu]},
\qquad
L_0=\frac{\|\mu\|^2}{2k}+N_{\mathrm H}+L_0^{\mathrm{PF}}.
\tag{1}
$$

Here $Q$ is the root lattice and $[\mu]$ may be taken modulo $kQ$. The label set is finite, while the Heisenberg and parafermion modules themselves remain infinite dimensional. The Heisenberg decomposition and identification of parafermion modules under $\mu\mapsto\mu+k\beta$ are established in [Dong–Ren, arXiv:1411.6085v4, §4](https://arxiv.org/html/1411.6085#S4). In this application the unitary identifications are chosen from the actual inherited coroot spectral-flow operators, rather than independently choosing their phases.

Write the left charge as $\mu$ and the right charge as $-\mu$, as required by total Cartan Gauss law. For $a=h/(2\pi)$, the covariant free zero-mode expression completes exactly:

$$
\frac{\|\mu\|^2}{k}-2a\cdot\mu+k\|a\|^2
=\frac1k\|\mu-ka\|^2.
\tag{2}
$$

The remaining free terms are the two Heisenberg oscillator energies and the two parafermion energies, with the common CFT vacuum scalar retained. This is an operator identity before a ground-state approximation.

## Unfolding the compact Cartan coordinate

Choose a representative $c\in\rho+Q$ for each class modulo $kQ$, write $\mu=c+k\beta$, and set

$$
x=a-\mu/k.
\tag{3}
$$

A coroot gauge transition sends $a\mapsto a+\beta'$ and $\mu\mapsto\mu+k\beta'$. Thus $x$ is invariant. A fundamental coroot cell for $a$, together with the sum over $\beta$, unfolds to the whole Cartan space in $x$. The spectral-flow intertwiners also transport the oscillator and parafermion factors. They are discrete, $a$-independent gauge transformations in the canonical current frame, so this operation adds no radial connection.

The norm is not flat. The original Haar Jacobian becomes

$$
J_c(x)=\prod_{\alpha>0}4\sin^2\!\left(\pi\alpha(x+c/k)\right).
\tag{4}
$$

Indeed, the root phases of $\beta$ are integers. The inherited Weyl action sends $x\mapsto wx$ and transports the finite charge-class and parafermion labels. One may work on the Cartan cover with this equivariance, or retain an alcove description. This is not permission to change the Weyl-wall domain.

In the normalization of the stated Hamiltonian, the radial kinetic coefficient in the $a$ coordinate is

$$
A_L=\frac{g^2L}{16\pi^2}.
$$

On each open cell bounded by the zeros of (4), multiplication by $\sqrt{J_c}$ gives

$$
-A_LJ_c^{-1}\nabla\cdot J_c\nabla
\longmapsto A_L\left(-\Delta-4\pi^2\|\rho\|^2\right).
\tag{5}
$$

The wall-capacity theorem identifies the image of the radial form domain with zero-trace $H^1$ on those cells. Thus the unfolded components still vanish at every corresponding periodic Haar wall. The root Coulomb terms can impose additional form requirements there.

Equations (2)–(5) give the zero-coordinate differential expression

$$
\boxed{\quad
A_L\left(-\Delta-4\pi^2\|\rho\|^2\right)
+\frac{2\pi k}{L}\|x\|^2,
\quad}
\tag{6}
$$

together with the wall domain, Weyl/center transitions, finite charge labels, and parafermion factors.

Without those walls, the oscillator frequency in (6) would be
$2\sqrt{A_L(2\pi k/L)}=g\sqrt{k/(2\pi)}$. Zero extension of the cell functions gives an absolute form comparison with that whole-space oscillator. It does not compare the excitation gap above the actual ground energy.

## Exact SU(2) zero-mode form

For SU(2), write the holonomy as $\operatorname{diag}(e^{i\pi z},e^{-i\pi z})$, with $0<z<1$. In physical Cartan normalization, the chiral weights are $m\in\mathbb Z+\tfrac12$. The affine module is SU(2)$_2$ spin $1/2$; its Cartan decomposition uses the Ising spin module:

$$
L_0=\frac{m^2}{2}+N_{\mathrm H}+L_0^{\mathrm{Ising}},
\qquad h_\sigma=\frac1{16}.
\tag{7}
$$

This also follows directly from the two charged Majoranas, which form one complex fermion, and the remaining neutral Majorana. The parafermion factor is not an additional assumed infrared theory.

Set $x=z-m$. As $m$ runs through the half-integers, the intervals $0<z<1$ become the disjoint cells

$$
I_j=(j-\tfrac12,j+\tfrac12),\qquad j\in\mathbb Z.
$$

The Haar weight becomes $4\cos^2(\pi x)$. In the Heisenberg/Ising ground band, the conformal constants cancel:
$2h_\sigma-c/12=0$, with $c=3/2$. The exact unfolded zero-coordinate operator is

$$
\boxed{
H_{\mathrm C,0}
=\frac{g^2L}{8\pi^2}(-\partial_x^2-\pi^2)
+\frac{2\pi}{L}x^2
\quad\text{on}\quad
\bigoplus_{j\in\mathbb Z}H_0^1(I_j).
}
\tag{8}
$$

The nonzero Cartan current modes form a separate Abelian oscillator factor, independent of $x$. They can be kept in their own ground state; their common vacuum energy does not change the conclusion about (8).

The current part of the center operation reflects $x$; the finite topological multiplicity carries its additional calibrated character. Thus even/odd restrictions of (8) are relevant possibilities, not a replacement of the revised sector convention.

## Why the walls change the large-circle spectrum

The kinetic part in (8) is nonnegative by the unit-interval Dirichlet Poincaré inequality. Define normalized first-cell modes

$$
\phi_j(x)=\sqrt2\cos\!\bigl(\pi(x-j)\bigr)\mathbf1_{I_j}(x).
$$

Their kinetic contribution is exactly zero, and

$$
\langle\phi_j,H_{\mathrm C,0}\phi_j\rangle
=\frac{2\pi}{L}(j^2+c_0),
\qquad c_0=\frac1{12}-\frac1{2\pi^2}.
\tag{9}
$$

The supports are disjoint. Min–max applied to $\phi_0,\phi_1,\phi_{-1}$ therefore gives a first excitation gap at most $2\pi(1+c_0)/L$. In the even subspace, use $\phi_0$ and $(\phi_1+\phi_{-1})/\sqrt2$; in the odd subspace, use the antisymmetric pairs from cells $\pm1$ and $\pm2$. The latter gives a gap bound $2\pi(4+c_0)/L$.

Thus the exact Cartan zero-coordinate model has no positive gap uniform in large circumference. This does not give a gapless state of the full gauge Hamiltonian: the trial functions have not paid the root-current energy. It shows concretely why replacing (8) by the unrestricted harmonic oscillator would miss an essential part of the problem.

For small $gL$, the harmonic wavefunction is concentrated within the central cell and the walls are far on its scale. That is consistent with the known small-circle oscillator; it does not extend that approximation to all $L$.

## Root currents become translations between charge cells

Before unfolding, a root current changes a chiral Cartan charge by $\alpha$. In the physical total-Cartan-zero space, the cross terms in $Q_n^{\alpha\dagger}Q_n^\alpha$ connect the paired charge channels $\mu$ and $\mu-\alpha$. At fixed $a$, their unfolded coordinates differ by

$$
x_{\mu-\alpha}=x_\mu+\alpha/k.
\tag{10}
$$

Moreover,
$J_{c-\alpha}(x+\alpha/k)=J_c(x)$, so the two terms carry the same physical Haar weight. The root Coulomb form therefore contains explicit translations between charge classes, decorated by Heisenberg vertex operators and parafermion intertwiners. Their Fourier labels are shifted by the inherited spectral flow when a representative of $c$ changes.

The exact root form retains every covariant denominator and every resulting current vector. It is not a scalar Sutherland potential obtained by replacing all Fourier currents with one zero-mode Casimir. Its singular terms at a wall remain the enhanced-stabilizer Gauss form.

## SU(2) root exchange and explicit leakage

The root action can be made concrete in a useful subspace. Let $\Omega_m$ be the unique chiral state of smallest grade at charge $m\in\mathbb Z+\tfrac12$:

$$
\ell(m)=\frac{m^2-\tfrac14}{2},
\qquad X_m=|\Omega_m\rangle\langle\Omega_m|.
$$

These are free Heisenberg and Ising highest states. Their span is not invariant under the full root interaction. Use physical SU(2) currents, with $[J_n^a,J_p^b]=i\epsilon^{ab}{}_cJ_{n+p}^c+n\delta^{ab}\delta_{n,-p}$. Direct charged-fermion filling gives, for every integer $n$,

$$
\|J_n^-\Omega_m\|^2=(m-n)_+,\qquad
\|J_n^+\Omega_m\|^2=(-m-n)_+.
\tag{11}
$$

In particular, the adjacent-charge matrix elements have magnitude $1/\sqrt2$:

$$
J^-_{m-1/2}\Omega_m\propto\Omega_{m-1},
\qquad
J^+_{-m-1/2}\Omega_m\propto\Omega_{m+1}.
$$

With the one-chiral covariant energy $K-zJ_0^3+z^2/2$, the lowering current $J_n^-$ has covariant frequency $n-z$. Define

$$
D_n=\tfrac12\left(
\operatorname{ad}_{J_n^-}^{\dagger}\operatorname{ad}_{J_n^-}
+\operatorname{ad}_{J_n^-}\operatorname{ad}_{J_n^-}^{\dagger}
\right).
$$

The exact action is

$$
\boxed{\quad D_nX_m=|m-n|(X_m-Y_{nm}).\quad}
\tag{12}
$$

Here $Y_{nm}$ is the normalized rank-one projector onto the nonzero current image. Its charge is $m-\operatorname{sgn}(m-n)$, and its grade exceeds the minimum at that charge by $|m-n|-1/2$. Only excess grade zero gives another $X_{m\mp1}$; all the other images leave the displayed subspace.

The inherited root coefficient is

$$
H_{\mathrm{root}}=\gamma_L\sum_{n\in\mathbb Z}\frac{D_n}{(n-z)^2},
\qquad \gamma_L=\frac{g^2L}{4\pi^2},
\tag{13}
$$

before the common ultraviolet scalar is subtracted. Combining the two conjugate root components gives this symmetric normalization.

After projection onto the $X_m$ span and multiplication by $\sqrt J$, the off-diagonal part unfolds into the positive exchange operator

$$
(H_{\mathrm{ex}}f)(x)=\frac{\gamma_L}{2}
\left[
\frac{f(x)-f(x+1)}{(x+\tfrac12)^2}
+\frac{f(x)-f(x-1)}{(x-\tfrac12)^2}
\right],
$$

$$
q_{\mathrm{ex}}[f]=\frac{\gamma_L}{2}
\int_{\mathbb R}\frac{|f(x+1)-f(x)|^2}{(x+\tfrac12)^2}\,dx.
\tag{14}
$$

The flat-space expression is valid because $\sqrt J(x+1)=\sqrt J(x)$. Using a signed Weyl denominator instead gives an equivalent alternating-sign convention.

Choose the common scalar so that the diagonal contraction at $x=0$ vanishes. The complete compressed diagonal is

$$
U(x)=\gamma_L\sum_{r\in\mathbb Z+1/2}
\left[\frac{|r|}{(r-x)^2}-\frac1{|r|}\right].
\tag{15}
$$

This series converges away from its indicated walls. The remaining diagonal after extracting (14) is

$$
\boxed{
V_{\mathrm{leak}}(x)
=U(x)-\frac{\gamma_L}{2}
\left[(x+\tfrac12)^{-2}+(x-\tfrac12)^{-2}\right],
\qquad V_{\mathrm{leak}}(0)=-4\gamma_L.
}
\tag{16}
$$

Before subtraction, this diagonal is the positive norm of the current images outside the minimal-charge span. After the shared scalar is removed, it is not a positive operator. Its poles at the other half-integers retain the corresponding soft-root penalties.

Equations (12) and (16) distinguish two effects: the compressed diagonal correction and the actual off-subspace coupling to $Y_{nm}$. The latter has not disappeared. Its free excess-grade cost is $O(L^{-1})$, whereas its electric coefficient is $O(g^2L)$, so this projection is not an adiabatic approximation at large $L$.

## Local expansion and scope

For $|x|<1/2$, (15) gives

$$
U(x)=42\zeta(3)\gamma_Lx^2+310\zeta(5)\gamma_Lx^4+O(x^6).
\tag{17}
$$

The quadratic term changes the SU(2) small-circle oscillator frequency squared by the relative factor $21\zeta(3)(gL)^2/(4\pi^3)$, matching the coefficient in [Dempsey et al., arXiv:2406.17079, equation (4.65)](https://arxiv.org/html/2406.17079#S4.SS6). This is a normalization check on the local expansion, not evidence that the projection is accurate at large circumference. Common vacuum constants and the remaining current couplings must still be retained.

The exact unfolding exposes a possible route through a coupled differential-and-exchange operator. A uniform gap proof would need a ground-relative estimate controlling the periodic-wall cell amplitudes together with the parafermion/Heisenberg channels in (12). Neither the whole-space oscillator comparison nor positivity of a raw root square supplies that estimate.

This distinction is also present in the primary temporal-gauge discussion: [Delmastro–Gomis–Yu, arXiv:2108.02202v2, after equation (4.47) and footnote 28](https://arxiv.org/html/2108.02202v2#S4.SS2) treats the gauge-field quadratic term as evidence for a gap and leaves a rigorous current-sector gap proof open. The explicit wall and exchange formulas here identify operator ingredients that such a proof must address.

