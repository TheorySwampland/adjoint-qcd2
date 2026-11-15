# Curvature of the current-driven gauge frame

Date: 2026-11-15.

Status: an actual local reconstruction of the canonical current history in temporal gauge. Its current-dependent color rotation has a nonzero diagonal Stratonovich contraction. The complete cotangent sum equals the Haar-rotor drift and cancels it exactly. Including the independent constant Cartan noise therefore produces ordinary white curvature in the limit. The coupled frame converges locally with positive rates; combined with the adapted quadratic construction, this identifies its transverse field and quadratic enhancement on an unconditioned cylinder. The exact torus prefix comparison is supplied separately; a full canonical torus source integral still requires the common local geometric reconstruction, source sewing, and integrability estimate. The derivation awaits independent review.

This extends [white-current-frame.md](white-current-frame.md) beyond a rotation among a fixed finite set of independent current controls. The gauge frame below is driven by those same controls. It is never conditioned on as an independent Gaussian coefficient. The companion [interval-holonomy theorem](interval-holonomy-diffusion.md) identifies its gauge-invariant finite-graph law without selecting a local gauge.

## Actual stochastic coordinate

Use the real compact Lie algebra with its invariant positive inner product, writing the constant spatial connection as $A_x=H/L$. Here $H$ is anti-Hermitian; multiplication by $i$ converts it isometrically to the Hermitian alcove convention of coulomb-holonomy-diffusion.md. Write $a_\alpha(H)$ for its real root angle and

$$
J(H)=\prod_{\alpha>0}4\sin^2\frac{a_\alpha(H)}2,
\qquad
D_H=\partial_x+[H/L,\cdot].
\tag{1}
$$

Let $e_a(x)$ be the calibrated real orthonormal Fourier/color basis of the nonzero range of $D_H$. The basis labels can be held fixed on an open alcove. Let $P_R$ retain a real symmetric integer window, including every soft root mode; $P_R\uparrow I-P_0$, where $P_0$ is the constant Cartan projection. The positive-root and covariant-inverse factorizations have the same canonical white-time generator, as already proved in white-current-frame.md.

The rotor and the nonzero-current coordinates have independent Brownian drivers. In the scalar reference history,

$$
dH_t=g\sqrt L\,dB_t
+\frac{g^2L}{2}\nabla\log J(H_t)\,dt,
\tag{2}
$$

where $B$ is standard Cartan Brownian motion. For the current coordinates $W^a$, define the actual loop frame by

$$
dq_R(t,x)
=q_R(t,x)\circ
g\sum_{a\in R}(D_{H_t}^{-1}e_a)(x)\,dW_t^a,
\qquad q_R(0,x)=1.
\tag{3}
$$

Initially work up to the exit of $H$ from a fixed regular compact alcove domain $\Omega$. The inverse in (3) is then smooth and bounded in $H$ at each retained mode. Every finite-$R$ frame is smooth and periodic in $x$. Its vector-current implementation is precisely the smooth loop action used by the fixed-current temporal theorem. In another source frame, the inherited mechanical connection is transported with it; no new flat connection is chosen.

The temporal component before this gauge transformation is

$$
A_{t,R}\,dt
=g\sum_{a\in R}D_{H_t}^{-1}e_a\circ dW_t^a.
\tag{4}
$$

Under the convention $A^q=qAq^{-1}-dq\,q^{-1}$, equation (3) makes $A_{t,R}^{q_R}=0$. For jointly smooth approximants to the independent drivers, the curvature identity is exactly

$$
F_R^{q_R}
=\operatorname{Ad}_{q_R}
\left(\frac{dH_t}{L}-g\sum_{a\in R}e_a\circ dW_t^a\right).
\tag{5}
$$

The joint canonical Brownian enhancement supplies its Stratonovich limit. Rotor/current cross variation is zero. Temporal smoothing is not replaced by an independent noise after applying $q_R$.

## The diagonal contraction

Put $O_R=\operatorname{Ad}_{q_R}$. Passing the second term of (5) to Itô form gives

$$
-g\sum_a O_Re_a\circ dW^a
=-g\sum_a O_Re_a\,dW^a
-\frac{g^2}{2}O_R\tau_R(H)\,dt,
\tag{6}
$$

where

$$
\tau_R(H)
=\sum_{a\in R}
[(D_H^{-1}e_a)(x),e_a(x)].
\tag{7}
$$

Complete real Fourier planes make the sum independent of $x$. Formula (7) is a finite Lie-algebra vector at every fixed cutoff. It is not the affine central scalar of the fermion normal-ordering prescription.

The complete contraction can be evaluated at every rank. Choose an orthonormal real root plane $X_\alpha,Y_\alpha$ with

$$
[H,X_\alpha]=a_\alpha Y_\alpha,
\qquad [H,Y_\alpha]=-a_\alpha X_\alpha.
\tag{8}
$$

Let $\mathsf J_\alpha X_\alpha=Y_\alpha$. Invariance of the inner product gives

$$
[X_\alpha,Y_\alpha]=\alpha^\sharp,
\tag{9}
$$

where $\langle\alpha^\sharp,H\rangle=a_\alpha(H)$. In this plane, the symmetric Fourier diagonal of the inverse covariant derivative is

$$
G_{R,\alpha}(x,x)
=-s_R(a_\alpha)\mathsf J_\alpha,
\qquad
s_R(a)=\sum_{n=-R}^{R}\frac1{2\pi n+a}.
\tag{10}
$$

Different calibrated windows give the same limit after their bounded edge shifts. The root contribution to (7) is

$$
[-s_RY_\alpha,X_\alpha]
+[s_RX_\alpha,Y_\alpha]
=2s_R(a_\alpha)\alpha^\sharp.
\tag{11}
$$

Nonzero Cartan Fourier modes contribute zero because their color brackets vanish. The paired cotangent partial fraction yields

$$
\lim_{R\to\infty}s_R(a)=\frac12\cot\frac a2.
\tag{12}
$$

Hence the full contraction is

$$
\boxed{\qquad
\tau_\infty(H)
=\sum_{\alpha>0}\cot\frac{a_\alpha(H)}2\,\alpha^\sharp
=\nabla\log J(H).
\qquad}
\tag{13}
$$

The coefficient in (13) is fixed by the real electric covariance. Retaining only a hard band, discarding a soft root pole, or using a one-sided complex ordering would not justify this identity.

There is a uniform tail estimate. Pairing $n$ and $-n$ gives

$$
\frac1{2\pi n+a}+\frac1{-2\pi n+a}
=\frac{2a}{a^2-(2\pi n)^2}.
\tag{14}
$$

After the finitely many possible soft indices are retained, its sum and every fixed derivative in $a$ are $O(R^{-1})$, uniformly over the compact alcove. The wall poles in $\nabla\log J$ are already present in $\tau_R$ and cancel from their difference. In particular,

$$
\sup_H|\nabla\log J(H)-\tau_R(H)|
\leq C_N/R.
\tag{15}
$$

## Cancellation with the rotor

The Cartan noise in (2), divided by $L$, is the normalized constant spatial mode $gP_0d\mathcal W$. It has no quadratic covariation with $O_R$: the stochastic differential in (3) contains only the independent current drivers. Combining (2), (5), and (6) gives

$$
\boxed{\qquad
F_R^{q_R}
=gO_R\bigl(P_0d\mathcal W-P_Rd\mathcal W\bigr)
+b_R\,dt,
\qquad
b_R=\frac{g^2}{2}O_R
(\nabla\log J-\tau_R).
\qquad}
\tag{16}
$$

Here $P_0\mathcal W$ and $(I-P_0)\mathcal W$ are independent parts of one real cylindrical space-time white-noise driver. The sign on the nonzero range is an orthogonal deterministic change of its coordinates. It may be absorbed into that part of $\mathcal W$ once and for all.

Equation (15) implies $|b_R|\leq C_Ng^2/R$ pointwise, including the approach to a wall. The surviving finite-cutoff drift is explicit and vanishes. In the complete limit the nonzero diagonal contraction cancels the Haar repulsion; it is not correct to assert that each of those terms vanishes separately.

This also explains the omitted-Cartan correction in [spatial-current-projection.md](spatial-current-projection.md). The nonzero current noise alone has covariance $I-P_0$, not the identity. Only the physical rotor supplies the missing covariance in (16). Its finite quadratic contribution must be included before comparing with full white curvature.

## Convergence of the coupled frame

On a fixed regular domain $\Omega$, the covariant inverse kernels obey the elementary Fourier estimates

$$
\begin{aligned}
\sum_a|(D_H^{-1}e_a)(x)|^2&\leq C_\Omega,\\
\sum_a|(D_H^{-1}e_a)(x)-(D_H^{-1}e_a)(y)|^2
&\leq C_\Omega|x-y|,\\
\sum_{a\notin R}|(D_H^{-1}e_a)(x)|^2
&\leq C_N/R.
\end{aligned}
\tag{17}
$$

The first bound includes the finitely many soft denominators. For the second, split the Fourier sum at $|n|\asymp|x-y|^{-1}$ and use the increment of $e^{2\pi inx/L}$. The third involves only hard frequencies and is uniform in $H$. Bounds for a fixed number of $H$ derivatives hold on $\Omega$ as well.

The compact-group equations (3) are driven on the same probability space for all $R$. Standard Itô estimates, or the compact-group parameter insertion formula, give their spatial and temporal increment bounds from (17). The tail coupling gives pointwise convergence with an $R^{-1/2}$ noise bound. Kolmogorov and interpolation then imply, after a strict regularity loss,

$$
\|O_R-O\|_{L^p(C^\alpha([0,T]\times S^1))}
\leq C_{p,\alpha,\Omega}R^{-\eta},
\qquad \alpha<\frac12,\quad \eta>0,
\tag{18}
$$

for every fixed finite $p$. A smooth extension of the coefficients outside $\Omega$ proves the estimate before restriction to the event that the rotor stays in $\Omega$; no differentiability of an exit-time indicator is used. Constants here may depend on that regular domain. Equation (18) is not claimed uniformly as the wall distance tends to zero.

The rotor almost surely stays off the walls on every fixed compact time interval when started in the regular alcove. This follows from its inherited zero-capacity wall closure, or from the compact-group radial realization. Exhausting regular domains consequently yields global convergence in probability of the coupled continuous frames, in slightly weaker Hölder exponents. No all-moment bound on their inverse wall distance is inferred.

## White curvature and its local enhancement

Write the martingale part of (16), after its fixed sign change, as

$$
dM_R=O_R(P_0+P_R)d\mathcal W.
\tag{19}
$$

Its covariance operator at each time is the orthogonal projection $O_R(P_0+P_R)O_R^*$, and is bounded by the identity. Equation (18), first on a regular domain and then in probability, implies convergence against every smooth test to

$$
dM=O\,d\mathcal W.
\tag{20}
$$

For deterministic spatial tests $f,h$, the limiting covariation is

$$
d[M(f),M(h)]_t
=\langle O_t^*f,O_t^*h\rangle_{L^2_x}dt
=\langle f,h\rangle_{L^2_x}dt.
\tag{21}
$$

Finite-dimensional Lévy characterization, consistently over spatial tests, proves that $M$ is ordinary space-time white noise. Orthogonality and adaptedness suffice. Independence of $O$ and $\mathcal W$ is neither true nor needed. Thus (16) reconstructs ordinary white curvature in temporal gauge on the unconditioned cylinder, with the correct shared holonomy process.

There is a stronger local comparison. For a protected elliptic reconstruction $\mathsf L$ of order $-1$ and its deterministic polarization kernel $\mathsf A=\mathsf L^*\chi\Pi\chi\mathsf L$, the quadratic of $\mathsf L M_R$ splits into a double Itô integral and an equal-time spatial trace. The double integral is controlled by the Hilbert--Schmidt norm of $\mathsf A$, since all instantaneous covariance operators in (19) are contractions. The equal-time kernel has spatial order $-1$ and scalar principal color symbol. Its recutting trace converges to the same subtraction under any positive spatial Hölder control of $O_R$; this does not require conditioning on $O_R$.

The full argument and its rates are recorded in [adapted-current-enhancement.md](adapted-current-enhancement.md). Applied to (18)--(19), it gives the standard centered quadratic enhancement of $\mathsf L M$ on each regular rotor domain. The bounded drift $b_R$ in (16) contributes a vanishing smoother term after $\mathsf L$. Exhaustion therefore gives the same enhanced limit in probability for the actual unconditioned current-driven cylinder. This is stronger than the finite-graph law alone, and differs from assuming that an arbitrary weak connection limit has a prescribed quadratic enhancement.

## Polynomial dependence on wall distance

The domain constants needed for this comparison need not be estimated by an exponential Gronwall factor. Let $q^\theta$ solve (3) with smoothly interpolated right-increment profiles $v_a^\theta$, retaining the same rotor path and Brownian drivers, and set

$$
Z^\theta=(\partial_\theta q^\theta)(q^\theta)^{-1}.
\tag{22}
$$

Differentiating the Stratonovich equation gives the exact left-logarithmic variation

$$
dZ^\theta
=\sum_a\operatorname{Ad}_{q^\theta}\partial_\theta v_a^\theta\circ dW^a.
\tag{23}
$$

There is no linear equation with an unknown $Z^\theta$ on the right. For the spatial or cutoff interpolations used here, the profiles depend on the independent rotor but have zero covariation with the current drivers. Therefore the Itô drift in (23) is exactly

$$
\frac12\sum_a
\operatorname{Ad}_{q^\theta}
[v_a^\theta,\partial_\theta v_a^\theta],dt.
\tag{24}
$$

Adjoint matrices are isometries. The martingale inequality and Cauchy--Schwarz bound the variation by

$$
\begin{aligned}
\|\sup_{t\leq T}|Z_t^\theta|\|_p
\leq C_p\bigg[
&\left\|\left(\int_0^T\sum_a
|\partial_\theta v_a^\theta|^2dt\right)^{1/2}\right\|_p\\
&+\left\|\int_0^T
\left(\sum_a|v_a^\theta|^2\right)^{1/2}
\left(\sum_a|\partial_\theta v_a^\theta|^2\right)^{1/2}dt\right\|_p
\bigg].
\end{aligned}
\tag{25}
$$

On the event that the rotor remains at distance at least $d>0$ from all walls, the Fourier estimates (17) and their interpolation versions have bounds polynomial in $d^{-1}$. Taking $v^\theta=(1-\theta)v(x)+\theta v(y)$ proves the required spatial increment estimate; interpolation between the $R$ and $R'$ profiles proves the coupled cutoff estimate. Since $\partial_\theta q^\theta=Z^\theta q^\theta$ and $q^\theta$ is unitary, integration over $\theta$ preserves these polynomial bounds. The same argument applies to the adjoint representation.

Kolmogorov and Hölder interpolation use fixed strict exponents and therefore preserve a finite power of $d^{-1}$. For each such choice and finite $p$, there are finite $M,\eta>0$ such that the regular-domain version of (18), and the associated field and quadratic comparison, are bounded by

$$
C_p d^{-M}R^{-\eta}.
\tag{26}
$$

This proves polynomial localization for the estimates actually used here. It does not assert a moment of $d^{-1}$, and does not differentiate the rotor path with respect to its own Brownian driver. The latter is unnecessary because the quadratic theorem uses adapted martingale estimates instead of conditioning on the gauge frame or differentiating it in Malliavin calculus.

## Boundary of the result

The complete current controls now have a local curvature construction with an explicit cancellation, a shared white-noise law, and a local enhanced comparison. In parallel, interval-holonomy-diffusion.md identifies every fixed rectangular gauge-invariant graph law and its actual vertex-gauge closure. The field law is no longer being inferred from only the two fundamental torus holonomies.

The [rotor loop comparison](rotor-loop-comparison.md) now supplies the exact conditioning datum: every proper time prefix has a bounded cutoff-independent density, the actual endpoint seam is retained, and the loop wall-approach probability is $O(d)$. It therefore transfers the prefix-measurable local comparisons above to the torus. The polynomial bound (26) can be combined with that wall probability instead of assuming moments of the inverse wall distance.

These conclusions have not yet been combined into the required *conditioned torus source expectation*. A common local geometric connection and its iterated spatial transport must be reconstructed from the same martingale curvature approximants; the transverse field $\mathsf L M_R$ alone is not the nonlinear Coulomb representative. Protected local kernels, their smooth complementary contribution, and the transported source seam must then be carried through that reconstruction. The source variation theorem finally needs a quantitative integrability estimate for those actual conditioned canonical approximants. Convergence in probability alone does not supply it.

A common finite scalar may cancel in the eventual normalized source ratio. The drift (7) is not such a scalar, and its cancellation had to be proved before that observation became relevant. The present result establishes the local current-dependent comparison rather than declaring the full weak-area canonical ratio, nonzero mass coefficient, or sine equality proved.
