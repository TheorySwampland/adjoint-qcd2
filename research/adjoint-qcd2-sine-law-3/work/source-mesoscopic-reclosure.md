# Mesoscopic reclosure of a full source family

Date: 2026-11-15. Status: a physical reclosure theorem for arbitrary finite-circle source families of bounded energy density, using the new representation-independent averaged source moments; awaiting independent review. The discarded source arc contains the puncture and has length \(o(L)\), while averaging its two collar placements makes the absorption cost \(o(L)\). No cup-image assumption, spatial stationarity, or pointwise collar bound is needed. For NS source families with vanishing excess above the ordinary NS ground, every limit of their full-circle local averages is an ordinary periodic physical tangent state in the same calibrated sector. This includes mass-optimized source densities through their fixed physical mass bands. It does not identify those averages with an independently specified infinite-volume source vector.

## Source class and available moment

Fix \(N\geq2\), \(g>0\), a finite neutral alpha-induced source, and its calibrated source center. Its NS input, punctured full CAR, whole-circle currents, associated SU(\(N\)) gauge bundle, and massless scalar convention are the ones already constructed in this unit. Put the puncture at coordinate \(p=0\), with the input NS spin seam there as well. Currents are periodic across that point even when the full source fields remain punctured.

Let \(\rho_L\) be an arbitrary normalized parity-even normal density in one actual source-center sector \(k\). It need not be an exact ground density or commute with spatial translations. Define

$$
\Delta_L=\operatorname{Tr}\rho_L(H_{{\rm s},L}-E_{\rm NS}(L)),
\qquad
\delta_L=\Delta_L/L.
\tag{1}
$$

For the admitted neutral signed words and their reducing summands, [source-ground-floor.md](source-ground-floor.md) proves \(\Delta_L\geq0\). We first assume only \(\delta_L\leq Cg^2\), and later take \(\delta_L\to0\).

The new [averaged source moment theorem](source-averaged-moment.md) gives a nonnegative dimensionless collar-cost form \(\mathcal C_L(x)\), for one fixed family of smooth profiles of physical width \(c/g\), such that

$$
\boxed{\qquad
\int_0^L \operatorname{Tr}\rho_L\mathcal C_L(x)\,dx
\leq C_N L\left(1+\frac{\delta_L}{g^2}\right).
\qquad}
\tag{2}
$$

The form includes the ordinary extracted-workspace reference energy divided by \(g\), every smooth electric average needed by the true endpoint generators, and the fixed enlargements of these profiles used in physical absorption. A fixed finite collection of profiles is absorbed into \(\mathcal C_L\). The bound is unconditional: it includes gauge correlations and does not condition on a current module, holonomy, or endpoint representation.

That theorem uses the auxiliary affine fermion embedding only for a global energy inequality and current estimates. Local surgery below still uses the original punctured adjoint CAR. In particular no auxiliary fundamental fermion channel is substituted for a physical source operation.

We also use its uniform lower bound for the complete complementary comparison current form of length \(S\):

$$
H_{{\rm e},S}^{\rm loc}\geq-C_Ng^2S-C_Ng,
\qquad S\geq g^{-1}.
\tag{3}
$$

This is the actual full-current comparison form retained in source-reclosure.md. Its identified positive soft or endpoint squares can be retained or dropped for this bound; no unidentified source-current cross term is removed. The estimate is independent of affine multiplicity and therefore applies to the possibly amplified complementary current representation.

The load-bearing current-energy premise comes from the explicit [complementary current-circle construction](source-reclosure.md#the-complementary-current-circle), equations (7)–(9), rather than from local normality alone. That construction defines the collar currents by the exact two-row CAR pullback, keeps the original whole-circle source currents on a neighborhood of the puncture, constructs their common finite-energy form core, and identifies the sewn local Sugawara stress with the global current stress in the inherited cylinder convention. Thus each complementary chirality has the canonical positive closed zero-mode form

$$
L_{0,{\rm e}}
=\frac1{2N}\left(
J_{0,{\rm e}}^AJ_{0,{\rm e}}^A
+2\sum_{n>0}J_{-n,{\rm e}}^AJ_{n,{\rm e}}^A\right)\geq0,
\tag{3a}
$$

with its finite-energy domain supplied by that construction and the two-row kinetic comparison. The coefficient is the inherited normalization of source-bundle.md, equation (1), whose affine central term is \(Nm/2\); no root-length convention is changed here. This is not an arbitrary translation implementer with an undetermined commutant energy shift. The local lower bound in source-reclosure.md is used to close the sewn stress; the global Sugawara identification is the additional input needed to apply source-averaged-moment.md. Increasing the complementary core changes its circumference and Fourier mesh, not these local current identities or its level. The NS seam sign cancels in its bilinear currents, so leaving that seam in the punctured row does not change (3a).

The electric premise is supplied by [endpoint-descent.md](endpoint-descent.md), equations (8), (16), and its “Bounded physical reclosure” construction: those formulas identify the genuine endpoint actions, cancel their raw endpoint terms, and complete the collar mean square with its integration constant fixed by the unchanged core. The complete complementary current Hamiltonian is retained through the common scalar cancellation. Its nonsinglet lower-form extension is the one specified in [source-bundle.md](source-bundle.md#closed-form-and-short-circle-lower-bound), with zero Cartan modes uninverted and the identified extra soft/source squares nonnegative. The present growing-circle estimate applies to precisely that constructed form. It makes no assertion about an arbitrary locally normal punctured row with an unconstructed global Sugawara stress or unresolved source-current cross terms.

## Fixed mesoscopic length and averaged placement

Choose a fixed collar width \(\ell=c/g\) and a periodic ordinary auxiliary circle of length \(b=4\ell\), in sector \(k\), with fixed finite energy. Let

$$
R=R_L,\qquad gR\longrightarrow\infty,\qquad R/L\longrightarrow0.
\tag{4}
$$

For sufficiently large \(L\), place the first collar at \(x\in[-2R,-R]\), and the second at \(x+3R\in[R,2R]\), using the circle coordinate centered at the puncture. The collar widths and all enlarged margins are fixed. Every placement keeps \(p=0\) strictly inside the discarded arc, at distance at least \(R-O(\ell)\) from either collar. The distance between the collar centers is the fixed value \(3R\), so every placement has the same output circumferences.

Use the four-arc accounting of [two-output-sewing.md](../../adjoint-qcd2-sine-law-2/work/two-output-sewing.md). The long output contains the complementary source arc and a fixed auxiliary core; the other output contains the puncture arc and the other auxiliary core. Thus

$$
T_L+S_L=L+b,\qquad
S_L=3R+O(\ell),\qquad T_L=L-3R+O(\ell).
\tag{5}
$$

No field is discarded before the two rows and their complete common scalar have been compared. The long output is the ordinary target. The other row retains the punctured source and is used only through its complete current form and the lower bound (3).

The exact local energy comparison, before tracing the complement and after absorbing the two genuine target sources, has the bound

$$
\operatorname{Tr}H_{0,T_L,k}^{\rm loc}\,
\mathcal R_{x,L,R}(\rho_L)
\leq
\operatorname{Tr}\rho_LH_{{\rm s},L}^{\rm loc}
+C_Ng^2S_L+C_Ng
\left[1+\operatorname{Tr}\rho_L\mathcal C_L(x)
+\operatorname{Tr}\rho_L\mathcal C_L(x+3R)\right].
\tag{6}
$$

Here \(\mathcal R_{x,L,R}\) denotes the normalized ordinary target state channel, including the fixed auxiliary. Its local derivation is exactly the output endpoint and physical absorption construction of [endpoint-descent.md](endpoint-descent.md), retaining the displayed regional moment forms instead of replacing them by a translation-invariant constant. The four-arc lengths do not enter the collar derivative identities. Enlarging the discarded core changes only its retained complete Hamiltonian and the lower bound (3).

For clarity, the actual endpoint generators still have the compensated form

$$
J_\nu=
-\int E_{\rm s}(y)f_\nu'(y)\,dy
-\int E_{\rm a}(y)\widetilde f_\nu'(y)\,dy
+J_{{\rm mix},\nu},
\tag{7}
$$

with their genuine compact-group interpretation supplied by the output Haar pullback. Their squared norms and the target collar mean electric field are bounded by the forms in (2). The local absorption cost is linear in these unconditional moments and in \(1+C_2(J_A)+C_2(J_B)\). There is no division by a postselection probability. Long-core electric forms are preserved exactly, so enlarging the removed arc introduces no new freely chosen electric integration constant.

Average (6) over the prescribed interval of placements:

$$
\mathcal R_{L,R}
=\frac1R\int_{-2R}^{-R}\mathcal R_{x,L,R}\,dx.
\tag{8}
$$

All outputs have the fixed length \(T_L\), so (8) is an ordinary convex mixture of normal trace-preserving channels, not a mixture of different Hilbert spaces. The target coordinate origin can be chosen by the common retained-arc parametrization; it has no effect after the final target translation average. Equation (2) gives

$$
\frac1R\int_{-2R}^{-R}
\operatorname{Tr}\rho_L
\left(\mathcal C_L(x)+\mathcal C_L(x+3R)\right)dx
\leq
C_N\frac LR\left(1+\frac{\delta_L}{g^2}\right).
\tag{9}
$$

Consequently

$$
\boxed{\quad
\operatorname{Tr}H_{0,T_L,k}^{\rm loc}\,
\mathcal R_{L,R}(\rho_L)
\leq
\operatorname{Tr}\rho_LH_{{\rm s},L}^{\rm loc}
+C_N\left[
g^2R+g+\frac{gL}{R}
\left(1+\frac{\delta_L}{g^2}\right)\right].
\quad}
\tag{10}
$$

Constants include the fixed auxiliary energy and profile shapes. The two terms \(g^2R\) and \(gL/R\) have different origins: the discarded complete current form and the averaged collar cost. Both are subextensive under (4). Choosing \(R=g^{-1}\sqrt{gL}\) makes their ratio to the bulk scale \(g^2L\) of order \((gL)^{-1/2}\).

The averaged placement is fixed before looking at \(\rho_L\). One could instead choose a good placement using (9), but no state-dependent choice or conditioning is required for (10).

## Ordinary periodic spin and the actual center

The source was obtained from ordinary NS input, but the output in (6)–(10) is the stipulated periodic target. This requires a global spin check.

Put \(\eta_{\rm s}=-1\), \(\eta_{\rm a}=+1\), and choose \(\eta_{\rm t}=+1\). The inherited [spin-aware sewing](../../adjoint-qcd2-sine-law-2/work/spin-structure.md) uses, in real local spin frames, the rows

$$
\begin{pmatrix}\psi_{\rm t}\\\psi_{\rm e}\end{pmatrix}
=
\begin{pmatrix}c&s\\-s&c\end{pmatrix}
\begin{pmatrix}\psi_{\rm s}\\\psi_{\rm a}\end{pmatrix}
\quad\text{on the first collar},
\tag{11}
$$

and

$$
\begin{pmatrix}\psi_{\rm t}\\\psi_{\rm e}\end{pmatrix}
=
\begin{pmatrix}
\eta_{\rm t}s&c\\
-\eta_{\rm s}c&\eta_{\rm s}\eta_{\rm t}s
\end{pmatrix}
\begin{pmatrix}\psi_{\rm s}\\\psi_{\rm a}\end{pmatrix}
=
\begin{pmatrix}s&c\\c&-s\end{pmatrix}
\begin{pmatrix}\psi_{\rm s}\\\psi_{\rm a}\end{pmatrix}
\quad\text{on the second collar}.
\tag{12}
$$

The corresponding short Wilson transports are the unchanged ones in endpoint-descent.md. The constant signs commute with every adjoint transport and do not change any differentiated profile or squared-norm estimate. Both rows are retained. The target closes periodically, while the complementary seam is

$$
\eta_{\rm e}=\eta_{\rm s}\eta_{\rm a}\eta_{\rm t}=-1.
\tag{13}
$$

The original alpha-source puncture and the NS seam both stay in that complement. Equation (13) specifies its spin factor; it does not claim that its full fermion representation becomes an ordinary NS Fock representation. Its currents are periodic and its complete current form is exactly the one used in (3). The target full CAR representation is ordinary periodic and normal by the existing smooth extraction theorem. A possible orientation-reversing Pin lift is permitted because both fermion parities are retained.

The center check is likewise unchanged but cannot be omitted. Choose the calibrated bounded vector-winding normalizer on a proper core interval near the opposite side of the long circle, outside every discarded arc in (8). The target map is the identity on that full interval algebra for every placement. It therefore retains that actual normalizer and its accompanying connection transformation literally. The ordinary auxiliary is in the same calibrated label \(k\). The output endpoint groups consequently have center-neutral residual source factors, and their absorption preserves target bare link-zero N-ality \(s_N+k\).

The scalar spin signs in (11)–(12) add no center character. Their retained-core field map is still the identity, and their gauge-equivariant Pin lift can carry no nontrivial continuous character of SU(\(N\)). Thus the operation preserves the revised sector while changing the ordinary target spin to Ramond. No equality of finite NS and Ramond source spectra is asserted.

## The massless bulk reference

The ordinary NS and Ramond massless bulk vacuum densities agree in the common local scalar convention:

$$
\frac{E_{\rm NS}(L)}L\longrightarrow e_*,
\qquad
\frac{E_{R,k}^{\rm loc}(L)}L\longrightarrow e_*.
\tag{14}
$$

One may obtain the zero-mass version directly from the same spin-aware two-row sewing. For ordinary NS and Ramond inputs, the fixed smooth \(g\)-reference stability and averaged moments used above apply to their respective bounded-shift momentum grids. Ordinary ground densities can be spatially averaged, so fixed collars already have bounded moments. The positive-mass spin comparison in spin-structure.md then has the same two-sided fixed-length-shift proof at physical mass zero, with the smooth-reference estimates of two-output-sewing.md replacing every positive-mass reference. This yields equality in (14) without taking a singular limit of its \(m>0\) seam constant. The existence and sector independence of the periodic massless density are the inherited baseline.

With (14), \(T_L/L\to1\), and \(\delta_L\to0\), equation (10) gives

$$
\boxed{\qquad
\frac{
\operatorname{Tr}\bigl[
(H_{0,T_L,k}^{\rm loc}-E_*(T_L))
\mathcal R_{L,R_L}(\rho_L)\bigr]}{T_L}
\longrightarrow0.
\qquad}
\tag{15}
$$

Here \(E_*(T_L)\) is the accepted common massless physical minimum. The ordinary output can now be averaged over its physical translations and parity without changing (15) or its sector. Denote that output by \(\overline\rho_{{\rm out},L}\).

## Full-circle averages are preserved uniformly

Let \(A\) be a bounded physical local test of fixed support diameter \(d_A\), translated around the source circle wherever its enlarged support avoids the puncture. Define its source average by omitting the \(O(d_A)\) inadmissible positions and normalizing by \(L\):

$$
\overline A_{{\rm s},L}
=\frac1L\int_{\text{support avoids }p}
\sigma_{{\rm s},L}(A_y)\,dy.
\tag{16}
$$

For an equal-time Wilson–CAR test, the unchanged-core identity holds uniformly at every position whose support stays in the long core. The omitted source arc has length \(3R+O(\ell)\); the added auxiliary core and both collars have fixed total length. The normalized source and target averages therefore obey

$$
\boxed{\quad
\left|
\overline\rho_{{\rm out},L}(A)
-\operatorname{Tr}\rho_L\overline A_{{\rm s},L}
\right|
\leq
C_A\frac{R+\ell+d_A}{L}.
\quad}
\tag{17}
$$

The estimate holds for every placement before taking (8), with the same right side. It uses only the norm bound on the omitted tests, not translation invariance of \(\rho_L\). It therefore remains valid for arbitrary source correlations and arbitrary source mass-optimizing density matrices.

For a compact-time-smoothed test in the inherited dynamical algebra, first use the same norm-local finite-propagation approximation as in the physical source theorem. Increase the fixed protected margin by its propagation length. Equation (17) then has an additional arbitrarily small norm error, uniform in the source state and circumference. Take \(L\to\infty\) first and remove that approximation afterward. The same procedure treats the two Schwartz-smeared legs of a fixed physical mass-band density \(B_Q\); its norm is \(O_N(Q)\), with \(Q\) fixed before \(L\) grows.

Consequently, every weak limit of the actual finite-circle source averages in (16) is a member of the original periodic tangent class \(\mathcal T_k\):

$$
\boxed{\qquad
\omega(A)=\lim_L\operatorname{Tr}\rho_L\overline A_{{\rm s},L},
\quad
\Delta_L=o(L)
\quad\Longrightarrow\quad
\omega\in\mathcal T_k.
\qquad}
\tag{18}
$$

This follows from the constructed normal periodic output sequence, not merely from an algebraic ground-state criterion. In particular its GNS representation is normally included in the universal tangent folium by definition.

## Consequence for the mass channel

For every fixed physical band,

$$
\omega(B_Q)
=\lim_L\operatorname{Tr}\rho_L\overline B_{Q,{\rm s},L}.
\tag{19}
$$

The ordinary target's complete mass-source theorem now controls band removal. If \(f(\omega)\) denotes its centered physical mass response, then

$$
f(\omega)=
\lim_{Q\to\infty}\lim_L
\operatorname{Tr}\rho_L\overline B_{Q,{\rm s},L},
\tag{20}
$$

with the same uniform tangent band error already established for ordinary physical states. Thus a full source near-ground family has an admitted physical bulk mass response through its separately smeared local source, even when no ordinary global source fermion mode expansion has been introduced.

For example, at fixed \(Q\) one may choose \(\rho_L\) to minimize the spatially averaged bounded mass-band operator over any nonempty source spectral window

$$
\mathbf1_{[E_{\rm NS}(L),\,E_{\rm NS}(L)+\varepsilon_LL]}(H_{{\rm s},L})
\quad\text{in sector }k,
\qquad \varepsilon_L\downarrow0.
\tag{21}
$$

Every such family is covered by (18)–(20). Its asymptotic band responses are actual physical tangent trials, including ground directions outside the current cup image. Minimizing the full source band over (21) cannot produce an inadmissible “hidden” lower response merely because the state lies outside the cup-generated cyclic envelope.

This supplies a stronger source-to-physical trial comparison, not the opposite inequality. The physical minimum \(\beta_k\) can still lie below this particular source family's response. The result neither forces the charged cup to minimize nor determines its source-removed mass variance.

## Localized insertion and spatial dilution

The full-circle conclusion has a useful limitation that does not require clustering or a stationary input. Let \(A_L:\mathcal H_{{\rm a},L}\to\mathcal H_{{\rm b},L}\) be a uniformly bounded insertion supported in an interval of fixed length \(\ell\). For two different source representations, impose the actual relative-locality relation

$$
\sigma_{{\rm b},L}(B_y)A_L
=A_L\sigma_{{\rm a},L}(B_y)
\tag{22}
$$

whenever the even local test \(B_y\) is disjoint from that interval and both punctures. Equation (22) is automatic for a same-source local field by graded locality. A source-changing field must have the displayed common test-algebra realization; its name or fusion label alone does not supply it.

For \(B\geq0\), split its spatial average into the common disjoint positions and the exceptional set of length \(O(\ell+d_B)\). On the first part, (22) makes \(A_L^*A_L\) commute with the input test, so its contribution is at most \(\|A_L\|^2\overline B_{{\rm a},L}\). The exceptional positive integral has norm at most \(C_B(\ell+d_B)/L\). Therefore

$$
\boxed{\quad
A_L^*\overline B_{{\rm b},L}A_L
\leq \|A_L\|^2\overline B_{{\rm a},L}
+C_B\|A_L\|^2\frac{\ell+d_B}{L}I.
\quad}
\tag{23}
$$

Let \(p_L=\operatorname{Tr}(\rho_LA_L^*A_L)\to p>0\), and normalize the selected output as \(\eta_L=A_L\rho_LA_L^*/p_L\). If the input and selected full-circle averages have limits \(\Omega\) and \(\eta\), then (23) gives

$$
\boxed{\qquad
\eta\leq\frac{\sup_L\|A_L\|^2}{p}\,\Omega
\qquad}
\tag{24}
$$

on the common even local test algebra, hence on its norm closure. When the insertion preserves the calibrated sector, adjoining its fixed center value preserves this comparison. Thus the averaged selected state is normal in the input averaged state's folium. The bound keeps arbitrary input correlations and all conditioning probabilities.

For a same-source local unitary \(U_L\), the disjoint contribution is exactly unchanged. For any bounded even local test,

$$
\left\|U_L^*\overline B_{{\rm s},L}U_L
-\overline B_{{\rm s},L}\right\|
\leq C_B\frac{\ell+d_B}{L}.
\tag{25}
$$

The same estimate holds for a complete local Kraus channel whose dual fixes every disjoint test. It applies to a gauge-compatible color average once that operation is realized on the actual source. Norm-local approximation extends (23)–(25) to each fixed physical mass band in the order used after (17).

Energy admissibility is separate. If an actual complete source instrument has the form estimate \(\sum_jp_{j,L}\Delta_{j,L}\leq\Delta_L+C_L\), the source floor gives

$$
\Delta_{j,L}\leq\frac{\Delta_L+C_L}{p_{j,L}}.
\tag{26}
$$

An established \(C_L=O(1)\) insertion cost and a success probability bounded below preserve the near-ground condition. A probability tending to zero requires control of the displayed quotient; boundedness or locality of a chiral field alone does not establish its gauge-constrained energy estimate. Whenever both families are admissible, reclosure supplies tangent states for the averages in (24).

In particular, a fixed localized primary unitary with finite insertion energy has the same averaged tangent state and the same limiting fixed-band mass response as its input. Its positive local repair affinity need not survive spatial averaging; the canonical restriction argument in [local-primary-return.md](local-primary-return.md) makes that dilution explicit under the primary-code hypothesis. A selected bounded local branch can change phase weights, but (24) controls its averaged state by the original one. These statements explain why admitting finite-energy primary insertions does not by itself produce the extensive two-leg witness required for nonvanishing.

## What remains unproved

Equation (18) addresses full-circle averages of actual finite-circle source near-ground families. It does not prove that every prescribed infinite-volume source joint-ground vector has such a realizing family, or that source-norm approximants have full-circle averages converging to that vector state. In particular the spatial identification condition (18c) in universal-tangent-support.md remains necessary for that different assertion.

Likewise an occupied final source state can have an intermediate induced functional whose energy under the intermediate Hamiltonian is not \(E_{\rm NS}(L)+o(L)\). The present theorem applies once that estimate and the actual finite-circle averaged realization are supplied; it does not remove the covariance cocycle or establish tensor-support return automatically.

The advance is the removal of the cup-image and fixed-collar assumptions from physical reclosure of finite source bulk families. Mesoscopic deletion keeps the puncture and global spin data explicit, absorbs arbitrarily concentrated collar energy at subextensive cost, and preserves the complete averaged mass response in the stipulated order. Nonvanishing and sine equality still require a dynamical selection statement for that admitted response.
