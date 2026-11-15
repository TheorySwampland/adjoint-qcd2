# Polar comparison for fixed gauge transport

Update, 2026-11-15: [electric-infrared-tightness.md](electric-infrared-tightness.md) controls the full radial energy of actual tangent families, beyond the infinitesimal polar defect alone. The calibrated loop and kernel argument in [polar-finite-transport.md](polar-finite-transport.md) consequently supplies finite transport comparison in the canonical matter equality case. The finite-form obstruction below is retained with its original scope; it is not a tangent counterexample.

Status: exact state-comparison formulas for bounded gauge/current kernels, and an explicit limitation of infinitesimal radial polar control. The calibrated Haar-fixed operator contains both the flux factor and the inverse winding channel. Their order is retained. A general-rank finite-form construction shows that zero polar energy defect alone need not preserve this fixed restriction. The construction is not shown to be tangent; its actual excess energy is an explicit weighted holonomy-capacity quotient. No counterexample to the conjecture or to a possible stronger tangent theorem is claimed.

## The operator field and the transport kernel

Use the current–Clifford operator realization of [tangent-cone.md](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md):

$$
Z(h)=U(h)P(h),\qquad
P=|Z|,\qquad R=|Z^\dagger|,
\qquad
\|Z\|^2=\int J(h)\operatorname{tr}_\tau(P(h)^2)\,dh.
\tag{1}
$$

Here $\operatorname{tr}_\tau=\operatorname{Tr}_{V_\rho}\otimes\tau_{\mathrm{Cl}}$. Gauge parallel transport and the Weyl/coroot transitions act by trace-preserving $*$-automorphisms of the operator fiber. Denote such a transport from $h'$ to $h$ by $\Theta_{h,h'}$.

Consider an actual bounded kernel written on a regular gauge chart as

$$
(TF)(h)=
\int k(h,h')\,A(h,h')\,
\Theta_{h,h'}(F(h'))\,B(h,h')\,d\mu(h'),
\qquad d\mu(h)=J(h)\,dh.
\tag{2}
$$

The left and right coefficients need not commute. This includes finite-rank gauge kernels and the transported current coefficients of the proper-interval gauge construction. A particular kernel is a physical test only when it has the required gauge covariance and belongs to that represented core; equation (2) is not a claim that every arbitrary kernel is a physical local observable.

Direct substitution gives the exact difference

$$
\begin{split}
\omega_Z(T)-\omega_P(T)
={}&\int d\mu(h)\,d\mu(h')\,k(h,h')\\
&\times\operatorname{tr}_\tau\!\left[
P(h)\bigl(U(h)^\dagger A(h,h')\Theta_{h,h'}(U(h'))-A(h,h')\bigr)
\Theta_{h,h'}(P(h'))B(h,h')
\right].
\end{split}
\tag{3}
$$

No inverse of $P$ or extension of its polar partial isometry to a unitary is needed. Let

$$
C_T(h,h')=
P(h)^{1/2}
\bigl(U(h)^\dagger A(h,h')\Theta_{h,h'}(U(h'))-A(h,h')\bigr)
\Theta_{h,h'}(P(h'))^{1/2}.
\tag{4}
$$

The trace in (3) is the Hilbert–Schmidt pairing of (4) with
$\Theta(P(h'))^{1/2}B(h,h')P(h)^{1/2}$. Writing $n(h)=\|P(h)\|_2$, one has

$$
\left\|\Theta(P(h'))^{1/2}B(h,h')P(h)^{1/2}\right\|_2
\leq\|B(h,h')\|\sqrt{n(h)n(h')}.
\tag{5}
$$

Consequently, if the scalar absolute kernel has a finite Schur operator bound,

$$
\boxed{\quad
|\omega_Z(T)-\omega_P(T)|
\leq
\|B\|_\infty\|\,|k|\,\|_{\mathrm{op}}^{1/2}
\left(\int |k(h,h')|\,\|C_T(h,h')\|_2^2\,d\mu(h)d\mu(h')\right)^{1/2}.
\quad}
\tag{6}
$$

For a measure-preserving graph transport $h'\!=\!c^{-1}h$, the same proof uses a single integral and the second factor in (5) has integral at most one. Formula (3) also applies to finite sums of such terms.

This identifies the correct quantity for a fixed transport: it is a finite-separation, two-endpoint polar sandwich. The current-energy defect controls only its infinitesimal current version, and the radial-energy defect only its coincident gauge-derivative version.

## What is exactly preserved without an estimate

Right multiplication is special. For every bounded fiber operator $b$,

$$
\omega_Z(R_b)
=\int\operatorname{tr}_\tau(Z^\dagger Z\,b)
=\int\operatorname{tr}_\tau(P^2b)
=\omega_P(R_b).
\tag{7}
$$

Likewise the left marginal of $Z$ equals that of $R$. In the standard Clifford realization, parity-even right fermion products have this right-multiplication form. This is an exact marginal statement; it is not equality on the full current/right-field algebra.

For a left current generator $J$ and bounded right coefficient $b$, the difference is controlled by the inherited polar square:

$$
\left|\omega_Z(L_JR_b)-\omega_P(L_JR_b)\right|
\leq
\|b\|\,
\left\|P^{1/2}(U^\dagger JU-J)P^{1/2}\right\|_2.
\tag{8}
$$

The same estimate holds after the holonomy integral. A finite physical packet family can be extracted from the actual Coulomb kernel as in [current-ground-restriction.md](current-ground-restriction.md). This gives small current-linear sandwiches on a translation-averaged tangent family. It does not automatically replace $J$ in (8) by an arbitrary bounded current word or by a finite holonomy transport.

## The radial scaling and its limitation

The rotor coefficient in the current Hamiltonian is a fixed positive multiple of $g^2L$. Thus the tangent bound $\mathcal D_{0,L}[Z]=o(L)$ gives

$$
\int d\mu(h)\left(
\|\nabla Z\|_2^2
-\frac12\|\nabla P\|_2^2
-\frac12\|\nabla R\|_2^2
\right)=o(1)
\tag{9}
$$

at fixed $g$. This is stronger than a density bound on the radial integrand.

It remains infinitesimal. Where the polar factors are smooth and invertible, its integrand is the squared norm of the coincident sandwich
$P^{1/2}U^\dagger\nabla U\,P^{1/2}$. At changing support it is defined by the closed difference-quotient formula from tangent-cone.md. Neither form provides an endpoint lower bound on the modulus along a gauge path.

A precise elementary obstruction occurs in the actual radial domain. Let $X(h)\geq0$ be a positive physical current section, and let $f(h)$ be smooth with a constant complex phase on each connected component of its nonzero support. Then

$$
Z=fX,\qquad P=R=|f|X
\tag{10}
$$

have identical current commutator energies and identical radial energies:

$$
\mathcal D_{0,L}[fX]=0.
\tag{11}
$$

Indeed the current action commutes with the scalar phase, while
$\nabla(fX)=e^{i\theta}\nabla(|f|X)$ on each support component. The weak derivative statement remains true at its zero set. Nevertheless a kernel connecting two components with different phases sees a finite difference in (3). The intermediate modulus can vanish where the phase changes.

Thus no estimate of a finite-distance polar transport solely by the infinitesimal defect (9) can hold on the whole physical form domain. In particular, replacing the actual transport kernel by a heat kernel does not repair the inference: a heat kernel connects the two supports, whereas the local radial defect in (11) is still zero.

## A center-covariant finite-form realization

The preceding obstruction can respect the actual sector convention at every rank. Let $X_L$ be the accepted exact positive current ground, tensored with the Clifford identity. Its current-center character is zero. Choose a small regular alcove patch whose $N$ center translates are disjoint, and a nonnegative smooth bump $f_0$ compactly supported there. For a center charge $k$, set

$$
f_k(h)=\sum_{j=0}^{N-1}\zeta^{-kj}f_0(c^{-j}h),
\qquad \zeta=e^{2\pi i/N},
\tag{12}
$$

with the orientation chosen so that $f_k(c^{-1}h)=\zeta^kf_k(h)$. Extend through Weyl and coroot gauge charts in the usual invariant way. Then

$$
Z_{k,L}=f_kX_L
\tag{13}
$$

is a genuine finite-form physical section in revised sector $k$, and its two moduli are the same neutral section $|f_k|X_L$. The supports in (12) are disjoint, so each carries one constant phase and (11) applies exactly. No finite-rank gauge group or lattice truncation is used.

This does not make (13) tangent. The exact ground equation gives a useful formula for its actual excess. Let $a_Eg^2L$ be the rotor coefficient and put

$$
w_L(h)=J(h)\operatorname{tr}_\tau(X_L(h)^2).
$$

All current and free terms commute with the scalar multiplier. The radial ground-state product rule therefore yields

$$
\boxed{\quad
q_L[fX_L]-E_*(L)\|fX_L\|^2
=a_Eg^2L\int w_L(h)|\nabla f(h)|^2\,dh.
\quad}
\tag{14}
$$

For the normalized section the excess density is

$$
a_Eg^2\,
\frac{\int w_L|\nabla f|^2}
{\int w_L|f|^2}.
\tag{15}
$$

Thus a sequence of these nodal sections would be tangent only if the displayed weighted holonomy-capacity quotient tends to zero. No such vanishing is proved, and the known finite-circle faithfulness supplies no uniform lower bound on this quotient either. The construction isolates the missing dynamic issue rather than bypassing it.

## The actual Haar-fixed factor must be tested

The electric center alone is not Haar fixed. The relevant Fourier component has the actual form

$$
F_r=Z_{\mathrm{flux}}^r\,E_r(a)
=Z_{\mathrm{flux}}^r W^{-r}b,
\qquad b\in B,
\tag{16}
$$

with $a$ a physical contractible coefficient and with all gauge transports retained. The equality is the range statement of [twisted-adjoint.md](twisted-adjoint.md). The order in (16) must not be replaced by a formal independent tensor factor.

If $a$ is fiberwise, then $E_r(a)$ is also fiberwise. The scalar function in (12) commutes with this coefficient, while its center covariance gives

$$
F_r M_{f_k}=\zeta^{rk}M_{f_k}F_r,
\qquad [F_r,M_{|f_k|}]=0.
$$

Therefore the exact normalized state comparison is

$$
\boxed{\quad
\omega_{Z_{k,L}}(F_r)
=\zeta^{rk}\,
\omega_{|f_k|X_L}(F_r).
\quad}
\tag{17}
$$

The inverse winding factor in (16) cancels the corresponding *fiber* center transition. It does not cancel the independent scalar holonomy phase in (12). Equation (17) is an equality for any admitted physical fixed test of this form; it does not assert that its neutral-modulus expectation is nonzero or bounded below uniformly in $L$.

There is an actual physical choice with a nonzero finite-circle overlap. Choose a winding-$(-r)$ profile $\gamma_{-r}$ whose adjoint loop is the identity outside a proper interval $I$, and an anchor $a\in I$. For a gauge connection $A$ and $g\in\mathrm{SU}(N)$, dress it by the parallel transports within $I$:

$$
R_{A,g}(x)=
\operatorname{Ad}\!\left[
P_A(x,a)\,g\gamma_{-r}(x)g^{-1}P_A(a,x)
\right].
\tag{18}
$$

Its even nonchiral vector implementer $\mathcal W_{-r}[A,g]$ uses the calibrated source/input phase. Set

$$
a_r[A]=\int_{\mathrm{SU}(N)}
\mathcal W_{-r}[A,g]\,dg .
\tag{19}
$$

The integral is an average of bounded unitaries, so $\|a_r\|\leq1$. Under a local gauge transformation, the Wilson paths conjugate (18) at $x$ and translate $g$ by its anchor value. Haar invariance therefore makes (19) a gauge-invariant bounded local bundle multiplication operator. For rough gauge configurations the paths are $H^1$ in one dimension; the same locally normal vector implementation is obtained by the accepted Sobolev loop limit. Bounded local spectral approximants can also be used before taking the limit.

Every integrand has the same winding character. Periodic current/frame changes belong to the cup's fixed multiplicative domain. Hence

$$
\Phi_\lambda(a_r)=\chi_\lambda^{-r}a_r,
\qquad
F_r=Z_{\mathrm{flux}}^r a_r
\quad\text{is physically Haar fixed}.
\tag{20}
$$

Its phase is not freely chosen to produce positivity. The calibrated center is a positive-cone automorphism in the full current–Clifford realization, and the geometric holonomy pullback preserves that cone too. Their quotient is the calibrated vector normalizer. Wilson frame changes and anchor color conjugations are vector standard implementations, so each $\mathcal W_{-r}[A,g]$ preserves the same positive cone. On the support of $P=|f_k|X_L$, its fibers are faithful because $X_L$ is the exact faithful current ground. The self-dual-cone pairing therefore gives

$$
\omega_P(a_r)
=\int d\mu(h)\,dg\,
\langle P(h),\mathcal W_{-r}[A_h,g]P(h)\rangle
>0
\tag{21}
$$

for the normalized nonzero section. Equations (17), (20) and (21) show that the two finite-circle states have different restrictions to an actual Haar-fixed test whenever $\zeta^{rk}\neq1$. A real or imaginary part of $F_r$ is a bounded self-adjoint distinguishing test.

This is a finite-form obstruction within the actual gauge/current domain. Neither (21) nor exact-ground faithfulness gives a circumference-independent winding-affinity lower bound. Nor has the capacity quotient (15) been shown to vanish. Thus the construction is not being promoted to a counterexample on the tangent class.

The bounded normalizer is first defined in the canonical locally normal local field extension. At each fixed circumference its distinct expectations can be detected by uniformly bounded physical seed approximants, followed by the local Haar operation and compact spacetime smoothing: local normality and strong continuity preserve those expectations. The approximants may depend on that circumference. This does not produce a single fixed physical-band test with a positive overlap uniform in $L$.

Consequently a proposed tangent preservation theorem has two genuinely separate tasks. It must use tangency to exclude or control the weighted support bottleneck in (15), and it must control the relevant fixed-transport overlaps in (3) or (17). The infinitesimal polar energy defect by itself proves neither task. Conversely, no choice of an uncalibrated center phase is needed to see the issue.

## Scope for orbit selection

Equality on the complete physical Haar-fixed algebra would identify the Haar-averaged states and could link a charged phase to the orbit of an ergodic neutral modulus component. The formulas above identify the actual comparison required for that step.

The right marginal is preserved exactly by $P$, and current-linear or infinitesimal radial errors are controlled by the inherited polar energy. Full bounded current words, nonlocal gauge transport, and the fixed components (16) need additional control. A fixed-circle nodal construction demonstrates why one cannot pass from derivative-level equality to finite transport merely by continuity. Whether tangency removes this obstruction in the specified model remains open.

The subsequent [infrared rotation theorem](infrared-current-rotation.md) normally implements an asymptotic color seam in each fixed canonical chiral folium; its broad-seam corollary makes the corresponding standard implementers approach the identity strongly. This does not yet identify the calibrated gauge transport in an arbitrary charged joining with that standard implementer. Two covariant implementations of the same normal current automorphism can differ by a unitary in the represented current commutant. The actual polar phase can also retain a holonomy or sequence-algebra component absent from the anchored chiral algebra. Identifying those components, and controlling the circumference-dependent seam on the charged family, remains necessary before using infrared normality to infer (3) or equality of the full Haar images.
