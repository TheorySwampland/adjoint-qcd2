# Sewing the quadratic enhancement across regular gauges

Status: a deterministic gauge-covariance and finite-cover sewing theorem for the quadratic fermion enhancement, followed by an ordinary torus amplitude construction using the coupled atlas and seam enhancement. Independently mollified regular representatives related by a regular rough gauge have the same ordinary renormalized fermion amplitude. Compatible local Coulomb approximants patch without a new divergent counterterm, retaining the finite correction. The final quantitative-stratum argument gives weak-area amplitude convergence in finite \(L^p\) under the fixed continuum torus law, including the finite source networks covered by the local variation theorem. Canonical finite-cutoff law and temporal-scalar identification, removal of the weak-area restriction, and full source-network rotation remain separate.

## Regular transition functions

Work first on a fixed flat torus and its fixed ordinary NSNS adjoint bundle. Let \(0<\kappa<1/3\), and suppose two regular distributional connections satisfy

$$
B_i,B_j\in C^{-\kappa},
\qquad
B_i=hB_jh^{-1}-(\mathrm dh)h^{-1}.
\tag{1}
$$

Initially it is sufficient that \(h\in C^\alpha\) for \(\kappa<\alpha<1-\kappa\), so the products in

$$
\mathrm dh=hB_j-B_i h
\tag{2}
$$

are defined. The right side belongs to \(C^{-\kappa}\), which implies

$$
h\in C^{1-\kappa}.
\tag{3}
$$

This is an interior statement on an overlap, not an assertion about a trace of a two-dimensional distribution on an edge. It therefore applies to actual overlap charts; opposite edges of a cut square alone do not provide its hypotheses.

The bound can be made polynomial in the connection norms. Compactness of the group gives a fixed \(L^\infty\) bound. Interpolation gives

$$
\|h\|_{C^\alpha}
\leq C\|h\|_{C^{1-\kappa}}^\theta,
\qquad \theta=\frac\alpha{1-\kappa}<1.
$$

Using (2) and absorbing the lower power proves, on nested protected overlaps,

$$
\|h\|_{C^{1-\kappa}}
\leq C\bigl(1+\|B_i\|_{C^{-\kappa}}
+\|B_j\|_{C^{-\kappa}}\bigr)^{1/(1-\theta)}.
\tag{4}
$$

For coupled smooth approximants, subtraction of (2) proves \(C^{1-\kappa}\) convergence with the existing rate whenever the two connections converge in \(C^{-\kappa}\) and the transitions converge in a slightly stronger-than-\(C^\kappa\) topology. Constants retain the protected overlap and the rough-norm stratum.

## The finite quadratic gauge variation

Let \(P_T\) be the transverse projector on matrix-valued one-forms, including whatever finite harmonic convention is fixed. In particular it annihilates exact derivatives of single-valued matrix functions. Write the free polarization as

$$
\Pi=c_{\rm pol}P_T\otimes I_{\rm col}+\Pi_{-1},
\qquad
Q(B)=\frac12\langle B,\Pi B\rangle,
\tag{5}
$$

where \(\Pi_{-1}\) has order at most \(-1\). Smooth spin, geometry and fixed flat-holonomy corrections are retained in that lower-order term. The statement applies whenever this is the supplied polarization decomposition; a new source representation is not assigned one without its current calculation.

Put \(O=\operatorname{Ad}_h\), and \(a_h=(\mathrm dh)h^{-1}\). For smooth fields,

$$
P_T B^h=O P_TB+R_h(B),
\qquad
R_h(B)=[P_T,O]B-P_Ta_h.
\tag{6}
$$

The apparently rough derivative term is also a commutator. Since \(P_T\mathrm dh=0\), with \(M_{h^{-1}}\) denoting multiplication on the appropriate matrix side,

$$
P_Ta_h=[P_T,M_{h^{-1}}]\mathrm dh.
\tag{7}
$$

Both terms on the right of (6) therefore lie in \(C^{1-2\kappa}\). This uses the commutator estimate from [rough-gauge-quadratic.md](rough-gauge-quadratic.md), with coefficient regularity \(1-\kappa\) and field regularity \(-\kappa\). In particular

$$
R_h(B)\in C^{1-2\kappa},
\qquad
1-2\kappa>\kappa.
\tag{8}
$$

The critical norm in (5) cancels because \(O\) is pointwise orthogonal. Hence the smooth identity

$$
\begin{aligned}
Q(B^h)-Q(B)
={}&c_{\rm pol}\langle O P_TB,R_h(B)\rangle
+\frac{c_{\rm pol}}2\|R_h(B)\|_2^2\\
&+\frac12\langle B^h,\Pi_{-1}B^h\rangle
-\frac12\langle B,\Pi_{-1}B\rangle
\end{aligned}
\tag{9}
$$

extends to a continuous finite functional

$$
\mathcal G(B,h)
\quad\text{on}\quad
C^{-\kappa}\times C^{1-\kappa}.
\tag{10}
$$

The first pairing is defined because \(1-3\kappa>0\); the lower-order terms require only \(1-2\kappa>0\). The bound and difference bound are polynomial in the indicated norms. No independent Wick product of \(\mathrm dh\) is introduced.

The correction also has the exact finite cocycle property. With the convention \((B^h)^k=B^{kh}\), approximation of the smooth identity gives

$$
\mathcal G(B,kh)
=\mathcal G(B,h)+\mathcal G(B^h,k).
\tag{10a}
$$

Thus changes among three compatible regular frames do not leave an unrecorded scalar at a triple overlap. This is an identity for the quadratic correction; the opposite transformation of the regularized determinant supplies the invariant full amplitude below.

The localized version is equally useful. For a smooth scalar cutoff \(\chi\),

$$
P_T(\chi\,\mathrm dh)
=-P_T((\mathrm d\chi)h),
\tag{11}
$$

so the additional cutoff term has positive regularity. Equations (6)–(10), with this term retained, define a finite continuous local correction

$$
\mathcal G_\chi(B,h)
=Q(\chi B^h)-Q(\chi B).
\tag{12}
$$

The notation means the extended difference, not separately defined unsubtracted quadratics. The cutoff need only be supported in a genuine overlap where (1) holds.

## Independent mollifiers commute with regular gauge action

There is a stronger consequence than covariance for a deliberately transported approximation. Let \(M_\varepsilon\) be a smooth convolution mollifier, \(B_\varepsilon=M_\varepsilon B\), and choose a smooth group-valued approximation

$$
h_\varepsilon=\pi_G(M_\varepsilon h),
\tag{13}
$$

where \(\pi_G\) is a smooth tubular nearest-point projection near the compact matrix group. It is defined for all sufficiently small \(\varepsilon\). The approximation is single-valued whenever \(h\) is, and is homotopic to \(h\) through nearby maps.

For \(a\in C^u\), \(b\in C^v\), \(0<u<1\), \(v<0\), \(u+v>0\), the mollifier covariance

$$
M_\varepsilon(ab)
-(M_\varepsilon a)(M_\varepsilon b)
\tag{14}
$$

is uniformly bounded in \(C^{u+v}\) and tends to zero in every strictly weaker Hölder–Besov topology. The usual dyadic proof separates low–high terms, where the difference of the coefficient contributes \(2^{-uj}\), from comparable-frequency terms, where the product has regularity \(u+v\). The same proof gives a positive power rate after any fixed loss of regularity.

The nonlinear projection in (13) has a quadratic error: because \(h(x)\in G\), Taylor expansion of \(\pi_G\) around the local value of \(h\) cancels the first-order mollifier fluctuation. Its error before one derivative is bounded at the scale of two \(C^{1-\kappa}\) increments. Consequently

$$
h_\varepsilon-M_\varepsilon h
\longrightarrow0
\quad\text{in }C^s\quad(s<2-2\kappa),
\tag{15}
$$

with the corresponding scale-dependent bound when \(s>1-\kappa\). Differentiating loses one power, as required below. Equivalently, (15) follows by applying the smooth-composition commutator estimate to \(\pi_G\), whose restriction to the group is the identity.

Apply (14) to the products in \(hBh^{-1}\) and \((\mathrm dh)h^{-1}\), and use (15) for the projection correction. For every

$$
\kappa<r<1-2\kappa,
$$

one obtains

$$
\boxed{\quad
(B_\varepsilon)^{h_\varepsilon}
-M_\varepsilon(B^h)
\longrightarrow0\quad\text{in }C^r,
\quad}
\tag{16}
$$

with a positive mollifier rate after retaining a small regularity margin in the input exponents. The commutator estimate retains the derivative in the Maurer–Cartan term. A mere \(C^{-\kappa}\) error would not suffice here.

Both connections in (16) are uniformly \(C^{-\kappa}\), while their difference has regularity greater than \(\kappa\). Polarization of (5) therefore gives

$$
Q((B_\varepsilon)^{h_\varepsilon})
-Q(M_\varepsilon(B^h))\longrightarrow0.
\tag{17}
$$

Thus, if \(Q(B_\varepsilon)-c_\varepsilon\) has an enhanced limit, then the independently mollified transformed connection has the same counterterm and

$$
\boxed{\quad
Q(M_\varepsilon(B^h))-c_\varepsilon
\longrightarrow\widehat Q(B)+\mathcal G(B,h).
\quad}
\tag{18}
$$

This proves the needed critical normalization covariance within the regular rough orbit. It is stronger than norm-resolvent covariance alone.

## Ordinary amplitude covariance through zeros

The smooth vectorlike determinant is exactly gauge invariant for the fixed global bundle and compatible spin boundary data. Combining that identity with (17)–(18), the Schatten-three continuity in [rough-dirac-domain.md](rough-dirac-domain.md), and the smooth identity

$$
\mathcal D_{\rm sm}(B)
=\det{}_3(1+K(B))e^{-Q(B)}
$$

proves

$$
\boxed{\qquad
\widehat{\mathcal D}(B^h)=\widehat{\mathcal D}(B).
\qquad}
\tag{19}
$$

No logarithm or division by the amplitude is used, so (19) includes determinant zeros. The same statement holds for finite unnormalized complex fermion minors after transforming their insertion sections.

For the ordinary NSNS adjoint-Majorana amplitude, [massless-pfaffian-orientation.md](massless-pfaffian-orientation.md) identifies the canonical nonnegative square root through zeros. Thus (19) also identifies the ordinary Majorana amplitude in that fixed setting. Nonliftable center-twisted gauge changes, changed spin structures, and general full-field source lines retain their separate orientation and gluing data.

Equation (19) compares independently mollified regular representatives whose enhanced limit exists in one gauge. It does not directly compare a rough axial field, which is outside \(C^{-\kappa}\), to its regular representative. That comparison uses the actual compatible approximants and local enhancement below.

## Quadratic localization and a compatible finite atlas

Suppose actual smooth approximants of one connection are given in a finite open cover by local Coulomb representatives \(B_{i,\varepsilon}\) and exact transition cocycles. Assume their regular limits and transitions satisfy the hypotheses of [rough-dirac-patching.md](rough-dirac-patching.md). That theorem assembles them into one global regular connection \(B_\varepsilon\to B\), using principal-group bundle isomorphisms. On each protected chart let

$$
B_\varepsilon=(B_{i,\varepsilon})^{h_{i,\varepsilon}},
\qquad
h_{i,\varepsilon}\longrightarrow h_i
\quad\text{in }C^{1-\kappa}.
\tag{20}
$$

Choose real smooth cutoffs \(\chi_i\) subordinate to those protected charts, with \(\sum_i\chi_i^2=1\). The exact quadratic localization identity is

$$
\boxed{\quad
Q(B_\varepsilon)
-\sum_i Q(\chi_i B_\varepsilon)
=-\frac14\sum_i
\langle B_\varepsilon,
[\chi_i,[\Pi,\chi_i]]B_\varepsilon\rangle.
\quad}
\tag{21}
$$

Indeed \([\chi,[\Pi,\chi]]=2\chi\Pi\chi-\chi^2\Pi-\Pi\chi^2\). The double commutator has order \(-2\), so the right side converges continuously for \(B_\varepsilon\to B\) in \(C^{-\kappa}\). It is an explicit finite correction, not another divergent scalar.

Use (12) on each overlap between the global and local gauges. The local enhancement theorem in [rough-gauge-quadratic.md](rough-gauge-quadratic.md) gives

$$
Q(\chi_i B_{i,\varepsilon})-c_{i,\varepsilon}
\longrightarrow \widehat Q_i.
$$

Equations (12), (20), and (21) then prove

$$
\boxed{\quad
Q(B_\varepsilon)-\sum_i c_{i,\varepsilon}
\longrightarrow
\sum_i\bigl[\widehat Q_i+\mathcal G_{\chi_i}(B_i,h_i)\bigr]
-\frac14\sum_i\langle B,[\chi_i,[\Pi,\chi_i]]B\rangle.
\quad}
\tag{22}
$$

This is a global quadratic-enhancement formula for a supplied compatible atlas on the actual common approximants. The higher determinant contribution is already one global \(\det_3\), not a product of separate local determinants. All mixed cycles of degree at least three are controlled by the global Schatten-three convergence. Thus no boundary determinant formula is needed, and no divergent term has been assigned to a seam.

The local counterterms in (22) have the universal logarithmic coefficient weighted by \(\chi_i^2\). Their sum therefore has the full geometric coefficient. Its finite comparison with a prescribed canonical scalar is still an actual covariance-trace calculation. On a fixed cover, if the localized covariance sum and the chosen reference covariance have the same order \(-2\) symbol and their difference has order strictly below \(-2\), that difference is trace class and the finite correction is

$$
\frac12\operatorname{Tr}
\left[\Pi\left(\sum_i\chi_i C_i\chi_i-C_{\rm ref}\right)\right],
\tag{23}
$$

with the corresponding convergent cutoff expression understood. Cover changes and bounded-stratum choices must retain this finite term rather than redefining the physical scalar silently.

## A finite family of rotated Gaussian pieces

The quadratic argument also covers a seam represented by a finite family of independently supported curvature noises. Suppose on one protected chart

$$
B_\varepsilon
=\sum_{a=1}^m O_{a,\varepsilon}\zeta_{a,\varepsilon}
+R_\varepsilon,
\tag{24}
$$

where each \(O_{a,\varepsilon}\) is a color-orthogonal \(C^\alpha\) coefficient, \(\alpha>2\kappa\), and \(R_\varepsilon\) converges in some \(C^r\), \(r>\kappa\). The \(\zeta_{a,\varepsilon}\) are linear Gaussian transforms of *independent noise pieces*, with the same order \(-1\) kernel bounds and positive approximation rates as in the local theorem. Their coefficients may depend on all noise pieces. Independence is used only to define the Gaussian cross enhancement before multiplying by those coefficients.

The diagonal terms of (24) have the previously proved subtraction. For \(a\ne b\), commute the order-zero polarization past the second rotation:

$$
\langle O_a Z_a,\Pi O_bZ_b\rangle
=\langle Z_a,O_a^TO_b\Pi Z_b\rangle
+\langle Z_a,O_a^T[\Pi,O_b]Z_b\rangle,
\qquad Z_a=\chi\zeta_a.
\tag{25}
$$

The second term is a continuous pairing by the same positive-regularity gain as before. In the first term, the componentwise Gaussian bilinear

$$
\mathcal Z_{ab}=Z_a\,\Pi Z_b
\tag{26}
$$

is defined by its coupled smooth approximation. It has no deterministic contraction because the two noise pieces are independent. It converges in every finite \(L^p(C^{-\delta})\), for every sufficiently small \(\delta>0\), with a positive cutoff rate after a regularity loss. To see this directly, the covariance kernels of \(Z_a\) and \(\Pi Z_b\) are bounded by a constant times \(1+|\log|x-y||\); their product bounds the covariance of (26) by a squared logarithm. The second-chaos estimate for smooth test functions, followed by the usual dyadic Gaussian estimate, gives the claimed negative Hölder regularity. The same calculation for mollifier differences gives the rate.

This argument remains valid when the independent original white noises are restricted to disjoint strips or quadrants. The order \(-1\) kernels have the same logarithmic covariance bound after integration over such a subset. One must restrict the noises first and then mollify each piece; restricting a common already-mollified noise would not give independence at the cutoff.

Multiplication of \(\mathcal Z_{ab}\) by the coupled random coefficient \(O_a^TO_b\in C^\alpha\) is a pathwise continuous product for \(\delta<\alpha\). No independence between that coefficient and (26) is required. Hence (24) has the quadratic enhancement

$$
\boxed{\quad
Q(\chi B_\varepsilon)
-\sum_{a=1}^m
\mathbb E Q(\chi\zeta_{a,\varepsilon})
\quad\text{convergent under the stated coupled bounds}.
\quad}
\tag{27}
$$

If the original independent noises partition one white curvature field, the sum of their covariances is the full covariance. The sum of counterterms in (27) is therefore exactly the full Gaussian reference for that chart. There is no new divergent cross term at the artificial partition.

Equation (27) is an analytic conclusion from the representation (24), not a claim that rough-additive convergence alone supplies it. For a seam constructed by an edge rough differential equation, a stochastic commutator estimate must establish the positive remainder and the coupled cutoff rates in (24).

## What is supplied and what remains global

For the CKM construction on a rectangle, the regular global gauge and its compatible local Coulomb charts are built from the same axial rough additive function. Its definition of axial gauge only requires the vanishing second component; restrictions to translated small squares do not require a new random gauge resetting the bottom edge. The local linear fields in the enhancement therefore remain linear transforms of the same original curvature noise. Equations (20)–(22) apply to those charts wherever a fixed compatible global elliptic fermion realization is supplied.

A fixed color-blind local fermion boundary condition is transported by a smooth gauge at each cutoff. A torus trace instead needs genuine seam-crossing charts, or an equivalent controlled boundary-gluing construction. The unit-square theorem does not provide that additional atlas merely by identifying its edges. In particular, no classical boundary trace of a \(C^{-\kappa}\) field was used to manufacture transitions.

The subsequent [coupled torus atlas](torus-axial-atlas.md) supplies the ordinary torus geometric input on one probability space. Its endpoint repair keeps the sampled boundary holonomies fixed; its seam construction uses the same white-curvature driver. The [Brownian rotation commutator](brownian-rotation-commutator.md) and [seam quadratic enhancement](seam-quadratic-enhancement.md) establish (24) for those seam and corner approximants, including the finite anticipating and repair drifts. Thus the critical seam enhancement is now proved for this chosen approximation, rather than inferred from rough-additive convergence.

On each bounded-stratum finite cover, the diagonal Gaussian covariance sum has the same order \(-2\) symbol as a fixed full-torus transverse Gaussian reference. Artificial strip indicators cancel in that sum because their independent noises partition the original white field. Smooth localization and Green-kernel changes therefore leave a covariance difference of order at most \(-3\). Equation (23) supplies its finite trace limit. Retaining that limit converts (22) from the sum of local subtractions to one fixed deterministic full-torus reference subtraction \(c_{{\rm ref},\varepsilon}\). No random finite atlas term is discarded during this conversion.

Consequently, for the coupled global smooth approximants \(A_\varepsilon\) of torus-axial-atlas.md, the ordinary complex amplitude has the probability limit

$$
\boxed{\qquad
e^{c_{{\rm ref},\varepsilon}}
\mathcal D_{\rm sm}(A_\varepsilon)
\longrightarrow
\det{}_3(1+K(B))\,e^{-\widehat Q_{\rm ref}(B)}.
\qquad}
\tag{28}
$$

Here \(Q\) and \(c_{\rm ref}\) use the complex Dirac convention; the ordinary Majorana normalization is its half. The positive canonical square root gives the corresponding ordinary NSNS Majorana probability limit. Smooth gauge invariance at every cutoff transfers the global regular-gauge calculation to the actual common axial approximation. The secondary smoothing is chosen in the atlas construction to make its renormalized amplitude error vanish pointwise, in addition to its geometric error. Determinant zeros remain included.

The reference in (28) is an explicitly specified elliptic Gaussian subtraction. Its finite comparison with the stipulated canonical temporal scalar remains an actual calculation, not a choice made by matching only the logarithmic coefficient. Likewise, the approximants are sampled under the fixed continuum torus law and use its endpoint repair; they are not declared to have the canonical finite-cutoff law. The following quantitative continuation proves uniform integrability in a weak-area regime for that fixed law. It does not establish the canonical joint-limit identification or rotate a full-field source network.

## Polynomial cutoff stratum

Fix strict regularity margins throughout the local construction: choose \(\alpha<1/2\) for the axial rough additive functions, a smaller rotation exponent, and \(\kappa>0\) so that every positive remainder and commutator has regularity strictly greater than \(\kappa\). All the finitely many endpoint, seam, Gaussian-product and rough-additive estimates may then use one positive cutoff exponent \(\eta\), after decreasing it. Increasing the moment used in Kolmogorov's theorem preserves this fixed exponent; only the constant depends on the desired finite moment.

There is a nonnegative random control \(\mathscr K\geq1\) such that

$$
\mathbb E_\mu\mathscr K^p<\infty
\quad\text{for every finite }p,
\tag{29}
$$

and \(\mathscr K\) controls the norms and the \(\varepsilon^{-\eta}\)-weighted consecutive dyadic increments of the finitely many axial/seam rough additive functions, edge rotations, positive remainders, and Gaussian quadratic enhancements before the local Coulomb selection. Here \(\mu\) is the *fixed continuum torus law* of torus-axial-atlas.md.

There is a reason this control need not inherit an exponential constant from a generic rough differential equation estimate. For a seam first level, the compact-group rotation is an isometry and the strip integral has a deterministic white-noise covariance. The BDG estimate gives its moments with the same line-length and symmetric-difference-area powers as the unrotated strip. For its smooth approximation, the divergence formula uses the bounded rotation and its Malliavin insertion. That insertion is a product of isometries and a fixed Lie-algebra matrix; its Cameron–Martin norm is bounded by a fixed constant. Two-level seam integrals use the corresponding double-divergence formula and at most two such insertions. Their contractions are the canonical Stratonovich terms and the finite drifts retained in brownian-rotation-commutator.md. Thus their Gaussian Sobolev bounds have the same strip-area powers and finite constants \(C_p\), uniformly in the cutoff. Mollifier differences and the Hölder interpolation used there give one positive rate after the fixed regularity loss. The fixed initial holonomies are kept as bounded color matrices rather than differentiated.

Applying the rough-additive Kolmogorov estimate to these first and second levels gives the claimed moment and rate bounds. The dyadic supremum in \(\mathscr K\) can be dominated by the sum of increments weighted with a slightly smaller exponent than their estimate; that geometric sum is finite in every \(L^p\). The endpoint repair has the same property because its parameter is bounded by the holonomy approximation error. Its added transverse curvature term has positive regularity. Finally the torus weight \(f(C)\) lies in \(L^2\) under the white reference law, as proved in torus-axial-atlas.md, so Cauchy–Schwarz transfers all these moments to \(\mu\). These steps use the explicit compact-group insertion estimates, not only unspecified bounded-stratum continuity of an RDE solution map.

On \(\{\mathscr K\leq R\}\), use one deterministic grid of local squares with side

$$
\sigma_R=cR^{-b},
\tag{30}
$$

where \(b\) is chosen large enough that every rescaled axial rough-additive norm lies below the fixed small-data Coulomb threshold. The scaling estimate in the accepted CKM construction allows \(b\geq1/\alpha\), enlarged if \(\mathscr K\) contains a fixed polynomial norm conversion. The number of squares and every fixed-order cutoff derivative are polynomial in \(R\). The local model is now in one fixed bounded small-data set, so its solution and coefficient maps have fixed Lipschitz constants before rescaling. Rescaling back contributes only powers of \(\sigma_R^{-1}\). The resulting local connections, rotations, positive remainders and their cutoff differences therefore have polynomial \(R\) bounds. This is the quantitative content of CKM Theorem 6.5 together with its local proof, not an arbitrary choice of a random cover.

The regular transition bootstrap (2)–(4) is polynomial as well. For consecutive cutoffs \(\varepsilon,\varepsilon/2\), the same grid and protected cutoffs can consequently be used, with transition difference bounded by

$$
C R^D\varepsilon^\eta
\tag{31}
$$

for one finite \(D\). When this is smaller than the fixed group injectivity threshold, the Karcher-mean construction in rough-dirac-patching.md identifies the two cocycles by maps \(k_i\) with

$$
\|k_i-I\|_{C^{1-\kappa}}
\leq C R^{D'}\varepsilon^\eta.
\tag{32}
$$

The implicit function defining that mean is used only in a fixed near-identity neighborhood, so its constants are uniform. Pulling the second endpoint back by these maps gives two connections on the *first endpoint's fixed bundle*, with local difference bounded by a polynomial in \(R\) times \(\varepsilon^\eta\). No moment of a globally selected trivializing frame is used.

## Interpolation in one fixed bundle

Interpolate the two connections linearly after (32). Their transition functions are now independent of the interpolation parameter. Hence each local derivative transforms homogeneously on an overlap and represents the same global variation. The rough norms and the local variation norm have polynomial \(R\) bounds.

The quadratic estimate must control that interpolation, not merely its endpoints. Polarization gives exactly

$$
Q(B_s)=(1-s)Q(B_0)+sQ(B_1)
-s(1-s)Q(B_1-B_0).
\tag{33}
$$

Use the coupled Gaussian cross enhancements from (25)–(27) to expand the last term. The leading Gaussian difference has its own deterministic covariance trace; its centered quadratic has a positive dyadic cutoff rate. A difference of the two rotation coefficients is bounded by \(R^{D'}\varepsilon^\eta\). Terms containing that difference and a diagonal Gaussian contraction have at most a logarithmic cutoff factor, so they retain a positive power rate after decreasing \(\eta\). Mixed remainder terms and the finite gauge/localization corrections are continuous with polynomial constants. This proves the required total-variation estimate along \(0\leq s\leq1\) for the centered quadratic, of the form

$$
\left\|1_{\{\mathscr K\leq R\}}
\int_0^1|\dot q_s|\,ds\right\|_p
\leq C_pR^M\varepsilon^\eta.
\tag{34}
$$

The centering in (34) uses the covariance of the actual Gaussian interpolation in one fixed full-torus reference. Its scalar satisfies

$$
c_s\leq a\log(\varepsilon^{-1})+C
\tag{35}
$$

uniformly in \(s\), with \(C\) independent of \(R\). The polynomial finite atlas terms from (22)–(23) stay inside \(q_s\). Moving such a term into the exponent in (35) would spoil the following argument and is not done. For dyadic-comparable cutoffs, the Gaussian difference covariance has a bounded mean, so using the interpolated covariance rather than a linear endpoint centering changes only the finite term in (35).

For a fixed finite neutral source network covered by [local-source-amplitude.md](local-source-amplitude.md), its local variation estimate applies in these fixed-bundle charts. Insert \(\sum_i\chi_i^2=1\) in the global current variation and retain the lower-order localization and finite gauge-cocycle terms. The local parametrix constants depend polynomially on the inverse patch separation, hence polynomially on \(R\). The represented full source and its actual seam are retained. Pure gauge variations annihilate the complete smooth amplitude; the quadratic and remainder pieces cancel together, rather than being separately discarded.

The source's global smooth-history envelope is independent of the gauge and of this chart cover. Equations (31)–(35) and the local variation bound therefore give, for the same prescribed normalization,

$$
\left\|1_{\{\mathscr K\leq R\}}
(W_{\varepsilon/2}^{\mathcal N}-W_\varepsilon^{\mathcal N})
\right\|_p
\leq C_{p,\mathcal N}R^M
\varepsilon^{\eta-a}.
\tag{36}
$$

Secondary smoothing can be chosen to preserve this conclusion. At a fixed primary cutoff the intermediate connection is piecewise smooth and bounded; smoothing in a fixed bundle frame converges in finite \(L^q\) and in the relevant local current form domains. The finite-cutoff source variation estimate makes each fixed source amplitude continuous under that smoothing. For any fixed finite collection of networks choose its common secondary scale so that every renormalized amplitude error is at most \(\varepsilon^2\), in addition to the already imposed geometric error. This is a pointwise error requirement, not a moment assumption on that scale. Enlarging the finite collection leaves the same limits by the comparison estimate.

## Removing the cutoff stratum in weak area

The remaining summation is elementary but records the quantitative restriction. The smooth source envelope and (35) give

$$
|W_\varepsilon^{\mathcal N}|
\leq C_{\mathcal N}\varepsilon^{-a}.
\tag{37}
$$

Assume the weak-area margin \(a<\eta\). Choose \(\delta>0\) such that

$$
\delta M<\eta-a,
\qquad \delta D<\eta,
\tag{38}
$$

and set \(R=\varepsilon^{-\delta}\). The second condition ensures the common-chart smallness in (31). On the complementary event, (29), (37) and Markov's inequality give, for every \(s>0\),

$$
\left\|1_{\{\mathscr K>R\}}
(W_{\varepsilon/2}^{\mathcal N}-W_\varepsilon^{\mathcal N})
\right\|_p
\leq C_{p,s,\mathcal N}
\varepsilon^{\delta s/p-a}.
\tag{39}
$$

Take \(s\) large enough that its exponent is positive. Together with (36) this proves a positive dyadic \(L^p\) Cauchy rate. Summation yields

$$
\boxed{\quad
W_\varepsilon^{\mathcal N}\longrightarrow
W^{\mathcal N}\ \text{in every finite }L^p(\mu),
\qquad
\sup_\varepsilon\mathbb E_\mu
|W_\varepsilon^{\mathcal N}|^p<\infty,
\quad a<\eta.
\quad}
\tag{40}
$$

For the ordinary amplitude this agrees with (28); the ordinary Majorana conclusion follows with its stated half-normalization and orientation. For source networks it uses the actual local full-field variation theorem, not a Gaussian determinant representation of the source. The fixed continuum Yang–Mills law, endpoint repair, finite reference scalar, and original transfer orientation remain part of (40). It is not a theorem identifying that law with the canonical finite-cutoff history integral, and it does not supply a quarter-turn identity.

## Positive ordinary denominator

The ordinary Majorana amplitude has a strictly positive integral in the weak-area regime above. Its nonnegativity alone would not suffice, since the limiting amplitude is allowed to vanish on some fields. The needed positive-probability event follows from the actual enhanced Gaussian support and the torus holonomy disintegration.

First, zero lies in the support of the complete axial Gaussian rough-additive lift in any of the strict regularity topologies used above. Here is a direct support argument compatible with its enhancement. Project the curvature white noise onto finitely many smooth orthonormal modes, preserving the color decomposition, and write \(\xi=P_n\xi+Q_n\xi\). The first-level kernels of the high part tend to zero in their Gaussian \(L^2\) norms. The Lie-bracket second-level kernels with both inputs in \(Q_n\) likewise tend to zero in the second-chaos norm. Their diagonal Gaussian contraction vanishes by the color Lie bracket. The rough-additive moment bounds remain uniform under these orthogonal projections; applying the same Kolmogorov estimate with a slightly stronger exponent proves convergence of the high lift to zero in probability in the chosen weaker norm.

The finite low lift is a continuous polynomial of its Gaussian coefficients. The mixed low–high lift is a Young integral of a smooth finite-mode path against the high first level, so its norm is bounded by a finite-mode constant times the low coefficient norm and a finite high rough norm. Choose an event of positive probability on which the high lift is small and that high norm is bounded, then choose all finitely many independent low coefficients sufficiently small. Independence gives positive probability of their intersection. The complete lift is then arbitrarily close to zero. This proves the support assertion without replacing the geometric second level by an independently sampled variable.

Translation by a smooth curvature \(F_0\) is a continuous translation of the lift, including its mixed Young terms. The Cameron–Martin theorem therefore gives positive probability to every rough-additive neighborhood of the canonical lift of \(F_0\). Only this geometric support is needed below; no small-ball assertion about the renormalized quadratic is made.

Choose a smooth constant connection \(A_0\) on the trivial ordinary torus bundle so small that

$$
\|K(A_0)\|<\frac12.
\tag{41}
$$

Its two fundamental holonomies \((U_0,V_0)\) can be chosen to be a regular point of the commutator map \(\mu\) used in torus-axial-atlas.md, while remaining arbitrarily close to the identity. To justify this at every rank, the differential is surjective at a clock-and-shift pair: its image is the sum of the two adjoint difference ranges, whose orthogonal complement is their joint traceless centralizer, equal to zero. The failure of maximal rank is consequently a proper real-analytic subset of the connected manifold \(\mathrm{SU}(N)^2\); it has empty interior. Regular pairs therefore exist in every identity neighborhood. Taking small logarithms of such a pair gives the required small constant connection, with the boundary orientation convention chosen consistently.

Let \(F_0\) be the smooth complete axial curvature of \(A_0\), and \(C_0=\mu(U_0,V_0)\). Choose a nonnegative smooth Haar-density cutoff \(b(U,V)\) supported in a small neighborhood of that regular pair and positive at the pair. The localized commutator pushforward has a smooth density \(r_b(C)\) near \(C_0\), with

$$
r_b(C)\geq c_b>0
\quad\text{on a sufficiently small neighborhood of }C_0.
\tag{42}
$$

This is the local submersion/coarea formula. It is not a pointwise claim about the full merely \(L^2\) commutator density \(f\).

For the joint torus law constructed in torus-axial-atlas.md, the factor \(f(C)\) cancels its conditional disintegration denominator. Hence any event \(E\) of the axial noise satisfies the exact identity

$$
\mathbb E_\mu[1_E b(U,V)]
=Z_T^{-1}\mathbb E_{\nu_T}[1_E r_b(C)].
\tag{43}
$$

Choose \(E\) to be a sufficiently small enhanced neighborhood of \(F_0\). It has positive Gaussian probability by the preceding support argument, and continuity of boundary holonomy puts \(C\) in (42). Equation (43) is therefore strictly positive.

The local Coulomb and principal-bundle identifications can be chosen continuously near this fixed smooth reference datum. In its fixed reference frame, their global connection equals \(A_0\) at the reference and is close to it in \(C^{-\kappa}\) on a sufficiently small event in (43). By the deterministic Schatten estimate, that event has a regular representative \(B\) with \(\|K(B)\|<1\). Consequently \(\det_3(1+K(B))\ne0\). The enhanced quadratic is finite almost surely by (22) and the seam theorem. The ordinary Pfaffian orientation then implies

$$
\mu(W_1>0)>0.
\tag{44}
$$

The gauge-invariant amplitude is unaffected if its global measurable construction used another regular frame. Thus (40), nonnegativity and (44) prove

$$
\boxed{\qquad
0<\mathbb E_\mu W_1<\infty
\qquad\text{in the stated weak-area regime}.
\qquad}
\tag{45}
$$

No quantitative lower bound uniform in geometry or coupling is claimed.

For every covered finite source network, its normalized integral therefore has the well-defined cutoff limit

$$
\frac{\mathbb E_\mu W_\varepsilon^{\mathcal N}}
{\mathbb E_\mu W_\varepsilon^{1}}
\longrightarrow
\frac{\mathbb E_\mu W^{\mathcal N}}
{\mathbb E_\mu W^{1}}.
\tag{46}
$$

A finite geometry-dependent scalar common to the source and ordinary amplitudes cancels exactly from (46). Consequently a prospective normalized rotation comparison does not require a separate absolute matching of that common scalar in each transfer orientation. It still requires the actual canonical gauge-field law, preservation of all non-scalar or source-dependent finite data, and the full field/spin/center sewing. Equation (46) does not establish any of those identifications by itself.
