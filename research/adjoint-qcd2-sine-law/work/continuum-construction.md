# Continuum construction route

Date: 2026-10-29. Status: targeted source map and sufficient spectral criterion. No theorem found so far proves the continuum and ordered thermodynamic limits of the specified staggered-Majorana Hamiltonian.

The [conditional all-rank infrared calculation](interpolation-category.md) makes the ultraviolet-to-infrared identification and spectral convergence the main remaining obligations. This note concerns those obligations only.

## Closest canonical source

[Langmann and Semenoff, *QCD1+1 with massless quarks and gauge covariant Sugawara construction*, hep-th/9404159v2](https://arxiv.org/pdf/hep-th/9404159), gives a gauge-covariant current-algebra Hamiltonian on a cylinder. Its §8 explicitly leaves common-domain, self-adjointness and thermodynamic-limit work to a future paper, reference [24], listed as Carey–Hurst–Langmann, “in preparation.” Section 9 also marks solving Gauss's law and gauge fixing as mathematically delicate. The discussion is valuable for the finite-circle current-algebra/holonomy formulation; it is not a proved spectral convergence theorem. It neither treats this staggered cutoff nor identifies its massive adjoint-Majorana flux-sector energies. A targeted search of the cited author combinations did not locate the promised construction; this is a search result, not proof that it was never published.

The source suggests a specific route: solve the nonzero-mode Gauss constraint, retain the gauge holonomy and large-gauge identifications, and control an interacting current Hamiltonian coupled to finitely many gauge coordinates. Dropping the holonomy would change the circle theory and could erase the flux information needed here.

## Older constructive lead

[Klimek and Kondracki, *A construction of two-dimensional quantum chromodynamics*, Communications in Mathematical Physics 113 (1987), 389–402](https://doi.org/10.1007/BF01221253), is a potentially useful lead. Its primary abstract explicitly describes a sketch of an SU(2) functional measure with one generation of fermions, using Wilson loops. It must not be dismissed as exclusively pure Yang–Mills on the strength of secondary bibliographies. The abstract alone does not specify enough to infer adjoint Majorana matter, positive small mass, flux projection, finite-circle ground-energy convergence, or equivalence to the input Hamiltonian.

The [Project Euclid archival record](https://projecteuclid.org/euclid.cmp/1104160286) was located, but its page and PDF returned an access challenge; Springer offered only the abstract/paywall and the ADS PDF endpoint returned HTTP 403. Thus this pass inspected the primary abstract, not the full theorem. Representation, mass regime, boundary conditions and exact construction strength remain unverified. This is a focused source-access limitation, not evidence against the construction or against the conjecture.

## Proven comparison model

[Stuart, *The Schwinger model on S1: Hamiltonian formulation, vacuum and anomaly*, arXiv:1206.3875](https://arxiv.org/abs/1206.3875), constructs a semibounded self-adjoint circle Hamiltonian with the correct action of large gauge transformations and identifies its vacuum through Abelian bosonization. It is a precise model for handling the holonomy and Fock-space spectral flow. Its gauge group is U(1), with massless Dirac matter; the solvable bosonization step and model identification do not transfer directly to adjoint SU(N). It does not prove convergence from the prescribed staggered-Majorana sequence.

Pure two-dimensional Yang–Mills constructions establish genuine continuum measures, but adding a fermionic determinant or Majorana Pfaffian is an additional construction problem. For this target, a theorem about a measure or local correlation functions also needs a link to flux-sector ground energies. The following criterion makes one such link explicit without requiring a full operator convergence theorem.

## A finite-circle heat-trace criterion

Fix $N,L,m,g$ and let $M$ run through the input's even sequence. At each finite regulator define

$$
Z_{p,M}(\beta)=\operatorname{Tr}_{\mathcal H_p}e^{-\beta H_M},\qquad
D_{p,M}(\beta)=e^{\beta E_{p,M}}Z_{p,M}(\beta).
$$

These traces are finite for $\beta>0$: the electric Laplacian has trace-class heat kernel on the finite product of compact groups, the fermion factor is finite dimensional, and the hopping term is bounded at fixed $M$. Restriction to a nonempty invariant sector preserves trace-classness. Ground multiplicity is included in $D_{p,M}$.

Suppose the following two bounds can be established.

1. For every $\beta\geq\beta_0>0$, the ratios $Z_{p,M}(\beta)/Z_{0,M}(\beta)$ converge to finite positive numbers $R_p(\beta)$.
2. There is a finite $C_L\geq1$, independent of sufficiently large even $M$, such that $D_{p,M}(\beta_0)\leq C_L$ for every sector.

Then the input's inner continuum ground-energy differences exist. Indeed, $1\leq D_{p,M}(\beta)\leq C_L$ for $\beta\geq\beta_0$, since all excitation energies are nonnegative. Therefore

$$
\left|E_{p,M}-E_{0,M}+\frac1\beta\log\frac{Z_{p,M}(\beta)}{Z_{0,M}(\beta)}\right|
=\frac1\beta\left|\log\frac{D_{p,M}(\beta)}{D_{0,M}(\beta)}\right|
\leq\frac{\log C_L}{\beta}.
$$

Choose large fixed $\beta$ to make the right-hand side small, then use ratio convergence to see that $E_{p,M}-E_{0,M}$ is Cauchy in $M$. The limit is finite and equals

$$
\Delta_p(L;m,g)=-\lim_{\beta\to\infty}\frac1\beta\log R_p(\beta).
$$

This derivation is elementary and does not require a uniform mass gap. The substantive missing estimate is a cutoff-uniform excitation partition bound relative to the actual sector ground energy. Merely having a finite heat trace at each $M$ does not give it. The constants may depend on $N,L,m,g$, which is enough for the fixed-circle inner limit.

The ratio formulation automatically cancels every common additive vacuum-energy counterterm. A Euclidean approach would need ordinary thermal traces, hence antiperiodic fermions in Euclidean time, and the exact spatial boundary condition and flux projection of the input. A periodic temporal spin structure computes a supertrace and does not furnish this argument.

## Thermodynamic and mass-response requirement

Even after the preceding criterion establishes every fixed-$L$ limit, a separate gluing or pressure argument is needed to prove $\Delta_p(L)/L$ converges as $L\to\infty$. Subadditivity at fixed lattice spacing does not establish this in the required order. A useful target is a continuum boundary-cost estimate uniform in interval length, with admissible Gauss-law gluing in each flux sector and with common bulk vacuum subtractions. Flux labels cannot be discarded during cutting and gluing.

For mass response, [spectral-bridge.md](spectral-bridge.md) gives a more precise sufficient condition than a bare relative bound on the continuum bilinear: integrable short-distance differences of sector/phase susceptibilities and uniform long-distance clustering imply an $o(m)$ remainder after the common ultraviolet term cancels. No primary theorem located in this narrow search establishes those estimates for this adjoint-Majorana regulator. The strongest next source-driven lead is the fermionic determinant analysis in the 1987 construction; the strongest direct spectral target is the cutoff-uniform bound on $D_{p,M}(\beta_0)$ above.
