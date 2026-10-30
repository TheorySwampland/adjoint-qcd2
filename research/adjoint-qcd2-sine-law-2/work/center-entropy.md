# Annealed entropy of a distributed center insertion

Date: 2026-10-29. Status: an exact Haar-preserving center-insertion flow and a continuum-scale bound for its gauge contribution to relative entropy. The bound holds under the full conjugation-invariant gauge-integrated measure, even when weighted by a positive adjoint fermion factor. The remaining entropy is an explicitly isolated annealed fermion response. No bound on that response, boundary-transfer contraction, or positive string tension is claimed.

## Finite measure and convention

Work first at a fully finite two-dimensional Euclidean heat-kernel regulator. In rooted planar plaquette coordinates $U_1,\ldots,U_n\in G=\mathrm{SU}(N)$, product Haar measure is the gauge-fixed reference measure and the gauge density is

$$
\prod_{r=1}^nK_{t_r}(U_r),
\qquad
\partial_tK_t=\Delta_GK_t.
\tag{1}
$$

The metric on $G$ is bi-invariant. Let $W(U)>0$ be the finite canonically oriented massive adjoint-Majorana factor, with any additional gauge coordinates retained if needed. The normalized measure is

$$
d\mu=Z^{-1}e^{-S_g(U)-S_f(U)}dU,
\qquad
S_g=-\sum_r\log K_{t_r}(U_r),
\quad S_f=-\log W.
\tag{2}
$$

The theorem below only requires positivity, smoothness at the finite regulator, and invariance under simultaneous conjugation of all retained variables. It does not assume a pointwise determinant-ratio bound. Every scalar normalization of $W$ cancels from the entropy formulas.

For a simply connected lattice, the standard tree gauge gives these independent Haar coordinates. A block boundary loop is the ordered product of its rooted plaquettes, up to an irrelevant overall conjugation. Global product constraints can instead be retained by using the paired insertion described below.

## Exact triangular flow

Choose $H\in\mathfrak{su}(N)$ with $e^H=z\in Z_N$, and real increments $\delta_r$. Put

$$
G_0=1,\qquad G_r=U_1\cdots U_r,
\qquad a_r=\sum_{j=1}^r\delta_j.
$$

Define

$$
\boxed{\quad
(T_sU)_r=G_{r-1}^{-1}e^{s\delta_rH}G_{r-1}U_r.
\quad}
\tag{3}
$$

The preceding $G_{r-1}$ is formed from the original coordinates. Induction gives the exact prefix identity

$$
G_r(T_sU)=e^{sa_rH}G_r(U).
\tag{4}
$$

The map is triangular: with the earlier coordinates held fixed, each $U_r$ is left-translated by a fixed group element. Its Jacobian relative to product Haar measure is therefore one. Equation (4), and commutativity of the exponentials of $H$, also imply

$$
T_sT_u=T_{s+u},\qquad T_s^{-1}=T_{-s}.
\tag{5}
$$

For each coordinate the conjugated axis $G_{r-1}^{-1}HG_{r-1}$ is constant along this flow. Thus its path is a group geodesic of speed $|\delta_r|\|H\|$.

If a consecutive block of plaquettes has total increment one, its boundary holonomy is multiplied by $z$ at $s=1$. This is true even if earlier increments are nonzero: the intervening prefix factors cancel, and $e^H=z$ is central. Hence a Wilson character of N-ality $k$ enclosing that block acquires the factor $z^k$.

For a single block with free outer holonomy, take total increment one. To preserve a fixed global product constraint, place total increment $+1$ in one block and $-1$ in a disjoint block. Then $a_n=0$, so (4) preserves the total product for every $s$. The product-Haar preservation disintegrates to the fixed-product fibers. On a closed lattice this paired version is the appropriate starting point; a single unpaired insertion is not silently assumed to preserve a torus constraint.

## Heat-kernel semiconvexity

Hamilton's [*A matrix Harnack estimate for the heat equation*, Corollary 4.4](https://doi.org/10.4310/CAG.1993.v1.n1.a6) states, for a positive solution of $\partial_tu=\Delta u$ on a compact manifold with nonnegative sectional curvature and parallel Ricci tensor,

$$
\nabla^2\log u\geq-\frac1{2t}\,\mathsf g.
\tag{6}
$$

The original paper's [transcription](https://doczz.net/doc/7681685/a-matrix-harnack-estimate-for-the-heat-equation) includes the main theorem and Corollary 4.4. A compact group with a bi-invariant metric satisfies the geometric hypotheses. Apply (6) to the positive heat kernel, using a positive time shift and then letting that shift vanish if necessary. Therefore

$$
\nabla^2[-\log K_t]\leq\frac1{2t}\,\mathsf g.
\tag{7}
$$

The normalization of time matters. For a heat equation with generator $\tfrac12\Delta$, the corresponding constants are twice those displayed here.

Along (3), (7) gives the pointwise action estimate

$$
S_g(T_sU)-S_g(U)
\leq s\,X_HS_g(U)
+\frac{s^2\|H\|^2}{4}\sum_r\frac{\delta_r^2}{t_r},
\tag{8}
$$

where $X_H$ is the Haar-divergence-free generator of $T_s$.

## Annealed gauge bound

The first-order gauge term in (8) has zero expectation under any simultaneously conjugation-invariant measure $\mu$. Indeed, its expectation is a linear functional of $H$. Conjugating every configuration by $g$ replaces that functional's argument by $\operatorname{Ad}(g^{-1})H$. Invariance of $\mu$ therefore makes the functional adjoint invariant. Since $\mathfrak{su}(N)$ has no nonzero adjoint-invariant linear functional,

$$
\mathbb E_\mu[X_HS_g]=0.
\tag{9}
$$

This uses the actual weighted measure, not the pure-gauge measure. In particular it remains true with the massive positive Majorana factor present. Combining (8)–(9) gives

$$
\boxed{\quad
\mathbb E_\mu[S_g(T_sU)-S_g(U)]
\leq s^2\mathcal E_g,
\qquad
\mathcal E_g=\frac{\|H\|^2}{4}\sum_r\frac{\delta_r^2}{t_r}.
\quad}
\tag{10}
$$

For one block with $\sum\delta_r=1$, Cauchy–Schwarz gives

$$
\sum_r\frac{\delta_r^2}{t_r}\geq\frac1{\sum_rt_r},
$$

with equality for $\delta_r=t_r/\sum_jt_j$. Thus the optimized cost is

$$
\boxed{\mathcal E_g=\frac{\|H\|^2}{4\sum_rt_r}.}
\tag{11}
$$

When $t_r=cg^2A_r$, this is $\|H\|^2/(4cg^2A_{\mathrm{block}})$, independent of refinement. A prescribed smooth profile instead gives the corresponding finite quadratic profile integral. A vortex–antivortex pair costs the sum of (11) for its two blocks.

This is an annealed bound around arbitrary backgrounds in the interacting measure. It improves on evaluating the gauge action only on an isolated vortex. No local gauge-action moment is needed for the gauge part itself.

## Exterior and conditional qualification

The increments in (3) alter only the chosen plaquette variables; the gauge-action difference is supported there. At $s=1$, the block's adjoint boundary holonomy is unchanged because $z$ is central. A tree/dual-cut reconstruction adapted to the block can identify the exterior adjoint connection up to a gauge transformation, leaving a center discontinuity in a fundamental lift. This is the endpoint property relevant to adjoint matter.

One must not infer that all exterior fundamental link coordinates remain fixed in an arbitrary axial gauge. Nor does (3) imply that the fermion operator derivative $X_HD$ is supported only in the block throughout the interpolation: for $0<s<1$ the inserted boundary holonomy is generally noncentral. The interpolation may have a pure-gauge string or an exterior holonomy effect. Any determinant trace estimate must retain that geometry.

Equation (9) is fully annealed. A conditional measure at fixed arbitrary exterior matrix values need not be invariant under simultaneous conjugation, so its first-order force need not vanish. Averaging the orientation $H\mapsto\operatorname{Ad}(g)H$ would cancel that linear term algebraically, but using such an averaged map on fixed boundary fibers still requires a conditional sewing and Jacobian statement. No uniform fixed-exterior estimate is claimed here.

## Exact entropy and affinity

Let $\nu_s=(T_s)_*\mu$ and let $D(\nu_s\|\mu)$ denote relative entropy. Haar preservation gives

$$
\boxed{\quad
D(\nu_s\|\mu)
=\mathbb E_\mu\left[
S_g(T_sU)-S_g(U)+S_f(T_sU)-S_f(U)
\right].\quad}
\tag{12}
$$

Thus (10) isolates the unresolved term:

$$
D(\nu_1\|\mu)
\leq\mathcal E_g+
\mathbb E_\mu\log\frac{W(U)}{W(T_1U)}.
\tag{13}
$$

The second expectation is annealed under the original determinant-weighted measure. It is neither an isolated-background determinant cost nor the logarithm of an averaged ratio.

The Hellinger affinity has the exact expression

$$
\mathcal H(\mu,\nu_s)
=\mathbb E_\mu\exp\left[-\tfrac12\bigl(S(T_sU)-S(U)\bigr)\right],
\quad S=S_g+S_f.
\tag{14}
$$

Jensen's inequality gives

$$
\mathcal H(\mu,\nu_s)\geq e^{-D(\nu_s\|\mu)/2}.
\tag{15}
$$

Consequently a cutoff-uniform bound on the remaining term in (13) would give a positive continuum-scale affinity. The common-part mass satisfies

$$
\int\min(d\mu,d\nu_s)
\geq1-\sqrt{1-\mathcal H^2}
\geq\tfrac12e^{-D(\nu_s\|\mu)}.
\tag{16}
$$

This is a useful overlap bound for a gauge-integrated proposal. It is not a center-refresh minorization conditional on every boundary state.

There is nevertheless a direct single-observable consequence. Suppose $|F|\leq1$ and $F\circ T_1=\omega F$, with $|\omega|=1$ and $\omega\ne1$. A normalized Wilson character enclosing the inserted block has this property when its N-ality sees $z$. Write $r=|\mathbb E_\mu F|$ and, when $r>0$, $c=\mathbb E_\mu F/r$. The two laws have means $rc$ and $r\omega c$. Hellinger-weighted Cauchy–Schwarz gives

$$
\mathcal H\,|1-\omega|
\leq\left(\mathbb E_\mu|F-c|^2\right)^{1/2}
+\left(\mathbb E_{\nu_1}|F-\omega c|^2\right)^{1/2}
\leq2\sqrt{2(1-r)}.
$$

Consequently,

$$
\boxed{\quad
|\mathbb E_\mu F|
\leq1-\frac{|1-\omega|^2}{8}
e^{-D(\nu_1\|\mu)}<1.
\quad}
\tag{16a}
$$

The case $r=0$ satisfies this bound directly. Thus a finite full entropy would give an explicit annealed center-sensitive contraction, even without a conditional boundary disintegration. It would still be a one-insertion statement; the correlated example below prevents multiplying it over blocks.

## Fermion curvature formulation

The same global-conjugation argument gives $\mathbb E_\mu[X_HS_f]=0$. Therefore the exact finite-regulator response is

$$
\mathbb E_\mu[S_f(T_sU)-S_f(U)]
=\int_0^s(s-u)\,\mathbb E_{\nu_u}[X_H^2S_f],du.
\tag{17}
$$

For a finite positive Majorana determinant, with $\log W=\tfrac12\operatorname{Re}\operatorname{Tr}\log D_m$ in its canonical orientation,

$$
X_H^2S_f
=\frac12\operatorname{Re}\operatorname{Tr}
\left[D_m^{-1}(X_HD_m)D_m^{-1}(X_HD_m)
-D_m^{-1}(X_H^2D_m)\right].
\tag{18}
$$

The second term is material because the link/plaquette flow is nonlinear. On a pure gauge orbit it cancels the first term exactly after tracing. Bounding the two terms separately can destroy that cancellation.

A sufficient quantitative input is a cutoff-uniform estimate on

$$
\int_0^1(1-u)\,\mathbb E_{\nu_u}[(X_H^2S_f)_+],du.
\tag{19}
$$

The inverse bound $\|D_m^{-1}\|\leq m^{-1}$ supplies only the crude finite-matrix estimate

$$
|X_H^2S_f|
\leq\frac1{2m^2}\|X_HD_m\|_{\mathrm{HS}}^2
+\frac1{2m}\|X_H^2D_m\|_1.
\tag{20}
$$

Its ranks grow with the regulator. It has no demonstrated continuum-uniform value. Equations (18)–(20) identify the same missing trace cancellation/local integrability that appears in determinant-seam.md.

## An exponential-moment criterion

There is a useful way to state an annealed target entirely under the original measure. Suppose a nonnegative observable $G$ obeys $X_H^2S_f\leq G$ and, for some fixed $\lambda>0$,

$$
\log\mathbb E_\mu e^{\lambda G}\leq B,
\tag{21}
$$

uniformly in the cutoff and exterior volume. The entropy variational inequality gives

$$
\mathbb E_{\nu_u}G\leq\frac{D(\nu_u\|\mu)+B}{\lambda}.
$$

Let $D_u=D(\nu_u\|\mu)$. From (7), (12), and (17),

$$
D_u''\leq2\mathcal E_g+\frac{D_u+B}{\lambda},
\qquad D_0=D_0'=0.
$$

Comparison with the scalar differential equation yields

$$
\boxed{\quad
D_1\leq(B+2\lambda\mathcal E_g)
\left[\cosh(\lambda^{-1/2})-1\right].\quad}
\tag{22}
$$

This is a rigorous sufficient entropy criterion, not a proof of (21) for the adjoint determinant. A bound of $G$ by a local gauge observable with a uniform exponential moment would suffice. Bare total lattice gauge action is not automatically such an observable: its expectation grows with the number of plaquettes. Any proposed gauge-action substitute must retain the physical profile weights or a suitable renormalized local normalization.

## Why gauge-action moments alone cannot replace fermion information

Positivity, center blindness, and bounded gauge-action moments do not imply (19) or (21). This can already be seen on a fixed finite lattice. Choose a nonnegative smooth class function $v$ on $G$ which is center blind, vanishes exactly at $Z_N$, and is positive elsewhere. Set

$$
W_\Lambda(U)=\exp\left[-\Lambda\sum_rv(U_r)\right],
\qquad \Lambda\to\infty.
\tag{23}
$$

This is a logical comparison family, not the target Majorana determinant. Its measures are positive, simultaneously conjugation invariant, and center blind. They concentrate near center plaquettes. All moments of the fixed-lattice gauge action remain bounded, and the noncentral curvature fluctuations shrink.

Choose a distributed insertion with at least one $e^{\delta_rH}$ noncentral. At a center configuration, (3) changes that plaquette to $e^{\delta_rH}$ times a center element. Therefore

$$
\sum_r v((T_1U)_r)-\sum_rv(U_r)
\longrightarrow\sum_rv(e^{\delta_rH})>0
$$

in the concentrating family. Its fermion-like contribution to (12) grows linearly with $\Lambda$, and the pushed and original measures become mutually concentrated near disjoint sets. Their Hellinger affinity tends to zero. The gauge bound (10) remains valid throughout.

Thus an actual bound on the specified determinant response is indispensable; it cannot be replaced by a statement about arbitrary positive center-blind weights or by their gauge-action moments alone.

## An affinity bound still needs a transfer structure

Even a uniform one-block entropy bound does not justify multiplying contractions over correlated blocks. In the positive $Z_2$ law

$$
\mathbb P(z_1,\ldots,z_n)=2^{-n}\left(1+\rho\prod_i z_i\right),
\qquad0<\rho<1,
$$

a flip of any coordinate has

$$
D(T_i\mathbb P\|\mathbb P)
=\rho\log\frac{1+\rho}{1-\rho},
\qquad
\mathcal H(\mathbb P,T_i\mathbb P)=\sqrt{1-\rho^2},
$$

uniformly in $n$. Nevertheless $\mathbb E\prod_i z_i=\rho$ for every $n$. Hence (15)–(16), even if proved for the determinant measure, would still need a genuine conditional/transfer composition theorem before implying a Wilson-loop area law. This is the same structural distinction emphasized in vortex-source.md.

## Remaining target

The gauge part of a physical-size distributed center insertion now has a fully annealed, refinement-uniform estimate (10)–(11), including a paired version compatible with global product constraints. The unresolved analytic quantity is precisely the determinant-weighted response in (13), or the curvature moment (19)/(21). The unresolved probabilistic step is a center-resolved boundary-transfer or conditional composition statement. Neither is supplied by the isolated Cartan determinant estimate or by the massive resolvent operator norm.
