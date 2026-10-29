# Positive mass insertion and the missing nonzero-mode factor

Date: 2026-10-29. This note isolates an actual positive functional for the SU(2) first mass insertion, including its zero-mode normalization. It identifies the quantitative growth estimate missing from the constant-mode bosonization argument. No lower bound uniform in circumference is proved, and the nonzero coefficient in the revised proposition remains unresolved. The fixed-background identities below are exact; applying the gauge integral requires a continuum functional-integral construction compatible with the specified regulator.

## Fixed-background factorization

Take a Euclidean torus with spatial period $L$, temporal period $\beta$, spatially periodic fermions and temporally antiperiodic fermions. Its area is $\mathcal A=\beta L$. Let $b\in\mathbb Z_2$ denote the background for the SU(2) one-form center, so the adjoint gauge bundle is a PSU(2) bundle with $w_2=b$.

The mod-two index is odd for $b=1$. Nonzero Dirac modes occur in quartets, while zero modes occur in conjugate pairs of opposite chirality. The reduced nonzero-mode Majorana Pfaffian has a positive orientation. These facts follow from [Cherman–Jacobson–Tanizaki–Ünsal, arXiv:1908.09858v3, §4.1–4.3 and Appendix A](https://arxiv.org/html/1908.09858v3).

First fix a smooth gauge connection $A$ and use a gauge-covariant spectral cutoff that retains complete nonzero quartets and the whole kernel. Write $K_A[m]$ for the antisymmetric Majorana kernel, normalized so that a constant mass gives a factor $m$ for each normalized zero-mode pair. Define

$$
\mathcal B[A]:=\lim_{m\downarrow0}\frac{\operatorname{Pf}K_A[m]}m.
\tag{1}
$$

If there is one zero-mode pair, then $\mathcal B[A]=\operatorname{Pf}'K_A[0]>0$. If there are three or more pairs, $\mathcal B[A]=0$. No assumption that the latter set has measure zero is needed. On the odd-index bundle, $\mathcal B[A]\geq0$ in either case.

For the one-pair case, choose a positive-chirality zero mode $u_+$ with $\int_{\mathcal A}u_+^\dagger u_+=1$; its conjugate is the negative-chirality mode. The zero-mode block of a varying scalar mass $m(x)$ is

$$
\begin{pmatrix}0&\int d^2x\,m(x)\rho_A(x)\\
-\int d^2x\,m(x)\rho_A(x)&0\end{pmatrix},
\qquad
\rho_A(x)=u_+^\dagger(x)u_+(x),
\qquad \int d^2x\,\rho_A(x)=1.
$$

Expanding the finite Grassmann integral to first order in $m(x)$ saturates precisely those two zero-mode variables. Terms mixing a zero mode with a nonzero mode cannot saturate both with only one insertion. Therefore

$$
\boxed{
\left.\frac{\delta}{\delta m(x)}\operatorname{Pf}K_A[m]\right|_{m=0}
=\mathcal B[A]\rho_A(x)\geq0.
}
\tag{2}
$$

For a kernel with more than one pair the first derivative vanishes, and the right side is defined to be zero. Integration of (2) gives $\partial_m\operatorname{Pf}K_A(m)|_0=\mathcal B[A]$. In particular, the normalized zero mode supplies **one**, not a factor of area, to the integrated insertion. Any extensive growth must come from the gauge-averaged reduced Pfaffian and its normalization relative to the untwisted partition function.

## Exact positive functional

In a regularization where the gauge integrals and their mass derivatives exist, let $W_b(m)$ be the center-background partition function. With positive gauge weight $d\mu_b(A)$ and the common positive-mass Pfaffian orientation,

$$
B_1:=W_1'(0)=\int_{w_2=1}d\mu_1(A)\,\mathcal B[A]\geq0,
\qquad
W_0(0)=\int_{w_2=0}d\mu_0(A)\,\operatorname{Pf}K_A[0]>0.
\tag{3}
$$

The unnormalized local twisted mass insertion is

$$
\mathcal I_1(x)=\int_{w_2=1}d\mu_1(A)\,\mathcal B[A]\rho_A(x).
$$

Translation invariance implies $\mathcal I_1(x)=B_1/\mathcal A$. Thus the dimensionless quantity to bound is

$$
\boxed{
\Xi(\beta,L;g)=\frac{B_1}{g\beta L\,W_0(0)}
=\frac{\mathcal I_1(x)}{gW_0(0)}\geq0.
}
\tag{4}
$$

This is a positive functional of the actual gauge field and its Dirac zero mode, rather than a character expectation with an uncontrolled sign. The expression retains all nonzero fermion modes through $\mathcal B[A]$.

To see that the integrand can be strictly positive at every finite size, choose flat transition functions $U_x=i\sigma_3$ and $U_t=i\sigma_1$. Their lifts anticommute while their adjoint actions commute. Including the temporal antiperiodic sign, color 3 is periodic around both cycles and colors 1 and 2 are antiperiodic around at least one cycle. There is exactly one constant zero-mode pair, with $\rho_A=1/\mathcal A$, and no other zero modes. The gauge action is zero. The next Dirac eigenvalue is positive at finite $\beta,L$, so sufficiently small smooth perturbations retain exactly the protected pair. In a finite gauge regularization with full support on such neighborhoods, this proves $B_1>0$.

It does not give $\Xi\geq c>0$ as the torus grows. The measure of a prescribed small neighborhood can shrink with area; its nonzero-mode determinant relative to the unrestricted untwisted integral is also uncontrolled. A fixed finite-volume positive contribution is insufficient.

For the revised SU(2) sector traces, $Z_0=(W_0+W_1)/2$ and $Z_1=(W_0-W_1)/2$. Since $W_1(0)=0$ and $W_0'(0)=0$,

$$
\left.\frac{\partial}{\partial m}
\left[-\frac1{\beta L}\log\frac{Z_1(m)}{Z_0(m)}\right]\right|_{m=0}
=\frac{2B_1}{\beta L W_0(0)}=2g\Xi(\beta,L;g).
\tag{5}
$$

The desired $\kappa_2>0$ would follow from a positive lower bound on the appropriate limiting $\Xi$, **together with** justification of the derivative order and vacuum selection. At finite temperature (5) measures a thermal average. The proposition takes zero temperature, continuum, and infinite circumference before the one-sided mass response; these operations have not been interchanged here. The existing [mass-response note](mass-response.md) details the ground-space-average versus minimum issue.

## What the constant-mode bosonization integral omits

[Smilga, hep-th/9607007v2, equations (4.3)–(4.8)](https://arxiv.org/html/hep-th/9607007#S4) explicitly restricts the WZW matter field to a spacetime-constant harmonic. For SU(2), its remaining integral is proportional to

$$
mg\mathcal A\int_0^{2\pi}\frac{d\theta}{2\pi}
e^{-i\theta}(1+2\cos\theta)=mg\mathcal A.
\tag{6}
$$

The Fourier integral is exact for that restriction. It is not an evaluation of the omitted fluctuating-field integral. Equation (2) shows precisely what the proposed extensive answer requires in fermionic variables:

$$
\frac{\int_{w_2=1}d\mu_1(A)\,\operatorname{Pf}'K_A[0]\,\mathbf1_{\dim\ker D_A=2}}
{W_0(0)}\ \text{must grow at least as}\ c\,g\mathcal A.
\tag{7}
$$

The nonzero constant Fourier coefficient in (6) alone supplies no bound on (7). Bosonization does not eliminate this factor; it transfers it into the interacting nonzero harmonics. The Wess–Zumino term also prevents treating the full bosonized Euclidean integrand as a positive scalar measure. By contrast, (3) is a positive fermionic representation of the coefficient, so a direct determinant estimate is a better-defined next target.

A viable local approach would compare twisted and untwisted gauge integrals after inserting a center twist in a region of diameter of order $g^{-1}$, with a lower bound on the **reduced nonzero-mode determinant ratio** uniform in the exterior connection and volume. Translating such an insertion would then offer a route to the area factor. No such bound has been obtained; the massless Dirac inverse is nonlocal, and positivity of its reduced Pfaffian gives no control of this ratio. The finite-CAR ultraviolet tail estimates do not supply that infrared comparison.

## Why current-primary algebra does not replace the estimate

The companion [defect-overlap note](defect-overlap.md) gives a target-specific algebraic obstruction. For three SU(2) adjoint Majoranas, choose

$$
O=i\sum_a\psi_L^a\psi_R^a,\qquad
J_\chi^a=-\frac i2\epsilon^{abc}:\psi_\chi^b\psi_\chi^c:.
$$

Direct Grassmann reordering gives $:O^2:=-2:J_L\cdot J_R:$. The proposed current-primary RG map removes this coincident UV descendant, while the proposed infrared mass field at rank two has $D^2=I$. Therefore that RG map is not a homomorphism of UV normal products. One cannot derive a nonzero mass coefficient by setting current descendants to zero and squaring the mass operator. This issue persists even if the desired infrared theory is correct.

The new usable target is (7), or an equivalent lower bound for the local positive insertion (4). It isolates the missing massive-mode factor without claiming that a spectral gap, unique categorical channel, or positivity already controls it.
