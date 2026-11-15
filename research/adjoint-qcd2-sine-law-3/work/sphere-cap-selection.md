# Sphere zero modes and the mass cap channel

Date: 2026-11-15. Status: an all-rank smooth-background result and a restriction on the proposed cap comparison, awaiting independent review. On a sphere with center flux $b$, the minimum adjoint zero-mode count is $b(N-b)$ doublets. A disk flux cap with one mass insertion therefore has no vacuum boundary component for $N>2$. Its affine channel is different from the ordinary cap's channel, so a positive operator comparison on the entire fermion boundary space is impossible. The remaining primitive-flux strategy must control the actual torus exterior's return into that different channel. No statement about the bulk mass coefficient follows from this obstruction alone.

## Exact sphere kernel

Fix $0\leq b<N$. Lift a smooth PSU($N$) bundle over $X=\mathbb P^1$ to a rank-$N$ unitary bundle $E$ of degree $b$. Such a lift exists on a surface, and changing it by tensoring a line bundle leaves $\operatorname{End}_0 E$ unchanged. The connection defines a holomorphic structure on $E$. The sphere has the unique spin line $S=\mathcal O(-1)$, so the number of adjoint Dirac zero-mode doublets is

$$
n_A=h^0\bigl(X,\operatorname{End}_0E\otimes\mathcal O(-1)\bigr).
\tag{1}
$$

The two chiral complex kernel dimensions coincide by Serre duality and the trace pairing. The real Majorana kernel has dimension $2n_A$, in the convention of [torus-kernel-multiplicity.md](torus-kernel-multiplicity.md).

[Grothendieck's splitting theorem, Theorem 2.1 and its corollary](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-25.pdf), gives

$$
E\simeq\bigoplus_{i=1}^N\mathcal O(a_i),
\qquad a_i\in\mathbb Z,\qquad\sum_i a_i=b.
\tag{2}
$$

Since $h^0(\mathcal O(k))=\max(k+1,0)$ and $h^0(\mathcal O(-1))=0$, removing the scalar endomorphism changes no section count. Therefore

$$
\boxed{\qquad
n_A=\sum_{i,j}\max(a_i-a_j,0)
=\sum_{i<j}|a_i-a_j|.
\qquad}
\tag{3}
$$

This is an identity for every smooth connection, not a calculation confined to an Abelian saddle. The holomorphic splitting need not be a unitary splitting of its given connection.

The minimum of (3), subject to (2), is elementary. If the largest and smallest integers differ by at least two, decrease the largest by one and increase the smallest by one. Their mutual contribution decreases by two; the total contribution involving any third integer does not increase. This operation strictly decreases (3), preserves the sum, and eventually leaves integers differing by at most one. Since $0\leq b<N$, the minimizing list contains $b$ ones and $N-b$ zeros. Hence

$$
\boxed{\qquad
\min_A n_A=b(N-b).
\qquad}
\tag{4}
$$

The split bundle $\mathcal O(1)^{\oplus b}\oplus\mathcal O^{\oplus(N-b)}$, with any smooth Hermitian metric and its Chern connection, attains the bound. Conversely equality forces this splitting, up to a common line-bundle tensor if a different degree representative is chosen. The integer balancing argument proves the result at every rank without enumeration.

## Mass insertion order

Let $D_A$ be the real skew Majorana operator, with the spin complex structure $J$, and let $W_1,\ldots,W_p$ be smooth local scalar-mass profiles. A spectral window containing its kernel has at least $2b(N-b)$ real null directions. Each perturbation bilinear can saturate at most two of them. Thus

$$
\boxed{\quad
\left.\partial_{m_1}\cdots\partial_{m_p}
\operatorname{Pf}\!\left(D_A-J\sum_{\ell=1}^p m_\ell W_\ell\right)
\right|_{m_1=\cdots=m_p=0}=0,
\qquad p<b(N-b).
\quad}
\tag{5}
$$

The invertible spectral complement and a regular local renormalization factor cannot lower this vanishing order. The profiles need not be nonnegative for (5). At a minimizing connection, a constant positive mass saturates all the zero modes at order $b(N-b)$; its leading coefficient is nonzero after a nonzero normalization of the determinant line.

For a matched norm-resolvent limit of smooth connections in this fixed component, with compact limiting resolvent, the kernel lower bound survives by the same finite spectral-projection argument as on the torus. No rough sphere gauge law is constructed or required for the smooth statement here.

The genus distinction is material. For primitive flux and a nontrivial spin structure, the torus minimum is one doublet at even rank. The sphere minimum in the same flux is $N-1$. A local construction tested only against a vacuum exterior closes to a sphere and retains the latter restriction. The torus's additional return channel cannot be removed from a linear-cofactor comparison.

## Affine boundary channel

The same obstruction has an exact boundary formulation in the smooth current-coupled free-fermion theory used by [spin-source-sewing.md](spin-source-sewing.md). A contractible disk has bounding, or NS, spin on its boundary. Denote the irreducible chiral SU($N$)$_N$ current module of label $\lambda$ by $\mathcal V_\lambda$.

The empty disk starts in the fermion vacuum, which lies in $\mathcal V_0$. Arbitrary smooth gauge-current couplings and radial free evolution act within that module. Thus every ordinary chiral cap vector satisfies

$$
a_0(A_{\rm cap})\in\mathcal V_0.
\tag{6}
$$

A single chiral fermion is the affine adjoint primary. Starting from the vacuum module it produces only $\mathcal V_{\rm adj}$; current evolution before and after the insertion does not change this label. The actual winding-$b$ boundary transformation acts by simple-current spectral flow. With one choice of clutching orientation, the resulting inserted cap satisfies

$$
\boxed{\qquad
a_{b,z,a}(A_{\rm cap})\in\mathcal V_{J^b\star\mathrm{adj}}.
\qquad}
\tag{7}
$$

Here $z$ and $a$ label the insertion position and its color component. Reversing the clutching convention replaces $b$ by $-b$ and changes none of the conclusions. The represented winding lift and its parity are retained; this statement concerns its action on current modules and introduces no freely chosen center phase. The nonchiral scalar-mass cofactor pairs the corresponding two chiral inserted amplitudes.

Since $J^b$ is invertible, $J^b\star\mathrm{adj}=0$ would require the adjoint itself to be a simple current. At level $N$,

$$
d_{\rm adj}=d_{\omega_1}^2-1
=\cot^2\frac{\pi}{2N}>1\qquad(N>2).
\tag{8}
$$

Thus the module in (7) is inequivalent and orthogonal to the one in (6) for every nonzero $b$ when $N>2$. This support statement is unaffected by cap integration or positive scalar subtraction. It also explains why a parity-even cap state need not belong to the current vacuum module: the full free-fermion vacuum representation contains additional current branches.

For completeness, the vacuum return needs precisely $b(N-b)$ chiral primary insertions. A return requires that the fusion product of the adjoint insertions contain $J^{-b}$. The finite highest weight of $J^b$ is $N\omega_b$. In the standard $N$-coordinate realization, the sum of its first $b$ coordinates is $b(N-b)$, whereas any adjoint weight contributes at most one to that sum. The conformal-block coupling is a subspace of the corresponding finite Lie-algebra invariant space; it therefore vanishes with fewer than $b(N-b)$ adjoints. For the conjugate simple current use $N-b$, giving the same bound.

The bound is attained in the free-fermion extension. The product of the $b(N-b)$ creation modes associated to the crossing roots $e_i-e_j$, $i\leq b<j$, is nonzero, has highest finite weight $N\omega_b$, and has grade $b(N-b)/2$. These roots commute, so positive affine current modes annihilate the product; its grade is exactly the Sugawara weight of $J^b$. It is the required affine highest vector. This identifies the same threshold as (4), without appealing to a proposed infrared vacuum theory.

## What cap domination cannot assert

Suppose the inverse-free chiral sewing in [odd-flux-cofactor.md](odd-flux-cofactor.md) has been realized in this physical boundary space. Define its cap Grams by

$$
Q_0=\int|a_0\rangle\langle a_0|\,d\mu_0,
\qquad
Q_b^{(1)}=\int\sum_{z,a}|a_{b,z,a}\rangle\langle a_{b,z,a}|\,d\mu_b,
\tag{9}
$$

with the appropriate positive insertion-profile integral in place of the schematic sum. Write $P_0,P_{b\mathrm{adj}}$ for the two module projections. Equations (6)–(8) give

$$
Q_0=P_0Q_0P_0,
\qquad Q_b^{(1)}=P_{b\mathrm{adj}}Q_b^{(1)}P_{b\mathrm{adj}},
\qquad P_0P_{b\mathrm{adj}}=0\quad(N>2).
\tag{10}
$$

Whenever $Q_0\ne0$, no $c>0$ can satisfy

$$
Q_b^{(1)}\geq cQ_0
\tag{11}
$$

on the whole boundary Hilbert space, or on any test space containing a vector in $\mathcal V_0$ with nonzero ordinary cap pairing. Testing (11) on that vector gives zero on the left and a positive value on the right. The smooth ordinary vacuum cap supplies such a test. Equivalently, gluing this vacuum exterior to the inserted flux cap produces the sphere amplitude in (5), whose linear coefficient vanishes for $N>2$.

This rules out a universal local operator comparison. The earlier proposal already allowed restricting the comparison to the cone of *actual torus exterior* Grams. Such a restriction is now essential, not merely a technical weakening. It must compare different current channels occupied by that exterior:

$$
\langle P_{b\mathrm{adj}}e,Q_b^{(1)}P_{b\mathrm{adj}}e\rangle
\quad\text{against}\quad
\langle P_0e,Q_0P_0e\rangle.
\tag{12}
$$

The sphere vacuum is not declared to be an allowed limiting exterior of the physical torus gauge ensemble. Consequently (10) does not refute the exterior-weighted estimate, the proposed positive condensate, or the spectral conjecture. It identifies the physical information that a useful estimate must retain.

The torus return is algebraically allowed. Its Ramond current label $\rho=[1,\ldots,1]$ is fixed by every $J^b$, and

$$
N_{J^b\star\mathrm{adj},\rho}^{\rho}
=N_{\mathrm{adj},\rho}^{\rho}=N-1.
\tag{13}
$$

Thus a torus handle can provide precisely the kind of boundary channel absent from the vacuum cap. The [canonical center-mass calculation](center-mass-selection.md) further shows that a primitive odd twist selects the middle Coxeter mass weight from this return. Its size is dynamical. Neither the fusion multiplicity (13) nor a bound on the local gauge action supplies the required relative exterior weight.

The remaining nonvanishing route is a primitive-flux comparison on the actual exterior cone, or an equivalent lower bound for its selected current return. A local vacuum replacement and an operator lower bound on every boundary vector are excluded by (4) and (10).
