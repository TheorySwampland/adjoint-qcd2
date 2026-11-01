# Ground-cyclic induction and full source closure

Status: new exact completion statements, 2026-11-01; awaiting independent review. The established physical mass-cup maps admit a canonical ground-cyclic Stinespring completion under composition, with no return from an intermediate discarded cyclic complement. On the faithful ground support corner, the full-junction-saturated supported envelope is also entirely zero energy and retains vertical junction products. These results require no gap or infrared theory. They do not identify those envelopes with every vacuum of the full alpha-induced source, establish joint zero-momentum closure, or recover integer fusion multiplicities lost by minimal cyclic compression.

## Three different operations

The following distinctions are retained throughout.

* A full field junction between two actual source objects intertwines their Hamiltonians and momentum implementations. Its spectral-subspace relation is the proved morphism statement in [physical-junction-module.md](physical-junction-module.md).
* A normalized mass cup gives a covariant UCP map on the physical test algebra. The established reclosure sends its input tangent ground state to another physical tangent ground state.
* Induction of an entire source representation changes the represented current module and its covariance implementation. It is not implemented by one surjective energy-preserving cup.

The first statement preserves a specified spectral subspace under that junction. The second supplies a positive-energy cyclic GNS representation of the cup output. Neither alone says that the entire third representation has the same spectral support as its input.

## Canonical covariant Stinespring construction

Let \(\mathfrak A\) be the inherited physical test algebra, with time and space translations \(\alpha_{t,x}\). Let \((\pi,\mathcal H,U,\Omega)\) be the GNS representation of a physical tangent ground state \(\omega\). For a physical cup map \(\Phi_b\), use the minimal Stinespring construction for \(\pi\Phi_b\):

$$
\mathcal H_b=
\overline{\mathfrak A\odot\mathcal H\,/\,\mathcal N_b},
\qquad
\langle a\otimes\xi,c\otimes\eta\rangle
=\langle\xi,\pi(\Phi_b(a^*c))\eta\rangle,
\tag{1}
$$

$$
\sigma_b(d)(a\otimes\xi)=da\otimes\xi,
\qquad
V_b\xi=1\otimes\xi.
\tag{2}
$$

The maps are normalized, so \(V_b\) is an isometry. Translation covariance defines

$$
U_b(t,x)(a\otimes\xi)
=\alpha_{t,x}(a)\otimes U(t,x)\xi.
\tag{3}
$$

The inner product in (1) proves that this is unitary and strongly continuous on the inherited norm-continuous test algebra. It satisfies
\(U_bV_b=V_bU\).

Define the selected cyclic subspace

$$
\mathcal G_b=
\overline{\sigma_b(\mathfrak A)V_b\Omega},
\qquad Q_b=\text{projection onto }\mathcal G_b.
\tag{4}
$$

It is the GNS representation of \(\omega\Phi_b\). The accepted physical tangent-map theorem makes that state a stationary ground state. Therefore the time generator on \(\mathcal G_b\) is nonnegative and \(V_b\Omega\) has zero energy. Covariance alone would not imply this positivity; the physical tangent theorem is being used.

Because (4) is cyclic for a star algebra and its cyclic vector is translation invariant,

$$
Q_b\in\sigma_b(\mathfrak A)'\cap\{U_b(t,x)\}'.
\tag{5}
$$

No positivity assertion is made here about the time generator on the orthogonal complement of \(\mathcal G_b\) in the full Stinespring space.

## Exact no-return theorem for the selected completion

Apply a second physical cup \(\Phi_a\) to the representation \(\sigma_b\), using the same construction. Its Stinespring space is the completion of \(\mathfrak A\odot\mathcal H_b\), with representation \(\sigma_{ab}\) and isometry \(V_a\).

Every projection \(Q\in\sigma_b(\mathfrak A)'\) lifts canonically:

$$
\widehat Q(c\otimes\xi)=c\otimes Q\xi.
\tag{6}
$$

To check boundedness and orthogonality, insert \(Q\) and \(1-Q\) in the inner product (1), now with \(\sigma_b\Phi_a\). They commute with every \(\sigma_b(\Phi_a(c^*d))\), so the two ranges are orthogonal and their squared norms sum to the original squared norm. Hence \(\widehat Q\) is an orthogonal projection. It commutes with \(\sigma_{ab}(\mathfrak A)\); if \(Q\) commutes with translations, so does \(\widehat Q\). Also

$$
\widehat QV_a=V_aQ.
\tag{7}
$$

The composed cyclic subspace is

$$
\mathcal G_{ab}
=\overline{\sigma_{ab}(\mathfrak A)V_aV_b\Omega}.
\tag{8}
$$

Since \(Q_bV_b\Omega=V_b\Omega\), equations (5)–(7) give

$$
\boxed{\displaystyle
\mathcal G_{ab}\subseteq\widehat Q_b\mathcal H_{ab},
\qquad
Q_{ab}\widehat{(1-Q_b)}=0.}
\tag{9}
$$

This is an exact no-return theorem. Discarding the orthogonal complement of the *selected intermediate cup-cyclic representation* cannot change the selected composed cyclic representation.

The argument iterates over any finite word of physical cups. The selected word representation is always the GNS representation of the actual composed output state, hence is ground by tangent preservation. Different parenthesizations have canonical unitary identifications on the dense vectors \(a\Omega_{\mathrm{word}}\), because their state functionals agree.

Likewise the exact normalized cup fusion identity gives a canonical GNS identification between the composed output and its stated convex fusion sum. This is an associative completion of the physical CP action on selected ground states. It requires no source gap, no interchange of finite-circle ground and bulk limits, and no supposition that the physical current Gram matrix equals a categorical metric.

## What this completion retains and discards

On a finite physical fusion orbit, the inherited phase selectors give orthogonal central phase components. If the selected output has probabilities \(p_y\), its cyclic GNS representation is

$$
\mathcal G_{\mathrm{word}}
\cong\bigoplus_{y:p_y>0}\mathcal H_y,
\qquad
\Omega_{\mathrm{word}}
=\bigoplus_y\sqrt{p_y}\,\Omega_y.
\tag{10}
$$

Repeated appearances of the same phase in a convex sum change \(p_y\); they do not create independent cyclic copies of \(\mathcal H_y\). Thus (9) does not turn the stochastic fusion weights into integer source multiplicities.

Full source junctions can also carry the chosen cyclic ground vector into another copy outside (4). Those vectors may themselves have zero energy. The projection defect

$$
Q_be(1-Q_b)eQ_b
$$

from the inherited junction-compression formula need not be a positive-energy effect. Removing ordinary excited states, or proving a positive excitation gap, would not make an arbitrary selected cyclic subspace reduce the full junction algebra.

Consequently one may enlarge (4) by all full-junction images of its ground vectors to remove that particular morphism-compression defect. Identifying the enlarged representation with the required physical phase representation, and making its object-level induction coherent, remain additional tasks. The exact result (9) concerns the minimal selected CP completion, not such an exhaustive full-source envelope.

## Why a spectral projection cannot be lifted in the same way

The proof of (6) uses a projection in the represented observable commutant. A positive-energy spectral projection of the input Hamiltonian generally is not in that commutant: physical local observables connect its spectral subspaces. Therefore replacing \(Q_b\) in (6) by \(1_{(0,\infty)}(H_b)\) is invalid in general.

The known full field junction relation

$$
T\,1_\Delta(H_b)=1_\Delta(H_c)\,T
\tag{11}
$$

is instead a statement about one bounded intertwiner \(T\). It gives no complete family of such intertwiners from the input onto the entire induced representation. The finite current envelope explicitly contains inequivalent modules, so the existing cup isometry is not such an exhaustive spectral identification.

This is the precise distinction in the prospective full-source condition

$$
P_{ab}^{0}\,\mathcal I_a(1-Q_b^{0})=0:
\tag{12}
$$

\(Q_b^0\) there denotes an exhaustive vacuum-generated source subrepresentation, and \(P_{ab}^0\) denotes every relevant final source vacuum component. Equation (9) proves (12) only after replacing the final projection by the *selected composed cyclic projection*. Additional source vacuum vectors need not be generated by that selected cup vector.

## Covariance cocycle and the missing energy comparison

Where a full defect induction is realized by a covariant endomorphism \(\rho\), write its covariance as

$$
\operatorname{Ad}z_\rho(t)\circ\alpha_t\circ\rho
=\rho\circ\alpha_t,
\qquad
U_\rho(t)=\pi(z_\rho(t))U(t).
\tag{13}
$$

The cocycle is fixed by the actual source implementation; it is not a freely adjustable defect energy. Composition gives

$$
z_{\rho\sigma}(t)=\rho(z_\sigma(t))z_\rho(t).
\tag{14}
$$

If differentiated on a common form core, with
\(z_\rho'(0)=ik_\rho\), these identities read

$$
H_\rho=H+\pi(k_\rho),
\qquad
k_{\rho\sigma}=k_\rho+\rho(k_\sigma).
\tag{15}
$$

There is no positivity of \(k_\rho\) in (13)–(15). Exact spectral intertwining by the full junctions constrains those cocycles on their intertwining ranges, not their order relative to the input Hamiltonian on every induced direction. The accepted source forms preserve a common scalar convention but do not supply such an order comparison.

In the current construction the representation change and the gauge connection must both be retained in this comparison. One cannot infer positive spectral support preservation merely from topological current transmission or from finite statistical index. Conversely, the present analysis does not prove that an additional source vacuum actually returns from a discarded component in this gauge theory. Its exclusion is the unresolved statement, not a demonstrated failure of the physical construction.

## A sufficient finite-index frame condition

There is a concrete completion condition that would make an exhaustive spectral result available. Suppose a finite-index correspondence inducing the source has a finite Parseval right-module frame \(u_i\), and its covariance fixes that frame:

$$
\alpha_t(u_i)=u_i.
\tag{16}
$$

In the standard realization of the induced Hilbert space as a reducing corner of \(\mathcal H^{\oplus m}\), its time implementation is then the restriction of \(U(t)^{\oplus m}\). The frame Gram projection commutes with this unitary. Induction therefore preserves every input spectral band and cannot produce a zero-energy component from a strictly positive-energy input band.

A frame with a proved nonnegative constant energy matrix gives the corresponding weaker lower-support statement. These are ordinary finite-index Hilbert-module calculations; they show exactly what an energy-controlled frame would accomplish.

The actual charged-field frame of the current inclusion is not asserted to satisfy (16). Its entries include primary channels, whereas the constructed zero-energy full junctions span finite intertwiner spaces rather than an exhaustive right-module frame. Establishing the necessary spectral covariance of an actual inducing frame would be a dynamical theorem. It has not been supplied by the source connection or reclosure estimate.

## Faithful ground support corner

The support-corner construction used in the finite-index GNS route has a separate exact energy property. Let \(M\) carry a faithful normal invariant state with cyclic separating GNS vector \(\Omega\), and suppose its canonical time implementation has generator \(H\geq0\) and fixes \(\Omega\).

State invariance makes the Tomita operator, its modular conjugation \(J\), and the standard implementation compatible:

$$
JU(t)J=U(t).
$$

Since \(J\) is antiunitary,

$$
JHJ=-H.
\tag{17}
$$

Positivity of \(H\) consequently forces \(H=0\). Thus the induced time dynamics is trivial on a faithful normal ground-state corner.

Apply this to the support \(s\) of an inherited ground state or finite Haar ground mixture in the normal envelope. The support is time invariant, and the corner GNS implementation is a reducing positive-energy compression. Therefore the faithful corner \(sMs\) is ground normalized in precisely this sense.

This does not remove physical excitations from the original representation. For a physical observable \(B\), their discarded contribution remains

$$
\omega(B^*B)-\omega((sBs)^*(sBs))
=\omega(B^*(1-s)B)\geq0.
\tag{18}
$$

Nor does (17) identify \(\pi(\beta(s))\) with the full zero-energy projection of an induced source. That would require transport of the physical ground support under the actual source covariance, rather than only algebraic descent of normal support projections.

## Supported junction envelope has zero energy

The support-corner observation gives a stronger completion than the single selected cyclic space. Let \(\mathcal H_{\mathrm c}\) be the GNS Hilbert space of the faithful corner \(M=s\mathfrak A^{**}s\). Its canonical time implementation is the identity by (17). Every minimal covariant Stinespring representation of a normal corner map \(\Phi_b|_M\) consequently has trivial time implementation:

$$
U_b(t)(a\otimes\xi)
=\alpha_t(a)\otimes U_{\mathrm c}(t)\xi
=a\otimes\xi.
\tag{19}
$$

This statement concerns the corner map's minimal representation. It does not assert that an arbitrary larger physical source has only zero-energy vectors.

Now use the actual supported full-source representations \(\pi_a\), cups \(V_a\), and full junctions \(T_{ab}\) of the normal support construction. Assume their already specified covariance relations on the corner:

$$
U_a(t)\pi_a(m)U_a(t)^*=\pi_a(m),
\quad
U_a(t)V_a=V_a,
\quad
U_a(t)T_{ab}=T_{ab}U_b(t),
\qquad m\in M.
\tag{20}
$$

Define the full-junction-saturated supported envelope

$$
\widehat{\mathcal K}_a
=\overline{\operatorname{span}}
\left\{\pi_a(m)T_{ab}V_b\xi:
m\in M,\ \xi\in\mathcal H_{\mathrm c},\
T_{ab}\text{ a full junction}\right\}.
\tag{21}
$$

Every spanning vector in (21) is fixed by \(U_a(t)\). Hence

$$
\boxed{\widehat{\mathcal K}_a\subseteq\ker H_a.}
\tag{22}
$$

This is an actual zero-energy conclusion for that explicitly generated envelope. It is stronger than a vanishing excess-density estimate.

The envelope reduces \(\pi_a(M)\), since \(M\) is a star algebra. Full junctions preserve it:

$$
T_{ca}\pi_a(m)T_{ab}V_b\xi
=\pi_c(m)(T_{ca}T_{ab})V_b\xi
\in\widehat{\mathcal K}_c.
\tag{23}
$$

Applying the same statement to adjoints shows that the envelope projections \(\widehat Q_a\) satisfy

$$
T_{ca}\widehat Q_a=\widehat Q_cT_{ca}.
\tag{24}
$$

Therefore vertical junction composition and adjoint relations survive this completion exactly. The selected-cyclic return terms of physical-junction-module.md vanish for these enlarged envelope projections. An actual current-only multiplicity map is not inserted in (21) unless it is also a full junction with (20).

Two boundaries remain. First, no claim is made that (21) exhausts the source support \(\pi_a(\beta_a^{**}(s))\mathcal H_a\) or every physical source vacuum. Second, object-level tensor composition requires compatible right-module actions and induction of these envelope projections; it is not a consequence of the vertical relations (23)–(24).

Closing the construction over all finite words does not present a new vector-span difficulty once compatible induced covariances have been supplied: represented time-fixed coefficients preserve ground vectors, and induced full junctions and cups preserve their ground seeds. The nontrivial requirement is that the actual word representation, its support corner, and its physical time implementation agree with that induced construction.

In particular, source-representation covariance must not be replaced by strict endomorphism covariance. If \(m\in M\) is time fixed, (13) gives

$$
\alpha_t(\rho(m))
=z_\rho(t)^*\rho(m)z_\rho(t),
$$

which need not equal \(\rho(m)\) in the ambient algebra. It is fixed in the source implementation \(U_\rho\), not automatically in every implementation used after another induction. The composed cocycle (14), its actual source-support identification, and the right-module structure must be retained before declaring object-tensor closure. This is distinct from the already proved vertical junction closure.

The positive-energy argument also does not prove that every vector in (21) has zero spatial momentum. A faithful normal ground corner has trivial time dynamics, but its spatial action need not be trivial without an additional spectrum or spatial-closure argument. The selected mass-channel invariant vectors already have joint zero energy and momentum; that narrower fact must not be promoted to the whole supported envelope.

Thus there is no positive-energy return inside either the selected CP ground completion (9) or the explicitly saturated supported envelope (21). Exhaustive full-source spectral transport, joint zero-momentum and tensor closure, and the resulting integer physical phase module remain open.
