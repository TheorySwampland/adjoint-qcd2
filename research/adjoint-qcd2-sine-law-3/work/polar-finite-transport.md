# Finite polar transport from electric infrared tightness

Subsequent update, 2026-11-15: [current-fixed-algebra.md](current-fixed-algebra.md) supplies bounded current-word equality for every charged tangent joining, with the two chiral orientations retained. Applying the transport proof below gives one-sided physical Haar equality at general rank. The [bilateral construction](bilateral-physical-cup.md) combines those identities into joint-orbit neutral orientation. At the pointed boundary, even CAR equals the current net, so both one-sided modulus comparisons hold for every charged phase and the quantitative bound \(A/g\leq\alpha_{2,1}\leq2A/g\) is now proved.

Date: 2026-11-15. Status: an all-rank finite-transport estimate for the original charged tangent families, followed by a physical Haar comparison when their bounded reflected CAR joining is canonical. The actual calibrated center and its inverse local winding factor are retained. The estimate removes the earlier weighted radial-capacity obstruction without a lower bound on a polar modulus. Combined with the pointed faithfulness and primary-return results, it excludes a zero charged slope at the dimension-one boundary. These new derivations and their inherited continuum inputs await independent review. No all-rank primary-return theorem or sine profile is inferred.

## Input and frame

Use the physical operator-amplitude realization of [tangent-cone.md](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md). All norms below include the normalized Clifford trace, Haar measure, and any retained classical ensemble label. Write

$$
Z_L=U_LP_L,\qquad P_L=|Z_L|,\qquad R_L=|Z_L^*|,
\qquad \mathcal D_{0,L}=o(L).
\tag{1}
$$

The two modulus ensembles are ordinary positive neutral tangent ensembles. The ensemble theorem in [electric-infrared-tightness.md](electric-infrared-tightness.md), including its equation (15), gives

$$
\|\nabla Z_L\|_2^2+\|\nabla P_L\|_2^2+\|\nabla R_L\|_2^2\longrightarrow0,
\qquad
\lim_{s\to\infty}\limsup_{L\to\infty}
\int|\widehat b(sp)|^2\,d\tau_{P_L,R_L}(p)=0
\tag{2}
$$

for every fixed smooth compactly supported profile \(b\). Here \(\tau_{P_L,R_L}=\tau_{P_L}+\tau_{R_L}\) is the original averaged electric covariance of the two ensembles. It has not been replaced by the covariance of their merged density.

In the fixed massless Ramond frame over the constant-Cartan section \(A_h=h/L\), the actual radial connection is zero. This is the \(U_0=I\) statement in [ramond-current-factor.md](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md) and the horizontal Cartan calculation in [source-bundle.md](source-bundle.md). Thus \(\nabla=\partial_h\) on the alcove in this frame. The nontrivial Weyl, coroot, and center transitions remain as fiber current actions.

## A vector Haar inequality

Normalize \(d\mu(h)=J(h)\,dh\) to have mass one on the fixed alcove \(\mathcal A\). There is a constant \(C_N<\infty\), independent of the fiber Hilbert space, such that

$$
\int_{\mathcal A}\|V(h)-\overline V\|^2\,d\mu(h)
\leq C_N\int_{\mathcal A}\|\partial_hV(h)\|^2\,d\mu(h),
\qquad \overline V=\int_{\mathcal A}V(h)\,d\mu(h).
\tag{3}
$$

Put \(\delta=\sqrt J\), with its positive interior sign. The Weyl denominator satisfies \(-\Delta\delta=|\rho|^2\delta\), vanishes on the alcove boundary, and is the positive Dirichlet ground function. For a scalar smooth interior \(v\), integration by parts gives

$$
\int|\nabla(\delta v)|^2\,dh
=\int J|\nabla v|^2\,dh+|\rho|^2\int J|v|^2\,dh.
\tag{4}
$$

The positive difference between the first two Dirichlet eigenvalues of the bounded alcove proves (3) on functions orthogonal to constants. The inherited zero-wall-capacity closure gives the same weighted Sobolev domain; it does not impose a zero boundary value on \(v\). Applying the scalar inequality componentwise proves (3) for arbitrary Hilbert-valued \(V\), including the classical ensemble Hilbert space. No inverse density or fiber dimension occurs.

Consequently \(Z_L,P_L,R_L\) are norm-close to their respective constant fiber means. A bounded kernel has an expectation error at most \(2\|T\|\|V-\overline V\|\), with the harmless additional normalization error if the mean is normalized. A measure-preserving alcove pullback fixes the constant mean and therefore obeys

$$
\|(\mathsf T-1)V_L\|\leq2\|V_L-\overline V_L\|\longrightarrow0.
\tag{5}
$$

This controls finite radial parallel transport in the actual frame. It does not make the full center action trivial: that action also contains the calibrated matter spectral flow.

## The original charged family controls a broad return

Let \(F\) rise smoothly from zero to one inside a fixed proper interval \(I\). Choose \(\theta\) rising from zero to one in \((1,2)\), and put \(b=\theta'\), so \(\int b=1\). For \(L\) large compared with \(s\), define on the cut circle

$$
f_L(x)=F(x)-x/L,\qquad
f_s(x)=F(x)-\theta(x/s),\qquad
g_{L,s}=f_L-f_s.
\tag{6}
$$

Both \(f_L\) and \(g_{L,s}\) are periodic Lie-algebra profiles. For \(p_n=2\pi n/L\ne0\), their difference has Fourier coefficient

$$
(g_{L,s})_n=\frac{\widehat b(sp_n)}{ip_nL}.
\tag{7}
$$

Fix a Cartan direction \(a\). Its vector-charge zero mode acts as zero by residual Cartan Gauss law. Let \(Q_V(g)\) denote the squared norm of the actual vector-current generator with profile \(ag\) on \(V\), equivalently its current commutator norm. The exact polar identity is a positive quadratic-form identity in that generator. Translation averaging, (7), and the Cartan Coulomb coefficient \(c_Eg^2/(Lp_n^2)\) give

$$
\begin{split}
Q_{Z_L}(g_{L,s})
&\leq \frac12\bigl[Q_{P_L}(g_{L,s})+Q_{R_L}(g_{L,s})\bigr]
+\frac{C_{N,a,b}}{g^2L}\mathcal D_{0,L}\\
&\leq C_{N,a}\int|\widehat b(sp)|^2\,d\tau_{P_L,R_L}(p)
+\frac{C_{N,a,b}}{g^2L}\mathcal D_{0,L}.
\end{split}
\tag{8}
$$

The first error bounds the nonnegative modewise polar remainder with \(\sup|\widehat b|^2\leq\|b\|_1^2\). Its coefficient is \(1/L\): the packet square has coefficient \(L^{-2}p_n^{-2}|\widehat b(sp_n)|^2\), whereas the energy remainder has coefficient \(c_Eg^2L^{-1}p_n^{-2}\). This estimates the original charged amplitude. For ensembles every term is summed before the estimate, so no branch probability is divided out.

Write \(\Gamma(u)\) for the genuine nonchiral vector implementation of a periodic SU(\(N\)) loop. Its two affine scalar cocycles cancel. The same-Cartan implementations in (6) therefore compose exactly, and \(|e^{it}-1|\leq|t|\) gives

$$
\boxed{\qquad
\lim_{s\to\infty}\limsup_{L\to\infty}
\|\Gamma(e^{iaf_L})Z_L-\Gamma(e^{iaf_s})Z_L\|=0.
\qquad}
\tag{9}
$$

The same holds for \(P_L,R_L\), with constants uniform for \(a\) in a fixed compact Cartan set. This compares actual finite-circle implementations, rather than implementations of a limiting automorphism up to a commutant unitary.

A constant color rotation is also controlled. For a root \(\alpha\), the \(n=0\) mode has momentum \(\alpha(h)/L\), and its electric covariance weight is proportional to \(|\alpha(h)|^{-2}\). Compactness of the alcove and the same polar remainder estimate imply

$$
\sum_\alpha\|Q_0^\alpha Z_L\|^2
\leq C_N\tau_{P_L,R_L}([-C_N/L,C_N/L])
+\frac{C_N}{g^2L}\mathcal D_{0,L}\longrightarrow0.
\tag{10}
$$

The Cartan zero modes vanish exactly. The wall is a null set; no inverse soft denominator is dropped. Exponentiating a finite product of generators proves \(\|[\Gamma(v)-1]Z_L\|\to0\) for each fixed \(v\in\mathrm{SU}(N)\), and similarly for the moduli.

## The calibrated compensated center

Fix a center power \(r\). In a constant-Cartan alcove convention its affine action is \(c_r(h)=w_rh+a_r\), with Weyl element \(w_r\) and \(e^{ia_r}=z^r\). The actual lift has the form

$$
(\mathsf C^rV)(h)=\Gamma(e^{ia_rx/L}w_r)V(c_r^{-1}h).
\tag{11}
$$

Its fiber implementation is independent of \(h\). Its phase is the regulator-calibrated one of [interval-gauge.md](interval-gauge.md), not a freely rephased spectral-flow intertwiner. Choose the genuinely local normalizer \(W_{r,I}=\Gamma(e^{ia_rF})\). Exact group multiplication gives

$$
\begin{split}
e^{ia_rx/L}w_r e^{-ia_rF}
&=e^{-ia_rf_L}\,d_{r,I}\,w_r,\\
d_{r,I}(x)&=e^{i(a_r-w_ra_rw_r^{-1})F(x)}.
\end{split}
\tag{12}
$$

The exponent difference is a coroot, so \(d_{r,I}\) is a fixed compact periodic SU(\(N\)) loop. Consequently

$$
\boxed{\qquad
\mathsf C^r W_{r,I}^{-1}
=\mathsf T_{c_r}\,
\Gamma(e^{-ia_rf_L})\,\Gamma(d_{r,I})\,\Gamma(w_r).
\qquad}
\tag{13}
$$

The inverse and pullback positions change together under the opposite wavefunction convention; (11) fixes the convention used here. Every matter factor on the right of (13) is a genuine periodic current action. The nontrivial Clifford multiplicity action of a single winding has canceled. Equality of CAR automorphisms alone would not prove this: it uses the same calibrated normalizer in the regulator identity.

For a bounded local coefficient \(b\), put \(b^{w_r}=\Gamma(w_r)b\Gamma(w_r)^*\). Move the last factor in (13) to the far right through \(b\), apply (10) on the ket, (5) on the bra, and (9) on the bra for the remaining Cartan loop. Then

$$
\lim_{s\to\infty}\limsup_{L\to\infty}
\left|
\omega_{Z_L}(\mathsf C^rW_{r,I}^{-1}b)
-\omega_{Z_L}\!\left(
\Gamma(e^{-ia_rf_s})\Gamma(d_{r,I})b^{w_r}
\right)
\right|=0.
\tag{14}
$$

The same formula holds for each modulus. At fixed \(s\), the second operator is supported in one fixed interval: its product loop has endpoint \(e^{ia_r}e^{-iw_ra_rw_r^{-1}}=1\). It is therefore a bounded current/right-field test, with no remaining holonomy pullback or center character.

Wilson dressing retains this conclusion. For the Cartan profile it commutes exactly with \(A_h=h/L\). For its color conjugates, the extra fixed-interval Wilson factors differ from one by \(O_I(L^{-1})\) in the smooth loop profile, uniformly on the compact alcove. The admitted local current second moments bound the resulting vector error. Constant anchor color conjugations are handled by (10), including their Haar average. These errors vanish at fixed \(I,s\), before the broad-return limit.

## The actual kernel core and normal completion

Equation (14) extends to the proper-interval gauge kernels of [physical-defect-adjoint.md](physical-defect-adjoint.md), rather than to an independently postulated algebra of arbitrary electric observables.

Choose the fixed collar chart \(A_h=hF'\). Its change from the constant-Cartan chart is the periodic current action

$$
S_{h,L}=\Gamma(e^{ih(F-x/L)}).
\tag{15}
$$

The actual parallel connection is the gauge transform by (15) of the zero radial connection; it is not set to zero again. Uniformity of (8) for bounded Cartan directions replaces (15), in averaged vector norm, by \(S_{h,s}=\Gamma(e^{ih(F-\theta(x/s))})\). This is a compact current loop at fixed \(s\). Equation (3) replaces each input constant-frame section by its constant mean. For a finite-rank regular-chart kernel, the remaining \(h,h'\) integrals are consequently bounded matrix elements of fixed-local current/CAR coefficients. For Schur-bounded kernels the errors are bounded by the Schur norm times those in (3) and (9). Graph transports use the corresponding one-variable integral, as in [polar-transport.md](polar-transport.md). Weyl and coroot changes retain their genuine periodic current factors. A flux-twisted kernel uses (13) for its nonliftable transition first.

The local completion must be uniform on the original families; normality of the limiting state alone would not suffice. Fix a protected interval and a larger block circumference. The aligned many-output extraction and right-only absorption of [chiral-absorption.md](chiral-absorption.md), equations (24)–(28), bound the averaged output energy at that fixed circumference. They preserve both chiralities on the protected core: the two-row CAR surgery is the identity there in both chiralities, and the right-only absorbing isometry is even and supported in the collar. It therefore commutes with the right core as well as the entire left algebra. Applying these identities jointly preserves each graded two-leg core polynomial; no independence of the two input legs is needed.

Compact resolvent makes the output density matrices precompact in trace norm. Restriction through this fixed core embedding makes the original averaged two-leg states norm-precompact on the protected local algebra. In particular their chiral marginals are uniformly normal. Cauchy–Schwarz bounds bounded strong-star local approximation errors by those marginal state norms. If two limiting joinings coincide on the bounded CAR algebra and are locally normal, norm-precompactness consequently makes their difference tend to zero in the norm of the fixed local normal state space: every norm-convergent subsequence has the same normal extension of its CAR limit. This also permits bounded local coefficients depending on \(L\); no operator convergence for such a coefficient is required.

Thus the fixed-\(s\) loops, bounded local coefficients, and compact parameter integrals above admit approximants before the circumference limit. At fixed \(s\), bounded strong-star approximation is first, \(L\to\infty\) second, and \(s\to\infty\) last. No \(L\)-dependent global loop is replaced by its pointwise local limit.

The argument starts on the regular-chart, bounded-spectral, finite-kernel core of physical-defect-adjoint.md. Its established interior exhaustion, current-valued chart covariance, and finite-propagation construction supply the bounded physical seed and compact time-filter completion. Radial averaging controls the gauge kernel; the fixed-local normal completion controls its matter coefficient. No modulus lower bound, scalar Harnack estimate, or assertion that \(W_{r,I}\) is an ordinary current operator is used.

## Haar comparison in the canonical equality case

Assume that the charged reflected joining and the two modulus joinings have the same canonical bounded CAR pairing in their actual anchored representations. The charged reflection includes its physical Klein/parity correction. [Pointed-polar-rigidity.md](pointed-polar-rigidity.md) supplies this premise when the charged minimum equals the negative neutral minimum in the pointed setting. For each positive neutral minimizing modulus, the same bounded-primary equality argument makes its own joining canonical.

The Haar range on a flux monomial is \(\mathsf C^r W_{r,I}^{-1}b\), with \(b\) in the fixed current/right-field coefficient algebra, by [twisted-adjoint.md](twisted-adjoint.md), equations (9b) and (12). Changing the winding profile changes \(b\) by a periodic current factor without changing the range. Its left coefficient is current even, as are all compact loop factors in (14)–(15). The charged joining's chiral parity correction therefore acts trivially on these tests; it cannot be dropped on a general primary test.

At fixed \(s\), canonical bounded-CAR equality identifies the charged and modulus expectations of the transformed tests in (14), including the kernel extension above. Letting \(s\to\infty\) yields

$$
\boxed{\qquad
\omega_Z\widehat{\mathscr E}
=\omega_P\widehat{\mathscr E}
=\omega_R\widehat{\mathscr E}
\quad\text{in this canonical equality case}.
\qquad}
\tag{16}
$$

This is not asserted for every charged tangent family. The all-rank estimates (3), (8), and (13) hold for those families, but identifying their bounded matter joining with the modulus joining is an additional premise. A current symmetric-\(L^2\) generator identity alone does not supply it.

## Strictness at the pointed boundary

At the dimension-one boundary, [pointed-primary-return.md](pointed-primary-return.md) proves \(A=-\beta_0>0\). Suppose the nontrivial charged slope were zero, equivalently \(\beta_1=\beta_0=-A\). Choose an ergodic charged minimizing phase and a realizing tangent family. The polar mass inequality makes both neutral modulus limits minimize the neutral response, and the bounded-primary theorem of pointed-polar-rigidity.md supplies the premise of (16).

The Haar image of the charged phase is the invariant measure of its finite physical fusion orbit. By (16), both neutral modulus limits have that Haar image. Unique phase disintegration and the positive self-atom of [haar-index-bound.md](haar-index-bound.md) put every contributing neutral ergodic phase in that orbit, as in [polar-fixed-algebra.md](polar-fixed-algebra.md). Since each modulus response is the neutral minimum, all contributing neutral phases have response \(-A\).

The exact two-sector orbit law in [defect-kernel.md](../../adjoint-qcd2-sine-law-2/work/defect-kernel.md) is \(f|_{\mathcal O\cap X_k}=(-1)^k c_{\mathcal O}\). Its charged value \(-A\) requires its neutral value \(+A\), contradicting the preceding neutral value. Therefore

$$
\boxed{\qquad \alpha_{2,1}=\frac{\beta_1-\beta_0}{g}>0.\qquad}
\tag{17}
$$

The inherited [ordered bulk-response theorem](../../adjoint-qcd2-sine-law-2/work/bulk-response.md) makes this coefficient finite and independent of \(g\), with exact continuum scaling. Put \(c_2=\alpha_{2,1}>0\). Its right-slope limit gives \(\delta_2>0\), independent of \(g\), such that \(T_{2,1}(m,g)>0\) for \(0<m/g<\delta_2\). With only one nonzero center label, the sine profile at this boundary is the identity \(c_2\sin(\pi/2)=c_2\). This is a structural specialization of the general transport argument, not a fixed-rank Hamiltonian calculation.

Only the zero-gap equality case was excluded. The stronger bound \(\alpha_{2,1}\geq A/g\) would require a Haar comparison for all charged phases and is not proved here. At \(N>2\), primary-sector return and bounded-primary canonicality remain dynamical; all-rank nonvanishing and the sine profile remain open.
