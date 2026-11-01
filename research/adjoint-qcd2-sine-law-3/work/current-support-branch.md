# A full-current heat branch and the chiral support

Status: an actual smooth current packet can be removed from the completely positive jump part with a coefficient independent of circumference. The resulting no-jump branch has uniform vacuum overlap, approaches the original ground uniformly as its time tends to zero, and has bounded excess energy. A bounded jump operator is unnecessary; the accepted local current second moment suffices. A separate standard-form lemma specifies the support consequence of a compatible infinite-volume removed-jump form. For an unbounded current it is stated at the vector-domain level; strong reduction requires an additional domain argument. The global heat-form identification has not been established by bounded canonical-pair convergence alone. No positive mass coefficient is claimed.

The subsequent [current-loop defect comparison](current-loop-defect.md) provides a variational alternative to the global heat-form passage. Its actual local refresh cost and residual electric form are controlled; that route instead needs a nonzero square-root support-opening coefficient in the canonical state.

The new [canonical primary realization](canonical-primary-realization.md) is the starting point. If the neutral bulk mass minimum vanished, every compact primary packet of every admitted neutral tangent lift would satisfy the exact support equation

$$
p_\varphi U p_\varphi=0.
\tag{1}
$$

Here the support is taken in the common coefficient linking representation, or in its universal standard form. It is not a support projection of an assumed trace-class infinite-volume density. The full bounded canonical chiral joining is available through that construction. The question below concerns its actual current and gauge dynamics.

## A removable packet of the actual current

Let \(f\) be a real smooth compactly supported profile of fixed physical width, with \(\int f=0\). Use the full current packet \(S_f^a(h)\), parallel transported to its anchor, as in [current-ground-restriction.md](current-ground-restriction.md). It is not a finite-CAR compression of that current. On a constant-Cartan chart its root components have coefficients

$$
v_{n,\alpha}(h)=L^{-1}\widehat f(p_{n,\alpha}(h)),
\qquad
p_{n,\alpha}(h)=\frac{2\pi n+\alpha(h)}L.
\tag{2}
$$

Resolve conjugate roots and modes into Hermitian directions. The corresponding electric jump covariance has diagonal coefficient \(c_Eg^2/(Lp^2)\), where \(c_E>0\) records the fixed pair convention. The elementary rank-one criterion gives

$$
\kappa_f vv^*\leq W
\quad\Longleftarrow\quad
\frac{\kappa_f}{c_Eg^2L}
\sum_{n,\alpha}p_{n,\alpha}^2
|\widehat f(p_{n,\alpha})|^2\leq1.
\tag{3}
$$

The shifted Schwartz sums divided by \(L\) are bounded uniformly for \(L\) above the fixed packet width and for the closed alcove. Choose \(\kappa_f>0\), independent of \(L\), so that the left side of (3) is at most one half, including the finite color multiplicity. The zero-mean condition eliminates the covariantly constant Cartan direction; at a soft root crossing it also makes the packet coefficient vanish. No inverse wall distance is introduced.

Consequently the actual jump part contains the completely positive map

$$
\boxed{\qquad
\Phi_{f,L}(X)=\kappa_f\sum_a S_f^a(h)X S_f^a(h)^*.
\qquad}
\tag{4}
$$

The common-anchor color sum preserves the residual constraint and the gauge transitions. The coefficient comparison is made before taking the current cutoff away and is uniform in the holonomy. Thus the remainder jump covariance is positive and retains a fixed fraction of the original covariance. This uses a linear combination of the actual full current Kraus directions. The obstruction to extracting an arbitrary compressed finite-CAR current, discussed in [gram-rigidity.md](../../adjoint-qcd2-sine-law-2/work/gram-rigidity.md), does not apply to (4).

## Fixed-circle form and cone comparison

Put

$$
K_{f,L}=H_{\mathrm{cur},L}+\Phi_{f,L}.
\tag{5}
$$

The plus sign removes (4) from the negative jump part of the current Hamiltonian. The one-chiral terms, radial connection, mean-electric contribution and common scalar are unchanged. At fixed \(L\), this has the same closed form domain as the original Hamiltonian. Indeed, the local current-energy estimate bounds the left and right packet squares on the original form domain. Alternatively, write the change as removal of the packet commutator square followed by addition of its positive one-chiral anticommutator. Equation (3) leaves comparable electric covariance, and the packet anticommutator is controlled by the smooth-current Sugawara form bound. The inherited interior closure and wall core apply to the same gauge-covariant fields.

The construction of [current-cone.md](../../adjoint-qcd2-sine-law-2/work/current-cone.md) therefore applies with the residual jump covariance. Finite core approximants first give the cone comparison; their common closed-form limits preserve it:

$$
0\leq_{\mathscr P}e^{-tK_{f,L}}
\leq_{\mathscr P}e^{-tH_{\mathrm{cur},L}},
\qquad t\geq0.
\tag{6}
$$

Only the removal of a genuine packet jump is used here. Spectral truncations of the packet are permissible for the form passage, but are not separately declared removable physical jump directions.

## Uniform overlap without a bounded jump norm

Let \(X_L\) be the normalized exact positive current ground and \(E_*(L)\) its energy. Define

$$
m_{f,L}=\langle X_L,\Phi_{f,L}X_L\rangle
=\kappa_f\sum_a\operatorname{Tr}
\bigl(X_LS_f^aX_LS_f^a\bigr).
\tag{7}
$$

The trace includes the holonomy integral, and real packet components are used in the last expression. Positivity and the arithmetic-geometric mean bound give

$$
0\leq m_{f,L}
\leq\kappa_f\sum_a\operatorname{Tr}
\bigl(X_L^2(S_f^a)^2\bigr)
\leq C_{N,g,f}.
\tag{8}
$$

The last inequality is the accepted uniform fixed-width current second-moment bound used in current-ground-restriction.md. No fourth current moment or norm bound on \(\Phi_{f,L}\) enters (8).

Set

$$
Y_{L,t}=e^{-t(K_{f,L}-E_*(L))}X_L.
\tag{9}
$$

Equation (6) and the ground equation give \(0\leq Y_{L,t}\leq X_L\). Jensen's inequality for the spectral measure of \(K_{f,L}-E_*(L)\) in \(X_L\) then gives

$$
\boxed{\quad
\langle X_L,Y_{L,t}\rangle\geq e^{-tm_{f,L}}
\geq e^{-tC_{N,g,f}},
\qquad
e^{-tC_{N,g,f}}\leq\|Y_{L,t}\|\leq1.
\quad}
\tag{10}
$$

In particular,

$$
\boxed{\qquad
\|X_L-Y_{L,t}\|^2
\leq2\bigl(1-e^{-tC_{N,g,f}}\bigr).
\qquad}
\tag{11}
$$

The branch does not suffer a bulk exponential normalization loss. Its time-zero continuity is uniform in circumference. These conclusions strengthen the bounded-jump estimate in gram-rigidity.md: an unbounded full packet is allowed because its expectation in the actual ground is uniformly finite.

There is also an energy estimate. The normalized spectral mean of \(K_{f,L}-E_*(L)\) decreases under its own heat evolution, from the initial value \(m_{f,L}\). For a positive amplitude \(Y\), \(\langle Y,\Phi_{f,L}Y\rangle\geq0\). Thus

$$
\boxed{\qquad
h_L\!\left[\frac{Y_{L,t}}{\|Y_{L,t}\|}\right]
\leq m_{f,L}\leq C_{N,g,f},
\qquad h_L=H_{\mathrm{cur},L}-E_*(L).
\qquad}
\tag{12}
$$

The local branch has bounded excess, although its unaveraged local limit need not itself be a ground state. Its cone domination is stronger for the present support question: for every bounded local primary \(U\),

$$
\Gamma_{Y_{L,t}}(U)\leq\Gamma_{X_L}(U).
\tag{13}
$$

This is an order comparison at the packet location; it does not require translating the branch and diluting its local effect.

## The precise standard-form support criterion

Here is a qualitative route from an actual removed-jump form to a current-support constraint. Let \((M,\mathcal H,\mathcal J,\mathcal P)\) be the canonical standard form of the chiral coefficient representation, let \(\xi\in\mathcal P\) represent the lifted state, and let \(p\in M\) be its support. Suppose the actual physical ground form has a self-adjoint generator \(H\geq0\) on this realization, with \(H\xi=0\), and \(e^{-tH}\mathcal P\subset\mathcal P\). Suppose further that removal of an actual current direction produces a closed form on the same domain,

$$
q_{H'}=q_H+\kappa\,\mathfrak c_S,
\qquad
\mathfrak c_S(\eta,\zeta)
=\langle\eta,S\mathcal J S\mathcal J\zeta\rangle,
\quad \kappa>0,
\tag{14}
$$

whose semigroup also preserves \(\mathcal P\). For an unbounded current, (14) means its closed congruence form, including the monotone positive-weight passage on the support faces; it does not assume an everywhere-defined product of four operators.

The cone face orthogonal to \(\xi\) is the face supported in \(1-p\). It is invariant under \(e^{-tH}\): for a positive \(\eta\) in this face,

$$
\langle\xi,e^{-tH}\eta\rangle
=\langle e^{-tH}\xi,\eta\rangle=0.
\tag{15}
$$

Heat regularization therefore supplies form-domain positive tests inside that face. Positivity of the \(H'\) semigroup implies the usual off-diagonal form sign for two orthogonal positive vectors. Since the ground form vanishes against \(\xi\),

$$
0\geq q_{H'}(\xi,\eta)
=\kappa\,\mathfrak c_S(\xi,\eta)\geq0.
\tag{16}
$$

Hence every such current congruence pairing is zero. For bounded \(S\), support calculus immediately gives \((1-p)Sp=0\), and the adjoint direction gives strong reduction. For the unbounded actual current, the closed positive-weight passage gives the vector-domain conclusion

$$
\boxed{\qquad (1-p)S\xi=0.\qquad}
\tag{17}
$$

The useful new point is the required input: a compatible removed-jump form is enough for (17). No uniform excitation gap, inverse density, or finite-circle irreducibility is needed. Promoting (17) to strong reduction of \(e^{isS}\) additionally requires an invariant operator core or another domain-invariance theorem; a dense support subspace alone is insufficient.

The finite-circle results (3)–(12) supply genuine packet removal, uniform ground overlap and a bounded excess. They do not yet identify the resulting gauge-radial heat forms with (14) in the infinite canonical representation. Full bounded chiral-pair convergence identifies the marginal standard form and its current moments; it does not by itself identify off-diagonal quantum gauge kernels or prove common-domain convergence for the perturbed physical generators. That is the remaining dynamical passage in this route.

## What central current support would leave

If a physically admissible chiral Haar canonicalization has made the state invariant under the finite-index current expectation, the complete index inequality puts its support \(p\) in the current bidual. If the strong unitary reduction beyond (17) were then established for a generating full packet family, \(p\) would be central there. A primary code would consequently have to move between distinct global current folia, rather than between unexplained vectors inside one irreducible fixed-circle module. Finite-circle affine irreducibility does not exclude that thermodynamic alternative, and the vector statement (17) alone does not establish this centrality.

There is a precise sufficient charge-normality theorem, but its extra hypothesis is dynamical. [Longo, Theorem 3.7](https://arxiv.org/html/math/0003082v1#S3.SS2) proves normal extension of finite-dimensional translation-covariant localized sectors in a translation-KMS representation satisfying essential half-line duality. The proof uses thermal completion and modular dilation; Lemma 3.8 supplies half-line normality before the substantive global step. [Camassa–Longo–Tanimoto–Weiner, Theorem 4.10 and Section 2.8](https://arxiv.org/pdf/1101.2865) identify the translation-KMS state of a completely rational net with its geometric thermal state and the associated half-line realization. In its factorial folium the normal unital sector endomorphism is faithful, giving sector absorption in the sense of quasi-equivalence.

The present chiral marginal has not been proved translation-KMS or to possess that modular geometry. Local normality, translation invariance and faithfulness in its own current folium do not supply those hypotheses. The cited result therefore specifies a possible additional bridge; it is not an inferred property of the QCD2 ground, nor by itself an identification of a particular physical primary matrix element.
