# Center twist and mass insertion selection

Date: 2026-11-15. Status: an exact general-rank selection rule within the inherited Ramond current construction, awaiting independent review. A center twist whose order is even annihilates every amplitude with fewer than a specified number of mass insertions. Consequently the linear odd-flux cofactor route must use a coprime flux. For a primitive twist its finite-circle ground response measures only the middle Coxeter mass weight, rather than the complete mass Gram. This restricts a proposed nonvanishing route; it neither disproves the spectral conjecture nor establishes a bulk lower bound.

## Retained physical factor

The accepted [Ramond factorization](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md) and [field decomposition](../../adjoint-qcd2-sine-law-2/work/mass-matrix.md) give

$$
\mathscr H_R=\mathscr K\otimes\mathcal M,
\qquad H_0=H_{\rm cur}\otimes1,
\qquad \mathsf C=\mathsf C_{\rm cur}\otimes W,
\qquad \mathcal M=\bigwedge^*\mathbb C^{N-1}.
\tag{1}
$$

Here $\mathsf C$ is the revised electric-center operator, and in the occupation basis

$$
W=\prod_{j=1}^{N-1}\zeta^{j n_j},\qquad \zeta=e^{2\pi i/N}.
\tag{2}
$$

The left and right primary fields are linear in the $2(N-1)$ multiplicity Majoranas $\gamma_{L,H},\gamma_{R,H}$, normalized by $\{\gamma_\mu,\gamma_\nu\}=\delta_{\mu\nu}$. A bounded physical-band mass source therefore has the form

$$
V_Q=b_Q\otimes1+i\sum_{H,J}\mathcal V_{HJ,Q}\otimes\gamma_{L,H}\gamma_{R,J}.
\tag{3}
$$

The possible current-only term is harmless below. Products of $p$ such sources have multiplicity Clifford degree at most $2p$, including after arbitrary massless evolution and current-only insertions. No statement that the current coefficient matrices commute is needed. All traces below include both physical fermion parities, as the input requires.

## The exact multiplicity zero

For a nonzero twist $b\in\mathbb Z_N$, put

$$
d=\gcd(N,b),\qquad q=N/d.
$$

The elementary character polynomial is

$$
P_b(x)=\operatorname{Tr}_{\mathcal M}(W^b x^{\sum_jn_j})
=\prod_{j=1}^{N-1}(1+x\zeta^{bj})
=\frac{[1-(-x)^q]^d}{1+x}.
\tag{4}
$$

Indeed, the full list $j=0,\ldots,N-1$ contains every $q$th root of unity exactly $d$ times; deleting $j=0$ divides by $1+x$. For even $q$, there are exactly $d$ indices

$$
Z_b=\{j:\zeta^{bj}=-1\}
=\{q/2+\ell q:0\leq\ell<d\}.
\tag{5}
$$

The second equality uses that $b/d$ is odd and invertible modulo the even number $q$. On these $d$ complex occupation modes, $W^b$ is the parity operator $(-1)^{\sum_{j\in Z_b}n_j}$.

The parity-weighted trace on a $2d$-Majorana Clifford module vanishes on every monomial of degree less than $2d$. To see this, use its orthogonal Clifford basis: the parity matrix is proportional to the product of all $2d$ Majoranas, and the ordinary trace of a nonconstant Clifford basis element is zero. Equivalently, in occupation coordinates each of the $d$ modes must contribute both Majoranas before its parity trace can survive. Taking the trace over the remaining modes yields

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal M}(W^b A)=0
\quad\text{if }q\text{ is even and }\deg_{\rm Cl}A<2d.
\quad}
\tag{6}
$$

This is stronger than the zero of the uninserted character. It applies to arbitrary Clifford coefficients, not only diagonal occupation polynomials.

## Time ordered mass amplitude

Let $s_0,\ldots,s_p>0$ sum to $T$, and retain bounded current/gauge insertions $B_i\otimes1$ if desired. Equations (1), (3), and (6) imply

$$
\boxed{\quad
\operatorname{Tr}\!\left[
\mathsf C^b e^{-s_0H_0}V_{Q,1}e^{-s_1H_0}
\cdots V_{Q,p}e^{-s_pH_0}
\right]=0,
\qquad p<d,\quad q\text{ even}.
\quad}
\tag{7}
$$

Spatially different profiles and different physical bands are allowed. The current/rotor trace factors term by term from the finite multiplicity trace, which vanishes individually. Thus the statement retains the gauge domain, current spectrum, center spectral flow, and the complete time ordering. It requires no current-ground projection or Euclidean gauge-law comparison.

For fixed bounded $V_Q$, the trace-norm Duhamel expansion gives the entire bounded-source family

$$
\operatorname{Tr}\bigl(\mathsf C^b e^{-T(H_0+zV_Q)}\bigr)=O(z^d)
\quad(z\to0),\qquad q\text{ even}.
\tag{8}
$$

Multiplication by an analytic common scalar normalization cannot lower this order. Equation (7) passes to any coefficientwise matched source limit. In particular its one-insertion conclusion passes through the inherited physical mass-derivative construction. Higher derivatives of the fully renormalized unbounded source are not asserted merely from the bounded-band statement; their coefficientwise matching remains necessary.

For even $N$ and odd $b$, $q$ is even and $d$ is odd. Therefore

$$
\boxed{\quad
\left.\partial_m\operatorname{Tr}
\bigl(U_b e^{-TH_L(m)}\bigr)\right|_{m=0}=0,
\qquad b\text{ odd},\quad \gcd(N,b)>1,
\quad}
\tag{9}
$$

whenever this derivative is taken in the inherited matched source sense. The bare center $U_b=\zeta^{s_Nb}\mathsf C^b$ only adds a phase. The same vanishing holds with a local scalar mass profile. A positive cofactor integral representing (9) must itself vanish; a component phase cannot turn this zero into a positive number.

This corrects the usable flux range in [odd-flux-cofactor.md](odd-flux-cofactor.md). Its algebraic minor identity and its strict flux-one background remain valid. Its proposed positive linear cap bound cannot hold for an odd noncoprime twist that is matched to (9). Every even rank has the coprime choice $b=1$, so the remaining nonvanishing strategy is still available there. For even twists with even $q$, (7) also gives protected higher insertion order beyond the information contained in a mod-two index. The independent [elliptic-bundle argument](torus-kernel-multiplicity.md) proves that every smooth connection in the same torus component has at least $d$ zero-mode doublets, explaining this vanishing pointwise before gauge integration.

## Primitive twist isolates the middle weight

Assume now that $N$ is even and $\gcd(N,b)=1$. Then $b$ is odd and $Z_b=\{N/2\}$. The partial multiplicity trace of (3) only retains the number-diagonal bilinear on this single mode. If $*$ denotes the real Coxeter direction of eigenvalue $-1$, then

$$
i\gamma_{L,*}\gamma_{R,*}=n_{N/2}-\tfrac12,
\qquad
\operatorname{Tr}_{\mathcal M}\!\left[
W^b i\gamma_{L,*}\gamma_{R,*}\right]=-\frac N2.
\tag{10}
$$

Every other bilinear has zero trace. Off-diagonal occupation terms have zero diagonal matrix elements; diagonal terms outside $Z_b$ leave its unsaturated parity factor. For (10), the distinguished mode contributes $-1$, while

$$
\prod_{j\ne N/2}(1+\zeta^{bj})=N/2
$$

follows by differentiating $z^N-1$ at $z=-1$ and omitting the $j=0$ factor two. Consequently

$$
\operatorname{Tr}_{\mathcal M}(W^bV_Q)
=-\frac N2\mathcal V_{**,Q},
\tag{11}
$$

and cyclic Duhamel differentiation yields

$$
\left.\partial_z\operatorname{Tr}
\bigl(\mathsf C^b e^{-T(H_0+zV_Q)}\bigr)\right|_0
=\frac{NT}{2}\operatorname{Tr}_{\mathscr K}
\bigl(\mathsf C_{\rm cur}^b\mathcal V_{**,Q}e^{-TH_{\rm cur}}\bigr).
\tag{12}
$$

The current trace on the right is not declared positive at arbitrary temperature. Positivity would require the matched cofactor representation or a separate current estimate.

There is an exact zero-temperature evaluation at each fixed circumference. The inherited current ground is unique with current-center character zero, and its mass Gram eigenvalues are $t_j(L,g)>0$. Thus, after the established source limit,

$$
\lim_{T\to\infty}
\frac{\left.\partial_m\operatorname{Tr}
(\mathsf C^b e^{-TH_L(m)})\right|_0}
{T\operatorname{Tr}e^{-TH_L(0)}}
=\frac{N}{2^N}t_{N/2}(L,g).
\tag{13}
$$

The common centered scalar drops out because the uninserted twisted trace vanishes. The factor $2^{N-1}$ in the denominator is the full multiplicity dimension. In the odd-flux note's notation, choosing $\epsilon_b=-1$ for the bare center gives $\epsilon_bU_b=\mathsf C^b$ and is consistent with the positive fixed-circle coefficient in (13).

Accordingly the explicit positive density $(1+\operatorname{Re}\mathsf C^b)\rho_{T,L}$ has, at fixed-circle zero temperature, centered mass response

$$
-\frac{N}{2^N}t_{N/2}(L,g).
\tag{14}
$$

This state preserves the massless energy distribution exactly, as in the odd-flux construction. A lower bound $t_{N/2}(L,g)\geq c_NgL$ along a cofinal family would therefore give a negative neutral tangent response through these explicit states. Formula (13) does not provide that lower bound or justify replacing a bulk-first derivative by a finite-circle slope.

## Higher ground cofactor

The same calculation identifies what higher twisted coefficients can measure. On the finite-circle massless ground multiplicity, let the centered first-response matrix be

$$
V_{\rm gs}=\sum_{j=1}^{N-1}t_j(n_j-\tfrac12).
$$

Its exact generating function is

$$
\operatorname{Tr}_{\mathcal M}(W^b e^{-xV_{\rm gs}})
=\prod_{j=1}^{N-1}
\left(e^{xt_j/2}+\zeta^{bj}e^{-xt_j/2}\right).
\tag{15}
$$

When $q$ is even,

$$
\operatorname{Tr}_{\mathcal M}(W^b e^{-xV_{\rm gs}})
=\frac{q^d}{2}x^d\prod_{j\in Z_b}t_j+O(x^{d+1}).
\tag{16}
$$

Each distinguished factor contributes $xt_j+O(x^3)$, and the other roots give $q^d/2$. This is a generating function of the ground first-response matrix, not a claim about every higher perturbative coefficient of the full interacting heat trace. It explains the missing linear channel for $d>1$ and shows that primitive odd twists all sample the same middle weight. Merely comparing their positive linear coefficients cannot determine the all-rank sine ratios.

The next useful cofactor target is consequently the primitive-flux cap estimate, with the actual parity-changing sewing and canonical gauge-law match retained. Nonprimitive twists instead test higher mass insertions. The selection rule changes that research target without using any fixed-small-rank example or numerical Hamiltonian calculation.
