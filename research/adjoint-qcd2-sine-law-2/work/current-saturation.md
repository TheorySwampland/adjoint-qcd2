# Current-induced exclusion of oscillator-parity saturation

Date: 2026-10-29. Status: the SU(2) oscillator-parity support penalty now extends from the frozen current model to the actual inherited massless gauge domain. It also has a quantitative Hilbert–Schmidt stability version: a normalized positive neutral scalar-current vector with excess energy at most $\delta g^2L$ stays a fixed distance from either oscillator-parity support as $\delta\to0$, uniformly for $L\geq g^{-1}$. The construction uses an actual current-induced completely positive bridge, weighted radial Hardy control and center projection of its output. It does not require oscillator parity to be a global symmetry. This excludes one concrete saturation mechanism; a small extensive mass Gram pairing does not yet imply proximity to either parity support. Bulk neutral nonvanishing therefore remains open.

## Reduced state class and fixed chart

The all-rank reduction in [mass-saturation.md](mass-saturation.md), equations (G1)–(G8), makes neutral nonvanishing equivalent to obtaining a nonzero extensive Gram pairing of a positive scalar-current tangent family. At SU(2), the constrained neutral minimum is exactly the scalar-current minimum. Work at this rank and write

$$
X(h)\in\mathcal S_2(V_\rho),\qquad X(h)\geq0,
\qquad \int_0^1J(h)\|X(h)\|_2^2\,dh=1,
\tag{1}
$$

with residual Cartan neutrality and current-center character zero. Set

$$
h_L=H_{0,L}^{\mathrm{loc}}-E_*(L)\geq0,
\qquad s=g^2L.
\tag{2}
$$

All scalar subtractions are the common physical-local ones already fixed in this unit. The zero-mass high-mode rotation is the identity. As explained at the beginning of [ramond-current-factor.md](ramond-current-factor.md), the massless fixed Ramond chart has zero radial connection, canonical fixed current modes, and the inherited gauge and center transitions. No massive-frame Berry connection is silently discarded.

Let $\Pi=(-1)^{\mathcal N_{\mathrm{osc}}}$ count nonzero Ramond oscillators, and set $p_\pm=(I\pm\Pi)/2$. The support condition investigated here is

$$
X=p_\pm Xp_\pm
\quad\text{almost everywhere in this fixed alcove chart}.
\tag{3}
$$

It is a well-defined hypothesis about a physical section. It is **not** a claim that $\Pi$ commutes with the full center action. In the ungraded SU(2) Ramond current representation, $\Pi=-2\sqrt2 iF_0^1F_0^2F_0^3$, so it is a bounded finite-CAR operator in this chart. It commutes with zero-mode color and with affine grade.

The fixed-$g$ comparison form $\mathcal R_g$ consists of the smooth-reference free excitation form, the radial form and the positive current modes through a sufficiently large fixed physical scale. The estimates already used in [bulk-mass-bound.md](bulk-mass-bound.md) give

$$
\mathcal R_g[X]\leq C\bigl(h_L[X]+s\|X\|^2\bigr),
\qquad L\geq g^{-1}.
\tag{4}
$$

An upper form estimate by $C(\mathcal R_g+s)$ is used below as well. To retain this side of the estimate, keep the hard normal-ordered annihilation squares instead of dropping them: Sugawara bounds them by the free form, the paired creation cross uses the summable $n^{-3}$ tail, and the fixed-reference weighted-CAR correction square is bounded by $C(F_g+s)$. Thus the hard renormalized tail has absolute form bound $C(F_g+s)$ at the fixed physical split. No divergent raw Coulomb energy is inserted in this comparison.

## The bounded mode-two bridge

The part of a positive Fourier current odd under $\Pi$ is

$$
B_n^a=-i\epsilon^{abc}F_0^bF_n^c,
\qquad n>0.
\tag{5}
$$

Use $n=2$, so every root-shifted denominator stays away from zero. Define

$$
\mathcal B_2(X)=\sum_a\left(
B_2^aXB_2^{a\dagger}+B_2^{a\dagger}XB_2^a\right).
\tag{6}
$$

This is a bounded completely positive superoperator. The finite CAR computation in equations (P1)–(P5) of mass-saturation.md gives

$$
\sum_a\{B_2^{a\dagger},B_2^a\}
=3I-\sigma\cdot\mathsf j_2\geq2I,
\qquad
\boxed{\|\mathcal B_2(X)\|_2\geq\frac18\|X\|_2\quad(X\geq0).}
\tag{7}
$$

The lower norm bound remains valid with any spectator Hilbert space: the zero spin and mode-two oscillators form a factor of dimension $16$, and their positive partial trace gives the factor $2/16$. It therefore applies pointwise to every holonomy section, without assuming a thermal or factorized current state.

For a section satisfying (3), $T=\mathcal B_2(X)$ is positive and lies in the opposite parity block pointwise. Hence $\langle X,T\rangle=0$. Its residual Cartan neutrality follows from full zero-mode color covariance of (6).

## The bridge preserves the actual form domain

The fact that (6) is bounded is not by itself a domain statement. The current and radial estimates needed here are uniform in circumference.

The affine Ward relation

$$
[J_m^a,F_n^b]=i\epsilon^{abc}F_{m+n}^c
\tag{8}
$$

makes the first current commutator of the finite-CAR map (6) a bounded superoperator, with a bound independent of $m,L$. Consequently a retained charge mode obeys

$$
\|Q_m\mathcal B_2(X)\|
\leq C\|Q_mX\|+C\|X\|.
\tag{9}
$$

For a soft root charge $Q_\mathrm{s}$ with covariant denominator $u(h)$ vanishing at one wall, the second term in the divided version of (9) is $C\|X/u\|$. Weighted radial Hardy supplies

$$
\int_0^1\frac{J(h)}{\operatorname{dist}(h,\partial\mathcal A)^2}\|X(h)\|_2^2\,dh
\leq C\left[
\int_0^1J(h)\|\partial_hX(h)\|_2^2\,dh+\|X\|^2\right].
\tag{10}
$$

Both the soft electric form and the radial form carry the same factor $g^2L$. Thus this bounded soft-charge remainder costs at most $C\mathcal R_g[X]+Cs\|X\|^2$; it is not an uncontrolled inverse-wall singularity. At the wall where (6) is zero-mode color equivariant, the corresponding commutator is already zero, but that extra cancellation is unnecessary for (10).

The map is constant in $h$, so its radial derivative is bounded by the input radial derivative. Its finite CAR modes have smooth-reference energy $O(g)$ for $L\geq g^{-1}$. Summing (9) for the hard positive modes and using the same hard-tail reference bound as in (4) therefore gives

$$
\boxed{
\mathcal R_g[\mathcal B_2X]
\leq C\bigl(\mathcal R_g[X]+s\|X\|^2\bigr).
}
\tag{11}
$$

The wall-capacity theorem identifies interior equivariant reconstruction with the inherited global physical form domain. There is no additional nonzero trace at a Weyl wall that (6) must preserve. Residual Cartan neutrality, the divided-soft-charge bound and the radial bound are the needed conditions. One may first apply the map on the interior core, reconstruct the section by its Weyl/coroot rules, and then use (10)–(11) and closure. The bridge is not required to commute with the center; that is corrected at its output below.

## A negative energy cross term at every holonomy

At SU(2), normalize the Cartan interval so each root shift lies in $[-1,1]$. The mode-two inverse-square coefficients are bounded below by

$$
w_2(h)\geq\frac{s}{36\pi^2}.
\tag{12}
$$

The precise numerical bound uses the current normalization of current-gluing-response.md; a fixed positive conversion factor does not affect the conclusion.

Let $X$ satisfy (3) and $T=\mathcal B_2X$. Every one-chiral anticommutator term has zero cross form between these two positive orthogonal-support fields. Their radial cross term is zero too: the two support projectors are constant in the massless chart, so the derivatives stay in opposite blocks. Common scalar terms vanish for the same orthogonality reason.

Each negative completely positive current jump has nonpositive pairing with $T$. At mode two, the part even under $\Pi$ stays in the original diagonal block, the mixed terms are off-diagonal, and the odd part is precisely (6). Keeping this one contribution and using (12) gives

$$
\boxed{
q_{L,0}(X,T)
\leq-\frac{s}{36\pi^2}\|T\|^2.
}
\tag{13}
$$

The calculation is first made with finitely many adjoint-paired current modes, retaining their common scalar subtraction, then passed through the convergent form limit. Root-dependent coefficients remain positive and their lower bound is uniform over the entire alcove. No frozen-holonomy approximation remains in (13).

## Center projection of the output

Let $\mathcal C$ be the current-center involution, and set $P_{\mathcal C}=(I+\mathcal C)/2$. It commutes with the massless operator and preserves the positive current cone. The input has $\mathcal CX=X$. Define

$$
Y=\frac{P_{\mathcal C}T}{\|P_{\mathcal C}T\|}.
\tag{14}
$$

Cone positivity gives a lower norm bound even when the center carries the first bridge into a different oscillator-parity frame:

$$
\|P_{\mathcal C}T\|^2
=\tfrac12\left(\|T\|^2+\langle T,\mathcal CT\rangle\right)
\geq\tfrac12\|T\|^2\geq\frac1{128}.
\tag{15}
$$

Both $\langle X,P_{\mathcal C}T\rangle=\langle X,T\rangle=0$ and $q(X,P_{\mathcal C}T)=q(X,T)$ follow from center invariance of $X$. Since $\|P_{\mathcal C}T\|\leq\|T\|$, (7) and (13) imply

$$
\boxed{
\langle X,Y\rangle=0,
\qquad h_L(X,Y)\leq-\frac{s}{288\pi^2}.
}
\tag{16}
$$

The comparison state $Y$ is normalized, positive, physical and in sector zero. Equations (4), (11), (15), the hard-tail upper bound, and $h_L[X]\leq s$ give

$$
h_L[Y]\leq C_*s
\tag{17}
$$

with $C_*$ independent of $L,g$. Positivity of $h_L$ on $(X+tY)/\sqrt{1+t^2}$ now yields

$$
0\leq h_L[X]+C_*t^2s-\frac{2t}{288\pi^2}s.
$$

One fixed sufficiently small $t>0$ proves

$$
\boxed{
h_L[X]\geq\varepsilon_*g^2L
\quad\text{if }X\geq0,\ \|X\|=1,\ \mathcal CX=X,
\ X=p_\pm Xp_\pm,
\quad L\geq g^{-1}.
}
\tag{18}
$$

Inputs already satisfying $h_L[X]>s$ obey the same bound after decreasing $\varepsilon_*\leq1$. This is a genuine gauge-domain variational exclusion of exact fixed oscillator-parity tangent states. It uses the center projection only on the output and never assumes a global parity symmetry.

## An interior operator-domain bound

A stronger statement permits an ordinary Hilbert–Schmidt error in the support condition. It needs a bounded **operator** commutator after an interior cutoff, rather than only the form bound (11).

Fix $p=p_+$ or $p_-$, and let $\chi$ be a smooth nonnegative scalar cutoff supported in the regular alcove interior. Define the bounded map on current sections

$$
\mathcal A_\chi(X)=\chi\,\mathcal B_2(pXp).
\tag{19}
$$

Both this map and its Hilbert-space adjoint preserve the form domain by the finite-CAR and Hardy argument. The first and second same-mode Ward commutators of its finite-CAR part are bounded superoperators uniformly in the current index. This includes $p$, since $\Pi$ is a product of the three zero modes. For an adjoint-paired current square, the commutator with that part is therefore bounded on a form vector by

$$
C\bigl(\|Q_mX\|+\|Q_m^\dagger X\|+\|X\|\bigr).
\tag{20}
$$

The sum with inverse-square coefficients converges absolutely in Hilbert-space norm. Up to the fixed physical split $M\asymp gL$, Cauchy–Schwarz uses the positive retained current form. Above it, the standard current energy bound gives

$$
\|Q_mX\|+\|Q_m^\dagger X\|
\leq C\left[\sqrt m\,\|X\|+\sqrt{LF_g[X]}+gL\|X\|\right].
\tag{21}
$$

Hence the high sum is bounded using $\sum_{m>M}m^{-3/2}=O(M^{-1/2})$ and $\sum_{m>M}m^{-2}=O(M^{-1})$. Soft denominators are bounded on the support of $\chi$. The rotor commutator differentiates only $\chi$, and its first-derivative term is controlled by the radial part of $\mathcal R_g$. Free finite-mode commutators cost $O(L^{-1})$, which is bounded by $s$ in the stated range. Together these give

$$
\boxed{
\|[H_{0,L}^{\mathrm{loc}},\mathcal A_\chi]X\|
\leq C_\chi\left[s^{1/2}\mathcal R_g[X]^{1/2}+s\|X\|\right].
}
\tag{22}
$$

Equation (22) initially represents a form commutator by a Hilbert-space vector. If $X\in D(H_0)$, form-domain preservation of $\mathcal A_\chi$ and its adjoint gives, for every form test $\psi$,

$$
q(\psi,\mathcal A_\chi X)
=q(\mathcal A_\chi^\dagger\psi,X)
+\langle\psi,[H_0,\mathcal A_\chi]X\rangle.
$$

The representation theorem consequently places $\mathcal A_\chi X$ in $D(H_0)$ and proves the ordinary operator identity there. This avoids assuming an unjustified finite-grade operator core. It also explains the role of the interior cutoff: the uncut bridge was proved to preserve the form domain, while its raw $u^{-2}$ wall action need not preserve the operator domain.

## Quantitative exclusion of approximate parity support

Let $X\geq0$ be normalized and center neutral, with

$$
h_L[X]\leq\delta s,\qquad0\leq\delta\leq\delta_0,
\tag{23}
$$

for a fixed small $\delta_0$. Apply the positive, center-preserving heat operator for time $s^{-1}$ and normalize:

$$
X_t=\frac{e^{-h_L/s}X}{\|e^{-h_L/s}X\|}.
\tag{24}
$$

Elementary spectral inequalities give

$$
\|X_t-X\|\leq C\sqrt\delta,
\qquad h_L[X_t]\leq C\delta s,
\qquad \|h_LX_t\|\leq C\sqrt\delta\,s,
\qquad \mathcal R_g[X_t]\leq C_0s.
\tag{25}
$$

The heat time shrinks with volume. No spectral gap or fixed-volume ground projection is used.

Choose a fixed wall distance $\epsilon>0$ and $\chi=\chi_\epsilon$ equal to one outside the $2\epsilon$ wall collars and zero within the $\epsilon$ collars. Hardy and (25) give

$$
\int_{\operatorname{dist}(h,\partial\mathcal A)<2\epsilon}
J(h)\|X_t(h)\|_2^2\,dh\leq C_0'\epsilon^2.
\tag{26}
$$

Fix $\epsilon$ small enough that this is at most $1/4$. Put

$$
Z=pX_tp,\qquad W=X_t-Z,\qquad w=\|W\|,
\qquad T=\chi_\epsilon\mathcal B_2(Z),
\qquad Y=P_{\mathcal C}T.
\tag{27}
$$

The map $X\mapsto pXp$ is an orthogonal Hilbert–Schmidt projection. Thus $\|Z\|^2=1-w^2$, and the cutoff retains at least $3/4-w^2$ of that squared norm. For $w\leq1/2$, the cross-form calculation (13), now with its nonnegative cutoff, gives a fixed $a_0>0$ such that

$$
h_L(Z,T)=q_{L,0}(Z,T)
\leq-\frac{s}{36\pi^2}\int J\chi_\epsilon\|\mathcal B_2Z\|_2^2
\leq-a_0s.
\tag{28}
$$

Although $Z$ need not be center neutral, the original smoothed input is. Therefore $h_L(X_t,Y)=h_L(X_t,T)$. Equations (22) and (25) show that $T=\mathcal A_{\chi_\epsilon}X_t$ belongs to the operator domain and obeys

$$
\|h_LT\|\leq C_\epsilon s,
\qquad h_L[Y]\leq C_\epsilon s.
\tag{29}
$$

The first bound permits the support error to be measured in the ordinary Hilbert–Schmidt norm:

$$
h_L(X_t,Y)
=h_L(Z,T)+\langle W,h_LT\rangle
\leq-a_0s+C_\epsilon ws.
\tag{30}
$$

On the other hand, positivity of $h_L$ and (25), (29) give

$$
|h_L(X_t,Y)|\leq
\sqrt{h_L[X_t]h_L[Y]}
\leq C_\epsilon'\sqrt\delta\,s.
\tag{31}
$$

Combining these two inequalities yields $w+\sqrt\delta\geq c>0$. If $w>1/2$ the same conclusion is immediate. Finally,

$$
w\leq\|X-pXp\|+2\|X_t-X\|.
$$

Thus there are rank-two constants $c_*,\delta_0>0$, independent of $L,g$, such that

$$
\boxed{
\|X-p_\pm Xp_\pm\|_2+\sqrt\delta\geq c_*,
\qquad h_L[X]\leq\delta g^2L,
\qquad L\geq g^{-1}.
}
\tag{32}
$$

The norm includes holonomy integration. This rules out even Hilbert–Schmidt approximation of a scalar-current tangent family by either fixed oscillator-parity support. The operator-domain cutoff and shrinking-time smoothing are auxiliary proof operations; neither changes the Hamiltonian or the ordered tangent limit.

## What remains between this exclusion and a mass bound

For a scalar positive current family, the physical-band mass pairing is a nonnegative sum of single-fermion sandwiches. A small value does not imply closeness to one of the projectors $p_\pm$ used in (32). Already in a finite CAR block, the color-invariant code with oscillator number $0$ modulo $3$ has zero compression of every single annihilator and creator while containing both parities. More general supports can exploit excursions through the complementary subspace, as equation (S2) of mass-saturation.md makes explicit. This algebraic example is not asserted to have low gauge-theory energy; it identifies the missing implication.

The separate [supercharge-sign construction](supercharge-support.md) gives a stronger scoped example: at frozen trivial holonomy and without a physical center condition, its thermal sign split has vanishing mass Gram density and only $O(g)$ total energy cost relative to the unsplit thermal comparator. It does not approach the known ground density automatically. In a covariant SU(2) realization the current supercharge factor is center odd, so enforcing neutral center covariance can instead restore the omitted cross-sign mass pairing. This makes the center condition a substantive part of any saturation classification.

A parity split excluding a number of low modes that grows with $L$ is also outside (32). Its current-odd part contains exchange terms at the moving mode boundary, and the finite-CAR constants used in (20) need not stay uniform. Those terms could supply a useful additional penalty, but no uniform estimate for every such support has been proved here.

The related local-refresh construction acts on a fixed physical collar. Its cubic or bilinear current algebra can mix local even-CAR states, but the zero-mode part of one localized current carries a factor $L^{-1/2}$. Consequently its fixed-collar parity-transfer strength does not automatically reproduce the order-$g^2L$ coupling in (13). A direct truncation of global current noise to a local CAR block also retains exterior cross terms; positivity of the truncated block alone is not a minorization of the actual full map.

Finally, [local-normal-tangent.md](local-normal-tangent.md) supplies normal finite-circle realizations of fixed physical joint observables. It does not identify their internal chiral canonical purification. For $\rho=X^2$ and a local chiral mode $F$, square-root affinity is increased by a partial trace:

$$
\operatorname{Tr}\sqrt{\operatorname{Tr}_B\rho}\,F\,
\sqrt{\operatorname{Tr}_B\rho}\,F^\dagger
\geq
\operatorname{Tr}X(F\otimes I)X(F^\dagger\otimes I).
\tag{33}
$$

A pure entangled two-block state can have zero right side and a strictly positive left side. Therefore local normality or faithfulness of the marginal cannot lower-bound the global current Gram by itself. In the all-rank scalar reduction the increase of Gram came with a proved decrease of the actual energy; that accompanying energy statement is not available for an arbitrary local canonical purification with exterior retained.

The new theorem is the full-domain, quantitatively stable exclusion (32). To prove neutral nonvanishing one still needs to show that a vanishing physical-band Gram density forces some support mechanism excluded by an actual current-energy inequality, or construct a different extensive overlap witness within the tangent class. The zero expectation of an arbitrary chiral branch is not the zero neutral minimum addressed by that target.
