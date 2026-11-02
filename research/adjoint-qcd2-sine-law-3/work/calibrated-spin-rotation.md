# Calibrated spin network rotation

Status: a free-matter and smooth-background quarter-turn for the actual same-sign neutral source network, 2026-11-01; awaiting independent review. The source Hilbert space and full field action are identified by same-sign alpha-bimodule sewing, the spin corner is the transported positive source corner, and the original bounded winding implementer is retained as boundary-gluing data. The canonical vector-current contact completes the smooth-background distributional identity. This statement precedes Yang–Mills integration; matching a rough gauge amplitude to the two canonical transfers remains a separate requirement.

## Source and corner being rotated

Use the actual spin Frobenius algebra \(F\) constructed from the stabilized fermion Q-system in [spin-source-sewing.md](spin-source-sewing.md). It has \(N_F=\Gamma_F\). The two induced bimodules have underlying object \(F\otimes\lambda\), the actual braided right actions, and equivariance \(N_F\otimes1_\lambda\).

Choose a full subobject \(X\subset\alpha_F^+(\lambda)\), and put

\[
Y=X^\dagger\otimes_F X.
\tag{1}
\]

More generally one may retain a finite network of neutral same-sign words, their full reducing junctions and their spin adjoints. The state-space identification in [same-sign-network-source.md](same-sign-network-source.md) is the natural unitary

\[
\mathcal H_{\alpha_F^+(\lambda),\mathrm{NS}}
\cong
\mathcal H_{\pi_{\mathcal F}\alpha_\lambda^+}
\widehat\otimes\overline{\mathcal F_{\mathrm{NS},R}}.
\tag{2}
\]

Its construction uses the NS projected bimodule Hom spaces and Frobenius reciprocity, and intertwines the full punctured fermion algebra, all currents, and full junction matrices. It therefore identifies the temporal source itself. Same-sign tensorators and full reducing projectors restrict (2) to (1). The left-only mixed source of the mass UCP operation is not substituted for this defect object.

The horizontal insertion is the annular closure of this same bimodule. For the complete induced object it is

\[
D_{\alpha_F^+(\lambda)}
=\sum_a\frac{S_{\lambda a}}{S_{0a}}P_{a,L}\otimes1_R.
\tag{3}
\]

A proper subobject retains its annular coupon matrix on every finite current branching multiplicity. Thus its horizontal operator \(D_X\) is bounded, but need not be scalar on a repeated current branch. Closing the conjugate and composing the actual ribbons gives \(D_Y=D_X^\dagger D_X\) in the fixed unitary spin convention.

The corner maps are the balanced relative maps obtained from

\[
\operatorname{ev}'_X
=\operatorname{ev}_X(1\otimes N_X^{-1}),
\qquad
\operatorname{coev}'_X
=(N_X\otimes1)\operatorname{coev}_X.
\tag{4}
\]

The other orientation uses the corresponding right duality. The parity discrepancy of the spectator-to-super-vector-space equivalence is cancelled by \(N_X\), so these are the original positive statistical cups and caps. In particular their normalization is not adjusted after rotation. For NSNS gluing the Nakayama insertion converts the categorical supertrace to the ordinary Hilbert trace. The physical parity-shift identity line contributes \(+1\) on NS; consequently the q-type identity pair contributes two ordinary identity traces, while the m-type contribution is one.

The geometric input is [Runkel–Szegedy–Watts, Theorems 6.9 and 6.11](https://arxiv.org/html/2210.01057v2#S6), together with the affine conformal-block/RT modular-functor identification of [Andersen–Ueno, Theorem 1.1](https://arxiv.org/html/1110.5027v2#S1). The latter fills the general VOA modular-functor qualification in the former specifically for \(\mathrm{SU}(N)_N\). These are ultraviolet conformal sewing results; no infrared topological theory is assumed.

## Bounded insertion on a sewing collar

The winding transition is an actual bounded full-field operator, not just a current character. The free sewing identity extends to such operators by normality, with its local sewing collar retained.

Let \(I\) be a proper field interval away from the source puncture and the finitely many junctions. Cut out a collar containing that interval, and retain its parametrized spin boundary while changing the outer transfer cut. The full-field unitary (2) identifies the two represented local field algebras on this boundary. Transporting the boundary and its spin frame gives a normal star isomorphism of these algebras. In particular, the adjoint is transported with the boundary reflection; this is not an analytic continuation of a fixed-time bounded operator while holding the old adjoint convention fixed.

Choose the auxiliary cuts so that each operator at this boundary has positive heat buffers in the two transfer descriptions. Fixed positive buffers are allowed by ordinary subdivision; adjacent bounded coupons can first be composed. In either description a network functional has the form

\[
a\longmapsto\operatorname{Tr}(A\,\pi_I(a)\,B),
\qquad BA\in\mathcal S_1,
\tag{5}
\]

or its finite multilinear version. It is bounded and normal in the local operator argument. For smooth background evolutions the same statement follows from their trace-class construction in [smooth-current-background.md](smooth-current-background.md). With several insertions, joint strong-* convergence on bounded sets follows by telescoping the finite product and applying trace-class continuity.

The conformal-block identity first applies to finite field insertions. Smearing the free fermions on the collar gives bounded CAR generators. Keeping the heat buffers and their operator ordering transfers that identity to their finite star algebra. Its represented strong closure is the local full fermion algebra. Kaplansky approximation consequently extends the sewing identity to every bounded operator in that algebra: choose uniformly bounded strong-* approximants and apply (5) on both sides, using the same transported boundary algebra.

This argument does not assert that an arbitrary local von Neumann algebra element is a norm limit of VOA fields. It also does not replace the rotated collar by an unspecified point insertion. The actual boundary action, its normal source representation, and its spin corner are retained throughout. A convenient independent analytic model for the free collars is [Tener's free-fermion Segal CFT, Theorem 4.5 and Corollary 4.6](https://arxiv.org/abs/1608.02095), which supplies trace-class spin sewing; the noninvertible source labels and their full-field action are supplied by (2), rather than by the ordinary free collar theorem alone.

## Actual center lift

Let \(\epsilon=N-1\pmod2\). In a retained proper interval the calibrated chiral normalizers and the actual even vector winding obey

\[
u_J=W_\gamma\Gamma^\epsilon,
\qquad
W_{\mathrm{vec}}=\kappa(-1)^\epsilon u_Lu_R,
\qquad
\mathsf C=\mathsf T_z W_{\mathrm{vec}}.
\tag{6}
\]

The scalar \(\kappa\), the orientation, and the coroot relation are those of the original gauge realization in [sine-structure.md](sine-structure.md) and [interval-gauge.md](interval-gauge.md). The source represents the same bounded field element \(W_{\mathrm{vec}}\). The operator \(\mathsf T_z\) is the actual gauge-coordinate transition and is not a second independent flux factor.

Write \(\mathcal U_X\) for the source identification (2). It intertwines the full local CAR fields and their adjoints. Both source representations are normal on a proper interval, so normal extension gives

\[
\mathcal U_X\pi_{\mathrm s}(W_{\mathrm{vec}})
=\pi_{\mathrm{sew}}(W_{\mathrm{vec}})\mathcal U_X.
\tag{7}
\]

The same statement holds for parity and every full local junction. Periodic vector SU(N) transformations agree because their current generators and genuine integrated group law agree. The geometric pullback \(\mathsf T_z\) in (6) is unchanged by the fiberwise identification. Therefore (7) identifies the full nonliftable transition, including its prescribed \(N\)-th-power coroot relation. There is no remaining character by which to rephase the sewn source.

For a center-twined surface, keep (6) as boundary-gluing data. The matter factor is admitted by the normal extension (5); the gauge factor changes the transition function on that same cut. Rotate the entire boundary collar, its spin framing, and that transition. This produces the rotated twisted boundary condition. No abstract simple-current line is assigned in place of \(W_{\mathrm{vec}}\), and no matching of untwisted characters is needed to determine its lift.

This prescription also avoids deforming a nontrivial PSU(N) bundle class into the trivial class. On a cut cylinder one may retain its fixed transition and expand the smooth connection on the cylinder. The reference is the free field amplitude with that actual gluing operator; it need not be a globally zero connection on the glued bundle. Current insertions at the gluing collar obey the actual affine gauge-transformation identity of (6), including its inhomogeneous level term. They are not treated as collisions with a current-transparent defect coupon.

In particular, the physical sector amplitude must remain

\[
\frac1N\sum_{r=0}^{N-1}\zeta^{-qr}
\mathcal Z[\mathsf C^r]
\quad\longmapsto\quad
\frac1N\sum_{r=0}^{N-1}\zeta^{-qr}
\mathcal Z^{\mathrm{rot}}[\operatorname{Rot}(\mathsf C^r)].
\tag{8}
\]

The rotated finite sum is not silently identified with an ordinary projector trace in one untwisted temporal Hilbert space.

## Vector-current contact

At separated points, the affine current insertions are descendants in the same sewn conformal blocks, so they obey the free network rotation identity. Their canonical time-ordered extension has a quadratic contact which must also be rotated.

Use a fixed local orthonormal Lie-algebra basis and write the common affine coefficient as \(c\); its numerical value depends on that basis convention and is fixed by the level \(N\). In local Fourier coordinates the singular chiral kernels have the form

\[
C_\pm(\omega,p)=c\,\frac{p}{p\mp i\omega}.
\tag{9}
\]

Their identity part is \(c/2\) in each orientation, because

\[
\frac{p}{p\mp i\omega}
=\frac12+
\frac{p^2-\omega^2\pm2ip\omega}{2(p^2+\omega^2)}.
\tag{10}
\]

The remaining terms are the rotated nonlocal distributional kernels. Smooth torus corrections do not change the local contact in (10).

Choose the Euclidean coupling convention \(B_\pm=A_x\pm iA_\tau\); an overall sign in both linear couplings does not change the quadratic calculation. Including the \(1/2\) from the second ordered coefficient, the two delta contacts contribute

\[
\frac c4\int\operatorname{tr}(B_+^2+B_-^2)
=\frac c2\int\operatorname{tr}(A_x^2-A_\tau^2).
\tag{11}
\]

The canonical gauge-covariant normal ordering contributes \(-c\int\operatorname{tr}A_x^2\) to the Euclidean exponent in this normalization. The sum is

\[
\boxed{\qquad
-\frac c2\int\operatorname{tr}(A_x^2+A_\tau^2),
\qquad}
\tag{12}
\]

which is rotationally scalar. The gauge-covariant shift of the chiral currents and its uniquely fixed quadratic Hamiltonian term are derived in [Langmann–Semenoff, equations (15)–(18)](https://arxiv.org/html/hep-th/9404159). Here (9)–(12) give the contact comparison in one consistent convention; when converting the current basis, the same coefficient rescales every displayed term. No source-dependent finite scalar is introduced.

There is no independent higher primitive bulk contact: the current Ward recursion reduces a connected primitive \(n\)-current collision to kernels of scaling degree at most \(n\) in \(2(n-1)\) relative dimensions. For \(n\geq3\), this is strictly below the local-integrability threshold. Pair subdiagonals are precisely the central contractions already treated above; the remaining simple-pole Ward terms are locally integrable. Applying this recursively to all subclusters gives the common distributional extension.

The same-sign defect ribbons transmit both current algebras. Full junctions are current intertwiners. Their local topological displacement therefore lets an insertion neighborhood be chosen away from the ribbon or coupon, and their Ward identity has no additional current residue. Consequently the bulk contact above also determines the defect-network contact. The nonliftable gauge transition is different and retains the actual affine transformation law described after (7). The local vector anomaly cancels between the two chiralities; its finite gauge-normal-ordering scalar remains (12).

## Smooth-background quarter-turn

Let \(\Sigma_{\beta,L}\) be an NSNS torus, with the actual neutral network \(\mathcal N\), its bounded transition insertions \(\mathcal W\), and a prescribed smooth vector connection \(A\) in the associated cut charts. Under the quarter-turn \(R\), transform \(A\) as a one-form and carry every junction, spin framing and gauge transition with the surface.

The free field source identification (2), geometric spin sewing, and bounded-collar extension prove the free network identity with these actual insertions. Equations (9)–(12) extend the separated-current identities to the canonical distributional prescription. The trace-class Dyson theorem in smooth-current-background.md then sums their smooth smearings, locally uniformly and entire in the amplitude of each fixed smooth connection. Thus

\[
\boxed{\qquad
\mathcal Z^{\mathrm{matter,h}}_{\mathcal N,\mathcal W}
(A;\beta,L)
=
\mathcal Z^{\mathrm{matter,v}}_{R\mathcal N,R\mathcal W}
(R A;L,\beta).
\qquad}
\tag{13}
\]

The temporal cut in (13) uses the specified same-sign full source and its canonical smooth-current evolution. The horizontal cut uses (3) or the actual summand coupon matrices. Positive heat segments make the finite network traces well defined. On a nontrivial gauge bundle, the cut transition is retained while the smooth cylinder coefficients are summed; the assertion is componentwise in that fixed gluing data. Both parities and the q-type identity multiplicity are kept.

Equation (13) is the free-matter functional in a prescribed smooth background. It is not an assertion about an untruncated gauge trace at \(g=0\), and it supplies no new positive-energy comparison for an entire induced interacting representation.

## Rough integration boundary

To obtain the interacting trace rotation, a common weak-area Yang–Mills network must still integrate (13) and agree with the two canonical source transfers, including the same scalar and center gluing. The smooth Dyson bound is not uniform in the rough-field Sobolev seminorm and cannot justify that integration by itself. Once the weak-area matching is proved, [weak-area-continuation.md](weak-area-continuation.md) extends the matched canonical identity to all positive areas in the stated circumference variable.

The present result supplies the geometric free/smooth network and its calibrated source, corner, winding and current-contact data. It leaves rough gauge matching and the subsequent bulk vacuum/mass selection as distinct steps.
