# Saturation of the neutral bulk mass response

Date: 2026-10-29. Status: a saturation theorem and an all-rank scalar-current reduction for the actual bulk tangent class. A zero scalar-free neutral minimum forces every physical mass band to vanish on every tangent ground functional in every sector. Conversely, bulk neutral nonvanishing is equivalent, up to the factor $N-1$, to one nonzero extensive Gram pairing of a scalar positive current amplitude; the reduction lowers energy without a probability loss. At SU(2) the neutral minimizing reduction is exact. A separate universal variational lemma excludes exact oscillator-parity support in the frozen-holonomy SU(2) current Hamiltonian, beyond the earlier thermal ansatz. Its global gauge extension and the exclusion of general density-level saturation remain open. The cubic field and local Ward analysis identify specific obstructions to shortcuts; no gap, finite-circle faithfulness extrapolation or massless supersymmetry is assumed.

## Absolute control by the two moduli

Use the full operator-algebra realization of [tangent-cone.md](tangent-cone.md). At circumference $L$, a physical vector is $Z=UP$, with

$$
P=|Z|,\qquad R=|Z^\dagger|=UPU^\dagger.
\tag{1}
$$

Both normalized moduli are physical sector-zero vectors, and their mean excess massless energy does not exceed that of $Z$. For a physical mass band $Q$, write the scalar-free source as

$$
V_{Q,L}Z=-\sum_\nu A_\nu\alpha(Z)A_\nu^\dagger,
\qquad m_Q[Z]=\langle Z,V_{Q,L}Z\rangle.
\tag{2}
$$

The index includes the nonnegative covariant band weights. The involution $\alpha$ is the Clifford grading automorphism. The inner product and all norms below include the holonomy integral and normalized Clifford trace. For $P\geq0$,

$$
-m_Q[P]=\sum_\nu\left\|P^{1/2}A_\nu\alpha(P)^{1/2}\right\|_2^2\geq0.
\tag{3}
$$

Define Hilbert–Schmidt vectors in the direct sum over $\nu$ by

$$
B_\nu=P^{1/2}A_\nu\alpha(P)^{1/2},
\qquad
C_\nu=P^{1/2}U^\dagger A_\nu\alpha(U)\alpha(P)^{1/2}.
\tag{4}
$$

Cyclicity of the trace and $R=UPU^\dagger$ give

$$
\sum_\nu\|B_\nu\|_2^2=-m_Q[P],
\quad
\sum_\nu\|C_\nu\|_2^2=-m_Q[R],
\quad
\sum_\nu\langle B_\nu,C_\nu\rangle=-m_Q[Z].
\tag{5}
$$

The last expression is real because the adjoint-paired physical source is self-adjoint. These identities use only the support identities for the polar partial isometry; extending $U$ to a unitary is unnecessary. Cauchy–Schwarz yields the stronger companion to the polar-cost inequality:

$$
\boxed{
|m_Q[Z]|
\leq\sqrt{(-m_Q[P])(-m_Q[R])}
\leq-\frac{m_Q[P]+m_Q[R]}2.
}
\tag{6}
$$

This is an absolute bound on the actual charged response. It does not require an axial transformation or a choice of Clifford basis for the state.

The bound extends to a mixed state supported in one sector. Decompose it into normalized vectors $Z_j$ with probabilities $p_j$, and form the two neutral modulus mixtures

$$
\rho_P=\sum_jp_j|P_j\rangle\langle P_j|,
\qquad
\rho_R=\sum_jp_j|R_j\rangle\langle R_j|.
\tag{7}
$$

Applying Cauchy–Schwarz once more to the sum over $j$ gives

$$
\boxed{
|\rho(V_{Q,L})|
\leq\sqrt{[-\rho_P(V_{Q,L})][-\rho_R(V_{Q,L})]}
\leq-\frac{\rho_P(V_{Q,L})+\rho_R(V_{Q,L})}{2}.
}
\tag{8}
$$

If $\rho(h_L)\leq\delta L$, the modulus energy identity gives

$$
\rho_P(h_L),\rho_R(h_L)\leq2\delta L.
\tag{9}
$$

One may subsequently average these mixtures over translations and parity. This preserves their source, energy and sector, and keeps them mixtures of positive vectors. The proof therefore applies to the mixed tangent class already used in [tangent-ground.md](tangent-ground.md).

## Zero minimum forces complete mass saturation

Let $\mathcal T_k$ be the compact class of physical tangent ground functionals, and let

$$
\mu_k=\min_{\omega\in\mathcal T_k}\mathfrak m(\omega),
\qquad
\mathfrak m(\omega)=\lim_{Q\to\infty}\omega(B_Q).
\tag{10}
$$

Here $B_Q$ is the bounded spacetime-filtered band density. The uniform source identification in [tangent-mass-source.md](tangent-mass-source.md) has removed the common scalar derivative. The coefficient of the question is $g\alpha_{N,k}=\mu_k-\mu_0$.

For a tangent limit realized by positive-vector mixtures, (3) implies $\omega(B_Q)\leq0$. Increasing the band adds nonnegative squares to $-m_Q$, so these expectations are nonincreasing in $Q$. The uniform tangent-source limit makes their decreasing limit finite. In particular $\mu_0\leq0$.

Suppose now that

$$
\mu_0=0.
\tag{11}
$$

Every positive-modulus tangent limit lies in $\mathcal T_0$, so its full response is at least zero. Its band responses are nonpositive and decrease to that full response. Consequently every one of its band responses is exactly zero. This uses zero **minimum**, rather than the zero expectation of a single positive state. The odd-rank Clifford corners in tangent-cone.md show why that distinction matters.

Take an arbitrary tangent sequence in any sector. Its two modulus mixtures remain tangent by (9). Any subsequence has further local limit subsequences for these mixtures. Their band expectations vanish by the preceding paragraph. Divide (8) by $L$ and pass to that subsequence. The original sequence therefore has zero limiting response at this band. Since the band was arbitrary,

$$
\boxed{
\mu_0=0
\quad\Longrightarrow\quad
\omega(B_Q)=0\quad
\text{for every }\omega\in\bigcup_k\mathcal T_k
\text{ and every fixed physical band }Q.
}
\tag{12}
$$

Uniform band removal then gives

$$
\boxed{
\mathfrak m|_{\bigcup_k\mathcal T_k}=0,
\qquad \mu_k=0,
\qquad\alpha_{N,k}=0\quad\text{for every }k.
}
\tag{13}
$$

Compactness makes this an ordered uniform statement. If positive-modulus tangent sequences retained a band response at most $-\varepsilon$, a convergent subsequence and the monotone band limit would produce an element of $\mathcal T_0$ with full response at most $-\varepsilon$, contradicting (11). Thus no exchange of the band, volume and excess-density limits has been made.

There is a useful quantitative version without assuming (11). For a tangent sequence realizing $\omega\in\mathcal T_k$, take common limit subsequences of its two neutral modulus mixtures. Each of their band responses is at least its own full response, and hence at least $\mu_0$. Equation (8) gives

$$
\boxed{
|\omega(B_Q)|\leq-\mu_0,
\qquad
|\mathfrak m(\omega)|\leq-\mu_0.
}
\tag{14}
$$

In particular, a nonzero expectation of just one physical band in any actual tangent state certifies

$$
\mu_0\leq-|\omega(B_Q)|<0.
\tag{15}
$$

This is a concrete nonvanishing target. It does not prove a sector splitting by itself: different sector minima could still coincide at a negative value. Combining (14) with the already established sector ordering gives only

$$
0\leq\alpha_{N,k}\leq-2\mu_0/g.
\tag{16}
$$

## The saturation is not a local annihilation condition

At a fixed finite cutoff, exact vanishing of (3) says that the sandwiched charged field is zero. If $p$ is the support of $P$, it is equivalent to

$$
pA_\nu\alpha(p)=0
\tag{17}
$$

for that mode. It does not say $A_\nu\alpha(P)=0$, and it does not say $V_{Q,L}P=0$. The field may take the support into an orthogonal subspace with positive excitation energy.

In the tangent limit, (12) initially supplies a vanishing **spatial density** of these sandwiches. It does not construct a chiral field algebra with a limiting support projection $p$, nor establish that its null pairing is an ideal under local current or cubic-field multiplication. The physical local ground condition is

$$
-i\omega(A^\dagger\delta A)\geq0
\tag{18}
$$

for the gauge-invariant test algebra. This permits local fields to create positive-energy excitations. Neither (18) nor spatial ergodicity turns a zero one-point mass expectation into $B_Q\Omega_\omega=0$.

A possible support argument must therefore add a genuine transport statement. For example, it would need to carry the null sandwich in (17) through specified gauge-invariant chiral insertions, with quantitative control that survives division by volume. Current irreducibility and faithfulness at every fixed circle do not supply this infinite-volume assertion.

## The cubic chiral insertion

A specific candidate is the gauge-invariant odd cubic field $G_-=\tfrac13\operatorname{tr}\psi_-^3$. In the free chiral algebra, its fermion anticommutator produces the current. This suggests transporting a vanishing fermion sandwich to a current sandwich and then using a current-algebra central term. The first transport is the missing step; the formal short-distance identity does not establish it.

There is also an explicit dynamical obstruction to treating $G_-$ as a zero-cost symmetry. In the gauge-invariant point-splitting convention of [Klebanov, Pufu, Søgaard and Witten, Eqs. (2.31) and (A.21)](https://arxiv.org/html/2507.17138v2), at zero mass,

$$
\partial_+G_-=-\frac{N}{4\pi}\operatorname{tr}(\psi_-F),
\qquad
[F^a(t,x),G_-(t,y)]
=\frac{ig^2N}{4\sqrt2\pi}\delta(x-y)\psi_-^a(t,y).
\tag{19}
$$

These equations retain the Wilson-line contact contribution. Their numerical factors use that source's normalization. The cubic field has a nonzero electric commutator and is not a conserved massless charge. Its conserved supersymmetric completion in that source occurs at a nonzero mass and contains an additional field-strength term; it cannot be imported at $m=0$.

A bounded cubic seed can be built from three smoothly smeared, Wilson-transported chiral CAR fields with the invariant color tensor, exactly as in [tangent-local-core.md](tangent-local-core.md). Compact time filtering gives a physical energy-smooth test. That construction justifies an ordinary local Kraus channel. It does not show that time filtering preserves the special positive-operator congruence required to map a positive current lift to another positive lift. The contact term in (19) must also be retained in any direct energy-domain calculation.

Even granting such a cone-preserving local realization, the extensive normalization remains decisive. A fixed local trace-preserving channel has a bounded energy defect and changes the integrated fixed-band source by at most a constant depending on its support and $Q$. The latter follows from locality of the channel and the integrable spatial tails of the filtered band density. After division by $L$, both changes vanish. Its output stays tangent but gives no new bulk mass value.

A local postselection has the same limitation in a spatial ergodic tangent phase. Let $K$ be a bounded local test with $p=\omega(K^\dagger K)>0$, and let $B_{Q,R}^{\mathrm{av}}$ be the spatial average of $B_Q$ over an interval of length $R$. Spatial ergodicity and asymptotic commutativity give strong convergence of that average to $\omega(B_Q)I$ in the ground representation. Hence

$$
\lim_{R\to\infty}
\frac{\omega(K^\dagger B_{Q,R}^{\mathrm{av}}K)}p
=\omega(B_Q).
\tag{20}
$$

The locally conditioned mass near the insertion can be nonzero while its spatially averaged value in (20) remains zero. Translation averaging the finite-circle inserted state therefore does not upgrade (12) into a null pairing conditioned at the insertion.

To obtain a new bulk response, one would instead need insertions at positive spatial density or an operation acting on growing intervals. Disjoint fixed local channels have additive energy defects, so a positive density gives an $O(L)$ bound, which is insufficient for the tangent condition $o(L)$. The ground criterion makes each limiting channel defect nonnegative; it does not make it zero. The anomalous relation (19) provides no such zero-defect identity.

Thus the cubic candidate identifies a useful concrete target: an admissible positive-lift transport whose accumulated excess energy is subextensive while its effect on the local mass pairing remains extensive. Without that estimate, the supercurrent–fermion OPE and the central term cannot turn saturation into a contradiction. The established result is (12)–(15), not bulk nonvanishing.

## Identity-component projection with a fixed probability

A positive tangent amplitude may still be entangled with the Clifford factor. That entanglement can be removed for a useful saturation test without paying energy density.

Define the orthogonal projection onto the Clifford identity vector,

$$
\mathbb E(P)=(\operatorname{id}\otimes\tau)(P)\otimes I.
\tag{I1}
$$

This is an operator on the original physical vector space, not a change of multiplicity dimension. If $P\geq0$, then $\mathbb E(P)\geq0$ and

$$
\boxed{
\|\mathbb E(P)\|^2\geq2^{-r}\|P\|^2.
}
\tag{I2}
$$

One proof uses finite Clifford twirling. For even $r$, the $2^r$ conjugations by Clifford monomials average to (I1). For odd $r$, conjugation first averages onto the two-dimensional center; the grading swaps its two simple blocks. There are $2^{r-1}$ distinct inner conjugations modulo the central volume element, and composing them with grading gives a set of $2^r$ trace-preserving $*$-automorphisms whose average is (I1). This set includes the identity. Every image of $P$ is positive, so all its Hilbert–Schmidt pairings with $P$ are nonnegative. Orthogonality of $\mathbb E$ yields

$$
\|\mathbb E(P)\|^2
=\langle P,\mathbb E(P)\rangle
\geq2^{-r}\|P\|^2.
$$

The proof applies fiberwise and then integrates over holonomy. It requires no lower eigenvalue bound for $P$ and no finite-dimensional approximation of the current factor.

Because $H_0$ acts trivially on the multiplicity, $\mathbb E$ commutes with its spectral projections and closed form. It also commutes with the calibrated center action, since the Clifford identity is invariant under the Coxeter automorphism. Thus for a normalized positive neutral $P_L$,

$$
\widetilde P_L=
\frac{\mathbb E(P_L)}{\|\mathbb E(P_L)\|}
=A_L\otimes I,
\qquad A_L\geq0,
$$

satisfies

$$
\boxed{
h_L[\widetilde P_L]\leq2^r h_L[P_L].
}
\tag{I3}
$$

The current field $A_L$ is center neutral. The projection therefore selects a current-neutral product component with probability bounded below independently of circumference. It does not assume that the original neutral vector had only current-neutral components.

For this product amplitude, $\tau(c_ic_j)=\delta_{ij}$ and the exact field normalization give

$$
-m_Q[A_L\otimes I]
=\frac12\int J(h)\,dh
\sum_{\nu,i}\eta_{Q,\nu}(h)
\left\|A_L(h)^{1/2}Y_{i,\nu}A_L(h)^{1/2}\right\|_2^2.
\tag{I4}
$$

Consequently the zero-neutral-minimum hypothesis $\mu_0=0$ forces the current-only positive Gram density in (I4) to tend to zero for every such extracted tangent family and every fixed $Q$. Clifford chirality corners cannot hide the issue: their projection onto $I$ has a fixed nonzero norm, and this projection is exactly energy preserving before normalization. What remains to exclude is saturation in the current factor itself.


## CAR compression and its complement

At a fixed circumference, exact vanishing of a finite-band expression in (I4) implies

$$
A^{1/2}Y_{i,\nu}A^{1/2}=0
\quad\text{for every retained mode and channel}.
$$

If $E$ is the support projection of $A$, density of the range of $A^{1/2}$ in $E\mathcal H$ and boundedness of each mode imply

$$
E Y_{i,\nu} E=0.
\tag{S1}
$$

This is a compression statement. It does not say $Y_{i,\nu}E=0$, or that products of intertwiners have zero compression. At SU(2), where one channel is represented by the actual Ramond CAR modes $F_n^a$, the distinction is explicit. If a retained annihilator $F$ obeys $\{F,F^\dagger\}=I$ and both $EFE$ and $EF^\dagger E$ vanish, then

$$
\boxed{
E F(I-E)F^\dagger E
+E F^\dagger(I-E)F E=E.
}
\tag{S2}
$$

Thus the CAR require nonzero excursions through the complementary support; they do not contradict (S1). Current bilinears can return through precisely this complement. Setting the single-fermion compression to zero therefore cannot be followed by setting the current correlations to zero. In particular, it is not legitimate to multiply the compressed single-field identities as though compression were an algebra homomorphism.

The thermodynamic saturation statement is weaker still: it concerns a sum of positive squares divided by $L$, not exact vanishing of every fixed Fourier-mode square. A uniform extensive band must be controlled before a support relation such as (S1) can be asserted in a limiting chiral representation.

## Exact scalar-current reduction at SU(2)

At rank two there is a stronger reduction than (I3): the neutral constrained mass minimum can be restricted to a scalar positive current amplitude without increasing its energy or mass response. There is no postselection probability or enlarged excess-energy constraint in this step.

Here $\mathrm{Cl}_1\cong\mathbb C\oplus\mathbb C$, its canonical trace is the average of the two components, and grading exchanges them. Write a positive amplitude as

$$
P(h)=(X(h),Y(h)),\qquad X,Y\geq0,
\qquad
R(h)=\left[\frac{X(h)^2+Y(h)^2}{2}\right]^{1/2}.
\tag{R1}
$$

The scalar-current amplitude is $R\otimes I=(R,R)$. It has exactly the same norm as $P$. Since the neutral center condition exchanges $X$ and $Y$ while applying the current conjugation and holonomy pullback, (R1) makes $R$ current-center neutral. Cartan neutrality and Weyl/coroot gluing are preserved by functional calculus.

The input trace inequality is the $p=1/2$ case of [Lieb, *Convex trace functions and the Wigner–Yanase–Dyson conjecture*, Theorem 1](https://www.numdam.org/item/RCP25_1973__19__A4_0.pdf): for bounded $F$, the function

$$
(A,B)\longmapsto
\operatorname{Tr}(A^{1/2}F B^{1/2}F^\dagger)
\tag{R2}
$$

is jointly concave on positive operators. For the trace-class squares used here, finite-rank approximation extends the matrix result: their square roots converge in Hilbert–Schmidt norm, and the displayed trace pairing is continuous in those roots.

Apply (R2) to the pairs $(X^2,Y^2)$ and $(Y^2,X^2)$. It gives

$$
\operatorname{Tr}(RFRF^\dagger)
\geq\frac12\left[
\operatorname{Tr}(XFYF^\dagger)
+\operatorname{Tr}(YFXF^\dagger)\right].
\tag{R3}
$$

Absorb the fixed rank-two normalization and the nonnegative covariant physical-band weights into $F_\nu$. The mass map on the two components is

$$
m_Q[P]=-\frac12\int J(h)\,dh\sum_\nu
\left[\operatorname{Tr}(XF_\nu YF_\nu^\dagger)
+\operatorname{Tr}(YF_\nu XF_\nu^\dagger)\right].
$$

Summing (R3) proves

$$
\boxed{m_Q[R\otimes I]\leq m_Q[P].}
\tag{R4}
$$

The massless energy inequality follows from the same concavity, with full control of the unbounded current and radial domains. For two pairs of positive operators $(X,Y)$ and $(X',Y')$, let $R,R'$ be their root-mean-square operators. Equation (R2) with $F=I$ gives

$$
\boxed{
\|R-R'\|_2^2
\leq\frac12\left(\|X-X'\|_2^2+\|Y-Y'\|_2^2\right).
}
\tag{R5}
$$

This is a joint Hellinger contraction; it is not the generally false claim that the operator square root is Lipschitz in operator norm.

Apply (R5) along each self-adjoint current's unitary-conjugation orbit. The root-mean-square map is conjugation equivariant, so dividing the orbit difference by its parameter and taking the quadratic-form limit yields

$$
\|[J,R]\|_2^2
\leq\frac12\left(\|[J,X]\|_2^2+\|[J,Y]\|_2^2\right).
\tag{R6}
$$

This proof uses bounded unitaries before passing to the current generator, and establishes domain preservation. Resolving a complex Fourier mode into Hermitian real and imaginary parts gives the same inequality for every adjoint-paired electric current term. Equivalently it is convexity of Wigner–Yanase skew information as a function of the squared amplitude.

Apply (R5) instead to nearby holonomy points. Difference quotients give

$$
\|\nabla R\|_2^2
\leq\frac12\left(\|\nabla X\|_2^2+\|\nabla Y\|_2^2\right),
\tag{R7}
$$

including a connection acting by conjugation. The Haar weight can be inserted after this pointwise inequality. Every one-chiral anticommutator term satisfies equality because $R^2=(X^2+Y^2)/2$:

$$
\langle R,hR+Rh\rangle
=\frac12\left[
\langle X,hX+Xh\rangle+
\langle Y,hY+Yh\rangle\right].
$$

Start with finitely many positive current pairs on a regular alcove domain. Equations (R6)–(R7) prove the energy bound there. The common scalar subtraction cancels because norms agree. The same current-tail closure and wall-capacity argument used for the two-modulus theorem extends it to the inherited global form domain. Thus

$$
\boxed{
q_{L,0}[R\otimes I]\leq q_{L,0}[P],
\qquad
h_L[R\otimes I]\leq h_L[P].
}
\tag{R8}
$$

Let $r_{0,L}^{Q,+}(\delta)$ denote neutral minimization restricted to positive full amplitudes, and $r_{0,L}^{Q,\mathrm{sc}}(\delta)$ the restriction further to $R\otimes I$ with $R\geq0$ current neutral. Since the latter is a subset and the map (R1) preserves norm while satisfying (R4) and (R8),

$$
\boxed{
r_{0,L}^{Q,+}(\delta)=r_{0,L}^{Q,\mathrm{sc}}(\delta)
\quad\text{for SU(2), every }L,Q,\delta.
}
\tag{R9}
$$

The full neutral tangent minimum equals this scalar-current tangent minimum after the previously proved two-modulus reduction. This removes multiplicity entanglement from the SU(2) neutral nonvanishing problem exactly. It still does not supply a positive current Gram density: a proof must exclude scalar-current tangent sequences whose extensive band pairing tends to zero. Neither a bulk gap nor finite-circle faithfulness is assumed in (R9).

## Scalar-current reduction at every rank

The root-mean-square construction has an all-rank extension. It preserves norm and lowers the massless energy exactly, while retaining at least a fraction $1/r$ of any positive mass overlap. Thus Clifford entanglement can be removed from the **nonvanishing** problem at every rank; an exact equality of constrained mass minima is asserted only when $r=1$.

For a positive neutral amplitude $P$, set

$$
\rho=P^2,\qquad
X=\left[(\operatorname{id}\otimes\tau)(\rho)\right]^{1/2},
\qquad \widehat P=X\otimes I.
\tag{G1}
$$

The conditional expectation $\mathbb E$ in (I1) obeys $\widehat P=\sqrt{\mathbb E(\rho)}$. The finite automorphism twirl proves square-root affinity contraction directly: for positive Hilbert–Schmidt $P_1,P_2$, joint concavity (R2) and invariance of the trace pairing under each twirl automorphism give

$$
\operatorname{Tr}_{\tau}
\sqrt{\mathbb E(P_1^2)}\sqrt{\mathbb E(P_2^2)}
\geq\operatorname{Tr}_{\tau}P_1P_2.
$$

Here $\operatorname{Tr}_{\tau}=\operatorname{Tr}\otimes\tau$. The squared norms are preserved by $\mathbb E$, so

$$
\left\|\sqrt{\mathbb E(P_1^2)}-
\sqrt{\mathbb E(P_2^2)}\right\|_2^2
\leq\|P_1-P_2\|_2^2.
\tag{G2}
$$

Applying (G2) to current-conjugation orbits and radial difference quotients gives the same domain-preserving current and radial inequalities as (R6)–(R7). Every anticommutator term is unchanged, because $\mathbb E$ leaves the current marginal $\operatorname{Tr}_{\mathrm{Cl}}P^2$ unchanged. It is equivariant under the Coxeter action and all gauge transitions. The same closed-form passage therefore proves

$$
\boxed{
\|\widehat P\|=\|P\|,
\qquad h_L[\widehat P]\leq h_L[P],
\qquad \widehat P=X\otimes I\in\mathcal H_0.
}
\tag{G3}
$$

This improves the energy/probability estimate (I3) for the present purpose: no probability loss and no enlarged excess-energy constraint are needed.

To compare mass responses, write $Y_i=Y_{i,\nu}$ for one mode, and put

$$
\sigma_i=(I\otimes c_i)\,\alpha(\rho)\,(I\otimes c_i).
$$

Since $c_i$ is a Hermitian unitary and $\tau$ is invariant under conjugation and grading,

$$
\mathbb E(\sigma_i)=\mathbb E(\rho)=X^2\otimes I.
$$

Lieb joint concavity, applied to the simultaneous Clifford twirl of $(\rho,\sigma_i)$ with fixed current operator $Y_i\otimes I$, yields

$$
\begin{aligned}
\Gamma_i(P)
&:=\operatorname{Tr}_{\tau}
P(Y_i\otimes c_i)\alpha(P)(Y_i^\dagger\otimes c_i)\\
&=\operatorname{Tr}_{\tau}
\rho^{1/2}(Y_i\otimes I)\sigma_i^{1/2}(Y_i^\dagger\otimes I)\\
&\leq\operatorname{Tr}XY_iXY_i^\dagger.
\end{aligned}
\tag{G4}
$$

The summands before twirling all have the same value, since the twirl acts only on Clifford factors and preserves the trace. Each $\Gamma_i(P)$ is a squared Hilbert–Schmidt norm and is nonnegative.

With $\gamma_Q(P)=-m_Q[P]\geq0$, the exact mass map and the triangle/Cauchy inequality for its $r$ intertwiner components give

$$
\begin{aligned}
\gamma_Q(P)
&=\frac12\int J(h)\,dh\sum_\nu\eta_{Q,\nu}
\left\|\sum_{i=1}^r
P^{1/2}(Y_{i,\nu}\otimes c_i)\alpha(P)^{1/2}\right\|_2^2\\
&\leq\frac r2\int J(h)\,dh\sum_{\nu,i}
\eta_{Q,\nu}\Gamma_{i,\nu}(P)\\
&\leq r\,\gamma_Q(X\otimes I).
\end{aligned}
\tag{G5}
$$

Thus

$$
\boxed{
-m_Q[X\otimes I]\geq\frac{-m_Q[P]}{N-1},
\qquad h_L[X\otimes I]\leq h_L[P].
}
\tag{G6}
$$

For $N=2$, the factor is one, recovering the exact minimizing reduction (R9). At larger rank the triangle step need not be equality; the result is sufficient for nonvanishing rather than for identifying the coefficient or its sine ratios.

Let $C_{0,L}^Q(\delta)$ be the supremum of $-m_Q[P]/L$ over normalized positive neutral amplitudes with $h_L[P]\leq\delta L$, and let $C_{\mathrm{sc},L}^Q(\delta)$ restrict this supremum to $X\otimes I$. Equations (G3)–(G6) and the inclusion of the restricted class give

$$
0\leq C_{\mathrm{sc},L}^Q(\delta)
\leq C_{0,L}^Q(\delta)
\leq (N-1)C_{\mathrm{sc},L}^Q(\delta).
\tag{G7}
$$

Take the ordered tangent limits, using $\limsup_L$ for these suprema, and then remove the physical band. The two-modulus reduction identifies the unrestricted neutral tangent minimum with its positive-amplitude minimum; its harmless factor two in the excess-density constraint disappears as $\delta\downarrow0$. Consequently, if $C_{\mathrm{sc}}$ denotes the resulting scalar-current supremum,

$$
\boxed{
C_{\mathrm{sc}}\leq-\mu_0\leq(N-1)C_{\mathrm{sc}}.
}
\tag{G8}
$$

The actual bulk neutral nonvanishing problem is therefore equivalent to obtaining one nonzero extensive current Gram pairing in a scalar positive current tangent family. Multiplicity entanglement, Clifford corner selection and the choice of physical branch no longer obscure this specific target. The current Gram lower bound itself remains to be proved.
## A universal oscillator-parity bridge in the SU(2) current model

There is a model-specific support penalty beyond the thermal family of [current-gluing-response.md](current-gluing-response.md). The following result concerns its **frozen-holonomy SU(2) current Hamiltonian**, with the global color-singlet constraint and the same common scalar convention. It does not yet supply an admissible bridge through the dynamical holonomy walls of the specified gauge Hamiltonian.

Let $F_n^a$ be the Ramond CAR modes, $\{F_n^a,F_m^b\}=\delta^{ab}\delta_{n,-m}$, and let $\Pi=(-1)^{\mathcal N_{\mathrm{osc}}}$ count all nonzero oscillators. The part of the affine current odd under $\Pi$ is

$$
B_n^a=-i\epsilon^{abc}F_0^bF_n^c,\qquad n>0.
\tag{P1}
$$

It is a bounded operator, with bounds independent of $n,L$. The remaining current terms are even. In an irreducible zero-mode representation, write $F_0^a=\sigma^a/\sqrt2$ with the oscillator Klein factor understood. Let

$$
\mathsf j_n^a=-i\epsilon^{abc}F_{-n}^bF_n^c
$$

be the spin-one color generator of the three complex oscillators at mode $n$. Direct CAR expansion gives

$$
\boxed{
\mathsf C_n:=\sum_a\left(B_n^{a\dagger}B_n^a+B_n^aB_n^{a\dagger}\right)
=3I-\sigma\cdot\mathsf j_n\geq2I.
}
\tag{P2}
$$

The oscillator sectors with occupation zero or three carry spin zero; those with occupation one or two carry spin one. Coupling the latter to the zero-mode spin $1/2$ gives eigenvalues $1,-2$ for $\sigma\cdot\mathsf j_n$, so the eigenvalues of $\mathsf C_n$ are $3,2,5$. This is a finite CAR identity, not a lattice spectral calculation.

For a positive normalized $X$ supported in one oscillator-parity block, $X=p_\pm Xp_\pm$ with $p_\pm=(I\pm\Pi)/2$, the two terms of $[B_n^a,X]$ occupy opposite off-diagonal blocks. Hence

$$
\boxed{
\sum_a\|[B_n^a,X]\|_2^2
=\operatorname{Tr}X^2\mathsf C_n\geq2.
}
\tag{P3}
$$

This strengthens the earlier thermal calculation: the zero-mode bridge cannot be removed by a different state within the same exact oscillator-parity support.

A lower bound on a raw positive current term alone would not establish a ground-energy penalty, because the ground itself has positive terms and a common scalar subtraction. A coherent variational comparison supplies the missing comparison within this current model. Define the completely positive bridge

$$
\mathcal B_n(X)=\sum_a\left(
B_n^aXB_n^{a\dagger}+B_n^{a\dagger}XB_n^a\right).
\tag{P4}
$$

It is positive, lies in the opposite diagonal oscillator-parity block, and is globally color covariant. Consequently it preserves the color-singlet current-vector condition. There is a uniform Hilbert–Schmidt lower bound

$$
\boxed{\|\mathcal B_n(X)\|_2\geq\frac18\|X\|_2\qquad(X\geq0).}
\tag{P5}
$$

Here is a dimension-explicit proof. The zero spin and the three complex mode-$n$ oscillators form a factor of dimension $D=2\cdot2^3=16$. A common parity unitary on the remaining oscillators can be pulled out of (P4); it does not change positivity or the input norm. On the finite factor, (P2) and cyclicity of its partial trace give

$$
\operatorname{Tr}_D\mathcal B_n(X)\geq2\operatorname{Tr}_D X.
$$

For a positive operator $T$ on this finite factor and an arbitrary auxiliary Hilbert space,

$$
\|\operatorname{Tr}_D T\|_2\geq D^{-1/2}\|T\|_2,
\qquad
\|\operatorname{Tr}_D T\|_2\leq D^{1/2}\|T\|_2.
$$

The lower bound follows from positivity and finite unitary twirling, or from the positive block-matrix Cauchy inequality; the upper bound is ordinary Hilbert–Schmidt Cauchy–Schwarz. Applying the upper bound to the output, operator-order monotonicity to its positive partial trace, and the lower bound to the input proves $\|\mathcal B_nX\|_2\geq(2/D)\|X\|_2$.

Fix $n=1$ and normalize $Y=\mathcal B_1(X)/\|\mathcal B_1(X)\|_2$. Then $X,Y\geq0$, $\langle X,Y\rangle=0$, and both are color singlets. In the current normalization

$$
H_C^{\mathrm{fr}}
=\frac{g^2L}{4\pi^2}\sum_{m>0}\frac{Q_{-m}\cdot Q_m}{m^2}
+\text{common scalar},
$$

the off-diagonal matrix element of the full current form obeys

$$
\boxed{
\langle Y,H_{0,L}^{\mathrm{fr}}X\rangle
\leq-\frac{g^2L}{4\pi^2}\|\mathcal B_1(X)\|_2
\leq-\frac{g^2L}{32\pi^2}.
}
\tag{P6}
$$

Indeed, every one-chiral anticommutator term has zero matrix element between positive operators with orthogonal supports. The same is true of the free term and common scalar. In each completely positive current jump, the even-current part stays in the original diagonal parity block, the mixed parts are off-diagonal, and the odd-current part contributes $\mathcal B_m(X)$ in the opposite block. Its pairing with $Y$ is nonnegative. Keeping only $m=1$ therefore gives (P6). This comparison is made before removing the current cutoff; the convergent form limit retains the inequality and the scalar cancels exactly.

The bridge has a uniform energy-density bound on bounded-density inputs. To make the input explicit, let $\mathcal R_g^{\mathrm{fr}}$ be the fixed-$g$ comparison form consisting of the smooth-reference free energy and the retained positive current modes through a fixed physical scale. The current-tail estimates give extensive stability and an upper form bound in terms of this same reference. For (P4),

$$
\mathcal R_g^{\mathrm{fr}}[\mathcal B_1X]
\leq C\left(\mathcal R_g^{\mathrm{fr}}[X]+g^2L\|X\|_2^2\right).
\tag{P7}
$$

The free part follows because (P1) changes only the zero and mode-one CAR coordinates, whose smooth-reference energies are $O(g)$ for $L\geq g^{-1}$. For the positive current part, the affine Ward relation gives $[J_m^a,F_n^b]=i\epsilon^{abc}F_{m+n}^c$, so $[J_m,B_1]$ is a sum of a fixed number of bounded fermion bilinears, uniformly in $m,L$. Expanding $[J_m,\mathcal B_1(X)]$ therefore bounds its norm by $C\|[J_m,X]\|_2+C\|X\|_2$. The electric sum of the second terms is bounded by $Cg^2L\sum_{m>0}m^{-2}$. The hard renormalized tail is handled by the same fixed-reference current estimate as for the input; no divergent raw vacuum energy is inserted into (P7). The lower norm bound (P5) makes normalization of $Y$ harmless.

Let $E_*^{\mathrm{fr}}(L)$ be the ground energy of this current model and $h_L^{\mathrm{fr}}=H_{0,L}^{\mathrm{fr}}-E_*^{\mathrm{fr}}(L)$. For normalized inputs with $h_L^{\mathrm{fr}}[X]\leq g^2L$, extensive stability, the thermal trial upper bound and (P5)–(P7) give

$$
h_L^{\mathrm{fr}}[Y]\leq C_*g^2L
\tag{P8}
$$

with a finite $C_*$ independent of $L\geq g^{-1}$. Set $a=1/(32\pi^2)$. Positivity of $h_L^{\mathrm{fr}}$ on the normalized positive trial vector $(X+tY)/\sqrt{1+t^2}$ gives

$$
0\leq h_L^{\mathrm{fr}}[X]+C_*t^2g^2L-2atg^2L.
$$

Choosing one fixed sufficiently small $t>0$ yields a constant $\varepsilon_*>0$ such that

$$
\boxed{
h_L^{\mathrm{fr}}[X]\geq\varepsilon_*g^2L
\quad\text{for every normalized positive }X
\text{ supported in one oscillator-parity block.}
}
\tag{P9}
$$

Inputs whose excess already exceeds $g^2L$ satisfy (P9) after decreasing $\varepsilon_*$ if needed. Thus **exact oscillator-parity support cannot be a tangent family in this current model**, irrespective of its thermal or nonthermal shape. The proof uses a variational coupling of two support blocks, not a spectral-gap assumption.

Two extensions remain essential before this could establish bulk nonvanishing for the specified Hamiltonian. First, the zero-plus-mode-one bridge must be replaced by a globally admissible map through the holonomy, Weyl-wall and calibrated center transitions. Its color covariance at trivial holonomy is insufficient for that task. Second, a vanishing extensive single-fermion Gram pairing does not imply exact oscillator-parity support. It is a density-level compression condition and can permit more general supports or a parity cutoff that depends on $L$. The constants from a fixed finite-mode bridge do not establish stability under those limits. In particular, moving the parity boundary to a growing set of low modes requires controlling the exchange-current terms at that moving boundary, not simply reusing (P9).

The new conclusion is therefore a universal exclusion of one concrete support mechanism in the actual affine current Hamiltonian. The complete gauge-theory saturation alternative (12) is not yet excluded.

## Ward and spectral boundary

A singlet PCAC argument is unavailable for one adjoint Majorana. The singlet vector and axial currents both vanish identically; see [Lenz–Shifman–Thies, Eq. (4)](https://arxiv.org/html/hep-th/9412113). The same source's full SU(2) colored axial equation, Eq. (141), retains a covariant-current contribution after spatial integration. Its small-circle Abelian anomaly equation cannot be used after dropping that term in the bulk theory.

The massless chiral sign makes the current and electric field even and the mass bilinear odd. A colored axial identity with a pseudoscalar insertion can produce a mass contact term, but also retains mixed odd correlators and gauge-transport terms. It has no positive, state-independent inhomogeneous mass expectation. Thus vanishing of the odd expectation is consistent with that identity until an additional dynamical correlator estimate is supplied.

The local ground theorem does justify positive spectral measures for the bounded physical-band tests. If $K\geq0$ is the ground-representation time generator and $B_Q=B_Q^\dagger$ is time smoothed sufficiently for the following form expectation, then

$$
\langle B_Q\Omega,e^{-tK}B_Q\Omega\rangle
=\int_{[0,\infty)}e^{-tE}\,d\mu_Q(E),
\qquad d\mu_Q\geq0,
$$

$$
\omega([B_Q,[K,B_Q]])=2\int E\,d\mu_Q(E).
\tag{W1}
$$

The energy-weighted moment does not see the zero-energy atom. A positive such moment can be entirely carried by excited states and is compatible with saturation of the vacuum response. A useful further Ward or sum-rule argument must compare an unweighted physical-band overlap with its positive-energy contribution, or supply the extensive support penalty still missing after (G8). Merely obtaining another positive energy moment does not establish the required mass projection.
