# Rotor loop comparison and wall probability

Date: 2026-11-15.

Status: a cutoff-independent change-of-measure estimate from the unconditioned canonical rotor/current history to its ordinary torus closing. The scalar closing conditions only the radial rotor to return; the current noise retains its independent white law, and the actual endpoint gauge seam is kept. Every proper time prefix has an explicitly bounded density. A stopped cutoff-function argument gives an $O(\varepsilon)$ bound for approaching an alcove wall on a fixed time interval, including under the torus loop law. These estimates transfer local enhanced convergence once it has been established on an unconditioned proper time interval. They do not themselves construct that enhancement or identify a source ratio.

The underlying finite-graph law is [interval-holonomy-diffusion.md](interval-holonomy-diffusion.md). The current and rotor coefficients are those of [fixed-current-time-limit.md](fixed-current-time-limit.md); the scalar gauge normalization below is separate from the retained fermionic vacuum subtraction.

## Radial heat kernel

Write

$$
\mu(dh)=J(h)dh,
\qquad \mu(\mathcal A)=1,
\qquad \kappa=g^2L,
\qquad
\mathcal L_{\rm rad}
=\frac\kappa2J^{-1}\operatorname{div}(J\nabla).
\tag{1}
$$

Let $k_t(h,h')$ be its kernel with respect to $\mu$. It is the restriction of compact-group heat to class functions, so

$$
k_t(h,h')
=\int_GK_{\kappa t}
\bigl(e^{-ih}v e^{ih'}v^{-1}\bigr)\,dv.
\tag{2}
$$

The formula is valid at the walls by continuity. For every fixed $\delta>0$ and $t\geq\delta$ in a bounded interval,

$$
0<c_\delta\leq k_t(h,h')\leq C_\delta<\infty
\tag{3}
$$

uniformly on the closed alcove. The upper and lower bounds follow directly from those of the continuous strictly positive heat kernel on the compact group. For example, $C_\delta=K_{\kappa\delta}(1)$ is an admissible upper bound. No distance from a wall occurs in (3).

The radial loop normalization is

$$
Z_T^{\rm rad}
=\int_{\mathcal A}k_T(h,h)\,\mu(dh)
=\operatorname{Tr}e^{T\mathcal L_{\rm rad}}
\in(0,\infty).
\tag{4}
$$

It is independent of the current spatial cutoff. The constant radial state shows $Z_T^{\rm rad}\geq1$ in this Markov normalization.

## What the vertex closing conditions

At a fixed spatial partition, retain the endpoint frame description

$$
U_j(t)=V_j(t)e^{-i\ell_jh_t/L}V_{j-1}(t)^{-1},
\qquad V_m=V_0.
\tag{5}
$$

The ordinary temporal gauge closing is

$$
U_j(T)=w_jU_j(0)w_{j-1}^{-1},
\qquad w_m=w_0.
\tag{6}
$$

Recenter the closing variables by

$$
r_j=V_j(T)^{-1}w_jV_j(0).
\tag{7}
$$

For every fixed endpoint history, this change preserves the product Haar measure of the $w_j$. The remaining constraint is

$$
e^{-i\ell_jh_T/L}
=r_je^{-i\ell_jh_0/L}r_{j-1}^{-1}.
\tag{8}
$$

Multiplying (8) around the circle shows that $e^{-ih_T}$ and $e^{-ih_0}$ are conjugate. Since both $h_T,h_0$ lie in the chosen regular alcove, the ordinary closing requires $h_T=h_0$. Equation (8) then implies that every $r_j$ is the same $t\in T$: the total relation first places $r_0$ in the regular stabilizer $T$, after which each interval relation leaves it unchanged. Thus the actual seam is

$$
\boxed{\qquad
w_j=V_j(T)tV_j(0)^{-1},
\qquad t\in T,
\qquad h_T=h_0.
\qquad}
\tag{9}
$$

The residual variable $t$ has normalized Haar measure on $T$. Its representation in a matter amplitude is the actual residual-Gauss insertion; it must not be erased from that amplitude. Formula (9) does not set a current Brownian endpoint to zero or impose a loop condition on the current control.

At every fixed current cutoff, the endpoint frames are evaluations of one spatially smooth loop $\gamma_R$. Thus (9) comes from the genuine whole-circle seam

$$
w_R(x)=\gamma_R(T,x)t\gamma_R(0,x)^{-1}.
\tag{9a}
$$

It is not a separately interpolated collection of vertex values. The vector-current loop action used by the temporal theorem represents (9a) with its ordinary group multiplication law; the two chiral central cocycles cancel. Consequently the same seam can be retained in the actual finite-cutoff source amplitude. Its rough spatial limit and the corresponding enhanced sewing still require the local convergence argument.

For completeness, the measure statement can be made without manipulating a delta function on a conjugacy class. The exact coordinate pushforward of interval-holonomy-diffusion.md is

$$
J(h)dh\,\prod_{j=0}^{m-1}dV_j
\longmapsto\prod_jdU_j.
\tag{10}
$$

The vertex-gauge average is the orthogonal projection onto functions of $h$. On such functions every current vector field vanishes, and the lifted generator reduces exactly to (1), at every current cutoff. Haar disintegration of that projection has fiber $G^m/T$ and stabilizer measure $dt$. Recentring by (7) leaves the fiber measure unchanged. The induced return kernel is therefore $k_T(h,h)$ with measure $\mu(dh)$, and the conditional current-control measure is unchanged. The apparent orbit Jacobian is precisely the $J$ already present in (10); it creates no additional endpoint weight depending on the current noise.

This identifies the scalar reference torus law as the radial loop law times the original independent current white noise, with seam (9) retained. Initial gauge frames can be restored with normalized Haar measure as in the interval construction. The same reasoning applies to any fixed finite partition and any fixed current cutoff. Nonregular stabilizers are handled by the wall exhaustion below. A prescribed center-twisted return has a different endpoint relation and is not silently included in this ordinary-loop formula.

## Bounded density on a proper prefix

Let $\mathbb P_{\rm st}$ be the unconditioned radial process with initial law $\mu$, together with its independent current white noise $\xi$. Define the normalized radial loop law of duration $T$ by its finite-dimensional density

$$
\frac1{Z_T^{\rm rad}}
\mu(dh_0)
\prod_{j=1}^n k_{t_j-t_{j-1}}(h_{j-1},h_j)\mu(dh_j)
\,k_{T-t_n}(h_n,h_0),
\tag{11}
$$

for $0<t_1<\cdots<t_n<T$. The current noise remains independent and has its original white law on the time circle.

For $s=T-\delta<T$, the restriction of the joint loop law to the rotor and current-noise sigma algebra through time $s$ has exact Radon--Nikodym derivative

$$
\boxed{\qquad
\left.\frac{d\mathbb P_{\rm loop}}{d\mathbb P_{\rm st}}\right|_{\mathcal F_s}
=\frac{k_\delta(h_s,h_0)}{Z_T^{\rm rad}}.
\qquad}
\tag{12}
$$

Consequently,

$$
\mathbb E_{\rm loop}|X|^p
\leq\frac{C_\delta}{Z_T^{\rm rad}}
\mathbb E_{\rm st}|X|^p
\tag{13}
$$

for every $\mathcal F_s$-measurable $X$ and finite $p$. The same bound holds for probabilities. Its constant is independent of the spatial current cutoff, since neither the rotor nor (12) changes with that cutoff.

The full loop measure is not asserted absolutely continuous with respect to an unconditioned path over its entire duration. The nonzero omitted interval $\delta$ is essential. Both the radial loop and the white-noise time-circle law are invariant under a cyclic change of time origin. Thus (12)--(13) apply to any proper cyclic interval after choosing its starting point as the time origin.

## Wall cutoff estimate

Let $d_i(h)$ be the normalized affine-linear distance to alcove face $i$, and put $d(h)=\min_i d_i(h)$. Fix a smooth nonnegative $\phi$ with $\phi=1$ on $[0,1]$ and $\phi=0$ on $[2,\infty)$. Define

$$
f_\varepsilon(h)=\sum_i\phi(d_i(h)/\varepsilon).
\tag{14}
$$

It is nonnegative and at least one on $\{d\leq\varepsilon\}$. It is bounded by the number of alcove faces and supported on their $2\varepsilon$ strips.

For every face, the Haar density has a quadratic zero. On its strip it can be written $J(h)=d_i(h)^2a_i(h)$ with $a_i$ smooth and uniformly bounded together with its first derivatives. This remains valid at an intersection with other faces; those intersections only add zeros. Therefore

$$
\int f_\varepsilon\,d\mu\leq C_N\varepsilon^3,
\qquad
\int\Gamma(f_\varepsilon)\,d\mu\leq C_{N,\kappa}\varepsilon,
\tag{15}
$$

where $\Gamma(f)=\kappa|\nabla f|^2$. Moreover,

$$
\begin{aligned}
\int|\mathcal L_{\rm rad}f_\varepsilon|\,d\mu
&\leq\frac\kappa2
\int\bigl(J|\Delta f_\varepsilon|
+|\nabla J|\,|\nabla f_\varepsilon|\bigr)\,dh\\
&\leq C_{N,\kappa}\varepsilon.
\end{aligned}
\tag{16}
$$

Indeed, the first integrand is bounded by $C\varepsilon^{-2}d_i^2$ on a face strip, while the second is bounded by $C\varepsilon^{-1}(d_i+d_i^2)$. Their normal integrals have order $\varepsilon$. Summing over finitely many faces controls overlaps as well. The support of $\phi'$ stays away from the face itself, so these are legitimate smooth generator cutoffs under the inherited wall closure.

Let $\tau_\varepsilon=\inf\{t\geq0:d(h_t)\leq\varepsilon\}$. Under $\mathbb P_{\rm st}$, Itô's formula stopped at $t\wedge\tau_\varepsilon$ has an integrable martingale, by the energy bound in (15). Since $f_\varepsilon(h_{t\wedge\tau_\varepsilon})\geq1$ on $\{\tau_\varepsilon\leq t\}$, optional stopping and stationarity give

$$
\begin{aligned}
\mathbb P_{\rm st}(\tau_\varepsilon\leq t)
&\leq\mathbb E_{\rm st}f_\varepsilon(h_{t\wedge\tau_\varepsilon})\\
&\leq\int f_\varepsilon d\mu
+\mathbb E_{\rm st}\int_0^{t\wedge\tau_\varepsilon}
|\mathcal L_{\rm rad}f_\varepsilon(h_s)|\,ds\\
&\leq C_{N,\kappa}(\varepsilon^3+t\varepsilon).
\end{aligned}
\tag{17}
$$

Thus, for every fixed time horizon,

$$
\boxed{\qquad
\mathbb P_{\rm st}\left(\min_{0\leq s\leq t}d(h_s)\leq\varepsilon\right)
\leq C_{N,\kappa,t}\varepsilon.
\qquad}
\tag{18}
$$

The same proof holds for an initial law with density bounded by a constant relative to $\mu$; the Markov semigroup preserves that density bound.

Apply (13) to the wall event on a proper prefix. Cover the time circle by finitely many proper cyclic intervals, each leaving an omitted duration at least a fixed $\delta>0$. Cyclic stationarity and a union bound yield

$$
\boxed{\qquad
\mathbb P_{\rm loop}\left(\min_{0\leq s\leq T}d(h_s)\leq\varepsilon\right)
\leq C_{N,g,L,T}\varepsilon,
\qquad}
\tag{19}
$$

uniformly in the current cutoff. In particular, the ordinary rotor loop remains inside some random regular alcove domain on each finite time circle with probability one.

## Transfer of a local enhanced limit

Suppose $X_R$ and $X$ are local field/enhancement data constructed from the same rotor and current noise on an enlarged proper time interval. If their unconditioned convergence is proved in probability or in $L^p$, equation (13) transfers that convergence to the scalar torus reference law with the same spatial rate up to a fixed constant. No comparison of cutoff-dependent endpoint densities is required.

If the available estimate is localized to $d(h_s)\geq\varepsilon$ and has a polynomial regular-domain constant, the wall estimate makes the localization quantitative. For example, assume on a proper interval

$$
\mathbb E_{\rm st}\left[
|X_R-X|^p\,1_{\{\min d\geq\varepsilon\}}
\right]
\leq C\varepsilon^{-ap}R^{-\eta p}
\tag{20}
$$

with $a,\eta>0$. Then for every fixed threshold $u>0$,

$$
\mathbb P_{\rm loop}(|X_R-X|>u)
\leq C_u\varepsilon^{-ap}R^{-\eta p}+C\varepsilon.
\tag{21}
$$

Choosing $\varepsilon=R^{-\eta p/(ap+1)}$ gives a positive power rate. The same argument combines with separately controlled noise-norm strata. Moment convergence of a complete source amplitude additionally needs its established uniform integrability; it does not follow from (21) alone.

A finite cyclic cover transfers the protected local data, provided each construction is measurable in its enlarged proper interval or has an explicitly controlled smooth contribution from its complement. A globally nonlocal elliptic kernel is not automatically prefix measurable. Likewise, the actual seam (9), spin lift, and coupons must be transported when the time origin is changed. These requirements are retained rather than replaced by an assumption of independent local gauges.

The concrete contribution is the cutoff-independent torus bridge comparison and linear wall bound. They supply the conditioning and regular-domain removal needed by a local current-driven enhanced convergence theorem; they are not a replacement for that theorem.

## Weak-area source consequence

The linear wall probability is enough to remove a polynomial wall localization in the source variation estimate; all moments of the inverse wall distance are unnecessary. This consequence is useful once the common local geometric reconstruction has been supplied.

Let $W_R=e^{c_R}Z_{\mathcal N}(A_R)$ be the actual smooth source amplitude at a dyadic cutoff, with its prescribed common subtraction. The established smooth-history bound in [local-source-amplitude.md](local-source-amplitude.md) gives

$$
|W_R|\leq C_{\mathcal N}R^a,
\qquad c_R\leq a\log R+C.
\tag{22}
$$

Assume that the local source variation, after its actual finite-cover and quadratic interpolation, has the estimate

$$
\mathbb E_{\rm loop}
\left[|W_{2R}-W_R|\,1_{\{\min d\geq\varepsilon\}}\right]
\leq C R^{a-\eta}\varepsilon^{-M},
\qquad M<\infty,\quad\eta>0.
\tag{23}
$$

Polynomial additional rough-norm strata may be included by the same all-moment truncation used in rough-gauge-sewing.md. Equation (23) requires that geometric comparison; it is not inferred from a negative-regularity curvature norm alone. Its wall dependence has the form established for the actual frame and quadratic comparison in [current-driven-curvature.md](current-driven-curvature.md).

On the complementary event, (19) and (22) give directly

$$
\mathbb E_{\rm loop}
\left[|W_{2R}-W_R|\,1_{\{\min d<\varepsilon\}}\right]
\leq C R^a\varepsilon.
\tag{24}
$$

Choose $\varepsilon=R^{-\theta}$. Combining (23)--(24) gives

$$
\mathbb E_{\rm loop}|W_{2R}-W_R|
\leq C\left(R^{a-\eta+M\theta}+R^{a-\theta}\right).
\tag{25}
$$

Both exponents are negative whenever

$$
a<\theta<\frac{\eta-a}{M},
\qquad\text{equivalently}\qquad
\boxed{\quad a<\frac{\eta}{M+1}.\quad}
\tag{26}
$$

For $M=0$ the upper restriction on $\theta$ is absent and the condition is $a<\eta$. Thus a nonempty weak-area margin suffices to make the dyadic source sequence Cauchy in $L^1$, and hence uniformly integrable. This conclusion uses the actual source envelope and wall probability; it does not assume uniform integrability as another input.

If an $L^p$ version of (23) is available, the same calculation has bad-set contribution $CR^a\varepsilon^{1/p}$ and yields the margin $a<\eta/(pM+1)$. Only $L^1$ is needed to pass the source expectation. Once (23) is obtained for the actual canonical geometric approximants and transported source network, the remaining wall localization therefore introduces a smaller weak-area interval, not a separate zero-mode or bridge-law obstruction.
