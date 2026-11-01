# The output gauge action and the retained-core center

Status: a general-rank kinematic construction for the induced source. Two-anchor Haar pullback gives genuine output anchor groups directly from the source circle's global gauge action. The physical center can be calibrated without first constructing independent electric endpoints on the exotic input: represent it by a nonliftable PSU(N) transformation supported in the retained core, where the surgery preserves its actual bounded matter normalizer. The resulting output center intertwines the source center, with no complementary winding factor. The electric form and source moment comparison must use these output group actions; this note does not replace that analytic comparison by a symmetry argument. The derivation awaits independent review.

## Circle data and the pullback bundle

Let \(G=\mathrm{SU}(N)\). Write \(\mathscr E_1\to G\) for the auxiliary current source bundle of [source-bundle.md](source-bundle.md), and \(\mathscr E_2\to G\) for an ordinary auxiliary circle. Their Hermitian fibers over the holonomies \(U,V\) will be denoted \(\mathscr E_{1,U}\) and \(\mathscr E_{2,V}\). Each has a genuine constant-frame gauge action

$$
\Gamma_i(g,U):\mathscr E_{i,U}\longrightarrow
\mathscr E_{i,gUg^{-1}},
$$

$$
\Gamma_i(gh,U)
=\Gamma_i(g,hUh^{-1})\Gamma_i(h,U).
\tag{1}
$$

This is part of the nonchiral circle gauge representation: the vector affine cocycle cancels. The constant vector center acts trivially. The source fusion envelope proves that last property; it does not by itself identify electric flux.

Add a bridge coordinate \(X\in G\) in its normalized constant Haar state. On the product bundle over \((U,V,X)\), there is an immediate genuine \(G_A\times G_B\) action,

$$
(U,V,X)\longmapsto
(g_AUg_A^{-1},g_BVg_B^{-1},g_AXg_B^{-1}),
\tag{2}
$$

whose fiber map is \(\Gamma_1(g_A,U)\otimes\Gamma_2(g_B,V)\). No path section or connection parallel transport is used to define this action.

Make the Haar change of variables

$$
A=UX,\qquad B=VX^{-1},\qquad Z=X,
\qquad U=AZ^{-1},\quad V=BZ.
\tag{3}
$$

The output is a section of the pullback bundle

$$
\mathscr E'_{A,B,Z}
=\mathscr E_{1,AZ^{-1}}\otimes\mathscr E_{2,BZ}.
\tag{4}
$$

Haar invariance makes (3) unitary on the section Hilbert spaces. In particular, for normalized input circle sections the output

$$
\Psi(A,B,Z)=\psi_1(AZ^{-1})\otimes\psi_2(BZ)
\tag{5}
$$

has norm one. Formula (5) is a bundle pullback; it does not assume a global trivialization of \(\mathscr E_1\).

Conjugating (2) by (3) gives

$$
\begin{split}
A&\longmapsto g_AAg_B^{-1},\\
B&\longmapsto g_BBg_A^{-1},\\
Z&\longmapsto g_AZg_B^{-1}.
\end{split}
\tag{6}
$$

Together with the fiber map in (2), this is a genuine, commuting pair of compact group actions. Its multiplication law follows from (1) before differentiation. Input gauge-invariant sections map to sections satisfying the two output anchor constraints. Thus the operator-valued path cocycle in a proposed input endpoint lift need not be trivialized in order to obtain the output anchor groups.

This construction is distinct from assigning the circle connection's parallel transport to an endpoint group. It keeps the pullback bundle, including its transition functions. Arbitrarily trivializing that bundle and discarding its connection would lose the conclusion.

## Ordinary target and complementary action

Place the exotic source puncture in the short complementary arc. Use the smooth two-row CAR surgery of [source-reclosure.md](source-reclosure.md). Its output target is an ordinary periodic CAR circle; its complementary CAR remains punctured but has a whole-circle current representation. The pointwise color matrices are equivariant under (6), and their full orthogonal completion retains both rows.

The target CAR representation is normal in the ordinary target Fock representation. Hence its von Neumann closure is a type-I factor with an amplification. In a local gauge trivialization, a factorization has the form

$$
\mathcal H_{\mathrm{out}}
\simeq \mathcal H_{\mathrm{CAR,t}}\otimes\mathcal K,
\tag{7}
$$

where the complementary algebra lies in the commutant. The gauge-coordinate bundle is retained while making this local factorization; (7) is not a claim of an independently trivial gauge bundle.

The action (6) normalizes the target algebra. Factoring its canonical ordinary-target implementation leaves a genuine action on the complementary factor, with the inherited transition functions. In the usual charged-target tensor frame, the sources are

$$
J_A=Q_\perp-L_Z,\qquad J_B=R_Z.
\tag{8}
$$

Here \(Q_\perp\) is the global vector color generator of the entire complementary current circle. It is not a sharply truncated current on one collar. The compact multiplication law in (8) is inherited from (6); the local summands in its differentiated pullback need not individually satisfy an SU(N) algebra.

The energy-domain identification of (8), including its covariant bridge derivative, must be made in the same representation. The useful local construction and its limitation are recorded in [split-endpoint.md](split-endpoint.md): canonical split implementers are center neutral, while the doubled-copy projection repairs the group-law defect of a smooth current cutoff. Neither observation alone establishes the required electric pullback formula.

## Canonical electric center as a projective gauge transformation

Let \(z=e^{2\pi i/N}I_N\). Choose a smooth SU(N) path \(\gamma\) on a cut circle with

$$
\gamma(0)=I,\qquad \gamma(L)=z,
\tag{9}
$$

whose adjoint action is the identity outside a proper interval \(J\) in the long retained core. Such a path is obtained by exponentiating a fundamental coweight through a smooth profile supported in \(J\). Its adjoint action is a smooth PSU(N) winding-one loop. It is not among the periodic SU(N) transformations imposed as Gauss redundancies.

The action of \(\gamma\) on a connection changes its holonomy by \(U\mapsto zU\), in the orientation used here. It acts on the matter by the even bounded local normalizer \(W_{\mathrm{vec}}(\gamma)\in\mathcal F(J)^{\mathrm{even}}\) constructed in [sine-structure.md](sine-structure.md#center-winding-character). The two chiral Klein corrections have already canceled inside this local vector operator. There is no residual total-parity operator acting on the complement.

The equality of this transformation with the original electric center is a regulator identity, rather than a convention for a source label. On the finite lattice, sample the path at the sites. Treating the endpoint as \(\gamma_M=\gamma_0\) gives the usual periodic site gauge transformation. Treating it as \(\gamma_M=z\gamma_0\) changes exactly the cut link by a center factor. The first operation is the identity on Gauss-invariant states. Thus the second is the gauge-only cut-link center, with the orientation fixed once. Passing through the accepted coarse/continuum identification gives the canonical center action on an ordinary circle.

Consequently, in compatible local gauges, both the input and an ordinary target have the expression

$$
\mathsf C=\mathsf T_z\,W_{\mathrm{vec}}(\gamma),
\tag{10}
$$

where \(\mathsf T_z\) denotes the connection/holonomy transformation just described. The placement of inverses changes with the convention for the action on wavefunctions; the same convention is used on both sides. Formula (10) is more invariantly the action of the single projective gauge transformation \(\gamma\) on the connection and matter together.

The source center in source-bundle.md is precisely this transformation using the same local algebra element \(W_{\mathrm{vec}}(\gamma)\), represented in the induced source. Its scalar was calibrated against the actual input implementation. It is therefore not an arbitrarily rephased covariant extension. The winding character of the cup changes its eigenvalue because the source representation of that fixed local element changes.

Changing the profile or moving \(J\) while preserving the winding multiplies \(\gamma\) by a periodic SU(N) transformation. The source and target gauge actions intertwine such transformations. Therefore (10) is independent of the collar and of any logarithm chart chosen for the holonomy. Its \(N\)th power is the ordinary coroot gauge transformation and acts trivially on physical sections.

## The center stays in the retained target

Choose \(J\) disjoint from both mixing collars and the source puncture. The two-anchor surgery leaves the source gauge field and all its physical matter observables unchanged on \(J\). In particular it preserves the actual bounded operator

$$
W_{\mathrm{vec,s}}(\gamma)
=W_{\mathrm{vec,t}}(\gamma)
\tag{11}
$$

under the output representation. This equality is stronger than saying that two unitaries implement the same CAR automorphism: equality of implementers up to an unknown commutant unitary would not suffice.

On the gauge coordinates, applying \(\gamma\) to source 1 gives

$$
U\mapsto zU
\quad\Longrightarrow\quad
A=UX\mapsto zA,
\qquad B,Z\text{ unchanged}.
\tag{12}
$$

All collar color coefficients depend on adjoint transports, so multiplication by \(z\) does not alter them. The auxiliary source and the complementary arc are outside \(J\), where \(\operatorname{Ad}\gamma=I\). The entire surgery is therefore equivariant under this projective gauge transformation, with its action entirely on the ordinary target.

Equations (10)–(12) prove the exact center intertwining

$$
\boxed{\qquad
\mathsf C_{\mathrm t}\,\mathcal S
=\mathcal S\,\mathsf C_{\mathrm s},
\qquad}
\tag{13}
$$

where \(\mathcal S\) denotes the normalized Haar/CAR surgery, with its complementary output retained. For a state channel, the same statement means that the pullback of the target center is the source center and that its sector spectral projections intertwine.

There is no complementary character left in (13). In a normal factorization (7), the literal source center transition \(W_{\mathrm{vec,s}}(\gamma)\) lies in the target factor by (11). The complementary transition is the identity. Appending an independent character to the complement would change the represented local operator and violate (11).

This also explains why placing the winding transformation near the discarded puncture obscures the proof. In that placement its local matter implementer lies in the complementary algebra, and the desired target label cannot be read off without transporting the transformation. Periodic gauge covariance permits the retained-core choice, which fixes the operator rather than only its winding number.

At this stage the target can still carry point sources at the anchors. Accordingly, the target operator in (13) is more precisely the canonical arc center \(\mathsf C_A\), defined by a cut in the first retained core. The same argument on a retained core of source 2 gives

$$
\mathsf C_A\mathcal S=\mathcal S\mathsf C_1,
\qquad
\mathsf C_B\mathcal S=\mathcal S\mathsf C_2.
\tag{14}
$$

The auxiliary circumference is chosen large enough to leave a proper core interval for this second normalizer. Before source absorption the two arc centers need not coincide; their difference measures endpoint source N-ality.

This difference is fixed by the genuine anchor group, not by a new choice of winding phase. In (6), \((g_A,g_B)=(z,1)\) acts on the arc variables by \(A\mapsto zA\), \(B\mapsto Bz^{-1}\), and on the bridge by \(Z\mapsto zZ\). The input vector-center fiber action is the identity. After imposing the anchor Gauss constraint, its center relation therefore says that the bridge/environment character is the inverse of the relative arc character:

$$
\mathsf Z_{\mathrm{env}}\Psi
=\mathsf C_B\mathsf C_A^{-1}\Psi,
\tag{15}
$$

with the inverse convention exchanged if the right regular action is defined oppositely. The other anchor gives the conjugate character. The complement's constant vector center is trivial, so it contributes no additional phase. Hence equal input sectors in (14) make both genuine endpoint source representations center neutral. This is exactly the property needed by adjoint source absorption.

The inherited coarse center convention is used throughout. An eigenvalue labeled \(q\) in (13)–(14) corresponds to fine-link N-ality \(s_N+q\), for both the source calibration and the ordinary target. The common \(s_N\) cancels from the relative character in (15). No new spin-dependent center rephasing is introduced. If the cup shifts the input center by \(k\), choose the ordinary auxiliary in that shifted sector; the reclosed ordinary target then has revised label \(q+k\), provided the charged-target analytic construction is completed in this same representation.

## What this removes and what remains

The original input-endpoint strategy required an extension of the source based-loop representation to independent cut endpoints. That extension has not been constructed here. Instead, (2)–(6) give genuine output anchor groups by an exact Haar pullback, and (9)–(13) identify the physical output center by a retained-core projective gauge transformation. These are sufficient kinematic replacements for the corresponding input-endpoint assumptions.

The remaining analytic requirement is to differentiate the actual output action and the CAR frame together, identify (8) with the smooth electric-average and mixed-current expressions, and retain the induced connection in the electric comparison. A freely selected flat bridge action would not satisfy this requirement. Once that identification and its moment bound hold, the previously developed local absorption theorem can use the genuine source representations without an arbitrary N-ality assignment.

No nonzero mass amplitude or target-sector minimizing property follows from this kinematic construction. Those remain the separate dynamical requirements for saturating the conditional sine upper envelope.
