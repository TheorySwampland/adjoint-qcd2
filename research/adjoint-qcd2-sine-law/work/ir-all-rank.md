# All-rank induced vacuum in the proposed infrared model

Status: a representation-theoretic result inside the conformal-embedding model, with a complete derivation below. It is not a proof of the regulated conjecture. The initially missing sectorwise minimum is addressed by the subsequent [strict-partition category argument](interpolation-category.md). The regulator-to-infrared bridge remains separate. Recorded 2026-10-29.

## Result

Let

$$
\mathcal C=\operatorname{Rep}(\widehat{\mathfrak{su}}(N)_N)
$$

and let $A\in\mathcal C$ be the connected commutative algebra obtained by restricting the vacuum of $\operatorname{Spin}(N^2-1)_1$. Write $\omega_p$ for the $p$th fundamental weight, with $\omega_0=0$. Then

$$
a_p:=\operatorname{Ind}_A(\omega_p)=\omega_p\otimes A
$$

is a simple $A$-module for every $N\ge2$ and $0\le p<N$. Its center grade is $p$.

In the proposed bosonic gauged-WZW TQFT, choose the sign of the normalized mass operator so that its value on $a_0=A$ is negative. The candidate vacuum $a_p$ has condensate

$$
q_{a_p}=-\cot\frac{\pi}{2N}+2\sin\frac{\pi p}{N}.
$$

Thus the sine values occur on actual simple candidate vacua at every rank. Induction alone does not prove that they minimize the mass perturbation within their grades; the subsequent strict-partition argument addresses that step.

## Source input

The branching condition and the NIM-rep eigenvector expression for condensates are taken from [Komargodski–Ohmori–Roumpedakis–Seifnashri, arXiv:2008.07567v2](https://arxiv.org/html/2008.07567v2), Appendix D and equations (6.13), (6.18). Their discussion following (6.50) leaves preservation of sectorwise minima under gauging open. The proof below extracts a weaker all-rank statement using those data.

## Simplicity proof

Frobenius reciprocity for the free-module functor gives

$$
\operatorname{End}_A(\omega_p\otimes A)
\cong
\operatorname{Hom}_{\mathcal C}(\omega_p^*\otimes\omega_p,A).
$$

The two fundamental representations each have affine level one. Their ordinary tensor-product constituents have level at most two, which is at most $N$, so no level truncation occurs. Therefore

$$
\omega_p^*\otimes\omega_p
=\bigoplus_{j=0}^{\min(p,N-p)}V_{\lambda_j},
\qquad
\lambda_j=\omega_j+\omega_{N-j},
$$

where $\lambda_0=0$ and, when $N=2j$, the expression means $2\omega_j$.

The vacuum-plus-vector branching criterion excludes an affine weight $[\lambda_0,\ldots,\lambda_{N-1}]$ if a consecutive sum of its shifted Dynkin labels equals $N$. For every constituent above with $j\ge2$,

$$
(\lambda_j)_0=N-2,
\qquad
(\lambda_j)_1=0.
$$

Consequently

$$
\big((\lambda_j)_0+1\big)+\big((\lambda_j)_1+1\big)=N.
$$

These constituents occur in neither the vacuum nor the vector branch, and in particular do not occur in $A$.

The remaining nontrivial constituent is $\lambda_1=\mathrm{adj}$. Its affine conformal weight is

$$
h_{\mathrm{adj}}=\frac{C_2(\mathrm{adj})}{N+N}=\frac12.
$$

It cannot occur in the integer-graded vacuum branch $A$. The tensor unit occurs once. Hence

$$
\dim\operatorname{End}_A(\omega_p\otimes A)=1,
$$

and semisimplicity proves the claim. For $N=2,3$, the tensor product has only $j=0,1$, so the same argument already covers the small-rank exceptions.

Every summand of $A$ has trivial $N$-ality: finite descendants of the affine vacuum are built from adjoint currents and therefore have trivial center charge. Thus induction preserves the grade of $\omega_p$.

## Condensate ratio

Let $n_\lambda$ be the NIM-rep matrix for fusion with $\lambda$, and let $\phi^\nu$ be its simultaneous eigenvector with

$$
n_\lambda\phi^\nu=\frac{S_{\lambda\nu}}{S_{0\nu}}\phi^\nu.
$$

Since $\operatorname{Ind}_A(\omega_p)$ is simple, the row of $n_{\omega_p}$ at $A$ has precisely one nonzero entry, equal to one, at $a_p$. Therefore

$$
\phi_{a_p}^{\nu}=\frac{S_{\omega_p\nu}}{S_{0\nu}}\phi_A^\nu.
$$

For the mass eigenvector $\nu=\mathrm{adj}$ and the Perron eigenvector $\nu=0$, division gives

$$
\frac{q_{a_p}}{q_A}
=\frac{S_{\omega_p,\mathrm{adj}}/S_{0,\mathrm{adj}}}
{S_{\omega_p,0}/S_{00}}
=\frac{\chi_{\mathrm{adj}}(t_{\omega_p})}{d_{\mathrm{adj}}}.
$$

Complex conjugation in the condensate convention does not alter this real ratio. At $N=3$, the adjoint exponent has multiplicity; the same eigenvalue identity holds separately for every vector in that joint eigenspace, including the physical mass component.

Set $\theta=\pi/(2N)$. The Weyl-character formula gives

$$
d_{\mathrm{adj}}=\cot^2\theta,
\qquad
\chi_{\mathrm{adj}}(t_{\omega_p})
=\cot^2\theta-2\cot\theta\sin\frac{\pi p}{N}.
$$

An elementary derivation uses $\chi_{\mathrm{adj}}=|\chi_{\mathrm{fund}}|^2-1$. Up to an irrelevant common phase, the vacuum fundamental character is the sum of $N$ consecutive vertices of a regular $2N$-gon:

$$
\sum_{j=0}^{N-1}e^{\pi i j/N}=1+i\cot\theta.
$$

For $\omega_p$, one replaces the vertex at $N-p$ by the vertex at $N$. The resulting sum is $i\cot\theta+e^{-\pi i p/N}$, whose squared modulus gives the displayed identity. Hence

$$
\frac{q_{a_p}}{q_A}
=1-2\tan\theta\sin\frac{\pi p}{N}.
$$

## Normalization

For $N\ne3$, the adjoint occurs once in the vector branch and nowhere else in the conformal embedding. Let $b_{r\lambda}$ denote the branching coefficient from extended primary $r$. The annulus at boundary $A$ gives $n_\lambda(A,A)=b_{0\lambda}$. Inverting its spectral decomposition and using modular covariance of branching gives

$$
|\phi_A^\nu|^2
=S_{0\nu}\sum_\lambda S_{\lambda\nu}^*b_{0\lambda}
=S_{0\nu}\sum_r S^{\mathrm{Spin}*}_{0r}b_{r\nu}.
$$

For $\nu=0$, only $r=0$ occurs; for $\nu=\mathrm{adj}$, only $r=\mathrm v$ occurs. The vector of $\operatorname{Spin}(N^2-1)_1$ has quantum dimension one, so $S^{\mathrm{Spin}}_{0\mathrm v}=S^{\mathrm{Spin}}_{00}$. Therefore

$$
|q_A|^2=\frac{S_{0,\mathrm{adj}}}{S_{00}}=d_{\mathrm{adj}}=\cot^2\theta.
$$

Choosing $q_A=-\cot\theta$ yields the result. At $N=3$, resolving the adjoint multiplicity by the extended vector sector gives $q_A=-\sqrt3=-\cot(\pi/6)$, consistent with the explicit mass component in the source. The sign choice here is a convention inside the infrared model; identifying it with the specified lattice positive-mass convention remains part of the continuum bridge.

## Inequality isolated by induction

Let $\mathcal V_p$ be the set of simple vacua of grade $p$. The exact additional infrared statement needed after the induction argument is

$$
q_a\ge-\cot\frac{\pi}{2N}+2\sin\frac{\pi p}{N}
\quad\text{for every }a\in\mathcal V_p.
$$

The induced candidates prove equality is attainable. They do not prove this inequality. In particular,

$$
\min_{a\in\mathcal V_p}q_a\le q_{a_p},
\qquad
\min_{a\in\mathcal V_0}q_a\le q_A
$$

cannot be subtracted to produce a tension bound. A sine upper bound on a tension difference would additionally require proving that $A$ minimizes the neutral sector.

For general $\lambda$, induction only determines a dimension-weighted average of the condensates of its simple summands. A bound on that average does not bound each summand. Normalizing the nonnegative matrices $n_\lambda$ by the Perron eigenvector turns the same statement into a Markov averaging identity; it does not repair the direction of the inequality. A proof needs additional information about the simple module, the local-operator algebra, or a positive decomposition of the mass operator.

## Global-form distinction in a later source

[Moore–Rabinovici–Singh, arXiv:2608.11308v2, §5.2.2](https://arxiv.org/html/2608.11308v2#S5.SS2.SSS2) studies faithful subgroup gauging by $H=\mathrm{SU}(N)/\Gamma$, with $\Gamma=\mathbb Z_N$ for odd $N$ and $\mathbb Z_{N/2}$ for even $N$. Equation (109) gives a smaller vacuum count than the unquotiented conformal-embedding construction; the stated count is four for $N=3$. The second version corrects the equality in the first version because of disconnected components of the quotient loop group. This is a different global gauge group from the specified SU(N) problem. Its reduced count must not be substituted for the SU(N) vacuum space. The source does not establish the required mass spectrum, and leaves the detailed algebra for larger rank for future work.

## Next step

The strongest direct target is the remaining inequality above. A proposed subset description of the fermionic condensates would imply it by a triangle inequality, but a count of $2^{N-1}$ vacua alone does not establish that description. A second possible route is to derive a positive mass-operator decomposition in the conformal-embedding module category, which could bound each simple module without reconstructing the entire NIM-rep.

### Boundary-scattering route

There is a useful connection with the one-particle reflection amplitude in Kondo boundary CFT. For a unitary boundary of the free adjoint-Majorana theory, diagonal SU(N) invariance makes the left-right two-point coefficient a scalar $r_a$. In the standard Ishibashi normalization, its ratio to the fully reflecting boundary is

$$
r_a=\frac{q_a}{\sqrt{d_{\mathrm{adj}}}}=\frac{q_a}{\cot\theta},
$$

up to the common sign convention. The coefficient can be interpreted as the matrix element of the boundary scattering operator between one-particle states. Unitarity then gives $|r_a|\le1$. The general relation between boundary overlaps and the single-fermion scattering amplitude is developed in [Affleck–Ludwig, Physical Review B 48 (1993) 7297](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.48.7297).

If every relevant Cardy boundary admits this unitary fermionic lift with the stated mass component, it follows that

$$
-\cot\theta\le q_a\le\cot\theta.
$$

This would establish that $A$ is a global minimum and would give the useful bound

$$
0\le\min_{a\in\mathcal V_p}q_a-q_A
\le2\sin\frac{\pi p}{N}.
$$

This paragraph is a conditional route, not part of the proved result: the correspondence must track GSO projection, boundary fermionization, and the adjoint multiplicity at $N=3$. Even after this step, the sharper sectorwise lower bound remains missing. A universal reflection bound alone cannot distinguish center grades.

## Hasse support lemma

This independent result constrains the mass multiplication matrix in the Neveu–Schwarz primary basis. It does not rely on assigning weights to the allowed edges.

The NS branching weights can be indexed by Young partitions $\lambda$ with height $h$, width $w$, and $h+w\le N$. The corresponding abelian ideal is

$$
I_\lambda=\{(i,j):1\le i\le h,\ N-\lambda_i+1\le j\le N\},
$$

and its root sum, in traceless finite-row coordinates, is

$$
r_\lambda=\sum_{(i,j)\in I_\lambda}(e_i-e_j)
=(\lambda_1,\ldots,\lambda_h,0^{N-h-w},-\lambda'_w,\ldots,-\lambda'_1).
$$

In particular,

$$
|\lambda|=\sum_i\max(r_{\lambda,i},0).
$$

The off-diagonal affine fusion coefficient $N_{\mathrm{adj},r}^{s}$ is one if $s-r$ is a root and zero otherwise. Here is a direct proof that includes the affine boundary. Write

$$
a_0=N-r_1+r_N,\qquad a_i=r_i-r_{i+1},\qquad \sum_{i=0}^{N-1}a_i=N.
$$

The fundamental Pieri rule transfers one unit from $a_{j-1}$ to $a_j$, with indices modulo $N$, provided $a_{j-1}>0$. On the traceless row vector this always changes $r$ by $e_j-N^{-1}\mathbf1$, including the cyclic step $j=N$. Antifundamental fusion similarly changes $r$ by $-e_k+N^{-1}\mathbf1$. Therefore every off-diagonal two-step displacement is precisely $e_j-e_k$.

For $j\ne k$, the root fixes the two-step path uniquely. If its first step were forbidden because $a_{j-1}=0$, that negative affine label could be restored by the second step only for $k=j$, which is the diagonal case. Hence every dominant integrable final weight differing by a root has one permitted path. Subtracting the identity in

$$
[\mathrm{adj}]=[\mathrm{fund}][\overline{\mathrm{fund}}]-[1]
$$

establishes the assertion.

The numerator vector fusion toggles the vacuum/vector NS branch, so the mass coefficient requires $|\lambda|$ and $|\mu|$ to have opposite parity. A root displacement changes $\sum_i\max(r_i,0)$ by at most one. Opposite parity therefore forces $|\mu|-|\lambda|=\pm1$. If it is $+1$, exactly one positive row length increases and none decreases, so $\mu$ is $\lambda$ with one box added; the $-1$ case reverses this operation. Conversely, adding one box changes the root sum by the associated positive root.

It follows that the allowed mass channels are precisely the edges of the Hasse graph of these partitions, with affine fusion multiplicity one. Actual local mass multiplication has support contained in this graph. Fusion multiplicity one alone does not make its nonzero OPE coefficient equal to one; that requires an additional argument.
