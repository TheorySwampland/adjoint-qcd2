# Research status

Updated: 2026-11-01. The [specified proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The exploration has begun with a general-rank positive mass-loop construction and an auxiliary gauge-current form. Neither a strictly positive bulk coefficient nor equality with the sine profile has been established. The new derivations await independent review.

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

These are local-algebra and representation results for every rank. Passing from separately smeared fermions to the physical mass-response density, and from the matter winding character to a physical charged operation, remain distinct steps.

## Source and physical boundary

The [source bundle](work/source-bundle.md) equips the induced current representation with the associated connection determined by the input electric metric. The bounded cup is parallel for this connection. A representation-independent Sugawara estimate controls the renormalized hard Coulomb tail, so the auxiliary current/rotor form is closed and semibounded with the same ultraviolet scalar as the input. This supplies an exact form intertwiner into an auxiliary source and a lower bound for a fixed-length current complement.

An auxiliary winding character alone does not identify the electric boundary N-ality at a cut. The missing datum is an interval gauge-electric realization with genuine endpoint SU(N) actions, their multiplication law, and the center character required by the stipulated link sectors. A based-loop representation and its connection do not automatically provide that extension. Consequently the source form result does not yet establish a physical charged tangent map.

The [reclosure analysis](work/source-reclosure.md) develops the local CAR and stress estimate needed after that endpoint realization. Fixed-collar localization into an ordinary workspace avoids assuming an ordinary global fermion mode expansion for the exotic source. Its physical gauge-sewing conclusion retains the endpoint lift and its Casimir/mean-electric bounds as explicit requirements.

## Conditional sine bound

Let \(\beta_q\) be the minimum centered physical mass-response density over the complete bulk tangent class in sector \(q\), with \(\alpha_{N,q}=(\beta_q-\beta_0)/g\). If the constructed cups admit normalized physical reclosure on that class and retain their mass identity, a neutral minimizing state gives a trial state in sector \(k\). Therefore

$$
\boxed{\quad
0\leq\alpha_{N,k}\leq C_N\sin\frac{\pi k}{N},
\qquad C_N=-\frac{2\beta_0}{g}\tan\frac{\pi}{2N}.
\quad}
$$

This is presently a **conditional upper bound**. It identifies two further dynamical tasks even after physical reclosure: prove \(\beta_0<0\), and show that the cup images minimize the response in their target sectors. Competing tangent branches can lower those target responses. The positive local operation supplies neither the missing lower bound nor saturation. The [derivation](work/antisymmetric-cup.md) also retains the identity term required when using an uncentered mass source.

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
| Actual cut-interval electric sector and physical reclosure | Endpoint gauge-electric extension remains open |
| Sine upper envelope for the specified tension | Conditional on physical tangent maps and mass matching |
| Nonzero common amplitude | Open |
| Sine equality across every flux sector | Open; target-minimizer saturation or another lower bound is needed |
| Strict positive tension on a small-mass interval | Would follow from positive sine slopes; still open |

## Next direction

The immediate constructive target is a two-cut Wilson–CAR realization of the induced source. It must cancel the based-loop cocycle in the endpoint group multiplication, identify the endpoint central action with the original electric flux, and control the resulting compact source Casimirs. The current-form and local-workspace estimates already available should be retained in that construction.

The separate dynamical targets remain a nonzero neutral mass witness and a bound excluding target-sector branches below the cup images. Another computation of category minima, a fixed-small-rank example, or positivity of an abstract finite Markov kernel would not address those gaps. No numerical Hamiltonian diagonalization or tension fitting was used in this batch. The entry, supplied input, preceding units, and repository guide are unchanged.
