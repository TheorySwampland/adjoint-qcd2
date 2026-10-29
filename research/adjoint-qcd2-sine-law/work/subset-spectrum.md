# Subset spectrum and the abelian ideal graph

The all-rank condensate spectrum may have a simple description by subsets of $\{1,\ldots,N-1\}$. The center grading of this description is established within the proposed fermionic TQFT. Its identification with the mass operator remains conjectural. A stronger concrete lead is the adjacency operator of the Hasse graph of abelian Borel ideals of $\mathfrak{sl}_N$: its full joint spectrum with the center rotation has an [explicit all-rank derivation](hasse-spectrum.md). This is a result for a finite representation-theoretic graph, not for the regulated QCD Hamiltonian. The new derivation has not undergone independent review.

## Candidate spectrum

For a subset $S\subseteq\{1,\ldots,N-1\}$ define

$$
p(S)=\sum_{j\in S}j\pmod N,
\qquad
q(S)=\kappa_N\left(2\sum_{j\in S}\sin\frac{\pi j}{N}-\cot\frac{\pi}{2N}\right),
\qquad \kappa_N>0.
$$

The candidate says that the joint eigenvalues of the center generator and the infrared mass operator are $(e^{2\pi i p(S)/N},q(S))$. The identity $\sum_{j=1}^{N-1}\sin(\pi j/N)=\cot(\pi/2N)$ expresses this as a signed sum of $N-1$ independent positive weights. This is a new working hypothesis, stronger than the string-tension conjecture: it predicts every condensate, including excited vacua in each universe.

## Conditional all rank minimum

If the candidate joint spectrum holds, the minimization is elementary and does not need an asymptotic approximation. Put $z=e^{2\pi i/N}$. For $S=\{j_1,\ldots,j_k\}$ the telescoping identity

$$
1-z^{j_1+\cdots+j_k}
=\sum_{r=1}^k z^{j_1+\cdots+j_{r-1}}(1-z^{j_r})
$$

and the triangle inequality give

$$
\sin\frac{\pi p(S)}{N}
\leq\sum_{j\in S}\sin\frac{\pi j}{N}.
$$

The empty set minimizes sector zero. For $p\neq0$, the singleton $\{p\}$ attains the lower bound. Consequently

$$
\min_{p(S)=p}q(S)-\min_{p(S)=0}q(S)
=2\kappa_N\sin\frac{\pi p}{N}.
$$

This is a complete mathematical implication from the candidate spectrum. It does not establish that spectrum or the continuum and thermodynamic limits in the question.

## Exact center character

Let $V$ be the $(N-1)$-dimensional representation of $\mathbb Z_N$ with eigenvalues $z,z^2,\ldots,z^{N-1}$. The subset basis is the natural eigenbasis of $\Lambda^\bullet V$. If $z^r$ has order $d$, its character is

$$
\operatorname{Tr}_{\Lambda^\bullet V}(z^r)
=\prod_{j=1}^{N-1}(1+z^{rj})
=\begin{cases}
0,&d\text{ even},\\
2^{N/d-1},&d\text{ odd}.
\end{cases}
$$

To prove this, include $j=0$ in the product and divide by two. The $d$ distinct $d$th roots occur $N/d$ times, and their product $\prod_{j=0}^{d-1}(1+e^{2\pi i j/d})$ equals $1-(-1)^d$.

The TQFT center action permutes the affine branching weights by cyclic rotation. The fixed-point/orbit count in [Komargodski et al., Appendix D](https://arxiv.org/html/2008.07567v2#A4) gives the same character: a fixed weight repeats a block $d$ times; an even repetition is forbidden by the branching condition, and an odd repetition reduces to a rank $N/d$ branching problem with $2^{N/d-1}$ solutions. Therefore the two representations of $\mathbb Z_N$ are isomorphic for every $N$. This proves that a center-graded subset labeling exists; it supplies no preferred mass eigenbasis.

The multiplicity of sector $p$ can be written

$$
C_N(p)=\frac1N\sum_{\substack{d\mid N\\d\text{ odd}}}2^{N/d-1}c_d(p),
$$

where $c_d(p)=\sum_{1\leq a\leq d,\,(a,d)=1}e^{-2\pi i ap/d}$ is the Ramanujan sum. For example, at $N=6$ this gives six states in sectors zero and three, and five in each remaining sector.

## Symmetry of the candidate

The map $S\mapsto\{N-j:j\in S\}$ reverses $p$ and preserves $q$. Complementing $S$ reverses $q$ and sends $p$ to $N(N-1)/2-p$. Composing these two maps reverses $q$ and shifts $p$ by zero for odd $N$, or by $N/2$ for even $N$. Thus the candidate satisfies charge conjugation and the chiral-center anomaly.

These conditions alone cannot fix the sine weights. Replacing $\sin(\pi j/N)$ by arbitrary positive weights $w_j=w_{N-j}$ preserves both transformations. The dynamical input is therefore essential.

## Hasse graph construction

Define $\mathcal P_N$ to be the set of partitions $\lambda$ with $\lambda_1+\ell(\lambda)\leq N$, including the empty partition. Associate the abelian ideal

$$
I_\lambda=\{e_i-e_j:1\leq i\leq\ell(\lambda),\quad N-\lambda_i+1\leq j\leq N\}.
$$

An upper-right Ferrers diagram is an ideal of the positive-root Borel. The inequality ensures that no column index is a row index, so no pair of roots adds to a root; hence the ideal is abelian. Conversely, any abelian upper ideal has this form. The graph has vertex set $\mathcal P_N$ and adjacency $A_{\lambda\mu}=1$ when the diagrams differ by exactly one box. It has $2^{N-1}$ vertices.

For the center rotation, compute $r_\lambda=\sum_{\alpha\in I_\lambda}\alpha$ in the standard $N$-coordinate realization. Its affine Dynkin label at level $N$ is

$$
a(\lambda)=(N-r_1+r_N,r_1-r_2,\ldots,r_{N-1}-r_N).
$$

Cyclic rotation of this tuple defines a permutation $R$ of the graph vertices, commuting with $A$. This is the Suter rotation. The physical positive-mass candidate is $-\kappa_N A$, so its lowest Perron eigenvector belongs to center sector zero.

The exact graph correspondence and its symmetry are connected to [Suter, Abelian ideals in a Borel subalgebra of a complex simple Lie algebra](https://arxiv.org/abs/math/0210463). The conjectural mass identification is independent of that mathematical graph construction.

## Evidence from the joint graph spectrum

The script [subset-spectrum.py](subset-spectrum.py) constructs the partitions, the adjacency matrix, and the rotation directly. It Fourier transforms each rotation orbit to obtain the sector matrices. For every $2\leq N\leq8$, every eigenvalue of $-A$ in sector $p$ agrees with the candidate $q(S)$ with $\kappa_N=1$ and $p(S)=p$, with maximum floating-point error below $4\times10^{-15}$.

Exact characteristic polynomials provide algebraic evidence independent of floating-point degeneracies. Writing the spectral variable as $x$:

$$
\begin{aligned}
P_2(x)&=x^2-1,\\
P_3(x)&=x^2(x^2-3),\\
P_4(x)&=(x^2-1)^2(x^2-2x-1)(x^2+2x-1),\\
P_5(x)&=x^4(x^4-10x^2+5)(x^4-5x^2+5)^2.
\end{aligned}
$$

The script also computes $P_6$ exactly. These are identities for the graph matrices, not results for the QCD Hamiltonian.

The $N=3$ graph is the three-leaf star, with spectrum $-\sqrt3,0,0,\sqrt3$. At $N=4$ its center-graded spectrum reproduces the condensates in [the 2026 Hamiltonian study, equation (4.2)](https://arxiv.org/html/2601.16262v1#S4.SS1). The $N=5$ spectrum matches the condensate values of the 2020 calculation after the common normalization $\kappa_5=2\tan(\pi/10)$. Fermionization must be applied when comparing multiplicities with the bosonic table.

## Physical operator identification

[Delmastro and Gomis, RG flows in 2d QCD, section 2.4, equation (2.67)](https://arxiv.org/abs/2211.09036) describe the surviving adjoint-QCD operators by Schur polynomials $s_\lambda(U)$, with $U=\psi_L\psi_R$ and precisely $\lambda\in\mathcal P_N$. The mass operator corresponds to $s_{(1)}(U)=\operatorname{tr}U$. This supplies a reason to consider the Hasse graph: the ordinary Schur Pieri rule multiplies by $s_{(1)}$ by adding one box.

The missing statement is that the topological mass multiplication operator, in a suitable normalized primary basis, is a common scalar times the undirected adjacency $A$. The upward Pieri rule by itself proves neither this statement nor the coefficients of the downward terms. An RG map of individual operators need not preserve coincident normal products. For example, the ultraviolet normal product can be nilpotent after imposing gauge-current relations, while the infrared TQFT algebra is semisimple. Contact terms and operator normalization matter.

Thus the next useful physical calculation is the mass-primary three-point coefficient for a general cover $\lambda\lessdot\mu$, together with proof that no non-cover couplings survive. A constant edge coefficient and Hermiticity would identify the graph; a varying coefficient or extra edge would falsify that specific graph hypothesis without falsifying the original sine-law conjecture.

## Further route

The graph spectrum has a free-fermion derivation. [The graph theorem](hasse-spectrum.md) maps Frobenius coordinates to even subsets of $N$ sites and identifies adjacency with path hopping plus endpoint pair creation. A zero mode enforces fermion parity without restricting the other $N-1$ occupations. Tracking the Suter rotation gives the subset center charge. A pure cyclic pair-creation model was an unsuccessful intermediate guess: at $N=4$ it produces isolated alternating configurations that are absent from the Hasse graph.

Status on 2026-10-29: the subset-to-minimum implication and center-character identity are proved here; the all-rank joint graph spectrum is derived in the linked graph theorem; the physical mass-operator identification remains open. None of these results controls the regulator limits required in the input question.

## Constraint on a weighted graph

The mass-primary OPE route can be sharpened before computing any higher-rank condensate. Write $d_I$ for the quantum dimension of the integrable highest weight $r_I$ in $\mathrm{SU}(N)_N$:

$$
d_I=\prod_{1\leq i<j\leq N}
\frac{\sin\bigl(\pi(r_i-r_j+j-i)/(2N)\bigr)}{\sin\bigl(\pi(j-i)/(2N)\bigr)}.
$$

The vector $x_0(I)=\sqrt{d_I}$ is the Perron eigenvector of the candidate adjacency. Suppose only that a putative mass matrix has Hasse support, is real symmetric, commutes with $R$ and transposition, and has this Perron eigenpair with eigenvalue $\cot(\pi/2N)$. The linear constraints on its edge coefficients have the following numerically determined nullities:

| $N$ | Edge orbit count | Nullity with the Perron eigenpair | Nullity with every $x_p$ below |
| --- | --- | --- | --- |
| 2 | 1 | 0 | 0 |
| 3 | 1 | 0 | 0 |
| 4 | 2 | 0 | 0 |
| 5 | 3 | 0 | 0 |
| 6 | 6 | 1 | 0 |
| 7 | 10 | 2 | 0 |
| 8 | 20 | 8 | 0 |
| 9 | 36 | 14 | 0 |

Thus the simplest symmetry and Perron constraints cease to determine the graph exactly at $N=6$. This is a warning against extrapolating low-rank uniqueness.

Additional candidate eigenvectors come from fundamental antisymmetric characters:

$$
x_p(I)=\sqrt{d_I}\,\chi_{\omega_p}\!\left(\exp\left[-\frac{\pi i}{N}(r_I+\rho)\right]\right),
\qquad p=0,\ldots,N-1.
$$

Direct calculation through $N=9$ gives

$$
A x_p=\left(\cot\frac{\pi}{2N}-2\sin\frac{\pi p}{N}\right)x_p.
$$

Requiring all these eigenpairs eliminates the observed edge-weight freedom. The computation is in [hasse-weight.py](hasse-weight.py). The physical justification of the eigenpairs is being developed in the separate infrared route; the displayed computation only checks their compatibility with the graph.

### Support lemma

For the abelian ideal $I_\lambda$, the positive entries of $r_I$ are exactly the row lengths $\lambda_i$, and its negative entries are minus the column heights. The nonzero row and column index sets are disjoint. Consequently $|I|=\sum_i\max(r_i,0)$.

If two such weights satisfy $r_J-r_I=e_a-e_b$ and $|J|-|I|=1$, their positive parts differ by adding exactly one to a single row length. Indeed, the increment at $a$ contributes at most one to the sum of positive parts, and the decrement at $b$ contributes zero or minus one. A total increment of one forces the former contribution to be one and the latter zero. Therefore $\lambda_J$ is obtained from $\lambda_I$ by adding one box. This proves a useful combinatorial criterion for Hasse support.

The proposed application is that a mass OPE channel must occur in the adjoint affine fusion product, and numerator-vector fusion reverses the parity of $|I|$. The quasi-minuscule adjoint rule restricts nontrivial highest-weight differences to roots. Together with $C_2(r_I)=N|I|$ and the affine-alcove bound on $r_I+\rho$, this would force $|J|-|I|=\pm1$ and hence a Hasse edge. These fusion-to-OPE premises still need to be stated precisely in the physical argument.

### Local character independence

There is an all-rank route to uniqueness that avoids the orbit-count calculation. Let $z_i=\exp[-\pi i(r_i+\rho_i)/N]$ and $P_I(u)=\prod_i(1+u z_i)$. Its coefficients are $\chi_{\omega_p}(z)$. Across an upward Hasse edge $J=I\cup\{e_a-e_b\}$, the identity $C_2(r_J)-C_2(r_I)=N$ gives $(r_I+\rho)_a-(r_I+\rho)_b=N-1$. The two affected roots of $P_I$ are replaced by their negatives, in reversed order. Hence

$$
P_J(u)-P_I(u)=-2u(z_a+z_b)\frac{P_I(u)}{(1+u z_a)(1+u z_b)}.
$$

A proposed dependence $\sum_{J\sim I}c_J P_J=0$ first gives $\sum_Jc_J=0$. Partial fractions then give incidence equations on the graph of pairs with ratio $-e^{\pm\pi i/N}$. The possible pair graph is a subgraph of a cyclic orbit of step $N-1$ on $2N$ points. For even $N$ that orbit has length $2N$, so a set of only $N$ points cannot contain a cycle. For odd $N$ the only possible full cycle has odd length $N$, and its one-dimensional circulation is removed by $\sum c_J=0$. This is the working proof of independence; the orientation and residue normalization should be checked when integrating it into the all-rank physical argument.
