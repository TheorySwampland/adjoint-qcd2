# Bilateral physical cups and joint-orbit orientation

Date: 2026-11-15. Status: an all-rank construction of commuting left and right physical cup actions, including their reflected winding characters and shared gauge connection. Their product Haar operation combines the two correctly oriented polar comparisons into equality for both neutral moduli. Consequently every physical joint orbit has a neutral mass minimum. This is an actual phase-selection statement, but it does not make an antisymmetric cup stationary or determine the charged minimum. The derivation and its inherited inputs await independent review.

## Reflected right operation

Use the left local cup \(\phi^L_\lambda\) of sine-structure.md, with its even current Stinespring isometry. The actual reflected right action on homogeneous coefficient labels is the one fixed in [chiral-reflection-pairing.md](chiral-reflection-pairing.md), equations (2)–(4):

$$
\Theta_\chi(A)Z=i^{|A|}\alpha^{|A|}(Z)A^*.
\tag{1}
$$

It is anti-linear in \(A\), preserves the star and product, and has the graded commutation relation with the left algebra. Define the right operation by

$$
\phi^R_\lambda\!\left(\Theta_\chi(A)\right)
=\Theta_\chi\!\left(\phi^L_\lambda(A)\right).
\tag{2}
$$

Conjugating the left Stinespring formula by (1) gives a linear normal UCP map on the right algebra, with its reflected even cup and reflected star endomorphism. Thus (2) is not positivity inferred from complex-conjugated eigenvalues. Its grading preservation also follows from that dilation. On the doubled proper-interval field algebra, extend each map identically on the other chirality.

On the actual finite-energy operator-amplitude core, the right cup is concretely \(V_RZ=Zv_\lambda^*\), with the new right source fiber as the domain of this operator amplitude. Its adjoint is \(V_R^*Y=Yv_\lambda\), so \(V_R^*V_R=I\). The evenness of \(v_\lambda\) retains the Klein factor in (1), and its compression is precisely (2). The left cup acts by left multiplication. Their commutation therefore does not require a tensor product of independent left and right gauge distributions.

For a current branch \(a\), write

$$
r_{\lambda a}=\frac{S_{\lambda a}}{d_\lambda S_{0a}}.
$$

Anti-linearity of (1) gives the right multiplier \(\overline{r_{\lambda a}}\). In particular the adjoint mass character is real, so the two operations have the same centered physical mass multiplier:

$$
\phi^L_\lambda(B_Q)=r_\lambda B_Q,\qquad
\phi^R_\lambda(B_Q)=r_\lambda B_Q,
\qquad r_\lambda=r_{\lambda,\mathrm{adj}}\in\mathbb R.
\tag{3}
$$

This is first a statement for separately smeared bounded fields. The inherited tangent mass-source estimate supplies its ordered band limit.

Both maps fix both current algebras. Their graded tensor extensions commute on every homogeneous doubled CAR polynomial:

$$
\phi^L_\lambda\phi^R_\mu
=\phi^R_\mu\phi^L_\lambda.
\tag{4}
$$

The fixed Klein correction in (1) is retained in this calculation. The maps and their current cups are even, so moving one map past the other does not introduce an additional parity sign. Each family separately obeys the normalized fusion law; reflection conjugates its scalar character but does not change the real nonnegative fusion coefficients.

## The right winding character is calibrated

Let \(u_L\) be the bounded left winding factor used in sine-structure.md. In the reflected-right convention (1), its right counterpart \(u_R\) is the reflected factor with the already fixed Klein phase. The actual even vector winding implementer is

$$
W_{\rm vec}=\kappa(-1)^{N-1}u_Lu_R,
\tag{5}
$$

with the same regulator-calibrated \(\kappa\) as in sine-structure.md, equation (20). The reflected factor is the contragredient right implementation of that same vector gauge action; it is not an independently rephased normalizer.

If \(\chi_\lambda=\exp(2\pi i\,p(\lambda)/N)\), then

$$
\phi^L_\lambda(u_L)=\chi_\lambda u_L,\qquad
\phi^R_\lambda(u_R)=\overline{\chi_\lambda}u_R.
\tag{6}
$$

The second equality follows directly by applying (2) to the first. The fixed scalar and Klein factors in (5) do not change either multiplier. Consequently

$$
\phi^L_\lambda(W_{\rm vec})=\chi_\lambda W_{\rm vec},\qquad
\phi^R_\lambda(W_{\rm vec})=\overline{\chi_\lambda}W_{\rm vec}.
\tag{7}
$$

Both are multiplicative-domain identities because a unitary is mapped to a unitary. In this right-label convention, the physical right cup has charge \(-p(\lambda)\). Relabelling every right object by its conjugate would give charge \(+p(\lambda)\) and the same Haar operation; it would not change the physical center lift.

## The shared gauge interface

The reflected source changes the right current representation and leaves the left one unchanged. Its right Sugawara energy is the canonical positive-energy implementation in the opposite spatial orientation. The two vector levels still cancel. The right cup therefore intertwines the genuine periodic SU(\(N\)) gauge action, the same mechanical connection, both current stresses, and the same massless hard-current scalar, exactly as in source-bundle.md.

The output endpoint construction applies with these reflected current data. Its Haar coordinate surgery does not distinguish the two chiralities, and its CAR matrix acts with the same local orthogonal profiles on both. The genuine endpoint generator and local moment estimates are unchanged. The retained-core winding identity (7), together with its accompanying holonomy change, identifies the ordinary output center as \(q-p(\lambda)\). Ordinary absorption has bounded cost and preserves the complete protected core. Thus the reflected operation supplies an actual physical tangent map, not merely a right matter channel.

Commutation must also be checked on the physical gauge test algebra. On a regular proper-interval chart, a bounded finite-rank gauge kernel has its actual current parallel transports and doubled CAR coefficients. Each cup fixes those transport factors in its multiplicative domain. Its extension acts on its selected chiral coefficient in the original kernel order. Equation (4) therefore proves commutation under kernel multiplication and normal finite-kernel completion. Periodic gauge transports, Weyl/coroot chart changes, residual Gauss restriction, and bounded local Hamiltonian filtering are fixed current operations, so they preserve this calculation. The compact-time physical core is obtained by the same finite-propagation completion used in physical-defect-adjoint.md.

For the actual central flux operator \(Z\), the calibrated formulas are

$$
\begin{aligned}
\widehat\Phi^L_\lambda(Z^j a)
&=\chi_\lambda^j Z^j\phi^L_\lambda(a),\\
\widehat\Phi^R_\mu(Z^j a)
&=\overline{\chi_\mu}^{\,j}Z^j\phi^R_\mu(a).
\end{aligned}
\tag{8}
$$

The phases commute, while the local coefficient operations commute by (4). Hence

$$
\boxed{\qquad
\widehat\Phi^L_\lambda\widehat\Phi^R_\mu
=\widehat\Phi^R_\mu\widehat\Phi^L_\lambda
\quad\text{on the actual physical tangent test algebra}.
\qquad}
\tag{9}
$$

The monomials \(Z^j a\) need not be linearly independent. Both maps in (8) have just been physically constructed, so the relations in their common algebra are respected before proving (9). No separate matter-times-flux tensor product or independent gauge coordinate is introduced.

A finite composition can be realized by successive ordinary reclosures. Its bounded collar costs remain subextensive, and its protected-core limit is the algebra map in (9). An identification of a new simultaneous two-sided source trace, or a new Ramond source-floor theorem, is unnecessary for this tangent action.

## Product Haar and physical joint orbit

Let

$$
w_\lambda=\frac{d_\lambda^2}{\sum_\nu d_\nu^2},\qquad
E_L=\sum_\lambda w_\lambda\widehat\Phi^L_\lambda,\qquad
E_R=\sum_\lambda w_\lambda\widehat\Phi^R_\lambda.
\tag{10}
$$

Each is the actual chiral physical Haar expectation. Their commutation implies that

$$
E_{\rm bi}=E_LE_R=E_RE_L
=\sum_{\lambda,\mu}w_\lambda w_\mu
\widehat\Phi^L_\lambda\widehat\Phi^R_\mu
\tag{11}
$$

is a UCP conditional expectation onto the intersection of their actual fixed algebras. The product family has charge \(p(\lambda)-p(\mu)\), mass character \(r_\lambda r_\mu\), and the product normalized fusion law. These statements use the common physical maps from (9).

The inherited complete Haar bounds have coefficient \(D_N^{-1}\), where \(D_N=\sqrt{\operatorname{Dim}\mathrm{SU}(N)_N}\). Their reflected versions have the same coefficient. Composition gives

$$
\boxed{\qquad
E_{\rm bi}-D_N^{-2}\operatorname{id}\geq_{\rm CP}0.
\qquad}
\tag{12}
$$

Indeed write the difference as
\((E_L-D_N^{-1}\operatorname{id})E_R+
D_N^{-1}(E_R-D_N^{-1}\operatorname{id})\).
Every summand is CP. This is an adequate bound; no claim that it is optimal is needed.

The accepted finite-orbit theorem applies to this finite product fusion action on the actual spatially ergodic tangent phases. Its orbit is the orbit generated jointly by both chiral families. The Haar state of a phase has finite support on that joint orbit, with a strictly positive self-atom and positive weights on every orbit phase. Equation (12) gives the uniform atom lower bound \(D_N^{-2}\).

This joint orbit can be larger than a left-only orbit. No equality between those two orbit decompositions is inferred.

## Both polar moduli now have the same Haar image

For an arbitrary charged tangent family \(Z_L\), let \(P_L=|Z_L|\) and \(R_L=|Z_L^*|\), retaining the actual translated ensembles and their common subsequential limits. The bounded-current theorem and the finite calibrated transport theorem give the correctly oriented one-sided identities from [current-fixed-algebra.md](current-fixed-algebra.md), equation (20):

$$
\omega_ZE_L=\omega_PE_L,\qquad
\omega_ZE_R=\omega_RE_R.
\tag{13}
$$

The first identity is not an equality with the left modulus, and the second is not an equality with the right modulus. Composing them with the other expectation and using (9) proves the bilateral statement

$$
\boxed{\qquad
\omega_ZE_{\rm bi}
=\omega_PE_{\rm bi}
=\omega_RE_{\rm bi}.
\qquad}
\tag{14}
$$

This uses only bounded current words paired with the unrestricted other leg, as supplied by current-fixed-algebra.md. Full primary canonicality is not an additional premise. The gauge kernels and compensated center in (13) are those controlled by polar-finite-transport.md; equality of current marginals alone would not establish (14).

Let \(\omega_Z=x\) be ergodic and write \(\Omega_{\mathcal O}=xE_{\rm bi}\) for its finite joint Haar state. By (12) and (14),

$$
\Omega_{\mathcal O}\geq D_N^{-2}\omega_P,\qquad
\Omega_{\mathcal O}\geq D_N^{-2}\omega_R.
\tag{15}
$$

Unique spatial ergodic disintegration therefore places every contributing ergodic phase of both neutral moduli in the same joint orbit \(\mathcal O\). The physical polar mass inequality gives

$$
\frac{f(\omega_P)+f(\omega_R)}2\leq f(x).
\tag{16}
$$

Consequently

$$
\boxed{\qquad
b_{\mathcal O,0}:=
\min_{y\in\mathcal O,\;q(y)=0}f(y)
\leq f(x)
\quad(x\in\mathcal O).
\qquad}
\tag{17}
$$

Every physical joint orbit is oriented by a neutral minimum. This is stronger than global reference ordering and makes no identification of the charged polar isometry with an internal operator.

## The remaining profile is a physical mass lower bound

Put \(b_{\mathcal O,k}=\min_{\mathcal O\cap X_k}f\) and \(A_{\mathcal O}=-b_{\mathcal O,0}\). Haar mass averaging is zero, so (17) implies \(A_{\mathcal O}\geq0\); if it vanishes then every mass value on that orbit vanishes. Applying a left antisymmetric cup to a neutral minimizing phase stays in the same joint orbit and gives

$$
\boxed{\quad
0\leq b_{\mathcal O,k}-b_{\mathcal O,0}
\leq
2A_{\mathcal O}\tan\frac{\pi}{2N}
\sin\frac{\pi k}{N}.
\quad}
\tag{18}
$$

Equation (17) does not improve the lower endpoint of (18) to its upper endpoint. The existing complementary current return preserves this bilateral Haar image as well: both \(\Phi\widetilde\Phi\) and the identity fix the bilateral fixed algebra, and their actual positive difference defines \(\Psi_\perp\). Thus the positive response slack in cap-return-overlap.md remains inside this same physical joint Haar fiber. Fixing the current/gauge marginal or collapsing the relevant phases to one joint orbit does not remove that source variance.

There is a concrete occupied-source formulation of the additional datum. In the GNS representation of \(\Omega_{\mathcal O}\), the actual central spatial mass mean has the finite phase decomposition

$$
\overline M_{\mathcal O}=\sum_{y\in\mathcal O}f(y)P_y,
\qquad
P_k=\sum_{y\in\mathcal O\cap X_k}P_y.
\tag{19}
$$

The projections are the established physical phase selectors, not categorical labels assigned to the source. Define the nonnegative residual

$$
\mathcal R_{\mathcal O,k}
=\Omega_{\mathcal O}\!\left[
P_k\bigl(r_k b_{\mathcal O,0}-\overline M_{\mathcal O}\bigr)_+
\right],
\qquad
r_k=1-2\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}.
\tag{20}
$$

All phase weights are positive. Therefore \(\mathcal R_{\mathcal O,k}=0\) is equivalent to the actual occupied-source lower bound
\(P_k\overline M_{\mathcal O}P_k\geq r_kb_{\mathcal O,0}P_k\).
Together with the cup trial in (18), that would give
\(b_{\mathcal O,k}=r_kb_{\mathcal O,0}\) and mass determinism of the corresponding cup output.

This residual can be formulated entirely with admitted physical source tests. First take a thermodynamic limit of the finite product-Haar cup source mixture at a fixed compact spatial averaging radius \(R\) and fixed physical band \(Q\). Next let \(R\to\infty\) to obtain its central spatial mean, and then remove \(Q\) using the uniform tangent source theorem. Bounded continuous functional calculus gives the positive part in (20). A full-circle empirical average of a phase-separated finite state is not substituted for this ordered central-mean construction.

No uniqueness of all current marginals is required if this lower bound is proved in every joint orbit relevant to the minima. For \(N\geq3\), \(r_k\geq0\), so such orbitwise saturation would imply

$$
\beta_k=\inf_{\mathcal O}r_k b_{\mathcal O,0}
=r_k\beta_0.
\tag{21}
$$

The largest neutral amplitude would then select all sector minima at once. Alternatively, equality of the full bilateral Haar-fixed restrictions for one chosen minimizer in each sector and a neutral minimizer would put those minima in one joint orbit, reducing (20) to that single occupied source. Uniqueness only among global neutral minimizers does not establish this: a charged minimizer's joint orbit may have a strictly smaller neutral amplitude.

Factoriality of a fixed corner and canonical current joining do not currently prove (20), or force its adjoint-character space to have dimension one. The finite-index corner theorem bounds the ground-support relative commutant; local irreducibility does not identify that global commutant or its mass component. A physical normal correspondence decomposition, or the source-specific lower bound (20), remains necessary. The new result is the calibrated bilateral action and the joint-orbit orientation (17), not a new computation of abstract categorical minima.
