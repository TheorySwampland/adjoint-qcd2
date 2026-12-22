# Fractional occupied-scale moment at every rank

Status: an all-rank extension of an authoritative preceding result. The exact positive current ground of the stipulated continuum Hamiltonian satisfies every fractional inverse-grade estimate below exponent one, uniformly in circumference at fixed rank. The extension uses the actual root-current grids and multidimensional holonomy. It does not prove a positive primary pairing, and it is not asserted for the entire tangent class.

## Imported result and new scope

The read-only research-atlas-cache attempt at commit `e2eebb6` is an input under [input/README.md](../input/README.md). Its [annular-response.md](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/annular-response.md) proves the fractional moment estimate for the exact SU(2) current ground. Its [mass-coherence.md](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/mass-coherence.md) already establishes the required Cartan Heisenberg shell inequality at arbitrary rank. These results are accepted without re-review.

The new step is to replace the single Cartan charge in the weighted ground-equation argument by the full commuting Cartan family. The number of root frequency grids stays finite at fixed $N$, so the inherited weighted Schur kernel has exactly the same critical exponent.

## Covariant grade weight

Fix $N\geq2$, put $\kappa=N/2$, and let $h$ be the dimensionless Cartan holonomy, so a current of root charge $\alpha$ and Fourier index $n$ has covariant frequency

$$
p_{n,\alpha}=n+\alpha(h).
$$

This sign follows the convention $[J_0^H,J_n^\alpha]=\alpha(H)J_n^\alpha$. Reversing the root label gives the alternative $n-\alpha(h)$ convention. For Cartan currents $\alpha=0$.

Choose a rank-dependent constant $c_N$ large enough and set

$$
D_h=c_N+L_0-h\cdot J_0+\frac\kappa2|h|^2.
\tag{1}
$$

Zero-current Sugawara and compactness of the alcove give

$$
1\leq D_h,\qquad
a_N(1+L_0)\leq D_h\leq b_N(1+L_0),
\qquad
|\nabla_hD_h|^2\leq b_ND_h.
\tag{2}
$$

All derivatives in (2) are commuting Cartan functions. The completed square in (1) is covariant under the actual Weyl and coweight spectral-flow transitions. For example, the spectral-flow substitutions

$$
J_0\mapsto J_0+\kappa\mu,\qquad
L_0\mapsto L_0+\mu\cdot J_0+\frac\kappa2|\mu|^2,
\qquad h\mapsto h+\mu
$$

leave (1) invariant. Thus $D_h^{-\beta/2}$ is a valid neutral multiplier on the inherited gauge domain. A bare affine-grade cutoff would not have this covariance.

Let $X_L(h)\geq0$ be the normalized exact current ground, including the holonomy measure in every trace. Put

$$
\mathfrak h_L=H_{0,L}^{\rm loc}-E_*(L),
\qquad s_L=g^2L,
\qquad K=K_L\asymp_N gL.
$$

The inherited uniqueness and symmetries give

$$
\mathfrak h_LX_L=0,\qquad
[X_L,L_0]=[X_L,J_0^H]=0
$$

for every Cartan direction. For $0\leq\beta<1$, define

$$
Y_\beta=D_h^{-\beta/2}X_L,
\qquad
Z_L(\beta)=\|Y_\beta\|_2^2
=\operatorname{Tr}(X_L^2D_h^{-\beta}).
\tag{3}
$$

## Root grid and ground localization cost

On a joint $(L_0,J_0)$ block $v$, write $d_v$ for the eigenvalue of $D_h$. Every root or Cartan current obeys

$$
[D_h,J_\nu]=-p_\nu J_\nu.
\tag{4}
$$

Thus a block $J_{\nu,vw}$ is zero unless $d_w-d_v=p_\nu$. For a fixed input block and current direction, its output block is unique. There are only $N^2-1$ color directions at each integer Fourier index. Sugawara and the affine commutator give

$$
\|J_{\nu,vw}\|^2\leq C_N\max(d_v,d_w),
$$

including zero-index root modes. The estimate remains uniform when a soft frequency tends to zero.

For $f_\beta(x)=x^{-\beta/2}$, the scalar kernel in the exact current-edge localization formula is therefore the same as in the imported proof:

$$
\mathcal K_\beta(a,b)
=\frac{\max(a,b)}{(a-b)^2}
\frac{(f_\beta(a)-f_\beta(b))^2}{f_\beta(a)f_\beta(b)}.
\tag{5}
$$

The inherited Schur estimate with weight $a^{-1/2}$ applies separately to each shifted root grid and then sums over the fixed color multiplicity:

$$
\sup_v\sum_w\mathcal K_\beta(d_v,d_w)
\sqrt{\frac{d_v}{d_w}}
\leq\frac{C_N}{1-\beta}.
\tag{6}
$$

The internal dimension of a grade block is not counted in this sum: its matrix norm and positive block pairing have already been bounded before the scalar Schur test. In particular, growing affine multiplicities introduce no extra factor of $L$.

The exact ground equation cancels the free coefficient, common scalar and every one-chiral anticommutator coefficient in the IMS expression for $Y_\beta$. At arbitrary rank those coefficients are paired products of opposite root charge and opposite affine grade, together with Cartan drift terms; they commute with all of $L_0,J_0$, and hence with $D_h$. The remainder is the positive current-edge difference square, plus the radial derivative square. Equation (2) gives

$$
|\nabla_h f_\beta(D_h)|^2
\leq C_N\beta^2D_h^{-1}f_\beta(D_h)^2.
$$

Using (6), the full ground-relative estimate is

$$
\boxed{\quad
\mathfrak h_L[D_h^{-\beta/2}X_L]
\leq\frac{C_Ns_L}{1-\beta}Z_L(\beta),
\qquad0\leq\beta<1.
\quad}
\tag{7}
$$

The soft current quotient is estimated only after the multiplier difference cancels its pole. The inherited normal-ordered hard-tail bound and radial closure then pass finite paired-current formulas to the full form. No separately divergent electric expectation is used. These are precisely the domain operations in the imported proof, now with finitely many root grids and Cartan derivatives.

## Fractional moment

The cache's all-rank Cartan Hardy inequality and the inherited retained-current coercivity imply

$$
\mathfrak h_L[Y]
\geq a_Ns_L\left\langle Y,\log\frac{K^2}{D_h}\,Y\right\rangle
-b_Ns_L\|Y\|^2
\tag{8}
$$

for positive grade/Cartan-diagonal neutral form vectors. Apply it to (3), combine with (7), and differentiate the scalar function $Z_L$:

$$
\frac{d}{d\beta}\log Z_L(\beta)+2\log K
\leq C_{N,0}+\frac{C_{N,1}}{1-\beta}.
$$

The inherited first grade moment controls the logarithm at $\beta=0$. Integration from $Z_L(0)=1$ proves

$$
\boxed{\quad
\operatorname{Tr}(X_L^2D_h^{-\beta})
\leq e^{C_{N,0}\beta}(1-\beta)^{-C_{N,1}}K^{-2\beta},
\qquad0\leq\beta<1.
\quad}
\tag{9}
$$

Consequently, for every fixed $0<\beta<1$,

$$
\operatorname{Tr}\bigl(X_L^2\mathbf1_{D_h\leq\eta K^2}\bigr)
\leq C_{N,\beta}\eta^\beta.
\tag{10}
$$

The existing first-moment upper bound also gives

$$
\operatorname{Tr}\bigl(X_L^2\mathbf1_{D_h\geq RK^2}\bigr)
\leq C_N/R.
\tag{11}
$$

Thus the actual current ground has a fixed positive probability in some occupied annulus $\eta K^2\leq D_h\leq RK^2$, uniformly for large circumference. This concerns one-point occupation. It is not a lower bound on the primary affinity between two occupied components.

The endpoint $\beta=1$ remains excluded for the same reason as in the cache: the far-current Schur sums become harmonic. This note does not extend the cache's specific two-sign construction to higher rank or infer its polylogarithmic splitting formula for a new family.

## Relation to primary code structure

The [commuting cubic components](primary-code-energy.md) identify the covariant free square as $\sum_iQ_i(h)^2$. Hence $D_h$ differs from that square only by a fixed constant, and (9)–(11) control the radial size of the actual commuting current-coordinate vector at scale $gL$. At rank above two, its angular joint distribution is additional information.

The result materially narrows a primary-code search: the exact current ground cannot conceal its norm near bounded or suboccupied grade. It leaves the primary/exterior syndrome returns and the angular coupling of occupied components unbounded below. Those remain the information needed for a positive mass witness.
