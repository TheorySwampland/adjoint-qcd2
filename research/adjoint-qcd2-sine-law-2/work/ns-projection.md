# Reflection-positive gauge and flux projection

Date: 2026-10-29. This note proves the projection step for bond reflection of the antiperiodic staggered Majorana ring. It is an algebraic transfer theorem: once the enlarged unprojected Hamiltonian has the even-algebra reflection-positive functional, imposing every Gauss constraint and one fixed revised flux sector preserves that property. The parent construction supplies the antiperiodic cross-seam sign condition. No pointwise positivity of a fixed-N-ality heat kernel is assumed.

## Half-link realization

Take $M=4K$ fine sites, and reflect $j\mapsto M-1-j$. Both reflected seams are odd links. The two halves contain $2K(N^2-1)$ Majorana generators, an even number, so their graded tensor-product Clifford realization uses the full parity space required by the problem.

At one seam replace the original link $U$ by two variables $v_-,v_+\in G$, each oriented from its physical endpoint to the artificial midpoint. Use

$$
U=v_-v_+^{-1},\qquad
(\mathcal Jf)(v_-,v_+)=f(v_-v_+^{-1}).
\tag{1}
$$

Normalized Haar measure makes $\mathcal J$ an isometry. Its range is precisely the invariant subspace for the common right action

$$
(v_-,v_+)\longmapsto(v_-h,v_+h),\qquad h\in G.
\tag{2}
$$

Let $P_{\mathrm{mid}}$ be this invariant projection. Giving each half-link half the original electric coefficient reproduces the original electric form on this range: the two half-link Casimirs agree there and equal the original link Casimir. The seam hopping is also unchanged by (1). The construction is applied at both seams; no representation cutoff is introduced.

Reflection swaps the two half-link variables and complex conjugates wavefunction coefficients. On the original link it therefore induces inversion followed by complex conjugation. Denote the induced anti-linear algebra reflection by $\Theta$.

## Flux labels are dual on the two halves

The Peter–Weyl expansion gives the exact identity

$$
D_r(v_-v_+^{-1})_{ij}
=\sum_aD_r(v_-)_{ia}\,\overline{D_r(v_+)_{ja}}.
\tag{3}
$$

Thus an original representation $r$ of N-ality $p$ is represented by $r$ on the minus half-link and $\overline r$ on the plus half-link. In particular the two half-link N-alities are $p$ and $-p$.

Let $P_{p,-}$ be the N-ality-$p$ Peter–Weyl projection on the minus half-link. Complex conjugation in the half-link reflection gives

$$
\Theta(P_{p,-})=P_{-p,+}.
$$

The midpoint invariant constraint already requires these dual labels to match. Therefore

$$
\boxed{\quad
P_{\mathrm{mid}}\,P_{p,-}\Theta(P_{p,-})
=\mathcal J P_p\mathcal J^*.
\quad}
\tag{4}
$$

Here the right side is understood as an operator on the enlarged space, zero on the orthogonal complement of the midpoint-invariant range. This is why the sign flip of a complex center character under the half-link reflection causes no obstruction. Requiring both half-link labels to be $p$ would instead be incorrect.

Choose the seam orientation for which the original odd-link representation is $r$ on the minus half-link. Its N-ality is the revised label $k$. If the opposite seam orientation is used, the minus half-link label is $-k$ instead; the corresponding version of (4) is identical. One seam projection suffices: the physical vertex Gauss constraints propagate the fixed odd-link N-ality around the ring. Even-link N-ality is then $s_N+k$, as required in the input.

## The complete projection lies in the reflected cone

Write $R_{-,a}(h)$ for the right-regular action on the minus half-link at seam $a=1,2$. In the half-link coordinates,

$$
P_{\mathrm{mid},a}
=\int_G dh\,R_{-,a}(h)\Theta(R_{-,a}(h)).
\tag{5}
$$

Let $P_-$ be the product of Gauss projections at every physical site in the minus half. These projections act only on its fermions and its assigned link or half-link variables. The physical-site projections in the other half are $\Theta(P_-)$. Reflection sends the Gauss generators to their negatives, and anti-linearity sends their exponentiated group averages to the corresponding group averages in the other half.

The midpoint right actions commute with the physical endpoint gauge actions, which are left actions on the half-links. Flux projections are central. Hence all the projection factors commute, and the combined physical fixed-flux projection is

$$
\begin{split}
\widetilde P_{\mathrm{phys},k}
={}&P_-\Theta(P_-)
P_{p,-}\Theta(P_{p,-})
P_{\mathrm{mid},1}P_{\mathrm{mid},2}\\
={}&\int_{G^2}dh_1dh_2\,
C(h_1,h_2)\Theta(C(h_1,h_2)),
\end{split}
\tag{6}
$$

where $p=k$ with the seam orientation just specified, and

$$
C(h_1,h_2)=P_-P_{p,-}R_{-,1}(h_1)R_{-,2}(h_2).
$$

Every factor of $C$ is fermion-even. Equation (6) is a positive reflected-cone representation of the actual orthogonal projection. It uses neither a center-twist Fourier sum with signs nor a pointwise-positive restricted heat kernel.

## Transfer of reflection positivity

Let $\widetilde H$ be the enlarged Hamiltonian with the half electric coefficients, the original interior terms, and the antiperiodic seam hoppings expressed through (1). It commutes with (6), and its restriction to that range is unitarily equivalent to the original physical Hamiltonian in sector $k$.

Suppose its unprojected even reflected functional satisfies

$$
\operatorname{Tr}\left[B\Theta(B)e^{-\beta\widetilde H}\right]\geq0
\tag{7}
$$

for every bounded even minus-half operator $B$. For any such $A$, equation (6), cyclicity of trace, and commutation of the projection with the Hamiltonian give

$$
\begin{split}
&\operatorname{Tr}_{\mathrm{phys},k}
\left[A\Theta(A)e^{-\beta H}\right]\\
&\qquad=
\int_{G^2}dh_1dh_2\,
\operatorname{Tr}\left[(AC)\Theta(AC)e^{-\beta\widetilde H}\right]
\geq0.
\end{split}
\tag{8}
$$

Only operators from opposite halves need to commute in this rearrangement; $A$ need not commute with every individual factor of $C$. For the physical observable algebra, the left side is the ordinary restricted trace. Equation (8) also proves positivity of the compressed functional when a larger even half-algebra is used.

All gauge link spaces remain $L^2(G)$. The electric operator on the enlarged finite graph has a trace-class heat kernel at positive time because every full and half link has a strictly positive Casimir coefficient. The hopping is bounded. Haar integration in (5)–(8) is therefore dominated in trace norm, and the algebraic calculation extends from a bounded Trotter approximation to the closed finite-regulator Hamiltonian. Artificial midpoint constraints add no physical degrees of freedom after projection.

The argument proves that Gauss projection and fixed revised flux do not create a new obstruction to an antiperiodic even-algebra reflection-positivity theorem. It supplies no mass-channel lower bound by itself and does not change the periodic-spin counterexample in reflection-thermodynamic.md.
