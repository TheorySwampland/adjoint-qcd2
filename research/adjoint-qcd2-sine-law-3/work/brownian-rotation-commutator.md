# A Brownian rotation and the elliptic current kernel

Status: a positive-regularity commutator for a compact-group Brownian color rotation of white curvature, including its coupled Wong–Zakai approximants. A vertical band indicator is permitted, so the statement applies separately on each side of an axial torus seam. The finite anticipating correction is retained. This supplies a quadratic-enhancement input beyond rough-additive convergence; it does not identify a finite-cutoff probability law or canonical fermion integral. The derivation awaits independent review.

## Setup

Use a fixed rectangle with coordinates \(z=(x,y)\), an orthonormal basis \(e_a\) of \(\mathfrak{su}(N)\), and Lie-algebra-valued white noise \(\xi\). Normalize the vertical interval to length one and put

\[
W^a_t=\int_0^t\int_0^1\xi^a(ds,dy),
\qquad
dv_t=v_t\circ dW_t,
\qquad O_t=\operatorname{Ad}_{v_t}.
\tag{1}
\]

Initially the group element \(v_0\) is fixed. Write \(A_a=\operatorname{ad}_{e_a}\), so \(A_a\) is skew and \(A_ae_a=0\). Let \(m(y)\) be a fixed vertical band indicator, or a bounded piecewise smooth function with finitely many jumps. The rotated curvature is

\[
\eta(dx,dy)=m(y)O_x\circ\xi(dx,dy).
\tag{2}
\]

Its Stratonovich-to-Itô contraction is \(\sum_a O_xA_ae_a=0\). Thus (2) is the adapted Itô integral. Orthogonality preserves its white-noise covariance; independence of \(O\) and \(\xi\) is not assumed.

Let \(L\) be a localized translation-invariant operator of order \(-1\), such as a component of \(\mathrm d^*\Delta^{-1}\), with a smooth infrared cutoff. Its kernel satisfies

\[
|K(z)|\leq C|z|^{-1},
\qquad |\nabla K(z)|\leq C|z|^{-2}.
\tag{3}
\]

Smooth kernel remainders may be added. The difference

\[
R=L\eta-O\,L(m\xi)
\tag{4}
\]

has a function-valued realization, and on any protected observation rectangle,

\[
\boxed{\qquad
R\in L^p(\Omega;C^r)
\quad\text{for every }r<\frac12,\ p<\infty.
\qquad}
\tag{5}
\]

The positive exponent can be chosen larger than the small negative regularity used for the quadratic polarization.

## The finite anticipating correction

Let \(\delta\) denote divergence on the white-noise Gaussian space, with Cameron–Martin space \(\mathcal H=L^2(dx\,dy;\mathfrak g)\). Define

\[
F_z(w)=K(z-w)m(w_y)\bigl(O_{w_x}-O_{z_x}\bigr).
\tag{6}
\]

Color contraction with the white-noise coordinate is understood. The divergence product formula gives the precise version of (4):

\[
\boxed{\quad
R(z)=\delta(F_z)-I(z),
\qquad
I(z)=\sum_a\int K(z-w)m(w_y)
D_{w,a}O_{z_x}\,e_a\,dw.
\quad}
\tag{7}
\]

The first term in \(L\eta\) is adapted. Moving the observation-point factor \(O_{z_x}\) through the second integral produces \(I\). It is a finite random drift, not an additional ultraviolet counterterm.

In the right-increment convention of (1), the derivative insertion is

\[
D_{(s,u),a}O_t
=\mathbf1_{s<t}\,
O_sA_aO_s^{-1}O_t.
\tag{8}
\]

The normalized vertical averaging factor is understood. All adjoint matrices are isometries. Since \(A_ae_a=0\),

\[
\|D_{(s,u),a}O_t\,e_a\|_{L^p}
\leq C_p|t-s|^{1/2}
\quad(s<t).
\tag{9}
\]

Indeed, subtract \(e_a\) from \(O_s^{-1}O_te_a\) before applying \(A_a\). The same insertion formula and Brownian increment estimates imply

\[
\|O_t-O_s\|_{\mathbb D^{1,p}}
\leq C_p|t-s|^{1/2}.
\tag{10}
\]

The Cameron–Martin norm includes an interval of length \(|t-s|\), where only one indicator in (8) is nonzero, and the ordinary Brownian increment on the common interval. Both give (10).

Equations (3) and (9) make \(I(z)\) absolutely integrable in every finite \(L^p\). Splitting an observation increment into the kernel difference, the common derivative interval, and the interval between the observation times gives

\[
\|I(z)-I(z')\|_p
\leq C_p|z-z'|^{1/2}
\bigl(1+|\log|z-z'||\bigr).
\tag{11}
\]

The derivative-interval contribution has an integrable \(|z-w|^{-1}\) kernel. A bounded band indicator causes no change.

## The commutator gain

Set \(h=|z-z'|\leq1/4\). A near/far split yields

\[
\|F_z-F_{z'}\|_{\mathbb D^{1,p}(\mathcal H)}
\leq C_p\bigl(h\log(2/h)\bigr)^{1/2}.
\tag{12}
\]

In radius-\(2h\) balls around the singularities, the squared kernel times the squared color increment integrates as

\[
\int_0^{O(h)}r^{-2}r\,r\,dr=O(h).
\]

Outside those balls, the kernel difference is \(O(hr^{-2})\), producing \(O(h)\) after squaring and integrating against the color increment. The remaining difference \(O_{z_x}-O_{z'_x}\) has squared size \(O(h)\); the far kernel square integrates as \(\int_h^1dr/r\). This is the logarithm in (12). Equation (10) gives the same estimate for the Malliavin derivative. The observation-point estimate never differentiates \(m\).

Meyer's divergence inequality,

\[
\|\delta(F)\|_p
\leq C_p\|F\|_{\mathbb D^{1,p}(\mathcal H)},
\tag{13}
\]

then applies. The divergence continuity theorem is, for example, [Nualart, Proposition 1.5.7](https://doi.org/10.1007/3-540-28329-3). Equations (11)–(13) give all finite moment increment bounds with every exponent below \(1/2\). Kolmogorov's theorem in two observation dimensions proves (5), taking a higher moment first and then reducing to the desired \(p\).

## The same Wong–Zakai approximants

Smooth first in the horizontal variable. Let \(\rho_\varepsilon^x\) be a fixed compactly supported symmetric mollifier, put \(\xi_\varepsilon=\rho_\varepsilon^x*\xi\), and solve the smooth ordinary differential equation for \(v_\varepsilon\) driven by the corresponding \(W_\varepsilon\). Write \(O_\varepsilon=\operatorname{Ad}_{v_\varepsilon}\). Define

\[
R_\varepsilon
=L(mO_\varepsilon\xi_\varepsilon)
-O_\varepsilon L(m\xi_\varepsilon).
\tag{14}
\]

The rotation and noise are coupled. Horizontal smoothing commutes with \(m(y)\).

Only a nonoptimal positive Brownian approximation rate is needed. For some \(\theta>0\) and every finite \(p\),

\[
\sup_t\|O_\varepsilon(t)-O(t)\|_{\mathbb D^{1,p}}
\leq C_p\varepsilon^\theta,
\qquad
\|O_\varepsilon(t)-O_\varepsilon(s)\|_{\mathbb D^{1,p}}
\leq C_p|t-s|^{1/2}.
\tag{15}
\]

The Gaussian rough-path estimate for mollifier approximations is given in [Friz–Riedel, Section 6.1](https://www.numdam.org/article/AIHPB_2014__50_1_154_0.pdf). Here the derivative estimate is especially direct: differentiating the smooth group equation gives the convolution of the insertion in (8), with \(O\) replaced by \(O_\varepsilon\). The short endpoint interval has Cameron–Martin norm \(O(\varepsilon^{1/2})\); on the common interval its difference is bounded by the ordinary solution approximation and Brownian increments. Adjoints in the insertion are isometries, so these bounds retain finite moments and do not require an inverse group Jacobian. Quantitative Wong–Zakai convergence in Malliavin Sobolev norms for smooth bounded vector fields is also established in [Inahama, Theorem 7.6](https://arxiv.org/html/2304.01449v2#S7); the insertion formula gives the first-derivative specialization used here for horizontal convolution.

The exact divergence decomposition of (14) has kernel

\[
F_{\varepsilon,z}
=(\rho_\varepsilon^x)^*
\left[K(z-w)m(w_y)
\bigl(O_\varepsilon(w_x)-O_\varepsilon(z_x)\bigr)\right].
\tag{16}
\]

Its trace term comes from differentiating the two rotations before contraction with the smoothing kernel. The observation-point part tends to \(-I(z)\). In the other part, the derivative insertion lies within \(O(\varepsilon)\) of the point where the rotation and smooth noise are evaluated. Its leading contraction is \(A_ae_a=0\), and its remainder is \(O_{L^p}(\varepsilon^{1/2})\). After integration against \(K\), it tends to zero. It produces neither a divergent scalar nor an additional finite diagonal anomaly.

There are two errors in (16). For the replacement of \(O_\varepsilon\) by \(O\), (10) and (15) give

\[
\|\Delta O(w_x)-\Delta O(z_x)\|_{\mathbb D^{1,p}}
\leq C_p\min\bigl(\varepsilon^\theta,
|w_x-z_x|^{1/2}\bigr).
\tag{17}
\]

The radial integral is therefore
\(O(\varepsilon^\theta\sqrt{\log(2/\varepsilon)})\).
For the smoothing of the limiting kernel, the near/far split also gives its \(H^s(dw)\) norm in \(\mathbb D^{1,p}\), for each \(s<1/2\). The finitely many jumps of \(m\) permit exactly that range. The resulting mollifier error has a positive power rate. The trace terms converge with a positive rate by (8), splitting off the short endpoint strip before using the kernel bound.

Thus \(R_\varepsilon(z)\to R(z)\) in every finite \(L^p\), uniformly in the observation point, with a positive rate after absorbing logarithms. The increment estimate (12) remains uniform for the approximants. Interpolation between that uniform spatial estimate and the pointwise cutoff rate, using a higher moment in Kolmogorov's theorem, proves

\[
\boxed{\qquad
\|R_\varepsilon-R\|_{L^p(C^r)}
\leq C_{p,r}\varepsilon^{\eta_{p,r}},
\qquad r<\frac12,\quad \eta_{p,r}>0.
\qquad}
\tag{18}
\]

No endpoint \(r=1/2\) statement is made. A common vertical smoothing after the rotation preserves (18): \(O_\varepsilon\) depends only on \(x\), so it commutes with that smoothing and the new remainder is the vertical smoothing of \(R_\varepsilon\).

## Consequence for the seam quadratic

For each fixed vertical band, (14) is the actual same-approximation decomposition

\[
L(mO_\varepsilon\xi_\varepsilon)
=O_\varepsilon\zeta_{m,\varepsilon}+R_\varepsilon,
\qquad
\zeta_{m,\varepsilon}=L(m\xi_\varepsilon).
\tag{19}
\]

The leading field is a rotation of a *linear Gaussian* field and the remainder has positive regularity. The indicator is retained inside that Gaussian field; no discontinuous rotation across the vertical seam is declared \(C^\alpha\).

For finitely many disjoint bands, apply (19) separately and sum. Gaussian fields from different bands have zero cross covariance; their cross quadratic products have the usual Gaussian Wick limit with no diagonal mean subtraction. The positive Hölder rotation coefficients can multiply those enhanced products, even though they depend on the same noise. Diagonal quadratic counterterms are unchanged by orthogonality. The finite sum therefore supplies the rotated-Gaussian-plus-positive-remainder input needed for the seam polarization calculation.

An initial constant \(V\) acts by a constant orthogonal matrix on both sides of (19), leaving the remainder norm unchanged. The identity and convergence can consequently be chosen simultaneously for all such constants and evaluated afterwards at a random boundary holonomy. This does not differentiate that random initial value inside the Gaussian argument or assume its Malliavin moments.

The same estimates are uniform when the rotation is \(O_xS_d(x)\), where \(S_d\) is a deterministic smooth orthogonal profile depending smoothly on a parameter \(d\) in a compact set; the estimates also hold after finitely many parameter derivatives. There is one convention to retain: its diagonal Stratonovich correction is generally \(\tfrac12 m(y)O_x\sum_a A_aS_d(x)e_a\), which need not vanish. It is a finite bounded-coefficient drift, whose image under \(L\) is smoother than the required remainder, and is included in (7). If \(S_0=I\), this extra drift is \(O(|d|)\). Parameter-Sobolev estimates on the compact parameter set therefore allow simultaneous evaluation at a future-dependent random \(d_\varepsilon\to0\), with the same limit and with the additional convergence error controlled by \(|d_\varepsilon|\); no Malliavin derivative of \(d_\varepsilon\) is taken. This is the version needed for a small smooth endpoint repair of a boundary holonomy.

The finite drift \(I\) in (7) remains part of \(R\). Its vanishing does not follow from the diagonal Stratonovich cancellation. Retaining it is essential when the same observation-point rotation is used in the fermion quadratic response.

