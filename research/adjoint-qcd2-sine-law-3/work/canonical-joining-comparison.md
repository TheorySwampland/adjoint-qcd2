# Canonical chiral joining and physical extraction

Status: an exact canonicalization theorem with a two-sided monotone squeeze, and a joining-map criterion that propagates equality from bounded current generators to their algebra. Right-only physical absorption and one-sided canonicalization give positive tangent competitors without requiring equal chiral marginals. The proper-block extraction acts on one inductive anchored CAR state and supplies its exact retained-core multiplicative domain; its output holonomy comes from independent Haar registers and the auxiliary, so no input-circle holonomy is lost from the squeeze. The subsequent [canonical primary realization](canonical-primary-realization.md) identifies the target affinity with its actual gauge-conditioned square-root pairing and realizes the bounded canonical joining by physical tangent states. Strict primary affinity still requires nonzero primary compression in the resulting global support.

## Which reflection is relevant

At finite circumference a positive current amplitude \(X(h)\) gives the canonical chiral pairing

$$
q_X(A,B)=\int J(h)\,\operatorname{Tr}
\bigl(X(h)A(h)X(h)B(h)^*\bigr)\,dh.
\tag{1}
$$

Its primary diagonal is the mass Gram witness. The direct chiral positivity and its CAR/Klein implementation are recorded in [chiral-reflection-pairing.md](chiral-reflection-pairing.md). This is a different reflection from the inherited physical spatial RP operation, which preserves each chiral component up to sign. Spatial RP cannot be substituted for (1).

The finite-circle right marginal is \(\rho(h)=X(h)^2\). After a thermodynamic limit, local normality of that marginal and positivity of the limiting doubled form do not identify the latter with the canonical purification of the limiting marginal. The following statements keep that joining issue explicit.

## A monotone squeeze for primary affinity

Let \(\mathfrak C_R\subset\mathfrak C\) be increasing unital chiral algebras with norm-dense union. Let \(\varphi\) be a state on \(\mathfrak C\), and let \(U=U^*=U^{-1}\) belong to one fixed core algebra. Denote the standard-form affinity by

$$
\mathcal A(\varphi,\psi)=\langle\xi_\varphi,\xi_\psi\rangle,
\qquad
\Gamma_\varphi(U)=\mathcal A(\varphi,\varphi\circ\operatorname{Ad}U).
\tag{2}
$$

For matrix densities this is \(\operatorname{Tr}\sqrt\rho\,U\sqrt\rho\,U\). The general definition is made in a common standard form, or in the enveloping von Neumann algebra; no trace-class infinite-volume density is assumed.

Suppose an extracted block algebra \(\mathfrak D_R\) contains an exact retained-core embedding \(\iota_R:\mathfrak C_R\to\mathfrak D_R\). The required extraction is a unital CP map

$$
T_R:\mathfrak D_R\longrightarrow
\mathfrak C\otimes\mathfrak V_R,
\qquad
T_R(\iota_R(A))=A\otimes I,
\tag{3}
$$

where the auxiliary state \(\nu_R\) is independent of the input chiral state. Put \(\varphi_R^{\mathrm{out}}=(\varphi\otimes\nu_R)T_R\) and \(U_R=\iota_R(U)\). Since a retained unitary is in the multiplicative domain of \(T_R\),

$$
\varphi_R^{\mathrm{out}}\circ\operatorname{Ad}U_R
=((\varphi\circ\operatorname{Ad}U)\otimes\nu_R)T_R.
\tag{4}
$$

Affinity increases under a channel, while restricting the output to its retained core increases it again. Therefore

$$
\boxed{\quad
\Gamma_\varphi(U)
\leq\Gamma_{\varphi_R^{\mathrm{out}}}(U_R)
\leq\Gamma_{\varphi|\mathfrak C_R}(U).
\quad}
\tag{5}
$$

The upper endpoint decreases to the lower endpoint as \(R\) grows. One way to see the required continuity precisely is the parallel-sum representation of the square-root affinity. For normalized states, put

$$
F_t(\varphi,\psi)
=\inf_{x\in\mathfrak C}
\left\{\varphi(xx^*)+
t\psi((1-x)^*(1-x))\right\}.
$$

The standard-form relative-operator calculus gives

$$
\mathcal A(\varphi,\psi)
=\frac1\pi\int_0^\infty t^{-3/2}F_t(\varphi,\psi)\,dt.
\tag{6}
$$

For densities, (6) follows by minimizing the quadratic form of \(L_\rho+tR_\sigma\) and integrating the scalar square-root resolvent identity. The standard-form closure gives the same formula for states; this is the geometric-mean formulation of the [Pusz–Woronowicz purification calculus](https://doi.org/10.1016/0034-4877(75)90061-0). Restricting the infimum to \(\mathfrak C_R\) decreases to the full infimum, by norm density. The uniform bound \(F_t\leq\min(1,t)\), obtained from \(x=1\) and \(x=0\), is integrable with the weight in (6). Dominated convergence proves the claimed decreasing limit.

The same formula proves the channel inequality used in (5): Schwarz gives \(T(x x^*)\geq T(x)T(x)^*\), and likewise for \(1-x\). The output infimum is therefore at least the input infimum over the smaller set \(T(\mathfrak D_R)\), and hence at least the unrestricted input infimum. An independent auxiliary changes neither affinity in (2).

Consequently

$$
\boxed{\qquad
\Gamma_{\varphi_R^{\mathrm{out}}}(U_R)
\longrightarrow\Gamma_\varphi(U).
\qquad}
\tag{7}
$$

This proves convergence of the canonical block purifications on the retained primary reflection pair. It is stronger than upper semicontinuity for an arbitrary sequence with the same local marginal. It requires the actual channel (3), not only equality of the retained marginal.

For the gauge-current application, the holonomy or other retained gauge-coordinate conditioning must be included throughout, as in [primary-affinity.md](primary-affinity.md). The channel in (3) may transform that classical coordinate jointly with the chiral state; its source algebra must nevertheless be the same full coefficient algebra on which the lower endpoint in (5) is computed. When the channel preserves the coordinate, the theorem can instead be applied fiberwise and averaged. Tracing over the conditioning system first changes the lower endpoint and can increase it in the wrong direction.

## One-sided finite-circle canonicalization

The existing positive-modulus and RMS contraction supplies a complementary variational fact. For a finite ordinary neutral physical block density decomposed into current–Clifford amplitudes \(Z_j\), with probabilities included in those amplitudes, define

$$
R=\left(\sum_jZ_jZ_j^*\right)^{1/2},
\qquad
P=\left(\sum_jZ_j^*Z_j\right)^{1/2}.
\tag{8}
$$

Both are normalized positive ordinary neutral amplitudes. With the common scalar subtraction and holonomy measure retained, the inherited two-modulus comparison followed by square-root density convexity gives

$$
q_0[R]+q_0[P]\leq2\sum_jq_0[Z_j].
\tag{9}
$$

The one-chiral terms sum to twice their original value; the current and radial terms contract. These are the actual closed forms and neutral center conventions. Let \(E_*(L)\) be their common finite-circle minimum and put \(h_L=q_0-E_*(L)\). Both positive amplitudes are admissible competitors, so their individual excesses are nonnegative. Equation (9) therefore gives

$$
\boxed{\qquad
h_L[R],\ h_L[P]\leq2\sum_jh_L[Z_j].
\qquad}
\tag{9a}
$$

Consequently each one-sided canonicalization of a tangent family is tangent. In particular, \(R^2\) is exactly the left marginal: equal left and right marginals are unnecessary. Parity averaging may be performed first; it preserves the energy estimate and makes the marginal and its positive square root even. The odd primary pairing then has the ordinary canonical-affinity form (2), with the physical Klein phase retained as in [chiral-reflection-pairing.md](chiral-reflection-pairing.md).

The [right-only absorption construction](chiral-absorption.md) now supplies the relevant finite-input improvement. Its occupied free and electric costs are bounded by the inherited local-energy and source-Casimir budget. At each classical gauge coordinate its even right multiplet commutes with every left coefficient, so the complete gauge-conditioned left marginal is preserved through absorption. The preceding chiral CAR/Haar extraction is therefore a channel on that finite-input coefficient marginal, and the retained primary unitary is intertwined. Applying (9a) to the ordinary absorbed density produces an actual positive tangent family based on that left marginal alone.

The finite-input comparison now fits a single limiting coefficient state through the proper-block construction below. Its order of limits matters. Retaining an input-circle holonomy as a hidden classical mixture label would change the affinity and could change the electric form energy; no such conditionalization is used.

## The actual proper-block channel

Fix increasing proper intervals around one anchor. The [anchored coefficient construction](anchored-coefficient-algebra.md) gives compatible compact gauge/parity expectations and the actual finite-circle state lifts. Its anchored CAR state therefore defines a single state \(\varphi\) on

$$
\mathfrak C=\overline{\bigcup_R\operatorname{CAR}(I_R)}^{\|\cdot\|}.
\tag{9b}
$$

The original input holonomy cut lies outside \(I_R\). The target and auxiliary cuts lie in the retained auxiliary arc, while the target anchor remains in the protected input core. In these frames, [proper-block-extraction.md](proper-block-extraction.md) constructs the exact target coefficient channel

$$
T_R:\mathfrak D_R=C(G)\otimes\operatorname{CAR}(\mathcal H_T)
\longrightarrow\operatorname{CAR}(I_R),
\qquad
\varphi_R^{\mathrm{out}}=\varphi\circ T_R.
\tag{9c}
$$

Its target holonomy is \(H_T=Y_BH_{\mathrm a}Y_A^{-1}\), where \(Y_A,Y_B\) are independent Haar variables and \(H_{\mathrm a}\) belongs to the fixed auxiliary coefficient state. The conditional Haar change eliminates every input open-path coordinate from the channel. The target fields pull back to the anchored input CAR plus the auxiliary CAR under the actual orthogonal collar row. Thus (9c) retains the entire target classical gauge coordinate, while requiring no input-circle holonomy as an additional source variable.

On every protected core \(\mathfrak C(J_R)\), with \(J_R\) increasing to the line, the same construction proves

$$
T_R(\iota_R(A))=A,
\qquad
T_R(\iota_R(A)B\iota_R(C))=A\,T_R(B)\,C.
\tag{9d}
$$

The channels therefore satisfy (3) after taking the independent auxiliary expectation. Their retained core algebras exhaust exactly (9b). Equations (5)–(7) apply to the resulting full target coefficient states, including their output gauge coordinate:

$$
\boxed{\qquad
\Gamma_\varphi(U)
\leq\Gamma_{\varphi_R^{\mathrm{out}}}(U_R)
\leq\Gamma_{\varphi|\mathfrak C(J_R)}(U),
\qquad
\Gamma_{\varphi_R^{\mathrm{out}}}(U_R)\to\Gamma_\varphi(U).
\qquad}
\tag{9e}
$$

The corresponding energy argument is the aligned many-output construction in [chiral-absorption.md](chiral-absorption.md). At each fixed \(R\), extract \(O(L/R)\) outputs from a translation-invariant tangent input, align their protected cores, and average their density matrices. Total collar and absorption cost is bounded per output. Divide the total excess bound by the number of outputs and take \(L\to\infty\) first. The one remainder disappears in that limit, and the resulting normal \(R\)-block density has energy at most \(e_*R+O(1)\). Equation (9a) then makes its one-sided positive amplitude tangent as \(R\to\infty\). This uses the averaged physical output; it does not infer a fixed-block bound directly from an unaveraged \(o(L)\) remainder.

Thus the input-state, channel, exhaustion, and energy interfaces are provided by the actual construction. The target coefficient affinity in (9e) is matched with the physical gauge-conditioned square-root pairing in [canonical-primary-realization.md](canonical-primary-realization.md), using the normal coefficient representation of the actual block density. It is not replaced by a gauge-averaged chiral affinity. That comparison makes the canonical joining admissible on every fixed retained primary and extends it to bounded chiral pairs. Its strictness remains the separate global primary-support question.

## A faithful normal joining map can propagate current equality

There is also a useful replacement for an a priori commutant-duality argument. Suppose a chiral marginal is a faithful normal state \(\varphi\) on a von Neumann algebra \(M\), and a doubled joining \(\chi\) is separately normal with both marginals equal to \(\varphi\). In the standard representation of \(\varphi\), each positive right slice of \(\chi\) is bounded by a scalar multiple of \(\varphi\). The commutant Radon–Nikodym construction therefore gives a normal unital CP map from the right copy into \(M'\). Identifying that copy with \(M^{\mathrm{op}}\) through the canonical modular conjugation yields a normal \(\varphi\)-preserving UCP map \(\mathcal T:M\to M\), with

$$
q_\chi(A,B)=q_\varphi(A,\mathcal T(B)).
\tag{10}
$$

Here \(q_\varphi\) is the canonical standard-form pairing. The existence of this map uses faithful **global normality** in the specified chiral representation, rather than only local normality of its restrictions. The relevant commutant-map framework is [Araki's normal positive-map construction](https://doi.org/10.2977/prims/1195193145); the canonical purification is characterized by [Woronowicz's exact (j)-positive extension](https://doi.org/10.1007/BF01645776).

If \(q_\chi\) is reflection positive and dominated by \(q_\varphi\), its implementation on the canonical pairing Hilbert space is a positive self-adjoint contraction. Thus equality

$$
q_\chi(J,J)=q_\varphi(J,J)
\tag{11}
$$

for a bounded Hermitian current generator gives \(\mathcal T(J)=J\). Kadison and state preservation then imply

$$
\mathcal T(J^2)-J^2\geq0,
\qquad
\varphi(\mathcal T(J^2)-J^2)=0.
$$

Faithfulness makes the difference zero, so \(J\) is in the multiplicative domain of \(\mathcal T\). Equality consequently extends to all bounded words in such generators. If they generate \(M\), normality gives \(\mathcal T=\mathrm{id}\) and the joining is canonical.

This is a genuine propagation mechanism once its premises hold. For the actual unbounded current packets, the corresponding second-moment and domain passage must be supplied before using (11); a sandwiched infinitesimal defect cannot simply be declared to fix bounded current unitaries. More basically, the canonical joining must be an admissible physical competitor before ground minimality can force its current-energy difference to vanish. Neither global faithful normality nor that admissibility has been proved by local normality alone.

## What purity and finite index do not replace

For commuting left and right algebras \(M_L,M_R\), purity of their joint state gives

$$
(M_L\vee M_R)'=\mathbb C I.
$$

It follows that both are factors and that \(M_R\subseteq M_L'\) is an irreducible inclusion. This does not identify \(M_R=M_L'\), nor bound the index of that inclusion. The known conformal index concerns fermion/current inclusions on proper intervals; it is a different inclusion from this thermodynamic left–right commutant comparison. Exactness is an explicit premise in the canonical purification characterization, not a consequence inferred here from purity.

A finite-index CP inequality also has the wrong form for a direct primary-pair lower bound. If a state-preserving conditional expectation \(E\) is implemented on the standard (L^2) space, that implementation is a projection. Its reflected form can vanish on \(\ker E\), including charged primary channels, even when \(E-c\,\mathrm{id}\) is completely positive. The CP difference concerns positivity of operators; it is not the reflection-form inequality \(q_E\geq c q_\varphi\). In the present inclusion the Haar expectation actually annihilates the nontrivial primary branch, so its CP index summand cannot be reused as the desired primary-pair lower bound.

Finally, Borchers–Arveson positivity does give a pure-ground-state statement, but does not preserve the needed joining data automatically. In a ground GNS representation the minimal internal positive implementer and its positive commutant remainder both fix \(\Omega\); cyclicity makes the remainder trivial. Thus the time implementer belongs to the represented algebra, and dominated components are again ground states. This is the ground-state face mechanism; see [Borchers–Arveson in Theorem 2.1 of Ground state representations](https://doi.org/10.1007/s00208-022-02531-4). Pure ground components therefore exist in the ground-state face. Their membership in the particular physical tangent class, preservation of the chiral RP joining, and preservation of the selected marginal are separate requirements. Spatial ergodicity is not substituted for purity or factorality here.

The actual proper-block channel and one-sided energy comparison provide physical positive tangent competitors using one prescribed inductive chiral marginal. Their target coefficient affinities converge by (9e); the subsequent canonical realization completes their identification with the physical shared-gauge pairing. Nonzero affinity still requires a nonzero compressed primary in the global support. Local faithfulness, pure-ground selection, and the local conformal index do not supply that last statement.
