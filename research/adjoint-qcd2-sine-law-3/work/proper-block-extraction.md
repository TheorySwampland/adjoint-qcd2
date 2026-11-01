# Proper-block extraction of the left coefficient state

Status: an exact locality identity for the dual left coefficient channel of the inherited two-output Haar/CAR surgery, followed by right-only absorption. The original circle cut is outside the selected proper interval, the output cut is in its auxiliary arc, and both coefficient frames are anchored in the retained core. In these frames the output holonomy and left CAR use only the retained input CAR, the independent auxiliary coefficient state, and two independent Haar matrices. The original circle holonomy and complementary input fields do not enter the dual map. This supplies the extraction locality required by [canonical-joining-comparison.md](canonical-joining-comparison.md); the compatible limiting coefficient algebra is constructed separately in anchored-coefficient-algebra.md.

Continuation: [canonical-primary-realization.md](canonical-primary-realization.md) now completes the target normal-folium identification and the physical realization of the canonical bounded chiral joining. This does not assert nonzero primary compression in the resulting global support.

## Geometry and anchor

Use the four arcs and the normalized two-bridge surgery of [two-output-sewing.md](../../adjoint-qcd2-sine-law-2/work/two-output-sewing.md). The path multiplication convention is left to right. The long-circle arcs and auxiliary arcs are

$$
U_1:A\to B,\quad U_2:B\to A,
\qquad
V_1:C\to D,\quad V_2:D\to C.
\tag{1}
$$

The first output uses the retained long arc \(U_1\), the auxiliary arc \(V_2\), and their mixing collars. Its protected core lies in a proper input interval \(I_R\) containing all source-side collar supports. Place the original circle cut outside \(I_R\), and choose an anchor \(o\) strictly inside the protected core. Write

$$
u_x=U(o\to x),\qquad
U_1=u_A^{-1}u_B.
\tag{2}
$$

Every path in (2) stays inside \(I_R\). No path uses \(U_2\) or crosses the original cut.

Let \(X_A:A\to C\) and \(X_B:B\to D\) be the two independent normalized Haar bridges. Before rebasing, the first output holonomy based at \(C\) is \(X_A^{-1}U_1X_BV_2\). Rebasing it to \(o\), along the path \(u_AX_A\), gives

$$
\boxed{\qquad
H_T=u_BX_BV_2X_A^{-1}u_A^{-1}.
\qquad}
\tag{3}
$$

Thus even before any Haar integration, the target holonomy is a function of the retained open arc and auxiliary data alone. The input circle holonomy \(U_1U_2\) is absent.

Place both the target coefficient cut and the auxiliary coefficient cut at the same point \(q\) inside the retained auxiliary arc \(V_2\). Anchor the auxiliary coefficient frame at \(D\). Its tree route to \(C\) is \(V_1^{-1}\), and its based holonomy is

$$
H_{\mathrm a}=V_2V_1.
\tag{4}
$$

Introduce

$$
Y_B=u_BX_B,
\qquad
Y_A=u_AX_AV_1.
\tag{5}
$$

Equations (3)–(5) give the useful exact identity

$$
\boxed{\qquad H_T=Y_BH_{\mathrm a}Y_A^{-1}.\qquad}
\tag{6}
$$

For each fixed input and auxiliary gauge configuration, (5) is a left/right translation of the two Haar variables. Hence

$$
dX_A\,dX_B=dY_A\,dY_B.
\tag{7}
$$

The variables \(Y_A,Y_B\) are therefore independent normalized Haar inputs, independent of both original coefficient states. This is a conditional change of variables inside the existing product state; it does not posit independence between different regions of the long input.

## Anchored CAR and the collar matrix

Write the left fields in their tree frames as

$$
\widehat\psi_{\mathrm i}(x)
=\operatorname{Ad}(u_x)\psi_{\mathrm i}(x),
\qquad
\widehat\psi_{\mathrm a}(y)
=\operatorname{Ad}(v_y)\psi_{\mathrm a}(y),
\tag{8}
$$

where \(v_y:D\to y\) is the auxiliary tree path avoiding \(q\). The target frame is likewise based at \(o\) and avoids \(q\).

On the protected long core, the target path and input path coincide. Therefore

$$
\widehat\psi_T(x)=\widehat\psi_{\mathrm i}(x)
\quad\text{on the protected core}.
\tag{9}
$$

On the auxiliary part adjacent to \(D\), the target path to \(y\) is \(u_BX_Bv_y\). Its relative frame is the constant \(Y_B\). On the part adjacent to \(C\), the target path is \(u_AX_AU(C\to y)\), whereas \(v_y=V_1^{-1}U(C\to y)\). Its relative frame is the constant \(Y_A\). Thus the auxiliary target fields are respectively \(\operatorname{Ad}(Y_B)\widehat\psi_{\mathrm a}\) and \(\operatorname{Ad}(Y_A)\widehat\psi_{\mathrm a}\).

The same cancellation holds throughout the two collars, because the Wilson paths inserted in the inherited collar matrix lie inside those collars. In the two anchored input frames, the full local two-row matrix can be written

$$
\begin{pmatrix}
\widehat\psi_T\\
\widehat\psi_{\mathrm e}
\end{pmatrix}
=
\begin{pmatrix}
c_jI&s_j\operatorname{Ad}(Y_j)\\
-s_j\operatorname{Ad}(Y_j^{-1})&c_jI
\end{pmatrix}
\begin{pmatrix}
\widehat\psi_{\mathrm i}\\
\widehat\psi_{\mathrm a}
\end{pmatrix},
\qquad j=A,B,
\qquad c_j^2+s_j^2=1.
\tag{10}
$$

The profiles have the inherited flat margins. Their signed orientations are those of the two-output construction, so the two signs on an intervening swapped core agree. A fixed common sign can equivalently be included in the auxiliary CAR identification. The matrix in (10) is real orthogonal. It is the original matrix \(M_Z(\theta)\) conjugated by the input and output tree frames, not a new gauge interpolation.

Consequently every target test \(f\) has the exact smeared pullback

$$
\widehat\psi_T(f)
\longmapsto
\widehat\psi_{\mathrm i}(K_{\mathrm i}f)
+\widehat\psi_{\mathrm a}(K_{\mathrm a}(Y_A,Y_B)f).
\tag{11}
$$

This equation is in the graded tensor product of the two input CAR algebras. The kernel \(K_{\mathrm i}\) is the geometric pullback times the fixed scalar profile \(c_j\) in a collar and the identity on the protected core. Its support is contained in \(I_R\). The auxiliary kernel is the sum of the two geometric pullbacks times \(s_j\operatorname{Ad}(Y_j^{-1})\), with coefficient one on the corresponding auxiliary core pieces. The inverse adjoint matrix appears in the smearing kernel because the field in (10) carries \(\operatorname{Ad}(Y_j)\).

All geometric identifications are length preserving. The target row of (10), together with the unmixed core identifications, gives

$$
\boxed{\qquad
K_{\mathrm i}^*K_{\mathrm i}
+K_{\mathrm a}^*K_{\mathrm a}=I_{\mathcal H_T}.
\qquad}
\tag{12}
$$

Thus (11) preserves the full CAR. It uses fixed scalar profiles and the two constant adjoint matrices \(\operatorname{Ad}(Y_A),\operatorname{Ad}(Y_B)\). No position-dependent input gauge coefficient remains after the tree-frame cancellation. Boundary conditions affect the differentiated free operator, but impose no extra relation on bounded CAR smearings at the single cut point.

## The coefficient homomorphism

Use the target coefficient algebra generated by continuous holonomy multipliers \(h(H_T)\) and the independent anchored CAR \(\widehat\psi_T(f)\). Denote it by

$$
\mathfrak D_R=C(G)\otimes\operatorname{CAR}(\mathcal H_T),
\qquad G=\mathrm{SU}(N),
\tag{13}
$$

with the grading on the CAR factor. The auxiliary coefficient algebra has the same form. The holonomy multiplier commutes with the anchored CAR in this coefficient description; residual anchor gauge covariance is retained and can subsequently be averaged. This is the coefficient algebra, not a tensor-product assertion about the physical observable algebra after Gauss reduction.

The CAR factor is the abstract bounded CAR on the circle cut at \(q\). No globally continuous choice of a Fock polarization over \(G\) is assumed. Tree-anchored fields give the generator identities in each faithful fiber even when the convenient fiber polarizations differ.

For fixed Haar matrices define \(j_R\) on the generators by

$$
\begin{aligned}
j_R\bigl(h(H_T)\bigr)
&=h(Y_BH_{\mathrm a}Y_A^{-1}),\\
j_R\bigl(\widehat\psi_T(f)\bigr)
&=\widehat\psi_{\mathrm i}(K_{\mathrm i}f)
+\widehat\psi_{\mathrm a}(K_{\mathrm a}(Y_A,Y_B)f).
\end{aligned}
\tag{14}
$$

The classical multiplier on the first line commutes with every field on the second. Equation (12) preserves the CAR, so (14) extends to a unital star homomorphism

$$
j_R:\mathfrak D_R\longrightarrow
\operatorname{CAR}(I_R)\,\widehat\otimes\,
\mathfrak D_{\mathrm a}\otimes C(G^2).
\tag{15}
$$

In particular, for every bounded coefficient polynomial,

$$
j_R\!\left(h(H_T)\prod_{r=1}^m\widehat\psi_T(f_r)\right)
=h(Y_BH_{\mathrm a}Y_A^{-1})
\prod_{r=1}^m
\left[\widehat\psi_{\mathrm i}(K_{\mathrm i}f_r)
+\widehat\psi_{\mathrm a}(K_{\mathrm a}f_r)\right],
\tag{16}
$$

with the order and graded signs unchanged. Matrix amplifications satisfy the same identity. Continuity gives the coefficient C*-completion. At each finite input and output block, the inherited local normal extraction gives the corresponding normal map in the admitted coefficient representations; normality in a limiting standard-form realization is a separate representation question.

Let \(\nu_{\mathrm a}\) be the fixed auxiliary left coefficient state and \(h_G\) normalized Haar integration. Both auxiliary parity and the bridge state are fixed independently of the long input. The dual extraction channel is

$$
\boxed{\qquad
T_R=(\operatorname{id}\,\widehat\otimes\,
\nu_{\mathrm a}\otimes h_G\otimes h_G)\,j_R:
\mathfrak D_R\longrightarrow\operatorname{CAR}(I_R).
\qquad}
\tag{17}
$$

It is unital completely positive. Equivalently one can retain the auxiliary coefficient algebra on the right and integrate only the two Haar variables, as in the input/output convention of canonical-joining-comparison.md.

The graded tensor notation avoids introducing a complementary Klein operator. In an ordinary Hilbert-space tensor realization, the corresponding Klein factors merely implement this grading. The auxiliary left marginal is parity even, so its partial expectation defines the same CP map; no complementary-input parity is retained as data in (17).

## Exact core multiplicative domain

Let \(\mathfrak C(J)\) be the anchored CAR algebra of a protected interval \(J\Subset I_R\) avoiding the collars. Its geometric inclusion into the target is denoted \(\iota_R\). Equations (9), (11), and (14) give the stronger homomorphism identity

$$
j_R(\iota_R(A))=A\otimes I,
\qquad A\in\mathfrak C(J).
\tag{18}
$$

Therefore

$$
\boxed{\qquad
T_R(\iota_R(A))=A,
\qquad
T_R(\iota_R(A)B\iota_R(C))
=A\,T_R(B)\,C.
\qquad}
\tag{19}
$$

The whole retained core algebra is in the multiplicative domain. The same geometric identity holds for internal Wilson/CAR tests whose paths stay in that core, before choosing the axial coefficient description. For a retained Majorana unitary \(U\), (19) gives exactly

$$
T_R\circ\operatorname{Ad}(\iota_R(U))
=\operatorname{Ad}(U)\circ T_R.
\tag{20}
$$

This is the unitary covariance required by the affinity data-processing comparison. The retained anchor is essential: leaving the target anchor at \(C\) would introduce a common bridge color rotation in (18).

## Identity with the physical left marginal

The preceding map is the dual of the actual finite-input surgery, not a replacement channel. Before either output is traced, the inherited Haar map is the exact change of variables (7)–(8) of two-output-sewing.md, and the inherited two-row CAR map is orthogonal. Pulling back a first-output left coefficient polynomial gives precisely (16), with identity on the second-output algebra.

On diagonal gauge coefficients, tracing the right fermions removes their separate CAR isometry. Tracing the second output then restricts the left input state to the algebra occurring in (16). Its source support lies in \(I_R\); neither \(U_2\) nor a source field outside \(I_R\) occurs. The conditional Haar change (5)–(7) removes the remaining input endpoint-frame matrices. Therefore for every admitted finite physical input and every bounded target coefficient polynomial \(B\),

$$
\boxed{\qquad
\varphi^{\mathrm{out}}_{L,R}(B)
=\varphi_{L,I_R}(T_R(B)).
\qquad}
\tag{21}
$$

Here \(\varphi_{L,I_R}\) is the restriction of the actual input left coefficient state to the anchored CAR of the proper interval. All classical gauge conditioning needed by the output is already in the auxiliary cq state and the Haar variables in (17). The source state may remain arbitrarily correlated with its complementary interval; restriction, rather than an independence assumption, is what removes that complement from (21).

The [right-only absorption channel](chiral-absorption.md) preserves the complete target gauge-conditioned left marginal at each gauge coordinate. Thus applying that actual physical absorption after surgery leaves (21) unchanged. It supplies the same identity for the ordinary uncharged physical output used by one-sided canonicalization.

The statement concerns classical gauge multiplication coefficients and bounded anchored left CAR. It does not assert locality for off-diagonal electric-translation kernels, and it does not preserve the discarded original global-circle holonomy. Those operators are not needed in (13) or (20).

## Aligned many-output limit

For fixed \(R\), use the inherited disjoint many-output construction with one independent auxiliary per block, the same collar profiles, a retained anchor in every block, and the same output/auxiliary cut convention. Translate each retained interval and anchor to one common reference interval before averaging. The map (17) is then the same \(T_R\) for every aligned block. Hence

$$
\frac1n\sum_{j=1}^n\varphi^{\mathrm{out},j}_{L,R}(B)
=\left(\frac1n\sum_{j=1}^n
\varphi^j_{L,I_R}\right)(T_R(B)).
\tag{22}
$$

For a translation-invariant input, the aligned restrictions on the right coincide. Correlations among outputs do not affect this marginal identity. Right-only absorption in every output preserves it. The energy and fixed-\(R\) compactness argument in chiral-absorption.md is unchanged.

Take \(L\to\infty\) first with \(R\) fixed. On any subnet where the compatible proper-interval coefficient restrictions converge to \(\varphi\), (22) gives

$$
\varphi_R^{\mathrm{out}}=\varphi|_{I_R}\circ T_R.
\tag{23}
$$

Then let \(R\to\infty\) along the prescribed exhaustion. The protected anchored core algebras increase, and their exact preservation is (19). Identifying their inductive coefficient state with the chosen limiting state, and matching its standard-form affinity to the physical square-root pairing, are the separate representation statements handled by the companion coefficient-algebra and gauge-affinity arguments. The surgery itself leaves no complementary holonomy or field in the dual map (17).
