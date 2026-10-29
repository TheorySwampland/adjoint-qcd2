# All-rank infrared condensate from the conformal-embedding category

Status: new conditional infrared result, 2026-10-29; not independently reviewed. The category calculation below closes the all-rank vacuum-minimization step **within the assumed infrared/Cardy description**. It does not establish the continuum or thermodynamic limits of the prescribed Hamiltonian. Those obligations remain as described in [regulator-limit.md](regulator-limit.md).

The sector labels below use the category's unit vacuum as their origin. The subsequent [source-convention calculation](sector-convention.md) finds a shift by $N/2$ at even rank between the positive-heavy-mass origin and the input's bare link-zero label. The category spectrum is unchanged, but its positive sine differences must not be assigned directly to the input's fixed reference without that conversion.

## Source and input

Two primary mathematical papers treat precisely the embedding relevant here:

* Cain Edie-Michell and Noah Snyder, [Interpolation categories for Conformal Embeddings, arXiv:2503.13641v2](https://arxiv.org/html/2503.13641v2), revised 2026-09-02; published as [Proc. London Math. Soc. 133 (2026), e70213](https://doi.org/10.1112/plms.70213). Theorem 1.5 identifies their diagram category with the category $\mathcal C_A$ for the embedding $\mathrm{SU}(N)_N\subset\mathrm{Spin}(N^2-1)_1$. Theorem 3.8 describes the vacuum/vector branching objects $A,B$ through abelian ideals.
* Cain Edie-Michell and Hans Wenzl, [Hecke-Clifford algebras at roots of unity and conformal embeddings, arXiv:2504.07201v1](https://arxiv.org/html/2504.07201v1). Theorem 4.16 and Corollary 4.17 give the simple objects, fundamental fusion, and fermion action used below. The detailed theorem is stated for $N\geq4$; $N=2,3$ are separately covered by their familiar small categories.

The second paper supplies a direct route using its exact fundamental fusion matrix and isolates the adjoint eigenvector by a double commutator. The complementary Hasse-graph route and its local character identity are recorded in [neighbor-character.md](neighbor-character.md).

The physical input is the usual Cardy formula: the mass condensate in a vacuum is proportional to the ratio of the adjoint/vector column of the boundary diagonalization matrix to its identity column. This is the same mass identification used in the low-rank infrared calculation; see [ir-all-rank.md](ir-all-rank.md). No new claim about the ultraviolet-to-infrared identification is made here.

## Exact fusion matrix

Let $n=N-1$, $\theta=\pi/(2N)$, and label strict partitions by their set of parts $S\subset\{1,\ldots,n\}$. The category $\mathcal C_A$ has one simple object for odd $|S|$, and two objects $(S,\pm)$ for even $|S|$. Its local fermion $g$ fixes the former and exchanges the latter. The flux grading is

$$
p(S)=\sum_{j\in S}j\pmod N.
$$

The grading follows also from the proof of Theorem 4.16: the object labeled by $S$ occurs in a tensor power of the fundamental of degree $\sum_{j\in S}j$ modulo $N$.

On the $g$-invariant subspace, use the unit vector $|S\rangle$ for odd $|S|$ and $(|S,+\rangle+|S,-\rangle)/\sqrt2$ for even $|S|$. Fundamental fusion then acts by the following matrix, up to transpose depending on the matrix convention:

$$
T=2\sum_{j=1}^{n-1}\sigma_j^-\sigma_{j+1}^+
+\sqrt2\,\sigma_1^+
+\sqrt2\,\sigma_n^-.
\tag{1}
$$

Here $\sigma_j^+$ inserts $j$ into the subset and $\sigma_j^-$ removes it, with the operation zero when forbidden. The first term moves an occupied part $j$ to the unoccupied part $j+1$. The boundary terms insert $1$ or remove $N-1$. These are precisely the generic and restricted edges of Definition 3.1 of the second paper. The coefficient $2$ for an edge preserving the number of parts and $\sqrt2$ for an edge changing it follow from its fusion multiplicities and the normalized folding above. The $g$-antisymmetric subspace is killed by fundamental fusion and is not used here.

For clarity, these are matrices of a finite fusion category, not a spatial Hamiltonian lattice or a numerical regulator approximation.

Let $w$ be the positive dimension vector on this folded space. Its eigenvalue is the quantum dimension of the fundamental:

$$
Tw=T^\dagger w=d\,w,
\qquad d=\csc\theta.
\tag{2}
$$

One can use the explicit dimension formula if desired. Up to a common scalar,

$$
w_S=2^{-|S|/2}q_S,
\qquad
q_S=\prod_{j\in S}q_j
\prod_{\substack{j,k\in S\\j>k}}
\frac{\sin((j-k)\theta)}{\sin((j+k)\theta)},
\qquad
q_j=\prod_{r=1}^j\frac{\cos((r-1)\theta)}{\sin(r\theta)}.
\tag{3}
$$

All factors are positive for the stated range. Formula (3) is not needed in the proof below beyond positivity and (2).

## Double-commutator identity

Define the occupation projector $n_j=\sigma_j^+\sigma_j^-$ and the diagonal operator

$$
D=-\cot\theta+\sum_{j=1}^{n}h_j n_j,
\qquad h_j=2\sin(2j\theta),
\qquad \delta=4\sin\theta.
\tag{4}
$$

Then the exact identity is

$$
[T^\dagger,[T,D]]=\delta^2D.
\tag{5}
$$

Here is a direct calculation. Put $e_j=\sigma_j^-\sigma_{j+1}^+$. The commutators needed are

$$
[e_j^\dagger,e_j]=n_j-n_{j+1},
\qquad
[e_j,D]=(h_j-h_{j+1})e_j,
$$

$$
[\sigma_1^+,D]=-h_1\sigma_1^+,
\qquad
[\sigma_n^-,D]=h_n\sigma_n^-.
$$

All mixed commutators contributing to (5) vanish: disjoint terms commute, and neighboring terms contain the same raising or lowering operator at their common site. Consequently

$$
[T^\dagger,[T,D]]
=4\sum_{j=1}^{n-1}(h_j-h_{j+1})(n_j-n_{j+1})
-2h_1(1-2n_1)+2h_n(2n_n-1).
$$

Set $h_0=h_N=0$. The coefficient of $n_j$ is

$$
4(2h_j-h_{j-1}-h_{j+1})=16\sin^2\theta\,h_j.
$$

The constant is $-2(h_1+h_n)=-8\sin(2\theta)=-16\sin^2\theta\cot\theta$. This proves (5). The same calculation with $D$ omitted gives

$$
[T^\dagger,T]
=4\sum_{j=1}^{n-1}(n_j-n_{j+1})+2(1-2n_1)+2(2n_n-1)=0.
\tag{6}
$$

Thus $T$ is normal, directly from its explicit formula.

Applying (5) to $w$ and using (2) gives

$$
(T^\dagger-d)(T-d)Dw=\delta^2Dw.
\tag{7}
$$

Normality implies that $Dw$ is supported only on eigenvalues $z$ satisfying $|z-d|=\delta$. The remaining step is to identify this spectral circle.

## Unique adjoint eigenvalue on the circle

In the NS subspace the fundamental-fusion eigenvalues have the standard modular form

$$
z_\lambda=\frac{S_{\square\lambda}}{S_{0\lambda}}
=\sum_{i=1}^{N}\exp\!\left[\frac{\pi i}{N}(\lambda_i+\rho_i)\right],
\qquad \rho_i=\frac{N+1-2i}{2},
\tag{8}
$$

where $\lambda$ runs over the summands of $A\oplus B$. The sign in the exponential can be reversed without affecting the argument. Every such weight is a sum of roots, so $\lambda_i\in\mathbb Z$ and $\sum_i\lambda_i=0$. Integrability implies that the $N$ selected points in (8) are distinct points of one fixed regular $2N$-gon: the ordered numbers $\lambda_i+\rho_i$ have total spread at most $2N-1$.

For $\lambda=0$, the selected points are exactly the $N$ points in the right half-plane. Each has real part at least $\sin\theta$, every unused point has real part at most $-\sin\theta$, and their sum is $d=\csc\theta$.

The product of the $N$ selected points is $1$ for every root-lattice weight, because the exponents sum to zero. A different allowed set therefore cannot be obtained from the vacuum set by exchanging only one point: equality of products would force the removed and inserted points to be identical. Any genuinely different set exchanges at least two points. It follows that

$$
d-\operatorname{Re}z_\lambda\geq4\sin\theta=\delta,
\qquad \lambda\ne0.
\tag{9}
$$

Equality is possible only by removing the two extreme right-half-plane points with angles $\pm(N-1)\theta$ and inserting the two adjacent left-half-plane points with angles $\pm(N+1)\theta$. This is exactly the adjoint weight, and

$$
z_{\mathrm{adj}}=d-4\sin\theta=d-\delta.
\tag{10}
$$

The shifted integrable alcove labels conjugacy classes injectively, so this root set has no second integrable-weight label. If $|z_\lambda-d|=\delta$, (9) also forces the imaginary part to vanish and equality in the real-part bound. Thus (10) is the only eigenvalue on the spectral circle in (7).

The adjoint occurs once in the NS branching space: in Theorem 3.8 of the first paper it is the one-box term of $B$. Additional spinor copies at small rank lie outside the $g$-invariant NS space. Combining (7)–(10) therefore proves

$$
T(Dw)=(\csc\theta-4\sin\theta)Dw,
$$

and $Dw$ is, up to one overall scalar, the adjoint/vector column of the boundary diagonalization matrix.

## Condensate and minimum

The ratio to the identity column is consequently

$$
u(S)=\frac{(Dw)_S}{w_S}
=-\cot\!\left(\frac{\pi}{2N}\right)
+2\sum_{j\in S}\sin\!\left(\frac{\pi j}{N}\right).
\tag{11}
$$

Both members of an even-length $\pm$ pair have this same ratio. An overall nonzero mass-operator matching coefficient remains external to the category calculation. Taking its positive orientation to agree with the usual positive-mass convention, the empty subset minimizes the condensate globally.

For sector $p$, put $\zeta=e^{2\pi i/N}$. Telescoping a product gives, for any ordering of a subset $S$,

$$
\left|1-\zeta^{\sum_{j\in S}j}\right|
\leq\sum_{j\in S}|1-\zeta^j|.
$$

Thus

$$
\sum_{j\in S}\sin\!\left(\frac{\pi j}{N}\right)
\geq\sin\!\left(\frac{\pi p}{N}\right),
\qquad \sum_{j\in S}j\equiv p\pmod N.
$$

The singleton $S=\{p\}$ attains equality for $1\leq p<N$, and the empty set attains the minimum in sector zero. Therefore

$$
\min_{p(S)=p}u(S)-\min_{p(S)=0}u(S)
=2\sin\!\left(\frac{\pi p}{N}\right).
\tag{12}
$$

This is the desired all-rank sine profile of the first mass response in the assumed infrared model. The same elementary minimization is recorded independently in [subset-spectrum.md](subset-spectrum.md).

## Scope and next obligation

The new result supplies the missing global minimization over all category vacua, not merely the values in the $N$ induced antisymmetric-representation vacua. It uses the exact category of the correct level-$N$ embedding and does not import the different level-$N\pm2$ family studied by Liu.

For $N\geq4$ the category input is covered by the detailed theorem cited above. At $N=2$ the folded Ising matrix is $\sqrt2\,\sigma_x$, and (4)–(12) hold directly. At $N=3$ the four-state folded matrix is (1) with $n=2$; its adjoint eigenvalue is zero and the same calculation applies. These agree with the established low-rank infrared results.

The regulated proposition still requires a proof that its continuum limits exist, that their infrared mass operator has the stated nonzero matching coefficient with the fixed sign convention, and that the thermodynamic ground-energy response equals the selected infrared minimum. The finite category calculation alone supplies none of these spectral-limit statements.

An exploratory arithmetic check evaluated the two eigenvector identities using the explicit dimension formula for every subset at $4\leq N\leq10$ with 50-digit arithmetic; the residual was below $3\times10^{-46}$. This was only a diagnostic during discovery. Equations (5)–(10) give the analytic proof and do not depend on that check.
