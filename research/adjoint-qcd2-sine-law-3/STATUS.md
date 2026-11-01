# Research status

Updated: 2026-11-01. The [specified proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The new general-rank physical mass cups give a sine upper bound for the established bulk coefficients, within the inherited continuum construction. A positive overall amplitude and equality with that bound remain unproved. The new derivations await independent review.

## Starting point

The [entry](ENTRY.md) and [input authority](input/README.md) were read in full. The [preceding unit's results](../adjoint-qcd2-sine-law-2/STATUS.md) are accepted as the baseline required by this entry: both ordered spectral limits exist, the tension is nonnegative, and

$$
\alpha_{N,k}=\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}\in[0,\infty)
$$

exists at every fixed rank. Exact positive finite-circle mass splittings are also available. Their density has not been identified with the bulk-first derivative. The current task is nonvanishing and the all-rank sine profile, rather than another construction of those limits or fixed-rank numerical evidence.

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

## Physical sine bound

Let \(\beta_q\) be the minimum centered physical mass-response density over the complete bulk tangent class in sector \(q\), with \(\alpha_{N,q}=(\beta_q-\beta_0)/g\). The physical cups send a neutral minimizing state to an admissible trial state in sector \(k\). Therefore

$$
\boxed{\quad
0\leq\alpha_{N,k}\leq C_N\sin\frac{\pi k}{N},
\qquad C_N=-\frac{2\beta_0}{g}\tan\frac{\pi}{2N}.
\quad}
$$

The [physical construction](work/endpoint-descent.md) now supplies the reclosure hypotheses of the [upper-bound derivation](work/antisymmetric-cup.md). This is an upper bound, not the conjectured equality. Two dynamical tasks remain: prove \(\beta_0<0\), and show that the cup images minimize the response in their target sectors, or otherwise determine the sector deficits. Competing tangent branches can lower those target responses. The derivation retains the identity term required for an uncentered mass source. Exact scaling makes the displayed finite \(C_N\geq0\) independent of \(g\).

## Dynamical selection

The new [branch-selection calculation](work/mass-branch-selection.md) gives an observable test for saturation. Write \(A=-\beta_0\), choose an ergodic neutral minimizing phase, and let \(v_k\) be the variance of the ergodic mass responses in its cup output. For \(N\geq3\) and \(A>0\),

$$
\alpha_{N,k}\leq C_N\sin\frac{\pi k}{N}
-\frac{v_k}{gA(1+r_{N,k})}.
$$

The variance is an ordered, spatially averaged two-point function at fixed bounded mass band, followed by band removal. Equivalently it is the squared mass-channel coupling from the cup image to additional translation-invariant source vectors. Its value is not known. Zero variance at neutral minima and intersection of cup outputs with each target minimizing face would establish saturation; neither follows from the one-point Ward identity. A strict envelope deficit alone would not refute the problem, whose coefficient \(c_N\) is unspecified.

The same note proves that antisymmetric cups already maximize the adjoint mass multiplier among all positive fusion operations with the same N-ality. More one-point fusion identities cannot improve this neutral-state trial bound. A fusion identity for the variance also shows that a deterministic first cup can require a noisy return cup; a deterministic inverse on every phase would be too strong.

For nonvanishing, the new [primary-affinity theorem](work/primary-affinity.md) replaces a global relative-entropy bound by a strict binary information deficit. For a normalized Majorana involution \(U\), chiral density \(\rho\), and \(\chi=D(\rho\Vert(\rho+U\rho U)/2)\),

$$
\Gamma=\operatorname{Tr}\sqrt\rho\,U\sqrt\rho\,U
\geq2e^{-\chi}-1,\qquad 0\leq\chi\leq\log2.
$$

A local inner/collar factorization gives \(\chi_{\rm full}\leq\chi_{AB}+I_\rho(A:C\mid B)\), with an exact sharper expression using the exterior information about the single primary flip. The all-rank Clifford identity identifies \(\Gamma\) with the actual scalar-current mass Gram witness; holonomy is conditioned before averaging. A uniform strict deficit for one tangent family would prove a nonzero neutral response. The needed dynamical information bound is still missing.

## Complementary result

* The [finite-circle bridge](work/bulk-tangent.md) gives a sufficient source-specific criterion for recovering the bulk derivative from the exact finite-circle mass matrix without assuming a uniform spectral gap. It requires both an extensive reduced susceptibility and a diagonal bound excluding competing branches with subextensive energy and a lower extensive mass response. Neither bound has been proved for this Hamiltonian.
* The [sine-residual estimate](work/sine-structure.md#quantitative-sine-residual-test) shows that a subextensive physical fusion-Ward residual would force the quadratic Clifford weights toward the sine ray. The actual residual and a positive extensive amplitude remain uncontrolled.
* The [Dirac spectral route](work/mass-spectral.md) gives a conditional shrinking-window mode-count criterion for neutral nonvanishing. It also quantifies why positive untwisted spectral information does not determine electric-sector tensions: their Fourier projection can require exponentially accurate cancellations.
* The [cyclic generator calculation](work/mass-overlap.md) identifies the sine vector exactly with the spectrum of one half of a cyclic square-root Laplacian and computes its positive jump kernel at arbitrary rank. Extracting that generator from the physical theory is an additional dynamical problem; positivity alone allows other profiles.
* An [auxiliary affine realization](work/affine-source-realization.md) embeds the required current modules into a general-rank free-fermion theory and identifies the global coset energy shift. Local coset leakage prevents replacing the physical source by that auxiliary free theory.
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
| Nonzero common amplitude | Open |
| Sine equality across every flux sector | Open; target-minimizer saturation or another lower bound is needed |
| Strict positive tension on a small-mass interval | Would follow from positive sine slopes; still open |

## Next direction

The immediate targets are dynamical. For nonvanishing, seek a strict binary entropy deficit at a fixed physical packet scale on one scalar-current tangent family, with the source-specific exterior leakage retained. For the profile, estimate the mass channel into additional invariant source vectors and prove that the relevant cup outputs reach a minimizing phase in each target sector. A source-specific estimate is sufficient; a uniform gap for the entire theory is not required by these formulations.

The physical source and output endpoint construction should be retained rather than reopened without new evidence. Another computation of category minima, a fixed-small-rank example, or positivity of an abstract finite Markov kernel would not address the remaining gaps. No numerical Hamiltonian diagonalization or tension fitting was used. The entry, supplied input, preceding units, and repository guide are unchanged.
