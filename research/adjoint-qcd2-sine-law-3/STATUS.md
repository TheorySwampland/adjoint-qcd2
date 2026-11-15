# Research status

Updated: 2026-11-15. The [specified proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The general-rank physical mass cups give a sine upper bound for the established bulk coefficients, within the inherited continuum construction. The latest batch proves an exact torus zero-mode minimum and the corresponding canonical mass-insertion selection rule, identifies the complete Coulomb frame's global holonomy law, and gives a conditional charged angular-gap criterion. A positive overall amplitude and sine equality remain unproved. The new derivations await independent review.

## Starting point

The [entry](ENTRY.md) and [input authority](input/README.md) were read in full. The [preceding unit's results](../adjoint-qcd2-sine-law-2/STATUS.md) are accepted as the baseline required by this entry: both ordered spectral limits exist, the tension is nonnegative, and

$$
\alpha_{N,k}=\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}\in[0,\infty)
$$

exists at every fixed rank. Exact positive finite-circle mass splittings are also available. Their density has not been identified with the bulk-first derivative. The current task is nonvanishing and the all-rank sine profile, rather than another construction of those limits or fixed-rank numerical evidence.

Owner subsequently supplied the read-only [research-atlas-cache continuation](https://github.com/ACACIA0047/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md), now listed in the input. Its results at the pinned commit `e2eebb6` are accepted as an additional baseline without extensive rechecking. The [import record](work/cache-baseline.md) preserves their precise scope: exact-ground occupied-scale estimates, local current variance, source/complement moments, and finite-orbit selection results. In particular, its fractional grade moments are not bounds on inverse eigenvalues of the chiral density, and its fixed-rank conclusions are not silently promoted to all ranks.

## General-rank advance

The [mixed-induction construction](work/sine-structure.md) gives an explicit normalized positive operation on the full local adjoint-fermion algebra. For a current-sector label \(\lambda\), it is a cup compression of opposite alpha inductions,

$$
\Phi_\lambda(A)=\frac{1}{d_\lambda}
R_\lambda^\dagger\alpha^+_{\bar\lambda}\alpha^-_\lambda(A)R_\lambda.
$$

Complete positivity follows directly from this expression. A monodromy partial trace gives the normalized modular character on each charged field. Spectator descent retains odd fermion fields, and the source current representation is explicitly contained in \(\pi_{\mathrm i}(\bar\lambda\star\lambda)\). This replaces the preceding rank-specific positive-character and current-induction constructions.

For every antisymmetric fundamental weight \(\omega_k\), the [character calculation](work/antisymmetric-cup.md) gives

$$
\boxed{\quad
\phi_k(\psi_L)=r_{N,k}\psi_L,
\qquad
r_{N,k}=1-2\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}.
\quad}
$$

The currents are fixed, the right algebra can be retained identically, and the calibrated matter winding character is \(e^{2\pi ik/N}\). The finite current envelope follows from

$$
\bar\omega_k\star\omega_k
=\bigoplus_{j=0}^{\min(k,N-k)}(\omega_j+\omega_{N-j}).
$$

These are local-algebra and representation results for every rank. The new output construction below supplies their physical charged realization and passes the separately smeared mass identity to the complete bulk tangent class.

## Physical source construction

The [source bundle](work/source-bundle.md) equips the induced current representation with the associated connection determined by the input electric metric. The bounded cup is parallel for this connection. A representation-independent Sugawara estimate controls the renormalized hard Coulomb tail, so the auxiliary current/rotor form is closed and semibounded with the same ultraviolet scalar as the input. This supplies an exact form intertwiner into an auxiliary source and a lower bound for a fixed-length current complement.

An auxiliary winding character alone does not identify the electric boundary N-ality at a cut. The first batch isolated an operator-valued path cocycle that prevents automatically descending a based-loop representation to independent input endpoints. The new [output gauge construction](work/interval-gauge.md) bypasses that descent. It pulls back the genuine global color actions of two source circles through the exact Haar coordinate surgery, producing the actual output anchor groups directly.

The center calibration is tied to the original regulator: a nonliftable PSU(N) gauge transformation differs from an ordinary site gauge transformation by a center multiplication on the cut link. Place its bounded matter normalizer inside the retained long core. The surgery preserves that actual operator and the associated holonomy change, so each source center becomes the canonical electric center on its target arc. Equal source labels then make the genuine endpoint source representations center neutral. No complementary winding character is discarded or freely rephased.

The [endpoint descent](work/endpoint-descent.md) differentiates these same output group actions with their covariant CAR frame. Local Gauss cancellation expresses the true compact generators as smooth electric averages and mixed currents. The [collar construction](work/endpoint-moment.md) and [ordinary workspace estimate](work/source-reclosure.md) bound their Casimir moments uniformly in circumference. Retaining the complete short complementary current form gives the common-scalar cancellation; the inherited local absorption channel then closes the target into the stipulated ordinary periodic sector at bounded energy cost.

Thus a charge-\(k\) cup maps the entire massless bulk tangent class in sector \(q\) to sector \(q+k\), with an \(O(1)\) energy cost and fixed length shift. It preserves the long-core local algebra. The physical-band source theorem consequently gives its centered mass-response multiplier \(r_{N,k}\) in the required bulk order. This construction does not give an exact charged map within the finite-circle ground space, and does not interchange that ground derivative with the bulk derivative.

The new [full field junction construction](work/neutral-source-junction.md) extends the source Hamiltonians to neutral finite alpha-induced words and their reducing summands. Bounded full field junctions intertwine the closed Hamiltonian, electric center, and grading. The [temporal trace theorem](work/temporal-source-trace.md) supplies trace-class heat semigroups at every fixed positive circumference and coupling, positive time-reflected junction amplitudes, and positive fusion trace sums with integer multiplicities and both q-type parities retained. These are temporal source results. A quarter-turn still needs one common Euclidean defect network with the actual gauge, corner, spin, and center-twist data; it is not inferred from positivity in one transfer orientation.

The free and smooth-background part of that network is now constructed. The [spin algebra and corner](work/spin-source-sewing.md) come from the actual stabilized free-fermion Q-system, with parity as its Nakayama automorphism. [Same-sign source sewing](work/same-sign-network-source.md) identifies the temporal Hilbert space, full charged fields and junctions with the existing alpha-induced source. The [calibrated rotation theorem](work/calibrated-spin-rotation.md) retains the original winding operator on a normal, parametrized sewing collar and preserves the ordinary NSNS trace, including both q-type identity channels. Its canonical quadratic current contact is rotationally scalar after the prescribed gauge completion. The [smooth Dyson estimate](work/smooth-current-background.md) sums the distributional current identity in trace norm for every fixed smooth background. This theorem concerns the actual same-sign source and its reducing subobjects; it does not replace them by the mixed mass-cup auxiliary source or infer a rough-gauge integral from free characters.

The [horizontal NS construction](work/current-network-rotation.md) provides bounded current-character operators and the exact free-matter modular trace identity. Its interacting continuation retains a common rough-gauge limit and a uniform two-cutoff criterion that the existing one-orientation form convergence does not establish. Sector Fourier projectors rotate into boundary-twisted amplitudes, not automatically the same sector projector. The [stress transmission result](work/defect-displacement.md) includes the electric square and inhomogeneous transfer generators, but leaves defect contact terms and spin-sensitive corner sewing explicit.

The new [two-cutoff calculation](work/two-cutoff-current-scalar.md) identifies the common scalar required before temporal smoothing is removed. Its exact central two-current contraction has a uniform \(O(R^{-1})\) spatial remainder after the matched reference is retained; using the canonical one-direction scalar prematurely would leave a spurious logarithmic mismatch. The [trace-tail estimate](work/renormalized-trace-tail.md) also gives canonical heat convergence in trace norm with bounded insertions. The subsequent [four-current Ward calculation](work/four-current-ward.md) retains every cyclic ordering, source Casimir and zero-mode resonance. Its [cutoff estimate](work/four-current-cutoff.md) bounds the connected fourth-order tail uniformly by \(O((1+\log R)/R)\), and resums all two-point polarization rings. Higher connected-current summability and identification of the full gauge, spin and center-twisted network still prevent a common interacting quarter-turn construction.

The new [all-order cycle estimate](work/current-cycle-majorant.md) controls the complete single-fermion-loop family in an elliptic Gaussian representative by \(C^r r!\), including its cutoff error. Its Borel transform therefore converges locally and uniformly; an ordinary convergent sum of the full network is not inferred. The [massless determinant construction](work/massless-determinant-amplitude.md) instead treats the amplitude directly: \(\det_3\) continuity and the centered quadratic response give convergence in probability at arbitrary fixed coupling, through determinant zeros. A polynomial unnormalized cofactor bound gives actual \(L^p\) convergence under an explicit weak-noise margin. The canonical replicated current theory also has a uniform heat-trace bound, but its identification with the colored or elliptic gauge integral is still required before using it as a uniform-integrability proof.

The [local rough-gauge calculation](work/rough-gauge-quadratic.md) controls the critical quadratic response on the same axial approximants as the accepted Coulomb-gauge construction. Its additional local structure is a pointwise orthogonal color rotation of a linear Gaussian field plus a positive-regularity remainder. The polarization commutator gains regularity, leaving precisely a Gaussian Wick subtraction. Together with [norm-resolvent gauge transport](work/rough-dirac-domain.md), this supplies a localized massless determinant-modulus limit without an interacting inverse bound or an unjustified \(H^1\) gauge multiplier. The leading scalar agrees with the axial two-current symbol; its finite part remains an explicit covariance-trace comparison. The orientation and global probability construction are supplied below; canonical regulator matching and the required global integration estimates remain distinct.

Several of these interfaces are now closed in their specified scope. The [massless Pfaffian orientation](work/massless-pfaffian-orientation.md) proves that the ordinary NSNS Majorana amplitude is nonnegative through every zero: the real skew Dirac operator anticommutes with a fixed complex structure, and its Pfaffian is a squared complex Pfaffian. Compatible spectral-window transitions preserve that orientation. The existing ordinary rough limit is therefore the canonical amplitude itself. Odd-index spin/center components instead have forced massless zeros; general inserted source amplitudes are not asserted positive.

The [regular-gauge sewing theorem](work/rough-gauge-sewing.md) proves gauge independence under independent mollification, using the regularity gained by transitions between two regular rough connections and the transverse Maurer–Cartan commutator. A quadratic IMS identity and [principal-bundle patching](work/rough-dirac-patching.md) sew the local enhancements without an additional divergent seam scalar. The [coupled torus atlas](work/torus-axial-atlas.md) uses the exact Yang–Mills commutator law and endpoint repair. Its [seam enhancement](work/seam-quadratic-enhancement.md), based on the [Brownian rotation commutator](work/brownian-rotation-commutator.md), retains the same joint Wong–Zakai drivers. This gives a global ordinary NSNS probability limit under one fixed continuum torus Yang–Mills law, with the finite reference-scalar conversion explicit. Polynomial chart bounds and all-moment noise control now remove the cutoff strata: in the stated weak-area margin the actual source amplitudes converge in every finite \(L^p\). A localized Haar-disintegration and enhanced small-ball argument makes the ordinary denominator strictly positive. None of these conclusions relabels the fixed continuum law as a canonical finite-cutoff law.

There is now an [actual source-amplitude estimate](work/local-source-amplitude.md) as well. Local original-CAR charts, their exact puncture relocation, and the represented full-junction and center seam relations give a polynomial unnormalized cofactor/variation bound. The quantitative torus atlas supplies its rough-field and centered-quadratic inputs, proving weak-margin \(L^p\) convergence under that fixed continuum law. This includes the actual finite temporal coupon data; it does not rely on an ordinary determinant being silently substituted for a source. A separate [flavor-block extraction](work/flavor-block-extraction.md) expresses every untwisted current block and its full temporal multiplicity matrices by finitely many auxiliary Gaussian flavor seams. That is a trace-factorization result; its center-twined evaluation rank remains separate.

The [fixed-current-cutoff temporal theorem](work/fixed-current-time-limit.md), with its [trace argument](work/time-colored-trace.md) and [source-bundle control](work/current-control-bundle.md), now identifies smooth colored histories with the canonical source heat evolution at each fixed spatial cutoff. It retains the rotor, Gauss constraint, positive soft-wall form, matched scalar and finite bounded insertions. Controlled endpoint repairs are allowed through their joint enhanced-driver convergence. The [white-current frame theorem](work/white-current-frame.md) also proves that an orthogonal mixing of fiber-current controls preserves the white-time Hamiltonian. The particular calibrated polar rephasing is constant inside an open alcove, so it preserves even the finite colored law. A changed projection range, mixing with rotor controls, or an omitted Cartan zero mode is not covered by that observation. The current-frame history law must still be compared with the global torus atlas; no joint regulator identity follows from the two separate limits.

The [complete Coulomb-frame calculation](work/coulomb-holonomy-diffusion.md) now identifies its global holonomy marginal. Summing every shifted root mode gives the inverse-sine angular metric; the inherited Haar rotor supplies the constant Cartan direction and radial drift. The reconstructed spatial-circle holonomy is group Brownian motion, and its actual constant-gauge trace closing gives exactly the torus commutator law, including prescribed central translates. This identifies the global marginal and its cylinder history distributions, not the local decorated connection. The [spatial projection comparison](work/spatial-current-projection.md) also controls recutting a spatially smooth rotation independent of the current noise: both the rough field and its centered quadratic enhancement converge to the same limit, with no recutting scalar anomaly. Its finite omitted-Cartan correction remains explicit. The remaining local frame is driven by the current noise itself, so conditional independence cannot be assumed for that step.

Combining the smooth spin theorem with enhanced gauge-orbit comparison and weak-area uniform integrability gives an [integrated geometric network rotation](work/weak-area-geometric-network.md) for the constructed ordinary torus Yang–Mills functional. Its ordinary denominator is positive, so the normalized source ratio is defined. This is a continuum Euclidean statement. Identifying it with the canonical Hamiltonian ratio still requires the local joint current-frame/curvature comparison, beyond the global holonomy marginal just established. A finite scalar common to the source and ordinary amplitude cancels within each ratio; an absolute finite vacuum-normalization match is therefore stronger than this intermediate application requires. Source-dependent or nonscalar differences do not cancel.

There is also a [weak-area continuation theorem](work/weak-area-continuation.md). The actual unit-circle source forms depend holomorphically on circumference in the right half-plane, with the physical scalar retained; their heat operators are holomorphic in trace norm. A fully matched rotation identity on any nonempty weak-area interval would therefore extend to all positive aspect ratios at fixed coupling. This reduces the trace-identity target to a complete weak-area network; the current localized amplitude theorem does not yet supply that network.

The [physical junction compression](work/physical-junction-module.md) gives dominated stationary ground effects after branchwise reclosure, but retains explicit projection and composition losses. Fusion of full mixed source objects is different from fusion of the normalized cup maps. Consequently the temporal integer multiplicities and physical source intertwiners are not yet a coherent module action on bulk minimizing phases.

There is now a [coherent normal correspondence](work/normal-source-correspondence.md) for junction families with the same calibrated winding character. Their matrix-valued cross pairings descend to the faithful physical corner and define a right action there. The [vacuum-induction theorem](work/vacuum-induction.md) proves no return from discarded cyclic components in selected cup-GNS composition, and zero energy on the explicitly junction-generated supported envelope. It does not identify that envelope with every source vacuum, prove zero spatial momentum, or supply compatible tensor induction. The distinction between covariant source implementations and strict endomorphism covariance remains explicit.

The [universal tangent construction](work/universal-tangent-support.md) now puts the full observable-cyclic cup and junction envelope in the normal folium of the universal tangent representation. Its parity-even joint-ground vectors are actual tangent states. Finite occupied two-sided source words also admit reclosure with vanishing excess density, but matching their full-circle translation averages remains open. Tensor composition retains a different obstruction: normality after the complete source word does not establish normality of the occupied intermediate representation. That intermediate support return is still required for a rigid physical fusion-module action.

## Physical sine bound

Let \(\beta_q\) be the minimum centered physical mass-response density over the complete bulk tangent class in sector \(q\), with \(\alpha_{N,q}=(\beta_q-\beta_0)/g\). The physical cups send a neutral minimizing state to an admissible trial state in sector \(k\). Therefore

$$
\boxed{\quad
0\leq\alpha_{N,k}\leq C_N\sin\frac{\pi k}{N},
\qquad C_N=-\frac{2\beta_0}{g}\tan\frac{\pi}{2N}.
\quad}
$$

The [physical construction](work/endpoint-descent.md) now supplies the reclosure hypotheses of the [upper-bound derivation](work/antisymmetric-cup.md). This is an upper bound, not the conjectured equality. Two dynamical tasks remain: prove \(\beta_0<0\), and show that the cup images minimize the response in their target sectors, or otherwise determine the sector deficits. Competing tangent branches can lower those target responses. The derivation retains the identity term required for an uncentered mass source. Exact scaling makes the displayed finite \(C_N\geq0\) independent of \(g\).

## Physical phase adjoint

The cache's local conditional-expectation-valued adjoint identity now has a [physical gauge realization](work/physical-defect-adjoint.md). The proof retains the actual parallel current transports in the gauge kernels, descends through Gauss, and uses the calibrated relation between winding and electric flux. The [twisted Haar calculation](work/twisted-adjoint.md) handles the central flux factors without assuming that the physical algebra is a matter/flux tensor product. On the inherited separating physical test core, including its phase selectors, this gives

$$
\mathscr E\bigl(x\Phi_\lambda(y)\bigr)
=\mathscr E\bigl(\Phi_{\bar\lambda}(x)y\bigr).
$$

The accepted phase-selector argument therefore gives conjugate-kernel detailed balance on each physical finite fusion orbit:

$$
\nu(x)K_\lambda(x,y)=\nu(y)K_{\bar\lambda}(y,x).
$$

This applies at every rank within the inherited continuum/tangent construction. It is stronger than a one-point mass eigenvalue or ordinary spatial reflection positivity. It does not fix the mass-character multiplicity, saturate a Haar atom, or exclude competing orbits.

For \(N\ne3\), a new simple-current orthogonality consequence makes the conditional second moment of the mass response the same in every flux sector of an orbit. For \(N\geq4\) the conditional means also vanish, so the variances agree. The adjoint simple-current fixed point at \(N=3\) and the nonzero possible conditional means at \(N=2\) are retained explicitly. These identities allow the mass function to vanish and supply no positive amplitude by themselves.

The [physical Haar index bound](work/haar-index-bound.md) transports the canonical expectation's completely positive identity summand through the same gauge/flux realization. With \(D_N=\sqrt{\sum_\lambda d_\lambda^2}\), every phase atom satisfies \(\nu(x)\geq D_N^{-1}\), and its conditional weight inside a flux sector is at least \(N/D_N\). This uses a complete-positive canonical-cup decomposition, not just a positive-order index inequality. Combining it with the mass second moment gives, for \(N\geq4\) and \(A=-\beta_0\),

$$
(A-g\alpha_{N,k})(A-g\alpha_{N,k+s_N})
\geq A^2\frac{N}{D_N-N}.
$$

These are physical atom and amplitude constraints. They do not prove atom saturation or a positive lower tension; \(A=0\) remains allowed.

The new [phase-corner construction](work/phase-module-index.md) retains the operator content of that index bound. Compressing by the central support of the fixed-algebra state supplies a normal expectation even when the Haar operation does not descend to the entire GNS operator algebra. Every physical central phase block survives, and its normalized expectation has CP identity coefficient \((D_N\nu_x)^{-1}\). In particular, a proper phase-corner inclusion requires \(\nu_x\geq2/D_N\). If the compressed fixed algebra is a factor, its relative-commutant multiplicities satisfy the integer bound \(r_x\leq D_N\nu_x\), hence \(\sum_{x\in X_k}r_x\leq D_N/N\). Factoriality and a coherent physical fusion-module action remain additional requirements; neither is inferred from spatial ergodicity or from a current central sequence.

The subsequent [mass-factorization theorem](work/phase-mass-factor.md) supplies normal fusion maps on the actual faithful state corner. They act exactly as the physical phase kernels on the central phase projections. The common-coefficient subalgebra is therefore \(S\bar\otimes\mathbb C^{\mathcal O}\), and its conditional expectation intertwines fusion. A compressed mass eigenoperator has a finite phase-character factorization there; on every atom with \(\nu_x<2/D_N\), it equals the complete compressed mass operator. Its fixed-algebra coefficients need not have nonzero state means. Support leakage, internal corner variance, and the coefficient means are kept separate, so this factorization is not a nonvanishing theorem.

## Dynamical selection

The new [branch-selection calculation](work/mass-branch-selection.md) gives an observable test for saturation. Write \(A=-\beta_0\), choose an ergodic neutral minimizing phase, and let \(v_k\) be the variance of the ergodic mass responses in its cup output. For \(N\geq3\) and \(A>0\),

$$
\alpha_{N,k}\leq C_N\sin\frac{\pi k}{N}
-\frac{v_k}{gA(1+r_{N,k})}.
$$

The variance is an ordered, spatially averaged two-point function at fixed bounded mass band, followed by band removal. Equivalently it is the squared mass-channel coupling from the cup image to additional translation-invariant source vectors. Its value is not known. Zero variance at neutral minima and intersection of cup outputs with each target minimizing face would establish saturation; neither follows from the one-point Ward identity. A strict envelope deficit alone would not refute the problem, whose coefficient \(c_N\) is unspecified.

The same note proves that antisymmetric cups already maximize the adjoint mass multiplier among all positive fusion operations with the same N-ality. More one-point fusion identities cannot improve this neutral-state trial bound. A fusion identity for the variance also shows that a deterministic first cup can require a noisy return cup; a deterministic inverse on every phase would be too strong.

The new [source mass-channel calculation](work/source-mass-channel.md) retains the entire finite current–Clifford response matrix, including arbitrary matrix-valued neutral tangent amplitudes. On the source copies carrying the same affine module \(\rho\), that matrix is a unital completely positive image of the original response. Its global neutral stability is therefore automatic and cannot impose sine ratios. The calculation retains the center-resolved leakage matrix and a separate rectangular-current polar comparison for inequivalent affine modules. Neither yields the missing charged-sector minimum or a uniform source gap.

The subsequent [center-resolved calculation](work/center-resolved-mass.md) identifies the antisymmetric source path space with cyclic \(k\)-subsets of \(\mathbb Z_N\), with center action \(\zeta^k\) times subset rotation. In the fundamental source every center character occurs once. The resulting same-sector leakage has an explicit two-occupation formula and gives a genuine improvement of the corresponding scalar-source trial bound when that leakage is nonzero. Within the canonical unitary coset and its reflected sewing convention, the [categorical mass metric](work/categorical-mass-metric.md) gives a sine reciprocity relation, turning the leakage into a positive graph Dirichlet form in the normalized weights \(t_j/\sin(\pi j/N)\). The categorical metric is not assumed to be the physical current Gram matrix.

The new [oriented cap theorem](work/oriented-mass-cap.md) resolves the connectivity needed here. A spectral monodromy identity evaluates the sum of two oriented coefficients; an exact Yang–Baxter identity identifies the inverse orientation with the conjugate source, with its cup phase retained. Every reflected pair of off-diagonal edges has a nonzero quantitative lower bound. The graph is therefore complete after the physical identification \(j\sim N-j\). With \(\theta=\pi/(2N)\), \(s_j=\sin(\pi j/N)\), and \(\eta=\sum_jt_j/\cot\theta\),

$$
\boxed{\quad
\mathcal L_\rho(t)\geq
\sin^4\theta\,\cot\theta
\sum_{j=1}^{N-1}\frac{(t_j-\eta s_j)^2}{s_j}.
\quad}
$$

Thus zero repeated-current charged-cup leakage is equivalent to the sine ray for conjugation-compatible scalar weights. The [sector estimate](work/center-resolved-mass.md) turns this into a quantitative improvement of the charged trial response and bounds the scalar sine-shape error by a small charged-cup minimum defect. This is a stationarity criterion for that charged cup. Global neutral stability is already automatic by complete positivity and does not impose this stationarity; nor does stationarity exclude a lower competing branch. Individual oriented coefficients, a scalar representation of the optimized neutral minimum, and physical target-minimizer selection remain undetermined.

The spatially invariant vectors in the actual mass-variance expression can be identified more precisely: stationary ergodic ground disintegration makes them joint zero-energy and zero-momentum vectors. This [cyclic-channel argument](work/null-spectral-bridge.md) uses the inherited physical tangent construction and needs no boost hypothesis. It directs the selection problem toward an additional source ground component, rather than toward ordinary positive-energy excitations.

The [mass spectral projector](work/mass-channel-spectral-projector.md) now makes the all-energy fusion decomposition explicit and gives a physical low-energy estimate for a bounded smoothed mass average \(B_R\): its spectral weight above \(\varepsilon>0\) is at most \(\mathcal I_B/(4\varepsilon R)\). The bound uses the integrated local double commutator and needs no gap or boost covariance. It quantitatively removes positive-energy leakage as the average grows, but does not lower-bound the remaining norm. The zero-energy mass component is therefore still the unresolved quantity.

For nonvanishing, the new [primary-affinity theorem](work/primary-affinity.md) replaces a global relative-entropy bound by a strict binary information deficit. For a normalized Majorana involution \(U\), chiral density \(\rho\), and \(\chi=D(\rho\Vert(\rho+U\rho U)/2)\),

$$
\Gamma=\operatorname{Tr}\sqrt\rho\,U\sqrt\rho\,U
\geq2e^{-\chi}-1,\qquad 0\leq\chi\leq\log2.
$$

A local inner/collar factorization gives \(\chi_{\rm full}\leq\chi_{AB}+I_\rho(A:C\mid B)\), with an exact sharper expression using the exterior information about the single primary flip. The all-rank Clifford identity identifies \(\Gamma\) with the actual scalar-current mass Gram witness; holonomy is conditioned before averaging. A uniform strict deficit for one tangent family would prove a nonzero neutral response. The needed dynamical information bound is still missing.

## Current information bound

The [current/zero-mode bridge](work/chiral-information-dynamics.md) now excludes one concrete way to lose primary overlap at **every rank**. Its exact Casimir identity gives

$$
\sum_A\{B_{-n}^A,B_n^A\}
\geq\frac{N(N^2-1)}3 I.
$$

With the actual Coulomb coefficients, wall domain and neutral center projection retained, it implies a uniform extensive penalty for support in one fixed nonzero-oscillator-parity block. More quantitatively, a normalized positive neutral amplitude of excess at most \(\delta g^2L\) satisfies

$$
\|X-p_\pm Xp_\pm\|_2+\sqrt\delta\geq\eta_N>0.
$$

Here \(p_\pm\) are support tests in the fixed Ramond chart, not newly asserted physical symmetries. The result excludes exact parity support and its Hilbert–Schmidt approximation on the tangent class. It does not classify more general primary codes or control their exterior information. The [local-current estimate](work/local-current-information.md) also shows why finitely many isolated smooth current directions cannot supply the missing bound: at fixed physical width and time their parity leakage can be only \(O((gL)^{-1})\). Those test inputs are not asserted to be tangent states.

Starting from the accepted cache estimate, the [exact-ground moment theorem](work/current-ground-moment.md) now extends fractional inverse-grade control to every rank. For a center-covariant positive Sugawara weight \(D_h\asymp_N1+L_0\), the exact positive current ground satisfies

$$
\operatorname{Tr}(X_L^2D_h^{-b})
\leq e^{u_Nb}(1-b)^{-v_N}K^{-2b},
\qquad 0\leq b<1,\qquad K\asymp_NgL.
$$

The proof uses the full Cartan family and the finite collection of shifted root grids; it imports the completed Hardy/Schur argument rather than rechecking its rank-two derivation. It does not extend this exact-ground conclusion to arbitrary tangent states or to the critical exponent one.

The [cubic-coordinate calculation](work/primary-code-energy.md) gives \(N-1\) commuting current components of the covariant cubic supercharge, with squared radius equal to its covariant free grade. Their current Ward identity identifies primary intertwiners with joint spectral transport. An exact primary code that reduces these coordinates must kill every detected nonzero current compression, and the actual harmonic electric budget then forces excess density growing as \(g^2\log(gL)\). General approximate codes need not reduce those coordinates. Their complementary leakage and the [two-error/exterior return](work/primary-syndrome-return.md) remain explicit; the result is not a lower bound on arbitrary primary affinity.

The new [Gaussian angular instrument](work/cubic-angular-instrument.md) now gives actual neutral scalar tangent families approximately reducing the normalized cubic coordinates. For \(S_i=Q_iD_h^{-1/2}\), an isotropic Gaussian channel of strength \(u\) preserves their entire one-point distribution and all inherited inverse-grade moments. Its positive merged amplitude \(Z_u\) obeys

$$
\frac{q_0[Z_u]-E_*}{g^2L}
\leq C_N\left(\sqrt{\frac uK}+\frac uK\right),
\qquad
\sum_i\|[S_i,Z_u]\|_2^2\leq\frac{N-1}{2u},
\qquad K\asymp_NgL.
$$

Taking \(u\to\infty\) with \(u=o(K)\) supplies the stated tangent family in the actual gauge domain. The [posterior primary estimate](work/angular-primary-response.md) treats noncommuting amplitudes and, by radial tightness and trace-norm contraction, proves vanishing recorded-branch Gram density for the actual ground in every fixed physical band when \(u\gg K\). This is the opposite regime from the sufficient tangent-energy bound. Moreover, forgetting the record increases the primary Gram. Neither conclusion therefore supplies exact support reduction, a positive physical mass-response density, or a tangent counterexample.

The new [Clifford-correlated variation](work/angular-clifford-variation.md) enlarges this construction to direct amplitudes \(A(S)X_L\), where \(A\) is a smooth Clifford-valued symbol of definite center character. Every nonvanishing normalized branch is an actual tangent family in that character's electric sector. Along a common subsequence, their mass response defines a bounded operator \(M_{\rm ang}\) on \(L^2(\mu;\mathrm{Cl}_{N-1})\), with a physical sectorwise variational bound

$$
\beta_k\leq\inf\operatorname{spec}
\bigl(M_{\rm ang}|_{\mathcal H_{{\rm ang},k}}\bigr).
$$

If the scalar input attains the full neutral minimum, the constant identity symbol must be a bottom eigenvector of this operator. A nonzero mixed response to an orthogonal neutral angular symbol gives an explicit improving two-dimensional tangent trial. This converts the earlier finite-energy instability into a genuine tangent stationarity test. The same note proves exact scalar optimization within the strongly joint-cubic-reduced tangent class, up to finitely many zero-frequency terms of vanishing density. The constructed angular family does not yet meet that stronger reduction hypothesis.

The new [angular primary-kernel calculation](work/angular-primary-kernel.md) now evaluates the structure of those mixed responses on the Gaussian-reduced family. Its actual band pairings converge to a positive matrix-valued measure. The cubic curl identity makes its off-diagonal matrix a real chord projector, and adjoint-pair exchange makes its diagonal part real symmetric. The resulting mass form is a positive-weight mixture of Clifford reflections. Consequently **every Clifford-traceless macroscopic angular mixed response vanishes**, and scalar optimization is exact within this angular trial model. The scalar identity is minimizing precisely when the pair measure has constant row mass. Neither that row mass nor the total nonzero weight is known. The result does not cover the raw exact ground without angular reduction or exhaust all physical tangent states.

The supporting [angular Dirac estimate](work/angular-dirac-mass.md) controls the complete physical-band primary anticommutator by \(o(L)\). It proves that the angular mass operator commutes with both left and right multiplication by \(c(s)\); the diagonal reflection measure is tangent to the sphere. This is an actual ordered mass-form result, not an inference from one localized packet. The charged angular spectrum still depends on the unknown pair measure and its reflection transport.

The [angular holonomy calculation](work/angular-holonomy-gap.md) evaluates that transport on the complete sphere: three chord reflections generate every tangent reflection, so the holonomy is \(O(N-2)\), with parallel Clifford sections exactly \(1\) and \(c(s)\). Both are center neutral. If a positive scalar optimizer exists and its reweighted occupied pair measure dominates a positive multiple of the full product measure with nonatomic full support, a compact transport operator gives strictly positive gaps in every charged angular trial sector. Neither that measure lower bound nor exhaustion of the full physical tangent minima is established, and the criterion determines no sine ratio.

The [current-centrality estimate](work/cubic-current-centrality.md) shows that each fixed smooth current-loop word commutes statewise with the normalized cubic coordinates with squared error \(O_N(\log^B K/K)\), while an actual primary packet asymptotically anticommutes with the full Clifford-valued normalized cubic operator. These are nontrivial current central sequences, not identified GNS central observables or phase labels. The [exact angular stationarity identity](work/angular-stationarity.md) retains the unsigned stiffness and convexity terms; repeated Gaussian steps add their covariance rather than resetting their cost.

The actual affine representation also rules out a proposed finite-angle shortcut. The [coroot extremal construction](work/cubic-extremal-angle.md) proves that, even at fixed holonomy and Cartan weight, high-radius joint cubic directions densely fill \(S^{N-2}\), with angular approximation error \(O(1/R)\). This is a statement about available representation vectors, not about their probability in the ground. Occupied primary transport and the critical angular scale still require dynamics.

The [higher-primitive calculation](work/higher-primitive-direction.md) adds one genuine commuting current charge: the first higher supercurrent satisfies \(\{G_0,U_0\}=\sqrt6\,W_0\), with \(W_0\) current-only and commuting with every \(Q_i(0)\). Its creation-sector growth and composite primary anticommutator require additional occupied-moment and covariant-normalization estimates. It does not supply another admissible bounded Clifford direction or a constraint eliminating the unknown scalar pair weight.

The [screening analysis](work/current-primary-screening.md) proves that every ergodic phase in a physical fusion orbit has the same local current/gauge restriction as its input. The [returned-cup entropy bound](work/current-screening-affinity.md) therefore concerns extension information; it is not a primary-flip entropy bound. For an actual global chiral density decomposition, postselection cannot increase the probability-weighted primary Gram. Equality of bulk local restrictions alone does not identify that full chiral density, so these statements are kept distinct.

The [current-ground restriction estimate](work/current-ground-restriction.md) uses the actual Coulomb kernel to control the modular/Wigner–Yanase convexity defect of every fixed physical current packet. That defect vanishes between any pair of scalar tangent families. Its [exact positive remainder](work/current-convexity-defect.md) gives faithful finite-circle rigidity, but thermodynamic supports can separate in the global current commutant. Local current-state uniqueness and a primary information deficit do not follow from the vanishing defect alone.

The new [polar comparison](work/polar-fixed-algebra.md) targets a weaker useful selection result: preserving the full physical Haar restriction under neutralization would orient each individual fusion orbit by a neutral minimum. Exact one-chiral marginal preservation and the mixed estimate with one current packet are proved. Their extension to bounded current words leaves explicit support-return and inverse-density factors; finite holonomy transport also leaves an actual weighted-capacity question. The constructed affine and gauge obstructions have finite physical form energy, but are not tangent counterexamples. The [positive-energy propagation lemma](work/ground-tube-propagation.md) extends a genuine local null vector through a separated time tube. Its use here still requires converting the sandwiched polar defect into a local null vector and proving tube generation. Neither full Haar-restriction preservation nor per-orbit neutral ordering is claimed.

The new [chiral reflection pairing](work/chiral-reflection-pairing.md) passes positive-amplitude chiral positivity directly to bounded proper-interval physical tests, retaining the Klein phases, common-anchor gauge completion, and parity blocks. This is separate from spatial reflection positivity. Bounded multiplication by one normalized primary in this reflection seminorm would already force positive primary overlap, but the required modular-return bound is not established. The [support-pairing analysis](work/primary-support-pairing.md) likewise shows why a faithful ground corner or nonzero local mass norm cannot replace a surviving compressed primary and an identification with the canonical chiral joining.

The new [right-only absorption](work/chiral-absorption.md) removes one concrete obstacle to canonicalization. Its even right-chiral source encoding has the inherited Casimir-linear free/electric cost and preserves the complete left marginal conditioned on the target gauge coordinate. The source dephasing is performed on the actual bridge environment, not treated as a classical channel after an arbitrary gauge-frame pullback. For an ordinary tangent output \(\{Z_j\}\), its one-sided positive amplitudes satisfy \(h[R],h[P]\leq2\sum_jh[Z_j]\); each is therefore tangent separately. Averaging the many-output construction controls a fixed block's energy by \(e_*R+O(1)\) after taking the input circumference limit first.

The [anchored coefficient algebra](work/anchored-coefficient-algebra.md) and [proper-block extraction](work/proper-block-extraction.md) now identify the actual limiting coefficient state and its channel on one exhausting CAR algebra. The retained core is in the channel's exact multiplicative domain. Its target holonomy is supplied by independent Haar bridges and the auxiliary; no complementary input field or original circle holonomy enters the channel. The [canonical-joining squeeze](work/canonical-joining-comparison.md) therefore applies to these actual coefficient states, with the target gauge coordinate retained.

The [canonical primary realization](work/canonical-primary-realization.md) closes the remaining pairing interface. The target coefficient state's intrinsic affinity equals the physical gauge-conditioned square-root Gram. Bounded chiral pairs, and smooth currents with the established second-moment control, converge to the canonical standard-form joining. A positive affinity for one compact primary packet produces an extensive fixed-band Gram and proves \(\beta_0<0\). In particular, with \(p_\varphi\) the support of any admitted anchored chiral lift,

$$
\boxed{\qquad
\beta_0=0\quad\Longrightarrow\quad
p_\varphi\psi_L(f)p_\varphi=0
\quad\text{for every compact primary packet }f.
\qquad}
$$

This is an exact global support constraint derived from actual tangent competitors. It does not follow from a small finite-circle Gram density alone, and does not imply current-support reduction or exclude two-primary returns. Excluding this support by the dynamics remains the nonvanishing problem.

The [full-current branch](work/current-support-branch.md) removes a genuine smooth packet from the completely positive jump part. Its no-jump heat branch has circumference-uniform vacuum overlap and bounded excess energy; no bounded current norm or inverse-density estimate is used. A compatible infinite-volume removed-jump form would force support reduction, but its gauge-kernel form identification is not supplied by bounded canonical-pair convergence.

A second route now gives an unconditional physical support constraint. The [local current-loop refresh](work/current-loop-refresh.md) has cost linear in the mixing probability and additive cost for disjoint packets. The [retained-defect estimate](work/current-loop-defect.md) extracts a positive density of actual local electric directions while preserving that cost for the residual form. The [standard-form boundary theorem](work/square-root-support.md) proves, for arbitrary normal positive functionals,

$$
\xi_{\varphi+t\psi}
=\xi_\varphi+\sqrt t\,\xi_{\psi_{1-p_\varphi}}
+o(\sqrt t).
$$

Its unbounded-current extension uses only the established second moment. If a full current packet had \((1-p_\varphi)S_f^a\xi_\varphi\ne0\), a small fixed loop rotation would produce a strictly positive \(\sqrt t\) current-form decrease, contradicting the physical \(Ct\) cost at positive packet density. Therefore every admitted neutral tangent lift satisfies

$$
\boxed{\qquad
(1-p_\varphi)S_f^a\xi_\varphi=0.
\qquad}
$$

This is a vector-domain statement for the actual unbounded current; it does not yet prove \([p_\varphi,e^{isS_f^a}]=0\). A suitable invariant current core or a direct domain-invariance theorem is still needed for that stronger conclusion; stronger moments alone have not supplied it. It is also distinct from a surviving primary compression.

The [cutoff-domination criterion](work/current-support-cutoff.md) identifies a concrete sufficient upgrade: positive-energy cutoffs \(E_n\) with \(\varphi(E_n aE_n)\leq c_n\varphi(a)\) give the required graph approximation for currents bounded by that comparison energy. No uniform bound on \(c_n\) is needed. Such a comparison family has not been identified in the actual limiting lift. The proposed alternative through bounded current functions fails: the [current-defect calculation](work/current-defect-calculus.md) exhibits an intermediate-support return with zero defect for a generator but positive defect for its square, even in a commuting-unitary refresh. The natural-cone Markov property cannot supply that missing ordinary functional-calculus inequality.

The [local cubic Ward calculation](work/local-cubic-support.md) does use the proved vector condition directly. It extends primary detection to one-current descendants on their actual domains and gives an exact bilocal cubic return identity. The affine central term forces a strictly positive complementary two-error return at every rank. This remains compatible with one-primary detection; it shows why that complementary return cannot be discarded. A coincident supercurrent limit or a thermodynamic global \(Q_i\) reduction still requires additional control.

The [local primary-return calculation](work/local-primary-return.md) identifies another precise limit of repair. Under the zero-response support constraint, mixing with one primary-conjugated state converts a two-primary canonical return into a one-primary affinity with the exact factor \(2\sqrt{t(1-t)}\). But graded locality and canonical-affinity continuity force that return's spatial Cesàro mean to vanish. A single bounded-cost local repair therefore supplies no extensive witness under the same hypothesis; this does not assert pointwise decay or vanishing of every two-primary return.

The [universal primary-support construction](work/tangent-support-induction.md) combines all neutral tangent lifts. Convex mixtures make their joint ordinary support \(P\) satisfy \(PUP=0\) for every compact real primary unitary. Physical cup neutralization and the complete index bound put \(P\) in the current bidual without assuming its centrality. Cups and full-junction matrix operations preserve this exact compression. In contrast, the actual primary-induced current functional \(\mu_U(b)=\varphi(UbU)\) has \(\mu_U(1-P)=1\). Showing that this functional returns to tangent support, for example by domination by an admitted tangent current state, would exclude zero response. The existing cup/junction domination does not control that complementary primary component.

The [Clifford-correlated variation](work/neutral-mass-instability.md) proves an all-rank obstruction to a stronger scalar shortcut. For every \(N\geq3\), an actual neutral finite-energy zero-mode amplitude can improve its mass Gram linearly through Clifford correlations while its root-mean-square scalar replacement changes only quadratically. These amplitudes are not shown to be tangent. The inherited scalar witness criterion for **nonvanishing** remains valid, but an exact scalar replacement of the optimized bulk minimum needs additional dynamics and cannot follow from the CAR alone.

## Constructed primary coherence

The [odd-flux cofactor construction](work/odd-flux-cofactor.md) supplies a different nonvanishing criterion at every even rank, now restricted to primitive flux. In an odd center-flux component, the positive-mass derivative is a sum of squared chiral Pfaffian minors; nonnegative local mass profiles give nonnegative additive cofactors. A flux-one clock/shift background proves strict finite-volume positivity without rank enumeration. The positive physical density \((1+\operatorname{Re}(\varepsilon_b U^b))\rho_{\rm th}\) has exactly the same massless energy distribution as the ordinary Gibbs state, by the canonical Clifford center trace. After the specified cofactor matching, its mass density is \(-\mathcal C_b/(TLZ_{\rm u})\). A uniform primitive-flux inserted-cap comparison would make \(\mathcal C_b\) extensive by adding disjoint local profiles, and hence prove \(\beta_0<0\) through an admitted zero-temperature tangent sequence. That relative boundary-Gram lower bound and the required parity-changing canonical sewing remain unproved; finite-volume cofactor positivity alone is insufficient.

The new [elliptic-bundle theorem](work/torus-kernel-multiplicity.md) determines the exact minimum number of torus zero-mode doublets over all smooth connections. Put \(d=\gcd(N,b)\) for center flux \(b\). The minimum is \(d-1\) for periodic spin on both cycles; for every nontrivial spin line it is \(d\) when \(N/d\) is even and zero when \(N/d\) is odd. Atiyah's semistable decomposition gives the lower bound there, while the first Harder–Narasimhan subbundle gives at least \(d\) zero modes in the unstable case. Generic distinct stable summands attain the bounds. Thus a nonprimitive odd flux at even rank has at least three doublets for every connection, and its linear local cofactor vanishes identically. The theorem also passes to any matched compact-resolvent rough limit in the same component; it does not construct that component's measure or amplitude.

The independent [canonical selection calculation](work/center-mass-selection.md) gives the same restriction directly from the accepted Ramond factorization. When \(N/d\) is even, \(W^b\) has \(d\) occupation modes of phase \(-1\), and its trace annihilates Clifford degree below \(2d\). Every time-ordered amplitude with fewer than \(d\) bounded mass insertions therefore vanishes. Its one-insertion conclusion passes through the inherited physical mass-source limit. For a coprime twist at even rank, the fixed-circle zero-temperature normalized derivative is exactly \(N t_{N/2}(L,g)/2^N\). Primitive linear cofactors thus isolate the middle mass weight; their positivity alone cannot determine the sine ratios or make that weight extensive.

A different route now creates an actual positive mass-band witness from a massless ground family. The [packet refresh](work/primary-variation.md) mixes a chiral density with its color-averaged Majorana conjugates. Its primary affinity is at least \(2\sqrt{t(1-t)/(N^2-1)}\). Its screened current defect has a local inverse-square scalar cost, but the complete energy bound also needs the mixed term and gauge mean.

The [physical refresh estimate](work/primary-refresh-energy.md) supplies that complete comparison. Anchored Wilson paths give contraction of the exterior electric form; an ordinary collar workspace and the actual mean/Dirichlet decomposition control the interval form with its common scalar. Convexity of the square-root energy then bounds one packet's cost by \(O_N(tg)\). Disjoint packets have additive cost and do not erase one another's affinities. After the inherited scalar reduction, the construction gives normalized neutral scalar-current families satisfying

$$
\frac{q_0[P_t]-E_*}{L}\leq K_Ng^2t+o_L(1),
\qquad
\frac{\Gamma_{Q(t)}(P_t)}{L}\geq b_Ng\sqrt t-o_L(1).
$$

Here \(K_N,b_N>0\) are packet-estimate constants, not the proposed sine coefficient. For each \(t>0\), the physical band \(Q(t)\) is fixed before the circumference limit. This is a constructive energy–Gram tradeoff, including the changed correlations and physical gauge domain. Its guaranteed witness vanishes as the excess-density allowance tends to zero. It therefore does not prove a nonzero tangent response. No off-tangent identification with the renormalized derivative or strict finite-mass quadratic energy gain is inferred.

The [stationarity continuation](work/primary-refresh-stationarity.md) bounds the complete exterior electric contraction loss for an actual ground input by \(O_N(gt)\), and gives a finite initial exterior susceptibility. A [finite-difference response estimate](work/refresh-linear-response.md) identifies the boundary layer that prevents a formal finite-circle derivative from being used uniformly when primary affinity becomes small. The accepted grade inverse moments do not control the density eigenvalues in that derivative.

The [cooling construction](work/refresh-cooling.md) now produces actual neutral scalar tangent families from a fixed nonzero refresh, with an explicit heat-normalization and energy-density bound. What is missing is retention of a positive fixed-band Gram during this cooling. Its evolution is recorded with the unsigned covariance intact; imaginary-time positivity is not being treated as mass monotonicity.

The new [ground-normalized pairing](work/doob-primary-pairing.md) makes that limitation precise. The actual current heat has a bounded unital completely positive Doob transform, and the primary Gram is a positive two-leg functional whose conserved total weight is exactly the unknown ground Gram. If that density vanishes, the established refreshed witness requires a diverging relative order amplification against the ground. The [electric heat calculation](work/electric-mass-heat.md) also retains the nonzero physical-band edge and connection terms; even the complete-core electric commutation leaves an unsigned normalized covariance. Neither reformulation provides the missing nondecaying lower bound.

## Complementary result

* The [finite-circle bridge](work/bulk-tangent.md) gives a sufficient source-specific criterion for recovering the bulk derivative from the exact finite-circle mass matrix without assuming a uniform spectral gap. It requires both an extensive reduced susceptibility and a diagonal bound excluding competing branches with subextensive energy and a lower extensive mass response. Neither bound has been proved for this Hamiltonian.
* The [sine-residual estimate](work/sine-structure.md#quantitative-sine-residual-test) shows that a subextensive physical fusion-Ward residual would force the quadratic Clifford weights toward the sine ray. The actual residual and a positive extensive amplitude remain uncontrolled.
* The [Dirac spectral route](work/mass-spectral.md) gives a conditional shrinking-window mode-count criterion for neutral nonvanishing. It also quantifies why positive untwisted spectral information does not determine electric-sector tensions: their Fourier projection can require exponentially accurate cancellations.
* The [cyclic generator calculation](work/mass-overlap.md) identifies the sine vector exactly with the spectrum of one half of a cyclic square-root Laplacian and computes its positive jump kernel at arbitrary rank. Extracting that generator from the physical theory is an additional dynamical problem; positivity alone allows other profiles.
* An [auxiliary affine realization](work/affine-source-realization.md) embeds the required current modules into a general-rank free-fermion theory and identifies the global coset energy shift. Local coset leakage prevents replacing the physical source by that auxiliary free theory.
* The [continuous-current investigation](work/continuum-mass-channel.md) derives a fixed physical annulus occupation bound for actual scalar tangent amplitudes. It obstructs an identification that preserves their equal-time current quadratic forms while treating the same currents as annihilators of a null Sugawara vacuum. A nontrivial polarization/zero-mode map and appropriate uniform integrability would be needed. Its [spectral companion](work/null-spectral-bridge.md) retains the vacuum atom that positive-null-momentum estimates cannot determine.
* A [focused literature check](work/literature-scan.md) found no replacement for the missing dynamical argument in the sources inspected. This is not an exhaustive open-status claim.

## Requirement status

| Requirement | Current evidence |
| --- | --- |
| Ordered continuum and bulk limits | Accepted preceding-unit result |
| Finite nonnegative first mass coefficient | Accepted preceding-unit result |
| General-rank positive local mass-loop operation | New explicit mixed-induction construction |
| Auxiliary source connection and closed current form | New construction with inherited input-form identification |
| Actual output electric sector and physical reclosure | New output-anchor construction, retained-core center calibration, and bounded-cost absorption; awaits review |
| Sine upper envelope for the specified coefficient | New physical tangent-map derivation within the inherited continuum framework |
| Scalar charged-cup rigidity | New all-rank oriented-cap bound; zero leakage is equivalent to sine weights, but physical stationarity is open |
| Canonical chiral joining | Actual proper-block realization; zero neutral response forces an exact global primary support code |
| Actual local-current support constraint | Complementary current vectors vanish for every neutral tangent lift; strong unitary support reduction is not yet proved |
| Same-sign source rotation | Free/smooth identity and weak-area geometric Yang–Mills identity established; canonical history-law comparison remains open |
| Canonical global holonomy law | Complete Coulomb frame plus Haar rotor gives group Brownian motion and the actual torus commutator closing; local enhanced connection matching remains open |
| Torus mass-insertion selection | Exact smooth kernel minimum at every rank and matching canonical Clifford selection; primitive flux is necessary for an odd-flux linear cofactor |
| Charged angular response | Exact transport holonomy; positive trial-sector gaps conditional on an occupied pair-measure lower bound, with full tangent comparison still open |
| Nonzero common amplitude | Open |
| Sine equality across every flux sector | Open; target-minimizer saturation or another lower bound is needed |
| Strict positive tension on a small-mass interval | Would follow from positive sine slopes; still open |

## Next direction

The immediate targets are dynamical. Canonical chiral joining and its coefficient-state interface are closed; they should not be repeated as missing constructions. For nonvanishing, the target is to exclude the exact global primary support code while retaining the proved full-current vector constraint. A primary Ward argument using that constraint directly, or a justified current-core upgrade followed by physical primary-sector absorption, would address it. The local cubic Ward identity currently forces complementary return rather than excluding the code. At even rank, the positive **primitive-flux** cofactor supplies the additional concrete target of a uniform inserted-cap Gram comparison; the new selection theorem rules out nonprimitive odd flux for this purpose. Strong unitary reduction, global charge normality and a translation-KMS property are not supplied by local normality or the second-moment estimate. The latest support investigation also found that spatial translation smoothing does not supply the needed positive current-comparison energy. Converting finite current-loop mixing slopes into unbounded-current support reduction remains an unproved possibility; bounded spectral truncation has no justified uniform small-mixing limit. The known local repair has a vanishing spatially averaged witness under the code hypothesis; a homogeneous operation that changes the relevant representation support would be needed. Positive angular pair weight, fixed-band Gram retention along cooling, or a strict primary information deficit remain alternative dynamical targets.

The macroscopic Clifford-traceless angular mixed response is settled: it vanishes and scalar optimization is exact in that trial model. General primary/exterior information and microscopic cubic-coordinate coherence remain; finite angular support is excluded as a representation shortcut. For the profile, the oriented source cap supplies scalar rigidity. The new angular holonomy theorem isolates an occupied pair-measure minorization sufficient for positive charged **trial** gaps, but full tangent comparison and the actual sine eigenvalues remain undetermined. The full-field junction route has a universal normal tangent envelope, but still needs intermediate representation normality for tensor return and joint vacuum selection. For the Euclidean route, weak-area geometric rotation and source integrability are available under the fixed continuum torus law, and the canonical temporal limit is proved separately at each spatial cutoff. The global holonomy law is now identified from the complete Coulomb frame; the remaining local comparison must couple the current-noise-dependent based frame, actual projection range, transported Cartan mode, and mixed quadratic enhancement to that same history. The independent-rotor spatial-recut theorem supplies one local input, but cannot be conditioned on a frame made from the same current noise. A common finite scalar is harmless for normalized source ratios. A weak-area canonical ratio match would then extend to every positive aspect ratio by holomorphic continuation. Detailed balance, graph connectivity, and the automatic same-module complete-order bound do not establish minimizing-phase selection. A source-specific result is sufficient; a uniform gap for the entire theory is not required by these formulations.

The physical source and output endpoint construction should be retained rather than reopened without new evidence. Another computation of category minima, a fixed-small-rank example, or positivity of an abstract finite Markov kernel would not address the remaining gaps. No numerical Hamiltonian diagonalization or tension fitting was used. No research edit was made to the entry, Owner's supplied input, the read-only cache, the preceding units, or the repository guide.
