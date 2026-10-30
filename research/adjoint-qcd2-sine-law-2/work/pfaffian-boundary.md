# Pfaffian boundary dependence at positive mass

Date: 2026-10-29. Status: exact finite-regulator bounds for an explicitly specified positive Euclidean adjoint Wilson–Majorana Pfaffian. They prove that conditional block entropy is uniformly bounded in exterior volume and exterior gauge configuration at every fixed mesh. Their bounds diverge under physical-block refinement. No continuum-uniform entropy estimate, unbounded continuum conditional-entropy example, or strict tension theorem is obtained.

The purpose is to investigate the actual determinant in the block Jensen gap from [center-block.md](center-block.md), rather than replace it by an arbitrary positive center-blind weight. The Euclidean regulator is specified below. Identification of its temporal-refinement limit with the canonical staggered comparison remains a separate task; a claim about arbitrary temporal discretizations is not made.

## An explicit positive Euclidean regulator

Take a finite rectangular two-dimensional lattice, with spacings $h_0,h_1>0$, periodic gauge links, and a fixed real fermion spin structure, including antiperiodic temporal boundary conditions. Let $d=N^2-1$. On the real adjoint color space, the covariant shifts $S_\mu$ are real orthogonal matrices. The wrap sign for an antiperiodic direction is included in $S_\mu$. Define

$$
\nabla_\mu=\frac{S_\mu-S_\mu^T}{2h_\mu},
\qquad
W_\mu=\frac{2-S_\mu-S_\mu^T}{2h_\mu}\geq0,
$$

$$
D(U)=m+\sum_{\mu=0}^1\bigl(W_\mu+\gamma_\mu\nabla_\mu\bigr),
\qquad
\gamma_0=\sigma_1,\quad\gamma_1=\sigma_3,\quad m>0.
\tag{1}
$$

Spin and color-position factors are tensored. The symmetric real $\gamma_\mu$ anticommute and square to one. Put

$$
C=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

The matrices $C\gamma_\mu$ are symmetric, while $C$ and $\nabla_\mu$ are antisymmetric. Therefore $CD$ is real antisymmetric. Moreover,

$$
\operatorname{Re}\langle v,Dv\rangle
=m\|v\|^2+\sum_\mu\langle v,W_\mu v\rangle
\geq m\|v\|^2,
\qquad \|D^{-1}\|\leq m^{-1}.
\tag{2}
$$

The same estimate holds for $D^*$. In finite dimension invertibility follows immediately. Since $\det C=1$ on each spin-color-position pair,

$$
\operatorname{Pf}(CD)^2=\det D>0.
$$

Fix the real Pfaffian orientation by its positive leading coefficient as $m\to+\infty$. Accretivity prevents a zero for every positive $m$ and every link configuration. Continuation in $m$ consequently gives the positive closed weight

$$
\mathcal W(U)=\operatorname{Pf}(CD(U))>0,
\qquad \log\mathcal W(U)=\tfrac12\log\det D(U).
\tag{3}
$$

This proves positivity for this regulator, rather than importing positivity from a different discretization. The group link variables can be integrated with positive heat-kernel plaquette weights; no representation cutoff is required or used. Center multiplication of a fundamental link leaves its adjoint shift, and therefore (3), unchanged.

## Exterior elimination remains accretive

Split the lattice sites into an interior set $I$ and an exterior set $E$, retaining all spin and color components at each site. Write

$$
D=\begin{pmatrix}A&B\\C_E&F\end{pmatrix},
\qquad
S=A-BF^{-1}C_E.
\tag{4}
$$

Compression preserves (2), so $F$ is invertible. For an interior vector $x$, choose $y=-F^{-1}C_Ex$. Then

$$
D\binom{x}{y}=\binom{Sx}{0},
$$

and hence

$$
\boxed{\displaystyle
\operatorname{Re}\langle x,Sx\rangle
\geq m\bigl(\|x\|^2+\|F^{-1}C_Ex\|^2\bigr)
\geq m\|x\|^2.}
\tag{5}
$$

In particular, $\|S^{-1}\|\leq1/m$. This bound is uniform in the exterior volume and all exterior links. It rules out an exterior-induced Schur-complement pole at fixed positive mass. It does not bound the number of boundary singular values which may contribute to a determinant.

If the crossing links are retained in the exterior data $\eta$ and only internal links are resampled, $B,C_E,F$ are independent of that resampling. The exact interior weight, up to an exterior-only positive factor, is then $\det(S_\eta(U))^{1/2}$. The self-energy $BF^{-1}C_E$ acts only through the interior boundary site space. Equation (5) retains it fully; it has not been dropped or replaced by an isolated-block determinant.

## Uniform finite-mesh oscillation

Let $D_0,D_1$ be two matrices of the form (1) with the same exterior links and let $V=D_1-D_0$. For any finite matrix $T$,

$$
|\det(1+T)|\leq\prod_j(1+s_j(T)),
$$

where $s_j$ are its singular values. Applying this to $D_0^{-1}V$, using (2), and then applying the same argument to the reciprocal determinant ratio gives

$$
\boxed{\displaystyle
\left|\log\frac{\mathcal W(U_1)}{\mathcal W(U_0)}\right|
\leq\frac12\sum_{j=1}^{\operatorname{rank}V}
\log\left(1+\frac{s_j(V)}m\right)
\leq\frac{\operatorname{rank}V}{2}
\log\left(1+\frac{\|V\|}m\right).}
\tag{6}
$$

For the reciprocal bound, the perturbation is $-V$ and the inverse is $D_1^{-1}$, which obeys the same estimate. No interpolation through a noninvertible matrix, determinant expansion, or exterior-field smoothness is needed.

Let $I_*$ contain all endpoints of the resampled links. Then $V=P_{I_*}VP_{I_*}$, so

$$
\operatorname{rank}V\leq2d|I_*|.
$$

Using $P_{\mu,\pm}=(1\pm\gamma_\mu)/2$, the hopping in direction $\mu$ is

$$
\frac1{h_\mu}\left(1-P_{\mu,-}S_\mu-P_{\mu,+}S_\mu^T\right).
$$

The two spin blocks are orthogonal, and $\|S_{\mu,1}-S_{\mu,0}\|\leq2$. Thus

$$
\|V\|\leq2\sum_{\mu=0}^1h_\mu^{-1}.
$$

For every exterior $\eta$ this gives the explicit oscillation bound

$$
\operatorname{osc}_{U\in D}\log\mathcal W_\eta(U)
\leq B_{D,h}:=
d|I_*|\log\left(1+\frac2m\sum_\mu h_\mu^{-1}\right).
\tag{7}
$$

The block can be integrated against its actual pure-gauge bridge distribution $\nu$, including its center-lift mixture. Its normalization and boundary holonomy do not enter (7). Consequently the exact Jensen gap obeys

$$
\boxed{\displaystyle
J(\nu,\mathcal W_\eta)
=\log\nu(\mathcal W_\eta)-\nu(\log\mathcal W_\eta)
\leq\min\{B_{D,h},B_{D,h}^2/8\}.}
\tag{8}
$$

The first bound follows from the oscillation directly. The second is Hoeffding's elementary bounded-variable estimate applied to $f=\log\mathcal W_\eta$. Both are independent of exterior volume, exterior configuration, and the bridge endpoint. Averaging (8) over the actual interacting exterior distribution preserves the same bound.

Therefore an unbounded conditional-$J$ example obtained by increasing only the exterior volume at fixed mesh is impossible for this regulator and this fixed resampled block. A possible obstruction must instead involve refinement, a changing physical block, or failure of a different regulator to satisfy (2).

## Isolating the boundary contribution

One can separate the isolated-block entropy from the remaining exterior effect without changing the determinant algebra. Let

$$
D_{\mathrm{cut}}=A\oplus F,
\qquad
V_\partial=D-D_{\mathrm{cut}}.
$$

The cut matrices are Dirichlet compressions: their diagonal Wilson terms are retained, while crossing hoppings are omitted. They remain accretive with lower bound $m$ and have positive inherited Majorana Pfaffians. Applying (6) to the full and cut matrices gives

$$
|b_\eta(U)|\leq B_{\partial,h},
\qquad
b_\eta(U):=\log\frac{\mathcal W_\eta(U)}
{\mathcal W_I(U)\mathcal W_E(\eta)},
$$

$$
B_{\partial,h}:=
\frac{\operatorname{rank}V_\partial}{2}
\log\left(1+\frac{\|V_\partial\|}m\right).
\tag{9}
$$

Only sites incident on the cut contribute to the rank; it does not grow with exterior volume. For every probability measure $\nu$ on the interior configurations,

$$
\boxed{\quad
J(\nu,\mathcal W_\eta)
\leq J(\nu,\mathcal W_I)+2B_{\partial,h}.
\quad}
\tag{10}
$$

Indeed, writing $f=\log\mathcal W_I$ and discarding the exterior scalar,

$$
\log\nu(e^{f+b_\eta})-\nu(f+b_\eta)
\leq\log\nu(e^f)-\nu(f)+\sup b_\eta-\inf b_\eta.
$$

Equation (10) is an actual exterior-independent boundary reduction. It is not a continuum estimate: at comparable spacings $h$, its crude boundary cost is $O(|\partial D|h^{-1}\log(1/(mh)))$. The full-block bound (7) is worse, of order $|D|h^{-2}\log(1/(mh))$. These estimates do not show that the entropy diverges; they show why finite rank alone cannot prove it stays bounded.

## Why massive locality is still insufficient under refinement

The all-history resolvent estimate in [determinant-seam.md](determinant-seam.md) controls how a remote exterior change affects a local inverse. Formula (5) shows that exterior elimination itself does not lose the mass gap. Neither fact controls the growing count of temporal and boundary modes entering (9).

The restricted trace theorem in [boundary-trace.md](boundary-trace.md) does control this count for a static Cartan buffer: its boundary transmission trace norm is bounded by a finite function of physical width, mass, temporal circumference, and rank, independently of field amplitude. A corresponding non-Abelian, time-dependent estimate with the inherited boundary normalization would improve (9). Alternatively, an estimate after actual exterior averaging could improve (10) without a uniform bound for each exterior.

The precise remaining target is therefore not the avoidance of an exterior Schur pole. It is a scalar-independent boundary log-determinant oscillation or an averaged fractional-Pfaffian variance bound that survives refinement. For example, the identity

$$
J(\nu,\mathcal W_\eta)
=\int_0^1(1-s)\operatorname{Var}_{\nu_s}
(\log\mathcal W_\eta)\,ds,
\qquad
d\nu_s=\frac{\mathcal W_\eta^s\,d\nu}{\nu(\mathcal W_\eta^s)},
$$

requires control of fluctuations, not the unsubtracted size of $\log\mathcal W_\eta$. A common ultraviolet boundary or bulk scalar cancels from $J$ but does not cancel from the separate absolute estimates used in (7) and (9).

No same-model family proving that this continuum conditional entropy is unbounded has been derived here. Conversely, the finite-mesh theorems above do not prove a continuum-uniform conditional or annealed bound. They narrow the obstruction to the ultraviolet boundary trace problem while eliminating exterior volume by itself as the source of divergence at a fixed regulator.
