# Actual Pfaffian entropy and its remaining fluctuation estimate

Date: 2026-10-29. Status: exact finite-regulator entropy and exterior bounds, a refinement-uniform estimate for the actual canonical Pfaffian Hessian, and a specific centered heat-trace covariance target. The full nonlinear physical-block Jensen gap has not been bounded uniformly under refinement. A tangent-gradient Poincaré argument misses an exact discrete center contribution, while exterior volume alone causes no divergence at a fixed positive-mass Wilson regulator. No strict tension theorem is obtained.

## The quantity to control

Retain the full fermion factor from [center-block.md](center-block.md), including its exterior Schur complement. At a finite regulator and fixed exterior/quotient-boundary data $\eta$, write

$$
\nu_\eta=\sum_{z\in Z_N}q_z(\eta)\nu_{z,\eta},
\qquad f_\eta=\log W_\eta,
\qquad
J_\eta=\log\nu_\eta(e^{f_\eta})-\nu_\eta(f_\eta).
\tag{1}
$$

The center lifts are summed here. With a completely fixed fundamental boundary, the same expressions describe a twist-insertion mixture whose identification with a physical resampling variable remains separate. Every additive scalar in $f_\eta$, including one depending on the retained exterior, cancels from $J_\eta$.

For the actual interacting exterior distribution $\pi_1$, the annealed target is

$$
\mathbb E_{\pi_1}J_\eta\leq C_D(N,m,g),
\tag{2}
$$

uniformly in refinement and exterior volume at fixed physical block $D$ and $m>0$. A bound on a different exterior distribution does not prove (2).

For each fixed $\eta$, let

$$
d\nu_{s,\eta}=\frac{e^{sf_\eta}d\nu_\eta}
{\nu_\eta(e^{sf_\eta})},\qquad0\leq s\leq1.
$$

Then the exact finite-regulator interpolation is

$$
J_\eta=\int_0^1(1-s)
\operatorname{Var}_{\nu_{s,\eta}}(f_\eta)\,ds.
\tag{3}
$$

In (2)–(3), $\pi_1$ is held fixed while the conditional interior weight is changed to the fractional power $s$. The global fractional-Pfaffian measure generally has a different exterior marginal. Its variance cannot be substituted for the conditional expression without an additional comparison.

## Exact discrete obstruction to a bridge-gradient estimate

Let

$$
Z_z=\nu_{z,\eta}(W_\eta),\qquad
p_z=\frac{q_zZ_z}{\sum_wq_wZ_w},\qquad
J_z=\log Z_z-\nu_{z,\eta}(\log W_\eta).
$$

The relative-entropy chain rule, or direct substitution, gives

$$
\boxed{\quad
J_\eta=D(q\Vert p)+\sum_zq_zJ_z.
\quad}
\tag{4}
$$

The fixed-product bridge fibers for the distinct center lifts are disconnected. A function which equals $c_z$ on fiber $z$ has zero tangent-gradient energy but generally nonzero variance. Consequently no Poincaré inequality using only tangent gradients on those fibers can control the full variance in (3). A within-fiber logarithmic Sobolev estimate can address the second term of (4); it does not bound $D(q\Vert p)$.

This is a property of the actual block conditioning, not an arbitrary replacement of the Pfaffian by a hostile weight. The [center-transfer calculation](center-transfer.md) already shows with an exact positive adjoint Gaussian trace that bridge averages in different center lifts need not agree. The discrete term cannot be set to zero by adjoint center blindness.

A direct route through local functional inequalities must therefore add a genuine center-changing transition or a comparison of the bridge normalizers $Z_z$. Such a transition has an acceptance or conductance involving precisely the Pfaffian response that remains to be estimated. The detailed Ward identities and this decomposition are recorded in [pfaffian-curvature.md](pfaffian-curvature.md).

## Actual exterior control at fixed mesh

There is an explicit positive fully Euclidean Wilson–Majorana regulator on which the exterior question can be settled before refinement. With real orthogonal adjoint shifts $S_\mu$, spacings $h_\mu$, and real symmetric anticommuting spin matrices, define

$$
D_h=m+\sum_{\mu=0}^1
\left[
\frac{2-S_\mu-S_\mu^T}{2h_\mu}
+\gamma_\mu\frac{S_\mu-S_\mu^T}{2h_\mu}
\right].
\tag{5}
$$

The Majorana matrix $CD_h$ is real antisymmetric. Moreover $\operatorname{Re}D_h\geq m$ and $\operatorname{Re}D_h^*\geq m$. Its Pfaffian has a positive orientation fixed from large positive mass and cannot cross zero. Thus this is an actual positive fermion functional, with no representation truncation. Its matching to the canonical continuous-time comparison must still be supplied; it is not identified with an arbitrary temporal discretization.

Writing the interior/exterior matrix as $D_h=\left(\begin{smallmatrix}A&B\\C_E&F\end{smallmatrix}\right)$, its exact Schur complement satisfies

$$
S=A-BF^{-1}C_E,
\qquad
\boxed{\quad
\operatorname{Re}\langle x,Sx\rangle
\geq m\bigl(\|x\|^2+\|F^{-1}C_Ex\|^2\bigr).
\quad}
\tag{6}
$$

This follows by applying accretivity to $(x,-F^{-1}C_Ex)$. Hence the exterior cannot create a Schur pole at fixed positive $m$.

For two interior configurations with the same retained exterior, let $V=D_{h,1}-D_{h,0}$. Singular-value determinant inequalities applied in both directions give

$$
\left|\log\frac{W_{h,1}}{W_{h,0}}\right|
\leq\frac12\sum_j\log\left(1+\frac{s_j(V)}m\right).
\tag{7}
$$

The rank and norm of $V$ depend only on the resampled block. If $I_*$ contains the endpoints of all changed links and $d=N^2-1$, one may take

$$
B_{D,h}=d|I_*|\log\left(1+\frac2m\sum_\mu h_\mu^{-1}\right).
$$

For every exterior and every pure-gauge block bridge,

$$
\boxed{\quad
J_\eta\leq\min\{B_{D,h},B_{D,h}^2/8\}.
\quad}
\tag{8}
$$

The first estimate uses the oscillation of $\log W$; the second is the bounded-variable exponential estimate. Both survive averaging over the actual exterior law. Thus increasing exterior volume alone cannot make this block entropy diverge at fixed mesh.

The [boundary calculation](pfaffian-boundary.md) also gives

$$
J(\nu,W_{\rm full})
\leq J(\nu,W_{\rm isolated})+2B_{\partial,h},
\qquad
B_{\partial,h}=O\!\left(
\frac{|\partial D|}{h}\log\frac1{mh}\right)
\tag{9}
$$

for comparable spacings and a fixed physical cut. The complete block estimate is of order $|D|h^{-2}\log(1/(mh))$. These are upper-bound losses, not proofs that the actual entropy diverges. Their exact distinction identifies the next boundary issue: control of the increasing number of modes after the scalar part is canceled, rather than avoidance of a massless exterior inverse.

## Refinement-uniform control of the true quadratic response

The spectral branch obtains more than an arbitrary Gaussian example. For the exact canonical coarse Wilson fermion, with spatial mesh $h=2a$ and continuous Euclidean time, its free two-band symbol is

$$
d_a(p)=\left(
\frac{1-ma}{h}\sin(hp),\quad
m+\frac{1-ma}{h}[1-\cos(hp)]
\right).
$$

The temporal density bubble has a positive interband spectral representation. The exact identity
$|d_a(p+q)-d_a(p)|^2=(1-ma)^2\widehat q^{\,2}$, with $\widehat q=2\sin(hq/2)/h$, cancels the transverse curvature denominator before estimating the internal momentum integral. The resulting actual Pfaffian Hessian obeys, uniformly for $ma\leq1/2$,

$$
\boxed{\quad
0\leq\mathcal P_a(Q)
\leq C_N\frac{\log(2+|Q|/m)}{m^2+|Q|^2},
\qquad
\int\mathcal P_a(Q)^2\,d^2Q\leq C_Nm^{-2}.
\quad}
\tag{10}
$$

The integral includes the spatial Brillouin zone and all temporal frequencies, with fixed Fourier normalization absorbed into $C_N$. The full finite-cutoff derivation is in [pfaffian-spectrum.md](pfaffian-spectrum.md). Its continuum limit is

$$
\mathcal P(Q)=\frac{N}{2\pi}
\int_0^1\frac{x(1-x)\,dx}{m^2+|Q|^2x(1-x)}.
\tag{11}
$$

The factor is the adjoint color index times the Majorana half. For example $\mathcal P(0)=N/(12\pi m^2)$.

For the linearized gauge curvature with covariance $g^2$, put $A_{a,D}=g^2 1_D\mathcal P_a1_D$. Equation (10) gives the actual second-variation estimate

$$
\operatorname{Tr}A_{a,D}^2\leq
C_N\frac{g^4|D|}{m^2}.
$$

Its quadratic Gaussian weight therefore has

$$
\boxed{\quad
J^{(2)}_{a,D}
=\tfrac12\operatorname{Tr}[A_{a,D}-\log(1+A_{a,D})]
\leq C_N\frac{g^4|D|}{m^2},
\quad}
\tag{12}
$$

uniformly before the spatial cutoff is removed. Suitable positive/negative moment products have the same property. The term linear in $A_{a,D}$ contains the common scalar ultraviolet divergence; the centered entropy starts with a Hilbert–Schmidt quantity.

Equation (12) is a theorem for the quadratic part of the actual fermion functional around a flat background. It is not a small-field approximation with an already controlled remainder, and it does not include a general exterior in the propagator. No conclusion about the full $J_\eta$ is drawn from replacing its weight by this quadratic one.

## An exact full-regulator spectral target

The nonlinear missing estimate can be stated directly on the positive regulator (5), avoiding a formal expansion in the gauge field. Define

$$
\mathcal L_h(U,\eta)=D_h(U,\eta)^*D_h(U,\eta)-m^2I\geq0.
$$

It depends on $m$ through the Wilson term; no mass-independent Pauli-operator identity is assumed. Choose one fixed interior reference $U_*$ with the same exterior and set

$$
X_{h,\eta}(t;U)=
\operatorname{Tr}e^{-t\mathcal L_h(U,\eta)}
-\operatorname{Tr}e^{-t\mathcal L_h(U_*,\eta)}.
$$

Finite-dimensional Frullani calculus gives the exact equality

$$
f_\eta(U)-f_\eta(U_*)
=-\frac14\int_0^\infty
\frac{e^{-m^2t}}t\,X_{h,\eta}(t;U)\,dt.
\tag{13}
$$

The factor $1/4$ follows from $W=\operatorname{Pf}(CD)>0$ and $W^4=\det(D^*D)$. The reference uses the full exterior-coupled matrix, so subtracting it neither cuts the fermion system nor discards its boundary self-energy.

Consequently, at every finite cutoff,

$$
\operatorname{Var}_{\nu_{s,\eta}}(f_\eta)
=\frac1{16}\int_0^\infty\!\int_0^\infty
\frac{e^{-m^2(t+u)}}{tu}
\operatorname{Cov}_{\nu_{s,\eta}}
\bigl(X_{h,\eta}(t),X_{h,\eta}(u)\bigr)
\,dt\,du.
\tag{14}
$$

All deterministic bulk, boundary, and reference scalars disappear from this covariance. Equation (14) is an exact functional estimate target for the actual regulator, including arbitrary exterior fields.

For example, one sufficient cutoff-independent estimate, stated after the **actual** exterior average, is

$$
\mathbb E_{\pi_1}
\left|\operatorname{Cov}_{\nu_{s,\eta}}
\bigl(X_{h,\eta}(t),X_{h,\eta}(u)\bigr)\right|
\leq A_D\frac{tu}{t+u}
+B_D\frac{tu}{(t+u)^{3/2}}
\tag{15}
$$

for $0\leq s\leq1$, with $A_D,B_D$ independent of refinement and exterior volume. Equations (3) and (14), followed by the change of variables $v=t+u$, would give

$$
\boxed{\quad
\mathbb E_{\pi_1}J_\eta
\leq\frac1{32}
\left(\frac{A_D}{m^2}+\frac{\sqrt\pi B_D}{m}\right).
\quad}
\tag{16}
$$

Both terms in (15) are integrable at the ultraviolet corner after division by $tu$. The first matches the area and mass scaling in the true quadratic result (12). The second is an optional integrable boundary allowance, not a claimed asymptotic of the actual determinant. Large-$t,u$ polynomial allowances can be included with the corresponding mass-dependent integral. No bound of the form (15) has been proved for the nonlinear fractional-Pfaffian measure.

## What the available input does and does not settle

Massive accretivity and local resolvent decay control inverse norms and remote propagation. They do not estimate the centered trace covariance (14). A bare local curvature norm is also unsuitable for the rough two-dimensional Yang–Mills measure: its lattice moments grow as the mesh is removed. The actual quadratic calculation shows which cancellation a successful averaged estimate must retain.

Arbitrarily many Dirac zero modes do not by themselves give a contrary result. In the exact constant-Cartan SU(2) family, the Majorana log determinant grows in magnitude as $|n|\log|n|$, while its Yang–Mills action grows as $n^2$. Positive and inverse moments are therefore summable in that restricted Gaussian flux ensemble at fixed $m>0$, as shown in [pfaffian-spectrum.md](pfaffian-spectrum.md). This is a same-operator diagnostic, not an integration over the full non-Abelian block measure.

The primary constructive QED$_2$ results also require care in this application. [Weingarten–Challifour](https://doi.org/10.1016/0003-4916(79)90265-3) use Wilson fermions with a quadratic Abelian gauge measure, and [Weingarten's continuation](https://doi.org/10.1016/0003-4916(80)90378-4) establishes positive $L^p$ integrability of the limiting Matthews–Salam functionals. [Ito's boundary and volume result](https://doi.org/10.1007/BF01208715) states positive-moment and partition-function bounds, including a determinant inequality applicable to QCD-type couplings. These stated results do not by themselves supply the reverse entropy, inverse moments, center-conditioned bridges, or full exterior Schur estimate in (2). Positive moments alone do not control $\nu(-\log W)$: on $(0,1)$, $W(x)=e^{-1/x}$ has every positive moment but an infinite negative logarithmic mean. This observation does not claim that the actual positive-mass Pfaffian has that behavior.

The full nonlinear bound remains open. The useful progress is now precise: exterior poles and exterior-volume growth at fixed mesh are eliminated; the true quadratic ultraviolet fluctuation is controlled; the discrete center contribution missed by tangent-gradient inequalities is isolated; and (15) is a quantitative actual-regulator covariance statement sufficient to finish the annealed Jensen-gap estimate. Even that estimate would still need the separate composable center-transfer construction from [center-block.md](center-block.md) before implying an area law.
