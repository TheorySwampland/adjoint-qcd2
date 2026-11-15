# A horizontal current operator and the Euclidean rotation limit

Status: a general-rank construction of a bounded horizontal operator in the ordinary massless NS gauge theory, together with a free-matter rotation identity and a criterion for extending it through gauge integration. The [calibrated spin construction](calibrated-spin-rotation.md) identifies the actual same-sign source and proves the smooth-background identity; [weak-area geometric sewing](weak-area-geometric-network.md) integrates it under the continuum Yang–Mills law. The subsequent [canonical network comparison](canonical-network-ratio.md), dated 2026-11-15, supplies the ordinary NSNS normalized identity and its fixed-network continuation. That comparison uses the completed gauge history and source sewing, rather than temporal positivity alone. No nonzero bulk mass response is established here.

## Horizontal operator in the canonical current theory

Let \(\mathcal I_N\) be the finite set of integrable \(\mathrm{SU}(N)_N\) labels. The full chiral NS adjoint-fermion space, with both fermion parities included, has the finite current decomposition

$$
\mathcal F_{\mathrm{NS}}
=\bigoplus_{a\in\mathcal I_N}\mathbb C^{b_a}\otimes V_a.
\tag{1}
$$

The multiplicities \(b_a\) are the conformal-embedding branching numbers. Let \(P_a\) be the full isotypic projector, including its multiplicity. For any integrable label \(\lambda\), define

$$
\boxed{\qquad
D_\lambda=\sum_a d_\lambda(a)P_{a,L}\otimes I_R,
\qquad d_\lambda(a)=\frac{S_{\lambda a}}{S_{0a}}.
\qquad}
\tag{2}
$$

This is an unnormalized current-loop candidate: its vacuum value is the quantum dimension \(d_\lambda\). The finite sum makes it bounded, and unitarity gives \(|d_\lambda(a)|\leq d_\lambda\). Each \(P_a\) commutes with the complete left current algebra and its Sugawara stress. It also commutes with the right currents, periodic SU(N) gauge transformations, and the scalar ultraviolet subtraction.

Consequently (2) is a global bounded endomorphism of the ordinary NS gauge associated bundle. In a fixed current frame it is constant in holonomy and commutes with the connection coefficients. It preserves the common form core, commutes with every free/current/rotor term there, and hence spectrally commutes with the closed massless Hamiltonian:

$$
D_\lambda e^{-tH_{0,\mathrm{NS}}}
=e^{-tH_{0,\mathrm{NS}}}D_\lambda,
\qquad t\geq0.
\tag{3}
$$

The inherited fixed-circle construction supplies the domain and scalar convention used in this passage; no infrared identification is used. The Verlinde character identities give the exact bounded-operator relations

$$
D_\lambda^\dagger=D_{\bar\lambda},
\qquad
D_\lambda D_\mu=\sum_\nu N_{\lambda\mu}^{\nu}D_\nu.
\tag{4}
$$

For the center convention \(\mathsf C P_a\mathsf C^{-1}=P_{Ja}\), the modular simple-current relation gives

$$
\mathsf C D_\lambda\mathsf C^{-1}
=\zeta^{-p(\lambda)}D_\lambda,
\qquad \zeta=e^{2\pi i/N}.
\tag{5}
$$

Use \(D_{\bar\lambda}\) for the opposite charge. In either orientation \(D_\lambda^\dagger D_\lambda\) is neutral. The possible vanishing of (2) on a particular branch is retained: these operators need not be invertible or act nontrivially on every sector ground state. In particular, the Ramond current content cannot be substituted into (1) without checking the resulting zeros.

Equations (2)–(5) construct actual bounded operators in the ordinary NS current Hamiltonian. They do not yet identify them as the horizontal closure of a specified temporal induced source.

## Exact free NSNS matter trace

Write \(\chi_a(\tau)=\operatorname{Tr}_{V_a}q^{L_0-c/24}\), and regard \(b=(b_a)\) as a column vector. The chiral free-fermion NSNS character is \(b^T\chi\). It is invariant under the modular exchange of cycles:

$$
S^\dagger b=b.
\tag{6}
$$

One way to see (6) is to take the vacuum-plus-vector character of \(\mathrm{Spin}(N^2-1)_1\), which is the ordinary NS trace with both parities, and apply its elementary spin modular transformation. Its conformal-embedding branching gives (6). The NS condition on both cycles is essential. Rotating an ordinary thermal trace with periodic spatial fermions gives a graded NS trace instead.

Let \(N_\lambda\) be the current fusion matrix. For a neutral induced source with left current multiplicity vector \(N_{\bar\lambda}N_\lambda b\) and unchanged right content, its free matter character is

$$
Z^{\mathrm{matter}}_{\bar\lambda\lambda}(\tau)
=\bigl(N_{\bar\lambda}N_\lambda b\bigr)^T\chi(\tau)
\overline{b^T\chi(\tau)}.
\tag{7}
$$

Verlinde diagonalization and (6) give

$$
N_{\bar\lambda}N_\lambda b
=S\,\operatorname{diag}\bigl(|d_\lambda(a)|^2\bigr)b.
\tag{8}
$$

Combining (8) with \(\chi(-1/\tau)=S\chi(\tau)\) proves

$$
\boxed{\qquad
Z^{\mathrm{matter}}_{\bar\lambda\lambda}(\tau)
=\operatorname{Tr}_{\mathcal F_{\mathrm{NS},L}\otimes\mathcal F_{\mathrm{NS},R}}
\left(D_\lambda^\dagger D_\lambda\,
q'^{L_{0,L}-c/24}\bar q'^{L_{0,R}-c/24}\right),
\quad \tau'=-1/\tau.
\qquad}
\tag{9}
$$

For a rectangular torus this exchanges its two circumferences. Equation (9) controls the full free-matter source trace, not only the range of a cup isometry. It holds for every rank by finite modular-matrix algebra. The modular and fusion input is the affine special case of [Huang's Verlinde theorem](https://pmc.ncbi.nlm.nih.gov/articles/PMC556239/), in particular its diagonalization statement; the displayed implication itself is just (6)–(8).

Equation (9) is an ungauged free-matter identity. It must not be called the \(g=0\) limit of an untruncated gauge heat trace: at zero electric coupling the gauge kinetic term vanishes and that trace is not finite.

## Why this does not yet select the temporal defect

The same current multiplicity vector can arise from inequivalent full-field source objects. In particular, opposite-sign and same-sign alpha-induction composites can have the same current restriction while having different full-field identity channels and represented winding data. The relevant distinction is recorded in [neutral-source-junction.md](neutral-source-junction.md) and [physical-junction-module.md](physical-junction-module.md).

Thus (9) is a necessary full-trace matching test. It does not identify an actual \(X^\vee X\) source from its current multiplicities. The temporal object used in a reflection or fusion argument must retain its complete junction data and the same calibrated winding implementation as in [temporal-source-trace.md](temporal-source-trace.md).

This matters even if the summed trace agrees. A sector trace involves

$$
\operatorname{Tr}(P_k e^{-tH})
=\frac1N\sum_{b=0}^{N-1}\zeta^{-kb}
\operatorname{Tr}(\mathsf C^b e^{-tH}).
\tag{10}
$$

The represented action of \(\mathsf C\) on source multiplicities is absent from an untwisted character. A common Euclidean functional must realize every term of (10), with its PSU(N) bundle class, spin structure, and line/corner morphisms. A phase change in that data can move the sector assignment while leaving (7) unchanged.

Cycle exchange also changes how that background is quantized. If \(\mathcal Z^{\mathrm h}[r]\) is the horizontal amplitude with a temporal insertion \(\mathsf C^r\), its rotated amplitude is a source trace with the corresponding rotated center-twisted boundary data, denoted \(\mathcal Z^{\mathrm v}[\operatorname{Rot}(r)]\). Even after proving equality term by term, the projected amplitude is

$$
\mathcal Z^{\mathrm h}_q
=\frac1N\sum_{r=0}^{N-1}\zeta^{-qr}
\mathcal Z^{\mathrm v}[\operatorname{Rot}(r)].
\tag{10a}
$$

It is not automatically \(\operatorname{Tr}(P_q^{\mathrm v}e^{-LH_{\mathrm v}})\) on one fixed temporal-source Hilbert space. Identifying (10a) with a positive projector trace requires the rotated twisted-sector sewing and its actual center action. Positivity of each untwisted temporal heat trace, or equality of the unprojected traces, does not prove that additional assertion.

## Current insertion before gauge integration

There is a finite-insertion extension of the mechanism in (8). On a torus with separated insertion points, the vector of chiral current trace functions transforms by the same affine modular matrix, with the conformal weight-one coordinate factors for each current. This is the genus-one current special case of modular covariance of vertex-operator trace functions, described in [Huang's account of Zhu's theorem and genus-one associativity](https://pmc.ncbi.nlm.nih.gov/articles/PMC556239/). The matrix identity (8) therefore remains applicable coefficient by coefficient to finite products of separated currents.

A smooth background gauge connection would couple through integrated current insertions. At that stage two further operations appear: collision renormalization of the insertions, and summation of the complete background-field expansion. The local current singularity and its vector-gauge counterterm depend on the common affine level, so their leading coefficients are the same in the ordinary and induced modules. This fixes which scalar must be compared; it does not prove convergence of the integrated expansion or its agreement with the canonical source heat trace.

It is therefore legitimate to use the finite-insertion modular relations as a construction target for a smooth-background functional. A formal expansion with that covariance is not, by itself, the required interacting functional. In particular, the center-twisted and corner-decorated coefficients in (10) must be constructed using the actual full source rather than inferred from its untwisted current character.

## The actual rough-field boundary

The canonical Coulomb form has spatial coefficients of order \(n^{-2}\). A Hubbard–Stratonovich representation would therefore use Lie-algebra loop noise whose mode variance is of that order. Its expected Sobolev norm behaves as

$$
\mathbb E\|\xi\|_{H^s}^2
\asymp\sum_{n\ne0}|n|^{2s-2},
\tag{11}
$$

which is finite only for \(s<1/2\). The current-loop implementation used for smooth source gauge transformations does not extend to such noise merely by continuity in the established \(H^1\) topology. At the free-fermion implementation threshold, the corresponding polarization commutator is not controlled by (11).

The same issue appears infinitesimally. The creation part of a current mode contributes a norm of order \(|n|^{1/2}\), and its Coulomb-weighted vacuum square has the logarithmic sum

$$
\sum_{1\leq |n|\leq R}\frac{|n|}{n^2}
\asymp\log R.
\tag{12}
$$

The canonical form construction subtracts the common scalar in (12) and proves convergence of the remaining form. It does not construct a pointwise Fock-unitary functional for almost every rough loop. Consequently smooth-background covariance cannot be integrated against Yang–Mills noise by an unproved dominated-convergence argument.

Temporal Trotter and current-form convergence do construct annealed heat traces in one transfer orientation. Those results do not, without an additional uniform estimate, prove that spatial and temporal ultraviolet regularizations have a common limit.

## A concrete sufficient limit criterion

The needed interface can be formulated as a joint cutoff statement rather than as an assumed Lorentz symmetry. Fix positive torus lengths \((\beta,L)\), a center background \(b\), and the full neutral defect/coupon data \(\mathcal N\). Suppose smooth gauge/current regularization produces amplitudes

$$
\mathcal Z^{\mathrm h}_{R,S,b}(\beta,L;\mathcal N),
\qquad
\mathcal Z^{\mathrm v}_{S,R,\operatorname{Rot}(b)}(L,\beta;\mathcal N^{\mathrm{rot}}),
\tag{13}
$$

where \(R\) and \(S\) regulate the two coordinate directions. The superscript \(\mathrm{rot}\) means the actual rotated network, including junction adjoints, the NSNS spin gluing and the center bundle; it is not a replacement by an object with the same current character. The common local scalar subtraction must be retained in both amplitudes.

The following three properties suffice.

* At finite smooth cutoff, the two expressions in (13) are equal under exchange of axes. This must be proved for one gauge-invariant network functional, including the actual source winding and corner normalization.
* At fixed spatial cutoff \(R\), removal of the time cutoff agrees with the canonical current-Hamiltonian transfer trace, with its inherited scalar. The corresponding statement holds in the other orientation for the actual temporal source.
* The remaining spatial tail is uniformly Cauchy in the other regulator. One convenient quantitative form is

    $$
    \sup_{S\geq S_0}
    \left|\mathcal Z_{R,S,b}-\mathcal Z_{R',S,b}\right|
    \leq\varepsilon_{\beta,L,\mathcal N}(R_0),
    \quad R,R'\geq R_0,
    \qquad\varepsilon(R_0)\longrightarrow0,
    \tag{14}
    $$

    with the analogous exchanged statement if it is not already implied by finite-cutoff rotation. The estimate is needed for the complete renormalized functional, not for its uncentered absolute current squares.

The proof of sufficiency for the rotation identity is elementary. Uniformity in (14) makes the two-cutoff net converge to the iterated canonical transfer limit. Finite-cutoff rotation then identifies that limit with the rotated temporal-source trace. The finite Fourier sum (10a) passes to the limit without a uniform-in-volume assertion. Positivity for an unprojected reflected network then follows from the corresponding temporal source construction. A flux-projected positivity statement still requires a positive realization of the rotated Fourier combination (10a); it is not supplied by convergence alone.

The existing hard-current form estimate controls the canonical trace after the time-cutoff limit has been taken. It has not yet been shown to imply the uniform estimate (14) for a rotation-compatible smooth gauge regulator. This is a precise analytic difference, not merely a missing change of notation.

## Relation to stress transmission

The exact parallel current intertwiners give stronger local control than a global energy equality: localized Sugawara stress and the reconstructed electric squares intertwine on their common form core. The [displacement analysis](defect-displacement.md) records the resulting inhomogeneous-lapse transfer identities. Those identities allow straight-seam and coupon transport in a fixed transfer construction.

They do not identify the full induced-source heat trace with its cup compression, nor do they supply the corner or displacement contact terms of a new foliation. Ordinary NS reflection positivity controls the already constructed even physical half-algebra. It does not turn an independently specified source trace into the second cut of the same Euclidean surface.

The present advance is therefore (2)–(5), the exact full free-matter identity (9), and the explicit common-limit target (13)–(14). A proof of the latter, with the actual center-twisted source object, would close the quarter-turn interface needed by the temporal positivity argument. It remains open here.
