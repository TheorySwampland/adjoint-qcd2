# Local cubic support and forced return

Date: 2026-11-01. Status: a new domain-safe consequence of the admitted current-support theorem; awaiting independent review. Under zero neutral response, the universal primary code extends to finite products of one actual smooth current and one bounded primary. A bilocal color-cubic operator then has an exact Ward anticommutator with a primary. For disjoint current and primary profiles, the affine central term forces a strictly positive quantitative return through the complementary support. This is compatible with one-primary detection and does not prove nonvanishing. No global cubic-coordinate domain, operator-core upgrade, or primary-sector absorption is assumed.

## Common supported domain

Assume $\beta_0=0$. Write $P$ for the ordinary universal tangent support of [tangent-support-induction.md](tangent-support-induction.md), and $p_\varphi$ for the support of one admitted anchored tangent lift. Thus

$$
p_\varphi\leq P,\qquad
P\psi(f)P=0
\quad\text{for every real compact primary profile }f.
\tag{1}
$$

All states and currents can be placed in a common standard representation of their locally normal anchored folium. Equivalently, first restrict the universal bidual to the central locally normal summand supporting these states. The ordinary support projections in (1) are unchanged by that restriction. Let $M$ denote this represented von Neumann algebra, and let $\xi_\varphi$ be the canonical vector of $\varphi$.

For each admitted full smooth anchored current $S$, the [current-loop result](current-loop-defect.md) gives

$$
\xi_\varphi\in\operatorname{Dom}S,
\qquad
S\xi_\varphi\in p_\varphi\mathcal H.
\tag{2}
$$

Affiliation propagates this statement to $b'\xi_\varphi$, $b'\in M'$. Define

$$
\mathcal D_P
=\operatorname{span}\{b'\xi_\varphi:
\varphi\text{ admitted},\ b'\in M'\}.
\tag{3}
$$

The closure of $M'\xi_\varphi$ is $p_\varphi\mathcal H$, so $\mathcal D_P$ is dense in $P\mathcal H$. It is contained in the domain of every admitted smooth current, and

$$
S\mathcal D_P\subset P\mathcal H.
\tag{4}
$$

Equation (4) does not say $S\mathcal D_P\subset\mathcal D_P$, and no operator-core property is assigned to $\mathcal D_P$.

## One-current descendant detection

The actual current action on the anchored CAR is a local color rotation. For a smooth current profile $u$ and a compact primary profile $f$,

$$
[S(u),\psi(f)]=i\psi(\operatorname{ad}_u f).
\tag{5}
$$

Its right side is bounded. More precisely, the current unitary conjugates $\psi(f)$ to the primary with the pointwise rotated profile, and this orbit is norm differentiable. The bounded-commutator domain theorem therefore gives

$$
\psi(f)\operatorname{Dom}S\subset\operatorname{Dom}S,
\qquad
S\psi(f)\eta=\psi(f)S\eta+i\psi(\operatorname{ad}_uf)\eta.
\tag{6}
$$

This is a property of the already specified current generator. It does not require $P$ to reduce its unitaries.

Let $F=\psi(f)$ and $\eta\in\mathcal D_P$. From (1), $F\eta\in(1-P)\mathcal H$. For every $\zeta\in\mathcal D_P$, self-adjointness of $S$, (4), and (6) give

$$
\langle\zeta,SF\eta\rangle
=\langle S\zeta,F\eta\rangle=0.
$$

Density in $P\mathcal H$ therefore proves $PSF\eta=0$. Also $PFS\eta=0$, because $S\eta\in P\mathcal H$ and $PFP=0$. Hence

$$
\boxed{\displaystyle
PS\psi(f)\eta=P\psi(f)S\eta=0,
\qquad \eta\in\mathcal D_P.}
\tag{7}
$$

The use of the universal support matters: testing against the domains of all admitted states proves compression by $P$, rather than merely by the support of the input state. The corresponding statewise statement follows by using one support throughout.

Every vector in (7) is defined under the original second-moment hypothesis. For real $f$,

$$
\|S\psi(f)\eta\|
\leq\frac{\|f\|_2}{\sqrt2}\|S\eta\|
+\frac{\|\operatorname{ad}_uf\|_2}{\sqrt2}\|\eta\|,
\qquad
\|\psi(f)S\eta\|
\leq\frac{\|f\|_2}{\sqrt2}\|S\eta\|.
\tag{8}
$$

No second application of an unbounded current occurs. Finite sums of these descendants obey (7) by linearity, and limits obey it whenever their vectors converge in the state norm.

## Exact bilocal cubic Ward identity

Choose a common anchor and an orthonormal color basis. For real scalar compact profiles $f,g$, write

$$
F_f^A=\psi^A(f),\qquad S_g^A=J^A(g),
\qquad
\{F_f^A,F_k^B\}=\delta^{AB}\langle f,k\rangle I,
$$

$$
[S_g^A,F_k^B]=if^{ABC}F_{gk}^C.
\tag{9}
$$

Define the bilocal color-cubic operator on the intersection of the current domains by

$$
H_{f,g}=\sum_A F_f^A S_g^A
=\frac12\sum_A\{F_f^A,S_g^A\}.
\tag{10}
$$

The equality follows from $f^{AAC}=0$. This is a symmetric operator on its natural common domain; no self-adjoint closure of this sum is needed below. Equation (7) gives

$$
PH_{f,g}\eta=0,\qquad \eta\in\mathcal D_P.
\tag{11}
$$

The actual current second moments suffice for its vector norm:

$$
\boxed{\displaystyle
\|H_{f,g}\eta\|^2
\leq\frac{d\,\|f\|_2^2}{2}
\sum_A\|S_g^A\eta\|^2,
\qquad d=N^2-1.}
\tag{12}
$$

For another primary $F_k^B$, each term $S_g^AF_k^B\eta$ is defined by (6). Direct CAR and (9) then give the exact vector identity

$$
\boxed{\displaystyle
\{H_{f,g},F_k^B\}\eta
=\langle f,k\rangle S_g^B\eta
+R_{f,g,k}^B\eta,}
\tag{13}
$$

where the entire remainder is the bounded two-primary operator

$$
R_{f,g,k}^B
=i\sum_{A,C}f^{ABC}F_f^AF_{gk}^C.
\tag{14}
$$

For example,

$$
\|R_{f,g,k}^B\|
\leq\frac12\left(\sum_{A,C}|f^{ABC}|\right)
\|f\|_2\|gk\|_2.
$$

Thus (13) requires no coincident field product, normal-ordering limit, or higher current moment.

Put $Q=1-P$. Equations (1), (4), and (11) turn (13) into a complementary-return identity:

$$
\boxed{\displaystyle
\langle f,k\rangle S_g^B\eta+PR_{f,g,k}^B\eta
=PH_{f,g}QF_k^B\eta
+PF_k^BQH_{f,g}\eta.}
\tag{15}
$$

The displayed projections do not assert domain preservation by $Q$: here $QF_k^B\eta=F_k^B\eta$ is already in the required current domains, and $QH_{f,g}\eta=H_{f,g}\eta$ is already a defined vector. In particular,

$$
\begin{aligned}
&\|PH_{f,g}QF_k^B\eta\|^2
+\|PF_k^BQH_{f,g}\eta\|^2\\
&\hspace{10mm}\geq\frac12
\|\langle f,k\rangle S_g^B\eta+PR_{f,g,k}^B\eta\|^2.
\end{aligned}
\tag{16}
$$

## Forced return from the affine central term

The cleanest consequence uses disjoint profiles. Choose $\|f\|_2=1$ and place the support of $g$ away from that of $f$. Taking $k=f$ gives $gf=0$, so (13) and (15) reduce exactly to

$$
\{H_{f,g},F_f^B\}\eta=S_g^B\eta,
$$

$$
S_g^B\eta
=PH_{f,g}QF_f^B\eta
+PF_f^BQH_{f,g}\eta.
\tag{17}
$$

Choose two such current profiles $g_1,g_2$ in the same interval disjoint from $\operatorname{supp}f$, and use the same color $B$. Their Lie-bracket term is zero, leaving the actual affine central relation

$$
[S_{g_1}^B,S_{g_2}^B]
=i\kappa\,\sigma(g_1,g_2)I.
\tag{18}
$$

Here $\sigma$ is the fixed Schwinger symplectic form. In the unit-circle Fourier convention it is $\sigma(g_1,g_2)=\int g_1'(x)g_2(x)\,dx/(2\pi)$; reversing the current orientation changes only its sign. Smooth profiles with nonzero $\sigma$ can be chosen even if zero means are retained: take $g_1=\chi'$ and $g_2=\chi''$ for a nonzero smooth compact bump $\chi$ in that interval.

The finite-second-moment Weyl uncertainty inequality gives, for a unit $\eta\in\mathcal D_P$,

$$
\|S_{g_1}^B\eta\|^2+\|S_{g_2}^B\eta\|^2
\geq\kappa|\sigma(g_1,g_2)|.
\tag{19}
$$

This formulation uses the ambient Weyl current relation and the two first generator domains. It does not require $\eta\in\operatorname{Dom}(S_{g_1}S_{g_2})$ or a restricted current core: the inequality follows by expanding the Weyl relation to second order in its vector-state expectation, using the finite second moments.

Summing (16) in the disjoint case yields the quantitative all-rank conclusion

$$
\boxed{\displaystyle
\sum_{j=1}^2\left[
\|PH_{f,g_j}QF_f^B\eta\|^2
+\|PF_f^BQH_{f,g_j}\eta\|^2
\right]
\geq\frac\kappa2|\sigma(g_1,g_2)|>0.}
\tag{20}
$$

In particular this applies to each normalized canonical tangent vector $\xi_\varphi$. Every operator in (20) is a finite product of the admitted smooth currents and bounded compact primary fields. The positivity is supplied by the actual affine central charge, not by an abstract code model.

Equation (20) excludes an additional two-error-detection assertion: although both the primary and its one-current descendant have zero supported compression, their composite returns cannot all vanish. This is consistent with the exact one-primary code (1). It identifies a necessary return channel and makes clear why removing the complementary projection in a cubic Ward calculation would give a false contradiction.

## Coincident cubic boundary

The local supercurrent $\mathcal G(u)\propto\int u(x):J^A(x)F^A(x):\,dx$ is a different operator from a fixed bilocal $H_{f,g}$. To infer $P\mathcal G(u)\eta=0$ from (7), one needs a sequence of finite current–primary descendants $C_n$ with

$$
C_n\eta\longrightarrow\mathcal G(u)\eta
\quad\text{in Hilbert-space norm on the states under consideration.}
\tag{21}
$$

Finite second moments of each separately smeared current prove (8) and (12), but do not by themselves prove (21) when the two smearings approach the diagonal. A normal-ordering identity on a finite-energy vacuum core is not yet that statewise passage. Likewise, existence of a smeared supercurrent through a local stress bound would not alone prove convergence of the selected point-split descendants on the supported vector.

No such limit is needed for the exact result (20). Conversely, even (21) would extend one-error detection to that cubic operator; an additional argument would still be needed to eliminate the two-error returns in (15). The calculation therefore supplies a genuine local Ward and return theorem while leaving the physical nonvanishing problem open.
