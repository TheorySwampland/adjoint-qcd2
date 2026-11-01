# The small-refresh boundary layer

Status: a quantitative finite-circle constraint on the actual primary refresh. Vanishing packet affinity forces a singular square-root response, while the component of that response inside the full massless ground space remains uniformly bounded at fixed rank. A finite-difference energy bound exhibits the resulting boundary layer without assuming differentiability. It explains why pointwise ground stationarity and the established $O(tg)$ cost do not by themselves produce a nonzero bulk affinity. No uniform gap or lower bulk mass response is established.

## The exact ground and its refresh

Use the accepted massless current factorization and finite-circle ground-space theorem. Normalize the scalar positive ground amplitude as

$$
P_L=X_L\otimes I_{\mathrm{Cl}},\qquad
H_{0,L}P_L=E_LP_L,\qquad \|P_L\|_2=1.
\tag{1}
$$

The trace includes the holonomy integral and the normalized Clifford trace. Let $\mathcal G_L$ be the entire ground space, including all $2^{N-1}$ multiplicity states, and let $\Delta_L>0$ be the gap above that space at this fixed circumference. Compact resolvent and the inherited exact current-ground multiplicity give this positive number; no lower bound on it as $L\to\infty$ is used.

For the actual color packet of [primary-refresh-energy.md](primary-refresh-energy.md), set

$$
\rho=P_L^2,\quad
\sigma=\frac1d\sum_{a=1}^dU_a\rho U_a,\quad
P_t=\sqrt{(1-t)\rho+t\sigma},
\qquad d=N^2-1.
\tag{2}
$$

The established gauge-covariant construction puts $P_t$ in the physical neutral form domain and gives

$$
0\leq q_0[P_t]-E_L\leq C_Ngt
\tag{3}
$$

at a fixed physical packet scale. Its primary affinities are

$$
\Gamma_a=\operatorname{Tr}(P_LU_aP_LU_a),\qquad
\gamma=\sum_a\Gamma_a.
\tag{4}
$$

Holonomy remains a classical conditioning variable in these formulas. One may prove the following information inequalities with finite spectral and holonomy partitions and then pass their trace-norm limits; the gauge coordinate is not first averaged away.

## Small primary affinity means almost disjoint refreshed density

Write $F_{\mathrm r}(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$ for root fidelity and $\delta=\|\rho-\sigma\|_1/2$ for trace distance. The standard relations
$F_{\mathrm r}^2\leq\operatorname{Tr}\sqrt\rho\sqrt\sigma\leq F_{\mathrm r}$ and
$\delta\geq1-F_{\mathrm r}$ are recorded, with these conventions, in [Audenaert–Nussbaum–Szkoła–Verstraete, §4.1](https://arxiv.org/abs/0708.4282).

For the mixture in (2), the block-row trace-norm triangle inequality gives

$$
F_{\mathrm r}(\rho,\sigma)
\leq\frac1{\sqrt d}\sum_a
F_{\mathrm r}(\rho,U_a\rho U_a)
\leq\frac1{\sqrt d}\sum_a\sqrt{\Gamma_a}
\leq\sqrt\gamma.
\tag{5}
$$

To justify the first step directly, use the block row
$B=(d^{-1/2}\sqrt{U_a\rho U_a})_a$, for which $BB^*=\sigma$.
The trace norm of $\sqrt\rho B$ equals $F_{\mathrm r}(\rho,\sigma)$; split that row into its $d$ summands and apply the triangle inequality.

Thus, when $\gamma\leq1$ and $\varepsilon=\sqrt\gamma$,

$$
\delta\geq1-\varepsilon.
\tag{6}
$$

This estimate concerns the whole conditioned chiral density. A faithful local packet marginal would not supply (6) or its converse.

## A finite-difference Hellinger lower bound

Let $E$ be the Helstrom effect with
$p=\operatorname{Tr}\rho E$, $\operatorname{Tr}\sigma E=p+\delta$. Then
$p\leq1-\delta\leq\varepsilon$. Measuring this effect cannot increase the square-root Hellinger distance. Therefore

$$
\begin{split}
\|P_t-P_L\|_2^2
&\geq
\left(\sqrt{p+t\delta}-\sqrt p\right)^2\\
&=\frac{t^2\delta^2}
{\left(\sqrt{p+t\delta}+\sqrt p\right)^2}\\
&\geq
\frac{t^2(1-\varepsilon)^2}
{\left(\sqrt{\varepsilon+t}+\sqrt\varepsilon\right)^2}.
\end{split}
\tag{7}
$$

The omitted second measurement outcome is nonnegative. Equation (7) is valid without a square-root derivative. If $\varepsilon\ll t\ll1$, its right side is of order $t$. If $t\ll\varepsilon$, it is of order $t^2/\varepsilon$. Thus loss of primary affinity produces a shrinking range of ordinary quadratic response.

## The ground multiplicity cannot absorb the singular direction

The exact current-factor structure supplies more information than an abstract Hilbert-space estimate. Put

$$
Z_t=P_t-P_L,\qquad
\sigma_{\mathrm{Cl}}
=\int J(h)\,dh\,
\operatorname{Tr}_{\mathrm{cur}}\sigma(h).
\tag{8}
$$

The input Clifford marginal is $I_{\mathrm{Cl}}$. Since

$$
P_LZ_t+Z_tP_L
=t(\sigma-\rho)-Z_t^2,
$$

partial current trace and holonomy integration give

$$
2B_t=t(\sigma_{\mathrm{Cl}}-I_{\mathrm{Cl}})-R_t,
\qquad
B_t=\int J(h)\,dh\,
\operatorname{Tr}_{\mathrm{cur}}(X_L(h)Z_t(h)),
\qquad
R_t=\int J(h)\,dh\,
\operatorname{Tr}_{\mathrm{cur}}Z_t(h)^2\geq0.
\tag{9}
$$

The orthogonal projection onto the full ground space is
$P_{\mathcal G_L}Z_t=X_L\otimes B_t$. Let $D_N$ be the reciprocal of the smallest nonzero projection trace in the finite Clifford algebra with its normalized trace. One may take
$D_N=2^{\lceil(N-1)/2\rceil}$; retaining a harmless matrix spectator only changes this fixed-rank constant.

Positivity and normalized trace give

$$
\|\sigma_{\mathrm{Cl}}-I\|_{2,\tau}\leq\sqrt{D_N-1},
\qquad
\|R_t\|_{2,\tau}\leq\sqrt{D_N}\,\tau(R_t).
$$

Powers–Størmer contraction gives
$\tau(R_t)=\|Z_t\|_2^2\leq t\|\sigma-\rho\|_1\leq2t$.
Consequently

$$
\boxed{\quad
\|P_{\mathcal G_L}Z_t\|_2
\leq c_Nt,\qquad
c_N=\frac12\sqrt{D_N-1}+\sqrt{D_N}.
\quad}
\tag{10}
$$

This retains all ground multiplicities rather than presuming that the refresh derivative is orthogonal to them. In particular, the order-$\sqrt t$ displacement in the small-affinity regime cannot hide entirely in the exact Clifford ground degeneracy.

## An actual energy crossover

The ground equation gives the exact identity

$$
q_0[P_t]-E_L
=\langle Z_t,(H_{0,L}-E_L)Z_t\rangle.
\tag{11}
$$

Combining (7), (10), and the fixed-circle gap yields

$$
\boxed{\quad
q_0[P_t]-E_L
\geq
\Delta_L\left[
\frac{t^2(1-\sqrt\gamma)^2}
{\left(\sqrt{\sqrt\gamma+t}+\gamma^{1/4}\right)^2}
-c_N^2t^2
\right],
\qquad \gamma\leq1 .
\quad}
\tag{12}
$$

The right side may be replaced by its maximum with zero. This is a bound for the actual source packet and physical ground, not a finite-dimensional example or an assumed effective Hamiltonian.

When the packet affinities tend to zero, fixed small $t$ can lie outside the quadratic range even though every fixed-circle ground is faithful. The lower bound then scales as $\Delta_Lt$ for sufficiently small rank-dependent $t$. It is fully compatible with the upper bound $C_Ngt$ in (3). Neither a first-variation argument at each fixed circle nor even an additional uniform lower bound on $\Delta_L$ would make those two linear bounds contradict one another.

## The derivative when it exists

At a finite faithful spectral approximation the derivative $Y=\partial_tP_t|_{0+}$ solves

$$
P_LY+YP_L=\sigma-\rho,
\qquad
Y=\int_0^\infty e^{-sP_L}(\sigma-\rho)e^{-sP_L}\,ds.
\tag{13}
$$

In a fiber eigenbasis with $P_Le_i=p_ie_i$,

$$
Y_{ij}=\frac{(\sigma-\rho)_{ij}}{p_i+p_j}.
\tag{14}
$$

The continuum Hilbert–Schmidt or energy-form convergence of (13) is an extra property; faithfulness alone does not imply it. Formula (14) retains precisely the small conditional eigenvalues hidden by an informal stationarity claim.

If the Hilbert–Schmidt derivative exists, the same Helstrom measurement gives, for $\delta\geq1/2$,

$$
\|Y\|_2^2
\geq\frac{\delta^2}{4p(1-p)}
\geq\frac{\delta}{4(1-\delta)}.
\tag{15}
$$

For $\gamma\leq1/4$, this implies

$$
\boxed{\quad
\|Y\|_2^2
\geq\frac{1-\sqrt\gamma}{4\sqrt\gamma}.
\quad}
\tag{16}
$$

Differentiating (9) in this case gives
$P_{\mathcal G_L}Y=X_L\otimes(\sigma_{\mathrm{Cl}}-I)/2$, whose squared norm is at most $(D_N-1)/4$. If the derivative also exists in the $H_{0,L}-E_L$ form norm, then

$$
\lim_{t\downarrow0}\frac{q_0[P_t]-E_L}{t^2}
=\langle Y,(H_{0,L}-E_L)Y\rangle
\geq
\Delta_L\left[
\frac{1-\sqrt\gamma}{4\sqrt\gamma}
-\frac{D_N-1}{4}
\right].
\tag{17}
$$

In that regular case the first derivative is zero, as it must be at a normalized exact ground. Equations (12) and (16) show why this pointwise fact has no uniform bulk consequence: the square-root response may develop an increasingly singular boundary layer, or fail to have the asserted form derivative.

The result identifies an actual constraint on any successful stationarity argument. It must control the primary-specific conditional inverse in (13), or otherwise control the refresh energy beyond the established linear cost. The local energy, gauge mean, and source-Casimir bounds proved so far do not provide that control. No nonzero value of the tangent mass response is inferred from this note.
