# Infrared implementation of asymptotic color rotations

Status: an all-rank normality consequence of the actual retained electric budget. The canonical current commutator measure has a finite inverse-square moment near zero momentum. This makes smooth color rotations with different constant limits at the two spatial ends normally implementable in the anchored chiral folium. No translation-KMS property or excitation gap is used. The adjoint primary is not identified with one of these rotation automorphisms, so primary absorption and nonvanishing remain open. The derivation awaits independent review.

The relevant input is the positive electric band in [current-occupation.md](../../adjoint-qcd2-sine-law-2/work/current-occupation.md), applied after the actual [canonical joining construction](canonical-primary-realization.md). This note retains that band's infrared information, rather than using only the occupied annulus of [continuum-mass-channel.md](continuum-mass-channel.md).

## Current measure

Let $\varphi$ be an admitted translation-invariant anchored chiral lift, and use its standard representation on the central support of $\varphi$. Write $\xi=\xi_\varphi$ and $\mathcal J$ for its natural vector and modular conjugation. For a real smooth compactly supported function $f$ and a fixed Hermitian color direction $T$, let $S_T(f)$ be the actual full current packet. Its standard conjugation generator is

$$
\mathcal L_T(f)=S_T(f)-\mathcal J S_T(f)\mathcal J.
\tag{1}
$$

The inherited local second moment places $\xi$ in this generator's domain. The canonical joining identifies

$$
\mathcal Q_{\varphi,T}(f)
=\|\mathcal L_T(f)\xi\|^2
=2\bigl[\varphi(S_T(f)^2)-q_\varphi(S_T(f),S_T(f))\bigr].
\tag{2}
$$

In a positive Hilbert--Schmidt realization this is $\|[S_T(f),X]\|_2^2$. It is not the occupied-current norm $\varphi(S_T(f)^2)$.

Translation invariance and polarization make (2) a positive translation-invariant quadratic distribution. The local current-variance estimate gives its continuity on Schwartz tests: a partition into fixed-width intervals bounds each translated packet by the same local stress moment, and the resulting rapidly decaying packet coefficients are summable. Hence there is a positive tempered measure $\nu_{\varphi,T}$ such that, with a fixed Fourier convention,

$$
\mathcal Q_{\varphi,T}(f)
=\int_{\mathbb R}|\widehat f(p)|^2\,d\nu_{\varphi,T}(p).
\tag{3}
$$

The normalization of $\nu$ absorbs Fourier constants. The finite electric bound gives more than local finiteness:

$$
\boxed{\qquad
\nu_{\varphi,T}(\{0\})=0,
\qquad
\int_{0<|p|<\Lambda}\frac{d\nu_{\varphi,T}(p)}{p^2}
\leq C_{N,\varphi}<\infty
\qquad}
\tag{4}
$$

for some fixed physical $\Lambda>0$. For the common scalar tangent energy-density class, the constant can be chosen uniformly over that class.

Here is the passage from the actual form. At finite circumference, use the covariant momenta $p_{n,\alpha}(h)=(2\pi n+\alpha(h))/L$. The positive low electric form is a fixed positive multiple of

$$
\frac{g^2}{L}\int J(h)\,dh
\sum_{0<|p_{n,\alpha}(h)|<\Lambda}
\frac{\|[J_{n,\alpha},X_L(h)]\|_2^2}{p_{n,\alpha}(h)^2}.
\tag{5}
$$

Its expectation is at most $C_Ng^2L$ by the retained stability bound and the tangent energy-density upper bound. Therefore the positive measure whose mode weights are $L^{-2}\|[J_{n,\alpha},X_L]\|_2^2$, summed over color and holonomy, has a uniformly bounded inverse-square moment in this band. This uses the complete positive band in (5), including its low root modes. The coarser estimate starting at integer $n=2$ is not used to infer control at $p=0$. Covariantly constant modes obey the residual Gauss constraint and give no commutator weight; the affine gauge scalar also commutes with $X_L$.

Covariant Parseval gives (3) on finite circles after translation averaging. The canonical construction retains each fixed packet's quadratic pairing and moment in the bulk; the local current bound also permits Schwartz approximation. Passing first on compact momentum annuli and then monotonically towards zero proves the integral part of (4). No atom can appear at zero: (5) bounds the measure of $0<|p|<\varepsilon$ by $C_N\varepsilon^2$, uniformly before the limit, and the covariantly constant part is zero. Taking one color direction only decreases the positive quadratic measure. This argument uses a positive retained band, never a difference of divergent raw Coulomb expectations.

## An infrared implementation lemma

Consider a locally normal chiral representation with the current unitaries above, a translation-invariant state satisfying (3)--(4), and the usual current action of compactly supported smooth color rotations on the local algebra. Then every smooth rotation $h:\mathbb R\to\mathrm{SU}(N)$ which is constant near each spatial end has a normal automorphism on the represented central-support algebra, provided its constant endpoint rotations have normal implementations. The anchor-color invariance of the actual $\varphi$ supplies that last condition.

It suffices to prove the statement for

$$
h(x)=\exp(iT\theta(x)),
\qquad
\theta(x)=0\ (x\leq-1),
\qquad
\theta(x)=1\ (x\geq1),
\tag{6}
$$

where $\theta$ is smooth. Choose $R>2$ and define the compactly supported profile

$$
f_R(x)=\theta(x)-\theta\!\left(\frac{x-R^2}{R}\right).
\tag{7}
$$

The second transition is both far away and broad. For every bounded interval, $f_R=\theta$ there once $R$ is large. The broad transition, rather than a fixed-width translated return, is what makes its infrared cost vanish.

Put $a(p)=\widehat{\theta'}(p)$. Distributional differentiation gives, for $p\ne0$,

$$
\widehat{f_R-f_S}(p)
=\frac{e^{-ipS^2}a(Sp)-e^{-ipR^2}a(Rp)}{ip}.
\tag{8}
$$

For each fixed $p\ne0$, the numerator tends to zero as $R,S\to\infty$. Its square divided by $p^2$ is bounded near zero by a constant times $p^{-2}$, integrable against $\nu$ by (4). At large momentum, $a$ is Schwartz and $\nu$ is tempered. Dominated convergence therefore proves

$$
\boxed{\qquad
\mathcal Q_{\varphi,T}(f_R-f_S)\longrightarrow0.
\qquad}
\tag{9}
$$

Let $u_R=\exp(iS_T(f_R))$ and use its standard implementer

$$
V_R=u_R\mathcal J u_R\mathcal J.
\tag{10}
$$

For one fixed color direction the affine current commutator is scalar. That scalar disappears in standard conjugation, so $V_R^*V_S$ is precisely the standard implementer generated by $\mathcal L_T(f_S-f_R)$. Spectral calculus and (2) imply

$$
\boxed{\quad
\|(V_R-V_S)\xi\|^2
\leq\mathcal Q_{\varphi,T}(f_R-f_S).
\quad}
\tag{11}
$$

The same estimate applies to $V_R^*\xi$. Consequently both vectors are Cauchy. No bound on the ordinary variance of the long current $S_T(f_R)$ is needed.

The vector convergence upgrades to strong operator convergence. For local $a,b$, the current automorphisms $\alpha_R=\operatorname{Ad}u_R$ eventually agree exactly with the rotation (6) on $a,b$. Since $V_R$ is a standard implementer,

$$
V_R\,a\mathcal J b\mathcal J\xi
=\alpha_R(a)\mathcal J\alpha_R(b)\mathcal J\,V_R\xi.
\tag{12}
$$

The span of $a\mathcal J b\mathcal J\xi$, with local $a,b$, is dense on the central support of $\varphi$. Equation (12), its inverse version, and (11) show that $V_R$ and $V_R^*$ converge strongly there. Their limits are mutually inverse unitaries. Calling the first limit $V_h$ gives

$$
\boxed{\qquad
V_h\pi(a)V_h^*=\pi(\alpha_h(a)),
\qquad a\text{ local}.
\qquad}
\tag{13}
$$

Conjugation by $V_h$ supplies the required normal extension. The unitary preserves the standard cone and modular conjugation, as follows either from their closedness under the two strong limits or directly from (10).

For a general $h$ with left endpoint $1$ and right endpoint $h_+$, choose a Hermitian $T$ with $e^{iT}=h_+$. Then $h(x)e^{-iT\theta(x)}$ is a compactly supported smooth color loop. Its local implementation, composed with (13), proves the claim. A constant left endpoint is handled by its normal global color implementation. Thus no non-Abelian path-ordering estimate is being hidden in (8): the only noncompact step uses one commuting color direction, and the remaining loop is compact.

## Consequence and limit

The physical conclusion is normal implementation of all these asymptotic color rotations in the actual anchored chiral folium, at every fixed $N\geq2$. A color rotation of this kind cannot produce a disjoint current representation from that state. The construction also works in the represented current subalgebra alone: restriction increases canonical affinity and hence can only decrease the quadratic form (2).

Under zero response, let $P$ be the universal primary-detecting support from the established current-centrality result. Every compact current unitary commutes with $P$. Its standard implementer does too, since the commutant action commutes with every left-algebra projection. The strong limit therefore retains

$$
[P,V_h]=0,
\qquad \alpha_h(P)=P
\tag{14}
$$

on each represented component where $P$ is defined. Thus escape from the tangent current component cannot be attributed solely to an asymptotically constant color-frame twist.

This does not absorb the actual compact Majorana primary. Its induced current correspondence is not identified with an automorphism $\alpha_h$ of the form above. In particular, normality for color-loop automorphisms does not establish normality of a noninvertible affine primary endomorphism or of its physical full-field junction. Such an identification or a further module estimate would be additional input. No KMS statement, full spectral gap, positive primary affinity, or sine lower bound is concluded.

The new dynamical restriction is (4) together with (13): the retained electric infrared form removes a concrete class of possible representation escape without replacing equal-time currents by null annihilation currents. The remaining primary return must use information beyond this color-rotation class.

## A broad seam transported to infinity

There is a quantitative strengthening for each fixed admitted state; this addition awaits independent review. Choose the smooth step with $\theta(x)=0$ for $x\leq1$ and $\theta(x)=1$ for $x\geq2$, and let

$$
h_R(x)=\exp(iT\theta(x/R)),\qquad R\geq1.
\tag{14a}
$$

Let $V_R$ now denote the canonical standard implementer of this already constructed normal asymptotic rotation. This notation is confined to this subsection. For two scales, $\theta(x/S)-\theta(x/R)$ is compactly supported, so the same commuting-color and central-phase cancellation gives

$$
\|(V_R-V_S)\xi\|^2
\leq\int\frac{|a(Rp)-a(Sp)|^2}{p^2}\,d\nu_{\varphi,T}(p),
\qquad a=\widehat{\theta'}.
\tag{14b}
$$

The right side tends to zero as both scales grow, by the inverse-square moment, absence of a zero atom, and Schwartz decay used in (9). The inverse implementers satisfy the same estimate. On every fixed local algebra the automorphisms in (14a) are eventually exactly the identity. The dense-vector argument (12) therefore gives mutually inverse strong limits implementing the identity normally on the represented central support. Since these are standard implementers, uniqueness of the cone-preserving implementation makes their limit the identity operator. Taking $S\to\infty$ in (14b) yields

$$
\boxed{\quad
\|(V_R-I)\xi\|^2
\leq\int\frac{|a(Rp)|^2}{p^2}\,d\nu_{\varphi,T}(p)
\longrightarrow0.
\quad}
\tag{14c}
$$

In particular the corresponding transformed current states converge to the original state in predual norm, with distance at most twice the square root of the displayed integral. Both the position and width of the seam grow here; translating a fixed-width seam would leave an oscillatory Fourier factor without the vanishing $a(Rp)$ and is not covered by (14c).

This is a fixed-state conclusion. A bound on the total inverse-square moment alone does not make the convergence uniform over a changing family of states: their weighted measures can concentrate at ever smaller nonzero momenta. Applying (14c) to a finite-circle thermodynamic family requires a justified diagonal approximation. Moreover, compact-loop approximants contain the compensating return at the far end. Their canonical current implementation does not by itself identify a one-sided physical electric-sector transport or the winding phase in polar-transport.md. Those global data cannot be removed by local convergence of the current automorphism.

## Central endpoint and the averaging obstruction

The central-endpoint case does identify a particular rational current sector. Compactifying the line, a path from $1$ to $z^b\in Z(\mathrm{SU}(N))$ is the usual discontinuous-loop spectral flow. Its current action is the same affine transformation as that of the local cutoff loops above. At level $N$, its vacuum-sector label is the invertible simple current $J^b=N\Lambda_b$, with $b$ possibly replaced by $-b$ according to the orientation convention. Changing the interpolating path changes this action only by a compact current-loop inner automorphism. The conformal-vacuum statement that a discontinuous-loop soliton extends to a DHR sector exactly when its endpoint is central is [Panebianco, *Loop Groups and QNEC*, Theorem 30 and the following sector comparison](https://arxiv.org/html/2011.10491v2#S4). This identifies the algebraic action used here; it does not identify the bulk state with the conformal vacuum.

A positive average cannot use noncentral endpoints to manufacture a localized CP map while cancelling their exterior action. Indeed, let

$$
\Phi(a)=\int\alpha_h(a)\,d\mu(h)
\tag{15}
$$

be a normalized positive average and suppose $\Phi(a)=a$ for every $a$ in the exterior current algebra of a fixed interval. For each exterior unitary $a$,

$$
\boxed{\quad
\int(\alpha_h(a)-a)^*(\alpha_h(a)-a)\,d\mu(h)
=2I-\Phi(a)^*a-a^*\Phi(a)=0.
\quad}
\tag{16}
$$

Applying a faithful normal functional and then a countable generating set of exterior current unitaries shows that $\alpha_h$ fixes that exterior algebra for almost every $h$. The faithful affine current action forces $\operatorname{Ad}h(x)=I$ there. Smoothness and discreteness of the center then make the endpoint central. Thus a genuinely localized average of this form reduces to the $J^b$ actions, up to compact current operations.

In the rational current category, their tensor, direct-sum and subobject closure is pointed. The adjoint quantum dimension is

$$
d_{\rm adj}=d_{\rm fund}^2-1
=\cot^2\!\frac{\pi}{2N}>1\qquad(N>2),
\tag{17}
$$

so adjoint is absent from that closure. Equivalently, a CP branch with the adjoint current correspondence cannot be dominated by a channel whose Stinespring correspondence is a sum of $J^b$ correspondences: Stinespring Radon--Nikodym domination would make it a subcorrespondence. Compact-current Kraus words and their algebraic direct-sum closure do not alter this conclusion. This is an obstruction to such a channel identity in the rational category, or in a realization retaining that correspondence decomposition. It is not an obstruction to new dynamical screening or to adjoint normality in the bulk folium.

There is an additional limitation on (16): it requires equality of CP maps on the exterior algebra. Equality only of exterior state expectations is weaker and does not force the endpoint to be central. A state-dependent comparison may therefore evade this computation, but the current rotation theorem supplies no such comparison with the actual primary functional.

## The even extension step

The finite-index conformal extension makes the missing operation explicit. Write $\mathcal A=\mathrm{SU}(N)_N\subset\mathcal B=\mathrm{SO}(N^2-1)_1$, with $\mathcal B$ the even fermion net, $\iota$ the inclusion, $\theta=\bar\iota\iota$ its canonical current object, and $v$ its fermion-vector sector. The general adjoint-fermion branching is described in [Komargodski--Ohmori--Roumpedakis--Seifnashri, Section 7 and Appendix D](https://arxiv.org/abs/2008.07567).

One can see the relevant parity directly. The crossing-root product

$$
\prod_{1\leq i\leq b<j\leq N}\psi^{ij}_{-1/2}|0\rangle
\tag{18}
$$

has highest weight $N\Lambda_b$, grade $b(N-b)/2$, and parity $(-1)^{b(N-b)}$. The crossing-root subspace is abelian, giving the affine highest-weight condition. Consequently, at even $N$ and odd $b$, $J^b$ lies in the vector branch and induction gives

$$
\theta J^b=\operatorname{Res}_{\mathcal A}(v)\supset\mathrm{adj},
\qquad
\mu:=J^{-b}\mathrm{adj}\subset\theta.
\tag{19}
$$

For odd $N$, all these simple currents instead have even parity and induce the vacuum branch. Equation (19) is a genuine algebraic route from the seam to adjoint, but it explicitly uses the nonpointed even-extension object $\mu$, whose quantum dimension is $d_{\rm adj}$. Once the sectors are coherently realized, composing with the already normal invertible $J^b$ shows that normality of $\mu$ is equivalent to normality of adjoint. The finite index provides no estimate for this step. Passing through the extension's conditional expectation therefore imports the missing module rather than deriving its normality from the color rotations.
