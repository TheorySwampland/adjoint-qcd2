# Categorical Ramond mass metric

Date: 2026-11-01. Status: a derivation inside the canonical unitary conformal-embedding spin TQFT, with its standard reflected sewing convention. It does not identify the gauge theory with that TQFT. It identifies the metric of the categorical mass insertion in the same Cartan-normalized branching basis used by the physical current calculation, and gives an exact reciprocity relation for the fundamental cup column. The subsequent oriented-mass-cap.md proves nonvanishing of reflected coefficient pairs and folded connectivity; individual oriented coefficients remain unevaluated. The categorical sewing identification described below is a load-bearing input and should remain visible when this result is used.

## Algebraic input

Let \(\mathcal C=\operatorname{Rep}(\mathrm{SU}(N)_N)\), and use the canonical extension by the adjoint free fermions, including both Ramond parities. The algebraic theory in this note is the spin TQFT obtained by diagonal current gauging of that extension. Its local mass primary is the numerator fermion vector paired between the two chiralities and contracted in the denominator adjoint channel. This is the mass component used in [the imported Cardy calculation](../../adjoint-qcd2-sine-law/work/interpolation-category.md), not an independently chosen operator with the same eigenvalues.

The current branching of the full Ramond space contains only \(V_\rho\) on each chirality, with \(\rho=[1,\ldots,1]\), and leaves the multiplicity space

$$
\mathcal M\cong\bigwedge{}^*\mathbb C^{N-1}.
$$

The current-center lift acts on this space with occupation weights \(1,\ldots,N-1\). These are branching and spectral-flow facts; their [inherited derivation](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md) does not assume any infrared limit.

Write \(a=\mathrm{adj}\), and choose the actual branching tensors

$$
y_h\in\operatorname{Hom}_{\mathcal C}(\rho,\rho\otimes a),
\qquad h=1,\ldots,N-1,
$$

in the normalization inherited from the free Cartan zero modes. Thus the left fermion field has multiplicity coefficient \(\gamma_{L,h}\), and the reflected right field has coefficient \(\gamma_{R,h}\), with canonical Clifford normalization. The tensors \(y_h\) are independent. They are not assumed orthonormal in the unitary categorical Hom metric.

## Reflected current contraction

The sewing convention used here is the standard unitary one: reflecting a chiral pair of pants replaces its morphism by its adjoint; a pair of oppositely oriented current boundaries is glued with the standard evaluation and coevaluation. Under this convention the denominator part of a mass matrix element on the Ramond vacuum is the closed theta graph formed by \(y_h\) and \(y_j^\dagger\). Its value is

$$
G_{hj}=\kappa\,\frac{1}{d_\rho}
\operatorname{tr}_{\mathcal C}(y_j^\dagger y_h),
\qquad \kappa>0.
\tag{1}
$$

The positive constant \(\kappa\) depends on the common normalization of the local adjoint primary and its singlet contraction. It is independent of \(h,j\): all boundaries have the fixed labels \(\rho\) and \(a\).

Here is why this contraction is the canonical mass insertion. Before current gauging, the numerator fermion intertwiner restricted to the Ramond current module is exactly \(\sum_h y_h\otimes\gamma_{L,h}\). The right numerator intertwiner is its reflected counterpart. Diagonal gauging closes their current legs and leaves their multiplicity matrices. The chosen adjoint branch is the grade-\(1/2\) fermion branch; it occurs once in the extended vector module. Other occurrences of an adjoint current label in other extended modules do not change this choice. Thus the sewn graph is the restriction of the given mass primary, rather than a definition of a new mass operator.

No braiding is needed in this folded gluing presentation. If another pants decomposition introduces an associator or a routing braid, reflection introduces its adjoint, and unitarity cancels the pair. A relative Dehn twist would be an additional insertion and is not part of this local mass sewing. Ramond spin signs remain in the numerator Clifford pairing; the denominator current category is bosonic. The opposite chiral conformal twists cancel for the scalar mass operator. These statements are the precise sewing premise behind (1); positivity is not inferred merely from an expected sine answer.

Since \(y_j^\dagger y_h\in\operatorname{End}(\rho)=\mathbb C\), (1) is a positive-definite Gram matrix. In the real Cartan convention, fermion Hermiticity and reflected right normalization make it real symmetric. Center invariance makes it commute with the Coxeter action. Consequently the categorical Ramond mass operator is

$$
D_R=bI+i\sum_{h,j}\gamma_{L,h}G_{hj}\gamma_{R,j}
=bI+\sum_{j=1}^{N-1}g_j\left(n_j-\frac12\right),
\qquad g_j=g_{N-j}>0.
\tag{2}
$$

The scalar \(b\) is immaterial to sector differences. Equation (2) uses exactly the Cartan-normalized Clifford generators. An arbitrary center-preserving change of vacuum basis has not been used to identify it with a diagonal matrix from another calculation.

## Determination of the metric

The [imported all-rank Cardy result](../../adjoint-qcd2-sine-law/work/interpolation-category.md) gives the canonical mass sector-minimum differences

$$
\min_{\text{sector }k}D_R-\min_{\text{sector }0}D_R
=c\sin\frac{\pi k}{N},\qquad c>0,
\tag{3}
$$

with \(c=2\) in that note's normalization. Its transfer from the local vacuum algebra to the Ramond state space includes both parities, as in the [inherited spin-TQFT argument](../../adjoint-qcd2-sine-law-2/work/infrared-matching.md#periodic-spatial-spin-structure). This is an assertion about the same algebraic TQFT, not about the physical bulk limit.

Equations (2) and (3) determine every \(g_j\), without identifying the Cardy vacuum basis with the Cartan occupation basis. The empty Clifford state is the unique global minimum of (2), in sector zero. Each singleton is an admissible sector trial, so

$$
g_j\ge c\sin\frac{\pi j}{N}.
\tag{4}
$$

For a subset \(S\) with at least two elements and nonzero total charge \(k\), the chord inequality is strict:

$$
\sum_{j\in S}\sin\frac{\pi j}{N}
>\sin\frac{\pi k}{N}.
\tag{5}
$$

Indeed, equality would make the telescoping polygonal path between distinct unit-circle points a straight segment with all nonzero edges aligned. A line meets the unit circle in at most two points, so a path with two or more nonzero edges cannot have that equality. Repeated intermediate points likewise preclude equality.

Therefore a multi-occupied subset cannot realize (3), after (4). The minimum in sector \(k\ne0\) must be its singleton. Hence

$$
\boxed{\quad g_j=c\sin\frac{\pi j}{N}.\quad}
\tag{6}
$$

If \(\widehat y_j\) is a unit categorical Hom vector in the same center eigenspace and \(y_j=\tau_j\widehat y_j\), (1) consequently gives \(|\tau_j|^2\) proportional to \(\sin(\pi j/N)\). This conclusion uses the reflected sewing identity, branching Clifford linearity, and the already derived algebraic Cardy minima together. The sine eigenvalues of a different cap kernel alone would not identify this normalization.

## Fundamental cup column

Let \(E_f=\operatorname{Hom}(\rho,\rho\bar f f)\), with normalized cup vector \(e\). Compress the mixed-induction source to its \(\rho\)-isotypic part. In the notation of the source recoupling construction, its mass operator for a coefficient matrix \(K\) is

$$
M_s(K)=i\sum_{b,h,J}K_{bJ}C^{bh}\otimes\gamma_{L,h}\gamma_{R,J}.
\tag{7}
$$

This formula applies algebraically to \(K=G\) as well as to physical Gram matrices. The fundamental operation on the canonical vacuum algebra is normalized positive fusion. Its row at the neutral minimum has only the induced fundamental vacuum: \(\operatorname{Ind}_A(f)\) is simple. Thus the cup output on the canonical neutral minimum has a deterministic mass value.

This determinism is an operator statement in any Stinespring dilation. If \(D_R\Omega=u_0\Omega\) is the neutral minimum and \(u_1=r_f u_0\) is the output value, then

$$
\|(M_s(G)-u_1)V\Omega\|^2
=\langle\Omega,\Phi_f(D_R^2)\Omega\rangle-u_1^2=0.
\tag{8}
$$

Equivalently all cup-column mass leakage vanishes at the coefficient vector (6). This statement uses the canonical algebraic source and the same mass insertion, not a claim that a physical tangent cup is deterministic.

Choose complex center labels so that

$$
C^{bh}e=c_{bh}|b-h\rangle.
$$

The pair-creation component with labels \(u,v\) has coefficient proportional to

$$
g_v c_{N-v,u}-g_u c_{N-u,v}.
$$

By (6) and (8),

$$
\boxed{\quad
\sin\frac{\pi v}{N}\,c_{N-v,u}
=\sin\frac{\pi u}{N}\,c_{N-u,v}.
\quad}
\tag{9}
$$

This is a reciprocity relation, including the possibility that both sides vanish. It does not by itself prove any individual off-diagonal coefficient nonzero, and one must not divide by an unproved nonzero coefficient. The subsequent [oriented mass-cap theorem](oriented-mass-cap.md) supplies the required nonzero reflected-pair bound without evaluating individual coefficients.

There is a useful weighted-graph formulation that does not divide by an unknown coefficient. Put

$$
s_u=\sin\frac{\pi u}{N},\qquad
d_{uv}=s_vc_{N-v,u}=s_uc_{N-u,v}.
\tag{10}
$$

For arbitrary real center-compatible physical weights \(t_u=t_{N-u}\), the pair coefficient is exactly

$$
t_v c_{N-v,u}-t_u c_{N-u,v}
=d_{uv}\left(\frac{t_v}{s_v}-\frac{t_u}{s_u}\right).
\tag{11}
$$

The squared pair-leakage norm is therefore a positive graph Dirichlet form in the ratios \(t_u/s_u\), with edge weights \(|d_{uv}|^2\), up to the common Clifford normalization factor. Zero leakage makes these ratios constant on every connected component of the nonzero-edge graph. The conjugation constraint identifies \(u\) with \(N-u\). The oriented mass-cap theorem now proves that the graph after those identifications is complete, and gives a quantitative bound. Thus zero scalar-source leakage forces a single sine ray under the reflected-sewing premise used here.

## Scope

The physical mass Gram matrix remains dynamical. Equation (6) fixes the categorical pairing, not the physical current-state expectation. Equation (9) constrains the recoupling constants because those constants are shared by the two representations. It does not establish nonzero physical mass overlap, deterministic physical cup output, or exhaustion of target-sector minimizing phases.

The oriented mass-cap theorem uses the fundamental–adjoint monodromy's exact Hermitian part and a typed Yang–Baxter identity, retaining the conjugate cup phase. It proves the reflected-pair nonzero statement needed for rigidity. The separate two-fundamental cap kernel is not substituted for an individual mass coefficient. The resulting [charged-cup stationarity criterion](center-resolved-mass.md#charged-stationarity-is-the-relevant-premise) remains distinct from automatic global neutral stability and does not identify the physical Gram matrix with the categorical one.
