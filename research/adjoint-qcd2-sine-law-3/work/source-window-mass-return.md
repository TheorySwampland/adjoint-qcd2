# Mass response in a source energy window and the dual cap

Date: 2026-11-15. Status: a bounded thermodynamic mass-response operator constructed from the actual finite-circle source spectral windows, followed by an exact full-cap decoupling theorem. Mesoscopic reclosure makes every vector in these windows physically admissible in the bulk, so neutral minimization supplies genuine projected stationarity. Nevertheless the full-field identity cap is already mass reducing, while the opposite-charge mixed cup returns to a mass value strictly above the neutral minimum. These two available return constructions therefore do not force the charged cup leakage to vanish. The new derivation awaits independent review; no sine equality or positive amplitude is claimed.

## Actual energy window

Fix a neutral finite source word \(s\) on the ordinary NS input, its calibrated center label \(q\), and a sequence \(L_n\to\infty\). Let \(\varepsilon_n\downarrow0\) have energy-density units and put

$$
P_{s,n}
=\mathbf1_{\{q\}}(\mathsf C_s)\,
\mathbf1_{[E_{\rm NS}(L_n),\,E_{\rm NS}(L_n)+\varepsilon_nL_n]}
(H_s(L_n)).
\tag{1}
$$

The notation \(\mathbf1_{\{q\}}(\mathsf C_s)\) denotes its actual revised-center projector. Empty windows are omitted or assigned zero Hilbert space. The [source ground floor](source-ground-floor.md) makes the displayed reference a lower spectral bound for the full source. In particular every normalized vector in (1) has excess density at most \(\varepsilon_n\).

Let \(B_Q\) be the centered, bounded, separately smeared physical mass-band density, with the fixed compact time filter used by the tangent source theorem. On the source circle integrate its proper-interval realizations over positions whose enlarged supports avoid the puncture:

$$
\mathbb B_{s,Q,n}
=\int_{\text{admissible }x}
\sigma_{s,L_n}(B_Q(x))\,dx,
\qquad
A_{s,Q,n}=\frac1{L_n}P_{s,n}\mathbb B_{s,Q,n}P_{s,n}.
\tag{2}
$$

First use the bounded norm-local approximants of a fixed \(Q\), and then remove their fixed proper-interval radius as in source-mesoscopic-reclosure.md. This defines the same limiting averaged response. No global ordinary source fermion mode expansion or renormalized source point field is assumed.

The band is even and self-adjoint. Parity averaging of a vector density in (1) leaves its energy and expectation of (2) unchanged, so the parity-even hypothesis of physical reclosure imposes no restriction on the quadratic form of \(A_{s,Q,n}\).

## Uniform operator control from physical reclosure

The [mesoscopic source theorem](source-mesoscopic-reclosure.md) applies uniformly to all normalized states supported in \(P_{s,n}\). Its fixed placement average has energy-density cost

$$
O_N\!\left(
g^2\frac{R_n}{L_n}+\frac g{R_n}
\left(1+\frac{\varepsilon_n}{g^2}\right)\right)=o(1)
\tag{3}
$$

when \(gR_n\to\infty\), \(R_n/L_n\to0\). The full-circle averaged expectation of each fixed \(B_Q\) is preserved up to a norm error tending to zero. The output lies in the ordinary periodic sector \(q\).

Write \(\eta_Q\downarrow0\) for the inherited uniform tangent mass-band error; one may take

$$
\eta_Q=C_Ng\left(\frac gQ+\sqrt{\frac gQ}\right).
\tag{4}
$$

The ordinary physical tangent source theorem and the uniform reclosure imply

$$
\boxed{\qquad
\limsup_{n\to\infty}
\|A_{s,Q,n}-A_{s,Q',n}\|
\leq\eta_Q+\eta_{Q'}.
\qquad}
\tag{5}
$$

Here \(Q,Q'\) are held fixed while \(n\to\infty\). To justify the operator norm rather than only a statement about one family, suppose (5) failed. Choose a normalized vector in the window realizing a violating quadratic form at each offending \(n\), parity average it, and apply the same reclosure channel. These are an actual tangent sequence by (3). Their target band expectations would violate the uniform tangent source estimate. The operator in (5) is self-adjoint, so supremum over these vector quadratic forms is its norm. This argument covers arbitrary source correlations and window dimensions.

Let \(\beta_q\) be the already established minimum centered physical response in sector \(q\), and set \(A=-\beta_0\geq0\). The physical chiral sign map gives the sector maximum \(-\beta_{q+s_N}\). Applying the same contradiction argument to a maximizing or minimizing vector in (2) gives

$$
\begin{aligned}
\liminf_n\inf\operatorname{spec}A_{s,Q,n}
&\geq\beta_q-\eta_Q,\\
\limsup_n\sup\operatorname{spec}A_{s,Q,n}
&\leq-\beta_{q+s_N}+\eta_Q.
\end{aligned}
\tag{6}
$$

In particular their eventual norms are bounded by \(A+\eta_Q+o(1)\), independently of the original \(O(Q)\) local CAR bound. This improved bound is obtained only after the thermodynamic near-ground restriction. Multiplying the elementary \(O(Q)\) bound by the band error in (4) would not prove a vanishing stationarity residual.

## A bounded source response operator

Choose a free ultrafilter \(\mathcal U\) on the sequence and form the Hilbert ultraproduct

$$
\mathcal K_{s,\mathcal U}
=\prod_{\mathcal U}P_{s,n}\mathcal H_s(L_n).
\tag{7}
$$

The Hilbert space in (7) is the space of bounded vector sequences modulo those with \(\lim_{\mathcal U}\|\xi_n\|=0\), with inner product \(\lim_{\mathcal U}\langle\xi_n,\zeta_n\rangle\). Uniformly bounded operator families preserve this null subspace. The bounded families in (2) define self-adjoint operators \(A_{s,Q,\mathcal U}\) there. Equation (5) makes them Cauchy in operator norm as the physical band is removed. Define

$$
\mathsf M_s=\lim_{Q\to\infty}A_{s,Q,\mathcal U}.
\tag{8}
$$

The ultraproduct is only a convenient representation of the ordered limits, not a new state class. Every normalized vector in (7) is represented by actual source-window vectors. Its averaged physical local limits, through mesoscopic reclosure, belong to \(\mathcal T_q\), and its expectation of (8) is their physical mass response.

Equation (6) becomes the exact bounded order statement

$$
\boxed{\qquad
\beta_qI\leq\mathsf M_s\leq-\beta_{q+s_N}I,
\qquad
-AI\leq\mathsf M_s\leq AI.
\qquad}
\tag{9}
$$

One may take a common ultraproduct for any fixed finite source family and direct-sum its actual center sectors. No assertion that different ultrafilters or different windows give identical represented spectra is required. All of them obey (9) and the source intertwining identities below.

The shrinking window does not replace the bulk tangent class by exact finite-circle ground states. For a given tangent sequence with excess density \(d_n\to0\), choose \(\varepsilon_n\to0\) with \(d_n/\varepsilon_n\to0\). Spectral truncation to (1) loses weight at most \(d_n/\varepsilon_n\). Its normalized state differs by \(O(\sqrt{d_n/\varepsilon_n})\) in trace norm, so every fixed mass-band response is preserved. The ordinary spin-aware bulk sewing can first change an ordinary periodic realizing family to NS at subextensive cost while preserving its averaged local tests and center; its target spin is free in the same two-row construction. Thus minimizing tangent seeds can be treated in suitable ordinary NS windows without using their exact finite-circle ground derivatives.

## Intertwiner and cup in the same windows

Let \(T:s\to t\) be a bounded full-field junction. It intertwines the actual Hamiltonians and center projectors, so, with the same energy window,

$$
P_{t,n}T=TP_{s,n}.
\tag{10}
$$

It also intertwines every proper-interval full field and hence every bounded mass band in (2). The common physical scalar and the same puncture omission are retained. Passing first through the circumference sequence and then the band limit gives

$$
\boxed{\qquad T_{\mathcal U}\mathsf M_s
=\mathsf M_tT_{\mathcal U}.\qquad}
\tag{11}
$$

For a normalized current cup \(V_\lambda\), the energy-window relation (10) still holds, with its calibrated center shift, although full-field intertwining does not. Its separately smeared mass identity instead gives

$$
\boxed{\qquad
V_{\lambda,\mathcal U}^*\mathsf M_{s\lambda}
V_{\lambda,\mathcal U}
=r_\lambda\mathsf M_s.
\qquad}
\tag{12}
$$

For an antisymmetric fundamental label,
\(r_\lambda=1-2\tan(\pi/(2N))\sin(\pi k/N)\).
The centered odd mass source is used; an uncentered identity contribution cannot be multiplied by \(r_\lambda\).

If \(\xi\) is an ordinary neutral minimizing seed, then

$$
\langle\xi,\mathsf M_1\xi\rangle=\beta_0=-A
\quad\Longrightarrow\quad
(\mathsf M_1+A)\xi=0,
\tag{13}
$$

by the positive operator bound (9). More quantitatively, for any neutral unit vector \(\zeta\),

$$
\|(\mathsf M_s+A)\zeta\|^2
\leq2A\,\langle\zeta,(\mathsf M_s+A)\zeta\rangle.
\tag{14}
$$

This is actual projected stationarity in the complete source-window response, including ground directions outside the cup-generated cyclic envelope. If \(A=0\), all these response operators vanish by (9); that case remains compatible with the unresolved nonvanishing question.

For \(\eta=V_{\lambda,\mathcal U}\xi\), equation (12) gives mean \(r_\lambda\beta_0\). Its mass leakage

$$
w=(\mathsf M_{s\lambda}-r_\lambda\beta_0)\eta
\tag{15}
$$

satisfies \(V_{\lambda,\mathcal U}^*w=0\). If \(w\neq0\), it is an admissible same-sector source-window variation and lowers that charged trial response to first order. Mesoscopic reclosure now supplies its physical admissibility without restricting it to a repeated-current block. Equation (13) does not assert that \(\eta\) is minimizing in its charged sector.

## The full dual cap is exactly mass reducing

Take the mixed source object

$$
\beta=\alpha^+_{\bar\lambda}\alpha^-_\lambda.
\tag{16}
$$

Its categorical conjugate has reversed order,

$$
\bar\beta=\alpha^-_{\bar\lambda}\alpha^+_\lambda,
\qquad
\Gamma=\bar\beta\beta.
\tag{17}
$$

This is not the opposite-charge mixed cup object
\(\beta_{\bar\lambda}=\alpha^+_\lambda\alpha^-_{\bar\lambda}\).
An identification between those orders would require its actual full junction, and would still have to transport the distinguished vectors.

Choose the standard full-field solution

$$
R_\beta\in\operatorname{Hom}(1,\bar\beta\beta),
\qquad
R_\beta^*R_\beta=d_\beta I,
\qquad
U_\beta=R_\beta/\sqrt{d_\beta}.
\tag{18}
$$

The full identity junction is even in the standard duality convention; the corresponding parity-shifted identity channels can be retained separately. It preserves the actual center. Its range projection \(Q_\beta=U_\beta U_\beta^*\) commutes with the full represented local algebra and the closed source Hamiltonian. In particular

$$
P_{\Gamma,n}U_\beta=U_\beta P_{1,n},
\qquad
Q_\beta P_{\Gamma,n}=P_{\Gamma,n}Q_\beta.
\tag{19}
$$

For every bounded localized averaged physical mass band there is therefore the exact identity

$$
\boxed{\quad
(1-Q_\beta)P_{\Gamma,n}\mathbb B_{\Gamma,Q,n}
P_{\Gamma,n}U_\beta P_{1,n}=0.
\quad}
\tag{20}
$$

Indeed \(\mathbb B_{\Gamma,Q,n}U_\beta
=U_\beta\mathbb B_{1,Q,n}\) follows from full-field intertwining before any energy projection. Equation (19) then proves (20). This is not a claim that the bare mass insertion preserves the entire energy window.

The ordered limits give

$$
\boxed{\qquad
\mathsf M_\Gamma U_\beta=U_\beta\mathsf M_1,
\qquad
(1-Q_\beta)\mathsf M_\Gamma U_\beta=0.
\qquad}
\tag{21}
$$

Thus the full identity channel is mass reducing even if the rest of the source window contains additional physical tangent directions. Starting from the neutral minimizing vector \(U_\beta\xi\), every variation \(z\) obeys

$$
\langle U_\beta\xi,
(\mathsf M_\Gamma-\beta_0)z\rangle=0.
\tag{22}
$$

For \(z\) outside the identity channel, the mixed matrix element already vanishes by the exact full-field identity (21), independently of any charged-cup leakage. Inside that channel, (22) is just the input stationarity equation (13). Hence using the full dual cap to invoke neutral stationarity does not produce a new equation setting the charged vector (15) to zero.

## The opposite-charge mixed cup has a different obstruction

The actual opposite-charge normalized mass cup is an energy-intertwining current isometry, not the full identity cap (18). Composing the two physical cups gives a neutral source-window vector \(\eta_{\rm ret}\) with

$$
\langle\eta_{\rm ret},\mathsf M_{\rm ret}\eta_{\rm ret}\rangle
=r_{\bar\lambda}r_\lambda\beta_0
=|r_\lambda|^2\beta_0.
\tag{23}
$$

This follows by applying (12) twice on the corresponding actual source words. The categorical source order and the composed distinguished cup are retained; a full-source identity junction is not substituted for them.

If \(A>0\) and \(|r_\lambda|<1\), the returned state has the strictly positive neutral-response excess

$$
\boxed{\qquad
\langle\eta_{\rm ret},
(\mathsf M_{\rm ret}-\beta_0)\eta_{\rm ret}\rangle
=A(1-|r_\lambda|^2)>0.
\qquad}
\tag{24}
$$

For the nontrivial antisymmetric cups this strict inequality applies at every \(N\geq3\); the \(N=2\) multiplier has modulus one and its compatible shape space already has only one nonzero sector. Equation (14) is therefore an upper bound with nonzero slack on the returned vector, not a zero stationarity equation. Projecting further with full-field junctions must retain their actual outcome weights and mass means; no deterministic inverse of the normalized cup is supplied by rigidity.

The two returns solve different algebraic problems. The full cap has the neutral minimum but is exactly mass reducing. The opposite-charge cup transports the charged mass response but does not return to the neutral minimum. Their equality is not a consequence of source energy admissibility, and neither gives the desired charged stationarity.

The companion [typed cap-return calculation](cap-return-overlap.md) quantifies this distinction for the inverse-oriented return arranged in \(\beta\bar\beta\), using its corresponding full conjugate cap. Its identity branch has exact probability \(d_\lambda^{-2}\); the orthogonal current-isometry branch has mass multiplier \((|r_\lambda|^2-d_\lambda^{-2})/(1-d_\lambda^{-2})\). These probabilities and multipliers are obtained from the actual unbraided snake equations and source isometries, not assigned from an abstract stochastic fusion kernel.

## Consequence for sine saturation

The [oriented cap rigidity](oriented-mass-cap.md) still applies when a scalar charged cup is known to be stationary: its leakage then vanishes, forcing the sine ray. The new source-window construction strengthens the admissible class on which that stationarity could be tested, including inequivalent current channels and arbitrary near-ground source densities.

The projected response vector (15) is not automatically the scalar Clifford leakage column evaluated in oriented-mass-cap.md. That identification additionally requires the actual scalar current-amplitude realization, its physical-band mass-channel matching, and admission of the full repeated-current variation space in the chosen windows with negligible truncation error. The equal-current-energy construction in center-resolved-mass.md supplies the relevant variations in its stated scalar family; it is not a theorem that every optimized NS source-window seed has the Ramond scalar form used there. Neither a point-field action outside the window nor microscopic scalar rigidity is inferred from the bounded operator (8) alone.

What remains missing is an argument that the charged cup itself attains its sector minimum, or another lower bound identifying that minimum. Neutral minimization plus the existing two return operations supplies neither. The obstruction is now visible with actual Hamiltonian spectral projections and full mass insertions, without invoking missing intermediate normality as a blanket reason to stop: the full cap decouples exactly in (20), and the mixed return retains the positive response budget (24).

No claim is made that every conceivable return mechanism has this limitation. A different mechanism would have to preserve the relevant charged mass variation while reaching a neutral minimizing channel, or determine the charged minimum directly. Its actual source energy, center, junction ordering, and mass-channel action would need to be established. A global source-floor theorem or an additional finite-circle ground count does not replace that dynamical statement.
