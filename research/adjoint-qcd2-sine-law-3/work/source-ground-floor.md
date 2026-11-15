# A source ground floor from canonical rotation

Date: 2026-11-15. Status: a new spectral consequence of the established ordinary NSNS canonical rotation. Every admitted neutral same-sign source has no energy below the ordinary NS ground at the same circumference. A source \(X^\dagger\otimes_F X\) has exactly that ground energy, with bounded integer ground multiplicity. The unprojected massless current-form equivalence transfers the lower bound to neutral signed alpha-induced words on the same NS input. This equivalence retains neither their center decomposition nor their mass insertion. The result does not prove the intermediate tensor-support return, a Ramond identification, or sine saturation.

## Uniform trace sandwich

Write

$$
Z_Z(\tau,\ell)=\operatorname{Tr}e^{-\tau H_Z(\ell)},
\qquad
E_1(\ell)=\inf\operatorname{spec}H_{\rm NS}(\ell),
\qquad
g_1(\ell)=\dim\ker(H_{\rm NS}(\ell)-E_1(\ell)).
\tag{1}
$$

The source traces and their finite graded direct-sum decompositions are the actual ordinary traces of [temporal-source-trace.md](temporal-source-trace.md). Every fixed-circle heat trace is finite, so the ground multiplicities in (1) are finite and positive. Both parities are retained.

Let \(X\) be a fixed object of the admitted same-sign induced spin system, and put \(Y=X^\dagger\otimes_F X\). The [canonical network theorem](canonical-network-ratio.md), including its continuation to all positive exchanged sizes, gives

$$
\frac{Z_Y(\tau,\ell)}{Z_1(\tau,\ell)}
=
\frac{\operatorname{Tr}\!\left(D_X^\dagger D_X
e^{-\ell H_{\rm NS}(\tau)}\right)}
{\operatorname{Tr}e^{-\ell H_{\rm NS}(\tau)}}.
\tag{2}
$$

The horizontal operator has finite matrices on the fixed current-branch multiplicity spaces, tensored with identity on the affine modules and radial coordinate. These matrices are independent of the circle size under the unit-circle identification. Thus there is a finite constant

$$
C_X=\sup_{\tau>0}\|D_X\|_{\mathcal H_{\rm NS}(\tau)}^2<\infty.
\tag{3}
$$

One may use the norm of the unreduced finite branch matrix in (3); Gauss restriction does not increase it. For the complete induced object \(X=\alpha^+_\lambda\), the character construction gives \(C_X\leq d_\lambda^2\). No common bound over all ranks or objects is needed.

Let \(r_X=\dim_{\mathbb C}\operatorname{End}(X)\), counting both even and odd identity channels with the spin convention already fixed. Rigidity and the positive fusion trace imply \(Z_Y\geq r_XZ_1\). For a simple object, \(r_X=1\) for m-type and \(r_X=2\) for q-type. Equation (2) and boundedness give the complete sandwich

$$
\boxed{\qquad
r_X
\leq\frac{Z_{X^\dagger X}(\tau,\ell)}{Z_1(\tau,\ell)}
\leq C_X,
\qquad \tau,\ell>0.
\qquad}
\tag{4}
$$

Its upper bound would not follow from a weak-area identity alone: fixing \(\ell\) and sending \(\tau\) to infinity leaves that domain. The proved canonical continuation is essential here. Its lower bound uses the actual positive same-sign source decomposition, including q-type multiplicities.

## Exact ground energy and multiplicity

For a semibounded Hamiltonian with finite positive-time heat trace,

$$
Z_Z(\tau,\ell)
=e^{-\tau E_Z(\ell)}
\left(g_Z(\ell)+o(1)\right),
\qquad \tau\to\infty,
\tag{5}
$$

where \(g_Z\) is its ground multiplicity. The error follows by dominated convergence in the eigenvalue sum after shifting the bottom. No uniform gap in \(\ell\) is used.

The upper and lower constants in (4) exclude either sign of \(E_Y-E_1\). Hence

$$
\boxed{\qquad
E_{X^\dagger X}(\ell)=E_1(\ell),
\qquad
r_Xg_1(\ell)
\leq g_{X^\dagger X}(\ell)
\leq C_Xg_1(\ell).
\qquad}
\tag{6}
$$

These are statements about the entire source spectrum and its full ground eigenspace, rather than only a cup image. In particular, the possibility of an additional **lower-energy** state of this source is excluded.

Every neutral same-sign source \(Z\), including a reducing summand, has a lower bound of the same kind. Apply (4) to the same-sign direct sum \(X=1\oplus Z\). Its tensor square contains

$$
(1\oplus Z)^\dagger(1\oplus Z)
\cong1\oplus Z\oplus Z^\dagger\oplus Z^\dagger Z.
\tag{7}
$$

The positive source traces therefore satisfy

$$
0\leq\frac{Z_Z(\tau,\ell)}{Z_1(\tau,\ell)}
\leq C_{1\oplus Z}.
\tag{8}
$$

This gives

$$
\boxed{\qquad
H_Z(\ell)\geq E_1(\ell)I.
\qquad}
\tag{9}
$$

A zero Gauss-invariant source space causes no exception; its trace and multiplicity vanish. If \(Z\) is nonempty, (9) says \(E_Z\geq E_1\), with equality not asserted unless a ground component is supplied.

Define its multiplicity at the ordinary ground energy by

$$
m_Z(\ell)=\dim\ker(H_Z(\ell)-E_1(\ell)).
\tag{10}
$$

Then

$$
\lim_{\tau\to\infty}\frac{Z_Z(\tau,\ell)}{Z_1(\tau,\ell)}
=\frac{m_Z(\ell)}{g_1(\ell)},
\qquad
0\leq m_Z(\ell)\leq C_{1\oplus Z}g_1(\ell).
\tag{11}
$$

No assumption is made that \(m_Z\) is nonzero, independent of circumference, or equal to a categorical dimension.

There is a direct ordinary-ground consequence as well. Fix the horizontal circumference \(\ell\), use (4) in the exchanged orientation, and send its thermal time to infinity. Since \(D_X\) spectrally commutes with the ordinary Hamiltonian,

$$
\boxed{\qquad
r_X\leq
\frac{\operatorname{Tr}\!\left(
P_1(\ell)D_X^\dagger D_XP_1(\ell)\right)}{g_1(\ell)}
\leq C_X,
\qquad
P_1(\ell)=\mathbf1_{\{E_1(\ell)\}}(H_{\rm NS}(\ell)).
\qquad}
\tag{11a}
$$

Thus no nonzero admitted simple defect annihilates the entire ordinary NS ground space. For a complete induced object, (11a) is an explicit constraint on the occupied ordinary current branches through \(\lvert S_{\lambda a}/S_{0a}\rvert^2\). It is an averaged ground-trace bound, not an operator lower bound on each ground vector. It neither identifies the occupied branches nor proves that the physical mass eigenchannel survives.

## Unprojected current-form transfer

The lower bound also applies to the bare massless Hamiltonian of a neutral signed alpha word on the **same ordinary NS input**. This uses an unprojected current identity and must be kept separate from full-field source equivalence.

Let

$$
\beta=\alpha_{\lambda_1}^{\epsilon_1}\cdots
\alpha_{\lambda_s}^{\epsilon_s},
\qquad
\beta_+=\alpha_{\lambda_1}^{+}\cdots
\alpha_{\lambda_s}^{+},
\qquad
\sum_i p(\lambda_i)=0.
\tag{12}
$$

The actual extension relation \(\alpha_\lambda^\pm\iota=\iota\lambda\) gives the exact punctured-current relation

$$
\beta\iota=\beta_+\iota
=\iota(\lambda_1\cdots\lambda_s).
\tag{13}
$$

With the same localization choices, (13) is equality of the subnet action, rather than merely equality of its branching counts. Alternatively use its natural current unitary if different equivalent realizations have been chosen. The admitted finite current extensions and strong additivity give the same whole-circle closed currents. Their canonical Sugawara implementation is consequently the same. The opposite chirality is unchanged.

The source-form construction in [source-bundle.md](source-bundle.md) then gives an exact massless form equivalence:

$$
\boxed{\qquad
U_{\rm cur}H_\beta(\ell)U_{\rm cur}^*
=H_{\beta_+}(\ell)
\quad\text{on the unprojected NS physical spaces}.
\qquad}
\tag{14}
$$

Here are the required domain facts. Both associated bundles are formed with the genuine periodic SU(\(N\)) vector gauge group, whose representation is fixed by the two complete current representations. The mechanical connection, residual constant-group Gauss projection, Weyl and coroot gluing, covariant free term, soft current squares, and renormalized hard terms are therefore intertwined by \(U_{\rm cur}\). The hard scalar depends on the common affine level. The common interior form closure gives (14), including the alcove wall domain. These are precisely the constituents of the inherited form; no fermion mass is present.

The coweight or PSU(\(N\)) winding transformation is **not** a gauge identification in that associated SU(\(N\)) bundle. It defines the additional physical center symmetry. Its full-field implementers can differ in (12), and (14) does not say

$$
U_{\rm cur}\mathsf C_\beta U_{\rm cur}^*
=\mathsf C_{\beta_+}.
\tag{15}
$$

Nor does it intertwine the punctured fermion primaries, mass insertion, or arbitrary full-field coupons. Thus (14) cannot be used to identify the two sources as spin defects or replace their sector-resolved mass matrices. The network matching was still required for the actual same-sign source in (2).

Combining (9) and (14) yields the bare spectral bound

$$
\boxed{\qquad
H_\beta(\ell)\geq E_1(\ell)I
\quad\text{for every admitted neutral signed word on NS input}.
\qquad}
\tag{16}
$$

Every full-field reducing summand inherits this inequality. For the mixed mass-cup source
\(\beta_\lambda=\alpha^+_{\bar\lambda}\alpha^-_\lambda\), its already constructed energy-intertwining isometry gives the opposite ground-energy comparison. Consequently

$$
E_{\beta_\lambda}(\ell)=E_1(\ell),
\qquad
Z_{\beta_\lambda}(\tau,\ell)
=Z_{\alpha^+_{\bar\lambda}\alpha^+_\lambda}(\tau,\ell)
\tag{17}
$$

for the uninserted, all-center massless NS trace. The equality in (17) contains no mass-Ward statement and does not identify its center eigenspaces.

The argument does not transfer (16) to a Ramond input. Although the two signs again have equal current restrictions there, the NS and Ramond input current representations differ. A separate spin comparison remains necessary.

## A ground Gram with integer entries

There is a further physical constraint beyond the one-object energy comparison. Take finitely many admitted same-sign objects \(X_a\) of one common center charge, so every \(X_a^\dagger X_b\) is neutral. The finite-network rotation and its linearity identify the matrix

$$
\mathsf G_{ab}(\tau,\ell)
=\frac{Z_{X_a^\dagger X_b}(\tau,\ell)}{Z_1(\tau,\ell)}
=
\frac{\operatorname{Tr}\!\left(D_{X_a}^\dagger D_{X_b}
e^{-\ell H_{\rm NS}(\tau)}\right)}
{\operatorname{Tr}e^{-\ell H_{\rm NS}(\tau)}}.
\tag{18}
$$

The right side is a positive Gram matrix. Its positivity holds for arbitrary complex linear combinations of its rows; those combinations need not be new simple categorical objects. On the left, each entry is the nonnegative ordinary trace of its indicated neutral source. Both parity channels are included.

By (9) and (11), its zero-temperature limit exists at each fixed \(\ell\):

$$
\boxed{\qquad
\mathsf G^0_{ab}(\ell)
=\frac{m_{X_a^\dagger X_b}(\ell)}{g_1(\ell)}
\succeq0.
\qquad}
\tag{19}
$$

Every numerator is a nonnegative integer and retains the exact source fusion sums. For example,

$$
m_{X_a^\dagger X_b}(\ell)^2
\leq
m_{X_a^\dagger X_a}(\ell)\,
m_{X_b^\dagger X_b}(\ell).
\tag{20}
$$

Hermiticity of (18) makes these ground multiplicities symmetric in \(a,b\). Equations (19)–(20) constrain the actual source ground representation. They are not an assignment of those integer entries to the bulk phase module.

For complete induced objects, the right side of (18) is the thermal Gram of the actual modular-character operators. Thus (19) realizes the source ground multiplicities as a limiting ordinary thermal character Gram. This is stronger than merely positing a positive finite fusion representation, since both sides have been identified with the canonical gauge Hamiltonians. It still leaves their values and the occupied ordinary current branches undetermined.

## Thermodynamic consequence and remaining return

The lower bound (16) removes an absolute-energy ambiguity for finite-circle NS source states. A source vector at energy \(E_1(\ell)\) is now an actual source ground vector, and a normalized source family with energy \(E_1(\ell)+o(\ell)\) has nonnegative vanishing excess density in its own source Hamiltonian. No negative source branch can hide an extensive positive one in an instrument average in this class.

To reclose such a family as an ordinary physical tangent state, the existing endpoint theorem still needs its collar moments and the translated long-core identification. These conditions cannot be replaced by the trace estimate: (9) is a lower bound, while the required local moments are upper bounds. The [universal tangent criterion](universal-tangent-support.md) retains these conditions and its full-circle averaging requirement.

Most importantly, (16) does not prove the intermediate tensor-support return. Knowing

$$
H_\gamma-E_1\geq0,\qquad H_{\gamma\beta}-E_1\geq0
\tag{21}
$$

does not compare their spectral projections under induction. The actual covariance difference retains the cocycle generator \(\gamma(k_\beta)\), with no sign relative to \(H_\gamma\). An intermediate positive-energy component may therefore still contribute to a final zero-energy vector without violating either inequality in (21). The integer Gram (19) counts final ground vectors and does not identify their intermediate representation support.

Rigidity makes a concrete additional necessity visible. At fixed circumference, put

$$
\mathcal G_Z=\ker(H_Z-E_1),\qquad
\mathcal K_Z^0=\overline{\pi_Z(\mathfrak A)\mathcal G_Z},
\qquad Q_Z^0=\text{projection onto }\mathcal K_Z^0.
\tag{22}
$$

Here \(Q_Z^0\) is a reducing projection for the observable representation; it is not an energy spectral projection. Let \(v_Z=d_Z^{-1/2}R_Z\) be a normalized full identity junction from the ordinary source into \(Z^\dagger Z\). The actual Hamiltonian intertwining gives

$$
v_ZP_1\neq0,\qquad
(H_{Z^\dagger Z}-E_1)v_ZP_1=0.
\tag{23}
$$

For any proposed exhaustive induction of the vacuum-generated subrepresentation, its no-return requirement must in particular imply

$$
\boxed{\qquad
\left(1-\mathcal I_{Z^\dagger}(Q_Z^0)\right)v_ZP_1=0.
\qquad}
\tag{24}
$$

If \(E_Z>E_1\), then \(Q_Z^0=0\), its induced subrepresentation is zero, and (24) contradicts (23). Therefore exhaustive finite-circle no-return would require \(E_Z=E_1\) for every neutral \(Z\) tested in this way. The new lower bound does not establish that equality for an arbitrary \(Z\); equality for \(Z^\dagger Z\) alone is insufficient. This is a necessary test for a proposed induction theorem, not evidence that such a strictly higher source actually occurs and not a promotion of finite-circle ground data to the bulk tangent class.

The new conclusion is a full-source NS ground floor, with exact ground energy for cup-square sources and quantitative multiplicity restrictions. A proof of sine saturation must additionally control the source-removed mass channel, its normal tangent realization, and target-minimum selection. The original proposition uses periodic spatial fermions and bulk-first mass response; neither the NS finite-circle ground count nor its trace-derived Gram has been substituted for that response.
