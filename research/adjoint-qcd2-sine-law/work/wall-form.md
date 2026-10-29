# Soft Weyl-wall form comparison

Date: 2026-10-29. Status: a rank-two wall estimate for the actual positive-mass staggered dispersion, with a necessary condition on the cutoff embedding. The exact fine/coarse blocking in [blocked-gauge.md](blocked-gauge.md) supplies a simpler same-Hilbert-space route for the immediate sector-ordering problem; the present estimate remains useful for a full continuum form construction.

## Wall coordinate and charge

For $\mathrm{SU}(2)$, write

$$
W(x)=\operatorname{diag}(e^{i\pi x},e^{-i\pi x}),\qquad0\leq x\leq1.
$$

The radial Haar weight is proportional to $J(x)=\sin^2(\pi x)$. Label adjoint colors by $q=-1,0,1$ and their covariant momenta by

$$
k_{r,q}(x)=\frac{2\pi}{L}(r+qx),\qquad r\in\mathbb Z.
$$

A positive-root Fourier charge $A_n^+$ maps $(r,q)$ to $(r+n,q+1)$, up to its fixed color matrix. Its covariant-momentum mismatch is $2\pi(n+x)/L$. Thus the singular charge is $n=0$ at $x=0$, and $n=-1$ at $x=1$; the negative root uses the conjugate mode.

At either wall the corresponding charge intertwines identical free kinetic and mass blocks. It therefore commutes with the positive-mass free spectral projector. This statement is exact at finite lattice spacing as well: the soft charge is the covariantly constant generator of the enhanced wall stabilizer.

## The necessary embedding condition

At the left wall, retain complete color multiplets for each retained momentum. This makes the cutoff embedding stabilizer-equivariant, and its wall charge agrees exactly with the continuum wall charge on the embedded finite Fock space. Use each wall's massive vacuum as the reference polarization.

A naive identical rectangular Fourier cutoff at the right wall does not have this property. The soft charge shifts the Fourier index and leaks through the artificial band edge. Vanishing of that error on each fixed low-mode core is insufficient: an $O(K^{-1/2})\sqrt{\mathcal E+1}$ boundary error cannot be divided by $1-x$ uniformly.

The safe right-wall embedding is obtained from the left-wall one by the exact finite and continuum center transition maps:

$$
J_M^{(1)}=K_\infty J_M^{(0)}K_M^{-1}.
$$

This includes the staggered Bloch-edge twist. A bare shifted index interval, without that twist, can interchange positive and negative bands and is not an adequate substitute. The transition maps are specified in [holonomy-gluing.md](holonomy-gluing.md).

## Vanishing charge difference at the pole

In a covariant Bloch frame the free two-component symbol is

$$
h_a(k)=a^{-1}\sin(ak)\sigma_3+m\cos(ak)\sigma_1.
$$

The derivative of its diagonalizing angle has the uniform bound

$$
|\phi_a'(k)|=
\frac{m}{a^{-2}\sin^2(ak)+m^2\cos^2(ak)}
\leq\frac{C m}{m^2+k^2},
$$

for fixed positive $m,L$, sufficiently small $a$, and principal-band momenta. The finite low momenta are harmless because $m>0$. The half-cell Bloch-frame derivative adds $O(a)$ per mode, whose Hilbert–Schmidt norm is $O(a\sqrt M)\to0$.

Use rotations relative to the chosen wall, so $U_M(w)=U_\infty(w)=1$. Pointwise convergence and the summable derivative bound give uniform $C^1$ Hilbert–Schmidt convergence of these relative rotations on a neighborhood of the wall. At the left wall the cutoff rotation may be extended by the identity on omitted modes; the root charge preserves the retained color multiplets and its omitted vacuum is annihilated. The right-wall assertion is its center conjugate.

Consequently the one-particle charge-kernel difference satisfies

$$
\Delta B_M(w)=0,\qquad
\sup_x\|\partial_x\Delta B_M(x)\|_{\mathrm{HS}}\leq\varepsilon_M,
\qquad\varepsilon_M\longrightarrow0.
$$

The quadratic CAR estimate from [coulomb-form.md](coulomb-form.md), together with one-dimensional Pauli filling, then yields

$$
\boxed{\displaystyle
\|\Delta Q_M(x)\psi\|
\leq C_{mL}\varepsilon_M|x-w|
\|(\mathcal E+1)^{1/2}\psi\|.}
\tag{1}
$$

There is no normal-ordering scalar for a root charge: it has nonzero Cartan charge, whereas the reference vacuum is Cartan invariant.

## Relative convergence of the singular form

Put $t=x-w$ and suppress a fixed positive physical coefficient. The continuum soft form is

$$
q_w[\psi]=\int dx\,J(x)\frac{\|Q_\infty(x)\psi(x)\|^2}{t^2}.
$$

The finite kernel differs by the factor

$$
b_M(t)^2,\qquad b_M(t)=\frac{\pi t}{M\sin(\pi t/M)},
\qquad b_M(t)=1+O(M^{-2}t^2).
$$

By (1), the difference of the weighted charge operators $b_MQ_M/t$ and $Q_\infty/t$ is bounded by $C M^{-2}\|Q_\infty\psi/t\|+C\varepsilon_M\|(\mathcal E+1)^{1/2}\psi\|$. Cauchy–Schwarz therefore proves

$$
|q_{M,w}[\psi]-q_w[\psi]|
\leq\delta_M\left(q_w[\psi]+\int dx\,J(x)\langle\psi,(\mathcal E+1)\psi\rangle\right),
\qquad\delta_M\longrightarrow0.
\tag{2}
$$

The estimate is relative to the soft Coulomb form **plus** free energy; a relative bound by free energy alone is neither needed nor asserted. It extends from the inherited smooth equivariant core by closure. In particular, (2) identifies the corresponding soft-plus-energy form domains under the wall-adapted comparison without assigning an independent pointwise wall boundary condition.

For the immediate fine/coarse comparison, the exact alias formula in [blocked-gauge.md](blocked-gauge.md) gives the analogous cancellation directly: $q_f-q_c=(e^{-i\vartheta/2}-1)q_o$, and $e^{-i\vartheta/2}-1=O(\vartheta)$ at the soft pole. Both finite models already have the identical global form core. This avoids the separate continuum embedding issue when proving a regulator comparison.
