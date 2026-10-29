# Abelian ideal graph spectrum

The adjacency graph of the abelian ideals of a Borel subalgebra of $\mathfrak{sl}_N$ has an explicit all-rank joint spectrum with its cyclic graph symmetry. The proof below identifies it with a quadratic fermion operator with a particle-hole boundary condition. This is a theorem about a finite representation-theoretic graph, not a diagonalization of the gauge-theory lattice Hamiltonian.

The physical application still requires identifying multiplication by the infrared mass primary with this adjacency operator, up to normalization and basis choice. The graph theorem alone does not establish that identification or any continuum limit in the target proposition.

## Statement

Let $\mathcal P_N$ consist of the empty partition and all partitions $\lambda$ such that

$$
\lambda_1+\ell(\lambda)\leq N.
$$

Join two partitions when one is obtained from the other by adding a single box, and let $A_N$ be the adjacency matrix. These are the type-$A$ abelian-ideal Hasse graphs. Define the cyclic permutation

$$
r(\lambda)=(N-\ell(\lambda)-1,\lambda_1-1,\ldots,\lambda_{\ell(\lambda)}-1),
$$

with zero parts deleted; in particular $r(\varnothing)=(N-1)$. The graph and its dihedral symmetry are studied in [Suter, *Young's lattice and dihedral symmetries revisited*](https://arxiv.org/abs/1212.4463).

Put $\zeta=e^{2\pi i/N}$. There is a simultaneous eigenbasis of $-A_N$ and $r$, indexed by subsets $S\subseteq\{1,\ldots,N-1\}$, with

$$
q(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N},
\qquad
r(S)=\zeta^{\sum_{j\in S}j}.
$$

Reversing the orientation of $r$ replaces $j$ by $N-j$ and leaves the energy formula unchanged. The convention in the displayed formula uses this harmless relabeling when necessary.

Consequently, the least eigenvalue of $-A_N$ in cyclic sector $p$ is

$$
q_p=-\cot\frac{\pi}{2N}+2\sin\frac{\pi p}{N},
\qquad 0\leq p<N.
$$

The value in sector zero uses the empty subset. A proof of the minimization is given at the end.

## Partition to fermion map

Write the Frobenius coordinates of $\lambda$ as

$$
(a_1>\cdots>a_d\geq0\mid b_1>\cdots>b_d\geq0).
$$

The largest hook has length $a_1+b_1+1$, so the bound defining $\mathcal P_N$ is equivalent to $a_1+b_1+1<N$. Associate the even subset

$$
B(\lambda)=\{a_1,\ldots,a_d\}\cup\{N-1-b_1,\ldots,N-1-b_d\}
\subseteq\{0,\ldots,N-1\}.
$$

Every member of the first set is smaller than every member of the second. Conversely, split any even subset into its lower and upper halves. Read the lower half as the arms and reflect the upper half through $j\mapsto N-1-j$ to obtain the legs. The strict gap between the two halves gives the hook bound. This proves a bijection, including $B(\varnothing)=\varnothing$, and gives $|\mathcal P_N|=2^{N-1}$.

Adding a box outside the diagonal increments an arm or a leg. In the subset this is a nearest-neighbor particle hop on the path $0,1,\ldots,N-1$. Adding a diagonal box inserts the new arm and leg $a=b=0$, which creates particles at both endpoints $0,N-1$. Removal reverses these moves. Thus the graph is exactly the configuration graph of path hopping together with pair creation and annihilation at the endpoints, restricted to even occupation parity.

For ordinary canonical fermions $c_j$, in the increasing-occupation Fock basis the corresponding operator is

$$
H=\sum_{j=0}^{N-2}(c_{j+1}^{\dagger}c_j+c_j^{\dagger}c_{j+1})
+c_0^{\dagger}c_{N-1}^{\dagger}+c_{N-1}c_0.
$$

Adjacent hops have matrix element $+1$. Endpoint pair creation on a configuration with even occupation number $K$ has sign $(-1)^K=+1$; pair annihilation has the same sign. Therefore $H|_{P=+1}=A_N$, where $P=(-1)^F$. The endpoint sign would differ in the odd sector, which is why the parity restriction must be retained.

## Quadratic diagonalization

Set $a_j=c_j+c_j^{\dagger}$ and $b_j=(c_j-c_j^{\dagger})/i$. Then

$$
H=\frac{i}{2}a^{\mathsf T}Kb,
$$

where $K$ has $+1$ on both path nearest-neighbor diagonals and, in addition, $K_{N-1,0}$ receives $+1$ and $K_{0,N-1}$ receives $-1$. For $N=2$ these are additions to the existing entries, so $K_{1,0}=2$ and $K_{0,1}=0$.

Define real orthogonal matrices $D_a,D_b$ by

$$
D_a e_j=D_b e_j=e_{j+2}\quad(0\leq j\leq N-3),
$$

$$
D_a e_{N-2}=-e_0,\quad D_a e_{N-1}=e_1,
\qquad
D_b e_{N-2}=e_0,\quad D_b e_{N-1}=-e_1.
$$

Direct multiplication gives

$$
K^{\mathsf T}K=2I+D_b+D_b^{\mathsf T},
\qquad K D_b=D_a K.
$$

Both $D_a$ and $D_b$ have the simple spectrum

$$
d_j=-\zeta^j,\qquad j=0,\ldots,N-1.
$$

Indeed, for odd $N$ the step-two permutation is a single $N$-cycle with one negative edge, so its eigenvalues are the $N$th roots of $-1$. For even $N$ it splits into two cycles of length $N/2$, one with positive edge product and one with negative edge product; their spectra together are all $N$th roots of $+1$. These are precisely the displayed numbers in either parity of $N$.

It follows that the singular values of $K$ are

$$
\epsilon_j=\sqrt{2+d_j+\overline{d_j}}=2\sin\frac{\pi j}{N},
\qquad j=0,\ldots,N-1.
$$

There is exactly one zero complex fermion mode, corresponding to $j=0$. Canonical quadratic-fermion diagonalization gives

$$
H=\sum_{j=1}^{N-1}\epsilon_j\left(n_j-\frac12\right)
$$

after choosing quasiparticle conventions. The zero-mode occupation does not change the eigenvalue and can always enforce even total parity. Consequently, restricting to $P=+1$ retains every independent choice of the $N-1$ nonzero occupations exactly once. This proves the ungraded signed-sine spectrum.

The constant follows from

$$
\sum_{j=1}^{N-1}\sin\frac{\pi j}{N}=\cot\frac{\pi}{2N}.
$$

## Cyclic sector

On the full occupation basis define the twisted rotation $T$ by

$$
T:(b_0,b_1,\ldots,b_{N-1})\longmapsto(1-b_{N-1},b_0,\ldots,b_{N-2}).
$$

Here the $b_j$ in this formula are binary occupation numbers, not the Majorana operators used above. The map moves the special pair-creation edge into a hopping edge and moves the last hopping edge into the pair-creation edge. It is therefore an automorphism of the full configuration graph, changes occupation parity, and satisfies $T^{2N}=1$. Its square preserves even parity. Substituting the Frobenius coordinates shows

$$
B(r\lambda)=T^{-2}B(\lambda).
$$

The action of $T^2$ on the even Clifford algebra is Gaussian. More explicitly, on the even-parity block its conjugation on fermion bilinears agrees with the canonical transformation

$$
c_j\longmapsto c_{j+2}\quad(0\leq j\leq N-3),
\qquad
c_{N-2}\longmapsto-c_0^{\dagger},
\qquad
c_{N-1}\longmapsto c_1^{\dagger}.
$$

For completeness, the Jordan-Wigner identity behind this statement is

$$
Tc_jT^{-1}=Z_0c_{j+1}\ (j<N-1),\qquad
Tc_{N-1}T^{-1}=-P c_0^{\dagger},
$$

where $Z_j=1-2c_j^{\dagger}c_j$. Apply this twice and multiply two fermion operators. The common factor $Z_0Z_1$ cancels, and using $P=+1$ gives the displayed bilinear transformation. The same calculation applies to mixed creation-annihilation bilinears. The even Clifford algebra acts irreducibly on the even-parity block, so the two implementing unitaries differ there only by an overall phase.

For column vectors of Majorana operators this canonical transformation is $(a,b)\mapsto(D_a^{\mathsf T}a,D_b^{\mathsf T}b)$. Since $K D_b=D_aK$, simultaneous normal modes can be chosen with rotation phases drawn from $d_j=-\zeta^j$ and excitation energies $\epsilon_j$; conjugating all phases only relabels $j$ by $N-j$. The zero mode has phase $d_0=-1$. Within a fixed parity block, exciting a set $S$ of nonzero modes requires toggling the zero mode when $|S|$ is odd. The relative rotation phase is therefore

$$
\prod_{j\in S}d_j\,d_0^{|S|}=\zeta^{\sum_{j\in S}j}.
$$

The graph is connected and $A_N$ has nonnegative entries. Its largest eigenvector is unique and strictly positive, hence invariant under the permutation $r$. This fixes the common phase by taking that vector as the zero-sector vacuum of $-A_N$. Reversing $T^2$ to obtain $r=T^{-2}$ only conjugates the phases and is absorbed by $j\mapsto N-j$. This proves the joint spectrum in the statement.

## Sector minimum

If $\sum_{j\in S}j\equiv p\pmod N$, telescoping a product of unit complex numbers gives

$$
|1-\zeta^p|=\left|1-\prod_{j\in S}\zeta^j\right|
\leq\sum_{j\in S}|1-\zeta^j|.
$$

Equivalently,

$$
\sin\frac{\pi p}{N}\leq\sum_{j\in S}\sin\frac{\pi j}{N}.
$$

The singleton $S=\{p\}$ attains equality for nonzero $p$, and $S=\varnothing$ attains equality for $p=0$. This proves the sector minimum and its sine-law difference from sector zero.

## Scope of the result

The graph-to-fermion map, diagonalization, and cyclic-sector minimization above are explicit algebraic derivations. Numerical graph comparisons through $N=8$ helped discover the map; no numerical extrapolation is used in the proof. Establishing that this graph is the mass-multiplication matrix of the fermionic gauged-WZW theory remains a separate obligation. Even that identification would leave the specified gauge Hamiltonian's continuum limit, infinite-volume limit, and positive nonzero mass-normalization coefficient to be established.
