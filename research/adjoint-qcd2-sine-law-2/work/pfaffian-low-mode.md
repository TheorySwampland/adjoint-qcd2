# A bounded nonlinear low factor of the Pfaffian

Date: 2026-10-29. Status: an exact nonlinear factorization and refinement-uniform entropy reduction for the explicit massive Euclidean adjoint Wilson–Majorana regulator of [pfaffian-boundary.md](pfaffian-boundary.md), followed below by a direct extension to the canonical continuous-time spatial Wilson operator. A gauge-covariant scalar-Laplacian projection on a fixed physical block gives a uniformly bounded low determinant, including its full exterior Schur complement. The high factor remains uncontrolled and need not have a fermionic spectral gap above the chosen physical cutoff. Two same-regulator examples explain why this qualification is necessary.

## Regulator and projection

Use the positive finite Euclidean regulator

$$
D=m+\sum_{\mu=0}^1(W_\mu+\gamma_\mu\nabla_\mu),
\quad
\nabla_\mu=\frac{S_\mu-S_\mu^*}{2h_\mu},
\quad
W_\mu=\frac{2-S_\mu-S_\mu^*}{2h_\mu},
\tag{1}
$$

where the $S_\mu$ are real orthogonal adjoint covariant shifts, the two $\gamma_\mu$ are real symmetric anticommuting spin matrices, and $m>0$. Then $\operatorname{Re}D\geq m$, and the chosen real Majorana Pfaffian is positive. All gauge links and all heat-kernel electric representations are retained.

Define the spin-independent covariant scalar Laplacian

$$
\Delta_A=\sum_{\mu=0}^1\Delta_{A,\mu},
\qquad
\Delta_{A,\mu}=\frac{2-S_\mu-S_\mu^*}{h_\mu^2}.
\tag{2}
$$

Let $I$ be a rectangular block of fixed physical size, and let $\Delta_A^I$ be its Dirichlet compression, including the original diagonal terms on boundary sites. For a physical frequency $Q>0$ set

$$
p_A=\mathbf1_{[0,Q^2]}(\Delta_A^I),
\qquad P=1_{\mathrm{spin}}\otimes p_A,
\qquad \overline P=1-P.
\tag{3}
$$

Extend the range of $P$ by zero outside the block. This is an adaptive, gauge-covariant projection; it is not a fixed Fourier projection. It depends only on the interior block's scalar covariant Laplacian. The full exterior remains in $\overline P$.

The threshold can cross an eigenvalue as the links vary. The rank is allowed to change. All determinant functions below are defined at each configuration using the corresponding orthogonal splitting; no differentiability of this projection in the gauge field is required.

## Uniform rank bound

The scalar covariant heat kernel has the finite-lattice diamagnetic trace bound

$$
\operatorname{Tr}e^{-t\Delta_A^I}
\leq d\operatorname{Tr}e^{-t\Delta_0^I},
\qquad d=N^2-1.
\tag{4}
$$

For completeness, expand the heat kernel as the killed continuous-time nearest-neighbor walk in the block. Each closed path has the same nonnegative scalar walk weight as in the free operator, multiplied by an adjoint parallel transport. The real part of the trace of this orthogonal transport is at most $d$. Summing diagonal matrix elements proves (4), without any curvature or link regularity assumption.

Suppose the block has $n_\mu$ interior sites in direction $\mu$, with Dirichlet endpoint distance $\ell_\mu=(n_\mu+1)h_\mu$ bounded above by a fixed physical length $\overline\ell_\mu$. Its free scalar eigenvalues are sums of

$$
\frac4{h_\mu^2}\sin^2\frac{\pi j}{2(n_\mu+1)}
\geq\frac{4j^2}{\ell_\mu^2},\qquad1\leq j\leq n_\mu.
$$

Using $\sum_{j\geq1}e^{-cj^2}\leq\int_0^\infty e^{-cx^2}dx$ gives

$$
\operatorname{Tr}e^{-t\Delta_0^I}
\leq\frac{\pi\overline\ell_0\overline\ell_1}{16t}.
$$

Consequently

$$
\boxed{\displaystyle
r_A:=\operatorname{rank}P
\leq R_{I,Q}:=
\frac{d\pi e}{8}\overline\ell_0\overline\ell_1 Q^2.}
\tag{5}
$$

We used $\operatorname{rank}p_A\leq e^{tQ^2}\operatorname{Tr}e^{-t\Delta_A^I}$ and chose $t=Q^{-2}$. The right side can be replaced by its integer floor. The bound is uniform in the mesh, the interior gauge field, and the exterior volume. An enclosing rectangle gives the same type of bound for a more general fixed block.

## First-order bound including the boundary coupling

For $\psi\in\operatorname{ran}P$, zero extension gives

$$
\sum_\mu\langle\psi,\Delta_{A,\mu}\psi\rangle
=\langle\psi,\Delta_A^I\psi\rangle
\leq Q^2\|\psi\|^2.
\tag{6}
$$

Functional calculus of the unitary shift gives

$$
\|\nabla_\mu\psi\|^2\leq\langle\psi,\Delta_{A,\mu}\psi\rangle.
$$

Also $W_\mu=h_\mu\Delta_{A,\mu}/2$ and $0\leq\Delta_{A,\mu}\leq4/h_\mu^2$, so

$$
\|W_\mu\psi\|^2\leq\langle\psi,\Delta_{A,\mu}\psi\rangle.
$$

Summing the two directions and using Cauchy–Schwarz yields, with $c=2\sqrt2$,

$$
\boxed{\quad
\|(D-m)P\|\leq cQ,
\qquad
\|(D^*-m)P\|\leq cQ.
\quad}
\tag{7}
$$

These are full-space norms. They include hopping from a low block mode to the exterior. Retaining the Dirichlet diagonal in (2) is essential: its form includes the boundary cost of zero extension and therefore controls that hopping. No exterior-field bound enters (7).

## Exterior-uniform Feshbach bound

Write the exact orthogonal block decomposition of $D$ as

$$
D=\begin{pmatrix}A&B\\C&F\end{pmatrix}_{P\oplus\overline P},
\qquad
S=A-BF^{-1}C.
\tag{8}
$$

Accretivity gives $\|F^{-1}\|\leq1/m$. The Schur proof from pfaffian-boundary.md applies to any orthogonal projection, so

$$
\operatorname{Re}S\geq m.
\tag{9}
$$

Since $\overline PP=0$, equation (7) gives $\|B\|,\|C\|\leq cQ$ and $\|A\|\leq m+cQ$. Thus

$$
\boxed{\displaystyle
\|S\|\leq M_Q:=m+cQ+\frac{c^2Q^2}{m}.}
\tag{10}
$$

This bound is uniform in the refinement, every exterior configuration, every exterior volume, and every interior field. In particular, eliminating all exterior modes and all high scalar-Laplacian modes has not produced a large low determinant.

The projection in (3) is real and spin independent, so it commutes with the real antisymmetric charge-conjugation matrix. Its range and complement have even dimension. The compressed high matrix and the Schur matrix inherit real antisymmetric Majorana matrices, and their positive Pfaffian orientations are fixed by positive mass. Equivalently, their real determinants are positive by accretivity, and their positive square roots give the following scalar factors unambiguously.

## Exact entropy reduction with variable rank

Let $n=\dim D$, which is fixed by the finite regulator and independent of the gauge field. Use the normalized positive Pfaffian

$$
\widehat{\mathcal W}(U)=\det(D(U)/m)^{1/2}
=\mathcal W(U)/m^{n/2}.
$$

This differs from the original weight by one common scalar. Define

$$
\mathcal W_{\mathrm{lo}}(U)=\det(S(U)/m)^{1/2},
\qquad
\mathcal W_{\mathrm{hi}}(U)=\det(F(U)/m)^{1/2}.
$$

The determinant identity gives exactly

$$
\widehat{\mathcal W}=\mathcal W_{\mathrm{lo}}\mathcal W_{\mathrm{hi}}.
\tag{11}
$$

The powers of $m$ in the two factors are $r_A/2$ and $(n-r_A)/2$; their sum is always $n/2$. Thus a varying adaptive rank has not introduced a field-dependent normalization into the full weight.

All singular values of $S$ lie between $m$ and $M_Q$ by (9)–(10). Equations (5) and (10) therefore imply

$$
\boxed{\displaystyle
0\leq f_{\mathrm{lo}}(U):=\log\mathcal W_{\mathrm{lo}}(U)
\leq B_{I,Q,m}:=
\frac{R_{I,Q}}2
\log\left(1+\frac{cQ}{m}+\frac{c^2Q^2}{m^2}\right).}
\tag{12}
$$

This is an actual nonlinear low-Pfaffian bound, with the exterior Schur complement retained. For every probability measure $\nu$ on the finite gauge configurations, including the exact pure-gauge block bridge at fixed exterior data,

$$
\boxed{\displaystyle
\left|J(\nu,\mathcal W)-J(\nu,\mathcal W_{\mathrm{hi}})\right|
\leq B_{I,Q,m},
\qquad
J(\nu,W)=\log\nu(W)-\nu(\log W).}
\tag{13}
$$

Indeed, (11) and (12) place the difference of the two logarithmic partition integrals in $[0,B]$ and the difference of the two mean logarithms in the same interval. Their difference belongs to $[-B,B]$. No independence between low and high factors is used. The low factor alone satisfies $J(\nu,\mathcal W_{\mathrm{lo}})\leq\min(B,B^2/8)$.

Equations (12)–(13) also hold after averaging over the actual exterior distribution, since the constants are exterior independent. They reduce the full block entropy problem to the high factor. They do not bound that high-factor entropy.

## Canonical continuous-time extension

The same construction applies directly to the canonical coarse Wilson history operator of [determinant-seam.md](determinant-seam.md), without introducing a temporal lattice. At spatial spacing $h=2a$, put $v=1-ma\in(0,1)$ and use

$$
D_a=\gamma_0\partial_\tau+v\gamma_1\nabla_x+m+vW_x
\tag{13a}
$$

on $L^2([0,\beta];\mathbb C^{2dK})$, with the antiperiodic physical gauge twist at the temporal endpoints. The twist acts identically on the spin components. Bounded measurable spatial link histories suffice: at fixed spatial mesh the spatial matrices are bounded, so $D_a$ is closed on the twisted $H^1$ temporal domain. Its adjoint has the same domain and both operators have real part at least $m$.

Choose a rectangular spacetime block of temporal length $\ell_\tau$ and spatial Dirichlet endpoint distance at most $\overline\ell_x$. Its temporal endpoints lie away from the chosen thermal cut. Define the scalar block Laplacian by the closed form

$$
q_{\Delta,I}[u]=\|\partial_\tau u\|^2
+\langle u,\Delta_x u\rangle,
\qquad u\in H_0^1((\tau_0,\tau_0+\ell_\tau))
\otimes\mathbb C^{d n_x},
\tag{13b}
$$

with spatial zero extension and its retained Dirichlet diagonal. In a different temporal gauge, replace $\partial_\tau$ by its covariant derivative. Let $P_a$ be the spin identity times the spectral projection of this scalar operator below $Q^2$, extended by zero to the full cylinder.

The mixed Brownian/walk heat-kernel representation gives the same diamagnetic trace domination as (4). The free Dirichlet temporal heat trace is at most $\ell_\tau/(2\sqrt{\pi t})$, while the free spatial lattice trace is at most $\overline\ell_x\sqrt\pi/(4\sqrt t)$. Therefore

$$
\operatorname{rank}P_a\leq
R^{\mathrm{can}}_{I,Q}:=
\frac{d e}{4}\ell_\tau\overline\ell_xQ^2.
\tag{13c}
$$

The projection range is in the domain of $D_a$ and $D_a^*$: its functions have the temporal $H_0^1$ regularity required for zero extension into the full twisted $H^1$ domain. Its scalar energy controls both temporal and spatial derivatives and the spatial Wilson term. Thus (7) holds with

$$
c_{\mathrm{can}}=1+\sqrt2,
\qquad
\|(D_a-m)P_a\|,\ \|(D_a^*-m)P_a\|
\leq c_{\mathrm{can}}Q.
\tag{13d}
$$

The projection is finite rank and has range in both operator domains. Therefore the two off-diagonal blocks of $D_a$ extend to bounded finite-rank operators: one follows from $D_aP_a$, and the other from $D_a^*P_a$. Removing them is a bounded perturbation of the closed operator. The resulting diagonal operator is closed, and its adjoint is the corresponding diagonal compression of $D_a^*$. Hence the high block

$$
F_a=\overline P_aD_a\overline P_a
\quad\hbox{on}\quad
D(D_a)\cap\operatorname{ran}\overline P_a
$$

is closed and both $F_a$ and $F_a^*$ have real part at least $m$. Its range is closed by the lower bound; it is dense because $\ker F_a^*=0$. Thus it is surjective and $\|F_a^{-1}\|\leq1/m$. This proves maximal accretivity of the high compression in the form needed here, rather than assuming it for an arbitrary unbounded compression.

The finite Schur matrix $S_a$ now satisfies (9)–(10), with $c_{\mathrm{can}}$ in place of $c$. Define the reference operator

$$
D_{\mathrm{ref},a}=mP_a\oplus F_a.
$$

The relative operator $D_aD_{\mathrm{ref},a}^{-1}$ differs from the identity by finite rank, and elementary block elimination gives the Fredholm determinant identity

$$
\boxed{\quad
\det_{\mathrm F}(D_aD_{\mathrm{ref},a}^{-1})
=\det(S_a/m).
\quad}
\tag{13e}
$$

There is no standalone infinite-dimensional determinant of $F_a$ in this statement and no ultraviolet scalar to choose for the relative determinant. The real Majorana structure is preserved by the scalar projection. The path $(1-s)D_{\mathrm{ref},a}+sD_a$ remains accretive and real Majorana for $0\leq s\leq1$, so the positive square root of (13e) is the unambiguous finite-rank relative Pfaffian.

Let $\mathcal W_{\mathrm{can},a}>0$ be the canonically normalized closed fermion history weight already supplied by the Wilson comparison. Define

$$
\mathcal W_{\mathrm{lo},a}=\det(S_a/m)^{1/2},
\qquad
\mathcal W_{\mathrm{hi},a}
=\frac{\mathcal W_{\mathrm{can},a}}{\mathcal W_{\mathrm{lo},a}}.
\tag{13f}
$$

This defines the high factor by a finite-rank relative determinant, not by an unnormalized infinite product. Any common canonical vacuum scalar remains wholly in the high factor and cancels from its Jensen gap. Equations (12)–(13) hold exactly with

$$
B^{\mathrm{can}}_{I,Q,m}
=\frac{R^{\mathrm{can}}_{I,Q}}2
\log\left(1+\frac{c_{\mathrm{can}}Q}{m}
+\frac{c_{\mathrm{can}}^2Q^2}{m^2}\right).
\tag{13g}
$$

The constant is independent of spatial refinement, thermal circumference outside the block, spatial exterior volume, and arbitrary link histories. The entropy comparison holds for every probability law of those histories for which the Jensen gaps are defined; finiteness of one gap implies finiteness of the other because their difference is bounded. Thus the actual canonical nonlinear Pfaffian has an explicitly bounded low factor even though its complete block entropy remains unproved.

## Why a raw Fourier split is different

A fixed Fourier split before gauge fixing does not satisfy (7) for arbitrary gauge fields. There is an exact pure-gauge example in this same Wilson regulator.

Take SU(2), a spatial cycle with $M_1$ divisible by four, and

$$
g_j=\operatorname{diag}(e^{i\pi j/2},e^{-i\pi j/2}).
$$

This is a periodic SU(2) site gauge transformation. Transform the trivial links by $g_j$. Every plaquette remains the identity and the full Dirac matrix obeys $D_g=G D_0G^{-1}$, so its full Pfaffian is exactly unchanged. On the two charged adjoint components, the transformation shifts spatial momentum by $\pi/h_1$ modulo the Brillouin zone. The neutral component is unchanged.

Let $P_0$ be a fixed free Fourier projection containing a nonzero finite number of charged modes at fixed physical spatial and temporal momenta. Both the original and transformed matrices are translation invariant, so their Fourier low/high off-diagonal blocks vanish. The low Schur matrix is just the corresponding low compression. For a mode with spatial momentum zero, the transformed spatial Wilson term is $2/h_1$, while its spatial derivative vanishes. Its spin determinant is

$$
\left(m+\frac2{h_1}+W_0(\omega)\right)^2
+\left(\frac{\sin(h_0\omega)}{h_0}\right)^2.
\tag{14}
$$

At fixed physical $\omega$, the low logarithmic determinant therefore grows as a positive multiple of $\log(1/h_1)$, while its untransformed low determinant stays finite. The high determinant cancels this change exactly. No background-independent scalar subtraction can make both low factors finite.

This is a failure of a raw noncovariant split, not a divergent full Pfaffian or full entropy. It does not obstruct a construction after a specified gauge fixing with appropriate coefficient control. The adaptive projection (3) transforms with $G$, so it has no such pure-gauge artifact.

## A covariant Dirac split has no uniform low rank

An alternative projection onto singular values of the actual massive Dirac operator below a fixed physical threshold would isolate its fermionic infrared modes, but cannot have an all-background rank bound like (5).

On a fixed flat two-torus, take the SU(2) connection on $L^n\oplus L^{-n}$ with the two opposite constant curvatures. Its rank-two SU(2) bundle is topologically trivial, and its adjoint complexification is

$$
\mathcal O\oplus L^{2n}\oplus L^{-2n}.
$$

The charged summands have $2n$ chiral zero modes each. Flat spin twists, including antiperiodic time, do not change the count. Thus the adjoint continuum Dirac operator has at least $4n$ zero modes, and its massive operator $m+\slashed\nabla$ has at least $4n$ singular values equal to $m$. The explicit magnetic-torus construction is given by [Tenjinbayashi–Igarashi–Fujiwara](https://arxiv.org/abs/hep-th/0506259); the same family was used for the global Schatten obstruction in [boundary-trace.md](boundary-trace.md).

This also supplies a genuine finite-Wilson diagonal family. Fix $n$ first and choose a smooth global trivialization of its SU(2) bundle. Discretize its connection by link parallel transports and sample a basis of the finite-dimensional continuum zero-mode space. On this fixed smooth space, Riemann-sum inner products converge, the covariant centered difference converges to its derivative, and the Wilson term tends to zero. Hence, for every $\epsilon>0$, at all sufficiently fine meshes the sampled space has dimension $4n$ and obeys

$$
\|D_h\psi\|\leq(m+\epsilon)\|\psi\|
$$

for every vector in it. Uniformity over that subspace follows from its finite dimension. The min–max principle for $D_h^*D_h$ gives at least $4n$ singular values below $m+\epsilon$. For any fixed $Q_{\mathrm D}>m$, choose $\epsilon<Q_{\mathrm D}-m$, then a sufficiently fine mesh for each $n$. This produces exact finite-regulator backgrounds with an unbounded number of singular values below $Q_{\mathrm D}$ on the same physical torus. No numerical diagonalization is involved.

## What remains in the high factor

The scalar covariant Laplacian avoids that rank divergence, but its high subspace is not a uniformly high-energy fermion subspace. In the continuum charged constant-field example, the lowest scalar Landau energy is $|B|$, while the spin-curvature term cancels it in one chirality of the Dirac square. For $|B|>Q^2$, these charged Dirac zero modes are therefore high scalar-Laplacian modes. Accretivity of the high compression guarantees invertibility at mass $m$; it does not improve the inverse bound to $O(1/Q)$.

For the rough gauge measure, the bare scalar Laplacian may also require a scalar ultraviolet shift before it has an intended continuum spectral interpretation. The theorem above needs no such interpretation: it is an exact bounded-factor construction at each finite regulator. It does not assert that a fixed $Q$ captures a nonzero probabilistic fraction of physical Dirac infrared states.

The remaining entropy task is consequently precise. One must bound $J(\nu,\mathcal W_{\mathrm{hi}})$ after the common normalization in (11), under the actual bridge and exterior averaging. The finite low factor can no longer cause its divergence, but the high factor still contains strong-field low Dirac modes, nonlocal exterior response, and ultraviolet fluctuations. A centered spectral or symmetrized-determinant estimate must control those effects; a high-frequency geometric-series argument based only on the scalar cutoff is invalid.
