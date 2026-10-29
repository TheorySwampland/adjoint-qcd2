# Continuum construction route

Date: 2026-10-29. Status: targeted source map and sufficient spectral criterion. No theorem found so far proves the continuum and ordered thermodynamic limits of the specified staggered-Majorana Hamiltonian.

The [conditional all-rank infrared calculation](interpolation-category.md) makes the ultraviolet-to-infrared identification and spectral convergence the main remaining obligations. This note concerns those obligations only.

## Closest canonical source

[Langmann and Semenoff, *QCD1+1 with massless quarks and gauge covariant Sugawara construction*, hep-th/9404159v2](https://arxiv.org/pdf/hep-th/9404159), gives a gauge-covariant current-algebra Hamiltonian on a cylinder. Its §8 explicitly leaves common-domain, self-adjointness and thermodynamic-limit work to a future paper, reference [24], listed as Carey–Hurst–Langmann, “in preparation.” Section 9 also marks solving Gauss's law and gauge fixing as mathematically delicate. The discussion is valuable for the finite-circle current-algebra/holonomy formulation; it is not a proved spectral convergence theorem. It neither treats this staggered cutoff nor identifies its massive adjoint-Majorana flux-sector energies. A targeted search of the cited author combinations did not locate the promised construction; this is a search result, not proof that it was never published.

The source suggests a specific route: solve the nonzero-mode Gauss constraint, retain the gauge holonomy and large-gauge identifications, and control an interacting current Hamiltonian coupled to finitely many gauge coordinates. Dropping the holonomy would change the circle theory and could erase the flux information needed here.

## Older constructive lead

[Klimek and Kondracki, *A construction of two-dimensional quantum chromodynamics*, Communications in Mathematical Physics 113 (1987), 389–402](https://doi.org/10.1007/BF01221253), is a potentially useful lead. Its primary abstract explicitly describes a sketch of an SU(2) functional measure with one generation of fermions, using Wilson loops. It must not be dismissed as exclusively pure Yang–Mills on the strength of secondary bibliographies. The abstract alone does not specify enough to infer adjoint Majorana matter, positive small mass, flux projection, finite-circle ground-energy convergence, or equivalence to the input Hamiltonian.

The [Project Euclid archival record](https://projecteuclid.org/euclid.cmp/1104160286) was located, but its page and PDF returned an access challenge; Springer offered only the abstract/paywall and the ADS PDF endpoint returned HTTP 403. Thus this pass inspected the primary abstract, not the full theorem. Representation, mass regime, boundary conditions and exact construction strength remain unverified. This is a focused source-access limitation, not evidence against the construction or against the conjecture.

The next pass tried the public Euclid legacy download and current journal PDF URLs, the Springer PDF URL, ADS, the INSPIRE record and author/institutional searches. It found no accessible full copy or linked preprint. No access challenge was bypassed. This lead remains open; repeating these same endpoints without a new source is unlikely to add information.

## A later construction by the same author

[Budzyński and Kondracki, *On the existence of the functional measure for 2D Yang–Mills theory*, Banach Center Publications 39 (1997), 225–229](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp39/bcp3924.pdf), was obtained in full from the official IMPAN archive. It constructs a unique pure-gauge Radon probability measure on a compact surface from consistent heat-kernel lattice measures. For matter introduced through regulator-dependent determinant factors, it discusses compactness and limiting measures; it explicitly does not establish uniqueness or the physically intended limit. The argument supplies neither a full cutoff-sequence theorem for the coupled theory nor its spectral identification. The 1987 paper is cited, but this later paper does not specify the older fermionic theorem's representation or mass assumptions.

Weak compactness of normalized gauge measures cannot replace the thermal-ratio criterion below. In particular, separately normalized measures in each sector are unchanged by adding arbitrary constants $b_{p,M}$ to the sector Hamiltonians, whereas $E_{p,M}-E_{0,M}$ changes by $b_{p,M}-b_{0,M}$. Relative normalization must therefore be controlled. A full normalized measure could in principle yield the ratios through central-projector expectations, but only after identifying those observables and proving their expectations have nonzero limits. The cited compactness argument does not do this. On a nonmetrizable space, compactness also gives convergent subnets in general; a sequential assertion needs its own separability/tightness justification.

## A usable determinant theorem and its limit

[Ito, *Construction of Euclidean (QED)2 via lattice gauge theory: Boundary conditions and volume dependence*, Communications in Mathematical Physics 83 (1982), 537–561](https://doi.org/10.1007/BF01208715), was read through its [author-uploaded full text](https://www.researchgate.net/profile/K-Ito-2/publication/258230453_Construction_of_Euclidean_QED_2_via_lattice_gauge_theory_Boundary_conditions_and_volume_dependence/links/544c41600cf24b5d6c4093f2/Construction-of-Euclidean-QED-2-via-lattice-gauge-theory-Boundary-conditions-and-volume-dependence.pdf). Its setup is Abelian Dirac matter with $m>0$, a Gaussian vector-field measure with mass $\mu>0$, bounded interaction support $\Lambda_0$, and a Wilson lattice approximation. Theorem VII, p.557, proves convergence of renormalized determinants in every $L^p(d\mu)$, $p>0$, for fixed boxes and specified expanding boxes while interaction support remains fixed. Theorem VIII, p.558, gives $Z(\Lambda_0)\leq\exp(K|\Lambda_0|)$. The renormalization in equation (1.13) uses $\det_4(1+K_M)\exp[-:T_M:]$, with the low-order traces centered under the Gaussian measure. Page 559 defers a lower partition bound and the thermodynamic limit. Although a determinant inequality applies to QCD-type models, the integrated construction here uses the Abelian Gaussian measure. It establishes neither a non-Abelian dynamical measure nor uniform control as $m\downarrow0$.

The transferable target is cutoff convergence plus uniform integrability, retaining scalar normalization. Removing the interaction-support cutoff and the gauge-covariance mass $\mu$ are separate requirements; increasing the surrounding box alone does neither.

### Conditional Majorana transfer

There is an elementary transfer of integrability that does not require repeating the determinant estimates. Suppose a Majorana Pfaffian $P_M$ and the determinant $D_M$ of the corresponding doubled fermion operator satisfy $P_M^2=D_M$. Then

$$
|P_M|^{2p}=|D_M|^p.
$$

Thus a uniform determinant $L^p$ bound gives a Pfaffian $L^{2p}$ bound, regardless of its sign or phase. In particular it can furnish uniform integrability. If the Pfaffian is additionally known to be the nonnegative square root and $D_M\to D$ in $L^p$, then

$$
\int|P_M-\sqrt D|^{2p}\,d\mu
\leq\int|D_M-D|^p\,d\mu\longrightarrow0,
$$

using $|\sqrt x-\sqrt y|^2\leq|x-y|$ for $x,y\geq0$. A scalar determinant renormalization $e^{C_M}$ becomes the Pfaffian factor $e^{C_M/2}$.

This is a conditional mathematical reduction, not an identification of the given staggered-Majorana path integral with Ito's determinant. The doubled representation, regulator, spin structure, gauge measure and sector-dependent Pfaffian orientation all still need to match. Determinant convergence alone cannot select the Pfaffian sign on topologically distinct gauge backgrounds.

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

### How a pressure estimate could supply the trace bound

The excitation bound can be reduced to estimates closer to constructive determinant methods. Suppose there is a common scalar subtraction $b_M$ such that $\widehat H_M=H_M-b_M\mathbf1$ obeys

$$
\operatorname{Tr}e^{-\beta_0\widehat H_M}\leq K_L<\infty,
\qquad
\widehat E_{p,M}:=E_{p,M}-b_M\leq B_L
$$

uniformly in the cutoff and sectors. The first trace is on the full physical Hilbert space, and the second bound may be proved with an explicit trial state in each sector. Then

$$
D_{p,M}(\beta_0)
=e^{\beta_0\widehat E_{p,M}}\operatorname{Tr}_{\mathcal H_p}e^{-\beta_0\widehat H_M}
\leq e^{\beta_0B_L}K_L.
$$

Thus a uniform upper bound on the correctly normalized Euclidean partition function plus a uniform variational upper bound on each sector vacuum energy suffices; a separate gap estimate is unnecessary for this step. An upper bound for an interaction determinant alone is not yet this trace bound: the free normalization, gauge holonomy integral, Gauss projection and common counterterm must be kept. Ito's result does not supply those identifications for the present Hamiltonian, but it points to the right type of estimate.

## Thermodynamic and mass-response requirement

Even after the preceding criterion establishes every fixed-$L$ limit, a separate gluing or pressure argument is needed to prove $\Delta_p(L)/L$ converges as $L\to\infty$. Subadditivity at fixed lattice spacing does not establish this in the required order. A useful target is a continuum boundary-cost estimate uniform in interval length, with admissible Gauss-law gluing in each flux sector and with common bulk vacuum subtractions. Flux labels cannot be discarded during cutting and gluing.

For mass response, [spectral-bridge.md](spectral-bridge.md) gives a more precise sufficient condition than a bare relative bound on the continuum bilinear: integrable short-distance differences of sector/phase susceptibilities and uniform long-distance clustering imply an $o(m)$ remainder after the common ultraviolet term cancels. No primary theorem located in this narrow search establishes those estimates for this adjoint-Majorana regulator. The 1987 construction remains an unresolved source lead. The inspected determinant construction suggests a sharper next target: retain unnormalized Pfaffian weights and sector information while proving uniform integrability and a finite-circle pressure bound, then pair that with sector trial-state bounds in the criterion above.
