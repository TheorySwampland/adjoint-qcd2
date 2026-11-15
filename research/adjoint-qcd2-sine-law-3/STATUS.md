# Research status

Updated: 2026-11-15. The [specified all-rank proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The latest batch closes the bounded-current domain gap, constructs commuting physical cups in both chiralities, and proves that every joint phase orbit has a neutral mass minimum. It also gives a quantitative electric infrared bound and excludes escape of fixed local current energy. The dimension-one boundary \(N=2\) is complete within the inherited framework, now with a quantitative slope comparison. For \(N>2\), noninvertible primary return and saturation of the charged mass bound remain open. The new derivations await independent review.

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

The [full field junction construction](work/neutral-source-junction.md) extends the source Hamiltonians to neutral finite alpha-induced words and their reducing summands. Bounded full field junctions intertwine the closed Hamiltonian, electric center, and grading. The [temporal trace theorem](work/temporal-source-trace.md) supplies trace-class heat semigroups at every fixed positive circumference and coupling, positive time-reflected junction amplitudes, and positive fusion trace sums with integer multiplicities and both q-type parities retained. These are temporal source results. The ordinary NSNS quarter-turn is now supplied by the common network construction below; center-twisted and Ramond extensions retain their separate sewing requirements.

The free and smooth-background part of that network is now constructed. The [spin algebra and corner](work/spin-source-sewing.md) come from the actual stabilized free-fermion Q-system, with parity as its Nakayama automorphism. [Same-sign source sewing](work/same-sign-network-source.md) identifies the temporal Hilbert space, full charged fields and junctions with the existing alpha-induced source. The [calibrated rotation theorem](work/calibrated-spin-rotation.md) retains the original winding operator on a normal, parametrized sewing collar and preserves the ordinary NSNS trace, including both q-type identity channels. Its canonical quadratic current contact is rotationally scalar after the prescribed gauge completion. The [smooth Dyson estimate](work/smooth-current-background.md) sums the distributional current identity in trace norm for every fixed smooth background. This theorem concerns the actual same-sign source and its reducing subobjects; it does not replace them by the mixed mass-cup auxiliary source or infer a rough-gauge integral from free characters.

The [horizontal NS construction](work/current-network-rotation.md) provides bounded current-character operators and the exact free-matter modular trace identity. The new normalized comparison below supplies its interacting continuation for the specified ordinary NSNS same-sign networks. Sector Fourier projectors still rotate into boundary-twisted amplitudes, not automatically the same sector projector. The [stress transmission result](work/defect-displacement.md) includes the electric square and inhomogeneous transfer generators; its contact and corner data are retained by the calibrated ordinary spin sewing rather than inferred from stress transmission alone.

The [two-cutoff calculation](work/two-cutoff-current-scalar.md) identifies the common scalar required before temporal smoothing is removed. Its exact central two-current contraction has a uniform \(O(R^{-1})\) spatial remainder after the matched reference is retained; using the canonical one-direction scalar prematurely would leave a spurious logarithmic mismatch. The [trace-tail estimate](work/renormalized-trace-tail.md) also gives canonical heat convergence in trace norm with bounded insertions. The [four-current Ward calculation](work/four-current-ward.md) retains every cyclic ordering, source Casimir and zero-mode resonance. Its [cutoff estimate](work/four-current-cutoff.md) bounds the connected fourth-order tail uniformly by \(O((1+\log R)/R)\), and resums all two-point polarization rings. The subsequent direct amplitude construction bypasses the need to sum every connected-current order for the ordinary NSNS comparison. Center-twisted networks are not covered by that bypass without their own matched sewing.

The [all-order cycle estimate](work/current-cycle-majorant.md) controls the complete single-fermion-loop family in an elliptic Gaussian representative by \(C^r r!\), including its cutoff error. Its Borel transform therefore converges locally and uniformly; an ordinary convergent sum of the full network is not inferred. The [massless determinant construction](work/massless-determinant-amplitude.md) treats the amplitude directly: \(\det_3\) continuity and the centered quadratic response give convergence in probability at arbitrary fixed coupling, through determinant zeros. A polynomial unnormalized cofactor bound gives \(L^p\) convergence under an explicit weak-noise margin. The canonical replica heat bound is now applied to the matched ordinary Ramond/NS history and primitive cofactor in the construction below, giving all-area integrability for those amplitudes. That application does not assert an all-area moment theorem for arbitrary full-field source networks.

The [local rough-gauge calculation](work/rough-gauge-quadratic.md) controls the critical quadratic response on the same axial approximants as the accepted Coulomb-gauge construction. Its additional local structure is a pointwise orthogonal color rotation of a linear Gaussian field plus a positive-regularity remainder. The polarization commutator gains regularity, leaving precisely a Gaussian Wick subtraction. Together with [norm-resolvent gauge transport](work/rough-dirac-domain.md), this supplies a localized massless determinant-modulus limit without an interacting inverse bound or an unjustified \(H^1\) gauge multiplier. The leading scalar agrees with the axial two-current symbol; its finite part remains an explicit covariance-trace comparison. The orientation and global probability construction are supplied below; canonical regulator matching and the required global integration estimates remain distinct.

Several of these interfaces are now closed in their specified scope. The [massless Pfaffian orientation](work/massless-pfaffian-orientation.md) proves that the ordinary NSNS Majorana amplitude is nonnegative through every zero: the real skew Dirac operator anticommutes with a fixed complex structure, and its Pfaffian is a squared complex Pfaffian. Compatible spectral-window transitions preserve that orientation. The existing ordinary rough limit is therefore the canonical amplitude itself. Odd-index spin/center components instead have forced massless zeros; general inserted source amplitudes are not asserted positive.

The [regular-gauge sewing theorem](work/rough-gauge-sewing.md) proves gauge independence under independent mollification, using the regularity gained by transitions between two regular rough connections and the transverse Maurer–Cartan commutator. A quadratic IMS identity and [principal-bundle patching](work/rough-dirac-patching.md) sew the local enhancements without an additional divergent seam scalar. The [coupled torus atlas](work/torus-axial-atlas.md) uses the exact Yang–Mills commutator law and endpoint repair. Its [seam enhancement](work/seam-quadratic-enhancement.md), based on the [Brownian rotation commutator](work/brownian-rotation-commutator.md), retains the same joint Wong–Zakai drivers. This gives a global ordinary NSNS probability limit under one fixed continuum torus Yang–Mills law, with the finite reference-scalar conversion explicit. Polynomial chart bounds and all-moment noise control now remove the cutoff strata: in the stated weak-area margin the actual source amplitudes converge in every finite \(L^p\). A localized Haar-disintegration and enhanced small-ball argument makes the ordinary denominator strictly positive. None of these conclusions relabels the fixed continuum law as a canonical finite-cutoff law.

There is now an [actual source-amplitude estimate](work/local-source-amplitude.md) as well. Local original-CAR charts, their exact puncture relocation, and the represented full-junction and center seam relations give a polynomial unnormalized cofactor/variation bound. The quantitative torus atlas supplies its rough-field and centered-quadratic inputs, proving weak-margin \(L^p\) convergence under that fixed continuum law. This includes the actual finite temporal coupon data; it does not rely on an ordinary determinant being silently substituted for a source. A separate [flavor-block extraction](work/flavor-block-extraction.md) expresses every untwisted current block and its full temporal multiplicity matrices by finitely many auxiliary Gaussian flavor seams. That is a trace-factorization result; its center-twined evaluation rank remains separate.

The [fixed-current-cutoff temporal theorem](work/fixed-current-time-limit.md), with its [trace argument](work/time-colored-trace.md) and [source-bundle control](work/current-control-bundle.md), identifies smooth colored histories with the canonical source heat evolution at each fixed spatial cutoff. It retains the rotor, Gauss constraint, positive soft-wall form, matched scalar and finite bounded insertions. Controlled endpoint repairs are allowed through their joint enhanced-driver convergence. The [white-current frame theorem](work/white-current-frame.md) proves that an orthogonal mixing of fiber-current controls preserves the white-time Hamiltonian. The particular calibrated polar rephasing is constant inside an open alcove, so it preserves even the finite colored law. A changed projection range, mixing with rotor controls, or an omitted Cartan zero mode needs the additional constructions below; the ordinary network comparison is not inferred from the two separate limits alone.

The [complete Coulomb-frame calculation](work/coulomb-holonomy-diffusion.md) identifies its global holonomy marginal. Summing every shifted root mode gives the inverse-sine angular metric; the inherited Haar rotor supplies the constant Cartan direction and radial drift. The reconstructed spatial-circle holonomy is group Brownian motion, and its actual constant-gauge trace closing gives exactly the torus commutator law, including prescribed central translates. The new [interval holonomy calculation](work/interval-holonomy-diffusion.md) extends this to every fixed spatial subdivision: covariant Parseval and the exact Haar pushforward give independent link Brownian generators with times proportional to interval lengths. Actual vertex-gauge closing therefore gives the heat-kernel Yang–Mills law on every fixed rectangular graph. The cutoff estimate is not uniform over arbitrary graph refinement, and finite graph laws alone do not determine the fermionic quadratic enhancement.

The [spatial projection comparison](work/spatial-current-projection.md) controls recutting a spatially smooth rotation independent of the current noise, with its finite omitted-Cartan correction retained. The [current-driven curvature construction](work/current-driven-curvature.md) treats the actual dependent frame. Its diagonal Stratonovich contraction sums to \(\nabla\log J\) and cancels the Haar-rotor drift, leaving an explicit \(O(R^{-1})\) cutoff remainder. Including the independent Cartan rotor noise gives white curvature by adapted orthogonal martingale rotation. The [adapted quadratic theorem](work/adapted-current-enhancement.md) uses a double Itô integral and a pathwise equal-time trace estimate to identify the centered quadratic limit, including mixed-cutoff interpolation. The [Volterra area calculation](work/volterra-current-area.md) supplies the actual antisymmetric spatial area and excludes an additional area drift. The [rough axial lift](work/current-axial-rough-lift.md) obtains the weighted line-difference estimates needed for rough-additive convergence, then applies the deterministic local Coulomb construction and its continuous polarization correction. This supplies the nonlinear local enhanced connection on the same canonical approximants, with polynomial regular-domain constants.

The [rotor-loop comparison](work/rotor-loop-comparison.md) supplies the exact ordinary temporal closing. It conditions the radial rotor to return while leaving the current noise independent; the actual residual Cartan seam is retained as \(w(x)=\gamma(T,x)t\gamma(0,x)^{-1}\). Every proper cyclic time interval has a cutoff-independent bounded density relative to the unconditioned law. A stopped Haar cutoff gives an \(O(\varepsilon)\) probability of approaching a wall within distance \(\varepsilon\). Combined with the polynomial localized source estimates, this yields a nonempty smaller weak-area \(L^1\) margin without requiring all inverse-wall moments.

Combining the smooth spin theorem with enhanced gauge-orbit comparison and weak-area uniform integrability gives an [integrated geometric network rotation](work/weak-area-geometric-network.md) for the ordinary torus Yang–Mills functional. The new [canonical network assembly](work/canonical-network-ratio.md) now identifies its normalized ratio with the actual canonical massless source trace on a nonempty weak-area interval. It retains the full same-sign source, bounded junctions, spin collar, residual seam, and both q-type identity channels. The finite-cutoff scalar and radial normalization cancel exactly in the source/ordinary quotient. Only common deterministic factors cancel; holonomy-dependent finite potentials and random atlas corrections remain inside the amplitude. A cross-regulator estimate, the fixed-bundle source variation, and the wall probability bound give the required \(L^1\) convergence to the same geometric functional, whose ordinary denominator is positive.

The [weak-area continuation theorem](work/weak-area-continuation.md) now applies to this ordinary normalized rotation. The actual unit-circle source forms and the fixed bounded horizontal insertion have holomorphic heat traces in the exchanged size. Cross-multiplying by the two ordinary traces extends the identity from the weak-area interval to every positive exchanged size, for the fixed networks covered by that analytic convention. In particular, for the actual \(D_X^\dagger D_X\) and same-sign \(Y=X^\dagger\otimes_F X\),

$$
\frac{\operatorname{Tr}(D_X^\dagger D_Xe^{-T H_{\rm NS}(L)})}
{\operatorname{Tr}e^{-T H_{\rm NS}(L)}}
=
\frac{\operatorname{Tr}e^{-L H_Y(T)}}
{\operatorname{Tr}e^{-L H_{\rm NS}(T)}}.
$$

This is an ordinary **NSNS** statement. It does not itself construct an all-area Euclidean integral, identify an electric-sector Fourier projector after rotation, or provide a Ramond spin conversion. The primitive-flux Ramond mass insertion is now matched separately below. The ordinary rotation also has the following spectral consequence, but it does not determine a nonzero bulk mass matrix element.

The new [source ground-floor theorem](work/source-ground-floor.md) uses the uniform trace sandwich

$$
r_X\leq
\frac{Z_{X^\dagger X}(\tau,\ell)}{Z_1(\tau,\ell)}
\leq\|D_X\|^2.
$$

Taking \(\tau\to\infty\) at each fixed \(\ell\) proves \(E_{X^\dagger X}(\ell)=E_{\rm NS}(\ell)\) and bounds the complete source ground multiplicity between \(r_Xg_1\) and \(\|D_X\|^2g_1\). Applying the bound to \(1\oplus Z\) shows \(H_Z\geq E_{\rm NS}\) for every admitted neutral same-sign source. Equality of the whole current actions and associated SU bundles transfers this **unprojected massless NS** floor to neutral signed alpha words, including mixed cups; their center decomposition and mass insertion are not identified. Rotated products also give positive Gram matrices of integer source ground multiplicities, and every admitted simple horizontal defect acts nontrivially on the ordinary NS ground. Intermediate tensor return, Ramond source comparison, and mass-minimum selection remain separate.

The [physical junction compression](work/physical-junction-module.md) gives dominated stationary ground effects after branchwise reclosure, but retains explicit projection and composition losses. Fusion of full mixed source objects is different from fusion of the normalized cup maps. Consequently the temporal integer multiplicities and physical source intertwiners are not yet a coherent module action on bulk minimizing phases.

There is now a [coherent normal correspondence](work/normal-source-correspondence.md) for junction families with the same calibrated winding character. Their matrix-valued cross pairings descend to the faithful physical corner and define a right action there. The [vacuum-induction theorem](work/vacuum-induction.md) proves no return from discarded cyclic components in selected cup-GNS composition, and zero energy on the explicitly junction-generated supported envelope. It does not identify that envelope with every source vacuum, prove zero spatial momentum, or supply compatible tensor induction. The distinction between covariant source implementations and strict endomorphism covariance remains explicit.

The [universal tangent construction](work/universal-tangent-support.md) now puts the full observable-cyclic cup and junction envelope in the normal folium of the universal tangent representation. Its parity-even joint-ground vectors are actual tangent states. Finite occupied two-sided source words also admit reclosure with vanishing excess density, but identifying their full-circle translation averages with a prescribed infinite-volume source vector remains open. Tensor composition retains a different obstruction: normality after the complete source word does not establish normality of the occupied intermediate representation. That intermediate support return is still required for a rigid physical fusion-module action.

The new [averaged source-moment theorem](work/source-averaged-moment.md) extends extensive stability and positive collar-cost bounds beyond cup images. A finite-species auxiliary embedding proves a global current-form inequality; the actual punctured adjoint CAR still supplies every local operation. The [mesoscopic reclosure](work/source-mesoscopic-reclosure.md) removes an arc of length \(O(R)\) containing both the source puncture and NS seam, and averages the two collar positions over windows of length \(R\). The complete complementary current form costs \(O(g^2R)\), while the averaged physical absorption costs \(O(gL/R)\). Choosing \(R=\sqrt{L/g}\) makes the loss subextensive and the change in each bounded full-circle local average vanish. Every averaged limit of an actual calibrated neutral NS source family with energy \(E_{\rm NS}(L)+o(L)\) is therefore an ordinary periodic tangent state in the same sector. This includes source spectral-window mass minimizers outside the cup image. The construction checks the global spin signs and revised center explicitly; it neither assigns a finite-circle realization to every infinite-volume source vector nor bounds an intermediate cocycle energy.

The new [source-window mass theorem](work/source-window-mass-return.md) makes this response an actual bounded operator. Compress the spatially averaged physical mass bands to source windows of excess width \(\varepsilon_LL\), with \(\varepsilon_L\to0\). Uniform reclosure and the ordinary tangent band estimate give operator-norm convergence in the ordered thermodynamic/band limit, represented explicitly on a Hilbert ultraproduct. The resulting operator obeys the physical sector bounds and intertwines full-field junctions. A neutral minimizing seed therefore satisfies projected stationarity even against the full source window. This does not identify that projected operator with every microscopic Ramond scalar mass matrix.

The [coherent cap calculation](work/cap-return-overlap.md) determines why that stationarity does not eliminate charged leakage through the available return. If \(v\) is the first current cup, \(J\) the inverse-oriented second cup, and \(z\) the full-field identity cap, the actual snake identity is \(z^*J=d_\lambda^{-1}v^*\). A charged leakage vector \(w\) with \(v^*w=0\) consequently has exactly zero probability of returning through \(zz^*\). The sequential cup has identity weight \(d_\lambda^{-2}\); its complementary current isometry has mass multiplier \((|r_\lambda|^2-d_\lambda^{-2})/(1-d_\lambda^{-2})\). Starting from \(\beta_0=-A\), this complementary neutral branch has response excess \(A(1-|r_\lambda|^2)/(1-d_\lambda^{-2})\). The identity branch reduces the full mass insertion exactly, while the complementary branch retains positive variational slack. Full source admissibility and duality therefore supply neither charged-cup stationarity nor a lower bound saturating the sine envelope.

The same note now constructs the actual repeated-return source tower. Standard full-cap records have exact orthogonal isometries, probabilities and mass multipliers. Iterating the complementary channel contracts its mass response toward zero; selecting standard records back toward the neutral minimum forces their retained original leakage weight to vanish. Alternative full caps can test different charged vectors, so the single-cap zero statement is not promoted to all caps. General full-junction instruments conserve the complete compressed-mass spectral law and can only select existing near-minimum weight. A useful further return must control that weight after a current-only step, rather than appeal to repeated cap postselection alone.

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

The new [exterior-electric metric comparison](work/exterior-electric-metric.md) gives a sharper physical block trial for ordinary neutral positive tangent ensembles. The actual coefficient channel intertwines a core electric derivative and annihilates an exterior one. Square-root metric contraction can therefore subtract an exterior mean tangent before estimating the core, with coefficient one and only bounded collar cost. Retaining the classical ensemble label preserves its original electric covariance. The [infrared tightness argument](work/electric-infrared-tightness.md) applies that saving to the full parallel electric covariance, including the rotor. Any weak-limit atom at zero momentum would lower the accepted bulk ground-energy density after reconstruction on a large fixed block. Consequently no such atom exists, and the inverse-square current measures are uniformly integrable near zero for these positive tangent families. Their rotor energy is subextensive. The polar modulus ensembles are included, and the positive radial polar remainder then makes the original charged tangent family's rotor energy subextensive as well. This controls its actual radial covariant gradient; identifying a particular finite holonomy or center transport still requires its calibrated bundle action. This compactness argument alone gives no rate, physical spectral gap, or arbitrary source extension.

The new [quantitative infrared theorem](work/electric-infrared-rate.md) supplies a rate. For every fixed \(0<\gamma<1\), the complete electric covariance satisfies

$$
\tau_L([-\varepsilon,\varepsilon])
\leq C_{N,\gamma}\left[
(\varepsilon/g)^\gamma+(gL)^{-\gamma}+\eta_L
\right],
\qquad
\eta_L=\frac{\bar E_L-E_*(L)}{g^2L}.
$$

The proof first obtains \(|E_*(R)-e_*R|\leq C_Ng\) by actual massless joining and block recovery. A compactly truncated exterior exponential mean then gives a covariance kernel with a small, explicitly retained negative part. Its weighted dyadic recurrence is contractive for every exponent below one. This controls broad electric means at finite circumference, including the rotor; it is not a spectral-gap or primary-transport theorem.

The [local current-energy theorem](work/local-current-energy-tightness.md) also gives uniform integrability of each fixed smooth current square and QEI-shifted local stress on positive neutral tangent ensembles. A lost local energy contribution would repeat in a positive density of disjoint cells. Canonical block recovery preserves its bounded spectral tests, while lower semicontinuity of the complete renormalized form minus a small packed current form would turn that loss into a forbidden bulk energy gain. The escaped energy is bounded quantitatively by the excess density. This supplies uniform graph-norm truncation for fixed local currents and smooth current words, without assuming higher moments or modular inverse bounds.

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

The [polar comparison](work/polar-fixed-algebra.md) targets a useful selection result: retaining an appropriate physical Haar image under neutralization orients its orbit by a neutral minimum. The electric infrared theorem resolves the earlier weighted radial-capacity obstruction, and the new fixed-algebra theorem below resolves the bounded-current domain issue. The previously constructed affine and gauge obstructions have finite physical form energy, but are not tangent counterexamples. The independent [positive-energy propagation lemma](work/ground-tube-propagation.md) still requires a genuine local null vector and tube generation for its own application; it is not needed for the new Jones-construction argument.

The [current-pairing theorem](work/polar-current-canonicality.md) identifies the intrinsic smooth-current pairing of every positive tangent joining by retaining and iterating its companion modulus. The new [fixed-algebra theorem](work/current-fixed-algebra.md) now reaches bounded current words. Its Jones basic construction turns the bounded fixed algebra into the support of a normal auxiliary state. Restriction monotonicity transfers the physical all-angle mixing-slope bound to that state, and strong support reduction forces the actual current unitaries into the fixed algebra. This avoids choosing a self-adjoint extension from a symmetric \(L^2\) vector. Applied to charged joinings, the result is correctly oriented: a current on the left compares with the right modulus, and a current on the right with the left modulus. It does not identify arbitrary full-field marginals with each other.

At the pointed boundary, [faithfulness and polar mass rigidity](work/pointed-polar-rigidity.md) bypass that unbounded-generator problem in the zero charged-slope case. The center-preserving normal primary involution gives \(M'\cap(M\rtimes\mathbb Z_2)=Z(M\rtimes\mathbb Z_2)\); strong current reduction then makes every admitted full CAR lift faithful in its cyclic representation. If \(\beta_k=\beta_0<0\), neutral modulus minimality fixes the intrinsic primary pairings, and zero mass polar cost puts every bounded real primary unitary in the joining map's multiplicative domain. The reflected charged joining is therefore canonical on all bounded CAR pairs. This statement alone does not make a limiting polar factor an internal operator.

The new [finite polar-transport theorem](work/polar-finite-transport.md) supplies the missing gauge comparison in that canonical matter equality case. A vector Haar Poincaré estimate converts vanishing radial energy into finite parallel-transport control. Uniform electric infrared tightness compares the original charged family's broad current loop with a fixed compact loop, with the current polar remainder retained. The calibrated center times inverse local winding is exactly a radial pullback times such a genuine current loop, a fixed local loop and a controlled global color rotation. Proper gauge kernels retain the actual chart-changing connection; fixed-block compactness supplies uniform local normal completion. This yields equality of the physical Haar images of the charged state and its moduli whenever their bounded reflected CAR joining is canonical.

At \(N=2\), the original zero-gap argument already proved \(\alpha_{2,1}>0\). The new all-state current theorem strengthens it: even CAR equals the current net, so the physical parity-even Haar range has current coefficients on both legs. Both modulus comparisons then hold for every charged tangent family. Per-orbit neutral orientation and the exact two-sector sign law give
\(A/g\leq\alpha_{2,1}\leq2A/g\), with \(A=-\beta_0>0\).
The accepted ordered limits and scaling give \(c_2>0\) and a coupling-independent small-mass interval with positive tension. This remains a structural specialization, not a fixed-rank Hamiltonian calculation.

At general rank, the new [bilateral physical construction](work/bilateral-physical-cup.md) supplies the needed distinction. Reflection constructs a right cup with charge \(-p(\lambda)\) and the same real mass character. The left and right maps commute on the graded fields, true gauge kernels and calibrated flux core. Their product Haar operation has a completely positive identity coefficient \(D_N^{-2}\). The two oriented polar comparisons therefore give both neutral moduli the same **joint** Haar image as the charged state. Phase disintegration and the polar mass inequality prove a neutral mass minimum in every joint orbit. This does not identify joint orbits with left-only orbits. Within a joint orbit, the remaining sine statement is the actual source-mass lower bound in equation (20) of that note; the complementary cup return preserves the same joint Haar image and retains its positive response slack.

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

This original result is a vector-domain statement for the actual unbounded current. The new [finite mixing-slope theorem](work/current-jensen-support.md) upgrades it to

$$
\boxed{\qquad [p_\varphi,e^{isS_f^a}]=0\qquad(s\in\mathbb R).\qquad}
$$

The theorem holds for a normal state on an arbitrary von Neumann algebra with an affiliated self-adjoint generator, a finite second moment, and locally bounded one-sided Wigner–Yanase mixing slopes along its unitary orbit. A positive resolvent response, continuous-core dual-weight identity, and weak Lorentz-space differentiation establish support reduction without a type I density assumption or an invariant current core. The retained physical current-loop defect estimate supplies these slopes for the same full current packet at positive packet density. Strong current reduction is therefore established within the inherited tangent construction; primary compression and primary-sector absorption remain distinct.

The older [cutoff-domination criterion](work/current-support-cutoff.md) remains a sufficient alternative: positive-energy cutoffs \(E_n\) with \(\varphi(E_n aE_n)\leq c_n\varphi(a)\) give graph approximation for currents bounded by that comparison energy. Such a comparison family has not been identified in the limiting lift, but the finite-slope theorem bypasses that requirement. The [current-defect counterexample](work/current-defect-calculus.md) still excludes transferring the defect of a generator to arbitrary functions of it. The new proof uses support approximants made from the state density and a controlled response form, rather than that false functional-calculus inequality.

The [local cubic Ward calculation](work/local-cubic-support.md) does use the proved vector condition directly. It extends primary detection to one-current descendants on their actual domains and gives an exact bilocal cubic return identity. The affine central term forces a strictly positive complementary two-error return at every rank. This remains compatible with one-primary detection; it shows why that complementary return cannot be discarded. A coincident supercurrent limit or a thermodynamic global \(Q_i\) reduction still requires additional control.

The [local primary-return calculation](work/local-primary-return.md) identifies another precise limit of repair. Under the zero-response support constraint, mixing with one primary-conjugated state converts a two-primary canonical return into a one-primary affinity with the exact factor \(2\sqrt{t(1-t)}\). But graded locality and canonical-affinity continuity force that return's spatial Cesàro mean to vanish. A single bounded-cost local repair therefore supplies no extensive witness under the same hypothesis; this does not assert pointwise decay or vanishing of every two-primary return.

The [universal primary-support construction](work/tangent-support-induction.md) combines all neutral tangent lifts. Convex mixtures make their joint ordinary support \(P\) satisfy \(PUP=0\) for every compact real primary unitary. Physical cup neutralization and the complete index bound put \(P\) in the current bidual. The new strong current reduction then makes \(P\) **central in the represented current algebra**. Cups and full-junction matrix operations preserve its exact compression. In contrast, the actual primary-induced current functional \(\mu_U(b)=\varphi(UbU)\) has \(\mu_U(1-P)=1\): it lies entirely in a complementary central component. Showing that this functional returns to the normal tangent current folium, or constructing a primary-containing tangent operation, would exclude zero response. The existing cup/junction domination and local normality do not supply that primary-sector return.

The new [pointed-primary criterion](work/pointed-primary-return.md) supplies that return when the actual primary conjugation on the current net is locally inner-equivalent to an admitted asymptotic color seam. The infrared theorem makes the seam normal in the cyclic representation of the current restriction. Under zero response, centrality and cyclicity would make \(P\) the identity in that representation, contradicting \(\mu_U(P)=0\). At the structural boundary \(\mathrm{SU}(2)_2=\mathrm{SO}(3)_1=\mathfrak F^{\rm even}\), compact Majorana conjugation is precisely the vector simple-current sector, so the criterion gives \(\beta_0<0\). No fixed-rank Hamiltonian computation is used. That conclusion alone is weaker than strict tension: writing \(A=-\beta_0>0\) and \(B=\sup_{\mathcal T_0}f\), ordering gives only \(\alpha_{2,1}=(A-B)/g\geq0\). The separate polar matter and finite-transport argument above now excludes equality. For \(N>2\), the noninvertible adjoint and the nontrivial even extension still require a new normality mechanism.

The [adjoint current-transport calculation](work/adjoint-current-transport.md) gives a concrete next interface. The actual KZ identity has coefficient \(1/N\); Jacobi cancels the fully fermion-normal-ordered cubic, so its derivative comes from the finite current-normal-ordering contact. The conditional current-vacuum bilocal \(E_I(\psi(f)\psi(g))\) is a bounded explicit endpoint target with operator-norm mollifier convergence. Separately, exact time-ordered unitary Duhamel and the new infrared rate control a regulated finite-auxiliary current line by
\(C(gR)^{-\gamma/2}\epsilon^{-1-\gamma/2}\).
Polynomial endpoint normalization can fit within that bound by a suitable slow relative-cutoff removal. The missing result is an actual norm identification of this unitary regulator with the normally ordered endpoint or charged junction, including its fusion projection and nonzero normalization. A bilocal current-vacuum return alone does not give the required single-primary return.

The [Clifford-correlated variation](work/neutral-mass-instability.md) proves an all-rank obstruction to a stronger scalar shortcut. For every \(N\geq3\), an actual neutral finite-energy zero-mode amplitude can improve its mass Gram linearly through Clifford correlations while its root-mean-square scalar replacement changes only quadratically. These amplitudes are not shown to be tangent. The inherited scalar witness criterion for **nonvanishing** remains valid, but an exact scalar replacement of the optimized bulk minimum needs additional dynamics and cannot follow from the CAR alone.

## Constructed primary coherence

The [odd-flux cofactor construction](work/odd-flux-cofactor.md) supplies a nonvanishing criterion at every even rank, restricted to primitive flux. The positive-mass derivative is a sum of squared chiral Pfaffian minors; nonnegative local mass profiles give nonnegative additive cofactors. Its positive physical density \((1+\operatorname{Re}\mathsf C^b)\rho_{\rm th}\) preserves the entire massless energy distribution and has centered mass density \(-\mathcal C_b^{\rm can}/(TLZ_{\rm u})\). The required closed-torus cofactor matching is now supplied by the next result. A uniform lower ratio on a set of positive ordinary fermion-weighted exterior probability would make the cofactor extensive by adding disjoint profiles, and prove \(\beta_0<0\) through a zero-temperature tangent sequence. Finite-volume strict positivity alone is insufficient.

The [canonical primitive-cofactor theorem](work/canonical-primitive-cofactor.md) proves, for every fixed \(L,T,g>0\), even \(N\), and \(\gcd(N,b)=1\),

$$
\frac{\left.\partial_m\operatorname{Tr}(\mathsf C^b e^{-T H_L(m)})\right|_0}
{\operatorname{Tr}e^{-T H_L(0)}}
=
\frac{Z_{b,T}^{\rm rad}\int C_{A,b}(1)\,d\mu_b}
{Z_{0,T}^{\rm rad}\int F_{A,0}\,d\mu_0}
\in(0,\infty).
$$

The proof retains the actual [twisted rotor endpoint and seam](work/center-twisted-history.md), the [finite Clifford trace](work/finite-clifford-seam.md), and the [parity-changing Pfaffian sewing](work/primitive-mass-pfaffian-sewing.md). The original spatial Ramond and temporal NS convention is used; the revised center has positive cofactor orientation, while the bare center requires \(\varepsilon_b=-1\). The [odd-cofactor variation](work/odd-cofactor-variation.md) gives an inverse-free rough probability limit. A two-replica canonical heat bound supplies fixed-band \(L^2\) control at arbitrary area, and the ordinary positive amplitude fixes one common finite deterministic scalar conversion. Monotone removal of the positive mass band, with the inherited thermal form-error bound, reaches the actual physical derivative. Local nonnegative profiles also have finite positive inserted integrals. The pure-gauge factor \(Z_{b,T}^{\rm rad}/Z_{0,T}^{\rm rad}\) tends to one exponentially at large \(g^2LT\); the unresolved bulk suppression is in the relative fermion weight.

The new [elliptic-bundle theorem](work/torus-kernel-multiplicity.md) determines the exact minimum number of torus zero-mode doublets over all smooth connections. Put \(d=\gcd(N,b)\) for center flux \(b\). The minimum is \(d-1\) for periodic spin on both cycles; for every nontrivial spin line it is \(d\) when \(N/d\) is even and zero when \(N/d\) is odd. Atiyah's semistable decomposition gives the lower bound there, while the first Harder–Narasimhan subbundle gives at least \(d\) zero modes in the unstable case. Generic distinct stable summands attain the bounds. Thus a nonprimitive odd flux at even rank has at least three doublets for every connection, and its linear local cofactor vanishes identically. The theorem also passes to any matched compact-resolvent rough limit in the same component; it does not construct that component's measure or amplitude.

The independent [canonical selection calculation](work/center-mass-selection.md) gives the same restriction directly from the accepted Ramond factorization. When \(N/d\) is even, \(W^b\) has \(d\) occupation modes of phase \(-1\), and its trace annihilates Clifford degree below \(2d\). Every time-ordered amplitude with fewer than \(d\) bounded mass insertions therefore vanishes. Its one-insertion conclusion passes through the inherited physical mass-source limit. For a coprime twist at even rank, the fixed-circle zero-temperature normalized derivative is exactly \(N t_{N/2}(L,g)/2^N\). Primitive linear cofactors thus isolate the middle mass weight; their positivity alone cannot determine the sine ratios or make that weight extensive.

The new [sphere and boundary-channel theorem](work/sphere-cap-selection.md) makes the exterior dependence unavoidable. On a sphere, splitting the lifted holomorphic bundle gives exactly \(\sum_{i<j}|a_i-a_j|\) zero-mode doublets, whose flux-\(b\) minimum is \(b(N-b)\). An ordinary smooth chiral cap occupies the affine vacuum module, whereas a once-inserted flux cap occupies \(J^b\star\mathrm{adj}\). Those modules are distinct for \(N>2\). Consequently a positive mass-cap operator lower bound on the whole boundary Hilbert space is impossible; a useful comparison must retain the actual torus exterior's weights in these different channels. The Ramond handle permits such a return algebraically, with multiplicity \(N-1\), but its size is not fixed by that multiplicity.

The [Hecke investigation](work/hecke-cofactor-obstruction.md) gives both an obstruction and a positive extension theorem. A single positive elementary modification of the trivial rank-\(N\) torus bundle produces \(\mathcal O(p)\oplus\mathcal O^{N-1}\), with exactly \(N-1\) doublets; its linear cofactor is zero at every even \(N\geq4\). Nearby stable modifications can have a cofactor vanishing as \(O(|\varepsilon|^{N-2})\), despite bounded local geometry and a positive ordinary amplitude. An explicit finite cohomology map isolates this rank loss. An unrestricted holomorphic gluing construction, however, completes **every fixed smooth torus exterior** to a stable flux-one connection, retaining the exterior SU identification and giving a strictly positive cofactor for every nonzero nonnegative disk profile. Conditional cap integration is then strictly positive under the stated inserted-continuity, support, and finiteness hypotheses. None of these statements provides a lower comparison constant uniform in exterior volume or in the ordinary fermion-weighted exterior law.

The new first-variation calculation at that split Hecke bundle strengthens its local obstruction. Its chiral zero-mode endomorphisms commute pairwise, so the Serre-dual kernel-to-cokernel pairing vanishes for every first gauge variation. The reduced skew matrix starts at second order, yielding \(C_{A_t}(w)=O(|t|^{2(N-2)})\) for compatible \(C^2\) connection families. The leading coefficient already contains the complementary Green operator and retains exterior information. This is Taylor/Fredholm order, not Gaussian Hermite order; Wick contractions must be computed before attempting a coefficient-norm lower comparison.

The [rough holomorphic construction](work/rough-holomorphic-cap.md) extends the kernel part to compatible regular gauges of class \(C^{-\epsilon}\), \(\epsilon<1/2\). A local Cauchy fixed point gives invertible \(C^{1-\epsilon}\) complex frames, genuine holomorphic transitions, and an identification with the kernel of the actual closed symmetrized Dirac operator through its \(H^{1/2}\) domain. The same completion gives exactly one doublet for every such exterior. With a regularity margin, a finite smooth cap perturbation of an existing same-exterior rough extension already attains that minimum. The following conditional-law theorem and canonical cofactor match now supply the probability and normalization steps that the kernel construction alone did not establish.

The [conditional cap theorem](work/conditional-cap-positivity.md) uses the actual disk Yang–Mills Markov disintegration. After fixing the exterior and the vertical curvature marginal, an independent Gaussian complement remains. Deterministic Cameron–Martin shifts \(\partial_yh\), with \(h\) compact in the cap, preserve the complete boundary connection. In a fixed regular gauge, their complexified finite-dimensional chiral Dirac family is entire Fredholm. The rough holomorphic completion makes some such family proper through every admitted base; at most two real Cameron–Martin directions are needed for each witness. The [countable Gaussian-fiber lemma](work/gaussian-kernel-zero-set.md) then gives exactly one zero-mode doublet almost surely for primitive flux. The ordinary component has zero kernel almost surely. Finite quadratic enhancement, the calibrated orientation, and the replica integrability above therefore give \(0<F_b^D(\eta)<\infty\) for almost every exterior. Compact heat-kernel bounds make the ordinary and twisted pure-gauge exterior laws equivalent; ordinary fermion reweighting preserves the null set. Thus the matched cap ratio is finite and strictly positive almost surely under the actual ordinary fermion-weighted exterior law. The finite-dimensional witness supplies no uniform analytic-complexity or relative-amplitude bound; a polynomial small-ball estimate cannot be inferred from analytic Fredholm reduction.

The [free-exterior annulus estimate](work/free-exterior-cap-decay.md) explains why this cannot be upgraded to a pointwise all-exterior constant. With a fixed weak-noise cap and a smooth free exterior on a same-aspect torus of size \(R\), the inserted channel \(J\star\mathrm{adj}\) has conformal weight \((N-2)/2\), and the common-exterior-normalized cap ratio is \(O(R^{-(N-2)})\) for even \(N>2\). A Hilbert-valued annular estimate uses only one finite reference-circle mean, not a bounded full boundary Gram. Smooth exterior data are null for the rough law, so no essential-infimum claim is made without an additional relative-boundary support argument. The bound excludes a universal pointwise comparison while leaving the uniformly positive-probability subset criterion viable.

The [annular-transfer refinement](work/conditional-cap-positivity.md#annular-transfer-and-conditional-likelihood) also excludes an automatic positivity-improvement argument between these channels. Every actual current-coupled annular transfer preserves each affine module. For a fixed mass profile inside the smallest cap, the exterior likelihood, including the exact disk heat-kernel ratio, is a reverse martingale as the cap grows. Its mean remains the canonical inserted cofactor divided by the ordinary partition function. Annular integration can reduce fluctuations, but cannot create missing incoming mass-channel weight or supply a lower scale for that unknown mean.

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

A new calculation in the same [Doob note](work/doob-primary-pairing.md#frequency-dependent-modular-quadratic) treats a frequency-dependent quadratic reference instead of the already excluded scalar Gibbs comparison. Its exact affine commutator includes an additional linear Casimir term and a quadratic non-Abelian current convolution. For oscillator-inspired \(\operatorname{arsinh}(n/(gL))\) weights, the known occupied-grade bound controls that remainder only at the same scale as the linear term. This is not a lower bound on its actual ground expectation, but it prevents discarding the term from the available estimates. A useful conditional modular comparison still needs additional cancellation and its full gauge completion.

## Complementary result

* The [infrared current-rotation theorem](work/infrared-current-rotation.md) extracts a finite inverse-square commutator measure from the complete positive electric band, including exclusion of a zero-momentum atom. Broad remote returns then make asymptotically constant color rotations normally implementable in the anchored chiral folium. A seam whose position and width both grow has standard implementer converging strongly to the identity for each fixed state, with an explicit inverse-square measure bound. This is not uniform over changing ground families and does not remove the compensating electric-sector return. Under zero response these rotations preserve the current-central primary support. Central endpoints identify the pointed simple currents. A positive average that fixes the exterior algebra must fix it almost surely, so it cannot manufacture a localized nonpointed primary channel from noncentral endpoints. At even rank the apparent finite-index extension bridge imports precisely an even object whose normality is equivalent to the missing adjoint normality. These are scoped channel/category obstructions, not a no-go for state-dependent dynamical screening.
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
| Actual local-current support constraint | Strong reduction under every full current loop from the finite mixing-slope theorem; under zero response the universal primary support is current central, while primary return remains open |
| Neutral mass response | Pointed-primary return excludes \(\beta_0=0\) at the dimension-one boundary \(N=2\); the noninvertible all-rank return remains open |
| Electric infrared metric | Quantitative finite-circle bound for every exponent below one, with explicit excess-density and circumference terms; rotor and charged broad-return control retained |
| Local current energy | Fixed current squares and shifted local stress are uniformly integrable on positive tangent ensembles, with an excess-density bound on escaped energy |
| Polar matter and transport | Jones support argument fixes actual bounded current words; finite transport gives correctly oriented physical Haar comparisons |
| Joint phase selection | Commuting physical left/right cups give both moduli the same bilateral Haar image, so every joint orbit has a neutral minimum; charged sine saturation remains open |
| Same-sign source rotation | Ordinary NSNS normalized canonical comparison and rotation at all positive exchanged sizes for the specified fixed networks; full center-twisted and Ramond network rotation is outside this result |
| Full-source spectral comparison | Neutral NS same-sign and signed-word massless sources have the ordinary NS ground floor; cup-square energies and ground multiplicity bounds are exact before center projection; intermediate return remains open |
| Full-source bulk reclosure | Every full-circle averaged limit of an actual calibrated neutral NS source near-ground family is an ordinary periodic tangent state; averaged moments give subextensive mesoscopic absorption beyond cup images |
| Source-window mass and cap return | Bounded ordered-limit response operators and projected neutral stationarity; exact snake identity puts charged leakage outside the minimizing full identity cap, with explicit complementary response slack |
| Canonical gauge history | Fixed graph law, dependent-frame curvature, rough axial area, nonlinear local enhancement, and ordinary loop/source sewing assembled for the NSNS ratio |
| Torus mass-insertion selection | Exact smooth kernel minimum at every rank and matching canonical Clifford selection; primitive flux is necessary for an odd-flux linear cofactor |
| Primitive mass cap | Actual Ramond cofactor identity and finite positive local integrals at every fixed area; conditional cap ratio positive almost surely under ordinary fermion-weighted exteriors; volume-uniform typical-exterior bound remains open |
| Charged angular response | Exact transport holonomy; positive trial-sector gaps conditional on an occupied pair-measure lower bound, with full tangent comparison still open |
| Nonzero common amplitude | Positive at the structural boundary \(N=2\); open for all higher ranks |
| Sine equality across every flux sector | The one-sector boundary case is complete; at higher rank target-minimizer saturation or another lower bound is needed |
| Strict positive tension on a small-mass interval | Derived at \(N=2\); remains open at higher ranks |

## Next direction

The immediate targets are dynamical. Canonical chiral joining, **strong current-support reduction**, bounded current-word equality and calibrated finite transport are established; none should be repeated as a missing construction. The bilateral Haar theorem now also orients every joint orbit by a neutral minimum, while its charged mass lower bound remains open. Under zero response, the universal primary code is a central current projection, while a compact primary induces a functional entirely in its complementary central component. The pointed return criterion now excludes that code at the dimension-one boundary. At \(N>2\), the nonvanishing problem is a genuine return of the noninvertible adjoint component to the normal tangent current folium, or a homogeneous primary-containing operation with a surviving tangent witness. Centrality makes every extracted current Jensen defect of a primary refresh exactly zero; the new response weights are supported on the original component and do not detect the missing one. The infrared electric budget makes asymptotic color rotations normal and support preserving, so that particular escape mechanism is excluded. A primary-sensitive module or gauge comparison is still required. The local cubic identity permits complementary two-error returns, and local finite-energy excitations are not automatically stationary tangent states. The spatial-dilution estimate shows why a fixed local unitary insertion returns the same averaged phase, while a selected local branch of fixed positive probability is dominated by the input averaged state. Neither operation alone preserves an extensive primary witness. General primary normality and a translation-KMS property do not follow from local normality or the second moment. Positive angular pair weight, fixed-band Gram retention during cooling, and a strict primary information deficit remain alternative dynamical targets. At the dimension-one boundary, the new polar matter and calibrated finite-transport argument now establishes that strict phase-selection inequality. Higher ranks still need the noninvertible primary return and the appropriate minimizing-phase selection.

At even rank, only primitive flux can supply the linear cofactor. Its actual Ramond mass normalization, twisted seam, all-area integrability, and almost-sure conditional positivity are now matched; those interfaces should not be reopened as missing prerequisites. The target is a quantitative lower ratio on a set carrying uniformly positive ordinary fermion-weighted exterior probability along a zero-temperature thermodynamic family. Full-boundary domination, single elementary Hecke transport, and a pointwise all-exterior constant are excluded by the corresponding channel, rank-collapse, and free-annulus results. A useful bound must retain the torus exterior's mass-channel return. The pure-gauge normalization ratio already tends to one, so it is not a further bulk obstruction. The odd-rank nonvanishing problem is not addressed by this forced linear-cofactor mechanism.

The macroscopic Clifford-traceless angular mixed response is settled: it vanishes and scalar optimization is exact in that trial model. General primary/exterior information and microscopic cubic-coordinate coherence remain; finite angular support is excluded as a representation shortcut. For the profile, the oriented source cap supplies scalar rigidity. The angular holonomy theorem isolates an occupied pair-measure minorization sufficient for positive charged **trial** gaps, but full tangent comparison and the actual sine eigenvalues remain undetermined. The full-field junction route has a universal normal tangent envelope, but still needs intermediate representation normality for tensor return and joint vacuum selection. Canonical rotation now excludes lower absolute-energy directions for the admitted neutral NS sources and gives integer ground Gram constraints. Mesoscopic reclosure and the new window operator handle the averaged response of every actual neutral NS source near-ground family, including full-source mass minimizers. The exact coherent-return calculation shows that merely admitting more source variations does not force charged stationarity: the first leakage returns entirely to a neutral branch with positive mass-response slack. A different return must preserve that variation while reaching a minimizing neutral channel, or a direct dynamical estimate must select the charged minimum. For the general tensor route, vanishing intermediate excess density and a compatible averaged realization also remain unproved. The NS source floor is not a Ramond source-floor theorem. These distinctions must be retained; a source-specific result is sufficient, without requiring a uniform gap for the entire theory.

The physical source and output endpoint construction should be retained rather than reopened without new evidence. Another computation of category minima, a fixed-small-rank example, or positivity of an abstract finite Markov kernel would not address the remaining gaps. No numerical Hamiltonian diagonalization or tension fitting was used. No research edit was made to the entry, Owner's supplied input, the read-only cache, the preceding units, or the repository guide.
