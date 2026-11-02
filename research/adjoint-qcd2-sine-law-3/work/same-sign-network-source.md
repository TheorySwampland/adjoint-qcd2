# Same-sign defect network and source representation

Date: 2026-11-01. Status: a free-matter state-space and full-field identification for same-sign alpha-induced defects, using the actual fermion extension algebra and the standard spin RCFT sewing construction. It identifies their temporal representation and horizontal closure, including reducing full-junction projectors. It is stronger than an equality of current characters. It does not by itself integrate a smooth gauge background, remove a rough gauge cutoff, or prove the interacting quarter-turn identity.

## Actual extension and sewing input

Let \(\mathcal C=\operatorname{Rep}(\mathrm{SU}(N)_N)\), and let \(F\in\mathcal C\boxtimes\mathrm{sVect}\) be the full adjoint free-fermion extension algebra. The multiplication is its actual chiral OPE multiplication. One concrete construction starts with the already used stabilized vacuum Q-system in \(\operatorname{Rep}(\mathrm{SU}(N)_N)\boxtimes\langle\psi_{\mathrm{Ising}}\rangle\) and transports its \(1/\psi\) branches to even/odd super-vector spaces. The pivotal discrepancy gives the parity Nakayama automorphism \(N_F\), with \(N_F^2=1\). The spin construction and corner normalization are detailed separately in [spin-source-sewing.md](spin-source-sewing.md).

This use of the stabilized Q-system is local and algebraic. The diagonal full bosonic \(\mathrm{Spin}(N^2)_1\) CFT is not substituted for the physical adjoint-fermion spin theory.

The primary sewing inputs are as follows.

* [Fuchs–Runkel–Schweigert, *TFT construction of RCFT correlators I*, §5.4, equations (5.61)–(5.63)](https://arxiv.org/abs/hep-th/0204148) identifies alpha induction with the two braided right actions on an induced bimodule. Its Proposition 5.7 identifies the corresponding projected bulk multiplicity spaces with bimodule Hom spaces. Its §5.10 retains defect objects and full junctions in torus amplitudes.
* [Runkel–Szegedy–Watts, *Parity and Spin CFT with boundaries and defects*, equations (5.9)–(5.12), (6.20), (6.29), and Theorems 6.9 and 6.11](https://arxiv.org/html/2210.01057v2) supplies the spin defect state spaces, transport, and gluing, with \(\mathbb Z_2\)-equivariant \(F\)-bimodules. The spin gluing idempotent and parity label are retained below.
* The RT/conformal-block transport identification is described as conjectural for general VOAs in that paper's §3.3. Here the chiral category is specifically affine \(\mathrm{SU}(N)_N\). [Andersen–Ueno, *Construction of the Witten–Reshetikhin–Turaev TQFT from conformal field theory*, Theorem 1.1](https://arxiv.org/html/1110.5027) gives its modular-functor isomorphism, compatible with labelled sewing and mapping-class transport. In the online numbering, Theorem 6.9 is only the genus-zero gluing step; the full result is Theorem 1.1, obtained from Theorems 6.10 and 7.1.
* The current VOA/net tensor identification and the actual local Q-system extension can be kept compatible, rather than identifying categories only by their fusion rings. [Gui, *Comparison of Extensions of Unitary Vertex Operator Algebras and Conformal Nets*, Theorem 6.11](https://arxiv.org/html/2505.03235v3) identifies the VOA extension net with its Q-system extension under Condition II; the stated examples include unitary WZW models and the needed tensor factors. This theorem is bosonic as stated. It applies to the stabilized local extension; the separately specified spectator descent carries that local identification to the full fermion algebra.

The scalar normalization choices in the modular-functor isomorphism are fixed by the actual unitary two-point pairings and standard cups. They are not independent phases attached to source winding operators.

## Same-sign alpha bimodule

For an even current label \(\lambda\in\mathcal C\), the two induced bimodules have underlying object \(F\otimes\lambda\), ordinary induced left action, and right actions

$$
\rho_r^+=(m_F\otimes1_\lambda)(1_F\otimes c_{\lambda,F}),
\qquad
\rho_r^-=(m_F\otimes1_\lambda)(1_F\otimes c_{F,\lambda}^{-1}).
\tag{1}
$$

Their spin equivariance is \(N_F\otimes1_\lambda\). Since \(\lambda\) is even, the ordinary unitary rigidity and tensorator maps commute with this equivariance. Thus they descend through the NS gluing projector and preserve the parity decomposition.

Under the Q-system/endomorphism correspondence, (1) is the same alpha induction used to construct the source. On a charged field \(\psi_a\), the local formula is

$$
\alpha_\lambda^\pm(\psi_a)
=\iota(c^{\mp}_{a,\lambda})\psi_a.
\tag{2}
$$

The extension property and this charged-field formula are given in [Bischoff–Del Vecchio–Giorgetti, Lemma 3.2 and its proof](https://arxiv.org/html/2107.09345v2#S3). Equation (2), not only the induced current representation, fixes the full field identification below. Reversing the orientation of the defect reverses the corresponding dual/braiding convention consistently.

## Natural temporal state-space identification

Write \(\mathcal K_X^{\mathrm{NS}}(i,j;\epsilon)\) for the NS defect multiplicity space of an equivariant \(F\)-bimodule \(X\). Choose the convention with the holomorphic label outgoing, and absorb the conventional dual of the antiholomorphic label in \(\bar V_j\). Frobenius reciprocity identifies this space with the parity-\(\epsilon\) part of

$$
\operatorname{Hom}_{F|F}
\bigl(\alpha_F^+(U_i),
X\otimes_F\alpha_F^-(U_j)\bigr),
\tag{3}
$$

with the NS spin-gluing idempotent understood. Equivalently one can use an all-incoming Hom space; the labels are then dualized. The projector formulation in Runkel–Szegedy–Watts is independent of that notation choice.

More concretely, start from a projected morphism in \(\mathcal M_{0,\epsilon}^{\mathrm{in}}\) of their equation (5.11). Curry its antiholomorphic leg with the standard cap, and extend its remaining incoming leg from \(U_i\) to \(F\otimes U_i\) using the left \(F\)-action on \(X\). The equation \(Q_0\phi=\phi\) is precisely the right \(F\)-linearity condition on this extension. Conversely, restrict a bimodule morphism along the unit of \(F\) and close the curried leg; the special Frobenius identities recover \(\phi\). These are the mutually inverse Frobenius reciprocity maps. They are the projector-level content of (3), rather than a dimension count. The additional \(\lambda\) strand below is even, so these maps commute with its transport and with the parity label.

For \(X=\alpha_F^+(\lambda)\), the standard duality adjunction gives

$$
\begin{aligned}
\mathcal K_X^{\mathrm{NS}}(i,j)
&\cong
\operatorname{Hom}_{F|F}
\bigl(\alpha_F^+(\bar\lambda\otimes U_i),
\alpha_F^-(U_j)\bigr)\\
&\cong
\bigoplus_c
\operatorname{Hom}_{\mathcal C}
(U_c,\bar\lambda\otimes U_i)
\otimes\mathcal K_F^{\mathrm{NS}}(c,j).
\end{aligned}
\tag{4}
$$

All maps in (4) are natural maps of Hom spaces built from the actual bimodule actions, tensorator, and standard evaluation. They preserve the NS projector and parity. The direct sum includes the actual branching multiplicity spaces; no multiplicity is replaced by its dimension.

Now reconstruct the finite-energy defect state space,

$$
\mathcal H_X^{\mathrm{NS,fin}}
=\bigoplus_{i,j,\epsilon}
\mathcal K_X^{\mathrm{NS}}(i,j;\epsilon)
\otimes V_i^{\mathrm{fin}}\otimes\bar V_j^{\mathrm{fin}}
\otimes K^\epsilon.
\tag{5}
$$

The finite semisimple Yoneda contraction

$$
\bigoplus_i
\operatorname{Hom}_{\mathcal C}
(U_c,\bar\lambda\otimes U_i)\otimes V_i
\cong V_{\lambda\star c}
\tag{6}
$$

turns (4) into the natural state-space identity

$$
\boxed{\qquad
\mathcal H_{\alpha_F^+(\lambda)}^{\mathrm{NS}}
\cong
(\lambda\star -)_L\,
\mathcal H_F^{\mathrm{NS}}.
\qquad}
\tag{7}
$$

Here \(\star\) means affine fusion of current modules, not the ordinary tensor product of their Hilbert spaces. Standard unitary cap normalizations make (4)–(7) isometries on each finite multiplicity space; their Hilbert completions are unitary.

For the actual free-fermion VOSA, the untwisted NS chiral module is its vacuum module, up to parity reversal. The physical full NS state space, with both total parities, is therefore

$$
\mathcal H_F^{\mathrm{NS}}
\cong\mathcal F_{\mathrm{NS},L}\widehat\otimes
\overline{\mathcal F_{\mathrm{NS},R}}.
\tag{8}
$$

The hat records the graded tensor convention. Equation (8) concerns the actual full fermion extension, not a bosonic diagonal modular invariant. Combining (7) and (8) gives

$$
\boxed{\qquad
\mathcal H_{\alpha_F^+(\lambda)}^{\mathrm{NS}}
\cong
\mathcal H_{\pi_{\mathcal F}\alpha_\lambda^+}
\widehat\otimes
\overline{\mathcal F_{\mathrm{NS},R}}.
\qquad}
\tag{9}
$$

The orientation is chosen so that \(\pi_{\mathcal F}\alpha_\lambda^+\) is the changed left representation. An opposite convention replaces \(\lambda\) by its dual and changes all orientations together.

## Full field action and junction

Equation (9) is not established solely by counting the summands of (5). To act with a left fermion, insert the corresponding actual extension multiplication tensor into (4). Moving it past the inducing \(\lambda\) strand uses the right action in (1), producing exactly the braiding factor in (2). The right fermion acts on the unchanged right factor. Currents are the subnet fields and act through the standard affine-module action. Thus (9) intertwines the represented full punctured fermion algebra, including its odd fields.

Every full bimodule junction is natural with respect to these moves. Consequently (9) intertwines its actual bounded source realization, adjoint, composition, and finite direct-sum isometries. The free Sugawara generators agree as closed operators because the unitary intertwines the complete current representation. This gives the source Hamiltonian at the free-matter level, rather than an unspecified operator with its character.

For a same-sign word, use the tensor-functor identity

$$
\alpha_F^+(\lambda_1)\otimes_F\cdots
\otimes_F\alpha_F^+(\lambda_r)
\cong\alpha_F^+(\lambda_1\star\cdots\star\lambda_r).
\tag{10}
$$

The preceding argument is natural in the inducing object. Full reducing projectors and their junction matrices therefore restrict the isomorphism (9). In particular it applies to a genuine neutral \(X^\dagger\otimes_F X\) and all its summands when \(X\) belongs to a same-sign induced system. The dagger and parity normalization are those of the spin category, as retained in spin-source-sewing.md.

A mixed object \(\alpha_F^+(\bar\lambda)\otimes_F\alpha_F^-(\lambda)\) behaves differently under the full-CFT state functor: its two signs act on opposite chiral factors. It is not identified here with the auxiliary *left-only* mixed source used to dilate the positive mass cup. Matching current counts would not justify that replacement.

## Horizontal annular closure

Close the same \(F\)-bimodule ribbon around a spatial circle using the spin evaluation and coevaluation. For the complete induced object \(X=\alpha_F^+(\lambda)\), its braided right action permits the \(\lambda\) ribbon to be moved off the \(F\) multiplication network onto the holomorphic sheet. What remains around a current branch \(a\) is the Hopf meridian. Its value is the unnormalized modular character

$$
d_\lambda(a)=\frac{S_{\lambda a}}{S_{0a}}.
$$

The other chiral sheet and every branching multiplicity coupon are untouched. Therefore the horizontal closure is the actual bounded operator

$$
\boxed{\qquad
D_{\alpha_F^+(\lambda)}
=\sum_a\frac{S_{\lambda a}}{S_{0a}}
P_{a,L}\otimes I_R.
\qquad}
\tag{11}
$$

Its vacuum value is \(d_\lambda\); division by that number would define a different normalized operation. With consistent orientation, (11) is the operator constructed independently in [current-network-rotation.md](current-network-rotation.md). Closing the conjugate gives its adjoint, and closing the same-sign product gives \(D_\lambda^\dagger D_\lambda\).

For a proper summand \(X\subset\alpha_F^+(\Lambda)\), its defining full junction projector must remain on the closed ribbon. The resulting annular operator has finite matrices on the isotypic multiplicity spaces:

$$
D_X=
\bigoplus_{a,b}
D_X^{a,b}\otimes I_{V_a}\otimes I_{\bar V_b}.
\tag{12}
$$

It is bounded because there are finitely many current branches and finite multiplicities. Equation (12) is a coupon closure, not a prescription to assign the scalar in (11) to every summand. Full junction adjoints and the spin corner maps determine its matrices and normalization.

## Free network rotation and its analytic boundary

The spin sewing theorem, with the affine modular-functor identification above, gives a common free-matter network amplitude. Cutting it through a same-sign neutral temporal defect gives (9), with its full junctions; cutting it in the exchanged direction gives (11) or (12), with the actual rotated coupons. On an NSNS torus the two cuts are ordinary traces in the corresponding spin convention. This is a network-level identification, not merely the untwisted character calculation.

Separated current insertions are ordinary affine descendants in those same conformal blocks. Their rotation identities retain the network, spin marking and any declared transition coupons. Extending these identities to a prescribed smooth background requires a convergent integrated-current construction and its common local counterterm. The categorical sewing theorem does not itself prove convergence of that background expansion.

Likewise, center-twined amplitudes must retain the actual transition data before rotation. A temporal center insertion becomes the corresponding boundary twist on the rotated cut. The finite Fourier combination defining an electric-sector projector must be taken afterward, as specified in current-network-rotation.md. Equality of untwisted amplitudes does not turn that combination into a positive projector trace automatically.

Finally, none of the cited RCFT theorems integrates the network over the rough Yang–Mills field or proves agreement of two ultraviolet transfer limits. The [weak-area continuation theorem](weak-area-continuation.md) can extend an already matched canonical trace identity; it cannot replace that remaining analytic match.
