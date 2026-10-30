# Electric susceptibility and the non-Abelian sum-rule remainder

Date: 2026-10-29. Status: a magnetic-shift susceptibility bound is derived for nonzero Cartan electric modes in the reduced massless current Hilbert space. Its constant is independent of circumference. The corresponding equal-time variance requires an additional electric double-commutator estimate. That remainder is explicit and is not controlled by the existing first energy moment, even on mixed states with vanishing excess energy density. No ground-state variance bound, uniform physical gap, or nonzero mass coefficient is claimed.

## The observable and its Hilbert space

Use the canonical massless current frame of [ramond-current-factor.md](ramond-current-factor.md) and [current-cone.md](current-cone.md). Its physical current Hilbert space consists of Hilbert–Schmidt fields $X(h)$ on the holonomy alcove satisfying residual Cartan neutrality. The Hamiltonian has a unique normalized positive current ground $X_L$, with energy $E_L$. The finite Clifford multiplicity is a spectator in this section.

Fix a Cartan generator $H$ and write

$$
Q_n^H X=[J_n^H,X],\qquad p_n=\frac{2\pi n}{L},\qquad
\mathsf E_n^H=\frac{Q_n^H}{ip_n\sqrt L},\quad n\ne0.
\tag{1}
$$

This is the electric component normalized against $L^{-1/2}e^{-ip_nx}$. Its real and imaginary combinations are Hermitian. For a real smooth zero-mean function $f$, let $\mathsf E_H(f)$ be the corresponding real Fourier smearing. The Cartan part of the electric form is $(g^2/2)$ times the sum of squared orthonormal real electric modes, with the same scalar subtraction as the full Hamiltonian.

Equation (1) is a holonomy-adapted observable on the reduced physical Hilbert space. It commutes with the residual Cartan constraint. Its definition uses the fixed ordered Cartan frame and is generally nonlocal and not center-sector preserving. It is not an individual color component of a contractibly Wilson-dressed electric field at a fixed external color anchor. The latter creates an adjoint source and has the different spectral-channel qualification in [electric-fsum.md](electric-fsum.md).

At fixed $L$, (1) acts on the current ground because the current energy bound makes a fixed $Q_n^H$ bounded relative to the square root of the free comparison energy. The current ground is positive, so

$$
\langle X_L,Q_n^H X_L\rangle=0.
$$

The full massless ground projection also has zero compression of (1), since the operator acts as the identity on the Clifford multiplicity. Thus no ground-space component is omitted in the susceptibility below.

## Scalar magnetic shifts and the two-modulus inequality

For a Hermitian chiral current operator $J$, let $X=UP$ be a finite-matrix polar decomposition, with $P=|X|$ and $R=|X^\dagger|$. For a real scalar $t$, direct expansion gives

$$
\begin{split}
&\|[J,X]+tX\|_2^2
-\frac12\bigl(\|[J,P]\|_2^2+\|[J,R]\|_2^2\bigr)\\
&\hspace{1cm}=
\|P^{1/2}(U^\dagger JU-J+t)P^{1/2}\|_2^2\geq0.
\end{split}
\tag{2}
$$

Approximation by invertible matrices, followed by the closed-form limit, removes the finite-matrix and invertibility restrictions. The free anticommutator form has exactly the average of its values on $P,R$. The radial covariant derivative obeys the two-modulus contraction, and the remaining current terms obey their unshifted version of (2), as in [tangent-cone.md](tangent-cone.md). Polar moduli preserve Cartan neutrality and the inherited covariant form domain. Common scalar subtractions cancel in this comparison.

Shift a finite collection of real nonzero Cartan electric modes by $t f$. The resulting form is

$$
q_t=q_0+g^2t\,\mathsf E_H(f)
+\frac{g^2t^2}{2}\|f\|_2^2I.
\tag{3}
$$

Applying (2) to the shifted modes and the unshifted inequalities to all other terms gives

$$
q_t[X]\geq\frac12\bigl(q_0[|X|]+q_0[|X^\dagger|]\bigr)
\geq E_L\|X\|_2^2.
\tag{4}
$$

The modulus states need not have the original current center character. The argument is on the whole physical current space, whose minimum is $E_L$ in the neutral current sector. It does not assert a magnetic inequality separately in every nonneutral current sector.

The finite-mode perturbation in (3) is a closed analytic form perturbation at fixed circumference. The simple current ground therefore gives

$$
E''(0)=g^2\|f\|_2^2
-2g^4\left\langle\mathsf E_H(f)X_L,
(H_{\mathrm{cur}}-E_L)^{-1}_{\perp}\mathsf E_H(f)X_L\right\rangle\geq0.
$$

Consequently the zero-temperature Duhamel susceptibility satisfies

$$
\boxed{\quad
\chi_H(f):=2\left\langle\mathsf E_H(f)X_L,
(H_{\mathrm{cur}}-E_L)^{-1}_{\perp}\mathsf E_H(f)X_L\right\rangle
\leq\frac{\|f\|_2^2}{g^2}.
\quad}
\tag{5}
$$

No volume-uniform gap enters (5). Spectral isolation is used only at each fixed circumference; the resulting bound is uniform in $L$. Smooth zero-mean $f$ follow by Fourier approximation and convergence of the smeared-current vector. This is the part of the proposed infrared argument that follows from the current cone.

There is an immediate quantitative spectral consequence that does not use a double commutator. For $\varepsilon>0$, the spectral theorem gives

$$
\boxed{\quad
\left\|\mathbf1_{(0,\varepsilon]}(H_{\mathrm{cur}}-E_L)
\mathsf E_H(f)X_L\right\|^2
\leq\frac{\varepsilon}{2g^2}\|f\|_2^2.
\quad}
\tag{5a}
$$

Indeed, on that spectral interval $1\leq\varepsilon/\lambda$, so its weight is at most $\varepsilon\chi_H(f)/2$. For the Cartan density smearing $\rho_H(u)=-\mathsf E_H(u')$, periodic integration by parts gives the corresponding bound

$$
\left\|\mathbf1_{(0,\varepsilon]}(H_{\mathrm{cur}}-E_L)
\rho_H(u)X_L\right\|^2
\leq\frac{\varepsilon}{2g^2}\|u'\|_2^2.
\tag{5b}
$$

The derivative has zero mean, as required above. These inequalities control the low-energy weight sampled by the specified operators. They permit continuous spectrum extending to zero and give no statement about gapless composite channels or a physical mass gap.

## The same observable's exact double commutator

Normalize $H$ so that

$$
[J_n^H,J_{-n}^H]=\kappa_H nI.
$$

Keeping $\kappa_H$ explicit avoids changing the invariant-metric convention of the physical currents. The massless free current Hamiltonian gives

$$
[Q_{-n}^H,[H_F,Q_n^H]]
=\frac{4\pi\kappa_H n^2}{L}I,
\qquad
[(\mathsf E_n^H)^\dagger,[H_F,\mathsf E_n^H]]
=\frac{\kappa_H}{\pi}I.
\tag{6}
$$

The holonomy-linear Cartan term commutes with $J_n^H$. In this fixed massless frame the radial differential operator also commutes with $Q_n^H$.

The root Coulomb terms do not commute. To specify all factors unambiguously, write their actual form as

$$
H_{C,\mathrm{root}}(h)
=\frac12\sum_{\alpha,r}v_{\alpha,r}(h)
Q_{-r}^{-\alpha}Q_r^\alpha-c_{\mathrm{vac}}(h)I,
\tag{7}
$$

where $v_{-\alpha,-r}=v_{\alpha,r}\geq0$ is the physical coefficient, proportional to $g^2L/(2\pi r+\alpha(h))^2$, and both root orientations are summed. On the regular finite-mode core, the vector-current algebra has no central term. Using $[Q_n^H,Q_r^\alpha]=\alpha(H)Q_{n+r}^\alpha$ twice gives

$$
\boxed{\quad
[Q_{-n}^H,[H_C,Q_n^H]]
=\frac12\sum_{\alpha,r}\alpha(H)^2
\Delta_n^2v_{\alpha,r}(h)
Q_{-r}^{-\alpha}Q_r^\alpha,
\quad}
\tag{8}
$$

with

$$
\Delta_n^2v_{\alpha,r}
=v_{\alpha,r+n}+v_{\alpha,r-n}-2v_{\alpha,r}.
$$

The expression for the normalized electric mode is (8) divided by $p_n^2L$. The scalar in (7) commutes with the observable and contributes no double commutator. Nevertheless the products on the right of (8) are **raw products**, not vacuum-subtracted products: replacing them by normal products would omit their finite contraction. For fixed $n$, the hard coefficients decay as $O(g^2L n^2|r|^{-4})$, so the universal vacuum term of order $|r|$ is summable.

The soft issue is different. A pole of $v_{\alpha,s}$ now occurs multiplying $Q_{s-n}^\alpha$ or $Q_{s+n}^\alpha$, not only $Q_s^\alpha$. The inherited soft energy controls $Q_s^\alpha/(2\pi s+\alpha(h))$; it does not automatically control these shifted-current products. Equation (8) first holds on regular compactly supported cores. Passing it to a given state as a finite double-commutator expectation requires the corresponding weighted-current domain or a controlled regularized limit.

## What would give the desired variance

For a Hermitian mode $A=\mathsf E_H(f)$, assume $AX_L$ is in the energy form domain and put

$$
\mathcal R_L(f)=\langle X_L,[A,[H_E,A]]X_L\rangle.
$$

The spectral theorem and Cauchy–Schwarz give

$$
\langle A^2\rangle^2
\leq
\langle AX_L,(H-E_L)^{-1}_{\perp}AX_L\rangle
\langle AX_L,(H-E_L)AX_L\rangle.
\tag{9}
$$

Combining (5)–(6) with $2\langle AX_L,(H-E_L)AX_L\rangle=\langle[A,[H,A]]\rangle$ yields

$$
\langle A^2\rangle^2
\leq\frac{\|f\|_2^2}{4g^2}
\left[\frac{\kappa_H}{\pi}\|f\|_2^2+\mathcal R_L(f)\right].
\tag{10}
$$

Thus an upper bound $\mathcal R_L(f)\leq C_N\|f\|_2^2$, uniform in $L$, would prove $\langle A^2\rangle\leq C'_N g^{-1}\|f\|_2^2$. For a normalized Fourier mode this would imply

$$
\|Q_n^H X_L\|^2\leq C_N\frac{n^2}{gL},
\tag{11}
$$

up to the fixed $2\pi$ and real/complex Fourier factors. This would be a genuine improvement over an extensive-energy estimate. Equation (10) is a criterion, not a proof of the missing bound on $\mathcal R_L$.

## First energy moments cannot control the remainder

There is an explicit obstruction to deriving the missing estimate for the entire low-energy-density family from its first reference-energy moment. It uses actual states in the massless current form domain, rather than arbitrary external electric representations.

At affine grade $K$ in $V_\rho$, let

$$
A_1=\sum_aJ_{-1}^aJ_1^a.
$$

It commutes with the zero-mode SU(N) action. Its largest eigenvalue $\lambda_K$ is at least $c_NK$: a normalized Cartan-Heisenberg state $(J_{-1}^H)^Kv_\rho$ has a mode-one annihilation norm squared proportional to $K$. Sugawara also bounds $\lambda_K\leq C_N(K+1)$. Let $P_K$ be its full spectral projection for such an eigenvalue and set $X_K=P_K/\sqrt{\operatorname{rank}P_K}$, regarded as a Hilbert–Schmidt vector.

Then $Q_0^aX_K=0$ for every color, while grade orthogonality and the current commutator give

$$
\sum_a\|Q_1^aX_K\|_2^2=2\lambda_K+\kappa d\geq c_NK.
\tag{12}
$$

Color invariance distributes this lower bound among equivalent normalized Lie-algebra directions. Choose a simple inner wall $\alpha(h)=0$, away from the other walls, and localize a normalized holonomy wavefunction at distance $s\asymp\varepsilon$ from it. Since the Haar density vanishes quadratically at this wall, its radial kinetic cost is $O_{N,L,g}(\varepsilon^{-2})$. The original zero-mode Coulomb pole costs nothing because $Q_0^\alpha X_K=0$. All other current contributions and the free energy are bounded above by $C_{N,L,g}(K+1)$. Thus the total excess is at most

$$
C_{N,L,g}(K+\varepsilon^{-2}+1).
\tag{13}
$$

For $n=1$ and a Cartan $H$ with $\alpha(H)\ne0$, the positive $v_{\alpha,0}$ terms in (8) multiply the large $Q_{\pm1}^\alpha$ norms. The negative pole multiplies $Q_0^\alpha$ and vanishes. The nonsingular part is bounded in magnitude by $C_{N,L,g}(K+1)$. The normalized electric remainder consequently obeys

$$
\mathcal R_L\geq c_{N,L,g}\frac{K}{\varepsilon^2}
-C_{N,L,g}(K+1).
\tag{14}
$$

Set $K\asymp\varepsilon^{-2}$ and mix this state with the true current ground with probability of order $\delta L/[C_{N,L,g}(K+\varepsilon^{-2})]$. Its excess energy is at most $\delta L$, but its positive remainder can grow as $c_{N,L,g}\delta L/\varepsilon^2$. For any fixed positive $\delta$ this is unbounded as $\varepsilon\downarrow0$. One may also let $\delta\downarrow0$ more slowly than $\varepsilon^2$.

The counterexample also has a fixed-total-sector version. For this purpose sum the remainder over an orthonormal Cartan basis. The positive pole then has coefficient $\sum_H\alpha(H)^2=\|\alpha\|^2>0$. This Cartan-traced double commutator is invariant under the current center action: nonzero Cartan modes undergo only its orthogonal Weyl rotation, and the Hamiltonian commutes with that action. Center averaging and dephasing therefore preserve both its expectation and the energy.

More explicitly, let $P_q$ be the current-center projections and write $\rho_q=P_q\rho P_q$. For any desired revised sector $k$, choose a normalized vector $\xi_{k-q}$ in the Ramond multiplicity carrying center character $k-q$, which exists for every character. The state

$$
\rho^{(k)}=\sum_q\rho_q\otimes
|\xi_{k-q}\rangle\langle\xi_{k-q}|
\tag{15}
$$

has total center character $k$ and the same trace, current energy, and Cartan-traced remainder as the dephased state. The mixture with the ground is made in that same total sector. Thus no uniform first-moment bound on the traced f-sum is available even at fixed physical $k$. If each individual Cartan component had such a common bound, their finite sum would have one, so this also excludes the corresponding universal componentwise estimate. Dephasing is not asserted to preserve each individual component separately. No electric representation or affine-grade cutoff is imposed on the model; $K$ indexes trial states in its full form domain.

This example does not contradict (5), which is a susceptibility statement on the actual ground, nor does it show that the actual ground remainder diverges. It proves that the existing bound $\mathcal R_g=O(g^2L)$ on a first reference-energy moment cannot alone yield the needed f-sum estimate. The rare high-grade, near-wall component may disappear from every bounded local limit while spoiling this unbounded nonlocal moment.

## Remaining dynamical target

For the holonomy-adapted Cartan observable, the susceptibility half of the proposed argument is available. The remaining target is a ground-specific estimate of (8), including its shifted soft poles and its domain. For contractibly anchored color fields, the exact remainder in electric-fsum.md and the static-adjoint spectral channel must instead be used. Neither problem can be bypassed by importing the Abelian identity that the electric Hamiltonian commutes with the electric smearing.

Even a proof of (11) would still need extension to the required root/current channels and a quantitative link from coarse current gluing to the mass Gram coefficient. It is not by itself a proof of a nonzero $\alpha_{N,k}$ or of its sine ratios.
