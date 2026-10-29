# Fixed-circle continuum convergence

Date: 2026-10-29. Status: a derived global convergence argument, using the finite-CAR estimates in the old unit and the new wall-capacity and free-vacuum lemmas. The argument is not an independent review of that earlier estimate. It supplies a candidate proof of the fixed-circle existence clause for every fixed positive mass and every rank. It does not address the subsequent thermodynamic or small-mass limits. The complete proof chain, including the imported estimates, remains subject to independent review.

## Claim and dependency

Fix $N\geq2$ and $L,m,g>0$. There is a real scalar $C_M=C_{N,M,L,m,g}$, independent of the flux sector, such that every fixed low eigenvalue of

$$
H_{N,M,L}(m,g)-C_M
$$

in the revised sector $k$ converges along the full even-$M$ sequence to the corresponding eigenvalue of a semibounded operator with compact resolvent. Consequently the difference

$$
D_{N,k}(L;m,g)
=\lim_{M\to\infty,\ M\ {\rm even}}
\bigl[\mathcal E_{N,k}(M,L;m,g)-\mathcal E_{N,0}(M,L;m,g)\bigr]
\tag{1}
$$

exists and is finite. No scalar is added to the Hamiltonian in the problem: $C_M$ is an auxiliary subtraction that cancels exactly in (1).

The analytic inputs retained from the old unit are the following explicit estimates, rather than a general appeal to regulator universality.

* [Exact constant-Cartan reduction](../../adjoint-qcd2-sine-law/work/holonomy-gluing.md): the electric form is a radial rotor with Haar weight, plus positive covariant Coulomb modes. The residual fiber constraint is total Cartan charge zero. The exact center transition and positive-mass vacuum character are also supplied there.
* [Finite-CAR tail](../../adjoint-qcd2-sine-law/work/lattice-current.md): after one holonomy-independent scalar subtraction, modes above $R$ have form norm at most $\epsilon_R(\mathcal E_M+1)$, uniformly in the spatial cutoff and the compact alcove, with $\epsilon_R\to0$. This includes the staggered band edge and positive fixed mass.
* [Massive connection estimate](../../adjoint-qcd2-sine-law/work/coulomb-form.md): the local free diagonalization and its first Cartan derivative converge in Hilbert–Schmidt norm; their second-quantized connections differ by $o(1)(\mathcal E+1)^{1/2}$. The finite connection has the same uniform energy bound. The scalar phase is fixed below, rather than discarded.
* [Wall capacity](wall-capacity.md): the alcove interior is a support core for the radial form plus positive fiber forms; weighted Sobolev control and a compact fiber energy imply compactness.
* [Free holonomy limit](free-holonomy-limit.md): subtracting the free vacuum energy at one reference holonomy leaves a scalar potential converging uniformly on the alcove. The periodic finite-band correction is included.

The extra global issue is the center action in the same quasiparticle representation. The next two sections close that issue without requiring a pole-uniform comparison of soft charges at Weyl walls.

## Massive free frame and its scalar phase

Put $M=2K$ and $a=L/M$. In a constant Cartan background, pair the two fine sites in each cell. For a color weight $\lambda$ and cell Fourier index $n$, the two-component one-particle Hamiltonian is off diagonal. Up to a fixed convention-dependent phase and an overall factor, its off-diagonal entry has the form

$$
z_{M,n,\lambda}(h)
=e^{-\pi i n/K}\left[
m\cos(aq)+ia^{-1}\sin(aq)
\right],
\qquad
q=\frac{2\pi n+\lambda(h)}L.
\tag{2}
$$

Its norm is the stipulated staggered dispersion. Reversing Fourier or color conventions complex-conjugates (2), which does not affect the argument. Cartan colors use $\lambda=0$. The real-Majorana relation pairs conjugate weights and momenta; it does not add another independent species.

For $m>0$, (2) never vanishes. Its Hermitian Bloch matrix has its Pauli vector in one fixed plane. Therefore the Berry curvature of either eigenline in the parameters $(m,h)$ vanishes:

$$
\widehat{\boldsymbol d}\cdot
\left(\partial_{\mu}\widehat{\boldsymbol d}
\mathbin\times\partial_{\nu}\widehat{\boldsymbol d}\right)=0.
\tag{3}
$$

Equivalently, locally write $z=|z|e^{i\phi}$ and use a normalized eigenvector with components proportional to $e^{i\phi/2}$ and $e^{-i\phi/2}$. Its Berry connection is zero. The vacuum curvature is the appropriate Majorana half-sum of these eigenline curvatures, and also vanishes. Degeneracies between different color blocks cause no difficulty: the projector is a direct sum in the fixed Cartan-color basis.

The phase is calibrated at $m=a^{-1}$. The even-bond dimer vacuum is a product of endpoint-transported singlets. Differentiation in a Cartan direction gives an endpoint charge expectation, which vanishes in each singlet. Its local Cartan Berry connection is therefore zero. Parallel transport in the positive mass parameter then preserves zero Cartan connection by (3). This is exactly the mass transport used in the old vacuum-line calibration, so the resulting vacuum section has both

$$
\langle\Omega_M(h),\partial_h\Omega_M(h)\rangle=0,
\qquad
\Omega_M(zW)=\zeta^{s_N}\Omega_M(W),
\quad \zeta=e^{2\pi i/N}.
\tag{4}
$$

The second identity is an exact discrete statement. Vanishing local curvature alone would not determine it; the dimer lift supplies the missing flat holonomy. In particular, it is independent of the parity of $K$.

The nonscalar part of the frame connection is a quadratic CAR operator. Differentiating the angle in (2) gives the bound

$$
|\partial_q\phi_M(q)|
\leq \frac{C m}{m^2+q^2}
\tag{5}
$$

on the centered principal momentum interval, with the harmless finite-band phase treated by its exact discrete transform. Summation of (5), the centered-mode embedding described next, and the quadratic-CAR/Pauli-filling estimate give the imported connection convergence. Equation (4) shows that no untracked scalar Berry derivative has been omitted from it.

## Strong convergence of the center action

On the alcove interior, use the massive vacuum and its positive-energy quasiparticles as the fiber coordinates. Choose a centered set $I_K$ of $K$ consecutive integer representatives modulo $K$, as in the free-holonomy calculation. For each of the $N^2-1$ adjoint colors there is one positive mode for each $n\in I_K$, of energy $f_K(n+\lambda(h)/(2\pi))$. Thus the finite one-particle space has exactly $K(N^2-1)$ positive modes and its exterior algebra has dimension $2^{K(N^2-1)}$, matching the stipulated Clifford module. Embed a positive mode with label $(n,\lambda)$ into the continuum mode with the same label, and put all omitted high modes in their vacuum. The positive and negative centered indices encode the two low-energy branches of the original staggered Fourier convention; they are not additional copies of the species. This is the relabeled two-branch embedding used in the finite-CAR estimate. Denote the resulting Fock embedding by $I_M$.

A Weyl transformation permutes color weights. A coweight transition shifts each root Fourier label by the integer $\lambda(\xi)$ and has the exact finite on-site lift given in the old gluing calculation. Its action intertwines the free Hamiltonians at the two Cartan representatives. It therefore maps positive-energy one-particle spaces to positive-energy one-particle spaces. In the massive excitation frame it cannot mix a quasiparticle creator with an annihilator: the two free eigenvalues have opposite sign and the free gap is positive.

Consequently, after factoring out the vacuum character in (4), the exact finite center operator is ordinary second quantization of a one-particle map:

$$
\mathsf C_M=\zeta^{-s_N}\mathsf Z_M,
\qquad
(\mathsf C_M\psi)(h)
=\Gamma(t_M(h))\psi(c h).
\tag{6}
$$

Here $c$ is the affine Weyl action of the center on the alcove, and the placement of $c^{-1}$ instead is an equivalent pullback convention. Its vacuum action is one. All signs from the finite spin lift are retained by defining $t_M$ through the exact lift and (4), not by assigning a new square root to a determinant.

For a fixed finite set of mode labels, the integer shift and Weyl permutation in (6) never encounter the artificial band edge when $M$ is sufficiently large. The phase caused by the finite origin convention $b_j=(j-1)/M$ tends to one. The positive eigenspinors in (2) converge uniformly on compact Cartan patches. Thus, on every fixed finite one-particle mode set,

$$
I_Mt_M(h)I_M^*\longrightarrow t(h)
\tag{7}
$$

uniformly on those patches. The analogous assertion holds for the inverse maps. Finite-particle tensors and the calibrated vacuum then give strong convergence of (6) and its adjoint. Density extends this to the whole direct-integral Hilbert space. For the purposes of this assertion, $\mathsf C_M$ may be extended arbitrarily as a uniformly bounded operator on the orthogonal complement of the embedded finite fiber; that complement tends strongly to zero.

The exact identities $\mathsf C_M^N=1$ pass to the strong limit, so $\mathsf C^N=1$. The sector projectors

$$
P_{M,k}=\frac1N\sum_{b=0}^{N-1}\zeta^{-kb}\mathsf C_M^b
\longrightarrow
P_k=\frac1N\sum_{b=0}^{N-1}\zeta^{-kb}\mathsf C^b
\tag{8}
$$

converge strongly, with their adjoints. The label is exactly the revised label:

$$
p(r_0)=s_N+k
\quad\Longleftrightarrow\quad
\mathsf C_M\psi=\zeta^k\psi.
\tag{9}
$$

There is no assertion that the interacting vacuum stays on the free-vacuum line. That line only provides coordinates and fixes the representation of the center on the full Fock fiber.

## Common Hilbert space and limiting form

Let $\mathcal A$ be the closed Weyl alcove and

$$
J(h)=\prod_{\alpha>0}4\sin^2\frac{\alpha(h)}2.
$$

The common unprojected space is

$$
\mathscr H=L^2(\mathcal A,J(h)\,dh;\mathcal F_\infty^{T}),
\tag{10}
$$

where $T$ denotes the residual Cartan constraint. The quasiparticle vacuum is Cartan neutral, and the mode embeddings preserve the Cartan weights. The Weyl extension from the open alcove is fixed; its walls have measure zero. The form-domain issue at those walls is handled below.

Let $\mathcal E$ be the diagonal comparison energy with positive-mode weights comparable to $1+|n|$, and a fixed finite zero-mode factor. It has compact resolvent in the fiber. The embedded finite comparison energies are restrictions of this operator up to fixed harmless weight conventions.

Choose one regular holonomy $h_*$. Subtract the free vacuum scalar at $h_*$ and the hard Coulomb vacuum contractions at $h_*$. A fixed finite soft set includes every covariant mode whose denominator can vanish in the alcove. These soft terms are kept positive and are not normal ordered at the wall.

In the massive frame the renormalized finite form has the structure

$$
q_M=K_M^{\nabla}+F_M+V_{M,\mathrm{vac}}
+V_{M,\mathrm{soft}}+V_{M,\mathrm{hard}}^{\mathrm{ren}}.
\tag{11}
$$

The exact coefficients are those of the old constant-Cartan Gauss solution; in particular the root-mode coefficient tends to $g^2L/[2(2\pi n+\alpha(h))^2]$. The new free-holonomy calculation supplies uniform convergence of $V_{M,\mathrm{vac}}$.

On a compact subset of the regular interior, every fixed Coulomb mode converges on smooth finite-particle sections. All denominators there are bounded away from their possible poles. A fixed charge mode is bounded from $D((\mathcal E+1)^{1/2})$ to the fiber Hilbert space. For its pairing part, the massive polarization correction converges in Hilbert–Schmidt norm; for its number-preserving part, finite shifts converge on finite-mode vectors and have a uniform energy bound. This identifies both its operator and adjoint limits on the core.

Retain all Coulomb modes through a fixed $R$. Their positive squared norms, the rotor, and $F$ define a closed form on the intersection of their form domains. Closedness of a soft term follows by convergence in the base $\mathcal E$ form norm locally in the interior, followed by closedness of multiplication by its reciprocal covariant momentum. The hard tail converges in relative-form norm, uniformly over the alcove. Taking $R$ large enough that its relative bound is smaller than the free-energy coefficient therefore defines a semibounded closed limiting form $q$.

The same split proves the uniform coercive estimate

$$
q_M[\psi]+C\|\psi\|^2
\geq c\langle\psi,\mathcal E\psi\rangle
+c'\int_{\mathcal A}J(h)\|\nabla_h\psi\|^2\,dh,
\qquad c,c'>0,
\tag{12}
$$

and its limiting analogue. To obtain the ordinary derivative in (12), use the uniform connection bound $\|\mathcal A_M\psi\|\leq C_0\|(\mathcal E+1)^{1/2}\psi\|$ and the elementary inequality comparing $\nabla$ with $\nabla+\mathcal A_M$. Constants may depend on $N,L,m,g$; none needs to be uniform as $m\downarrow0$ or $L\to\infty$.

## Wall and interior core

The [wall-capacity lemma](wall-capacity.md) applies to (11): its potentially singular low-mode terms are positive fiber forms, and its connection is energy controlled. First clip the pointwise fiber norm of a finite-form section, then cut it off within distance $\varepsilon$ of the alcove faces. Because $J$ vanishes quadratically in each face normal, the derivative cost for the clipped section tends to zero. The positive soft-form loss tends to zero by dominated convergence. A center-invariant cutoff can be used.

This reduces core density to compact subsets of the regular interior. There, the low-mode Coulomb forms and the connection are bounded relative to the free-energy form. Smooth scalar functions tensored with finite-particle, finite-mode vectors are therefore a core: spectral truncation of $\mathcal E$ and ordinary interior smoothing converge in the combined $H^1+\mathcal E$ norm, which controls every retained mode; the remaining hard tail is uniformly small.

This is why a cutoff embedding need not agree with a stabilizer charge exactly at the wall. Recovery sequences avoid the wall; lower bounds retain the positive soft term and exhaust the interior. An error of order $o(1)$ is never divided by the distance to a wall.

The same capacity statement identifies the finite regulator's inherited form closure with the interior closure. At finite $M$ the interior fiber is finite dimensional and all coefficients are smooth there, so an interior-supported smooth section reconstructs a smooth equivariant group section after extension by zero near the singular conjugacy classes. No independent wall boundary condition is imposed.

## Compactness and the lower bound

By the Weyl-denominator transform in the wall-capacity lemma, boundedness of the right-hand side of (12) implies compactness in (10). Explicitly, the high-fiber-energy tail has norm bounded by $C/R$, and each finite-energy fiber subspace has the usual compact Sobolev embedding after multiplication by $\sqrt J$. Thus every normalized sequence with bounded $q_M$ has a strongly convergent subsequence.

Let $\psi_M\to\psi$ along such a subsequence. On any compact interior set, test the finite charge operators against smooth finite-mode vectors. Core convergence of their adjoints identifies the weak limits as the continuum charges. Lower semicontinuity of their squared norms gives the lower bound for every fixed collection of positive Coulomb modes. Exhausting the interior recovers the full positive soft form. The connection estimate similarly identifies the weak covariant derivative, and finite free-mode truncations give the lower bound for $F$.

The hard tail produces an error at most $\epsilon_R C$ on the whole bounded-energy sequence. The free scalar potential converges uniformly. Sending first $M\to\infty$ and then $R\to\infty$ yields

$$
q[\psi]\leq\liminf_{M\to\infty}q_M[\psi_M].
\tag{13}
$$

If every $\psi_M$ lies in sector $k$, strong convergence of both $P_{M,k}$ and its adjoint implies $P_k\psi=\psi$. Thus compactness and the lower bound preserve the stipulated sector.

## Recovery and sector projection

For a smooth finite-mode section supported in the regular interior, embed the retained modes into the finite band. Local core convergence, free scalar convergence, and the uniform hard tail give a recovery sequence with convergent norm and form. The core-density result extends recovery to $D(q)$ by a diagonal choice.

The limiting form has the required center symmetry. For any $\psi\in D(q)$, choose an unprojected recovery sequence $v_M$. Strong convergence of the center maps gives $\mathsf C_Mv_M\to\mathsf C\psi$. Exact finite invariance and (13) then imply

$$
q[\mathsf C\psi]\leq\liminf_Mq_M[\mathsf C_Mv_M]
=\lim_Mq_M[v_M]=q[\psi].
$$

The same argument for $\mathsf C_M^{-1}$ gives the reverse inequality, so $\mathsf C$ preserves the form domain and $q[\mathsf C\psi]=q[\psi]$. Polarization gives invariance of the sesquilinear form. Consequently each $P_k$ in (8) preserves $D(q)$ and reduces the associated self-adjoint operator. Thus the limiting sector operators used below are actual symmetry reductions of one common limiting operator.

There is a useful way to make recovery exactly sector preserving without differentiating the transition maps. If $P_k\psi=\psi$ and $v_M$ is an unprojected recovery sequence, take

$$
v_{M,k}=P_{M,k}v_M.
\tag{14}
$$

Its norm tends to $\|\psi\|$ by (8). The exact finite center projector commutes with the finite Hamiltonian. After adding a common uniform lower-bound constant, its form is a contraction:

$$
(q_M+C)[P_{M,k}v_M]
\leq(q_M+C)[v_M].
\tag{15}
$$

Combining (15) with the lower bound (13) gives recovery in the required sector. This uses the exact finite symmetry, not an approximate derivative bound on its chart representatives.

Every sector is nonempty in the limiting form domain. Choose a small regular neighborhood with a free center orbit of size $N$, multiply a compactly supported scalar bump by the quasiparticle vacuum, and project onto the desired character. The disjoint orbit supports make the result nonzero. The same construction gives uniform finite-cutoff trial bounds.

## Spectral conclusion and remaining scope

The lower bound, sector recovery, and compactness prove convergence of each fixed sector eigenvalue by the min–max principle. Finite-dimensional trial spaces built from the core give the upper bound. For the lower bound, choose an orthonormal collection of finite-cutoff low eigenvectors; (12) gives a strongly convergent subsequence, preserving orthogonality, and (13) bounds the limiting Rayleigh forms. The limiting form has compact resolvent by the same compactness argument.

Subtracting the limiting sector ground eigenvalues cancels $C_M$ and proves (1), subject to the complete imported-estimate chain stated at the start. The construction works at every fixed positive mass. In particular, it supplies no uniform control of the limiting vacuum as $m\downarrow0$.

There is also a fixed-circle thermal consequence. The comparison operator on the right of (12), after the Weyl-denominator transform, is a Dirichlet Laplacian on a compact alcove plus $c\mathcal E$ and a constant. Its heat trace is finite for every $\beta>0$: the base has the usual compact-domain heat trace and the fiber trace is a convergent fermionic product. Min–max therefore bounds the renormalized finite eigenvalues below by a common summable heat-trace comparison. Fixed-eigenvalue convergence and dominated convergence imply

$$
\operatorname{Tr}_{k}\exp[-\beta(H_{N,M,L}-C_M)]
\longrightarrow
\operatorname{Tr}_{k}\exp[-\beta H_{N,L}^{\mathrm{cont}}],
\qquad \beta>0.
\tag{16}
$$

Here the trace is over the complete sector, including both fermion parities. The normalization in (16) again has no effect on a ratio of sector traces. This corollary remains at fixed circumference and supplies no thermodynamic uniformity.

What remains outside this argument is substantial: existence of the infinite-circumference density difference, strict positivity at small mass, the nonzero first mass response, and identification of the response with the all-rank infrared spectrum. None follows from compactness at fixed $L$; the constants in (12) may deteriorate with $L$ and $m^{-1}$.
