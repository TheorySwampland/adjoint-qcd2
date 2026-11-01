# Chiral source absorption and one-sided canonicalization

Status: a variant of the inherited physical absorption channel places every neutral endpoint source in the right chirality alone. It has the same Casimir-linear occupied energy bound, preserves the complete gauge-conditioned left marginal exactly, and can therefore follow the chirally separate Haar/CAR block extraction. One-sided positive canonicalization then remains tangent, with at most twice the excess energy. The companion [anchored coefficient algebra](anchored-coefficient-algebra.md) and [proper-block extraction](proper-block-extraction.md) identify one exhausting input algebra and prove the exact channel identity on its actual lifted state. The subsequent [canonical realization](canonical-primary-realization.md) matches the target affinity to the physical pairing. Nonzero global primary support remains a dynamical requirement.

The construction is at physical mass zero, in the existing smooth reference at scale $g$. It uses the actual source representations and gauge/center calibration of [two-output-sewing.md](../../adjoint-qcd2-sine-law-2/work/two-output-sewing.md); it does not replace a source by a separately assigned smooth current charge.

## A right-only physical shift

In an encoding collar $I=(0,\ell)$, use the real even Dirichlet shift

$$
S_J f_j=f_{j+J},\qquad
f_j(x)=\sqrt{2/\ell}\sin(\pi jx/\ell),\qquad J\in2\mathbb N,
\tag{1}
$$

extended by the identity outside $I$. Instead of applying it to both physical Majorana components, put

$$
T_J=1_L\oplus S_{J,R}.
\tag{2}
$$

This is a real isometry of the original physical test space. Its endomorphism fixes every left-chiral CAR generator, including those inside the collar, and fixes both physical chiralities outside the collar.

The massless proof in [physical-shift.md](../../adjoint-qcd2-sine-law-2/work/physical-shift.md) first establishes its estimates on one scalar chiral block. Therefore (2) satisfies

$$
\|[P_0,T_J]\|_{\mathrm{HS}}^2\leq C_N(J+1),
\qquad
\bigl\||D|^{1/2}[P_0,T_J]\bigr\|_{\mathrm{HS}}^2
\leq C_NJ^2/\ell,
\tag{3}
$$

with the finite zero-mode convention included. The bounded derivative commutator is

$$
[D,T_J]=1_I[D,T_J]1_I,
\qquad \|[D,T_J]\|\leq C J/\ell.
\tag{4}
$$

Evenness of $J$ retains the endpoint matching used in that proof. No discontinuous chiral cut is introduced.

The real defect dimension is $J(N^2-1)$, rather than twice this number. Pairing its real orbitals in a color-invariant complex polarization gives $J/2$ copies of the adjoint as the half-defect representation. Doubling the orbital count of the inherited encoding therefore supplies every required center-neutral source irrep $R$, with

$$
J_R^2\leq C_N[1+C_2(R)].
\tag{5}
$$

The same invariant adjoint triple used in the inherited parity adjustment makes the selected implementing multiplet even, at a fixed additional orbital cost. The SU($N$) determinant character is trivial. The CAR implementation theorem used in the original absorption construction thus supplies even right-local fields

$$
V^R_{R,a}{}^*V^R_{R,b}=\delta_{ab}I,
\qquad
U(g)V^R_{R,a}U(g)^*
=\sum_bD_R(g)_{ba}V^R_{R,b}.
\tag{6}
$$

Their locality follows by constructing the isometry in the right-chiral Fock factor, with the standard grading retained. Because the fields are even, they commute with the entire left CAR algebra, not only with left fields outside the collar. The finite-circle smooth reference is locally equivalent to that Fock realization; changing the reference does not change this operator commutation identity.

## Smooth-reference and occupied free estimate

The chiral-selective shift does not commute with the reference off-diagonal mass symbol. This term must be kept. Write

$$
h_g^{\mathrm{ref}}(p)=p\sigma_3+b_g(p)\sigma_1,
\qquad b_g(p)=\frac{g^3}{p^2+g^2},
\qquad r_g=P_g-P_0.
\tag{7}
$$

At high momentum $r_g(p)=O(g^3/|p|^3)$. Put $D_J=T_J-I$, which has both legs in $I$ and norm at most two. Then

$$
[P_g,T_J]=[P_0,T_J]+r_gD_J-D_Jr_g.
\tag{8}
$$

The local Fourier sums, uniformly for circumference at least a fixed multiple of $g^{-1}$, give

$$
\|1_Ir_g\|_{\mathrm{HS}}^2\leq Cg\ell,
\qquad
\|1_IDr_g\|_{\mathrm{HS}}^2\leq Cg^3\ell,
\qquad
\|\epsilon_g^{1/2}r_g1_I\|_{\mathrm{HS}}^2\leq Cg^2\ell.
\tag{9}
$$

The harmless finite-mode terms can be included by increasing the constants at fixed $g\ell$. To estimate the other ordering without introducing a sharp-cut derivative, use (4):

$$
D(D_Jr_g)=D_JDr_g+[D,T_J]r_g.
$$

Hilbert–Schmidt interpolation between its unweighted and one-derivative norms yields

$$
\bigl\||D|^{1/2}D_Jr_g\bigr\|_{\mathrm{HS}}^2
\leq C(g^2\ell+gJ).
\tag{10}
$$

No derivative of $1_Ir_g$ is taken separately. Combining (3), (8)–(10), and $\epsilon_g\leq|D|+Cg$ proves the occupied-reference Bogoliubov input

$$
\boxed{\quad
\|[P_g,T_J]\|_{\mathrm{HS}}^2\leq C_N(J+1),
\qquad
\|\epsilon_g^{1/2}[P_g,T_J]\|_{\mathrm{HS}}^2
\leq C_N(J^2/\ell+gJ+g^2\ell).
\quad}
\tag{11}
$$

At physical mass zero the exact principal compression is simpler:

$$
T_J^*h_0T_J-h_0
=\operatorname{diag}\bigl(0,\,\pm S_J^*[D,S_J]\bigr).
\tag{12}
$$

It is localized in $I$ and has norm at most $CJ/\ell$. The sign only records the chosen right orientation. The difference for the soft reference term has off-diagonal entries $b_g(D)(S_J-I)$ and their adjoints, so

$$
\|T_J^*b_g(D)\sigma_1T_J-b_g(D)\sigma_1\|_1
\leq C\|b_g(D)1_I\|_1
\leq C(g+g^2\ell).
\tag{13}
$$

This bound is independent of $J$. Thus the noncommuting soft term does not introduce an uncontrolled source-label cost.

The proof of [physical-occupied.md](../../adjoint-qcd2-sine-law-2/work/physical-occupied.md) now applies with (11)–(13): quadratic range/defect cross terms vanish on the selected even code; the local number estimate uses Pauli filling on a fixed workspace; the pair coefficient uses the weighted Hilbert–Schmidt estimate. Its extension to source-entangled occupied inputs never required equal operations on the two chiralities. Consequently the right-only isometry has free cost

$$
\Delta\langle F_0\rangle
\leq C_{N,g,\ell}
\left[1+\langle\mathfrak F_{I^+}+C_2(R)\rangle\right].
\tag{14}
$$

All expectations are unconditional when source blocks are summed.

## Gauge and electric estimate

Dress the right-local multiplet by the same short Wilson paths from the genuine source anchor as in [absorption-electric.md](../../adjoint-qcd2-sine-law-2/work/absorption-electric.md). The dressing depends only on gauge coordinates inside $I$. It remains an even operator of the right CAR algebra at each conditioned gauge coordinate. Its covariance absorbs the source representation into the right charge while leaving the left charge unchanged; the complete vector Gauss generator is still intertwined.

For a scalar mean-charge weight $w$, the one-particle charge defect is the inherited expression restricted to the right block,

$$
B_w^R
=\Pi_R\left([w,S_J]S_J^*T^A
+(w-w(x_*))P_JT^A\right)\Pi_R,
\qquad P_J=1-S_JS_J^*.
\tag{15}
$$

Here $\Pi_R$ is the fixed chirality projection, not a source-sector projection. The left block contributes zero. The operator norm is bounded uniformly in $J$, and the squared Hilbert–Schmidt norm is $O_N(J+1)$, exactly as in the two-chirality estimate. The factor $w(x)-w(y)$ cancels the same Cauchy kernel singularity.

The outgoing local-number-square estimate follows from (11), the finite right-defect rank, and the unchanged left block. Thus the proof of the centered current form, its source/current sections, and the complete mean-square comparison uses the same unconditional bound as before. Cross terms with the untouched left current are included in that full vector-current estimate; they are not discarded. The leading normal-ordering contraction in each chirality is unchanged by its CAR isometry, and the smooth cross-chiral reference terms are covered by (13).

The gauge-dependent implementing field has no dependence on an exterior link. Hence exterior electric derivatives and the whole long-core field algebra intertwine exactly. At Weyl walls, its exact gauge equivariance supplies the same enhanced-stabilizer condition. The resulting bound is

$$
\boxed{\quad
\Delta\langle H_0^{\mathrm{loc}}\rangle
\leq C_{N,g,\ell}
\left[1+\langle\mathfrak F_{I^+}+C_2(R)\rangle
+\langle\overline E_I^{,2}\rangle\right].
\quad}
\tag{16}
$$

The source is center neutral and the code uses adjoint fields, so the calibrated electric N-ality is unchanged. Finite-block approximation, the first Casimir moment, and the common lower bound extend the isotypic sum to the same closed physical form domain as in the original channel.

## Exact preservation of the gauge-conditioned left state

Use the genuine source decomposition and dephasing of [local-absorption-channel.md](../../adjoint-qcd2-sine-law-2/work/local-absorption-channel.md) in its actual output tensor frame. The target gauge coordinates and target CAR factor are separate from $\mathcal H_{\mathrm e}=L^2(Z_A)\otimes L^2(Z_B)$. The endpoint generators are the regular bridge actions on this environment. Their full isotypic projectors are independent of the target gauge coordinates and target fields, even though they involve derivatives in the bridge variables. Source-frame transports in the charged Hamiltonian do not alter this tensor-factor statement.

The pullbacks of these projectors to the original input frame can contain gauge derivatives and matter connections. They are not treated as classical gauge-conditioned operations in that frame. Dephasing is instead performed on the actual quantum environment after surgery; partial trace of that environment preserves the full target marginal. This avoids asserting that a source Casimir projection is a classical channel in an arbitrary gauge frame.

At a fixed target gauge coordinate, the right-only transfer

$$
W_R(e_a\otimes\xi)=V^R_{R,a}\xi
\tag{17}
$$

is an isometry. For every bounded left coefficient $a$ and gauge-coordinate multiplier $f$,

$$
\boxed{\qquad
W_R^*(fL_a)W_R
=I_{V_R}\otimes fL_a.
\qquad}
\tag{18}
$$

This follows from (6), even right locality, and the fact that Wilson dressing is multiplication in the conditioned gauge coordinate. It holds for arbitrary source/left/right correlations. It does not need a factorization of their state or a tensor decomposition of the odd Clifford representation.

The source isotypic dephasing acts only on that quantum environment, and tracing its singlet multiplicity is trace preserving. Summing (18) over those blocks therefore proves that the complete absorption channel leaves the entire left marginal over the classical target gauge-coordinate algebra unchanged. No diagonal approximation in the bridge variables is made before their environment trace. The left collar, including all its correlations with the retained left core, is included in this statement.

Equation (18) concerns gauge multiplication and chiral coefficients. A gauge-dependent right operator can change off-diagonal quantum gauge kernels and electric moments. Those are controlled by (16); they are not asserted to be unchanged. This distinction is essential for the shared-gauge affinity used below.

## The preceding extraction is a chiral channel

Before absorption, the inherited two-row matrix $M_Z(\theta)$ acts separately on the left and right Majorana spaces, conditioned on the same gauge coordinates. The Haar coordinate surgery is independent of either chirality. At diagonal gauge coordinates, tracing the right fermions cancels their isometric CAR action. Tracing the other output and the bridge registers leaves a normal trace-preserving channel on the original left marginal, with the fixed auxiliary left marginal and the constant Haar bridges as independent inputs.

For a fixed output block this channel only uses the input arc and collars assigned to that block and the fixed auxiliary. The output holonomy is formed from those arc holonomies; no electric derivative or complementary right measurement is required. Denote this coefficient-state channel by $\mathcal C_R$. Together with (18), the physically absorbed output has exactly

$$
\rho^{\mathrm{out}}_{L,R}=\mathcal C_R(\rho_{L,\mathrm{in}}).
\tag{19}
$$

The notation retains the classical gauge coordinate before any conditioning is discarded. It is not the channel obtained by first averaging that coordinate out of the input density.

A primary packet supported in the unchanged core is intertwined by the actual left CAR map. If $U$ is the corresponding input packet and $U_R$ its output packet, then

$$
\mathcal C_R(U\rho U^*)
=U_R\mathcal C_R(\rho)U_R^*.
\tag{20}
$$

This follows directly from the core field intertwiner, or from the multiplicative domain of the dual channel on this unitary. The odd packet is an anchored label in the field extension; physical pairing and gauge averaging are performed as in [chiral-reflection-pairing.md](chiral-reflection-pairing.md).

## One-sided canonicalization stays tangent

Let the ordinary absorbed output be a mixture of physical Hilbert–Schmidt amplitudes $Z_j(h)$, with probabilities absorbed into the amplitudes. Define

$$
R_R=\left(\sum_j Z_jZ_j^*\right)^{1/2},
\qquad
P_R=\left(\sum_j Z_j^*Z_j\right)^{1/2}.
\tag{21}
$$

Both are normalized ordinary neutral physical amplitudes. The inherited polar comparison and density-convexity theorem give

$$
q_0[R_R]+q_0[P_R]\leq2\sum_jq_0[Z_j].
\tag{22}
$$

Subtract the common finite-circle minimum $E_*(R)$ and use nonnegativity of both excesses:

$$
\boxed{\quad
h_R[R_R]\leq2\sum_jh_R[Z_j],
\qquad R_R^2=\rho^{\mathrm{out}}_{L,R}.
\quad}
\tag{23}
$$

Thus one can use the preserved left marginal alone. Averaging it with the altered right marginal is unnecessary. The aligned block construction gives a bounded excess at each large block size, and (16) adds only a bounded cost. Equation (23) therefore yields an actual neutral positive tangent family as $R\to\infty$.

Its primary diagonal is the canonical square-root pairing of precisely the channel output (19). The covariance (20) gives the lower data-processing comparison with the finite input's full classical-gauge/chiral state, while restriction to a fixed retained core gives the usual upper comparison. This supplies the absorption and canonicalization parts of the comparison, with the common gauge variable retained.

The squeeze in [canonical-joining-comparison.md](canonical-joining-comparison.md) requires channels from the same limiting coefficient state and an increasing retained-core algebra exhausting its input algebra. Proper-interval core equality alone would not exhaust a separately retained circle-holonomy variable. The continuation below now meets the requirement by constructing the proper-interval state and removing the input open coordinates by an exact Haar change of variables. Strictness still requires nonzero primary compression in the global support or a suitable faithful normal realization. Local faithfulness alone does not imply that support property.

## Proper-block order and the common input state

The energy issue can be handled without subtracting an extensive complement at fixed block size. Fix $R$ first, apply the disjoint many-output construction to an input circle $L\gg R$, and use right-only absorption in every output collar. Let $n-1$ outputs have circumference $R$, with one remainder of size between fixed multiples of $R$. Align and average the $R$-outputs, without translating their collars through the retained core. The total channel cost is $C(n-1)$ by the same disjoint-defect argument and (16), and the remainder has the inherited fixed-circle lower bound.

For a translation-invariant tangent input, its total excess is $o(L)$. At fixed $R$, $n\asymp L/(R-b)$, so

$$
\frac{o(L)}{n-1}\longrightarrow0
\qquad(L\to\infty\text{ with }R\text{ fixed}).
\tag{24}
$$

The aligned average therefore has the accepted bound

$$
\limsup_{L\to\infty}
\operatorname{Tr}\bigl(\sigma_{R,L}H_{0,R}^{\mathrm{loc}}\bigr)
\leq e_*R+C_{N,g,\ell},
\tag{25}
$$

with a constant independent of large $R$. The lower bound on the one remainder is divided by $n-1$ and disappears in this first limit. Compact-resolvent extraction at each fixed $R$ then gives a normal physical block density. Equation (23), followed by $R\to\infty$, proves tangency of its one-sided canonical amplitude. This argument controls the averaged physical block directly; it does not require the false inference that a global $o(L)$ error is uniformly bounded when one block is held fixed.

The same aligned average uses one translation-covariant coefficient-state channel when every block has the same retained anchor and path convention. Place the original circle cut outside each fixed input interval $I_R$, take $L\to\infty$ first, and use the inductive anchored left CAR algebra

$$
\mathfrak C_L=\overline{\bigcup_{I\ni o}\operatorname{CAR}_L(I)}.
\tag{26}
$$

The [coefficient-algebra construction](anchored-coefficient-algebra.md) proves that compact gauge/parity averaging gives compatible physical expectations. Actual finite-circle coefficient marginals factor into product Haar on open tree-frame coordinates and the anchored CAR state. Their limits therefore give the single state

$$
\varphi^{\mathrm{anc}}(a)=\omega\bigl(j_I P_{G\times\mathrm{parity}}(a)\bigr),
\qquad a\in\operatorname{CAR}_L(I),
\tag{27}
$$

with no original circle-holonomy coordinate adjoined. This equality follows from physical Gauss invariance and bounded local test convergence, rather than from selecting an arbitrary extension.

The [proper-block generator calculation](proper-block-extraction.md) then gives the actual coefficient homomorphism. In its path convention, with open endpoint transports $u_A,u_B$ and auxiliary arcs $V_1,V_2$, put

$$
Y_B=u_BX_B,\qquad Y_A=u_AX_AV_1,
\qquad H_{\mathrm a}=V_2V_1.
$$

The two Haar variables remain independent after this conditional change of coordinates, and the target holonomy is exactly $H_T=Y_BH_{\mathrm a}Y_A^{-1}$. Target anchored CAR pullbacks contain only the input CAR on $I_R$, fixed auxiliary CAR, and constant adjoint matrices of $Y_A,Y_B$. Thus the full target coefficient algebra has a unital CP pullback

$$
T_R:\mathfrak D_R\longrightarrow\operatorname{CAR}_L(I_R),
\qquad
\varphi_R^{\mathrm{out}}=\varphi^{\mathrm{anc}}\circ T_R,
\qquad
T_R(\iota_R(a))=a
\tag{28}
$$

on every protected core. Equations (18) and (23) retain (28) through the actual right-only absorption and one-sided canonicalization. Fixed-$R$ compactness and the aligned identity then give (28) after $L\to\infty$. Increasing the protected cores exhausts precisely (26), so no unobserved input-circle variable is missing from the same-state squeeze.

This closes the coefficient-state/channel interface of that squeeze. The separate target comparison is established in [canonical-primary-realization.md](canonical-primary-realization.md): the normal coefficient representation identifies its affinity with the gauge-conditioned physical square-root pairing. A nonzero global primary compression is still needed for strictness; it does not follow from the absorption energy estimate.
