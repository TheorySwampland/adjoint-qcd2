# Boundary transmission and trace control

Date: 2026-10-29. Status: a uniform boundary trace theorem for static Cartan backgrounds; a cutoff-uniform separated-resolvent trace estimate under a bounded-background hypothesis; and an explicit obstruction to uniform **global** Schatten control. The full gauge-integrated, center-resolved seam estimate remains open.

The starting point is the all-history operator-norm estimate in [determinant-seam.md](determinant-seam.md). This note advances the trace question without replacing it by another operator-norm estimate.

## Restricted boundary theorem

Consider a Euclidean cylinder $[0,w]\times S^1_\beta$, with fixed $m,w,\beta>0$, and one charged component in a static Abelian background

$$
A_x=0,\qquad A_\tau=i a(x),\qquad a\in L^1([0,w];\mathbb R).
\tag{1}
$$

A temporal spin/gauge twist gives Fourier frequencies

$$
\omega_n=\frac{2\pi(n+\alpha)}\beta,
\qquad q_n(x)=\omega_n+a(x),\qquad n\in\mathbb Z.
$$

For each mode use the real first-order operator

$$
D_n=m-\sigma_1\partial_x-iq_n(x)\sigma_2.
\tag{2}
$$

Let $P_\pm=(1\pm\sigma_1)/2$ and $b_+=(1,1)^T/\sqrt2$. Impose zero left incoming component, $P_-u(0)=0$, and prescribe the right incoming component, $P_+u(w)=j b_+$. The left outgoing component is then

$$
P_+u(0)=t_nj b_+,
\qquad
t_n=\frac2{\mathbf1^TU_n(w)\mathbf1},
\tag{3}
$$

where

$$
U_n'=(q_n\sigma_3+m\sigma_1)U_n,\qquad U_n(0)=I,
\qquad\mathbf1=(1,1)^T.
\tag{4}
$$

The boundary-to-boundary transmission operator $\mathcal T_w$ is diagonal in the temporal Fourier basis with positive eigenvalues $t_n$. It is trace class and satisfies

$$
\boxed{\displaystyle
\|\mathcal T_w\|_1=\sum_{n\in\mathbb Z}t_n
\le\sqrt2\,e^{-mw/2}\coth\frac{\pi w}{2\beta}
\le\sqrt2\,e^{-mw/2}\left(1+\frac{2\beta}{\pi w}\right).}
\tag{5}
$$

The bound is independent of the size, sign, and variation of $a(x)$ and of the holonomy shift $\alpha$. A background in a fixed Cartan subalgebra decomposes into the $N^2-1$ adjoint weight components; summing (5) gives the same bound multiplied by $N^2-1$. The statement includes the neutral Cartan components.

These are characteristic, maximally accretive boundary conditions. They are not imposed as an arbitrary self-adjoint bag domain. For homogeneous incoming data, integration by parts gives

$$
\operatorname{Re}\langle u,D_nu\rangle
=m\|u\|^2+\tfrac12\big(\|u(0)\|^2+\|u(w)\|^2\big)
\ge m\|u\|^2.
\tag{6}
$$

For general incoming and outgoing data, the same identity shows that the full boundary scattering map is contractive.

## Positive transfer proof

Multiplying $D_nu=0$ by $\sigma_1$ gives exactly (4). The left boundary condition makes $u(0)=c b_+$, while the right condition requires $c\,b_+^TU_n(w)b_+=j$. This proves (3).

Expand the transfer matrix in insertions of its off-diagonal constant $m\sigma_1$, treating $q_n\sigma_3$ exactly. Each term is a path with an initial spin $s=\pm1$ and finitely many flips. Its weight is positive:

$$
m^r\exp\!\left(\int_0^w s(x)q_n(x)\,dx\right)
\,dx_1\cdots dx_r,
\qquad0<x_1<\cdots<x_r<w.
\tag{7}
$$

The sum of all entries $\mathbf1^TU_n\mathbf1$ contains both initial spins and every flip number. Its two no-flip terms imply

$$
\mathbf1^TU_n(w)\mathbf1\ge2\cosh Q_n,
\qquad
Q_n=\omega_nw+\int_0^w a(x)\,dx.
\tag{8}
$$

Pair every path with the path of opposite initial spin and the same flip locations. Their exponential factors add to $2\cosh\int s q_n\ge2$. Summing over every flip number gives

$$
\mathbf1^TU_n(w)\mathbf1
\ge2\sum_{r\ge0}\frac{(mw)^r}{r!}=2e^{mw}.
\tag{9}
$$

Consequently,

$$
0<t_n\le\min\{e^{-mw},\operatorname{sech}Q_n\}
\le\sqrt2\,e^{-mw/2}e^{-|Q_n|/2}.
\tag{10}
$$

Writing $Q_n=2\pi w(n+\delta)/\beta$ and maximizing the shifted exponential sum over $\delta$ gives

$$
\sum_ne^{-\pi w|n+\delta|/\beta}
\le\coth\frac{\pi w}{2\beta}.
$$

This proves (5). The proof uses separation, boundary normalization, and positivity of the scalar transfer paths. It never bounds the trace by the full bulk number of low Dirac modes.

The same estimate applies to a flat buffer with an arbitrary temporal connection: a unitary gauge transformation reduces its one-dimensional temporal connection to a constant holonomy, and endpoint unitary factors preserve transmission singular values. It does not apply automatically when the curvature has general time dependence or the color matrices fail to commute along the buffer.

## Relation to the Wilson cut

The characteristic projectors in (6) agree with the incoming components selected by the spatial Wilson compression. In the conventions of [determinant-seam.md](determinant-seam.md), put $\gamma_x=-\sigma_1$ and write

$$
D_a=\gamma_\tau\nabla_\tau+m+
\frac vh\big(1-P_-^{\gamma_x}S-P_+^{\gamma_x}S^\dagger\big),
\qquad h=2a.
\tag{11}
$$

At the left endpoint the missing backward hopping multiplies $P_+^{\gamma_x}=P_-$. At the right endpoint the missing forward hopping multiplies $P_-^{\gamma_x}=P_+$. Thus zero external lattice values suppress exactly the two incoming components used above. This is an algebraic matching of the boundary projectors. Fixed-mode finite-difference transfer converges to (4) for a fixed sufficiently regular background, but a uniform passage of the entire boundary determinant or trace through the lattice limit has not been proved here.

For general histories the same decomposition gives a useful finite-cutoff transfer structure. In a local axial gauge, set $b=v/h$, $M=m+b$, $q=b/M$, and $K_r=\nabla_{\tau,r}/M$, which is skew-adjoint. Solving the two chiral recurrence equations gives a spatial transfer matrix, up to the choice of direction,

$$
\mathsf T_r=
\begin{pmatrix}
q&-K_r\\
K_r&q^{-1}(1-K_r^2)
\end{pmatrix}.
\tag{12}
$$

It is positive as a quadratic form: the Schur complement of its upper-left block is $q^{-1}I$. The equivalent local scattering matrix is

$$
\mathsf S_r=
q(1-K_r^2)^{-1}
\begin{pmatrix}1&-K_r\\-K_r&1\end{pmatrix},
\tag{13}
$$

whose singular values are $q/\sqrt{1+\omega^2/M^2}$ for the spectral values $i\omega/M$ of $K_r$. In particular it is a contraction. Every one-dimensional temporal connection has uniformly spaced spectrum after a holonomy shift. These facts support a boundary-transfer approach.

They are not yet a global trace estimate. Transfer through many cells couples stable and unstable components, and its boundary scattering matrix involves a Schur complement, not a product of the local contractions (13). The site-dependent temporal connections need not commute. Applying Schatten Hölder directly to a presumed positive heat evolution would omit this distinction. The scalar positivity behind (7) supplies the missing control in the restricted theorem; its non-Abelian replacement remains to be found.

## Bounded-background separated trace lemma

A second, more general estimate is available when the connection is bounded in a common gauge. It is useful for smooth backgrounds or a fixed physical smoothing scale, and states explicitly which norm would need gauge-integrated control.

Take a spatial circle of fixed length $L_0$, temporal circumference $\beta$, and the free Wilson operator $D_{0,a}$ with a commuting flat holonomy. Assume $ma\le1/2$. Its Fourier singular values are

$$
s(p,\omega)^2
=m^2+4b(m+b)\sin^2(hp/2)+\omega^2,
\qquad b=\frac{1-ma}{2a}.
\tag{14}
$$

For momenta in the principal Brillouin zone,

$$
s(p,\omega)^2\ge m^2+c^2p^2+\omega^2,
\qquad c=\frac{\sqrt3}{\pi}.
\tag{15}
$$

Let $r=2(N^2-1)$ include spin and color. A shifted one-dimensional lattice sum is bounded by twice its maximum plus its integral. Applying this first in $\omega$ and then in $p$ yields the uniform estimate

$$
\|D_{0,a}^{-1}\|_3^3\le r\left[
\frac4{m^3}+\frac{2L_0}{\pi c m^2}
+\frac{2\beta}{\pi m^2}+\frac{\beta L_0}{2\pi c m}
\right]=:\mathcal C_0.
\tag{16}
$$

For fixed $L_0,m$ this is $O(\beta)$ as $\beta\to\infty$, uniformly in $a$ and the flat holonomy. The continuum free operator obeys the analogous estimate with $c=1$.

Now suppose

$$
D_a=D_{0,a}+V_a,\qquad\|V_a\|\le\Lambda,
\qquad\operatorname{Re}D_a,\operatorname{Re}D_a^\dagger\ge m.
\tag{17}
$$

This is an explicit hypothesis, not a property established for arbitrary gauge histories. With $R_a=D_a^{-1}$, the resolvent identity gives

$$
R_a=D_{0,a}^{-1}(1-V_aR_a),
\qquad
\|R_a\|_3\le(1+\Lambda/m)\|D_{0,a}^{-1}\|_3.
\tag{18}
$$

Let $A,B$ be separated spatial supports. Choose two nested scalar cutoffs $f,g$ such that $f=1$ on $A$, $f=0$ near $B$, $g=1$ on $A$, and $g=0$ on both endpoints of every edge on which $f$ changes. Two commutator identities give the exact factorization

$$
1_AR_a1_B
=1_AR_a[D_a,g]R_a[D_a,f]R_a1_B.
\tag{19}
$$

The first identity is $fR_a-R_af=R_a[D_a,f]R_a$; the second separates $A$ from the support of the first commutator. For the actual gauge-covariant Wilson operator, the commutator bounds are $\|[D_a,f]\|\le v\operatorname{Lip}_h(f)$ and similarly for $g$.

Schatten Hölder with three $\mathcal S_3$ factors proves trace class. To retain exponential separation, conjugate by the weight $e^{\phi}$ from the previous note with $\operatorname{Lip}\phi=m/4$. Its perturbation has norm at most $m/2$, its inverse norm is at most $2/m$, and its $\mathcal S_3$ norm is at most $2(1+\Lambda/m)\|D_{0,a}^{-1}\|_3$. Weighted commutators enlarge their bounds by at most a fixed factor. One convenient conservative estimate is

$$
\boxed{\displaystyle
\|1_AR_a1_B\|_1
\le32(1+\Lambda/m)^3\,
\operatorname{Lip}_h(f)\operatorname{Lip}_h(g)\,
\mathcal C_0\,e^{-m d(A,B)/4}.}
\tag{20}
$$

Smooth transitions over fixed physical widths make the two Lipschitz constants cutoff independent. Thus (20) is an actual trace estimate, not merely a bound on the largest singular value. The same reasoning applies in the continuum with bounded lower-order perturbation and the corresponding free $\mathcal S_3$ estimate.

The spatial supports in (20) are volume cutoffs. A raw boundary evaluation has an additional normalization, and a sharp lattice boundary hopping scales as $1/a$. Equation (20) should therefore be used with smooth seam commutators or with an independently controlled boundary Poisson map. It does not directly bound every sharp-boundary Schur complement. Also, $\mathcal C_0$ depends on $L_0$; a seam application needs a block of fixed physical width, or a local version of the argument, rather than inserting the full growing circumference.

## Curvature dependence and gauge integration

For a smooth connection on a strip one can first use axial gauge $A_x=0$ and then make the temporal connection at one edge constant. Write that constant as $H$. In this gauge,

$$
A_\tau(x,\tau)-H
=\int_0^x F_{x\tau}(s,\tau)\,ds.
\tag{21}
$$

Consequently a strip of width $w$ with bounded curvature supplies a comparison to a flat reference with

$$
\Lambda\le w\|F_{x\tau}\|_\infty
\tag{22}
$$

in the continuum. Discretizations of a fixed bounded smooth connection have an analogous cutoff-independent lower-order perturbation bound. Equations (20)–(22) give a precise background-dependent route, and an averaged bound would follow if the relevant local third moments of $1+\Lambda/m$ were uniform under the gauge measure.

That moment condition has not been established and is not automatic. In two-dimensional Yang–Mills theory the curvature is distributional in the continuum. Already for a pure-gauge plaquette of area $\varepsilon^2$, the heat-kernel small-time scaling gives a Lie-algebra holonomy increment of size $g\varepsilon$. Dividing it by the plaquette area makes a pointwise curvature variable of size $g/\varepsilon$. Thus a uniform $L^\infty$ curvature moment is the wrong estimate for the unsmoothed gauge measure. The classical smooth-background result cannot simply be integrated using (22). A local, gauge-covariant averaged estimate that retains cancellations or uses a fixed physical smoothing scale is required.

## Global Schatten obstruction

There is a stronger reason to avoid replacing separated trace norms by a universal full-volume $\mathcal S_3$ norm. Such a universal bound is false even on a fixed compact torus with smooth SU(2) connections.

Let $L^n$ be a Hermitian line bundle of degree $n>0$ on a flat torus and form

$$
E=L^n\oplus L^{-n}.
$$

Its determinant is trivial, and its rank-two SU(2) bundle is topologically trivial on this two-dimensional base. Give it the direct-sum constant-curvature connection. Its complexified adjoint bundle decomposes as

$$
\operatorname{End}_0(E)
\simeq\mathcal O\oplus L^{2n}\oplus L^{-2n}.
\tag{23}
$$

On a genus-one surface the chiral Dirac index of a line bundle is its degree; a positive-degree constant-curvature line bundle has that many zero modes of one chirality. A flat spin twist, including antiperiodic thermal spin structure, changes no degree or count. Thus the two charged adjoint summands supply at least $4n$ complex Dirac zero modes. This can also be seen from the explicit magnetic-torus solutions in [Tenjinbayashi–Igarashi–Fujiwara, arXiv:hep-th/0506259](https://arxiv.org/abs/hep-th/0506259).

For $D_m=m+\slashed\nabla$ each zero mode is a singular vector of $D_m^{-1}$ with singular value $1/m$. Therefore

$$
\|D_m^{-1}\|_3^3\ge\frac{4n}{m^3},
\tag{24}
$$

which diverges over this family of smooth backgrounds at fixed area, mass, and spin structure. The operator-norm accretivity bound remains $1/m$ throughout. This is not an obstruction to the desired **separated-boundary** trace bound: zero-mode kernels may be spatially localized, and off-diagonal projection can remove the large bulk multiplicity. The explicit restricted theorem (5) illustrates why retaining that geometry can be decisive.

## Remaining bridge

Two parts of the trace problem are now concrete. Scalar static transfer admits a gauge-independent $O(\beta)$ boundary trace estimate, and general bounded-background smooth-seam propagation admits the explicit trace bound (20). The latter necessarily retains background dependence if it passes through a global Schatten norm.

The most useful next extension is a direct non-Abelian boundary scattering estimate, using (12)–(13) and the uniform one-dimensional temporal spectral counting while preserving the Schur-complement structure. It must accommodate time-dependent noncommuting connections rather than replacing their evolution by a product of positive heat semigroups. Alternatively, a local gauge-integrated version of (20) could control the determinant seam after the common ultraviolet scalar is isolated.

Even a successful trace estimate would still need the center-resolved boundary gluing and local seam normalization described in [determinant-seam.md](determinant-seam.md). The Fourier-projection obstruction there remains operative. The present results do not establish the proposition's thermodynamic limit or its small-mass sine coefficient.
