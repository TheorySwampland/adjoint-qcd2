# Source junction and physical ground compression

Status: an exact source-intertwining lemma, an all-rank obstruction to identifying mixed-source object fusion with normalized cup fusion, and explicit projection and environment terms required for a physical phase module. The accepted source and reclosure construction is retained. Finite source instruments give physical tangent branches and hence a stationary ground positive-operator-valued measure. They do not yet give integer fusion multiplicities on physical phases. No spectral gap, infrared topological theory, or completeness of the physical phase list is assumed.

Follow-up: [normal-source-correspondence.md](normal-source-correspondence.md) uses the faithful Haar support to construct a normal junction-invariant envelope, with exact vertical products and a coherent right action for the admitted common-character local matrix maps. Under explicit physical covariance that generated envelope is at zero energy. The original cyclic compression need not already have this property, and full tensor descent retains a separate support-return term.

## Actual source junction

Write

$$
\beta_\lambda=\alpha^+_{\bar\lambda}\alpha^-_\lambda,
\qquad
\pi_\lambda=\pi_{\mathrm i}\beta_\lambda,
\qquad
V_\lambda=\pi_{\mathrm i}(v_\lambda).
\tag{1}
$$

The notation includes the spectator descent and the unchanged right chirality of [sine-structure.md](sine-structure.md). Consider an actual bounded even, spectator-compatible junction

$$
t\in\operatorname{Hom}(\beta_a,\beta_b),
\qquad
t\beta_a(x)=\beta_b(x)t
\tag{2}
$$

on the full punctured fermion algebra. Put \(T=\pi_{\mathrm i}(t)\). This hypothesis is stronger than selecting a matrix in a repeated-current multiplicity space. Such a matrix is a current intertwiner, but its action on the full source fermions and on the calibrated winding need not be specified.

Restricting (2) to the current subnet gives the punctured-current intertwining relation. The accepted finite current envelope and strong additivity used for the cup in sine-structure.md apply to the same bounded relation. Thus

$$
J^A_{n,b}T=TJ^A_{n,a},
\qquad
\bar J^A_{n,b}T=T\bar J^A_{n,a},
\qquad
K_bT=TK_a
\tag{3}
$$

hold for the whole-circle closed current generators and their form domains. Applying the argument to \(t^*\) gives the adjoint relation too. In particular this is not an inference from commutation with only one finite list of current modes.

Exponentiation gives \(U_b(u)T=TU_a(u)\) for the genuine vector based-gauge actions. In the associated bundles of [source-bundle.md](source-bundle.md), define

$$
\mathcal T[A,\xi]=[A,T\xi].
\tag{4}
$$

It is well defined and parallel for the same mechanical electric connection:

$$
\nabla_b\mathcal T=\mathcal T\nabla_a.
\tag{5}
$$

Equations (3) and (5) intertwine the free, radial, soft electric, and renormalized hard-current terms, with the common local scalar convention. On their common core the block operator with off-diagonal entries \(\mathcal T\) and \(\mathcal T^*\) commutes with the direct-sum form. The source form estimates extend this bounded operator to the form domain. The closed-form representation theorem therefore gives

$$
\boxed{\quad
\mathcal T(H_a-z)^{-1}=(H_b-z)^{-1}\mathcal T,
\qquad
\mathcal T\,1_\Delta(H_a)=1_\Delta(H_b)\mathcal T.
\quad}
\tag{6}
$$

Here \(\Delta\) is any Borel set and \(z\) is in a common resolvent set. For an isometric junction, the source energy is preserved exactly. For a general junction, (6), rather than an asserted equality of normalized energies, is the appropriate statement.

The full-source hypothesis also settles its winding relation. Place the actual bounded winding normalizer \(W\) in a proper retained-core interval. Equation (2) gives

$$
\pi_b(W)T=T\pi_a(W).
\tag{7}
$$

Together with the common geometric holonomy change, (7) intertwines the calibrated source electric centers. Such a full-source junction preserves their actual label. In contrast, the cup is only a current intertwiner and has its separately proved twisted relation \(W_aV_a=\chi_aV_aW_{\mathrm i}\). A proposed current-only junction needs its own winding relation before one can assign its physical charge.

Equation (6) preserves a spectral subspace at the same absolute energy. It does not identify the bottoms of two different source Hamiltonians. In particular, \(V_a\) maps a finite-circle physical ground vector to a source vector at the physical ground energy, but the full source can have additional lower spectral directions. Neither the cup identity nor a junction identity proves that its range exhausts the source ground space.

## Mixed source object is not the cup fusion object

There is a separate algebraic obstacle before taking any thermodynamic limit. The normalized operations obey

$$
\Phi_\lambda\Phi_\mu
=\sum_\nu\frac{N_{\lambda\mu}^{\nu}d_\nu}
{d_\lambda d_\mu}\Phi_\nu.
\tag{8}
$$

This is the accepted compressed-operation identity. The full mixed endomorphisms \(\beta_\lambda\) do not obey the corresponding unnormalized object identity with multiplicities \(N_{\lambda\mu}^{\nu}\).

The distinction is already uniform at every \(N\geq2\). Let \(f\) be the fundamental current object and \(a=\mathrm{adj}\). Then \(\bar f f=f\bar f=1\oplus a\), while

$$
\beta_\lambda\iota=\iota\bar\lambda\lambda.
\tag{9}
$$

Consequently the two proposed sides of a full-source fusion identity have current restrictions

$$
\begin{aligned}
\beta_f\beta_{\bar f}\iota
&\simeq\iota(1\oplus a)^2
=\iota(1\oplus2a\oplus a^2),\\
(\beta_1\oplus\beta_a)\iota
&\simeq\iota(1\oplus a^2).
\end{aligned}
\tag{10}
$$

The additional \(2a\) is nonzero. Equivalently, their current categorical dimensions differ by \(2d_a>0\). The distinction persists after fusing with the nonzero finite current input module: its positive categorical dimension multiplies this difference. Thus the current envelopes alone exclude an isomorphism of these full sources implementing (8) as object fusion.

This does not contradict Stinespring uniqueness. The compressed maps can agree while their displayed dilations contain different redundant directions. Passing to minimal dilations discards those directions. Moreover, several identical copies in a convex sum of the same CP map can collapse in its minimal dilation; the scalar coefficient records their total weight, not a canonical collection of orthogonal copies.

Therefore a module category cannot be obtained merely by replacing the coefficients of (8) with integers and declaring the displayed mixed sources to be its objects. One would need a coherent source category, its actual tensor and junction structure, and a compatible reduction to physical phase representations. The object mismatch in (10) specifies one part of that task without disputing any cup or reclosure result.

## What a source instrument does transfer

Suppose a finite family of actual junctions satisfies

$$
T_r:\mathcal H_a\longrightarrow\mathcal H_{b_r},
\qquad
\sum_rT_r^*T_r=I.
\tag{11}
$$

It defines a normalized source instrument

$$
\rho\longmapsto\{T_r\rho T_r^*\}_r.
\tag{12}
$$

All finite compositions of this instrument satisfy their source junction identities exactly. Equations (3)–(6) retain the current, radial, and electric moments before conditioning on an outcome. Starting from a cup image of a physical tangent family, every outcome of nonvanishing limiting probability has the same vanishing excess-energy density after normalization. The accepted reclosure and absorption estimate applies to that branch, with its unconditional moments retained. A fixed finite family can therefore be reclosed and spatially averaged to obtain physical tangent branches. Outcomes whose probability tends to zero make no contribution to the limiting unnormalized instrument; no uniform estimate on their normalized states is inferred.

The ground theorem for the physical tangent class then yields a useful exact infinite-volume statement. Let the limiting branch functionals be \(\omega_r\), with weights \(p_r\), and put

$$
\Omega=\sum_rp_r\omega_r.
\tag{13}
$$

On the retained-core test algebra, (2) and completeness in (11) show that this sum agrees with the original \(a\)-source output: \(\sum_rT_r^*\pi_{b_r}(x)T_r=\pi_a(x)\). Thus \(\Omega\) is its physical cup limit on the inherited separating test algebra, not an unrelated mixture. The instrument gives a physical refinement of that state even when it does not descend as an operation on arbitrary reclosed inputs.

In the GNS representation of \(\Omega\), domination \(p_r\omega_r\leq\Omega\) gives unique commutant effects

$$
0\leq D_r\leq I,
\qquad
\sum_rD_r=I,
\qquad
p_r\omega_r(x)
=\langle\Omega,D_r\pi_\Omega(x)\Omega\rangle.
\tag{14}
$$

This follows directly by extending the bounded sesquilinear form defined by \(p_r\omega_r(b^*c)\) on the cyclic vectors \(\pi_\Omega(b)\Omega\). All branches and their mixture are stationary and spatially invariant. Uniqueness in (14) then gives

$$
U(t,x)D_rU(t,x)^*=D_r,
\qquad
U(t,x)D_r\Omega=D_r\Omega.
\tag{15}
$$

Thus the instrument has a positive-operator-valued measure acting on actual joint zero-energy and zero-momentum vectors of this GNS representation. This conclusion needs no gap. It is stronger than an energy-density statement alone, but it does not say that the \(D_r\) are projections or obey categorical matrix-unit relations.

## The cyclic projection term

The failure of projection relations has an exact expression. In any source realization of a branch state, let \(P_a\) project onto the cyclic subspace used for its selected GNS representation. Since this subspace is generated by a star algebra, \(P_a\) commutes with that represented algebra. A source commutant projection \(e\) produces the GNS effect

$$
D=P_aeP_a\big|_{P_a\mathcal H_a}.
\tag{16}
$$

Its projection defect is

$$
\boxed{\qquad
D-D^2=P_ae(1-P_a)eP_a\geq0.
\qquad}
\tag{17}
$$

Hence an orthogonal source decomposition becomes a physical projection-valued decomposition only if the selected cyclic subspace reduces the source projections. Ground stationarity does not imply that reduction. A junction can commute exactly with the source Hamiltonian while moving a selected cyclic ground vector into another copy outside its cyclic representation.

The corresponding composition identity is equally explicit. Define compressed rectangular junctions

$$
\widehat T_{ba}=P_bT_{ba}P_a.
$$

Then

$$
\boxed{\quad
\widehat S_{cb}\widehat T_{ba}
=P_cS_{cb}T_{ba}P_a
-P_cS_{cb}(1-P_b)T_{ba}P_a.
\quad}
\tag{18}
$$

For an isometric family \(T_r^*T_s=\delta_{rs}I\), compression gives

$$
\widehat T_r^*\widehat T_s
=\delta_{rs}P_a-P_aT_r^*(1-P_b)T_sP_a.
\tag{19}
$$

These are the missing return terms in the proposed integer-multiplicity relations. They vanish if all relevant selected cyclic spaces reduce the complete junction algebra. Enlarging a representation to its junction-invariant envelope would remove this algebraic compression defect, but one must then identify that envelope with the required physical ground representation and control its phase multiplicities. Neither identification is furnished by selecting the original cup output alone.

The same formulas hold for compression by a joint physical ground projection, once a common physical implementation of the junctions exists. Exact source spectral intertwining makes them vanish for the appropriate *source* spectral projections. It does not identify those projections with physical ground projections after reclosure.

## The retained environment term

For each finite-circle reclosure channel choose a Stinespring isometry

$$
W_a:\mathcal H_a\longrightarrow
\mathcal H_{\mathrm{phys},a}\otimes\mathcal E_a,
\qquad
\mathcal R_a(\rho)=\operatorname{Tr}_{\mathcal E_a}
W_a\rho W_a^*.
\tag{20}
$$

This includes the purified auxiliary state and the absorption environment. With that environment retained, every source junction has the lift

$$
\mathbb T_{ba}=W_bT_{ba}W_a^*.
\tag{21}
$$

On the source-image corners, its products are exact because \(W_b^*W_b=I\). The identities therefore survive as identities in an enlarged system. Partial trace does not itself supply a physical operator with those products.

At the instrument level, the required descent is a physical CP map \(\mathcal I_T\) satisfying

$$
\boxed{\qquad
\mathcal R_b\circ\operatorname{Ad}_T
=\mathcal I_T\circ\mathcal R_a
\qquad}
\tag{22}
$$

on the relevant source states, together with compatible identities for compositions and adjoints. A necessary condition is that two source states with identical reclosed physical states have identical reclosed \(T\)-outcomes, including their probabilities. The accepted reclosure estimate does not assert this recovery property.

Long-core preservation shows exactly what is missing. For a target test \(x\) supported in that core,

$$
\mathcal R_a^*(x)=\pi_a(x),
\qquad
T^*\mathcal R_b^*(x)T
=\pi_a(x)T^*T.
\tag{23}
$$

The second expectation also depends on the source commutant effect \(T^*T\). The ordinary physical output need not retain this effect or its correlations. A categorical junction can be localized as an operator in the ambient input extension and still fail to belong to the represented source observable algebra \(\pi_a(\mathfrak A)\); locality in that ambient algebra is not a proof of (22). In the limiting dominated mixture, (14) retains its outcome as an effect, while (17) records the possible loss of its projection relation.

Finally, a bounded reclosure energy cost controls neither this recovery property nor the projection defects. For a nonnegative finite-volume excess Hamiltonian \(K_L\),

$$
\operatorname{Tr}\!\left(1_{[\varepsilon,\infty)}(K_L)\rho_L\right)
\leq\frac{\operatorname{Tr}(K_L\rho_L)}{\varepsilon}.
\tag{24}
$$

An \(O(1)\) numerator is sufficient for vanishing energy density, but it gives no vanishing fixed-energy spectral tail. Spatial averaging and the tangent ground theorem do produce the ground states in (13)–(15); they do not supply convergence of the source junction operators or the missing matrix-unit relations.

## Remaining physical requirement

The source junction problem has a positive answer for actual full-source morphisms: their current, gauge, and Hamiltonian intertwining is exact. Finite junction instruments also have physical tangent outcomes and stationary ground effects. What remains is a coherent identification of a junction-invariant source envelope with a physical ground representation, retaining the environments or proving their recoverability, and making the return terms (17)–(19) vanish. The appropriate source tensor structure must also account for the additional directions in (10).

These are stronger requirements than the established normalized fusion identity, detailed balance, or the finite reclosure energy estimate. They would support an integer module analysis if proved. Without them, the physical phase kernels remain the established positive normalized fusion representation, and no new sine equality or nonzero mass amplitude follows from categorical junctions alone.
