# Annealed center comparison on a physical block

Date: 2026-10-29. Status: an exact coarse-block disintegration, a reverse-entropy and inverse-moment criterion for annealed center contraction, and two ultraviolet diagnostics. The accompanying [center-entropy calculation](center-entropy.md) bounds the gauge contribution to a spread-vortex entropy uniformly under refinement. The required fermionic entropy bound and a composable positive boundary transfer remain open. No strict string-tension lower bound is claimed.

## Exact physical-block measure

Work first at a finite, fully Euclidean gauge regulator with positive SU($N$) heat-kernel plaquette weights. Assume that the chosen massive Majorana regulator has the positive closed Pfaffian used in the comparison argument. This assumption must be checked for the chosen temporal discretization; accretivity of the canonical continuous-time operator does not identify every possible finite-time discretization.

Let $D$ be a simply connected block. After a tree gauge choice, its plaquette variables have pure-gauge density

$$
\prod_{p\subset D}K_{t_p}(U_p),
\qquad
K_t(U)=\sum_{r\in\widehat G}d_r e^{-tC_2(r)}\chi_r(U),
\qquad T_D=\sum_{p\subset D}t_p.
\tag{1}
$$

All representations are retained. Retain the exterior data in a gluing convention which fixes the block boundary connection only in the adjoint quotient, and denote the retained data by $\eta,u$, with $u$ a chosen lift of the based boundary holonomy. The possible lifted boundary holonomies are $zu$, $z\in Z_N$. Boundary adjoint gauge transformations identify their adjoint boundary connections and are included in the gluing of the fermion factor. Pure-gauge disk integration, or repeated heat-kernel convolution, gives their probabilities

$$
q_z(u)=\frac{K_{T_D}(zu)}{\sum_{w\in Z_N}K_{T_D}(wu)}.
\tag{2}
$$

Let $\nu_{z,u}$ be the corresponding normalized pure-gauge bridge measure on the interior variables, and define the probability measure on the disjoint union of bridge classes by

$$
\nu_u=\sum_z q_z(u)\nu_{z,u}.
\tag{3}
$$

Extra fixed boundary tree coordinates can be retained in $\eta$ without changing the disk partition factor in (2). This formulation sums the boundary center lift. If the entire fundamental boundary connection is instead fixed, $z$ labels a twist-insertion ensemble, not an additional random variable of that fixed-boundary measure. Global product constraints can likewise restrict the allowed lifts. Such an auxiliary ensemble must be identified with the actual loop-disordering variable before applying the probabilistic conclusion below. In a more general container geometry, the corresponding pure-gauge boundary kernel must replace $K_{T_D}$; equation (2) is the disk statement.

Let $W_\eta(U)>0$ be the **complete closed fermion weight** with those exterior data. It may be divided by any positive factor depending only on $\eta$ and the cutoff. It is not replaced by an isolated-block determinant. The exact interacting block distribution is

$$
\mu_{\eta,u}(dU)
=\frac{W_\eta(U)}{\nu_u(W_\eta)}\nu_u(dU),
\qquad
p_z(\eta,u)
=\frac{K_{T_D}(zu)\,\nu_{z,u}(W_\eta)}
{\sum_w K_{T_D}(wu)\,\nu_{w,u}(W_\eta)}.
\tag{4}
$$

This is a genuine gauge-integrated identity. The expectation in each numerator retains the exterior-dependent fermion Schur complement. For example, at a finite matrix cutoff, splitting the fermion matrix into interior and exterior blocks gives

$$
\det D=\det D_{\rm ext}\,
\det\!\left(D_{\rm int}
-D_{{\rm int},{\rm ext}}D_{\rm ext}^{-1}
D_{{\rm ext},{\rm int}}\right).
\tag{5}
$$

The corresponding Pfaffian factorization has the same boundary dependence. Taking the positive closed square root does not remove that dependence or turn an uncontracted fermion-boundary tensor into a positive kernel.

At fixed physical area, $T_D$ is fixed and positive as the mesh is refined. Strict positivity and compactness of the group heat kernel give

$$
\kappa_{T_D}:=\min_{u\in G,\ z\in Z_N}q_z(u)>0.
\tag{6}
$$

Thus the pure-gauge part of the physical-block problem has no vanishing elementary-plaquette scale. The exact semigroup identity has already performed that integration. All new difficulty is in the bridge weights $\nu_{z,u}(W_\eta)$ and in their composition between blocks.

## Reverse-entropy criterion

For a probability measure $\nu$ and a strictly positive weight $W$, set

$$
\mu=\frac{W\nu}{\nu(W)},
\qquad
J(\nu,W):=\log\nu(W)-\nu(\log W)
=D(\nu\Vert\mu)\geq0.
\tag{7}
$$

This quantity is unchanged under $W\mapsto cW$ for any constant $c>0$. In particular, a common ultraviolet scalar in the determinant cancels exactly.

For any event $E$ with $q=\nu(E)>0$ and $p=\mu(E)$, conditioning on $E$ and its complement gives the binary relative-entropy bound

$$
J\geq q\log\frac qp+(1-q)\log\frac{1-q}{1-p}
\geq q\log\frac1p-h(q),
\quad
h(q)=-q\log q-(1-q)\log(1-q).
\tag{8}
$$

The first inequality follows directly from the log-sum inequality; it does not invoke an approximation to the determinant. Apply (8) to the event that the bridge has center class $z$. Equations (2) and (6) imply

$$
\boxed{\quad
p_z(\eta,u)
\geq \exp\!\left[-\frac{J(\nu_u,W_\eta)+\log2}
{\kappa_{T_D}}\right].
\quad}
\tag{9}
$$

Every nontrivial center Fourier coefficient therefore satisfies

$$
\left|\sum_z z^k p_z(\eta,u)\right|
\leq1-N\exp\!\left[-\frac{J(\nu_u,W_\eta)+\log2}
{\kappa_{T_D}}\right],
\qquad k\ne0.
\tag{10}
$$

Indeed, subtract the common lower mass from every $p_z$; its Fourier transform is zero. The remaining nonnegative mass is the right side of (10).

The bound has a useful **annealed** version. Let $\pi$ be the actual distribution of the retained exterior and quotient-boundary data. If

$$
\mathbb E_\pi J(\nu_u,W_\eta)\leq C_D,
\tag{11}
$$

then Jensen's inequality gives

$$
\boxed{\quad
\mathbb E_\pi\left|\sum_z z^k p_z(\eta,u)\right|
\leq1-N\exp\!\left[-\frac{C_D+\log2}{\kappa_{T_D}}\right]<1.
\quad}
\tag{12}
$$

No bound for each individual exterior configuration is needed in (11). The same right side bounds the expectation of $Y(\eta,u)z^k$ for any retained-boundary factor $|Y|\leq1$. This is the precise sense in which (12) is an annealed one-block center contraction.

The sought input has become a local, scalar-independent Jensen-gap bound on the integrated Pfaffian. It is weaker than a pointwise determinant insertion ratio and differs from the isolated-vortex estimate in [vortex-source.md](vortex-source.md). Neither the isolated estimate nor the massive inverse operator norm proves (11).

There is an exact variance formulation of this new target. At finite cutoff put $f=\log W$ and $\nu_s=e^{sf}\nu/\nu(e^{sf})$, $0\leq s\leq1$. Twice differentiating the finite partition integral gives

$$
J(\nu,W)=\int_0^1(1-s)\,
\operatorname{Var}_{\nu_s}(\log W)\,ds.
\tag{13}
$$

Thus the missing estimate can also be posed as a bound on the block log-Pfaffian variance under positive fractional-Pfaffian weights. The deterministic ultraviolet scalar again drops out. No such bound for the full exterior Schur complement has yet been derived here.

## Inverse-moment version

For $q>0$ define

$$
M_q(\nu,W)
=\nu(W)\,\nu(W^{-q})^{1/q}
=\exp D_{1+q}(\nu\Vert\mu).
\tag{14}
$$

The last equality is obtained by inserting $d\mu=W\,d\nu/\nu(W)$ in the definition of the order-$1+q$ Rényi divergence. This product is invariant under every scalar normalization of $W$.

Hölder applied on $E$ gives

$$
\nu(E)
\leq\nu(W1_E)^{q/(q+1)}
\nu(W^{-q}1_E)^{1/(q+1)}.
$$

Consequently

$$
\mu(E)\geq\frac{\nu(E)^{1+1/q}}{M_q(\nu,W)},
\qquad
p_z(\eta,u)\geq
\frac{\kappa_{T_D}^{1+1/q}}{M_q(\nu_u,W_\eta)}.
\tag{15}
$$

If only $\mathbb E_\pi M_q\leq C_{D,q}$ is known, convexity of $x\mapsto1/x$ gives the annealed bound

$$
\mathbb E_\pi\left|\sum_z z^kp_z\right|
\leq1-\frac{N\kappa_{T_D}^{1+1/q}}{C_{D,q}}.
\tag{16}
$$

This criterion involves positive and negative moments only through their scalar-canceling product. Bounding either factor separately after an arbitrary vacuum normalization can lose the continuum estimate unnecessarily.

## A continuum ultraviolet diagnostic

A solvable Gaussian calculation shows why (7) and (14) are reasonable ultraviolet quantities even when the individual determinant moments diverge. It is a diagnostic, not an identity for the non-Abelian massive Pfaffian.

Let $X_j$ be independent real standard Gaussians, let $a_j\geq0$, and at cutoff $n$ set

$$
W_n=\exp\!\left[-\frac12\sum_{j=1}^na_jX_j^2\right].
\tag{17}
$$

An elementary Gaussian integral gives

$$
J_n=\frac12\sum_{j=1}^n
\bigl[a_j-\log(1+a_j)\bigr]
\leq\frac14\sum_{j=1}^na_j^2.
\tag{18}
$$

For $q\sup_ja_j<1$,

$$
\log M_{q,n}
=-\frac12\sum_{j=1}^n\log(1+a_j)
-\frac1{2q}\sum_{j=1}^n\log(1-qa_j)
\leq\frac{1+q}{4(1-q\sup_ja_j)}\sum_{j=1}^na_j^2.
\tag{19}
$$

For the last bound, the derivative of the one-eigenvalue summand is
$(1+q)a/[2(1+a)(1-qa)]$, which is at most
$(1+q)a/[2(1-q\sup a_j)]$; integrate from zero.

Thus both quantities have a finite cutoff-uniform limit whenever the quadratic response operator is Hilbert–Schmidt. In two physical dimensions, eigenvalues of the form $a_j=c(\lambda_j+\mu^2)^{-1}$ on a bounded block satisfy $\sum_ja_j^2<\infty$, while $\sum_ja_j$ diverges logarithmically. The latter divergence makes the raw positive moment tend to zero and the raw inverse moment diverge. It cancels in exactly the combinations (18)–(19).

This identifies a concrete ultraviolet mechanism that a proof for the actual determinant may use: the first trace is a common scalar, while the centered fluctuation is controlled by a square-summable response. It does not show that the non-Abelian determinant, its topological sectors, or its exterior boundary factor is quadratic. Those are separate analytic issues.

## A finite adjoint benchmark

The [exact SU(2) bridge example](center-transfer.md) demonstrates that a center-blind positive fermion factor need not have equal expectations in different bridge classes. It also provides a simple nontrivial case in which the entropy criterion works uniformly under gauge refinement.

For one complex adjoint Fock trace at a fixed physical time, put

$$
W_x(g)=\det(1+x\operatorname{Ad}g),\qquad0<x<1.
$$

The three adjoint eigenvalues are $1,e^{i\theta},e^{-i\theta}$, so

$$
(1+x)(1-x)^2\leq W_x(g)\leq(1+x)^3.
$$

For any probability measure on the gauge path containing this holonomy,

$$
J(\nu,W_x)\leq
2\log\frac{1+x}{1-x}.
\tag{20}
$$

The right side is finite at $x=e^{-m\tau_D}<1$ and is independent of the number of pure-gauge subdivisions. Equations (9)–(12) therefore give a physical-block contraction for this exact finite Gaussian factor even though its bridge averages depend on the center lift. The full continuum field has infinitely many modes and the exterior Schur complement; (20) is not asserted for that field.

## What the spread-vortex calculation adds

The complementary [entropy calculation](center-entropy.md) constructs a Haar-preserving transformation in plaquette coordinates which multiplies the block boundary holonomy by a prescribed center element. If $e^H=z$ and $\sum_pt_p=T_D$, its optimized gauge-action estimate is

$$
\mathbb E_\mu\bigl[S_g(TU)-S_g(U)\bigr]
\leq\frac{\|H\|^2}{4T_D}.
\tag{21}
$$

Here the expectation is fully annealed in a globally conjugation-invariant positive measure, including the Pfaffian. It is not a bound conditional on arbitrary fixed exterior data. The heat-kernel convention is $\partial_tK_t=\Delta K_t$; other conventions rescale the coefficient.

Equation (21) is stronger than an isolated smooth classical-action calculation: the background is integrated with its actual fermion weight, and the bound survives an arbitrarily fine subdivision of the block. The exact full relative entropy still contains

$$
D(T_*\mu\Vert\mu)
=\mathbb E_\mu[S_g(TU)-S_g(U)]
+\mathbb E_\mu[\log W(U)-\log W(TU)].
\tag{22}
$$

The second expectation is the missing annealed fermionic response. The classical part has been bounded; it has not canceled this response. Equation (22) and the block Jensen gap (7) offer two distinct, normalization-independent analytic targets.

## Composition remains a separate theorem

The block comparison (12) alone does not prove an area law. The positive joint law

$$
\mathbb P(z_1,\ldots,z_n)
=2^{-n}\left(1+\lambda\prod_{i=1}^nz_i\right),
\qquad0<\lambda<1,
\tag{23}
$$

already has uniformly controlled conditional center probabilities and finite scalar-independent likelihood entropies, but
$\mathbb E\prod_i z_i=\lambda$ for every $n$. It shows why neither the one-block entropy nor its finiteness under arbitrary exterior data may simply be multiplied over blocks.

The exact [representation identity](center-transfer.md) says that a center Fourier projection fixes one N-ality throughout the block. Adjoint insertions can still change the representation within that N-ality and give signed boundary amplitudes. The [reflection analysis](center-reflection.md) likewise shows that the available NS inequality is a positive Gram pairing; it has not constructed a positive Markov or completely positive boundary transfer with a center-averaging component.

Massive resolvent locality is relevant to controlling the exterior dependence in (5), but it is not yet a trace bound on that determinant. A direct rank bound counts an ultraviolet-divergent number of block modes. A separated trace estimate or a centered determinant fluctuation estimate is needed to convert locality into the missing annealed bounds without losing the physical scale.

There are therefore two concrete remaining tasks. First, prove a refinement- and exterior-volume-independent bound on (11), (14), or the fermionic term in (22) for the actual massive adjoint measure. Second, construct the positive boundary transfer or another factorization that composes the resulting refresh in the number of physical **spacetime** blocks. A spatial-strip contraction merely bounded away from one at fixed temperature yields no positive zero-temperature tension unless its exponent grows linearly with the temporal circumference. The exact thermal diagnostic in [center-reflection.md](center-reflection.md) makes this temperature requirement explicit.

The results above replace a forbidden pointwise determinant ratio by quantitative annealed quantities, retain every representation and the full exterior fermion factor, and identify the ultraviolet cancellation those quantities can exploit. They do not yet establish either remaining theorem.
