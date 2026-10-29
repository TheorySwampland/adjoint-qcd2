# Exact blocking to a coarse Wilson comparison model

Date: 2026-10-29. Status: exact finite-regulator unitary reduction. The fine staggered model and the coarse comparison below act on the same physical Hilbert space, with identical fermion terms and a controlled, explicit difference of electric forms. No continuum identification is assumed in this reduction.

## Gauge fixing each even link

Write $M=2K$ and group sites $(2r,2r+1)$ into $K$ cells. Put

$$
A_r=U_{2r},\qquad B_r=A_rU_{2r+1}.
$$

Use the site transformations $g_{2r}=1$, $g_{2r+1}=A_r$. They set every even link to the identity and retain $B_r$ on the odd link from cell $r$ to cell $r+1$. The fermions in this frame are

$$
\eta_{e,r}=\chi_{2r},\qquad
\eta_{o,r}=\operatorname{Ad}(A_r)\chi_{2r+1}.
$$

Let $\Gamma_{o,r}(A_r)$ be the genuine on-site $\mathrm{SU}(N)$ lift in the wavefunction gauge-equivariance convention. A physical wavefunction is reconstructed from its restriction $\Phi$ to the even-link gauge slice by

$$
\Psi(A,U_{\rm odd})
=\left[\prod_r\Gamma_{o,r}(A_r)^{-1}\right]\Phi(B).
\tag{1}
$$

Haar measure is preserved by $(A_r,U_{2r+1})\mapsto(A_r,B_r)$. The lifts are unitary, and integrating the normalized Haar measure of the eliminated $A_r$ gives one. Thus restriction in (1) is an exact Hilbert-space isometry onto the coarse gauge-invariant space.

The surviving gauge transformation at a cell acts identically on $\eta_e,\eta_o$ and sends $B_r\mapsto g_rB_rg_{r+1}^{-1}$. Its charge is

$$
q_r=Q_{e,r}+Q_{o,r}.
$$

The paired fermion space is precisely the Fock space of complex adjoint cell fermions $c_r=(\eta_{e,r}+i\eta_{o,r})/\sqrt2$. The local center acts trivially on this paired space, since each fine site contributes the order-two character $\zeta^{s_N}$ and $2s_N=0\pmod N$.

## Gauss law and exact electric difference

Let $E_r=L_{B_r}$ and $\widetilde E_r=R_{B_r}$ in the retained variables. The fine odd-site constraint gives

$$
L_{2r}=E_r-Q_{o,r},\qquad L_{2r+1}=E_r
$$

after transporting odd-site color to the cell frame. The remaining even-site constraint becomes

$$
E_r-\widetilde E_{r-1}=q_r.
\tag{2}
$$

This is exactly the Gauss law of a $K$-site coarse gauge theory with spacing $2a$ and two Majorana components per site. In the reduced coordinates, $E_r$ acts on $B_r$ and commutes with the fixed fiber charge $Q_{o,r}$.

The fine electric form is therefore

$$
H_{E,f}=\frac{g^2a}{2}\sum_r
\left[(E_r-Q_{o,r})^2+E_r^2\right].
\tag{3}
$$

Define the coarse comparison by the same physical Hilbert space, the same fermion Hamiltonian, and the standard electric form at spacing $2a$:

$$
H_{E,c}=g^2a\sum_rE_r^2.
\tag{4}
$$

Since $Q_{o,r}^2=C_2(\rho)\mathbf1$, equations (3)–(4) give the exact operator identity on the smooth physical core

$$
\boxed{\displaystyle
H_{E,f}-H_{E,c}
=-g^2a\sum_rE_r\cdot Q_{o,r}
+\frac{g^2L}{4}C_2(\rho)\mathbf1.}
\tag{5}
$$

The scalar is sector independent. A second useful expression is

$$
H_{E,f}=g^2a\sum_r(E_r-Q_{o,r}/2)^2
+\frac{g^2L}{8}C_2(\rho)\mathbf1.
\tag{6}
$$

The first-order term in (5) is not small by an elementary operator-norm bound as $a\to0$. A momentum-space estimate is still needed. Equations (5)–(6) specify the exact term to estimate and its scalar part.

## The common fermion Hamiltonian

Set $t_\pm=a^{-1}\pm m$. In the blocked frame both models have

$$
H_F=-\frac i2\sum_r
\left[t_+\eta_{e,r}\cdot\eta_{o,r}
+t_-\eta_{o,r}\cdot\operatorname{Ad}(B_r)\eta_{e,r+1}\right].
\tag{7}
$$

This is a spatial Wilson-Majorana form. If $S_B$ is the unitary covariant shift from one cell to the next, its Hermitian Wilson mass operator is

$$
M_B=m\mathbf1+\frac{t_-}{4}(2\mathbf1-S_B-S_B^\dagger).
\tag{8}
$$

For a free momentum $k$ this becomes $m+(t_-/2)(1-\cos k)$; the antisymmetric spatial derivative is proportional to $t_-(S_B-S_B^\dagger)$. Equation (8) implies the background-independent bound

$$
M_B\geq\min(m,a^{-1})\mathbf1>0,\qquad m>0.
\tag{9}
$$

Thus positivity of the Wilson mass does not require a restriction $ma<1$, although that restriction eventually holds in the input's fixed-mass continuum sequence. The temporal gauge connection acts equally on the two components because their Gauss charge is the paired charge (2). This is the structural distinction from the unblocked fine-site Trotter integrand discussed in [staggered-positivity.md](staggered-positivity.md).

Any Pfaffian-positivity or center-ordering theorem for the coarse comparison must still be stated and proved with its own thermal trace. Equations (7)–(9) provide its exact fermionic input; they do not by themselves prove that theorem.

## Exact flux shift

The retained-link center action is the coarse flux generator. Multiplying a fine odd link by $z$ multiplies the corresponding $B_r$ by $z$ without changing the lift in (1). Multiplying a fine even link by $z$ changes both $B_r$ and the on-site lift. The latter contributes $\zeta^{-s_N}=\zeta^{s_N}$. Therefore

$$
Z_{f,2r+1}=Z_{c,r},\qquad
Z_{f,2r}=\zeta^{s_N}Z_{c,r},
\qquad s_N=\frac{N(N-1)}2\pmod N.
\tag{10}
$$

The input's bare link-zero label $p$ is consequently related to the coarse label by

$$
\boxed{q=p-s_N\pmod N.}
\tag{11}
$$

This is an exact statement on the whole physical Hilbert space, not a Born–Oppenheimer or free-vacuum approximation. At even rank it reverses the two labels separated by $N/2$. At odd rank it does nothing.

At $m=1/a$, (7) is a product of intra-cell dimers. Its filled complex-adjoint cell vacuum is a gauge singlet, so the coarse heavy reference is $q=0$. Equation (11) reproduces the fine positive-dimer label $p=s_N$ derived in [holonomy-gluing.md](holonomy-gluing.md).

## Common form core and wall domain

Before diagonalizing holonomy, both models act on

$$
\left[L^2(\mathrm{SU}(N)^K)\otimes\mathcal F_{2K}\right]^{\mathrm{SU}(N)^K}
$$

with the same paired Gauss law (2). Their common smooth core is the invariant part of $C^\infty(\mathrm{SU}(N)^K)\otimes\mathcal F_{2K}$, further projected to coarse sector $q$ if desired. For each fixed $K$, $Q_{o,r}$ is bounded, and (5) is a first-order perturbation of the same elliptic principal electric operator. Cauchy–Schwarz makes its relative form bound arbitrarily small with a finite $K$-dependent scalar. Hence the two closed forms have exactly the same form domain at that cutoff.

It follows that their subsequent tree or Cartan reductions inherit the same Weyl-wall core and the same large-gauge and center gluing. A comparison of the two forms does not require inventing a common continuum Fock bundle first. In particular, it does not permit replacing either inherited wall domain by an unrelated Dirichlet extension.

## Radial connection and charge alias

For comparison with local estimates, start in fine constant gauge $U_j=e^{ih/(2K)}$. The blocking transformation has $a_{e,r}=1$, $a_{o,r}=e^{ih/(2K)}$. Its wavefunction unitary is

$$
\mathcal U_{\rm half}(h)
=\exp\left[\frac{i}{2K}h\cdot\sum_rQ_{o,r}^{\mathfrak t}\right].
$$

With $P_h=-i\partial_h$,

$$
\mathcal U_{\rm half}P_h\mathcal U_{\rm half}^{-1}
=P_h-\frac{Q_{o,\rm tot}^{\mathfrak t}}{2K}.
\tag{12}
$$

Thus the fine radial rotor in the common cell frame has the negative connection in (12); the canonical coarse rotor is $P_h$. This sign agrees with completing the mean-electric part of (5).

For a root component and coarse Fourier index $n$, set

$$
\vartheta_n=\frac{2\pi n+\alpha(h)}K.
$$

Transporting the odd-site charge into the cell frame and accounting for its half-cell position gives the fine charge combination

$$
q_{f,n}=q_{e,n}+e^{-i\vartheta_n/2}q_{o,n}.
\tag{13}
$$

Its high alias changes the relative sign. The coarse charge is $q_{c,n}=q_{e,n}+q_{o,n}$. Near a soft covariant mode, their difference contains the explicit factor

$$
e^{-i\vartheta_n/2}-1=O(\vartheta_n),
$$

which cancels the inverse-derivative pole in the fine/coarse comparison. The global domain equality above makes this local cancellation legitimate on the inherited form core. The quantitative uniform tail and comparison estimates are developed in [lattice-current.md](lattice-current.md).
