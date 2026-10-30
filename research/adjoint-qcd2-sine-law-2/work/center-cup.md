# The SU(4) collar winding cocycle

Date: 2026-10-30. Status: a bounded local collar operator fixes the winding character of the punctured Stinespring source. The character is $q\mapsto i^q$ and retains the Spin(15) grading anomaly. This supplies concrete, calibrated transition data for a source gauge bundle. It does not yet construct the source electric connection, a finite-energy source Hamiltonian or a charged map back to the stipulated physical circle. In particular, tensoring the matter cup with the identity on unreduced gauge links still fixes their electric center. The new argument and its imported local-net construction await independent review.

## Input and orientation

Use the full local SU(4) fermion map $\phi_{\mathrm f}$ constructed in [general-cup.md](general-cup.md). Its normalized fundamental character on the simple-current branch $J$ is $i$, and its mass-primary eigenvalue is $\sqrt2-1$. The punctured-circle Stinespring representation gives

$$
V^\dagger V=I,\qquad
V^\dagger\pi_{\mathrm s}(A)V
=\pi_{\mathrm i}(\phi_{\mathrm f}(A)).
\tag{1}
$$

Both representations are locally normal. The source has a genuine total fermion grading $\Gamma_{\mathrm s}$ with $\Gamma_{\mathrm s}V=V\Gamma_{\mathrm i}$.

Choose the winding orientation for which the left current spectral flow is $J$. Reversing it replaces $J$ by $J^{-1}$ and $i$ by $-i$. The opposite fundamental local map supplies that orientation, with the same real mass eigenvalue. The orientation must be matched to the actual fine-link center generator when the physical gauge bundle is realized.

## A concrete local normalizer

Let $I$ be a fixed collar avoiding the puncture. Choose a smooth loop $\gamma$ in PSU(4), constant outside $I$, whose winding generates $\pi_1(\mathrm{PSU}(4))=\mathbb Z_4$. A lift to SU(4) can be written on the cut circle as

$$
g(x)=e^{2\pi i f(x)H},
$$

where $f$ goes from zero to one through $I$, is flat near its ends, and $e^{2\pi iH}$ is a generator of the center. Put $R(x)=\operatorname{Ad}g(x)$. It is a smooth SO(15) loop equal to the identity outside $I$.

For a fundamental coweight, three complex root planes wind once and the other directions do not wind. Thus $R$ represents the nontrivial class of $\pi_1(\mathrm{SO}(15))=\mathbb Z_2$. Smoothness gives the fermionic implementability bound

$$
\|[P_{\mathrm{NS}},R]\|_{\mathrm{HS}}^2
\leq C\sum_n(1+|n|)\|\widehat R(n)\|^2<\infty.
\tag{2}
$$

Consequently its chiral CAR automorphism has a unitary implementer $W_\gamma$. Each root-plane spectral flow changes fermion parity once, so

$$
\Gamma W_\gamma\Gamma=-W_\gamma.
\tag{3}
$$

These are the usual fermionic loop implementation and parity-index statements; the Fock construction is developed in [Toledano Laredo, §§2.1–2.4](https://arxiv.org/abs/math/0409044).

Because $R=I$ on the exterior, $W_\gamma$ commutes with the exterior CAR algebra. Twisted Haag duality for the free Fermi net then implies, up to one harmless constant phase,

$$
u_J:=W_\gamma\Gamma\in\mathcal F_{15}(I).
\tag{4}
$$

It is a bounded odd unitary. Twisted duality is part of the Fermi-net framework of [Carpi–Kawahigashi–Longo](https://arxiv.org/abs/0705.3609). Equation (4), rather than an expectation-normalized primary field, constructs the required local normalizer.

On the even SU(4) current subnet, multiplication by $\Gamma$ changes nothing. Hence $u_J$ implements the localized $J$ spectral-flow automorphism. The vector $u_J\Omega=W_\gamma\Omega$ lies in the multiplicity-one $J$ branch of the NS decomposition. Changing the smooth profile within its winding class multiplies the implementer by a periodic SU(4) current unitary and does not change that branch.

The vacuum implementation of $\phi_{\mathrm f}$ acts by $i$ on this whole branch. Since the vacuum separates $\mathcal F_{15}(I)$,

$$
\boxed{\qquad \phi_{\mathrm f}(u_J)=i\,u_J. \qquad}
\tag{5}
$$

Both sides of (5) are unitary. Therefore $u_J$ belongs to the multiplicative domain, and (1) gives

$$
\pi_{\mathrm s}(u_J)V=iV\pi_{\mathrm i}(u_J).
\tag{6}
$$

This is a local operator identity in every locally normal input/source realization. No separate Ramond phase choice is required.

## The two-chiral Klein correction

Let $u_L,u_R$ be the corresponding odd local normalizers in the two chiral algebras, oriented so that the same physical adjoint gauge loop acts on both. The right affine spectral-flow label is contragredient to the left one. In the full graded CAR algebra, the physical winding implementers are

$$
W_L=u_L\Gamma_F,\qquad W_R=u_R\Gamma_F.
\tag{7}
$$

Here $\Gamma_F$ is total fermion parity. Using only left parity in the first formula would change the sign of right-odd physical fields. In a left-first tensor convention, the first operator is $(u_L\Gamma_L)\otimes\Gamma_R$.

The calibrated vector implementer has the form

$$
W_{\mathrm{vec}}=\kappa W_LW_R=-\kappa u_Lu_R.
\tag{8}
$$

It is an even local unitary in the collar. Fix $\kappa$ by the actual canonical input vector gauge implementer. The construction uses this same local algebra element in the source representation, rather than selecting a new phase there.

Extend $\phi_{\mathrm f}$ as the identity on the right algebra. Right fields are in its multiplicative domain. Equations (5) and (8) give

$$
\boxed{\quad
\phi_{\mathrm f}(W_{\mathrm{vec}})=iW_{\mathrm{vec}},
\qquad
\pi_{\mathrm s}(W_{\mathrm{vec}})V
=iV\pi_{\mathrm i}(W_{\mathrm{vec}}).
\quad}
\tag{9}
$$

This is the calibrated collar winding phase. The extra Klein factors have canceled in the even vector operator, while their anomaly remains in the simple-current character.

For the fourth power, $(u_J\Gamma)^4=u_J^4$ and

$$
W_{\mathrm{vec}}^4=\kappa^4u_L^4u_R^4.
\tag{10}
$$

The loop $\gamma^4$ lifts to the periodic SU(4) coroot loop. Its canonical vector implementer is a current unitary, with the scalar already fixed by $\kappa$. Applying the source representation to the same equality transports that coroot relation exactly. The phase in (9) has fourth power one, so it introduces no new coroot anomaly.

## Transport and the forced character

A different collar profile with the same winding differs from $\gamma$ by a zero-winding periodic SU(4) transformation. Its unitary is in the current multiplicative domain. Consequently (9) is independent of the profile and is preserved when the collar is moved within the punctured circle.

There is also a direct group formulation. The local map is equivariant under smooth periodic SU(4) gauge transformations: on any fixed interval their action can be represented by a compactly supported current transformation in a larger interval. Minimal covariant Stinespring dilation therefore gives the source action

$$
U_{\mathrm s}^0(g)\pi_{\mathrm s}(A)V\xi
=\pi_{\mathrm s}(\alpha_g(A))V U_{\mathrm i}(g)\xi.
\tag{11}
$$

It has the same multiplier as the calibrated input action and satisfies $U_{\mathrm s}^0(g)V=VU_{\mathrm i}(g)$. For connected gauge transformations this is the actual local-current implementation.

At a winding generator, the locally represented operator in (9) is instead

$$
\pi_{\mathrm s}(W_{\mathrm{vec}})
=i\,U_{\mathrm s}^0(\gamma).
$$

Thus the transition representation selected by local implementation is

$$
\boxed{\qquad
U_{\mathrm s}(g)=\chi(g)U_{\mathrm s}^0(g),
\qquad
\chi(g)=i^{\,q(g)},\qquad q(g)\in\mathbb Z_4.
\qquad}
\tag{12}
$$

Its conjugation relations with the connected gauge group and its fourth-power relation follow from the actual local operator (8), minimality, and (10). Formula (12) is not a freely attached character: the local identity (9) forces it. It agrees with the ordinary current implementation on the SU(4) gauge subgroup and determines the extra winding transition.

This closes the matter/source transition cocycle. It also explains why an abstract covariant Stinespring construction alone can obscure the charge: (11) chooses the zero-character intertwiner, while the physical local winding operator selects (12).

## What is still needed for the electric center

The collar matter winding operator must not be conflated with the electric one-form center on the unreduced gauge Hilbert space. On a literal tensor product of unchanged link variables with the matter cup, $I\otimes V$ commutes with the gauge-only center and cannot change its N-ality sector.

In a fixed gauge, the physical center combines holonomy transport with matter spectral flow. Write its action on a chart as

$$
(Z_a\Psi)(h)=M_a(h)\Psi(c^{-1}h),
\qquad a=\mathrm i,\mathrm s.
$$

The new result supplies the calibrated winding factor in $M_{\mathrm s}$. A physical cup family $\mathcal V(h)$ must satisfy the actual gauge-transition relations and

$$
M_{\mathrm s}(h)\mathcal V(c^{-1}h)
=i\,\mathcal V(h)M_{\mathrm i}(h).
\tag{13}
$$

Equation (9) fixes the character required in (13), including its scalar and grading conventions. Identifying this source transition bundle with a representation of the canonical gauge-electric algebra is additional work.

For example, where input and source spreading frames $S_a(h)$ have been realized, the tree-frame cup would be

$$
\mathcal V_{\mathrm{tree}}(h)
=S_{\mathrm s}(h)^{-1}\mathcal V(h)S_{\mathrm i}(h).
$$

If $-i\partial_h+\mathcal A_a(h)$ is the electric derivative in those frames, its cup defect is

$$
\boxed{\quad
\mathcal D_h
=-i\partial_h\mathcal V
+\mathcal A_{\mathrm s}\mathcal V
-\mathcal V\mathcal A_{\mathrm i}.
\quad}
\tag{14}
$$

The corresponding tree-frame derivative is $S_{\mathrm s}^{-1}\mathcal D_hS_{\mathrm i}$. This identity is exact at a regularization where the frames and derivatives exist; it specifies the continuum term that must be constructed and controlled. Local current intertwining does not prove $\mathcal D_h=0$.

No lower bound on (14) follows merely from the winding character. A transition bundle may be locally flat with nontrivial global holonomy, and a one-center path is not a closed coroot path. Input and source connection domains can also differ. Thus neither a vanishing defect nor an extensive electric cost is inferred here.

The concrete remaining datum is the source spreading/electric connection realizing (13), together with its inherited form domain and a collar-local bound for (14) and the complete source electric form. Once that is supplied, the existing source-complement reclosure or smoothing-and-reset lemma can be applied. The present batch supplies the bounded collar normalizer and the forced center-winding cocycle; it does not yet supply a physical charged SU(4) tangent map.
