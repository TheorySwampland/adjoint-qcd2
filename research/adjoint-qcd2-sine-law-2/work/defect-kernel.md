# Defect kernel on the tangent ground class

Date: 2026-10-29. Status: a construction criterion and a proved finite-orbit theorem for positive defect kernels. A normalized action of a finite fusion algebra on the actual ergodic tangent states forces every defect orbit to be finite, even if there are infinitely many ground phases. The mass Ward identity becomes a finite eigenvector problem on each orbit. The physical hypotheses are now supplied at SU(2) by [charged-defect-map.md](charged-defect-map.md) and at SU(3) by [gauged-cup.md](gauged-cup.md); their all-rank extension remains open. SU(2) forces equal-magnitude opposite mass values across its two flux sectors; at higher rank the fundamental identity forces zero mass-channel mean separately in every sector.

## Physical state class

Let $\mathcal T=\operatorname{conv}\bigcup_k\mathcal T_k$ be the compact tangent ground class of [tangent-ground.md](tangent-ground.md), on its separable physical test algebra. Use the even observable algebra when discussing spatial disintegration; the underlying states remain parity invariant. Write $X_k$ for the spatial ergodic members of $\mathcal T_k$ and $X=\bigsqcup_kX_k$. The existing theorem identifies the coefficient through the continuous affine physical mass functional:

$$
\alpha_{N,k}
=\frac{\min_{x\in X_k}\mathfrak m(x)
-\min_{x\in X_0}\mathfrak m(x)}g.
\tag{1}
$$

These minima are attained. No finite-circle ground projection appears in (1).

The spatial invariant states of a separable asymptotically abelian algebra form a simplex with unique ergodic disintegration; see [Robinson–Ruelle, pp. 301–302](https://www.numdam.org/item/AIHPA_1967__6_4_299_0.pdf). The tangent theorem proves that the disintegration of every member of $\mathcal T$ remains in $\mathcal T$ almost everywhere. Conversely, compact convexity keeps barycenters of such components inside $\mathcal T$. Thus $\mathcal T$ is a closed face of this invariant-state simplex, its extreme boundary is $X$, and the representing probabilities $\mu_\omega$ on $X$ are unique. Metrizability makes $X$ a standard Borel space and makes $\omega\mapsto\mu_\omega$ measurable. The extreme boundary need not be closed; no Bauer-simplex assumption is used.

## A sufficient physical segment construction

The useful input is a trace-preserving channel, not a normalized expectation of one line operator. Here is a concrete sufficient construction criterion for a defect $a$ of center charge $q_a$.

At fixed endpoint width $\ell\asymp g^{-1}$, insert a defect segment covering a long circle except for a fixed-size complement. The finite-circle operation may first take values in a Hilbert space with the two actual endpoint sources. Require the following properties after the prescribed fixed-circle continuum limit.

* The insertion has Kraus operators $V_{a,L,j}$ between the physical and source Hilbert spaces, with $\sum_jV_{a,L,j}^\dagger V_{a,L,j}=I$. Its interior has flux $k+q_a$ and its exterior has flux $k$.
* The Hamiltonian intertwines along the open segment. Its actual energy defect is confined to the two endpoint collars and has an expectation bounded by their unconditional regional energy and source-Casimir moments. On translation-averaged tangent inputs, the resulting total cost is bounded independently of the segment length.
* Cut and reclose strictly inside the source-free shifted-flux region. The local two-output sewing then produces a long physical circle of sector $k+q_a$ and a fixed-size complement containing both original endpoints. The sewing collars have the same bounded unconditional moments. The source complement has a length-independent energy lower bound, so it can be traced out after retaining its contribution to the energy estimate.
* On every fixed interior test $A$, the dual operation converges to a state-independent local map $\Phi_a(A)$. These maps are compatible under enlarging intervals and under translation. A sufficient mode of convergence is operator-norm convergence on the countable test core, followed by its norm completion.

The third item is the needed charged extension of the existing sewing argument. Its cut collars lie away from the original sources, and their local flux labels match. Therefore the neutral bridge absorption in [two-output-sewing.md](two-output-sewing.md) is applicable there. The unscreenable original center charges are retained together in the discarded source complement; they are not individually absorbed by adjoint matter. A lower bound for that actual complement is essential.

These properties give physical channels $\mathcal D_{a,L}$ to circles of length $L'=L+O(1)$ with

$$
\operatorname{Tr}\!\left(H_{0,L'}^{\mathrm{loc}}
\mathcal D_{a,L}(\rho_L)\right)
\leq\operatorname{Tr}\!\left(H_{0,L}^{\mathrm{loc}}\rho_L\right)+C_a
\tag{2}
$$

on the unconditioned tangent inputs. A bound with $C_a$ times their excess energy plus a constant is also sufficient. The common massless energy density and $E_*(L)/L\to e_*$ imply that the output excess density vanishes. Translation averaging affects a fixed local test only on an $O(L^{-1})$ fraction of endpoint/sewing positions. Hence

$$
F_a(\omega)(A):=\omega(\Phi_a(A))
\quad\text{satisfies}\quad
F_a(\mathcal T_k)\subseteq\mathcal T_{k+q_a}.
\tag{3}
$$

The maps $\Phi_a$ are unital and completely positive by the channel limit, so $F_a$ is continuous and affine. In particular,

$$
\Phi_a(Z)=\zeta^{q_a}Z
\tag{4}
$$

on the state quotient relevant to $\mathcal T$. This proves tangent preservation from endpoint estimates and reblocking, without a gap, a finite vacuum algebra, or a postulated infrared TQFT.

The criterion is not yet verified for the induced current-preserving defects. Local Kraus operators from tangent-local-core.md all commute with $Z$ and cannot satisfy (4) for $q_a\ne0$. A charged source/defect extension is unavoidable. Likewise, a standard localized endomorphism that is the identity outside a bounded interval fixes the global central $Z$; it cannot itself be the desired sector-changing map.

A unitary categorical cup supplies the algebraic normalization $R_a^\dagger R_a=d_aI$, suggesting $V_a=R_a/\sqrt{d_a}$ in a physical defect Hilbert space. It does not by itself establish the finite-energy endpoint operator, its inherited Gauss domain, or the moment estimates in (2). Smearing an endpoint and then dividing by its expectation can destroy affinity and can amplify a fixed energy error by an arbitrarily small success probability. Those operations do not meet the criterion.

There is a relevant ultraviolet mathematical construction: current-subnet-preserving UCP maps and finite hypergroups arise for finite-index inclusions of conformal nets; see [Bischoff, generalized orbifolds](https://arxiv.org/abs/1608.00253) and [Bischoff–Del Vecchio–Giorgetti, Theorems 6.4 and 6.8](https://arxiv.org/html/2204.14105v2#S6). This supports looking for normalized maps rather than conjugation by a circle line. Extending such maps as the identity on all gauge observables would still fix $Z$. The charged gauge lift and its endpoint estimate are additional work, as is their identification with this particular physical test algebra.

## Positive fusion gives an actual phase kernel

Suppose the maps in (3) have been constructed and their *normalized closed-loop* composition obeys a finite unitary fusion algebra:

$$
F_aF_b=\sum_c p_{ab}^{c}F_c,\qquad
p_{ab}^{c}=\frac{N_{ab}^{c}d_c}{d_ad_b},
\qquad F_e=I.
\tag{5}
$$

Here $d_a>0$, $\sum_cN_{ab}^{c}d_c=d_ad_b$, and the orientation convention is fixed once for composition. The induced $\mathrm{SU}(N)_N$ family is commutative, so no order ambiguity occurs there. Physical fermionic normalization must be retained; equivalently one may use a finite hypergroup with its actual positive coefficients and Haar weights. The q-type normalization issue is recorded in [ns-defect.md](ns-defect.md).

Define the probability kernel on the ergodic phase space by

$$
K_a(x,B)=\mu_{F_a(x)}(B),\qquad
(K_af)(x)=\int_X f(y)K_a(x,dy).
\tag{6}
$$

For a mixture $\omega=\int x\,\mu_\omega(dx)$, continuity and affinity give $F_a(\omega)=\int F_a(x)\,\mu_\omega(dx)$. Unique ergodic disintegration consequently gives

$$
\mu_{F_a(\omega)}(B)
=\int_XK_a(x,B)\,\mu_\omega(dx).
$$

Applying this identity twice transfers (5) to

$$
K_aK_b=\sum_cp_{ab}^{c}K_c,\qquad K_e=I.
\tag{7}
$$

The sector support is exact: $K_a(x,X_{k+q_a})=1$ for $x\in X_k$. This is the step that turns phase images into an affine kernel action; arbitrary choices of decompositions would not suffice.

## Every defect orbit is finite

Put

$$
D=\sum_ad_a^2,\qquad
\pi_a=\frac{d_a^2}{D},\qquad
E=\sum_a\pi_aK_a.
$$

The normalized fusion identities imply

$$
E^2=E,\qquad EK_a=K_aE=E,\qquad E\geq D^{-1}I
\tag{8}
$$

as positive maps on bounded Borel functions. The last inequality retains the identity term. For a general finite hypergroup, replace $D^{-1}$ by its positive identity Haar weight $c$.

Here is a proof of finite orbits that does not assume $X$ finite. If $g=Ef$ is real and bounded, Jensen gives

$$
h=E(g^2)-g^2\geq0,\qquad Eh=0.
$$

But (8) gives $Eh\geq D^{-1}h$, so $h=0$. Therefore

$$
\int_X|g(y)-g(x)|^2\,E(x,dy)=0.
\tag{9}
$$

Apply (9) to $g=E1_B$ for a countable determining family of Borel sets. For $\nu_x=E(x,\cdot)$, one obtains $\nu_y=\nu_x$ for $\nu_x$-almost every $y$. Define

$$
\mathcal O_x=\{y:\nu_y=\nu_x\}.
$$

Then $\nu_x(\mathcal O_x)=1$. For every $y\in\mathcal O_x$,

$$
\nu_x(\{y\})=\nu_y(\{y\})\geq D^{-1}.
$$

In particular $x\in\mathcal O_x$, every point is an atom, and

$$
\boxed{\qquad
|\mathcal O_x|\leq\lfloor D\rfloor,\qquad
\nu_x(y)\geq D^{-1}\quad(y\in\mathcal O_x).
\qquad}
\tag{10}
$$

These sets are genuine equivalence classes. Since $E\geq\pi_aK_a$, every $K_a(x,\cdot)$ is supported on $\mathcal O_x$. Conversely every point of $\mathcal O_x$ is reached by at least one $K_a$, because all $\pi_a$ are positive. Thus they are precisely the finite defect orbits. The map $x\mapsto\nu_x$ also gives a standard Borel orbit quotient. If several labels act as the identity, their combined Haar weight improves (10).

The finite-set counterpart is related to [Sunder–Wildberger, Proposition 2.3 and Theorem 2.6](https://www.imsc.res.in/~sunder/act.pdf); (9) supplies the direct extension to the present possibly noncompact extreme boundary. No reversibility or integer boundary multiplicity was assumed.

Each orbit has stationary probability $\nu_{\mathcal O}$, since $EK_a=E$. If a defect has charge generating $\mathbb Z_N$, stationarity and the deterministic sector shift imply

$$
\nu_{\mathcal O}(X_k)=\frac1N,\qquad
N\leq|\mathcal O|\leq\lfloor D\rfloor.
\tag{11}
$$

Every sector contains at most $\lfloor D/N\rfloor$ orbit points. Finite fusion thus bounds each orbit; it does not bound the number of orbits.

## The normalized mass Ward equation

A loop around the physical renormalized mass field has the ultraviolet eigenvalue

$$
\lambda_a=\frac{S_{a,\mathrm{adj}}}{S_{0,\mathrm{adj}}},
\qquad r_a=\frac{\lambda_a}{d_a}.
$$

To use it here, the map $\Phi_a$ must be the normalized **closed-loop** operation appearing in this identity. Passing an open line through a mass insertion is not that operation.

Let $B_Q$ be the local filtered physical mass probes from tangent-ground.md. A sufficient source statement is

$$
\lim_{Q\to\infty}\sup_{\omega\in\mathcal T}
\left|\omega\!\left(\Phi_a(B_Q)\right)
-r_a\omega(B_Q)-(1-r_a)b\right|=0.
\tag{12}
$$

The uniform physical-source convergence on $\mathcal T$, together with (3), then gives $K_af=r_af$ for $f=\mathfrak m-b$ on $X$. The bilocal finite-band probe need not obey the primary-field identity at each finite $Q$. What is required is the common renormalized local-field limit in (12). Tangent-mass-source.md controls the source limit on both input and output states once (3) is known; identifying the closed-loop operation on that limit remains part of the defect construction.

More generally, a kernel representation by itself only distinguishes the invariant part

$$
b_{\mathcal O}=(E\mathfrak m)(x),\qquad x\in\mathcal O.
$$

It is constant on each orbit and can vary between orbits. If the remaining part $f=\mathfrak m-b_{\mathcal O}$ is in the mass eigenchannel, then $K_af=r_af$. If the exact ultraviolet identity is (12) with one scalar $b$, and some $r_a\ne1$, applying $E$ forces $b_{\mathcal O}=b$ on every orbit. Thus an orbit-dependent identity component is not silently replaced by a common counterterm.

With the stated Ward input, (1) becomes the exact finite-orbit envelope

$$
\boxed{\quad
\min_{X_k}\mathfrak m
=\inf_{\mathcal O}\left[
b_{\mathcal O}+
\min_{x\in\mathcal O\cap X_k} f(x)
\right].
\quad}
\tag{13}
$$

This handles an infinite phase space by finite problems on its defect orbits. It does not identify those finite problems with the conformal-embedding boundary representation.

## A rank-dependent consequence

For the fundamental line of $\mathrm{SU}(N)_N$, set $\theta=\pi/(2N)$. The Weyl-character formula gives

$$
d_{\mathrm f}=\csc\theta,\qquad
\lambda_{\mathrm f}=d_{\mathrm f}-4\sin\theta,\qquad
r_{\mathrm f}=1-4\sin^2\theta
=2\cos(\pi/N)-1.
\tag{14}
$$

Only the two extreme weight terms change between the vacuum and adjoint character evaluations; their total change is $-4\sin\theta$. This is the same normalized mass-loop character used in the category calculation, now acting on (6).

Let $M_k=\int_{\mathcal O\cap X_k}f\,d\nu_{\mathcal O}$. Stationarity, charge one, and $K_{\mathrm f}f=r_{\mathrm f}f$ give

$$
M_{k+1}=r_{\mathrm f}M_k.
\tag{15}
$$

For $N\geq3$, $0\leq r_{\mathrm f}<1$. Cycling (15) therefore proves

$$
\boxed{\quad
M_k=0\quad\text{for every sector of every orbit},\qquad N\geq3.
\quad}
\tag{16}
$$

Thus each sector's conditional Haar mean of the full mass response is $b_{\mathcal O}$. Any nonzero mass-channel values within a sector must include both signs. This is stronger than merely saying that the full orbit average vanishes, but it does not determine the sector minima.

At $N=2$, $r_{\mathrm f}=-1$. Jensen instead gives

$$
h=K_{\mathrm f}(f^2)-f^2\geq0,\qquad Eh=0,
$$

so (8) forces $h=0$. Every fundamental transition therefore satisfies $f(y)=-f(x)$. The other nonidentity simple line is neutral and occurs in the square of the fundamental; its transitions preserve $f$. The fundamental generates the $\mathrm{SU}(2)_2$ fusion algebra, so every orbit has a real constant $c_{\mathcal O}$ such that

$$
\boxed{\qquad
f(x)=(-1)^k c_{\mathcal O},
\qquad x\in\mathcal O\cap X_k,\quad N=2.
\qquad}
\tag{17}
$$

There can be several phase points in one sector, but their mass values coincide. A single orbit with nonzero $c_{\mathcal O}$ would give a positive slope after the established reference ordering fixes its orientation. Multiple orbits enter through (13), so a nonzero orbit alone does not prove a nonzero global tension without controlling the competing minima and their invariant shifts.

## Remaining construction

The new reduction is that positive finite fusion already supplies finite phase orbits and positive orbit weights. A globally finite vacuum algebra need not be assumed to formulate the mass Ward problem. These weights are probabilities, however; the kernel theorem supplies neither integer boundary multiplicities nor the canonical mass eigenline on each orbit.

The general physical task is specific: realize normalized charged cups/segments on the inherited gauge domain, establish their endpoint and source-complement energy estimates, and identify their local closed-loop limits on the physical mass source. Once those maps obey (5), the kernel, finite-orbit and rank-dependent mass statements above follow. The low-rank constructions linked above now supply this input at SU(2) and SU(3), with the latter's reduced local hypergroup and inherited physical reclosure. Equations (2)–(5) and (12) remain construction targets at general rank.

## A positive action with zero sector splitting

There is a compact exact limitation on what the kernel theorem can establish. For the adjoint mass character, every $r_a$ is real and lies in $[-1,1]$: self-conjugacy makes the modular character real, and the Perron bound for the fusion matrix gives $|\lambda_a|\leq d_a$. On the finite set $X=\mathbb Z_N\times\{+1,-1\}$ define

$$
K_a\bigl((k,s),(k+q_a,s')\bigr)
=\frac{1+ss'r_a}{2}.
\tag{18}
$$

All other entries are zero. These are probability kernels with exact charge shift. Their composition multiplies the sign correlations, and the character identity $r_ar_b=\sum_cp_{ab}^{c}r_c$, together with charge additivity in fusion, proves (7) exactly.

The nonzero function $f(k,s)=cs$, $c>0$, satisfies every mass Ward eigenvalue equation, with one common zero identity component. Nevertheless every sector minimum is $-c$, so all sector splittings vanish. For $N\geq3$, $|r_{\mathrm f}|<1$ makes the $2N$ points one defect orbit. At $N=2$ there are two oppositely oriented two-point orbits, in agreement with (17).

This is a positive fusion-action model, not a realization of the gauge theory, its boundary category or its local dynamics. It shows that even a nonzero mass channel, finite defect orbits and a common identity shift do not establish strict tension or the sine profile by themselves. The actual low-rank local maps and the obstruction to a stronger finite-circle extension are developed in [charged-defect-map.md](charged-defect-map.md).
