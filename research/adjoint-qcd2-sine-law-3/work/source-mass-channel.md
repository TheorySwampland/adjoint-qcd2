# Complete order bound on the repeated current source

Status: new all-rank source-channel result, 2026-11-01; awaiting independent review. The part of an induced source carrying additional copies of the original Ramond current module cannot improve the global mass minimum on any fixed current-amplitude space. Its complete response matrix is the image of the original matrix under a unital completely positive map. This holds with arbitrary current–Clifford entanglement and makes the proposed repeated-module neutral-stability test automatic. It does not establish the charged-sector minima or eliminate the source mass channel into inequivalent current modules.

## Starting point and scope

The physical induced sources and bounded-cost reclosure in [endpoint-descent.md](endpoint-descent.md) are accepted. The current representation of a charge-\(p(\lambda)\) source is

$$
\pi_{\mathrm s}|_{\mathcal B}
=(\pi_{\mathrm i}|_{\mathcal B})(\bar\lambda\star\lambda).
\tag{1}
$$

For the Ramond input the left current factor is \(V_\rho\), with all affine Dynkin labels of \(\rho\) equal to one. Its right factor and complete \(2^{N-1}\)-dimensional Majorana multiplicity \(\mathcal M\) are retained. Define

$$
E_\lambda=
\operatorname{Hom}(\rho,\rho\star\bar\lambda\star\lambda).
\tag{2}
$$

The original cup selects a unit vector \(e_\lambda\in E_\lambda\). Every copy in (2) carries the same current and rotor form as the input, through its bounded current intertwiner and the associated connection.

For the fundamental source, \(\bar{\mathrm f}\star\mathrm f=1\oplus\mathrm{adj}\) and the inherited multiplicity \(N_{\mathrm{adj},\rho}^{\rho}=N-1\) gives

$$
\dim E_{\mathrm f}=N.
\tag{3}
$$

This is the multiplicity in the explicit mixed-alpha source. Minimal Stinespring compression can remove unused copies. All statements below remain valid before compression; unused amplification is invisible to the cyclic mass channel.

The inherited [tangent-cone theorem](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md) already permits a neutral minimizing tangent family of positive operator fields

$$
P_L(h)\in\mathcal S_2(V_\rho)\otimes\mathrm{Cl}_{N-1}.
\tag{4}
$$

These may be arbitrarily entangled. No replacement by a scalar current amplitude \(X_L\otimes I\) is made. The preceding [mass-saturation theorem](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md) supplies only a factor-\((N-1)\) comparison with scalar amplitudes at general rank.

## Finite recoupling of the mass channel

Put \(r=N-1\) and \(a=\mathrm{adj}\). Use the Cartan-normalized adjoint intertwiner basis \(y_h\), \(h=1,\ldots,r\), underlying the exact fields

$$
\psi_{L,\nu}^A=\sum_hY_{h,\nu}^A\otimes\gamma_{L,h}.
\tag{5}
$$

Choose orthonormal current-path isometries \(s_i\) spanning (2), with \(s_0\) the normalized cup. Put \(x=\bar\lambda\otimes\lambda\) and

$$
B_a=(1_{\bar\lambda}\otimes c_{a,\lambda})
(c_{\bar\lambda,a}^{-1}\otimes1_\lambda):
a\otimes x\longrightarrow x\otimes a.
\tag{6}
$$

Define numerical matrices \(C_\lambda^{bh}\in\operatorname{End}(E_\lambda)\) by

$$
(s_i^\dagger\otimes1_a)
(1_\rho\otimes B_a)
(y_h\otimes1_x)s_j
=\sum_b(C_\lambda^{bh})_{ij}y_b.
\tag{7}
$$

The Cartan-normalized \(y_h\) need not be orthonormal in the categorical Hom metric; coefficient extraction in (7) uses its inverse Gram matrix when necessary. Equation (7) is a finite \(F\)- and braid-matrix expression, not an approximation to the current dynamics.

On the source's \(\rho\)-isotypic block, the left field consequently has the exact compression

$$
\Pi_\rho\psi_{\mathrm s,L,\nu}^A\Pi_\rho
=\sum_bY_{b,\nu}^A\otimes\widehat\gamma_{L,b},
\qquad
\widehat\gamma_{L,b}
=\sum_h C_\lambda^{bh}\otimes\gamma_{L,h}.
\tag{8}
$$

The right field remains unchanged. Opposite alpha induction gives (6); associativity and projection onto the source path basis give (7)–(8). Thus the matrices are independent of the mode, holonomy, circumference, and chosen current state. The cup compression recovers the established mass-loop coefficient:

$$
\langle e_\lambda,C_\lambda^{bh}e_\lambda\rangle
=r_\lambda\delta_{bh}.
\tag{9}
$$

Equation (8) does not claim that the compressed \(\widehat\gamma_{L,b}\) themselves satisfy a full Clifford algebra. Compression may leak into other affine source modules. The next argument retains this leakage and proves the stronger property actually needed.

## A bounded zero-mode calibration

Use the exact center-fixed regular background \(h_*\) from the inherited [Ramond current factor](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md). Its free covariant current ground is one-dimensional in each chiral \(V_\rho\) copy. Denote its normalized vector by \(v_*\). The Cartan zero-mode normalization is

$$
\langle v_*,Y_{h,0}^{H}v_*\rangle=\delta_{hH}.
\tag{10}
$$

This is an exact representation-theoretic calibration at fixed background. It is not a small-circle approximation to an interacting vacuum.

The full \(2r\) left and right Cartan zero modes generate a finite matrix algebra

$$
\mathfrak C_0\cong\operatorname{End}(\mathcal M),
\qquad \dim\mathcal M=2^r.
\tag{11}
$$

They are bounded elements of the punctured CAR algebra's norm completion. Indeed, constant normalized smearings can be approximated in \(L^2\) by smooth functions avoiding the puncture. The CAR norm estimate makes their field operators norm Cauchy. This supplies (11) in the source representation without assuming normality across the puncture, an ordinary-spin source Fock space, or a global source CAR derivative domain.

Let

$$
\mathcal J_\lambda:E_\lambda\otimes\mathcal M
\longrightarrow\mathcal H_{\mathrm s}
$$

insert \(v_*\) in the left current factor of each \(\rho\) copy and its contragredient in the right factor. It is an isometry. Restrict the actual source representation to (11) and compress:

$$
\boxed{\displaystyle
\mathcal C_\lambda(B)
=\mathcal J_\lambda^\dagger
\pi_{\mathrm s}(B)
\mathcal J_\lambda,
\qquad
\mathcal C_\lambda:
\operatorname{End}(\mathcal M)
\longrightarrow
\operatorname{End}(E_\lambda\otimes\mathcal M).}
\tag{12}
$$

This is a unital completely positive map. Equations (8) and (10) give

$$
\mathcal C_\lambda(\gamma_{L,b})=\widehat\gamma_{L,b}.
\tag{13}
$$

The source acts identically on the right fields, and right Cartan zero modes preserve their free ground space. Hence

$$
\mathcal C_\lambda(\gamma_{R,J})
=1_{E_\lambda}\otimes\gamma_{R,J},
\qquad
\mathcal C_\lambda(\gamma_{R,J}^2)
=\frac12I
=\mathcal C_\lambda(\gamma_{R,J})^2.
\tag{14}
$$

The right zero-mode Clifford algebra therefore lies in the multiplicative domain. In particular,

$$
\boxed{\displaystyle
\mathcal C_\lambda(i\gamma_{L,b}\gamma_{R,J})
=i\widehat\gamma_{L,b}\gamma_{R,J}.}
\tag{15}
$$

Using the full \(2r\)-mode algebra in (11) avoids an ambiguous ungraded tensor product of the two chiral Clifford algebras. The physical Klein signs are already included in the actual CAR representation. The map also preserves the total grading.

## Complete order domination

Let \(\mathscr S\) be any finite-dimensional space of admissible current/rotor amplitudes, with an orthonormal basis \(X_a\). No positivity, scalar form, or common current-center eigenvalue of the individual \(X_a\) is required. Compress the centered physical-band mass form to \(\mathscr S\otimes\mathcal M\), obtaining a Hermitian matrix \(\mathbb M_{0,Q}\).

Its matrix entries use the actual cross-current tensors

$$
K_{ac}^{bJ}(Q)
=\int J(h)\,dh\sum_\nu
\eta_{Q,\nu}(h)
\operatorname{Tr}
\left[X_a(h)^\dagger
Y_{b,\nu}X_c(h)Y_{J,\nu}^\dagger\right],
\tag{16}
$$

with the inherited mass normalization and conjugate-mode pairing. Thus \(\mathbb M_{0,Q}\) is a linear combination of the matrices \(K^{bJ}(Q)\) tensored with \(i\gamma_{L,b}\gamma_{R,J}\). These tensors need not be positive individually.

Map \(\mathscr S\) into every source \(\rho\) copy using the current-path isometries \(s_i\), and compress the actual source mass form there. Equations (8), (15), and (16) give the exact identity, up to a harmless tensor-factor ordering,

$$
\boxed{\displaystyle
\mathbb M_{\mathrm s,Q}
=(\operatorname{id}_{\operatorname{End}(\mathscr S)}
\otimes\mathcal C_\lambda)(\mathbb M_{0,Q}).}
\tag{17}
$$

This is a complete-positive amplification; it is not merely a statement about the expectation in the cup vector. Therefore

$$
\boxed{\displaystyle
bI\leq\mathbb M_{0,Q}\leq BI
\quad\Longrightarrow\quad
bI\leq\mathbb M_{\mathrm s,Q}\leq BI.}
\tag{18}
$$

For a nonorthonormal current basis, the same statement uses its Gram matrix on both sides; null directions are first quotiented out. A common scalar mass subtraction is retained exactly because the map is unital.

Consequently no state in the repeated-\(\rho\) source block has a mass response below the original global minimum on the same current-amplitude space. The result holds at every fixed physical band and circumference. It includes all finite Clifford correlations in a general positive amplitude (4).

This does **not** compare minima at the same center label. The induced source has a different calibrated center action; the current-path factor and Clifford factor can exchange center charge. The finite CAR calibration (12) does not identify its image of the input multiplicity center projector with a prescribed source-sector projector. Thus (18) is a global order bound, not the desired sectorwise sine lower bound.

## Consequence for a minimizing tangent family

Expand an actual positive neutral minimizing amplitude as

$$
P_L=\sum_{a=1}^{2^r}X_{a,L}\otimes z_a
\tag{19}
$$

in an orthonormal Clifford vector basis. The exact current factorization gives

$$
\sum_a h_{\mathrm{cur},L}[X_{a,L}]
=h_L[P_L]=o(L),
\qquad h_{\mathrm{cur},L}\geq0.
\tag{20}
$$

Hence every fixed finite linear combination of these current components has subextensive excess energy. Their current-path images share the same current, rotor, and smooth electric forms. After translation and parity averaging, the established reclosure applies to each definite source-center block. Unnormalized block weights must be retained through the energy estimate; a normalized selected block needs nonvanishing weight or its own normalized moment bound.

Take a subsequence on which the finite current Gram matrices converge. Directions with vanishing norm also have vanishing response density by the inherited mass-form bound and (20), and can be discarded. Every remaining normalized finite-fiber vector is tangent. Global sector ordering therefore gives the original limiting matrix bound

$$
\lim\frac{\mathbb M_{0,Q}}L\geq\beta_0 I
$$

after the inherited ordered mass-band passage. Equation (18) transfers it to the source automatically.

Thus the proposed condition that “no vector among the repeated current copies can beat the neutral bulk minimum” adds no new restriction, even for a general matrix \(P_L\). Complete positivity already enforces it. An exact scalar minimizing reduction at higher rank would not change this conclusion.

## Scalar specialization and the leakage that remains

For a scalar positive current amplitude, the inherited mass Gram matrix \(K\) is real and positive semidefinite. Equation (8) gives

$$
M_{\mathrm s}(K)
=i\sum_{b,J}K_{bJ}\widehat\gamma_{L,b}\gamma_{R,J}.
\tag{21}
$$

The zero-mode compression immediately implies, for real \(v\),

$$
\|\widehat\gamma_L(v)\|\leq\frac{\|v\|}{\sqrt2}.
$$

A singular-value decomposition consequently proves

$$
\boxed{\displaystyle
\|M_{\mathrm s}(K)\|
\leq\frac12\|K\|_*,
\qquad
K\geq0\ \Longrightarrow\
M_{\mathrm s}(K)\geq-\frac12\operatorname{tr}K.}
\tag{22}
$$

This holds for every positive center-compatible \(K\), without a constraint on its relative eigenvalues. It therefore cannot force the sine ray.

Nevertheless the cup image can have nonzero mass leakage into the other \(\rho\) copies. Let \(e=e_\lambda\), \(Q=1-|e\rangle\langle e|\), and let \(\Omega\) be the empty Clifford state. Define

$$
v_0=Q\sum_{b,h}K_{bh}C_\lambda^{bh}e,
$$

$$
v_{hJ}
=Q\sum_b
\left(K_{bJ}C_\lambda^{bh}-K_{bh}C_\lambda^{bJ}\right)e,
\qquad h<J.
$$

The exact Clifford identity

$$
i\gamma_{L,h}\gamma_{R,J}\Omega
=-\frac12\left(\delta_{hJ}\Omega
+a_h^\dagger a_J^\dagger\Omega\right)
$$

gives

$$
\boxed{\displaystyle
\|(Q\otimes1)M_{\mathrm s}(K)(e\otimes\Omega)\|^2
=\frac14
\left(\|v_0\|^2+\sum_{h<J}\|v_{hJ}\|^2\right).}
\tag{23}
$$

This finite positive quadratic expression can detect an improvement over the charged cup mean \(r_\lambda(-\operatorname{tr}K/2)\), while (22) prevents improvement below the original scalar *global* minimum. Thus nonzero leakage and global neutral stability are compatible. Unused Stinespring copies have zero contribution to (23) automatically.

## Inequivalent current blocks

There is a distinct actual form comparison for source blocks with left module \(V_\mu\) and right module \(V_\rho\), where \(\mu\neq\rho\). It does not follow from (17), because the left current intertwiners are then different.

Represent a vector by a rectangular Hilbert–Schmidt field
\(X:V_\rho\to V_\mu\), put \(Z=|X|\), \(Y=|X^\dagger|\), and write \(X=UZ\). The one-chiral anticommutator terms in the current Hamiltonian obey exact polar averaging. For a paired current mode \(A=J_{\mu,\nu}\), \(B=J_{\rho,\nu}\), the electric jump difference is

$$
w_\nu
\left\|Y^{1/2}(AU-UB)Z^{1/2}\right\|_2^2\geq0.
\tag{24}
$$

The radial modulus difference is nonnegative by the same Hilbert–Schmidt distance identity used in the inherited tangent-cone theorem. The moduli satisfy the corresponding diagonal Gauss constraints and gauge transitions. The ultraviolet scalar is identical at the common level and cancels before taking the current-tail limit. Hence the actual closed forms obey

$$
\boxed{\displaystyle
q_{\mu\rho}[X]
\geq\frac12\left(q_{\mu\mu}[Y]+q_{\rho\rho}[Z]\right),
\qquad
E_{\mu\rho}(L)\geq
\frac12\left(E_{\mu\mu}(L)+E_{\rho\rho}(L)\right).}
\tag{25}
$$

The diagonal source energies in this formula use the same physical local scalar convention. In particular,

$$
E_{\mu\rho}(L)-E_{\rho\rho}(L)
\geq\frac12\left(E_{\mu\mu}(L)-E_{\rho\rho}(L)\right);
$$

one cannot replace the right side by zero without a separate comparison. The source-envelope calculation supplies no positive lower bound of order \(g\) for either side. Fixed-circle current positivity and inequivalence of affine modules do not control the large-circumference size of the polar defect.

## Remaining dynamical channel

The repeated-current investigation now has a definite outcome: complete positivity makes all its global neutral no-improvement tests automatic. The remaining sector-selective information must come from the actual center-resolved extension of a current phase, from mass coupling to inequivalent source current types, or from a direct estimate of the invariant source mass projection in [mass-branch-selection.md](mass-branch-selection.md).

The related current-restriction result in [current-primary-screening.md](current-primary-screening.md) shows that every phase in a physical cup orbit has the same quasilocal current/gauge restriction. It does not identify their extensions to the fermion algebra or their mass minima. The present complete order map explains why retaining more identical-current amplification alone cannot perform that selection.

The [cyclic mass-channel argument](null-spectral-bridge.md#the-actual-mass-channel-needs-no-boost-hypothesis) sharpens the dynamical target further: stationary ergodic ground disintegration makes the spatially averaged source mass vector a zero-energy vector. Thus the variance tests coupling to additional source ground vectors in that cyclic channel. A positive bound on ordinary excitations alone would not determine this weight.

No uniform source gap, canonical vacuum-module classification, nonzero bulk mass amplitude, or sine equality is established by this result. The positive matrix \(K\) remains unconstrained by (22); the complete entangled response remains unconstrained beyond its original global order bound by (18). A successful continuation must use the center-resolved or inequivalent-current information that these compressions discard.
