# Physical massless insertion in a smooth gapped reference

Date: 2026-10-29. Status: a fixed-$g$ extension of the physical-local occupied insertion and local-moment estimates to the physical massless Hamiltonian. A smooth momentum-dependent reference is used as a Fock coordinate, without adding a physical mass. The gauged electric and geometric surgery steps remain separate inputs. No small-positive-mass continuity is inferred from this construction.

## Reference and result

Fix $g>0$ and define

$$
b_g(p)=\frac{g^3}{p^2+g^2},
\qquad
h_g(p)=p\alpha+b_g(p)\beta,
\qquad
\epsilon_g(p)=\sqrt{p^2+b_g(p)^2},
\qquad
P_g=\tfrac12(1+h_g/\epsilon_g).
\tag{1}
$$

Let $F_g=d\Gamma(\epsilon_g)$ be its nonnegative excitation operator. The physical free Hamiltonian is still $h_0=p\alpha$. Let $I$ have width $\ell$, and use an even physical Dirichlet shift and even source code with $J_R^2\leq C_N[1+C_2(R)]$.

For sufficiently large circles, with constants uniform in their circumferences, the implementing physical-local insertion obeys

$$
\boxed{\quad
\langle\mathcal V_R^\dagger H_0\mathcal V_R-H_0\rangle
\leq C_{N,g\ell}\left[
\langle\mathfrak F_{I^+,g}\rangle
+\frac{1+C_2(R)}\ell+g^2\ell
\right].\quad}
\tag{2}
$$

The positive regional-neighborhood form $\mathfrak F_{I^+,g}$ is the one from physical-occupied.md and local-encoding-energy.md, now in the scalar $P_g$ coordinate. The source can be correlated with the fermions. After genuine source-block dephasing, (2) sums using only unconditional expectations, with no conditional translation assumption and no product of a Casimir moment and an energy moment.

At fixed $g$, the local number and current moment estimates likewise hold with this reference energy. Their constants depend on $g\ell$ but not on long circle lengths. Taking $\ell$ proportional to $g^{-1}$ leaves a fixed dimensionless regime.

## Gap and ultraviolet behavior

Set $x=p/g$ and $y=x^2$. Then

$$
\epsilon_g(p)^2/g^2=y+(y+1)^{-2}.
$$

Its minimum occurs at $y+1=2^{1/3}$. Hence

$$
\epsilon_g\geq c_*g,
\qquad
c_*^2=3\,2^{-2/3}-1>0,
\qquad
|p|\leq\epsilon_g(p)\leq|p|+g.
\tag{3}
$$

In particular $c_*g\mathcal N\leq F_g$, and the regional Pauli proof in local-pauli.md applies unchanged to the scalar quasiparticle coordinate. For a translation-invariant state with $e_g=\langle F_g\rangle/L$,

$$
\langle\mathcal N_I^2\rangle
\leq2\pi d\ell^2e_g+\frac{d\ell}{c_*g}e_g,
\qquad d=N^2-1.
\tag{4}
$$

The location-averaged version holds for arbitrary states.

The rotation from the massless polarization obeys $U_g(p)-1=O(g^3/|p|^3)$ at large momentum. Its local squared smoothing norm is therefore $O(g)$, and on a circle

$$
\sum_p\|U_g(p)-1\|_{\mathrm{HS}}^2\leq C_N(1+gL).
\tag{5}
$$

Unlike a constant-mass reference, its physical massless vacuum excitation energy has a convergent ultraviolet integral: $|p|\|P_g(p)-P_0(p)\|_{\mathrm{HS}}^2=O(g^6/|p|^5)$. Thus the reference vacuum is in the physical massless free-energy form domain, with energy at most $C_Ng^2L$ for $gL\geq1$.

## Local kernel

The dimensionless polynomial

$$
F(z)=z^2(z^2+1)^2+1
$$

has no real zero. Its finitely many complex zeros have positive distance from the real axis. Choosing a fixed strip narrower than that distance and the poles at $z=\pm i$ gives analytic branches of $\epsilon_g$ and $P_g$ on a strip of width $c g$. The positive branch is fixed on the real axis.

The derivatives of the nonconstant projection multipliers are integrable uniformly on narrower strips. Contour translation therefore gives exponential decay of their Fourier kernels at distances larger than $g^{-1}$. Near zero, the scalar positive-energy coordinate

$$
T_g f=\sqrt2P_g(vf),
\qquad v^\dagger\alpha v=v^\dagger\beta v=0,
$$

has the same principal $1/(x-y)$ kernel as the massive coordinate, plus integrable terms. The multiplier is exactly unitary from scalar $L^2$ onto the positive-energy subspace because $v^\dagger P_g(p)v=1/2$.

It follows that the cutoff commutator used in physical-occupied.md has the same bounds:

$$
\|[\chi,T_g]M_w^{-1/2}\|\leq C_{g\ell},
\qquad
\|D[\chi,T_g]M_w^{-1/2}\|\leq C_{g\ell}/\ell.
\tag{6}
$$

The proof is the same local cancellation, not a limit $m\to0$: $(\chi(x)-\chi(y))/(x-y)$ is regular at the diagonal, its differentiated leading singularity cancels, and the reference's exponential tail controls the polynomial spatial weight. Periodization preserves the estimates uniformly for large $L$.

## Physical-shift polarization estimate

The real isometry $S_J$ itself is unchanged. In particular

$$
[D,S_J]=\mathbf1_I[D,S_J]\mathbf1_I,
\qquad \|[D,S_J]\|\leq C J/\ell.
\tag{7}
$$

For opposite signs of $p,q$, the projection overlap is at most one, and the massless off-diagonal estimate from physical-shift.md applies using $\epsilon_g\leq|p|+g$.

For $pq\geq0$, the two unit Bloch vectors have nonnegative dot product. Their determinant is

$$
pb_g(q)-qb_g(p)
=\frac{g^3(p-q)(p^2+pq+q^2+g^2)}{(p^2+g^2)(q^2+g^2)}.
\tag{8}
$$

The coefficient of $p-q$ is bounded by $C g$: after scaling by $g$, each quadratic numerator term is bounded by a constant times $(1+x^2)(1+y^2)$. Consequently

$$
\operatorname{tr}(P_g(p)[1-P_g(q)])
\leq\frac{C g^2(p-q)^2}{\epsilon_g(p)^2\epsilon_g(q)^2},
\qquad pq\geq0.
\tag{9}
$$

Combine (7) with the localized trace

$$
\operatorname{Tr}(\epsilon_g^{-1}\mathbf1_I\epsilon_g^{-1})
=\frac\ell L\sum_p\epsilon_g(p)^{-2}
\leq C\ell/g,
\qquad gL\geq1.
$$

The proof of the massive weighted off-diagonal estimate then gives

$$
\boxed{\quad
\|\epsilon_g^{1/2}P_gS_J(1-P_g)\|_{\mathrm{HS}}^2
+\|\epsilon_g^{1/2}(1-P_g)S_JP_g\|_{\mathrm{HS}}^2
\leq C_N(J^2/\ell+gJ).\quad}
\tag{10}
$$

The ordinary polarization commutator has squared Hilbert–Schmidt norm at most $C_N(J+1+g\ell)$ by the localized version of (5). Thus the physical-local implementing isometries exist, and their defect vacuum/code preparation costs $O_N(J^2/\ell+gJ)$ in the reference free energy. The finite Dirichlet defect orbitals use $\epsilon_g\leq|p|+g$ in estimating their energy.

The scalar one-particle defect also satisfies

$$
S_J^\dagger\epsilon_gS_J-\epsilon_g
\leq C(J/\ell+g)M_w.
\tag{11}
$$

For example, its interior block differs from the $|D|$ block by a bounded operator of norm at most $2g$. The off-diagonal $\epsilon_g$ kernel has the same absolute $C/|x-y|^2$ bound needed in local-encoding-energy.md, with an exponentially decaying tail. The endpoint weighted-Schur proof therefore gives (11).

## Exact localized trace-class correction

The reference one-particle perturbation is

$$
B_g=b_g(D)=g^3(D^2+g^2)^{-1}.
$$

Its circle kernel is explicit:

$$
B_g(x,y)=\frac{g^2}{2}\sum_{n\in\mathbb Z}e^{-g|x-y+nL|}.
\tag{12}
$$

Let $P_I$ be multiplication by the interval indicator. For $L\geq g^{-1}$,

$$
\operatorname{Tr}(P_I B_gP_I)
=\ell\frac{g^2}{2}\coth(gL/2)
\leq Cg^2\ell.
\tag{13}
$$

The off-diagonal block has rank at most two. Indeed, choose $I=(0,\ell)$ and $x\in(\ell,L)$, $y\in(0,\ell)$. Then

$$
B_g(x,y)=\frac{g^2}{2(1-e^{-gL})}
\left[e^{-gx}e^{gy}+e^{-g(L-x)}e^{-gy}\right].
\tag{14}
$$

Each rank-one trace norm is the product of the two $L^2$ norms. Those products are at most $1/(2g)$ before multiplication by the prefactor. Therefore

$$
\boxed{\quad
\|B_gP_I\|_1\leq C(g+g^2\ell).
\quad}
\tag{15}
$$

Put $D_J=S_J-1$, so $D_J=P_ID_JP_I$ and $\|D_J\|\leq2$. The exact identity

$$
S_J^\dagger B_gS_J-B_g
=D_J^\dagger B_g+B_gD_J+D_J^\dagger B_gD_J
$$

and (15) imply

$$
\boxed{\quad
\|S_J^\dagger B_gS_J-B_g\|_1
\leq C(g+g^2\ell),\quad}
\tag{16}
$$

independently of $J$. Spin and color only change a fixed dimension factor.

A trace-class self-dual one-particle matrix defines a bounded normally ordered quadratic CAR operator, with norm bounded by a constant times its trace norm. Thus (16) controls the occupied correction on every input state. The finite defect code contributes at most another $C_Ng^2\ell$: its one-particle space lies in $I$, and its $B_g$ energy is bounded by the positive trace (13), regardless of how many defect orbitals are used.

This explicit rank-two calculation is stronger than a global $O(g^2L)$ norm bound. It is the reason the reference perturbation can be used in a fixed-buffer estimate.

## Occupied insertion for the physical Hamiltonian

On a fixed short workspace, the free-energy proof in physical-occupied.md now uses (10), (11), and the gap (3). The pair coefficient is split at energy of order $J/\ell+g$; the low-rank trace-norm estimate and high-index energy-weighted CAR estimate give

$$
\langle\mathcal V_R^\dagger F_{g,\mathrm w}\mathcal V_R-F_{g,\mathrm w}\rangle
\leq C_N\langle F_{g,\mathrm w}\rangle
+C_{N,g\ell}\left[(1+J_R^2)/\ell+g^2\ell\right].
\tag{17}
$$

No conditional translation invariance is used. The even defect code again kills quadratic defect/range cross terms under compression.

The physical signed one-particle defect remains exactly local:

$$
S_J^\dagger h_0S_J-h_0
=\alpha S_J^\dagger[D,S_J],
\tag{18}
$$

while the reference defect differs from it by $\beta(S_J^\dagger B_gS_J-B_g)$. Equation (16) and the defect trace bound therefore convert (17) into the same bound for physical $H_0$, with the additional state-independent cost $C_N(g+g^2\ell)$. Since $g\leq\tfrac12(g^2\ell+\ell^{-1})$, this cost is absorbed by the displayed terms.

Localize the long-circle joint source/fermion state into the fixed workspace using a smooth physical CAR rotation that is the identity on all target fields inside $I$. This target-only channel preserves arbitrary source correlations with the local operator (18). Its energy satisfies

$$
\langle F_{g,\mathrm w}\rangle
\leq C_{N,g\ell}\left[
\langle\mathfrak F_{I^+,g}\rangle+\ell^{-1}+g^2\ell\right],
\tag{19}
$$

by (6), the regional Pauli estimate, and the same positive-covariance localization argument as in physical-occupied.md. In particular the required expectation is unconditional. Circle-dependent normal ordering changes the expectation of (18) by only $C_{N,g\ell}J/\ell$: the two $P_g$ kernels differ smoothly on the buffer, away from their respective cuts.

Applying (17)–(19), then (1), proves (2). All errors are linear in the source Casimir after averaging; no $C_2(R)^2$ or source-conditioned energy bound appears.

## Local moment and scalar convention

The current estimates also have a direct fixed-$g$ version. The reference projector has $\int dp\,\|P_g'(p)\|_{\mathrm{HS}}^2=C/g$ by scaling and the smooth dimensionless symbol. Hence the vector-charge vacuum contraction satisfies

$$
v_{g,L}(q)\leq C_NL\min(q^2/g,|q|).
\tag{20}
$$

The low-momentum bound is the integral-of-the-projector-derivative argument; the high-momentum bound uses (5). The weighted-CAR proof of extensive-stability.md and the local-kernel proof of local-current.md therefore apply with the reference gap $c_*g$, energy $F_g$, and smoothing size $1+gL$. For a fixed buffer kernel, the vacuum-subtracted response is bounded by $C_{N,g,\ell}(1+e_g+\sqrt{e_g})$. A smooth endpoint-vanishing current smearing has finite raw variance after adding its finite vacuum contraction. These are reference-coordinate estimates for the physical massless vector current.

Finally, on a fixed circle the physical **free** massless Hamiltonian $H^F_0$ and the reference excitation operator differ by a bounded quadratic operator plus a finite scalar. The global trace of $B_g$ is $O(g^2L)$ for $gL\geq1$, and the reference vacuum's physical free massless energy is $O(g^2L)$ by the ultraviolet decay following (5). Consequently the change of free reference alters energy bounds by an extensive constant only. In a joining argument one uses the associated common infinite-line scalar density; finite-circle image corrections are bounded at fixed $g$.

## Mean electric field and genuine source

The preceding estimates also supply the analytic hypotheses of averaged-electric.md at physical mass zero. In the smooth $P_g$ frame, split the Coulomb form at a fixed physical scale $\Lambda=C_Ng$. The weighted-CAR tail uses $c_*g\mathcal N\leq F_g$ and (5), while the positive low-mode scalar uses (20). The bounded extensive correction between physical $H_0$ and the reference free operator then gives

$$
H^{\mathrm{loc}}(0,g)\geq K^\nabla+\tfrac12F_g
+H^{\mathrm{positive}}_{C,<\Lambda}-C_Ng^2L,
\qquad L\geq g^{-1},
$$

with an enlarged fixed $C_N$. Regular-interior vacuum trial sections give the corresponding extensive upper bound in every revised sector. Thus translation-averaged source ground states have uniformly bounded $F_g$ density and positive low-electric density at fixed $g$.

For the averaged electric field, low covariant modes are controlled by that positive density. The high multiplier $|b_\ell(q)|^2/q^2$ decays as $q^{-4}$ and is controlled by the local-current estimate and the finite vacuum contraction (20). Therefore the raw mean-electric bound (18) of averaged-electric.md holds with constants $C_{N,g\ell}$ at physical mass zero.

The unequal-circle mixed-vector-current proof likewise uses only a gapped reference and its local polarization Hilbert–Schmidt bound. Substituting (3) and (5) in that proof gives

$$
\sum_A\langle C^A[f]^2\rangle
\leq C_N\left[K_f+g\|f\|_2^2
+\frac{\|f\|_2^2}{g}(e_{g,1}+e_{g,2})\right],
$$

with the same endpoint regularity and chirality-preserving condition. Consequently any genuine source generator already expressed by the exact Gauss/anchor identities as a finite sum of fixed-collar electric averages and mixed vector currents has a uniform source-Casimir expectation. Bounded holonomy matrices kept to the left preserve the raw norm bounds. This applies to the established source identities; it does not assign a representation to an arbitrary smoothed current.

No physical fermion mass has been added. The reference gap controls local coordinates and estimates. In particular, these statements do not justify substituting $m=0$ into the earlier constant-mass Fock representation, nor do they prove the small-positive-mass condensate response.
