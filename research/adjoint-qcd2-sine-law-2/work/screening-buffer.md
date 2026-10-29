# A center-neutral screening multiplet in a local buffer

Date: 2026-10-29. Status: an explicit representation embedding and a free-excitation energy bound. Every genuine center-neutral source representation can be transferred isometrically into a buffer multiplet prepared from the free massive vacuum, with energy bounded by its quadratic Casimir. The creating operators can be supported in the physical buffer even though their positive-energy wavefunctions have tails. This does not construct an insertion isometry on an already occupied interacting buffer, bound its full gauge electric energy, or identify a sharp edge representation with a smoothed current.

## Result

Fix $N\geq2$, $m\geq0$, and an interval $I$ of width $\ell>0$ in the continuum free adjoint-Majorana theory, with its color-invariant vacuum on the line or an untwisted circle containing $I$. Let $R$ be an irreducible $\mathrm{SU}(N)$ representation of N-ality zero. There is an equivariant isometric embedding

$$
\iota_R:V_R\longrightarrow\mathcal F_{\mathrm{adj}}
\tag{1}
$$

whose image consists of states created from the free vacuum by Wick polynomials of physical Majorana fields smeared inside $I$. Its free-energy compression is a scalar,

$$
\iota_R^\dagger F_m\iota_R=\varepsilon_R I_{V_R},
$$

with

$$
\boxed{
\varepsilon_R
\leq m\sqrt{A_N C_2(R)}
+\frac{\pi}{2\ell}\left[A_N C_2(R)+\sqrt{A_N C_2(R)}\right],
\qquad A_N=2N(N-1).
}
\tag{2}
$$

In particular $\varepsilon_R\leq C_{N,m,\ell}[1+C_2(R)]$. The trivial representation can use the vacuum and has zero excitation energy. The same construction applies to $R^*$, whose Casimir is identical.

Equation (1) is an isometry from the source color space into a specially prepared buffer Fock space. It is not an assertion that applying its creating polynomial to an arbitrary interacting state preserves the norm.

## Tensor degree bounded by the Casimir

Let $V$ be the defining representation and write the highest weight of $R$ as

$$
\lambda=\sum_{j=1}^{N-1}a_j\omega_j,
\qquad a_j\in\mathbb Z_{\geq0}.
$$

Its canonical Young diagram, with no full column of height $N$, has

$$
B=\sum_{j=1}^{N-1}j a_j
$$

boxes. N-ality zero means $B$ is a multiple of $N$. The Young symmetrizer places $V_\lambda$ inside $V^{\otimes B}$. A product of $B/N$ determinant tensors places a singlet inside $(V^*)^{\otimes B}$. Hence

$$
V_\lambda\subset V^{\otimes B}\otimes(V^*)^{\otimes B}
\cong(V\otimes V^*)^{\otimes B}
\cong(\mathbf1\oplus\mathrm{Adj})^{\otimes B}.
$$

After expanding the last direct sum, at least one summand gives

$$
V_R\subset\mathrm{Adj}^{\otimes q_R},\qquad 0\leq q_R\leq B.
\tag{3}
$$

No assertion that $q_R=B$ is needed.

The tensor degree has an explicit Casimir bound. In the standard traceless Euclidean coordinates for the weight, the smallest component is $\lambda_N=-B/N$. Since $\sum_i\lambda_i=0$,

$$
\|\lambda\|^2
\geq\lambda_N^2+\frac{\left(\sum_{i<N}\lambda_i\right)^2}{N-1}
=\frac N{N-1}\lambda_N^2.
$$

With the problem's fundamental trace normalization,

$$
C_2(R)=\frac12(\lambda,\lambda+2\rho)\geq\frac12\|\lambda\|^2.
$$

Therefore

$$
\boxed{q_R^2\leq B^2\leq2N(N-1)C_2(R).}
\tag{4}
$$

This is stronger than the qualitative statement that a faithful adjoint representation generates the representations of $\mathrm{PSU}(N)$: it controls how many distinct fermion orbitals will be needed.

## Orthogonal orbitals created by local physical fields

The distinction between a compactly supported quasiparticle coordinate and a local physical field matters. A positive-energy spinor generally cannot itself have compact support. The construction uses compactly supported test functions for the physical field and its positive-energy projection only to compute norms and energy.

Choose a two-component free Hamiltonian symbol

$$
h_m(p)=p\alpha+m\beta,
\qquad \alpha^2=\beta^2=1,\quad\{\alpha,\beta\}=0,
\qquad \epsilon_m(p)=\sqrt{p^2+m^2}.
$$

Let $P_+(p)=[1+h_m(p)/\epsilon_m(p)]/2$. A normalized constant spinor $v$ can be chosen perpendicular, in the Pauli-matrix sense, to both $\alpha$ and $\beta$: take an eigenvector of $i\alpha\beta$. Then

$$
v^\dagger\alpha v=v^\dagger\beta v=0,
\qquad
v^\dagger P_+(p)v=\frac12
\tag{5}
$$

for every momentum. At $m=0$ on a periodic circle, choose the zero-mode polarization as the positive-mass limit, so (5) also holds there. The main application below has $m>0$.

Let $f_1,\ldots,f_q$ be orthonormal scalar functions supported in $I$. Define

$$
u_j=\sqrt2 P_+(v f_j).
$$

Equation (5) gives exact orthonormality,

$$
\langle u_i,u_j\rangle=\delta_{ij},
\tag{6}
$$

and the energy identity

$$
\langle u_j,\epsilon_m u_j\rangle
=\langle f_j,\epsilon_m f_j\rangle.
\tag{7}
$$

In the self-dual CAR notation, a physical Majorana field $\Psi^A(F)$ acting on the free vacuum creates the positive-energy vector $P_+F$ in color $A$. Thus the local field $\sqrt2\Psi^A(v f_j)$ creates $u_j$ when acting on that vacuum. For several orbitals, its Wick product has

$$
{:}\prod_{j=1}^q\sqrt2\Psi^{A_j}(v f_j){:}_{\Omega_m}\,\Omega_m
=a^\dagger(u_1,A_1)\cdots a^\dagger(u_q,A_q)\Omega_m.
\tag{8}
$$

Normal ordering subtracts scalar contractions and does not enlarge the spatial support of the operator. Thus the left side is a polynomial in physical fields smeared entirely within $I$. The vectors $u_j$ on the right may have nonlocal positive-energy tails. Equation (8), rather than a false claim that those tails vanish, establishes the locality used here.

## Energy of the multiplet

For a concrete choice, take the normalized Dirichlet sine functions on $I$, extended by zero outside:

$$
f_j(x)=\sqrt{\frac2\ell}\sin\frac{\pi j(x-x_0)}\ell,
\qquad x_0<x<x_0+\ell.
$$

They are in the $H^1$ form domain after extension and have $\|f_j'\|^2=(\pi j/\ell)^2$. If strict interior support is desired, use a smaller interval inside the buffer; smooth compactly supported approximants and finite-dimensional orthonormalization give the same bounds with an arbitrarily small enlargement. Functional calculus and concavity of the square root yield

$$
\langle f_j,\epsilon_m f_j\rangle
\leq\sqrt{m^2+\|f_j'\|^2}
\leq m+\frac{\pi j}\ell.
\tag{9}
$$

The subspace with exactly one particle in each of the distinct orbitals $u_1,\ldots,u_q$ is canonically an isometric copy of $\mathrm{Adj}^{\otimes q}$. Fermionic antisymmetry causes no loss of color tensors: ordering the distinct orbitals fixes the sign convention, and the CAR inner product is the ordinary tensor-product color inner product.

Restrict this subspace to an isometric representation embedding from (3). Since the free Hamiltonian is color independent and quadratic, its compression to the one-particle-per-orbital subspace is

$$
\left(\sum_{j=1}^q\langle u_j,\epsilon_m u_j\rangle\right)I.
$$

Off-diagonal orbital matrix elements change the occupation pattern and vanish in this compression. Equations (7) and (9) therefore give

$$
\varepsilon_R\leq mq_R+\frac{\pi q_R(q_R+1)}{2\ell}.
\tag{10}
$$

Substitution of (4) proves (2). No dimension factor $\dim R$ appears in the energy bound.

The input includes both fermion-parity sectors, so the parity $(-1)^{q_R}$ is allowed. If a later state map requires every encoded source to have even buffer parity, append a color-singlet triple of adjoint particles in three additional orbitals whenever $q_R$ is odd. The invariant tensor $f^{ABC}$ supplies that singlet. Then $q_R$ is replaced by at most $q_R+3$, and the weaker bound $C_{N,m,\ell}[1+C_2(R)]$ still holds. This avoids forcing a parity change in an exterior state, at a finite extra buffer cost.

## Source transfer and normalized singlet

Let an external source transform in $R^*$, and let $\{e_a\}_{a=1}^{d_R}$ be an orthonormal basis of $V_R$. The normalized source-buffer singlet is

$$
|\mathrm{scr}_R\rangle
=\frac1{\sqrt{d_R}}\sum_{a=1}^{d_R}e_a^*\otimes\iota_R(e_a).
\tag{11}
$$

It has norm one, is gauge invariant under the diagonal color action, and has free buffer energy $\varepsilon_R$. The normalization in (11) is essential; it is not an unnormalized color trace.

There is also a literal charge-transfer isometry. If a state already lies in $(\mathcal K\otimes V_R)^G$, where $\mathcal K$ contains the remainder of the gauge system, apply

$$
I_{\mathcal K}\otimes\iota_R.
\tag{12}
$$

This preserves its norm, all correlations with $\mathcal K$, and its diagonal gauge invariance. The source color information is transferred into the buffer representation; it is not erased. Distinct irreducible $R$ images are orthogonal, so (12) extends over a direct sum of source sectors, retaining any multiplicity index. Consequently a genuine source state with finite $\langle C_2(R)\rangle$ has a buffer preparation obeying

$$
\langle F_m\rangle\leq C_{N,m,\ell}\bigl[1+\langle C_2(R)\rangle\bigr].
\tag{13}
$$

## Finite-cutoff qualification

For each fixed $R$, the construction has a local staggered approximation at all sufficiently fine cutoffs. Choose $q_R$ orthonormal discrete Dirichlet wavefunctions in a buffer of complete two-site cells. The paired free symbol lies in a fixed plane of Pauli matrices, so a spinor perpendicular to that plane retains the exact half-projection identity (5). Discrete derivative energies obey the same $O(mq_R+q_R^2/\ell)$ bound, and converge to (10). No gauge-representation truncation is introduced.

This statement is not uniform over all $R$ at a fixed cutoff. A finite buffer has only finitely many fermionic modes and cannot contain every center-neutral representation. For example, at $\mathrm{SU}(2)$, $J$ fine sites carry at most spin $J/2$, so arbitrary source spin cannot be screened there. To use (13) for a distribution of unbounded source representations while taking the continuum limit, one needs a controlled representation tail and an approximation argument. Same N-ality alone does not provide it.

## What the lemma does not supply

The construction prepares a screening multiplet relative to a fresh free vacuum. It does not show that the creating Wick polynomials act isometrically on an occupied interacting buffer; Pauli blocking and correlations can change their Gram matrix. A physical reconnection map must reserve, replace, or otherwise control the relevant buffer modes.

Only the free-excitation energy is bounded here. The full gauge electric form includes the anchor field and cumulative charges. Their vacuum-subtracted response and their correlation with an existing gauge state require the separate edge and current estimates. Compact support of the creating operator also does not imply compact support of every correlation in the created state.

Finally, a smoothed current is not itself an $\mathrm{SU}(N)$ generator: its commutator involves the squared smearing profile. A bound on the norm of a smoothed current therefore cannot be interpreted as a bound on the Casimir of a genuine representation $R$. Equation (13) is conditional on an actual source decomposition with finite expected Casimir. Identifying such a source in a cutoff-uniform edge reconnection remains part of the thermodynamic problem.
