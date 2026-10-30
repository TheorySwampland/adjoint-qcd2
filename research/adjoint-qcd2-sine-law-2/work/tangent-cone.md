# Positive modulus and charged polar cost on the bulk tangent class

Date: 2026-10-29. Status: an exact variational reduction, conditional only on the current-form and Clifford identifications already established in this unit. It applies to arbitrary current–multiplicity entanglement and to every state with vanishing excess energy density. The two operator moduli are genuine physical vectors in the original Hilbert space, both in revised sector zero. Their averaged massless energy and physical-band mass response do not exceed those of the original vector. Explicit nonnegative polar defects measure both differences. The energy defect vanishes per unit length on the tangent class. The mass response separates into a neutral-modulus response and a nonnegative charged polar cost. An explicit Clifford corner makes the polar-cost infimum zero at every odd rank, so both parts must be retained in an all-rank argument. No positive bulk bound or sine profile is established here.

## The full multiplicity as an operator algebra

Put $r=N-1$. The exact Ramond decomposition and mass-field identity of [ramond-current-factor.md](ramond-current-factor.md) and [mass-matrix.md](mass-matrix.md) are

$$
\mathcal H_{0,\mathrm{phys}}
\cong\mathscr K\otimes\mathcal M,
\qquad
H_0=H_{\mathrm{cur}}\otimes I,
\qquad
\dim\mathcal M=2^r,
\tag{1}
$$

$$
\psi_{L,\nu}=\sum_{i=1}^rY_{i,\nu}\otimes\gamma_{L,i},
\qquad
\{\gamma_{A,i},\gamma_{B,j}\}=\delta_{AB}\delta_{ij}I.
\tag{2}
$$

The right field has the corresponding contragredient current action. Each fixed mode $Y_{i,\nu}$ is bounded. The index $\nu$ includes momentum and adjoint color, and conjugate modes satisfy $Y_{i,\bar\nu}=Y_{i,\nu}^{\dagger}$.

Realize $\mathcal M$ as the Hilbert space of the complex Clifford algebra $\mathrm{Cl}_r$, with Hermitian generators $c_i$ satisfying $\{c_i,c_j\}=2\delta_{ij}I$ and its canonical normalized trace $\tau$. Let $\alpha$ be the grading automorphism, $\alpha(c_i)=-c_i$. The representation

$$
\gamma_{L,i}Z=\frac{c_iZ}{\sqrt2},
\qquad
\gamma_{R,i}Z=\frac{i\alpha(Z)c_i}{\sqrt2}
\tag{3}
$$

gives Hermitian matrices obeying the full $2r$-Majorana algebra. In particular,

$$
i\gamma_{L,i}\gamma_{R,j}Z
=-\frac12c_i\alpha(Z)c_j,
\qquad
i\gamma_{L,i}\gamma_{R,i}I=-\frac12I.
\tag{4}
$$

Thus the vector $I$ is the empty multiplicity vacuum in the previously calibrated mass and center convention. This fixes the phase in (3), rather than introducing a new choice of reference sector.

For even $r$, $\mathrm{Cl}_r$ is a full matrix algebra; for odd $r$, it is the direct sum of two equally sized matrix algebras, with the average normalized trace. In both cases its vector-space dimension is exactly $2^r$. No auxiliary multiplicity has been added. Its standard vector-space identification with the exterior algebra sends the Coxeter automorphism $c_i\mapsto\sum_jw_{ij}c_j$ to $\Lambda^{\bullet}w$, the center action already obtained in (1).

A general physical vector can consequently be written as a Hilbert–Schmidt operator field

$$
Z(h)\in\mathcal S_2(V_\rho)\otimes\mathrm{Cl}_r,
\qquad
\|Z\|^2=\int_{\mathcal A}J(h)\,dh\,
(\operatorname{Tr}\otimes\tau)(Z^{\dagger}Z).
\tag{5}
$$

It may be arbitrarily entangled between the current and multiplicity factors. This operator algebra is closed under adjoints, polar decomposition and positive functional calculus. Define

$$
P=|Z|,
\qquad R=|Z^{\dagger}|,
\qquad Z=UP,
\qquad R=UPU^{\dagger}.
\tag{6}
$$

The partial isometry $U$ is zero on the kernel of $P$. Both $P$ and $R$ have exactly the same Hilbert-space norm as $Z$ and belong to the original physical vector space.

## Exact current and radial identities

Write $\|\cdot\|_2$ for the Hilbert–Schmidt norm including $\tau$. For a current mode $J$ acting as $J\otimes I$ on this algebra, use the symmetrically paired form

$$
\mathfrak q_J(Z)=\frac12\left(
\|[J,Z]\|_2^2+\|[J^{\dagger},Z]\|_2^2\right).
$$

On a finite-grade analytic core, direct expansion gives

$$
\boxed{
\mathfrak q_J(Z)-\frac{\mathfrak q_J(P)+\mathfrak q_J(R)}2
=
\left\|P^{1/2}(J-U^{\dagger}JU)P^{1/2}\right\|_2^2.
}
\tag{7}
$$

There is no missing correction from the partial-isometry support. To see this, set $M=P^{1/2}U^{\dagger}JU P^{1/2}$ and $B=P^{1/2}JP^{1/2}$. The paired cross terms differ by $\|M-B\|_2^2$; the two diagonal anticommutator terms cancel. The identities $UPU^{\dagger}=R$ and $P(U^{\dagger}U)=P$ are sufficient.

Every one-chiral anticommutator form, including the free Hamiltonian and the convergent normal-ordering drift, obeys equality:

$$
\langle Z,(hZ+Zh)\rangle
=\frac12\left[
\langle P,(hP+Ph)\rangle+
\langle R,(hR+Rh)\rangle\right].
\tag{8}
$$

An especially useful radial identity holds for any two Hilbert–Schmidt operators $Z=UP$ and $Y=VC$:

$$
\begin{aligned}
&2\|Z-Y\|_2^2-\||Z|-|Y|\|_2^2
-\||Z^{\dagger}|-|Y^{\dagger}|\|_2^2\\
&\hspace{1cm}=2\left\|P^{1/2}(I-U^{\dagger}V)C^{1/2}\right\|_2^2\geq0.
\end{aligned}
\tag{9}
$$

Thus $Z\mapsto(P,R)/\sqrt2$ is globally Lipschitz. It preserves the Bochner Sobolev domain and gives

$$
\|\nabla Z\|_2^2
\geq\frac12\left(\|\nabla P\|_2^2+\|\nabla R\|_2^2\right).
\tag{10}
$$

The same statement holds for a connection acting by conjugation, since functional calculus is conjugation equivariant. The radial measure $J(h)\,dh$ can be inserted in (10). No differentiability of the polar isometry at a changing kernel is required. Define the nonnegative radial defect by the difference in (10), including the inherited rotor coefficient.

These arguments are compatible with the unbounded current form domain. Applying (9) to a unitary current-conjugation orbit first proves domain preservation and the inequality by difference quotients. The sandwiched expression in (7) is interpreted through its finite-core form limit; the formula does not assert that $U$ preserves the operator domain of $J$. Equivalently its two terms are the Hilbert–Schmidt closures of the positive-modulus sandwiches. Their finiteness follows from the one-chiral energy bound and $2ab\leq a^2+b^2$ in a spectral basis of the modulus.

For the full current form, use the adjoint-paired positive coefficients $w_\nu(h)$ of [current-cone.md](current-cone.md). First work on a regular interior alcove domain and with finitely many current pairs. Equations (7)–(10) apply there exactly. The common scalar subtraction cancels because all three norms agree. The imported uniform coercivity controls the modulus energy forms; the norm continuity (9), closed-form lower semicontinuity, current-tail convergence and wall-capacity core then extend the inequality to the inherited global domain. Once the moduli lie in that common domain, the same current-tail convergence gives the identity

$$
\boxed{
q_{L,0}[Z]
=\frac{q_{L,0}[P]+q_{L,0}[R]}2+\mathcal D_{0,L}[Z],
\qquad \mathcal D_{0,L}[Z]\geq0,
}
\tag{11}
$$

where

$$
\mathcal D_{0,L}[Z]
=\mathcal D_{\mathrm{rad},L}[Z]
+\int J(h)\,dh\sum_\nu w_\nu(h)
\left\|P^{1/2}(J_\nu-U^{\dagger}J_\nu U)P^{1/2}\right\|_2^2.
\tag{12}
$$

The sum is the monotone limit of the nonnegative finite-pair defects. Formula (11) concerns the renormalized form; it does not equate separately divergent raw Coulomb energies.

## Center charge stays in the polar isometry

Let $\mathcal C$ be the full massless center action. On (5) it is holonomy pullback, current conjugation and the Clifford Coxeter automorphism. Each operation is a $*$-automorphism. For a vector in revised sector $k$,

$$
\mathcal C Z=\zeta^kZ,
\qquad \zeta=e^{2\pi i/N}.
$$

Functional calculus therefore gives

$$
\boxed{\mathcal CP=P,\qquad \mathcal CR=R.}
\tag{13}
$$

Both moduli lie in revised sector zero, regardless of the original current–multiplicity entanglement. Gauss-law neutrality and the Weyl/coroot transition conditions are preserved, since these are conjugation or automorphism conditions too. The unique polar partial isometry obeys $\mathcal CU=\zeta^kU$ on its support. The original charge is retained there, rather than being silently reassigned to a chosen multiplicity vector.

This is why taking a modulus is not a variational replacement within the original nonzero sector. Componentwise moduli of an expansion $Z=\sum_sX_s\otimes e_s$ would also lose current-center characters while destroying the coherence needed for the mass source. The full Clifford-algebra construction preserves that coherence and records exactly where the sector moved.

## The full physical mass map is completely positive up to its sign

Fix a finite physical band $Q$. Let $\eta_{Q,\nu}(h)\geq0$ be its smooth covariant cutoff weights, chosen to increase with $Q$. In the normalization of (2), put

$$
A_{Q,\nu}(h)
=\frac{\sqrt{\eta_{Q,\nu}(h)}}{\sqrt2}
\sum_{i=1}^rY_{i,\nu}\otimes c_i.
\tag{14}
$$

The integrated physical-band source acts exactly as

$$
V_{Q,L}^{\mathrm{phys}}Z=-\Phi_Q(Z),
\qquad
\Phi_Q(Z)=\sum_\nu A_{Q,\nu}\,\alpha(Z)\,A_{Q,\nu}^{\dagger}.
\tag{15}
$$

Here $\alpha$ acts only on the Clifford factor. Any common scalar convention is omitted from (15), since it cancels from every identity and sector difference below. The source includes the finite normal-ordering contribution when expressed in the fixed smooth-reference coordinates; (15) is its expression in the massless current representation, not a redefinition of the physical source.

Equation (15) follows by expanding (4) together with the exact intertwiner identity (2). The grading automorphism is completely positive, as is conjugation by each $A_{Q,\nu}$, so $\Phi_Q$ is completely positive on the full operator algebra. Pairing conjugate modes makes it self-adjoint as a Hilbert-space operator, as required by the Hermitian mass source. In particular, for $P\geq0$,

$$
m_Q[P]:=\langle P,V_{Q,L}^{\mathrm{phys}}P\rangle
=-\int J(h)\,dh\sum_\nu
\left\|P^{1/2}A_{Q,\nu}\alpha(P)^{1/2}\right\|_2^2\leq0.
\tag{16}
$$

This statement permits full multiplicity entanglement. It does not assume that the vector is a positive scalar current factor times one Clifford basis vector.

For general $Z=UP$, the exact averaged identity is

$$
\boxed{
 m_Q[Z]
 =\frac{m_Q[P]+m_Q[R]}2+\mathcal D_{m,Q,L}[Z],
}
\tag{17}
$$

$$
\boxed{
\mathcal D_{m,Q,L}[Z]
=\frac12\int J(h)\,dh\sum_\nu
\left\|P^{1/2}
\bigl(U^{\dagger}A_{Q,\nu}\alpha(U)-A_{Q,\nu}\bigr)
\alpha(P)^{1/2}\right\|_2^2\geq0.
}
\tag{18}
$$

For completeness, the squared norms of the two terms inside the difference sum to $-m_Q[R]$ and $-m_Q[P]$, respectively. Their summed cross inner product is $-m_Q[Z]$, which is real. This proves (17) without treating a partial isometry as unitary. It also avoids representing the grading by an external matrix when $\mathrm{Cl}_r$ has two simple blocks.

All sandwiches in (16)–(18) are well defined: the modulus square roots are Schatten-4, each fixed fermion-mode operator is bounded, and the physical band has finitely many covariant modes at fixed $L$. The source remains the gauge-covariant filtered source of [tangent-mass-source.md](tangent-mass-source.md), with no lattice or electric-representation truncation introduced.

The averaged inequality in (17) is the valid statement. A one-sided claim $m_Q[Z]\geq m_Q[|Z|]$ is not implied: the two moduli can have different mass values. Nor is the original state's scalar mass tensor generally a positive Gram matrix. The completely positive map and its polar square give the correct constraint.

## Consequence on every tangent state

Let $E_*(L)$ be the common massless ground energy and set $h_L=q_{L,0}-E_*(L)$. For normalized $Z$ with

$$
h_L[Z]\leq\delta L,
$$

both moduli are normalized physical sector-zero vectors. Equations (11) and (13) give

$$
\boxed{
0\leq\mathcal D_{0,L}[Z]\leq\delta L,
\qquad
0\leq h_L[P],h_L[R]\leq2\delta L.
}
\tag{19}
$$

Thus every sequence in the tangent class produces two positive sector-zero tangent sequences, and its total current and radial polar defect tends to zero per unit length. This is an energy-density conclusion. It uses neither a volume-uniform gap nor overlap with the exact finite-circle ground projection.

For fixed $Q$, define

$$
r_{k,L}^{Q}(\delta)
=\inf_{\substack{Z\in\mathcal H_k,\ \|Z\|=1\\h_L[Z]\leq\delta L}}
\frac{m_Q[Z]}L,
\qquad
 d_{k,L}^{Q}(\delta)
=\inf_{\substack{Z\in\mathcal H_k,\ \|Z\|=1\\h_L[Z]\leq\delta L}}
\frac{\mathcal D_{m,Q,L}[Z]}L.
\tag{20}
$$

Applying (17) and (19) to each admissible state gives the finite-volume inequality

$$
\boxed{
r_{k,L}^{Q}(\delta)
\geq r_{0,L}^{Q}(2\delta)+d_{k,L}^{Q}(\delta).
}
\tag{21}
$$

Let

$$
d_k(Q)=\lim_{\delta\downarrow0}\liminf_{L\to\infty}
 d_{k,L}^{Q}(\delta)\geq0.
\tag{22}
$$

The limit in $\delta$ exists by monotonicity of the constraint. Using the same limiting order as [mass-tangent.md](mass-tangent.md) in (21) gives

$$
\boxed{
s_k^{\mathrm{phys}}(Q)-s_0^{\mathrm{phys}}(Q)\geq d_k(Q)\geq0.
}
\tag{23}
$$

The source identification in tangent-mass-source.md holds uniformly on precisely this class and supplies

$$
\lim_{Q\to\infty}
\left[s_k^{\mathrm{phys}}(Q)-s_0^{\mathrm{phys}}(Q)\right]
=g\alpha_{N,k}.
\tag{24}
$$

For increasing cutoff profiles, (18) is nondecreasing in $Q$ for every fixed state. The infimum and ordered limits preserve this monotonicity, so $d_k(Q)$ increases to a finite $d_k(\infty)$, bounded by (23)–(24). Consequently

$$
\boxed{\qquad
\alpha_{N,k}\geq\frac{d_k(\infty)}g\geq0.
\qquad}
\tag{25}
$$

Positive vectors have zero polar defect, so $d_0(Q)=0$ at every band. Equations (23)–(25) give a source-level proof of nonnegative tangent slope differences and a concrete sufficient condition for strictness. They do not evaluate the coefficient.

## An odd-rank zero-defect obstruction

The polar-cost criterion (25) is insufficient even on the exact ground space. At every odd $N\geq3$, its right side is identically zero.

Here $r=N-1$ is even. Let $\omega$ be the Hermitian Clifford chirality matrix, so $\omega^2=I$, $\omega c_i=-c_i\omega$, and $\alpha=\operatorname{Ad}\omega$. Its two projectors are $e_\pm=(I\pm\omega)/2$. The Coxeter action has determinant $+1$ at odd rank, hence fixes $\omega$ and $e_\pm$.

For each $k\neq0$, choose a nonzero complex Cartan eigenvector $v_k$ of center weight $k$, and put $c(v_k)=\sum_i(v_k)_ic_i$. It is Clifford odd. At least one of

$$
z_k=e_+c(v_k)e_-,\qquad z_k=e_-c(v_k)e_+
\tag{26}
$$

is nonzero; choose that corner and normalize it in $\tau$. It retains center weight $k$. If $X_L$ is the exact positive current ground, $Z_k=X_L\otimes z_k$ is therefore a normalized exact massless ground vector in sector $k$.

Every $A_{Q,\nu}$ in (14) is Clifford odd and exchanges the two chirality subspaces. The map $\Phi_Q$ sends the chosen off-diagonal corner to the opposite corner. Their Hilbert–Schmidt inner product is zero. Meanwhile $|z_k|$ and $|z_k^\dagger|$ each occupy one diagonal chirality corner, and their images under $\Phi_Q$ occupy the other diagonal corner. Consequently,

$$
m_Q[Z_k]=m_Q[|Z_k|]=m_Q[|Z_k^\dagger|]=0,
\qquad \mathcal D_{m,Q,L}[Z_k]=0.
\tag{27}
$$

This holds for every physical band and every circumference, without any condition on the current ground beyond its existence. Thus

$$
\boxed{d_k(Q)=0\quad\text{for every odd }N\geq3,\ k,\ Q.}
\tag{28}
$$

It is not a counterexample to a positive tension coefficient: these vectors need not minimize the sector mass response, and their neutral moduli need not minimize the neutral response. It is an explicit reason that the second of those gaps cannot be discarded. The construction is the operator-algebra form of the unselected chiral branch at odd rank.

For any normalized $Z$ satisfying $h_L[Z]\leq\delta L$, retain both nonnegative contributions:

$$
\frac{m_Q[Z]}L-r_{0,L}^Q(2\delta)
=
\underbrace{\frac{m_Q[P]+m_Q[R]}{2L}-r_{0,L}^Q(2\delta)}_{\displaystyle\mathcal N_{Q,L,\delta}[Z]\geq0}
+\frac{\mathcal D_{m,Q,L}[Z]}L.
\tag{29}
$$

Taking the infimum over the original sector-$k$ constraint gives an exact finite-volume formula for $r_{k,L}^Q(\delta)-r_{0,L}^Q(2\delta)$ as the infimum of this sum. A successful all-rank inequality must control this joint cost. At odd rank the states (26) have zero polar cost but neutral cost $-r_{0,L}^Q(2\delta)$. Proving that this stays positive in the tangent limit is itself a nonvanishing problem.

## Remaining rigidity problem

The all-rank target is a lower bound on the **sum** in (29), relative to the minimizing neutral tangent response. The charged Clifford corner shows that neither term can be discarded in advance. At even rank, a positive lower bound $d_k(Q)>0$ at one fixed physical band would be a sufficient special case; for SU(2), $r=1$ has no inner chirality-corner construction of the preceding kind. No positive bound follows automatically there either. The polar part tests whether the sector-$k$ covariance of $U$ forces an extensive violation of

$$
U^{\dagger}A_{Q,\nu}\alpha(U)=A_{Q,\nu}
\tag{30}
$$

when measured between $P^{1/2}$ and $\alpha(P)^{1/2}$, uniformly over the vanishing-excess-density class. The current constraints are instead

$$
\frac1L\int J(h)\,dh\sum_\nu w_\nu(h)
\left\|P^{1/2}(J_\nu-U^{\dagger}J_\nu U)P^{1/2}\right\|_2^2
\longrightarrow0.
\tag{31}
$$

Current irreducibility at fixed $L$ does not turn (31) into the required bound for (30). The modes in (30) are adjoint-primary intertwiners rather than current generators; the state-dependent modulus has no known uniform lower bound, and the size and current weights scale with $L$. Replacing approximate weighted commutation by exact commutation would discard these issues. The known exact-ground faithfulness therefore cannot be used as that missing estimate.

The two neutral moduli in (17) also need not minimize the neutral mass response. The explicit odd-rank construction proves that their contribution in (29) is essential: the polar cost alone cannot establish strictness there. At even rank, $d_k(\infty)>0$ remains a sufficient route, not an asserted formula for the entire coefficient. Identifying all charged polar costs and neutral minimizing moduli with the predicted vacuum algebra would be a further step toward the sine profile. No sector-preserving modulus replacement or unproved reduction to exact finite-circle ground vectors has been used.
