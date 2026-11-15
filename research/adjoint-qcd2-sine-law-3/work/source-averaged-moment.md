# Extensive source stability and averaged collar moment

Date: 2026-11-15. Status: a current-form estimate for arbitrary admitted neutral source states, beyond the cup image. A uniform auxiliary current embedding transfers the smooth-reference stability inequality to every level-\(N\) source current module and its amplifications. It gives an extensive lower bound, free-current and positive low-electric moment bounds, and location-averaged collar stress, smooth-electric and endpoint Casimir bounds. Auxiliary fermions are used only to prove a quadratic-form inequality; no auxiliary local operation, mass insertion or center action replaces the physical source. The derivation awaits independent review.

## Source form and current embedding

Fix \(N\), \(g>0\), and \(L\geq g^{-1}\). Let \(H_{\mathrm s}^{\mathrm{loc}}(L)\) be the massless closed current/rotor form of [source-bundle.md](source-bundle.md), with the original local scalar convention. Put

$$
K_{\mathrm s}=L_{0,L}+L_{0,R}.
\tag{1}
$$

The two current levels are \(N\), the vector anomaly cancels, and the source has its genuine periodic SU(\(N\)) gauge action. The current representation may be a finite sum of integrable modules or an arbitrary orthogonal amplification of such modules. Compact resolvent is unnecessary for the estimates below.

The [auxiliary realization](affine-source-realization.md) gives, for every integrable chiral label \(\lambda\), an isometric current intertwiner \(I_\lambda\) into \(N\) families of \(N\) complex NS fermions. Its global free zero mode satisfies

$$
L_0^{\mathrm{aux}}I_\lambda
=I_\lambda(L_0^{\mathrm s}+\kappa_\lambda),
\qquad
0\leq\kappa_\lambda\leq\frac{N(N-1)}2.
\tag{2}
$$

For both chiralities, use the same auxiliary vector gauge representation. Orthogonal copies retain every source multiplicity. Because the integrable label set is finite and the bound in (2) is uniform, the resulting current embedding \(I\) has constants depending only on \(N\), including on infinite amplifications.

This is a bundle embedding. The complete periodic vector gauge actions are intertwined, so the same mechanical connection, residual Gauss constraint, Weyl and coroot transitions are intertwined. Both covariant free energies have the same linear current and affine anomaly terms. Hence, on the embedded subspace,

$$
I^*H_{\mathrm{aux}}^{\mathrm{loc}}I
=H_{\mathrm s}^{\mathrm{loc}}+L^{-1}B_{\mathrm s},
\qquad \|B_{\mathrm s}\|\leq C_N.
\tag{3}
$$

Here \(H_{\mathrm{aux}}^{\mathrm{loc}}\) is the massless auxiliary free-fermion kinetic energy plus the **same diagonal-current** gauge form. The bounded multiplicity operator \(B_{\mathrm s}\) contains the shifts (2) and the free cylinder Casimir difference. It is not a new physical counterterm.

In particular the electric ultraviolet contraction is unchanged: it depends on the diagonal affine level, not on the auxiliary free central charge. A different convenient auxiliary vacuum subtraction may be used in the proof only after its finite conversion to the original local subtraction is retained. That conversion is \(O_N(g^2L)\), as checked below.

Equation (3) is a global current-form identity. The nonzero local coset-stress leakage in affine-source-realization.md does not invalidate it. Conversely, (3) does not transport a local auxiliary CAR channel to the source, identify its full punctured fermions, or fix the nonliftable center winding. None of those identifications is used here.

## Smooth-reference stability in the auxiliary space

Use the reference symbol from [soft-reference-occupied.md](../../adjoint-qcd2-sine-law-2/work/soft-reference-occupied.md),

$$
b_g(p)=\frac{g^3}{p^2+g^2},
\qquad
\epsilon_g(p)=\sqrt{p^2+b_g(p)^2},
\qquad
F_g^{\mathrm{aux}}=d\Gamma(\epsilon_g).
\tag{4}
$$

This is a Fock coordinate, with no physical mass added. The massless auxiliary Hamiltonian remains the one in (3). The checks needed to apply the earlier stability argument are as follows.

* There are finitely many complex fermion species and fixed finite fundamental charge matrices. The weighted CAR estimates use their operator and Hilbert–Schmidt norms, so changing from the original adjoint Majoranas changes only \(C_N\).
* The \(N\) diagonal fundamental families have exactly the source current level. Their auxiliary chiral-current occupation sum is bounded by the free oscillator energy: the diagonal Sugawara zero mode is bounded by the full free zero mode because the commuting coset energy is nonnegative.
* The reference has \(\epsilon_g\geq c_*g\), \(\sum_p\|U_g(p)-1\|_{\mathrm{HS}}^2\leq C_N(1+gL)\), and ultraviolet difference \(U_g(p)-1=O(g^3|p|^{-3})\). Thus its physical massless vacuum free energy is \(O_N(g^2L)\), and no logarithmically divergent physical free-energy expectation is introduced.
* The diagonal vector-current vacuum contraction obeys \(v_{g,L}(q)\leq C_NL\min(q^2/g,|q|)\). This uses the derivative of the smooth reference projector and the fixed charge matrices. It includes the vanishing of the soft covariant transfer before division by \(q^2\).
* At large transfer the leading contraction is the same level-\(N\) central term. Splitting at \(\Lambda=A_Ng\), with \(A_N\) sufficiently large and fixed, converts the auxiliary reference subtraction to the original physical-momentum subtraction by an extensive finite amount. The low contribution is bounded by \(C_Ng^2L[1+\log(\Lambda/g)]\); the summable high difference is bounded by the reference smoothing estimates. The fixed ratio \(\Lambda/g=A_N\) makes their sum \(C_Ng^2L\). A circle-mode subtraction containing an extra \(L\log L\) is not used.

The proof of extensive-stability.md then retains the positive low-electric form and gives

$$
H_{\mathrm{aux}}^{\mathrm{loc}}
\geq K_{\mathrm{rot}}^\nabla
+c_NF_g^{\mathrm{aux}}
+H_{C,<\Lambda}^{+}
-C_Ng^2L,
\qquad c_N>0.
\tag{5}
$$

The physical lower-order free/reference difference is a bounded quadratic operator of norm \(O_N(g^2L)\), by the trace-class symbol \(b_g(D)\). All potentially singular soft root squares remain in \(H_{C,<\Lambda}^{+}\). Exact zero Cartan modes remain constraints; no inverse is assigned to them.

The rotor in (5) is the same electric form in the reference coordinate, including the differentiated Fock-frame connection. Its pullback through \(I\) is therefore the original source rotor. The estimate holds before the residual singlet restriction wherever that full-current comparison form is defined. Explicit additional nonnegative source squares can be retained or dropped for a lower bound; an unidentified source-current cross term is not covered.

Restrict (5) to \(I\Psi\) and use (3). Since \(L^{-1}\leq g^2L\), this proves

$$
\boxed{\quad
H_{\mathrm s}^{\mathrm{loc}}
\geq K_{\mathrm{rot}}^\nabla
+c_N I^*F_g^{\mathrm{aux}}I
+H_{C,<\Lambda}^{+}
-C_Ng^2L.
\quad}
\tag{6}
$$

The expression \(I^*F_g^{\mathrm{aux}}I\) is a positive compressed form. The auxiliary reference operator need not preserve the embedded current subspace.

The free-reference comparison and (2) also give, as forms,

$$
\frac{K_{\mathrm s}+1}{L}
\leq C_N I^*F_g^{\mathrm{aux}}I+C_Ng^2L.
\tag{7}
$$

For a constant-Cartan background, the bounded holonomy linear term is absorbed using \(J_0^2\leq C_NK_{\mathrm s}\); it changes only the constants in (7). Combining (6) and (7),

$$
\boxed{\quad
K_{\mathrm{rot}}^\nabla+H_{C,<\Lambda}^{+}
+\frac{K_{\mathrm s}+1}{L}
\leq C_N\bigl(H_{\mathrm s}^{\mathrm{loc}}+C_Ng^2L\bigr).
\quad}
\tag{8}
$$

In particular,

$$
\boxed{\qquad H_{\mathrm s}^{\mathrm{loc}}(L)\geq-C_Ng^2L,
\qquad L\geq g^{-1}.\qquad}
\tag{9}
$$

Neither (8) nor (9) depends on affine multiplicity. Thus (9) also applies to a growing complementary current circle in the reclosure construction, once its whole-circle current stress is the canonical positive-energy Sugawara form and its remaining source terms are the identified nonnegative squares. Local normality alone, without that current-energy identification, is not substituted for this premise.

## Near-ground source family

For the ordinary NS source class of [source-ground-floor.md](source-ground-floor.md), put

$$
\delta_L=\frac{\operatorname{Tr}\rho_L
(H_{\mathrm s}^{\mathrm{loc}}(L)-E_{\mathrm{NS}}(L))}{L}\geq0,
\qquad \operatorname{Tr}\rho_L=1.
\tag{10}
$$

The ordinary smooth-reference trial bound is \(E_{\mathrm{NS}}(L)\leq C_Ng^2L\); the half-integer Fourier grid does not change its physical-scale estimates. Equation (8) therefore implies

$$
\boxed{\quad
\operatorname{Tr}\rho_L
\bigl(K_{\mathrm{rot}}^\nabla+H_{C,<\Lambda}^{+}\bigr)
\leq C_N(g^2+\delta_L)L,
\qquad
\operatorname{Tr}\rho_L K_{\mathrm s}
\leq C_N(g^2+\delta_L)L^2.
\quad}
\tag{11}
$$

No cup-image assumption and no translation invariance enter (11). The analytic estimates (6)–(9) apply more generally whenever the current form has the stated realization; the NS floor is used here only to supply the nonnegative excess density (10).

## Averaged local stress and physical workspace

Fix a collar width \(\ell=\kappa/g\), with \(\kappa>0\) fixed, and \(L\) sufficiently large compared with \(\ell\). Let \(\chi_b\) be a translated fixed smooth collar profile. The whole-circle source current stress is defined even where its full fermion description is punctured. Its covariant local quantum-energy inequality gives a positive shifted form

$$
\mathcal S_b=T_{\mathrm s}^{\mathrm{cov}}(\chi_b^2)+C_{N,\chi}\ell^{-1}I\geq0.
\tag{12}
$$

The bound is the local stress inequality used in source-reclosure.md, applied in the parallel current frame. The finite constant-Cartan gauge term is included in the covariant stress; its compact-holonomy remainder is absorbed in \(C_{N,\chi}/\ell\).

Integrating the profile over its location and using (7), (11) gives

$$
\frac1L\int_0^L
\operatorname{Tr}(\rho_L\mathcal S_b)\,db
\leq C_{N,\kappa}g\left(1+\frac{\delta_L}{g^2}\right).
\tag{13}
$$

On every collar avoiding the puncture, perform the **actual source-CAR** extraction into the ordinary adjoint workspace of source-reclosure.md. Its point-split stress identity and the smooth reference comparison give

$$
\operatorname{Tr}\rho_LF_{g,\mathrm w}(b)
\leq \operatorname{Tr}\rho_L\mathcal S_b
+C_{N,\kappa}g.
\tag{14}
$$

This workspace uses the source's local adjoint fermions. It is unrelated to the auxiliary fundamental fermions used in (2)–(8).

Both sides of (14) after the displayed shift are nonnegative. Consequently the integral over allowed collar locations is bounded by the full integral in (13). Excluding an \(O(\ell)\) set around the puncture changes normalization by at most a fixed factor for large \(L\). Thus the location-averaged physical workspace energy is \(O_{N,\kappa}(g(1+\delta_L/g^2))\).

Equation (13) is an average, not a bound on a preassigned collar in an arbitrary state. If the state is stationary under the actual source spatial implementation, the same local stress expectation is constant under allowed translations, yielding the corresponding fixed-collar bound. Otherwise the positive cost density permits selection of good locations.

## Averaged smooth electric norm

Let \(\mathcal E_\ell(b)\) be an electric average over a collar, with all components transported to the same anchor. Use either the interval mean or a fixed smooth profile with bounded \(L^1\) norm and Fourier multiplier

$$
|b_\ell(q)|\leq C_\kappa\min(1,(\ell|q|)^{-1}).
\tag{15}
$$

The exact gauge-covariant location average is the one in [averaged-electric.md](../../adjoint-qcd2-sine-law-2/work/averaged-electric.md). Its nonzero-mode contribution is

$$
\frac1{L^2}\sum_{\alpha,n:q_{n,\alpha}\ne0}
\frac{|b_\ell(q_{n,\alpha})|^2}{q_{n,\alpha}^2}
\operatorname{Tr}\rho_L\,Q_{n,\alpha}^\dagger Q_{n,\alpha},
\qquad q_{n,\alpha}=\frac{2\pi n+\alpha(h)}L.
\tag{16}
$$

The Cartan mean-electric contribution is bounded by \(\operatorname{Tr}\rho_LK_{\mathrm{rot}}^\nabla/(g^2L)\). The low part of (16), including every shifted Weyl-wall mode, is bounded by \(C\operatorname{Tr}\rho_LH_{C,<\Lambda}^{+}/(g^2L)\).

For clarity, the high estimate needs no global source CAR realization. Enlarge each root weight to a scalar color-independent envelope \(w_n\), with

$$
w_n\leq
C\frac{L^2}{n^2}
\min\left(1,\frac{L^2}{\ell^2n^2}\right),
\qquad n>R,\quad R\asymp\Lambda L.
\tag{17}
$$

The paired raw current satisfies the level-\(N\) Sugawara bound

$$
\sum_{n>R}w_n\sum_A\|Q_n^A\Psi\|^2
\leq C_N\Bigl((\sup_{n>R}w_n)
\langle K_{\mathrm s}\rangle_\Psi
+\sum_{n>R}n w_n\,\|\Psi\|^2\Bigr).
\tag{18}
$$

Indeed \(Q_n=J_{n,L}+\bar J_{-n,R}\); the two annihilation sums are bounded by \(K_{\mathrm s}\), and reversing the creation sum adds exactly its affine central term. The scalar color envelope avoids a spurious zero-mode bracket. Bounded holonomy shifts alter only \(C_N\).

Equations (17)–(18) yield

$$
\frac1{L^2}\sum_{n>R}w_n
\operatorname{Tr}\rho_L\,Q_n^\dagger Q_n
\leq
\frac{C_N}{\Lambda^2L^2}
\operatorname{Tr}\rho_LK_{\mathrm s}
+C_{N,\ell\Lambda}.
\tag{19}
$$

The last constant is finite because the central tail is bounded by \(\sum_{n>R}n^{-1}\min(1,L^2/(\ell^2n^2))\). Without the smoothing in (15), that raw ultraviolet norm would diverge logarithmically.

Combining (11), (16), and (19), with \(\Lambda=A_Ng\) and \(g\ell=\kappa\), proves

$$
\boxed{\quad
\frac1L\int_0^L
\operatorname{Tr}\rho_L\|\mathcal E_\ell(b)\|^2\,db
\leq C_{N,\kappa}\left(1+\frac{\delta_L}{g^2}\right).
\quad}
\tag{20}
$$

The same proof treats the fixed smooth electric smearings occurring in the compensated endpoint generator, including a signed profile. Its \(L^1\) bound controls the low modes and its Fourier decay controls (19). The norm remains the actual positive squared electric average, not a renormalized unsmeared density.

## Endpoint cost density and growing complement

Take a fixed ordinary auxiliary with bounded reference energy and fixed center label, and retain the genuine output endpoint identities of endpoint-descent.md. The mixed collar current is controlled on the physical workspace by (14) and the inherited occupied vector-current estimate. The endpoint identity then gives, after averaging its location,

$$
\frac1L\int_0^L
\operatorname{Tr}\rho_L
\bigl(C_2(R_A(b))+C_2(R_B(b))\bigr)\,db
\leq C_{N,\kappa}\left(1+\frac{\delta_L}{g^2}\right).
\tag{21}
$$

This is an unconditional bound: no source-label conditioning is used, and arbitrary source correlations are retained. The finite auxiliary contribution is absorbed in \(C_{N,\kappa}\). The group generators must still be the actual gauge-compensated ones; (21) does not assign an endpoint representation to a merely smoothed current.

One can collect the nonnegative shifted stress, workspace energy divided by \(g\), smooth-electric norms and endpoint costs into a dimensionless collar cost \(\mathcal F_L(b)\), defined on allowed collar placements, such that

$$
\boxed{\quad
\int \operatorname{Tr}\rho_L\mathcal F_L(b)\,db
\leq C_{N,\kappa}L
\left(1+\frac{\delta_L}{g^2}\right).
\quad}
\tag{22}
$$

For a window of length \(R\), its integral is bounded by the full positive integral. Therefore some location in that window has cost at most \(C_{N,\kappa}(L/R)(1+\delta_L/g^2)\). Two separated windows give two such collars with the same summed order of cost. This is a selection from the actual state, not an assumption of local translation invariance.

At the same time, (9) gives the extensive lower bound for a complementary current circle of length \(O(R)\):

$$
H_{\mathrm{comp}}^{\mathrm{loc}}\geq-C_Ng^2R,
\qquad R\geq g^{-1},
\tag{23}
$$

under the current-energy and source-square premise stated after (9). Consequently the analytic costs in a mesoscopic reclosure have the form \(O_{N,\kappa}(g^2R+gL/R)\) for a bounded near-ground density. Choosing \(R\to\infty\), \(R/L\to0\), and \(gR\to\infty\), for example \(R=\sqrt{L/g}\), makes them subextensive. The geometry, spin signs, actual center calibration and long-core observable comparison are separate inputs to such a reclosure theorem.

The advance here is the uniform source stability and positive total collar-cost estimate (22), which were previously obtained only by intertwining a cup image. No finite-circle ground derivative, nonzero mass response or sine coefficient follows from these moment bounds alone.
