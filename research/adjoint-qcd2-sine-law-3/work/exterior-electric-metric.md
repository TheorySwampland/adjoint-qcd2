# Exterior electric tangent and canonical block energy

Date: 2026-11-15. Status: a sharpened electric comparison for the actual proper-block coefficient channel, followed by its ordinary positive canonical realization; awaiting independent review. An exterior electric tangent is invisible to this channel. Monotonicity of the square-root metric therefore permits its subtraction from an input core tangent before estimating the target metric. This gives a finite mean-field covariance saving with coefficient one. It does not alter the target electric integration constant by hand. The basic conclusion treats positive canonical grounds; the final subsection extends it to translation-averaged ensembles of ordinary neutral positive tangent amplitudes, including the inherited polar-modulus ensembles. No extension to arbitrary source vectors or noncanonical charged amplitudes is asserted.

## The actual coefficient channel

Fix \(N,g\), and let \(X_L\geq0\) be the normalized positive scalar current ground on an input circle of circumference \(L\), with its original gauge bundle, reflection convention and Clifford factor retained. Write

$$
\rho_L=X_L^2,
\qquad e_L=E_*(L)/L.
\tag{1}
$$

Traces and Hilbert–Schmidt norms include the gauge-coordinate measure. The input is translation invariant. Its shifted local stress, smooth electric means and actual endpoint Casimir moments on every fixed physical collar are uniformly bounded by the accepted ground estimates.

For \(R\) large compared with the fixed collar width \(\ell\asymp g^{-1}\), use the proper-block surgery of [proper-block-extraction.md](proper-block-extraction.md). Its input interval \(I_R\) and protected core \(J_R\Subset I_R\) have lengths \(R+O(\ell)\) and \(R-O(\ell)\), respectively. The original cut lies outside \(I_R\); the retained anchor \(o\) lies in \(J_R\). The target cut lies in the fixed auxiliary arc. Take \(L\) sufficiently large that an exterior buffer of length \(O(R)\) can be placed next to \(I_R\) without meeting the input cut.

Denote the normal coefficient-state channel by \(\mathcal C_R\), including the fixed auxiliary left state and normalized Haar bridges. Its dual \(T_R\) is the actual map in equations (14)–(17) of proper-block-extraction.md. In particular, the output holonomy is

$$
H_T=Y_BH_{\rm a}Y_A^{-1},
\tag{2}
$$

and the input anchored CAR entering \(T_R\) is supported in \(I_R\). The original circle holonomy and every complementary input field are absent. The [right-only absorption](chiral-absorption.md), equation (18), leaves this entire gauge-conditioned left channel unchanged. Therefore

$$
Y_{L,R}=\sqrt{\mathcal C_R(\rho_L)}
\tag{3}
$$

is the ordinary neutral physical positive amplitude supplied by that absorption and the established one-sided canonicalization. Normalization, the revised center label and the actual Weyl/coroot transitions are those of that construction. Equation (3) is not a separately chosen tensor-product gauge ansatz.

## Electric flow calibration

Use electric derivatives in the original gauge-coordinate frame, with their complete chiral connection, and parallel-transport their color labels to \(o\). Write \(D^a(F)\) for the real covariant derivative associated with a smooth real spatial weight \(F\). Its physical electric generator is \(-iD^a(F)\), up to the fixed sign convention used for all input and output fields. These derivatives act as derivations on the coefficient algebra. On a positive amplitude, a real electric flow is gauge-coordinate transport with unitary coefficient-frame conjugation, and consequently preserves positivity. Its density tangent is

$$
D\rho=(DX)X+X(DX).
\tag{4}
$$

The opposite chiral connections in the reflected physical representation give precisely this conjugation action. Their affine scalar phases cancel; no scalar current or Berry connection is dropped. The same convention is used in the inherited electric square and in the normal-ordering subtraction.

Two intertwining identities are needed, rather than an inference from diagonal holonomy independence alone. Let \(F\) be supported strictly in \(J_R\), and let \(b\) be a smooth weight supported outside \(I_R\). Parallel-transport both to the common anchor and define \(D^a(b)\) using the corresponding transported electric field. Then, on the smooth coefficient core,

$$
\boxed{\begin{aligned}
D^a_{\rm out}(F)\,\mathcal C_R(\rho)
&=\mathcal C_R\bigl(D^a_{\rm in}(F)\rho\bigr),\\
\mathcal C_R\bigl(D^a_{
\rm in}(b)\rho\bigr)&=0.
\end{aligned}}
\tag{5}
$$

Here the auxiliary state is fixed before applying the input derivatives. These are differential identities of the actual coefficient channel; they make no assertion that an exterior electric operator vanishes in the input state.

One can verify (5) on the original finite Haar-coordinate geometry and full smooth current/CAR core used in the surgery. For a core link to the right of \(o\), the anchored electric flow rotates the input anchored fields downstream of that link and translates \(Y_B\) by the same color element. The target flow on (2) and on its auxiliary CAR branch has exactly this latter \(Y_B\) translation. Pulling a target coefficient polynomial through the explicit homomorphism \(j_R\) therefore gives the input core flow plus a left/right Haar derivative in \(Y_B\). Haar integration annihilates that derivative. On the other side of \(o\), the identical calculation uses \(Y_A\), with the inverse-path orientation retained. This proves the first identity, including its connection term. The gauge-flow identity uses the full current representation; an arbitrary finite Fourier compression is not being assigned an exact local gauge action.

An exterior input flow changes none of the anchored CAR or tree paths in \(I_R\). It changes only discarded input gauge data. The dual pullback therefore has zero exterior derivative, which proves the second identity by integration by parts. Transporting the exterior color to \(o\) multiplies this exterior derivative by the corresponding Wilson matrix; it does not introduce a derivative of a retained field. Use the transported left/right electric vector fields in the ordering of [averaged-electric.md](../../adjoint-qcd2-sine-law-2/work/averaged-electric.md), which are divergence free in Haar measure. At a finite graph their transports exclude the differentiated endpoint link. The smooth continuum version follows by the same covariant current-form core passage. An arbitrarily reordered product of Wilson multiplication and an electric derivative would not establish (5).

These calculations use the original gauge flows, not a discontinuous current packet declared to be an independent self-adjoint operator. Smooth weights give the admitted covariant flow; point electric fields will enter only through finite sums of smooth metric directions. Right absorption preserves (5) because its left coefficient channel is exactly unchanged. Its possible change of off-diagonal quantum gauge kernels is not being identified with zero.

## Subtracting an invisible tangent

Normalize \(b\) by \(\int b=1\), and abbreviate \(B^a=D^a_{ \rm in}(b)\). From (5), for any real \(c\),

$$
D^a_{\rm out}(F)\mathcal C_R(\rho_L)
=\mathcal C_R\bigl((D^a_{\rm in}(F)-cB^a)\rho_L\bigr).
\tag{6}
$$

The square-root, or Wigner–Yanase, metric contracts under a trace-preserving completely positive map. Apply that contraction to the actual differentiable input density path with tangent in (6). Since \(X_L=\sqrt{\rho_L}\), equation (4) identifies its square-root tangent. Thus

$$
\boxed{\quad
\bigl\|D^a_{\rm out}(F)Y_{L,R}\bigr\|_2^2
\leq
\bigl\|(D^a_{\rm in}(F)-cB^a)X_L\bigr\|_2^2.
\quad}
\tag{7}
$$

This is the same monotone metric used in the canonical-joining and physical-refresh estimates. It applies to the coefficient algebra with its shared classical gauge variable. One may first use finite normal coefficient approximations and smooth electric flows; their affinity inequality gives (7) by a second difference. Current second moments and the closed derivative form then pass to the continuum. No inverse density or pointwise differentiability of a smallest density eigenvalue is used.

Choose an increasing orthonormal family of real smooth electric test functions in the protected core, and take \(c=\int F\) for each. Parseval gives the core electric-form bound

$$
\boxed{\begin{aligned}
q_{E,J_R}^{\rm loc}[Y_{L,R}]
\leq{}&q_{E,J_R}^{\rm loc}[X_L]
-\frac{g^2}{2}\,\mathcal S_{L,R}(b),\\
\mathcal S_{L,R}(b)
={}&2\operatorname{Re}\sum_a
\left\langle D^a(\mathbf1_{J_R})X_L,B^aX_L\right\rangle
-|J_R|\sum_a\|B^aX_L\|_2^2.
\end{aligned}}
\tag{8}
$$

The displayed \(g^2/2\) is the coefficient of the original electric norm; it can equivalently be kept as that fixed convention throughout. Flat core means in (8) are limits of smooth weights in the accepted averaged-electric form domain. The correction contains only finite mean-field norms and cross pairings. At finite electric resolution the subtraction is an ordinary sum-of-squares identity. The leading raw core electric square has the same coefficient on both sides; its common ultraviolet scalar cancels before passing to the local renormalized form. No factor greater than one multiplies that divergent term.

The quantity \(\mathcal S_{L,R}(b)\) need not be positive for an arbitrary state or exterior profile. Equation (8) retains its sign. In particular, it does not assert pointwise positivity of an electric correlation. It permits a positive saving when the core and exterior mean tangents share a coherent component.

## Direct canonical energy and the collar

For the positive canonical input, the input free term is twice the left free expectation. The output (3) has the same property. On the protected core the dual channel preserves the full left CAR and hence the local left stress form. The two-row free Ward identity on the fixed collars, followed by the accepted local moment bounds, consequently gives the free comparison with coefficient one and a fixed collar error. There is no need to apply the global factor-two excess bound for converting an arbitrary noncanonical physical amplitude to its left marginal.

The remaining electric estimate is confined to a fixed total collar and auxiliary length. Its shifted local free stress is bounded directly by the left coefficient channel, using the same smooth two-row Ward calculation. For a smooth collar mean electric derivative, the ordinary local polar inequality bounds the canonical mean norm by twice the corresponding norm in the actual absorbed output. The latter has the established circumference-independent bound from its genuine endpoint Casimir, smooth mean and right-absorption estimates. This factor two occurs only in a finite raw mean norm on a fixed physical collar, not in the ultraviolet electric density or in the protected core comparison (8).

Finally use the actual interval mean/Dirichlet decomposition and the inherited ordinary-workspace local-current-form estimate. The bounded collar free moment controls the complete centered vector-current form, including the quartic part and the common normal-ordering scalar. Together with the preceding mean bound, this gives a uniform upper bound for the canonical output collar energy. The corresponding input collar contribution has a uniform lower bound from the same local forms and the ground's local moments. All lengths outside \(J_R\) are fixed physical lengths, so these estimates cost a constant \(C_{N,g}\), independent of \(R,L\).

It follows that, for the stated exact canonical ground inputs and \(L\) sufficiently large compared with \(R\),

$$
\boxed{\quad
E_*(R)\leq q_{0,R}^{\rm loc}[Y_{L,R}]
\leq R e_L+C_{N,g}
-\frac{g^2}{2}\,\mathcal S_{L,R}(b).
\quad}
\tag{9}
$$

The fixed differences between the protected input length, the assigned input cell and the target circumference are absorbed using the uniform bound on \(e_L\). Translation invariance identifies the assigned input local-energy expectation with its length times \(e_L\). The same physical local scalar is used on the input and output; changing the reference workspace does not introduce a length-dependent remainder. The construction takes the continuum limit at fixed circumferences before the large-input limit.

For a smooth exterior mean of width \(O(R)\) at distance \(O(R)\), the relevant mean norms remain bounded for \(R\geq g^{-1}\): the complete positive low electric band controls its low modes, and its Fourier decay controls the raw ultraviolet tail by the fixed free-energy density. This is the same positive estimate as averaged-electric.md, now with the smoothing width bounded below. The auxiliary and collar error in (9) has no dependence on the chosen exterior mean, since the output state (3) is unchanged when the invisible tangent used to estimate it is changed.

Equation (9) is a physical trial comparison, not a new choice of electric boundary representation or integration constant. The stronger comparison is obtained only after taking the canonical square root of the actual output coefficient density. The original geometric reclosure itself still preserves the long-core electric operators. To infer infrared tightness one must separately identify the translation-averaged covariance in (8), including its rotor component, and control the order of the \(L\) and \(R\) limits. Those steps are not replaced by diagonal holonomy independence.

## Positive tangent ensemble

The ground equation and faithfulness of \(X_L\) were not used in (5)–(9). Their inputs were positivity of the canonical amplitude, ordinary neutral physical realizability, and uniform local moments after translation averaging. These premises hold for a broader class.

Let \(\{p_{L,j},P_{L,j}\}\) be an ensemble of normalized ordinary neutral positive physical amplitudes at circumference \(L\), with the actual current–Clifford and gauge domains retained. Include spatial translation and parity averaging in the ensemble label. Assume

$$
\sum_j p_{L,j}=1,\qquad
P_{L,j}\geq0,\qquad
\bar e_L:=\frac1L\sum_jp_{L,j}q_{0,L}^{\rm loc}[P_{L,j}]
=\frac{E_*(L)}L+o_L(1).
\tag{10}
$$

The sum can be a probability integral. The condition is on the ensemble energy, not on the largest branch energy. Each branch has nonnegative excess above the ordinary physical minimum, and the average in (10) is finite. Neither scalar Clifford structure nor grade diagonality of each branch is required.

Retain the label in a classical direct-sum coefficient algebra, with density
\(\boldsymbol\rho_L=\bigoplus_jp_{L,j}P_{L,j}^2\). The block channel first applies the same \(\mathcal C_R\) in every branch and then erases this label. For every smooth core direction, (5) and square-root metric contraction give

$$
\boxed{\quad
\left\|D_{\rm out}^a(F)
\sqrt{\mathcal C_R\!\left(\sum_jp_{L,j}P_{L,j}^2\right)}
\right\|_2^2
\leq
\sum_jp_{L,j}
\left\|(D_{\rm in}^a(F)-cB^a)P_{L,j}\right\|_2^2 .
\quad}
\tag{11}
$$

This is a direct contraction from the classical-record input. In particular the right side retains the original ensemble metric; it is not replaced by the possibly smaller metric of the root-mean-square amplitude \(\sqrt{\sum_jp_{L,j}P_{L,j}^2}\). The same real \(c\) and the same exterior mean are used in every branch. Finite ensembles and smooth form vectors prove (11) first. Finite-energy direct-integral approximation and positivity pass it to the stated class without an inverse-density bound.

The local estimates used above are also unconditional ensemble estimates. The extensive massless stability bound controls the ensemble free comparison energy, retained positive electric band and rotor by \(C_{N,g}L\) on a large-\(L\) tail of (10). Translation averaging turns the total shifted stress bound into the fixed-collar stress bound. The actual averaged-electric estimate gives the smooth collar mean bound, and the compensated endpoint identities give the corresponding first Casimir moment. These bounds are linear in the input expectations; they do not require a uniform moment bound on every label \(j\). The finite auxiliary remains independent of that label.

Consequently the two-row left free estimate and the ordinary-workspace collar estimate can be averaged before canonicalization. Each positive \(P_{L,j}\) has equal left and reflected-right free expectations, so duplicating the preserved left core still uses the original ensemble free energy with coefficient one. The collar polar inequality is applied to the actual physical output mixture, with the ensemble probabilities retained. Its factor two remains confined to the same fixed-width smooth mean term. The constant \(C_{N,g}\) can be chosen uniformly on any class with a fixed bound on the ensemble energy density; (10) supplies such a bound on a tail.

Put

$$
Y_{L,R}^{\rm ens}
=\sqrt{\mathcal C_R\!\left(\sum_jp_{L,j}P_{L,j}^2\right)},
\qquad
\mathcal S_{L,R}^{\rm ens}(b)
=\sum_jp_{L,j}\,\mathcal S_{L,R}^{P_{L,j}}(b),
\tag{12}
$$

where \(\mathcal S^P\) is the actual mean-field expression in (8) with \(X_L\) replaced by \(P\). Summing (11) over the core directions and retaining the averaged collar bounds proves

$$
\boxed{\quad
E_*(R)\leq q_{0,R}^{\rm loc}[Y_{L,R}^{\rm ens}]
\leq R\bar e_L+C_{N,g}
-\frac{g^2}{2}\,\mathcal S_{L,R}^{\rm ens}(b).
\quad}
\tag{13}
$$

The target is the existing ordinary neutral positive canonical realization of this coefficient density. The proof does not declare an arbitrary chiral density to be physical. Spatial averaging makes the ensemble covariance translation invariant; on the current side it removes unequal Fourier labels in the summed quadratic pairings even when individual \(P_{L,j}\) do not commute with grade. The residual Cartan condition holds branchwise in the actual physical domain. The full averaged covariance therefore retains the rotor and the nonzero covariant-current components used in (8).

The [inherited two-modulus theorem](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md), equations (6)–(9), produces precisely such ensembles from an arbitrary charged physical tangent family: its two neutral modulus ensembles remain positive, have vanishing excess energy density, and can be translation/parity averaged without changing their energy. Thus (13) applies to those modulus ensembles with their full gauge and Clifford structure. It says nothing by itself about the polar partial isometry, the charged amplitude before taking its modulus, or a full source representation. No fractional inverse-grade estimate or finite-circle uniqueness is needed for this extension.
