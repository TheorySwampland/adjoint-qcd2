# Inverse-free variation of the odd mass cofactor

Date: 2026-11-15.

Status: a local inserted-amplitude theorem in an odd mod-two component. The massless two-fermion cofactor has real rank at most two. Its gauge variation has a polynomial inverse-free bound, including the additional four-field Ward contacts. This gives trace-class rough convergence, weak-area integrability, and the positive scalar-mass cofactor on the same enhanced gauge approximation. The physical bounded-band insertion can then be removed by monotone convergence and the inherited thermal form estimate. The actual twisted gauge law and the relative spin/center phase must still be supplied by their separate sewing construction; neither is selected by this local estimate.

The intended application is even \(N\) and primitive odd center flux, with at least one antiperiodic torus spin cycle. The local estimate holds throughout an odd mod-two component. In nonprimitive components with at least three protected complex zero modes the linear cofactor vanishes, as already established in [odd-flux-cofactor.md](odd-flux-cofactor.md).

Follow-up: [canonical-primitive-cofactor.md](canonical-primitive-cofactor.md) supplies the actual twisted history, fixed component normalization, all-area replica integrability, and physical mass-source passage. Its normalized-reference formula retains the pure-gauge factor and one common deterministic scalar explicitly.

## The unnormalized two-point operator

Fix one smooth real adjoint connection on the actual spin/center bundle. Retain the smooth normalization inherited from the canonical temporal amplitude, including the prescribed component phase. Write \(Z_A\) for the massless amplitude and \(G_A\) for its unnormalized two-fermion kernel, with the convention that

$$
\delta\operatorname{Pf}(D_A)
=\frac12\operatorname{Tr}(G_A\,\delta D_A)
\tag{1}
$$

at a finite compatible cutoff. Equations involving the continuum kernel are the corresponding smooth renormalized identities, with the same fixed normalization. No division by \(Z_A\) is made.

In an odd component \(Z_A=0\) for every massless connection. The Schwinger–Dyson identity consequently reads

$$
D_AG_A=G_AD_A=0.
\tag{2}
$$

The genuine spin and center seam is part of the domain in (2). A merely commuting abstract unitary would not establish this global equation.

Let \(J\) be the fixed real spin complex structure. The finite-dimensional minor identity in odd-flux-cofactor.md implies a stronger rank statement than compactness. If \(\dim_{\mathbb C}(\ker D_A,J)=1\), the two-point cofactor is supported on that one complex line; if the dimension is at least three, the two-point cofactor is zero. Therefore

$$
\boxed{\qquad \operatorname{rank}_{\mathbb R}G_A\leq2.\qquad}
\tag{3}
$$

One may derive (3) by a finite low spectral window and its invertible complement. The low odd complex skew matrix has a Pfaffian-minor vector \(v\). Its real two-point cofactor is the rank-two operator obtained from \(\overline v\,\overline v^{\dagger}\), multiplied by the nonzero complementary Pfaffian factor. When there are at least three complex zero modes every component of \(v\) vanishes. This also proves the statement across a larger kernel; it does not assume a uniform nonzero spectral gap.

The ordinary CAR heat-trace estimate with the actual unitary center closure gives, for spacetime smearing on a fixed torus,

$$
\|G_A\|_{L^2\to L^2}\leq C_{N,L,T},
\qquad
\|G_A\|_{\mathcal S_1}\leq2C_{N,L,T}.
\tag{4}
$$

For example, the two-time CAR bound is \(C\|f_t\|_2\|h_s\|_2\); integrating time and using Cauchy–Schwarz supplies the fixed-torus operator bound. Equation (3) supplies the trace norm. This is the *bare smooth-history* bound, before multiplying by a divergent cutoff scalar. It is not an unrestricted-coupling bound on the final gauge integral.

For a bounded complex-linear Hermitian profile \(W\), the positive-mass pencil is \(D_A-mJW\). With the positive-mass component orientation,

$$
C_A(W)=-\frac12\operatorname{Tr}_{\mathbb R}(G_AJW).
\tag{5}
$$

Equivalently, there is a positive complex rank-at-most-one operator \(H_A\) on the \(J\)-complex spinor space such that

$$
C_A(W)=\operatorname{Tr}_{\mathbb C}(H_AW),
\qquad H_A\geq0,
\qquad \operatorname{rank}_{\mathbb C}H_A\leq1.
\tag{6}
$$

Its nonzero eigenvalue is the sum of squared chiral Pfaffian minors in the inherited normalization. Equations (4)–(6) give a cutoff-independent bare bound

$$
|C_A(W)|\leq C_{N,L,T}\|W\|.
\tag{7}
$$

In particular a local bounded scalar mass profile has a finite coincident insertion without a new inverse or ultraviolet subtraction. The finite rank in (3), rather than a diagonal trace estimate for a generic Dirac inverse, is essential here.

## Four-field Ward contact

To control gauge variation, fix two external spacetime smearings \(f,h\), and denote by \(H_A^{f,h}(x,y)\) the unnormalized four-fermion kernel with the two other legs at \(x,y\). The CAR/Schatten heat estimate gives

$$
\|H_A^{f,h}\|_{L^2\to L^2}
\leq C_{N,L,T}\|f\|_2\|h\|_2.
\tag{8}
$$

No boundedness claim on the full four-point tensor as an operator on a Hilbert tensor square is needed. Only the current-pair operator with the external legs fixed is used.

On a proper local Dirac chart, its Schwinger–Dyson equation has the form

$$
D_x H_A^{f,h}(x,y)
=G_A(f,h)\delta(x-y)
+f(x)(G_Ah)(y)-h(x)(G_Af)(y),
\tag{9}
$$

with the corresponding transpose/real-conjugation placements in the chosen Majorana convention. The right equation has the matching contacts. Their displayed signs can change with the ordering of the external fermions; their rank and estimates do not. These contacts must not be omitted by treating an external fermion pair as a full field intertwiner.

Use the polynomial local elliptic estimate of [local-source-amplitude.md](local-source-amplitude.md). Put \(Z=1+\|A\|_{C^{-\kappa}}\), with \(\kappa<1/6\). First applying that estimate to (2) gives the same local \(H^{-1/2}\to H^{1/2}\) bound for \(G_A\). The additional terms in (9) are finite-rank maps with one \(L^2\) factor and one \(H^{1/2}\) factor. They therefore map \(H^{-1/2}\) into \(H^{-1/2}\), with norm bounded by \(CZ^M\|f\|_2\|h\|_2\). Applying the local estimate in both variables gives

$$
\|P^{-1}\sigma H_A^{f,h}\sigma P^{-1}\|
\leq C_\sigma Z^M\|f\|_2\|h\|_2,
\tag{10}
$$

where \(P\) has order \(-1/2\) and \(\sigma\) is a protected cutoff. This is the same strength of cofactor bound used in the source variation theorem.

The local parametrix iteration makes the extra contact explicit. With \(S\) the smooth reference parametrix, \(V=D_A-D_{\rm ref}\), and \(E_{f,h}\) denoting the last two terms of (9), the first two Born steps have, in addition to the usual bulk and collar remainder, the term

$$
(S-SVS)E_{f,h}.
\tag{11}
$$

When contracted with \(\delta V\), this consists of pairings such as \(\langle G_Ah,\delta V S f\rangle\) and \(\langle G_Ah,\delta V SVS f\rangle\). They are finite: \(Sf\in H^1\), \(SVSf\in H^{1/2}\), \(G_Ah\in H^{1/2}\) locally, and the existing multiplication bound sends \(H^{1/2}\) to \(H^{-1/2}\) under \(\delta V\in C^{-\kappa}\). Their bound is polynomial in \(Z\), linear in \(\|\delta A\|_{C^{-\kappa}}\), and bilinear in \(\|f\|_2,\|h\|_2\).

The remaining two-Born bulk term has three Schatten-three factors, exactly as in local-source-amplitude.md, while its collar term is off diagonal. A low-mode parametrix remainder on the odd bundle is smoothing and is retained. These terms satisfy the same bound using (10). Thus the universal current quadratic \(\mathcal Q_M(A)\), with its original Majorana coefficient and finite reference convention, gives

$$
\boxed{\qquad
\|\delta G_A+\delta\mathcal Q_M(A)G_A\|_{L^2\to L^2}
\leq C Z^{M'}\|\delta A\|_{C^{-\kappa}}.
\qquad}
\tag{12}
$$

The scalar in (12) is the ordinary current quadratic subtraction. The mass legs create the finite-rank contacts (11), not a new divergent mass-current scalar. A finite partition of unity globalizes (12), using the actual spin/center transition and the same nested collar treatment as the source theorem.

## Trace norm of the variation

The operator in (12) has real rank at most four. On the minimal-kernel stratum this follows by differentiating the rank-one complex form in (6): its derivative has complex rank at most two. At a larger kernel, the finite-window Pfaffian-minor vector vanishes, and its rank-one quadratic cofactor has zero first derivative. The invertible complementary factor and the finite-window inclusion do not change that conclusion. Consequently

$$
\operatorname{rank}_{\mathbb R}
\bigl(\delta G_A+\delta\mathcal Q_M(A)G_A\bigr)\leq4.
\tag{13}
$$

This argument uses a spectral window only locally around a fixed connection. It asserts no uniform lower bound on a nonzero Dirac eigenvalue. Equations (12)–(13) give the trace-class estimate

$$
\boxed{\qquad
\|\delta G_A+\delta\mathcal Q_M(A)G_A\|_{\mathcal S_1}
\leq C Z^{M'}\|\delta A\|_{C^{-\kappa}}.
\qquad}
\tag{14}
$$

For a varying bounded profile \(W\), (5), (7), and (14) imply

$$
|\delta C_A(W)+\delta\mathcal Q_M(A)C_A(W)|
\leq C Z^{M'}\|W\|\|\delta A\|_{C^{-\kappa}}
+C\|\delta W\|.
\tag{15}
$$

The constants do not grow with the rank of a mass-band projection as long as \(\|W\|\leq1\). Its actual transport may still have its own operator-norm variation, represented by the last term; a gauge-dependent band must not be frozen independently of that transport.

## Rough cofactor on the same enhancement

Let \(A_n\) be a coupled real approximation on the fixed odd bundle, with compatible local gauges, the prescribed common scalar \(c_n\), and the centered quadratic interpolation control already used for the ordinary source amplitude. Put

$$
\widetilde G_n=e^{c_n}G_{A_n},
\qquad
\widetilde C_n(W_n)=e^{c_n}C_{A_n}(W_n).
\tag{16}
$$

Along a common-bundle interpolation, (14) gives

$$
\frac d{ds}\widetilde G_s
=e^{c_s}\bigl(\dot G_s+\dot{\mathcal Q}_M G_s\bigr)
-\frac d{ds}(\mathcal Q_M-c_s)\,\widetilde G_s.
\tag{17}
$$

The bare trace-class envelope is (4), and the first term is polynomially controlled by (14). Therefore the same good-stratum and complement estimate as in local-source-amplitude.md applies in \(\mathcal S_1\). Whenever the supplied gauge family has the ordinary source's positive increment rate and weak-area margin, it proves

$$
\widetilde G_n\longrightarrow\widetilde G
\quad\text{in every finite }L^p(\mathcal S_1),
\qquad
\sup_n\mathbb E\|\widetilde G_n\|_{\mathcal S_1}^p<\infty.
\tag{18}
$$

The conclusion includes current-dependent canonical gauge approximants once their actual twisted chart, bridge, and sewing data satisfy those same geometric estimates. This note supplies the inserted amplitude estimate; it does not infer those data from the ordinary untwisted theorem.

For bounded \(W_n\to W\) in operator norm, (18) gives

$$
\widetilde C_n(W_n)\longrightarrow
C_A(W):=-\frac12\operatorname{Tr}_{\mathbb R}(\widetilde GJW)
\quad\text{in every finite }L^p.
\tag{19}
$$

Strong convergence of a uniformly bounded family also suffices pointwise against the trace-class limit. The positive cone and the rank bound pass to the limit. Thus the rough mass cofactor is a positive linear functional on bounded nonnegative complex-linear mass profiles, represented by a positive complex rank-at-most-one operator \(H_A\). The massless resolvent identity and norm-resolvent convergence imply \(D_A\widetilde G=\widetilde G D_A=0\) for the actual closed rough operator.

There is no loss of positivity through a kernel jump. On a rough connection with exactly one complex zero mode, isolate that mode with a spectral window. The complement has no zero eigenvalue. Its regularized determinant factor is nonzero by Schatten-three continuity and the Fredholm determinant criterion; the prescribed finite centered-quadratic exponential is finite and strictly positive. The nonzero quaternionic-window transition factor has the positive orientation already established in massless-pfaffian-orientation.md. Hence, after the specified positive-mass component phase is supplied,

$$
\boxed{\qquad
C_A(W)=\mathcal N(A)\langle u,Wu\rangle,
\qquad 0<\mathcal N(A)<\infty,
\qquad \|u\|=1.
\qquad}
\tag{20}
$$

This supplies the finite nonzero normalization required in [rough-holomorphic-cap.md](rough-holomorphic-cap.md). It applies to that cap once its enhancement and component normalization are the ones used in (16). A holomorphic kernel argument alone would not have supplied \(\mathcal N(A)\).

## Probability limit at arbitrary area

There is also an arbitrary-coupling *probability* construction which does not extend the weak-area estimate (18). It is useful before applying a separate canonical replica bound.

Choose a fixed smooth reference on this same spin/center bundle and add a fixed nonzero scalar mass to make its real skew Dirac operator invertible. Use that operator only as an elliptic reference. In symmetrized coordinates the physical mass pencil has the Fredholm factor

$$
d_n(m)=\det{}_3(I+K_n+mB_n),
\qquad
K_n\longrightarrow K\text{ in }\mathcal S_3,
\qquad B_n\longrightarrow B\text{ in }\mathcal S_3.
\tag{20a}
$$

Here \(B_n\) is the symmetrized insertion of \(-JW_n\), with the same fixed factors of \(i\) as the chosen Hermitian reference convention. A bounded \(W_n\to W\) in operator norm suffices: the two order-minus-one-half reference factors belong to \(\mathcal S_6\), so their product with a bounded mass kernel belongs to \(\mathcal S_3\). For \(W=I\) this coefficient is fixed. The convergence in (20a) is in probability on the supplied enhanced connection approximation. Entire continuity of the regularized determinant and Cauchy's formula give

$$
d_n''(0)\longrightarrow d''(0)
\quad\text{in probability}.
\tag{20b}
$$

More explicitly, convergence in \(\mathcal S_3\) gives uniform convergence on every fixed complex mass circle after passage to almost-sure subsequences, and the Cauchy integral for the second derivative passes to that limit. This requires no inverse of the interacting operator.

The massless operator in the odd component has real kernel dimension at least two. Its complexified Fredholm determinant therefore has a zero of order at least two along every analytic mass pencil:

$$
d_n(0)=d_n'(0)=0.
\tag{20c}
$$

The same statement holds at the rough limit. It follows either from a finite spectral-window reduction or from the norm-resolvent odd-index realization. A larger kernel simply makes the relevant coefficient vanish. Compatible finite fermion windows retain this zero before their removal; it is not an approximate small number multiplying a divergent counterterm.

Write the smooth renormalized Dirac amplitude near zero mass in its matched reference convention as

$$
\mathcal D_n(m)
=a_b(m)\,e^{-q_{D,n}(0)}e^{r_n(m)}d_n(m),
\qquad r_n(0)=0.
\tag{20d}
$$

The nonzero factor \(a_b(0)\) is fixed by the actual CAR-sewn reference normalization on this bundle. It is not a freely chosen topological constant. The function \(r_n\) collects the mass-dependent linear and quadratic Born terms and any prescribed mass counterterm; their derivatives need not have a cutoff limit for the following identity. Equation (20c) gives exactly

$$
\boxed{\qquad
\frac12\mathcal D_n''(0)
=\frac{a_b(0)}2e^{-q_{D,n}(0)}d_n''(0).
\qquad}
\tag{20e}
$$

Every derivative of \(a_b\) or \(r_n\) multiplies \(d_n(0)\) or \(d_n'(0)\) and is identically absent. The gauge quadratic at zero mass remains, with \(q_D=2q_M\) and its specified finite reference conversion. A mass-dependent normalization cannot be used to alter the cofactor coefficient.

The positive-mass oriented Majorana amplitude satisfies \(\mathcal F_n(m)=m\widetilde C_n(W_n)+O(m^2)\), and \(\mathcal D_n=\mathcal F_n^2\). Therefore

$$
\widetilde C_n(W_n)^2
=\frac12\mathcal D_n''(0).
\tag{20f}
$$

At arbitrary fixed coupling and torus area, the existing enhanced probability construction supplies a finite limit of \(q_{D,n}(0)\). Equations (20b), (20e), and (20f) consequently give convergence in probability of the cofactor square. Each approximating cofactor is nonnegative for \(W_n\geq0\), with the component phase kept fixed. Taking its nonnegative square root proves cofactor convergence in probability through every additional zero mode. The limit agrees with (19) wherever the weak-area \(L^p\) construction applies, because both are limits of the same normalized smooth cofactors.

This argument supplies no uniform-integrability estimate at arbitrary area. Convergence of the integrated canonical cofactor there still needs the separate replica or thermal bound. In particular, (18) has not been promoted from weak area to all area by this determinant calculation.

## Physical band and the thermal trace

At fixed physical band \(Q\), use the actual bounded mass insertion \(V_Q^{\rm low}\) from [mass-domain.md](../../adjoint-qcd2-sine-law-2/work/mass-domain.md), with its nonnegative covariant weights \(1-\chi(q/Q)\). In the smooth Euclidean history its one-particle scalar mass kernel is \(W_Q\), transported by the same actual gauge frame. It is positive, complex linear, and bounded by the identity. Choose the cutoff profile so that

$$
0\leq W_Q\leq W_{Q'}\leq I\quad(Q\leq Q'),
\qquad W_Q\longrightarrow I\text{ strongly}.
\tag{21}
$$

Every instantaneous covariant zero mode is retained. The inherited fixed normalization converts this kernel to \(V_Q^{\rm low}\); no free rescaling of the Euclidean mass is introduced. A normal-ordering identity term contributes a multiple of \(Z_A=0\) in this odd component.

For each fixed \(Q\), the canonical temporal construction permits this bounded insertion before removing the spatial gauge cutoff. Equation (19) supplies its cofactor limit once the actual twisted canonical/geometric gauge law and the smooth spin phase have been matched. In that setting the identity has the original Duhamel normalization,

$$
\int C_A(W_Q)\,d\mu_b(A)
=-\epsilon_b\int_0^T
\operatorname{Tr}\!\left(
U_b e^{-(T-t)H_0}V_Q^{\rm low}e^{-tH_0}
\right)dt.
\tag{22}
$$

For a time-independent mass source, cyclicity makes the right side \(-T\epsilon_b\operatorname{Tr}(U_bV_Q^{\rm low}e^{-TH_0})\). Its sign and phase are those of the actual seam, not a choice made by the estimate (14). Relative finite spin/bundle normalization is retained in both sides of (22).

In (22), the gauge integral is the fully matched unnormalized one. If \(\mu_b\) is instead the normalized positive reference law of center-twisted-history.md, multiply its expectation by the explicit \(Z_{b,T}^{\rm rad}\) and common deterministic conversion in canonical-primitive-cofactor.md. Neither factor is a freely selected relative flux normalization.

The limit \(Q\to\infty\) on the Euclidean side is monotone:

$$
C_A(W_Q)\uparrow C_A(1),
\qquad
\int C_A(W_Q)d\mu_b\uparrow\int C_A(1)d\mu_b.
\tag{23}
$$

No uniform inverse moment or interchange of a mass derivative with a volume limit is used. Finiteness and identification of the canonical limit follow from the inherited high/low derivative form estimate at fixed \(N,L,T\). Its operator estimates before restricting to a ground eigenspace bound the remainder by

$$
|\mathfrak v_Q-V_Q^{\rm low}-b_QI|
\leq C_{N,L,g}Q^{-1/2}\,\mathcal G
\tag{24}
$$

as a continuous quadratic form, for a fixed comparison energy \(\mathcal G\). The weighted-current and rotor estimates are those in [current-cone.md](../../adjoint-qcd2-sine-law-2/work/current-cone.md#projected-derivative-as-a-physical-band-limit). The scalar \(b_Q\) is retained. Since \(\operatorname{Tr}(\mathcal G e^{-TH_0})<\infty\), (24) is summable against the Gibbs trace. In a center-twined trace its absolute error is bounded by the same positive energy trace, while the scalar term multiplies \(\operatorname{Tr}(U_be^{-TH_0})=0\).

Only valid finite-split commutators are used: changing two finite splits gives a bounded finite-mode generator preserving the common form domain and the center action. Its thermal commutator trace vanishes by cyclicity. An undefined infinite high-mode commutator is not discarded separately. Thus the fixed-circle inserted trace converges to the centered analytic mass derivative in the inherited convention. Equation (23) then identifies the full scalar cofactor integral with that derivative after (22) has been supplied.

The remaining bulk task is unchanged: neither a positive finite-volume cofactor nor this local inserted matching proves a uniform cap/exterior comparison or a nonzero density as the torus grows. The result here removes the inverse and ultraviolet-contact obstacles from the one-mass odd-component amplitude, with its actual normalization kept explicit.
