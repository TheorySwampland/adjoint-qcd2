# Positive twisted traces for the coarse Wilson Hamiltonian

Date: 2026-10-29. Status: a finite-spatial-cutoff canonical positivity argument, derived in this exploration and not independently reviewed. No continuum path-integral universality is assumed. Transfer to the specified staggered Hamiltonian uses the separate fine/coarse quadratic-form comparison; this note proves the positivity side and fixes its sector orientation.

## Exact spatial block

Write the fine site count as $M=2K$, with fine spacing $a$ and coarse spacing $\ell=2a$. In a cell, transport the odd Majorana to the even site and call the resulting real operators $e_r,o_r$. The surviving coarse link is

$$
V_r=U_{2r}U_{2r+1}.
$$

Let $S$ be the real orthogonal covariant shift on the periodic coarse chain,

$$
(Sf)_r=\operatorname{Ad}(V_r)f_{r+1}.
$$

Reordering the odd bond in the original Hamiltonian gives its exact fermion term

$$
H_F=-\frac i2e^TAo,\qquad
A=(a^{-1}+m)I-(a^{-1}-m)S^T.
\tag{1}
$$

Define

$$
\nabla=\frac{S-S^T}{2\ell},\qquad
W=\frac{2I-S-S^T}{2\ell},\qquad
v=1-ma.
$$

Then $\nabla^T=-\nabla$, $W\geq0$, and

$$
\frac A2=mI+vW+v\nabla.
\tag{2}
$$

Thus the spatial hopping is exactly a Wilson block. For the continuum sequence at fixed $m>0$, eventually $ma<1$, so $v>0$. The ordinary coarse Wilson comparison Hamiltonian retains (1) and replaces the fine electric quadratic form by the standard coarse electric energy

$$
H_{E,W}=\frac{g^2\ell}{2}\sum_rL_r^2.
\tag{3}
$$

At finite cutoff (3) is a different electric form. The original staggered theory must not be identified with it before the separate comparison is proved. In particular, the negative pointwise histories in [staggered-positivity.md](staggered-positivity.md) do not contradict the positivity below: the two real components now share the same temporal gauge transport.

## Canonical history theorem

Here is a finite-dimensional statement that is sufficient for the gauge theory. Let $n=K(N^2-1)$, and let $e_i,o_i$, $1\leq i\leq n$, obey $\{e_i,e_j\}=\{o_i,o_j\}=\delta_{ij}$ and $\{e_i,o_j\}=0$. Suppose

$$
\mathsf M(\tau)=mI+W_*(\tau),\qquad W_*(\tau)^T=W_*(\tau)\geq0,
\qquad
\mathsf D(\tau)^T=-\mathsf D(\tau),
\tag{4}
$$

where the matrices are real, bounded, and piecewise continuous, and $m>0$. Put

$$
H_F(\tau)=-ie^T[\mathsf M(\tau)+\mathsf D(\tau)]o.
\tag{5}
$$

For Wilson hopping, take $W_*=vW$ and $\mathsf D=v\nabla$. Let $R\in\mathrm{SO}(n)$ act in the same way on the two real components, and let $\Gamma(R)$ be its ordinary exterior second quantization on $f=(e+io)/\sqrt2$, fixing the empty vacuum. Then

$$
\boxed{\displaystyle
F_R:=\operatorname{Tr}_{\mathcal F}\left[\Gamma(R)\,\mathcal T
\exp\left(-\int_0^\beta H_F(\tau)\,d\tau\right)\right]>0.}
\tag{6}
$$

The theorem allows arbitrary time-dependent spatial links. It does not require them to commute at different times, or $W_*$ to commute with $\mathsf D$. Temporal gauge transport can be collected into $R$ by temporal gauge; any intermediate transport is real orthogonal and preserves (4).

### Reality and trace-square identity

Put $\chi=(e,o)^T$ and $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)=i\sigma_2$. Equation (5) has the form

$$
H_F=\frac i2\chi^TB\chi,\qquad
B=-J\otimes\mathsf M-\sigma_1\otimes\mathsf D
=\begin{pmatrix}0&-\mathsf M-\mathsf D\\ \mathsf M-\mathsf D&0\end{pmatrix}.
\tag{7}
$$

In the usual occupation basis, $e_i$ has real matrix entries and $o_i$ imaginary ones. Therefore $H_F$ is real. The exterior representation $\Gamma(R)$ also has real entries, so $F_R$ is real.

The exact finite-Fock identity for products of quadratic exponentials is

$$
F_R^2=\det(I+\widetilde R P),\qquad
\widetilde R=\operatorname{diag}(R,R),\qquad
P=\mathcal T\exp\left(-i\int_0^\beta B(\tau)\,d\tau\right).
\tag{8}
$$

This follows from [Klich, *A note on the Full Counting Statistics of paired fermions*, arXiv:1403.7824v2, §IV, equation (37)](https://arxiv.org/html/1403.7824v2#S4), first for a finite product and then by its finite-dimensional product limit. The squared identity removes any square-root convention. For $R=e^L$, $L$ real skew, $\Gamma(R)=\exp(f^\dagger Lf)$ has no scalar offset because $\operatorname{Tr}L=0$. In terms of normalized Clifford generators $c=\sqrt2\chi$, this exponent is $\tfrac14c^T\operatorname{diag}(L,L)c$, giving the $\widetilde R$ factor in (8).

A zero of $F_R$ would therefore give a nonzero solution of

$$
(\partial_\tau+iB)u=0,\qquad
u(\beta)=-\widetilde R^{-1}u(0).
\tag{9}
$$

The minus sign is the ordinary thermal trace's antiperiodic temporal spin structure. No temporal discretization or assumption about its doublers enters this argument.

### Accretivity excludes a zero

Choose real Euclidean spin matrices and charge conjugation matrix

$$
\gamma_0=-\sigma_1,\qquad \gamma_1=-\sigma_3,
\qquad C=-J,
\qquad Q=\operatorname{diag}(1,i).
$$

A direct multiplication gives the operator congruence

$$
(Q^T\otimes I)C
\left(\gamma_0\partial_\tau+\gamma_1\mathsf D+\mathsf M\right)
(Q\otimes I)
=\partial_\tau+iB.
\tag{10}
$$

Since $Q$ commutes with $\widetilde R$, the boundary condition (9) is unchanged by this invertible transformation. On that boundary domain, $\partial_\tau$ is skew-adjoint: the boundary contribution vanishes because $\widetilde R$ is unitary. Both real symmetric $\gamma_\mu$ commute with the spatial matrices on which they act trivially. Thus

$$
\mathscr D_0:=\gamma_0\partial_\tau+\gamma_1\mathsf D(\tau)
$$

is skew-adjoint, while $\mathsf M(\tau)\geq mI$. For every domain vector $\psi$,

$$
\operatorname{Re}\langle\psi,(\mathscr D_0+\mathsf M)\psi\rangle
=\langle\psi,\mathsf M\psi\rangle\geq m\|\psi\|^2.
\tag{11}
$$

Consequently the kernel in (9) is zero, and (8) gives $F_R\ne0$. Piecewise continuous coefficients are sufficient for the first-order ODE and integration by parts. The conclusion extends to continuous gauge histories by uniform approximation and the same strictly accretive operator argument.

### The sign at the onsite endpoint

Scale $W_*\mapsto tW_*$ and $\mathsf D\mapsto t\mathsf D$, $0\leq t\leq1$. The preceding nonvanishing result holds throughout this deformation, and $F_R(t)$ is continuous and real. At $t=0$,

$$
H_F=m(n/2-\widehat N),\qquad
F_R(0)=e^{-\beta mn/2}\det(I+e^{\beta m}R).
\tag{12}
$$

Every nonreal eigenvalue of $R$ occurs with its conjugate, contributing $|1+e^{\beta m+i\theta}|^2>0$. The eigenvalue $+1$ contributes a positive factor, while $-1$ has even multiplicity because $\det R=1$, and $m>0$ makes its factors nonzero. Therefore (12) is strictly positive, proving (6).

This fixes the canonical sign through a deformation that never changes $m$'s sign. It is stronger than declaring a formal continuum Pfaffian positive: it is an equality and sign argument for the actual finite-dimensional Fock trace.

## Gauge integration and center twist

At fixed coarse spatial cutoff, the Hilbert space before the Gauss constraint is

$$
L^2(\mathrm{SU}(N)^K)\otimes\mathcal F.
$$

The electric operator (3) has a positive scalar heat kernel, and $H_F(V)$ is a continuous bounded matrix potential. The matrix Feynman–Kac formula expresses its heat kernel as the scalar Brownian bridge kernel times the path-ordered fermion exponential. Gauge projection is Haar averaging over site transformations. A center insertion changes the bridge endpoint by multiplication of a link by $z^b$, without changing the adjoint hopping matrix.

After gauge projection, the fermion factor in each bridge contribution has the form (6). Its endpoint transport is a direct sum of adjoint matrices $\operatorname{Ad}(g_r)\in\mathrm{SO}(N^2-1)$, acting equally on $e_r$ and $o_r$. The bridge's spatial links may vary arbitrarily in time; (6) already permits this. Consequently, for the ordinary coarse center generator $Z_W$,

$$
\boxed{\displaystyle
W^W_b(\beta):=\operatorname{Tr}_{\mathrm{phys}}
(Z_W^b e^{-\beta H_W})>0,
\qquad b\in\mathbb Z/N\mathbb Z.}
\tag{13}
$$

All integrals are finite at this cutoff: the scalar configuration space is compact, its heat kernel is trace class, and the matrix potential is bounded. Haar measure and scalar bridge weights are nonnegative. The strictly positive fermion factor proves positivity even for center-twisted endpoints. A center background introduces no orientation-reversing adjoint transport, so the $\mathrm{SO}(n)$ condition survives nontrivial PSU(N) twists.

The spatial boundary condition in this argument is periodic, as in $S$ above. The temporal condition is antiperiodic by (9). Inserting fermion parity would change the temporal condition and the endpoint sign argument; no such insertion is made here.

Fourier projection now gives, at every finite coarse spatial cutoff,

$$
Z^W_q=\frac1N\sum_b\zeta^{-qb}W^W_b\leq
\frac1N\sum_bW^W_b=Z^W_0,
\qquad
E^W_q\geq E^W_0.
\tag{14}
$$

Sector traces are positive by their spectral definition, so the inequality follows from the triangle inequality even when $N>2$. No gap or nonzero condensate is needed.

## Contact phase and the remaining transfer

The coarse link retained after eliminating the even links has the original odd-link center character. Gauss law at the intervening site therefore gives the exact label relation

$$
q=p-s_N\pmod N,\qquad
s_N=\frac{N(N-1)}2\pmod N.
\tag{15}
$$

The two real components at one coarse site transform together; their complex-fermion Fock representation is the exterior representation and has no extra center character. This is consistent with the filled onsite vacuum in (12) being a gauge singlet. The corresponding orientation of a fine center insertion is $\zeta^{-s_Nb}Z_f^b$. The ground-energy comparison below does not assert positivity or equality of the fine twisted traces at nonzero cutoff. The shift in (15) comes from exact Gauss law, not an assumed interpolation of interacting vacua in the mass.

The separate [sector-form comparison](sector-form-limit.md) establishes the following relation at rank two, for fixed $L,m,g>0$:

$$
\bigl[E^{\mathrm{fine}}_p-E^{\mathrm{fine}}_0\bigr]
-\bigl[E^W_{p-s_N}-E^W_{-s_N}\bigr]\longrightarrow0
\quad(M\to\infty\text{ even}).
\tag{16}
$$

For $N=2$, choose $p=s_2=1$. Equations (14) and (16) imply

$$
\limsup_{M\to\infty}
\bigl[E^{\mathrm{fine}}_{s_N}-E^{\mathrm{fine}}_0\bigr]\leq0.
\tag{17}
$$

For rank two the comparison is established along the full even-site sequence. If the input's continuum and thermodynamic limits exist, its tension is then nonpositive, contradicting its strict-positivity clause. If a required limit fails, that also contradicts the proposition. This proves the [negative resolution](../output/counterexample.md) without an independent existence proof for all limits or a nonzero linear condensate. The positivity theorem by itself remains a statement about the coarse Wilson electric form (3); the original fine electric form is covered by the separate comparison.
