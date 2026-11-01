# Normal source correspondence on the Haar support

Status: a normal support descent and a junction-invariant source-envelope construction, with an exact remaining tensor-support term. The faithful Haar corner removes the earlier normal-representation obstruction. Actual full source junctions preserve their induced supports and can be saturated without losing their vertical composition. For a finite family of local generated cups with the same calibrated winding character, matrix gauge descent also supplies the coherent right action. Minimal Stinespring correspondences still compose by isometric inclusions, which need not be onto. No integer module on the physical phase set is inferred from this distinction.

## Supported physical algebra

Use the support theorem of [phase-module-index.md](phase-module-index.md) and the normal maps of [phase-mass-factor.md](phase-mass-factor.md). Write

$$
A_0=\mathfrak A^{**},\qquad
B_0=\mathfrak B^{**},\qquad
s=\operatorname{supp}\Omega=\operatorname{supp}(\Omega|_{B_0})\in B_0,
\qquad
M=sA_0s,\quad N=sB_0s.
\tag{1}
$$

The physical GNS representation is faithful on \(M\). The invariant state \(\Omega\) is faithful and normal there, and the supported Haar map \(F:M\to N\subset M\) satisfies

$$
F-D_N^{-1}\operatorname{id}_M\geq_{\mathrm{CP}}0.
\tag{2}
$$

The physical fusion maps restrict to normal UCP maps \(\Psi_\lambda:M\to M\), preserving \(\Omega\), with

$$
F=\sum_\lambda w_\lambda\Psi_\lambda,
\qquad
\Psi_\lambda\leq_{\mathrm{CP}}w_\lambda^{-1}F.
\tag{3}
$$

Here \(w_\lambda>0\) are the accepted normalized fusion Haar weights. Normality, phase-projector action, and the common-coefficient phase algebra are already established in phase-mass-factor.md and are not reproved here.

The relevant support is not generally central in the full physical algebra. Its central support will be denoted

$$
e=c_{A_0}(s).
\tag{4}
$$

The distinction between \(s\) and \(e\) matters for tensor composition below.

## Induced support preserves a full junction

Let \((\pi_a,V_a,\mathcal H_a)\) be an actual source dilation of a physical cup in the representation of \(\Omega\), and let \(T_{ba}\) be a bounded full intertwiner of source representations:

$$
T_{ba}\pi_a(x)=\pi_b(x)T_{ba},
\qquad x\in\mathfrak A.
\tag{5}
$$

The source construction must supply (5) on the inherited physical test algebra, including its gauge and winding components; a current-only morphism is not enough. The full junctions in [physical-junction-module.md](physical-junction-module.md) and [neutral-source-junction.md](neutral-source-junction.md) have precisely this stronger local gauge covariance when their physical source representations are used.

Every representation has a normal extension to \(A_0\). Define

$$
p_a=\pi_a^{**}(s),
\qquad
\mathcal H_a^s=p_a\mathcal H_a.
\tag{6}
$$

The restriction \(\pi_a^{**}|_M\) is a normal unital representation on \(\mathcal H_a^s\). Extending (5) normally gives

$$
\boxed{\qquad T_{ba}p_a=p_bT_{ba}.\qquad}
\tag{7}
$$

Thus the induced source support is invariant under every actual full junction. Restrictions preserve adjoints, compositions, finite direct sums, and the isometries of actual source subobject decompositions. No equality between \(p_a\) and the input support \(s\) is required.

This proof uses source representations, not an unproved endomorphism of the global physical gauge algebra. If a common endomorphism realization \(\pi_a=\pi_\Omega\beta_a\) is available, then \(p_a=\pi_\Omega(\beta_a^{**}(s))\); that formula is a special realization of (6).

Let \(\mathcal H_s=s\mathcal H_\Omega\). Since the cup map fixes \(s\), its Stinespring isometry satisfies \(p_aV_a|_{\mathcal H_s}=V_a|_{\mathcal H_s}\). The cup-generated subspace is

$$
\mathcal K_a^0
=\overline{\pi_a(M)V_a\mathcal H_s}.
\tag{8}
$$

It need not reduce all full junctions. Instead take their simultaneous envelope

$$
\widehat{\mathcal K}_a
=\overline{\operatorname{span}}
\{T_{ab}\mathcal K_b^0:
T_{ab}\text{ is an admitted full junction}\}.
\tag{9}
$$

The admitted family is closed under composition and adjoint and contains the identities. If \(q_a\) projects onto (9), then

$$
q_a\in\pi_a(M)',
\qquad
q_bT_{ba}=T_{ba}q_a.
\tag{10}
$$

Therefore this envelope is normal and genuinely junction invariant. It removes the cyclic projection return terms for this enlarged representation; it does not assert that the original cup cyclic space was already invariant. Every original distinguished cup expectation is unchanged.

## Compatible domination by the Haar source

For a generated cup \(W=T_{ab}V_b:\mathcal H_s\to\widehat{\mathcal K}_a\), set

$$
\Theta_W(x)=W^*\pi_a(x)W.
\tag{11}
$$

Since \(T_{ab}^*T_{ab}\) commutes with \(\pi_b(M)\), one has the complete inequality

$$
\Theta_W\leq_{\mathrm{CP}}
\|T_{ab}\|^2\Psi_b
\leq_{\mathrm{CP}}C_WF.
\tag{12}
$$

For the moment (11) is regarded as a map into \(B(\mathcal H_s)\). Its membership in \(M\) is a separate right-action issue addressed below. Finite linear combinations of generated cups obey a bound of the same form, by the matrix Cauchy–Schwarz inequality.

Let \((\pi_F,V_F,\mathcal H_F)\) be the normal Haar Stinespring representation. On its algebraic core define

$$
X_W\!\left(\sum_i\pi_F(x_i)V_F\xi_i\right)
=\sum_i\pi_a(x_i)W\xi_i.
\tag{13}
$$

The complete inequality (12) gives \(\|X_W\|\leq\sqrt{C_W}\), so (13) is well defined and extends to a normal-representation intertwiner. Its range is dense in the cyclic source generated by \(W\). Most importantly, the comparison is compatible with the actual junctions:

$$
\boxed{\qquad X_{TW}=TX_W.\qquad}
\tag{14}
$$

Polar decomposition and direct-sum amplification show that (9) is quasi-contained in an amplification of the normal Haar Stinespring representation. This is a simultaneous normal construction; it is not a choice of unrelated equivalences for individual source states.

Complete domination alone does not imply that (11) takes values in \(M\). In a Hilbert-space Stinespring representation it produces a positive Radon–Nikodym operator in the commutant of the left representation. To be an \(M\)-bimodule map, that operator must also commute with the canonical right action. The latter condition is additional information.

## Matrix descent for a common winding character

There is a concrete sufficient physical construction of that information. Take finitely many actual local generated cups \(W_i=T_iV_{b_i}\) into one source, all carrying the same calibrated winding character \(\chi\). On a proper local field interval define the matrix map

$$
\Gamma(x)_{ij}=W_i^*\pi_a(x)W_j.
\tag{15}
$$

It is completely positive as a map into matrices over the ambient local input algebra. Its entries are bounded local expressions in the actual full junctions and cups. Each \(W_i\) intertwines the full current action and is parallel for the source electric connection. The same properties therefore hold for the two legs of every entry in (15).

Apply the proper-interval gauge-kernel construction of [physical-defect-adjoint.md](physical-defect-adjoint.md) at this finite matrix level. Current-valued frame transports remain in their original order; (15) acts on the local coefficient. Complete positivity is stable under this amplification. Connected gauge covariance gives the Gauss restriction, and Weyl and coroot compatibility follow from the same parallel source maps. The bounded local time-filter argument uses their actual source Hamiltonian intertwining and the inherited finite propagation estimate.

The nonliftable transition is where the common-character condition is used. For the actual winding normalizer \(W\), its two legs give

$$
\Gamma_{ij}(Wx)=\chi\,W\Gamma_{ij}(x),
\qquad
\Gamma_{ij}(xW)=\chi\,\Gamma_{ij}(x)W.
\tag{16}
$$

Hence conjugation covariance has no residual relative phase, and every entry has the same calibrated physical flux extension

$$
\widehat\Gamma_{ij}(Z^r x)
=\chi^rZ^r\widehat\Gamma_{ij}(x).
\tag{17}
$$

These are actual gauge/flux maps on the inherited separating physical test algebra. A common source reclosure can retain the finite matrix reference system, so the construction preserves all entries and their positivity on the long core. An entry is not declared physical merely because it is an operator on the input Hilbert space.

The generated cups intertwine the Haar-fixed algebra by the multiplicative-domain relation for the original cup and the full-junction relation. Consequently \(\widehat\Gamma\) is \(\mathfrak B\)-bimodular. Its normal bidual extension obeys

$$
\widehat\Gamma^{**}(sxs)
=(s\otimes I)\widehat\Gamma^{**}(x)(s\otimes I).
\tag{18}
$$

It therefore descends to a normal CP map \(M\to M_r(M)\). In particular all cross Grams in (15) are \(M\)-valued on the supported physical representation.

This argument applies separately to each common-character family and its junction closure. If two characters differ, the two factors in (16) differ. A charged linking algebra or an explicitly retained input-sector record is then required; unrestricted cross entries are not automatically physical observables.

## Coherent right action

The exact criterion is the matrix-valued conclusion just obtained. Suppose a generating family \(W_i\) in (9) satisfies

$$
W_i^*\pi_a(x)W_j\in M
\qquad(x\in M).
\tag{19}
$$

For \(y'\in M'\) in the standard representation on \(\mathcal H_s\), define

$$
\rho_a(y')\left(\sum_i\pi_a(x_i)W_i\xi_i\right)
=\sum_i\pi_a(x_i)W_i y'\xi_i.
\tag{20}
$$

The Gram matrix with entries \(W_i^*\pi_a(x_i^*x_j)W_j\) lies in a matrix algebra over \(M\), and hence commutes with the diagonal action of \(y'\). This proves that (20) is well defined with norm at most \(\|y'\|\). It extends to a normal representation of \(M'\), commuting with the left representation of \(M\). Thus the supported envelope is a normal correspondence.

Because the generating family is closed under the full junctions, (20) also gives

$$
T_{ba}\rho_a(y')=\rho_b(y')T_{ba}.
\tag{21}
$$

The right actions and junctions are therefore coherent, rather than independently chosen on separate minimal dilations. For the common-character local families in the preceding section, (19) is supplied by physical matrix descent. For an abstract CP-dominated source with no such matrix realization, (19) must remain an explicit premise.

## Energy of the generated envelope

The [vacuum-induction theorem](vacuum-induction.md) proves that the faithful supported physical corner is time-static:

$$
\alpha_t|_M=\operatorname{id},
\qquad
U_\Omega(t)|_{\mathcal H_s}=I.
\tag{22}
$$

For an actual source dynamics satisfying

$$
U_a(t)\pi_a(m)U_a(t)^*=\pi_a(\alpha_t(m)),
\qquad
U_a(t)T_{ab}=T_{ab}U_b(t),
\qquad
U_b(t)V_b=V_bU_\Omega(t),
\tag{23}
$$

every generator of (9) is time invariant. Hence

$$
\boxed{\qquad
\widehat{\mathcal K}_a\subseteq\ker H_a.
\qquad}
\tag{24}
$$

The covariance condition in (23) concerns the actual represented physical test algebra, not only formal commutation with currents. The source-field covariance and full Hamiltonian intertwining are the inputs needed to apply it. Equation (24) is restricted to the explicitly generated envelope. It neither puts every vector of \(p_a\mathcal H_a\) at zero energy nor proves that spatial translations act trivially. No zero-momentum or phase-exhaustion statement follows from (22) alone.

## Minimal correspondence and its tensor return

For a normal CP map \(\Psi:M\to M\), let \(\mathcal F_\Psi\) be the selfdual completion of \(M\odot M\) with

$$
\langle a\otimes b,c\otimes d\rangle
=b^*\Psi(a^*c)d,
\qquad
\xi_\Psi=1\otimes1.
\tag{25}
$$

If \(\Psi\leq_{\mathrm{CP}}CF\), the algebraic identity extends to a bounded bimodule map \(J:\mathcal F_F\to\mathcal F_\Psi\). Its positive operator \(J^*J\) lies in the correspondence endomorphism algebra, and polar decomposition realizes \(\mathcal F_\Psi\) as a normal subcorrespondence of \(\mathcal F_F\). The decomposition (3) gives a positive-operator-valued resolution of the identity in that endomorphism algebra, not necessarily orthogonal projections.

Composition has a canonical isometry

$$
U_{\Psi,\Theta}:\mathcal F_{\Psi\circ\Theta}
\longrightarrow\mathcal F_\Theta\bar\otimes_M\mathcal F_\Psi,
\qquad
a\xi_{\Psi\Theta}b\longmapsto
a\xi_\Theta\otimes\xi_\Psi b.
\tag{26}
$$

These isometries are associative on the distinguished vectors; their adjoints are the coherent coisometries of the GNS subproduct construction. This is the normal correspondence construction of [Shalit–Solel, Theorem 3.2](https://arxiv.org/pdf/0901.1422). Surjectivity is an additional condition.

Its failure is exact for every proper faithful expectation, including a finite-index one. With \(F^2=F\), the tensor correspondence has triples with inner product

$$
\langle a\otimes b\otimes c,
a'\otimes b'\otimes c'\rangle
=c^*F\!\left(b^*F(a^*a')b'\right)c'.
\tag{27}
$$

The comparison and its adjoint are

$$
U(a\otimes c)=a\otimes1\otimes c,
\qquad
U^*(a\otimes b\otimes c)=a\otimes F(b)c.
\tag{28}
$$

For any nonzero \(x\in\ker F\),

$$
\boxed{\quad
1\otimes x\otimes1\perp\operatorname{ran}U,
\qquad
\langle1\otimes x\otimes1,
1\otimes x\otimes1\rangle=F(x^*x)>0.
\quad}
\tag{29}
$$

Thus faithful support and finite complete index do not turn minimal composition into full tensor composition. For a fusion sum, its minimal correspondence likewise occupies the cyclic subcorrespondence generated by \(\bigoplus_i\sqrt{c_i}\xi_i\) inside the direct sum of the summand correspondences. Repeated identical summands can contribute only their weighted diagonal there, so their integer multiplicity is not recovered from the CP-map identity.

One can retain all full tensor products and subobjects instead. This gives an associative normal correspondence category. Finite index supplies conjugates in the normal correspondence framework without a factor assumption; the corresponding properly infinite endomorphism statement and index-preserving stabilization are in [Giorgetti, Remark 5.1 and Theorem 6.6](https://arxiv.org/html/2111.04488). That positive construction does not identify its extra tensor directions with the prescribed finite categorical source system or make its tensor unit simple.

## An explicit support return for an endomorphism realization

The remaining kernel issue can be written more concretely when full sources actually have a common normal endomorphism realization on \(A_0\). This is an additional realization hypothesis in this section; the punctured matter endomorphism alone is not a proof of it for the full physical gauge algebra.

For such a source \(\beta\), define the selfdual normal \(M\)-correspondence

$$
\mathcal X_\beta=\beta(s)A_0s,
\qquad
m\cdot x=\beta(m)x,
\qquad
\langle x,y\rangle=x^*y.
\tag{30}
$$

A cup \(v_\beta\) gives \(\xi_\beta=v_\beta s\), and full junctions act by left multiplication. Tensor composition has the balanced isometry

$$
U_{\beta,\gamma}:\mathcal X_\beta\bar\otimes_M\mathcal X_\gamma
\longrightarrow\mathcal X_{\gamma\beta},
\qquad
x\otimes y\longmapsto\gamma(x)y.
\tag{31}
$$

Since \(s\) has central support \(e\), the weakly closed right ideal generated by \(\gamma(A_0)\gamma(s)\) is \(\gamma(e)A_0\). Consequently

$$
\operatorname{ran}U_{\beta,\gamma}
=\gamma\beta(s)\gamma(e)A_0s.
\tag{32}
$$

The factors \(\gamma\beta(s)\) and \(\gamma(e)\) commute because \(e\) is central. The effective complement projection is therefore

$$
\boxed{\qquad
R_{\beta,\gamma}
=e\,\gamma\beta(s)(1-\gamma(e))
=e\,\gamma\bigl((1-e)\beta(s)\bigr).
\qquad}
\tag{33}
$$

It describes a source excursion outside the input representation's central support followed by a return. A sufficient condition eliminating it for every \(\beta\) is \(e\leq\gamma(e)\), namely preservation of the physical representation kernel by the full \(\gamma\) source.

The comparisons (31) are natural for tensor-factor junctions and associate exactly, by multiplication of the underlying elements. They therefore give a coherent isometric tensor realization already. Promoting this to unitary tensor comparisons requires (33) to vanish. Arbitrary junctions of total words need not reduce the intermediate projection \(\gamma(e)\), even though they preserve the total induced support \(\gamma\beta(s)\).

The composite distinguished cup is \(\gamma(v_\beta)v_\gamma s\) and is annihilated by (33). Thus CP bounds on all compressed cup maps cannot detect this complement. Adding a redundant full-source summand also changes neither the compressed map nor its complete domination bound. Support invariance of the full tensor source is stronger than invariance of its cup-generated normal representation.

## Consequence for phase multiplicity

The normal source issue can now be separated into precise parts. The supported physical maps, normal minimal correspondences, and induced-support junction restrictions exist. The junction-saturated envelope has exact vertical products, and common-character physical matrix descent supplies its coherent right action. Under the actual source covariance, that explicitly generated envelope is at zero energy.

Two further identifications remain before extracting an integer module on physical phases: the full categorical tensor/source relations must survive the relevant support returns, and the resulting correspondence objects must decompose with the required finite multiplicities over the actual phase representations. The normal tensor envelope by itself supplies neither identification. In particular, no factoriality, zero-momentum exhaustion, or unitary tensor comparison is concealed in the established CP index bound.
