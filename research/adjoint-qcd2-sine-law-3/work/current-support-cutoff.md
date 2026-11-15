# Current support and a positive-energy cutoff

Status: a sufficient state-specific criterion for upgrading the proved current-vector constraint to strong current reduction. The criterion is domination of positive-energy spectral cutoffs by the original state; a comparison generator in the state's centralizer is a sufficient special case. The actual affine current representation supplies the relevant energy bounds and core theorem, but the required cutoff domination has not been proved for an infinite-volume tangent lift. No strong reduction or mass nonvanishing is claimed.

Update, 2026-11-15: the alternative [finite mixing-slope theorem](current-jensen-support.md) now proves the actual strong current reduction without constructing the comparison cutoffs studied here. This note remains a sufficient criterion, rather than an outstanding prerequisite for that reduction. Primary-sector return is still required for nonvanishing.

## The input vector constraint

Let \((M,\mathcal H,J,\mathcal P)\) be the canonical standard form of an admitted anchored chiral coefficient lift, let \(\xi=\xi_\varphi\), and write \(p=s(\varphi)\). For each actual Hermitian smooth compact current packet \(S\), the [physical current-loop theorem](current-loop-defect.md) proves

\[
\xi\in\operatorname{Dom}S,\qquad (1-p)S\xi=0.
\tag{1}
\]

Affiliation implies that every bounded \(b'\in M'\) preserves \(\operatorname{Dom}S\) and commutes there with \(S\). Thus

\[
\mathcal D_\varphi=M'\xi\subset p\mathcal H\cap\operatorname{Dom}S,
\qquad (1-p)S\mathcal D_\varphi=0,
\qquad\overline{\mathcal D_\varphi}=p\mathcal H.
\tag{2}
\]

The last density is ordinary Hilbert-space density. It is not graph density for \(S\).

## A spectral-cutoff criterion

Suppose a positive self-adjoint operator \(L\) affiliated with \(M\) satisfies the following conditions for the packet under consideration.

* \(\operatorname{Dom}L\subset\operatorname{Dom}S\) is a core for the specified self-adjoint current \(S\).
* There is \(C_S<\infty\) with \(\|S\eta\|\leq C_S\|(1+L)\eta\|\) on \(\operatorname{Dom}L\).
* For every integer \(n\geq1\), the spectral cutoff \(E_n=\mathbf1_{[0,n]}(L)\) obeys

\[
\boxed{\qquad
\varphi(E_n a E_n)\leq c_n\varphi(a)
\quad\text{for all }a\in M_+,
\qquad c_n<\infty.
\qquad}
\tag{3}
\]

The constants \(c_n\) may grow arbitrarily with \(n\). No uniform inverse-density estimate or exponential moment of \(\xi\) is required by this criterion.

Equation (3) has a useful exact vector interpretation:

\[
E_n\xi=b'_n\xi
\quad\text{for some }b'_n\in M',\qquad
\|b'_n\|\leq\sqrt{c_n}.
\tag{4}
\]

To prove this, define on \(M\xi\)

\[
T_n(a\xi)=aE_n\xi.
\]

The squared-norm inequality needed for this map is precisely (3) with \(a^*a\). It extends to a bounded operator on \(\overline{M\xi}\), commutes with the represented left algebra, and extends by zero on the invariant orthogonal complement to an element of \(M'\). Taking \(a=1\) gives (4). Conversely, (4) immediately implies (3).

Equation (4) also proves

\[
E_n\mathcal D_\varphi\subset\mathcal D_\varphi.
\tag{5}
\]

Indeed \(E_n b'\xi=b'E_n\xi=b'b'_n\xi\). Since \(E_n\) is bounded, (5) and density imply that it preserves \(p\mathcal H\). Its self-adjointness then gives \([E_n,p]=0\). In particular, \(p\) reduces \(L\).

For fixed \(n\), the energy bound gives \(\|SE_n\|\leq C_S(1+n)\). The set \(E_n\mathcal D_\varphi\) is dense in \(E_np\mathcal H\), and (1)–(2) vanish on it. Continuity therefore yields

\[
(1-p)SE_np=0.
\tag{6}
\]

If \(\eta\in p\operatorname{Dom}L\), then \(E_n\eta\to\eta\) in the graph norm of \(L\), hence also in the graph norm of \(S\). Passing to the limit in (6) gives

\[
(1-p)S\eta=0\qquad(\eta\in p\operatorname{Dom}L).
\tag{7}
\]

For \(\zeta\in(1-p)\operatorname{Dom}L\) and \(\eta\in p\operatorname{Dom}L\), symmetry of \(S\) now gives \(\langle\eta,S\zeta\rangle=\langle S\eta,\zeta\rangle=0\). Since \(p\operatorname{Dom}L\) is dense in \(p\mathcal H\), the opposite block vanishes too. Consequently

\[
Sp\eta=pS\eta\qquad(\eta\in\operatorname{Dom}L).
\tag{8}
\]

Here \(p\) preserves the displayed domain because it reduces \(L\). Finally \(\operatorname{Dom}L\) is a core for the actual \(S\), so its closure extends (8) to \(\operatorname{Dom}S\). The conclusion is

\[
\boxed{\qquad
[p,e^{itS}]=0\quad(t\in\mathbb R).
\qquad}
\tag{9}
\]

This proof constructs the needed graph approximation explicitly. It does not treat an ambient analytic vector as an invariant analytic domain.

## A centralizer version

A sufficient way to obtain (3) is for every \(E_n\) to belong to the centralizer of \(\varphi\). In that case \(E_n\) commutes with \(p\), and the block-diagonal decomposition of \(\varphi\) with respect to \(E_n\) gives

\[
\varphi(E_n a E_n)\leq\varphi(a)\qquad(a\geq0).
\tag{10}
\]

Equivalently, the standard-form identity is

\[
E_n\xi=JE_nJ\xi.
\tag{11}
\]

Thus (3) holds with \(c_n=1\). One can express this sufficient condition as invariance of \(\varphi\) under the inner dynamics \(a\mapsto e^{itL}ae^{-itL}\), with the positive implementer \(L\) affiliated with the same left algebra. An arbitrary standard implementation of an automorphism is not this hypothesis.

## The actual affine domain and the missing state input

For an integrable positive-energy affine current representation, the rotation/Sugawara generator supplies precisely the comparison domain used above. Smooth currents have a half-energy bound, and their specified closures are essentially self-adjoint on a core of that generator; see [Panebianco, *Loop groups and QNEC*, Proposition 6–7](https://arxiv.org/html/2011.10491v3). A stronger linear bound of the form used above follows immediately. The proof's heat regularization uses the positive rotation generator itself.

The local-stress alternative also retains an explicit domain premise: [Carpi–Tanimoto–Weiner, *Local energy bounds and strong locality in chiral CFT*, Theorem 3.4](https://arxiv.org/html/2103.16475) assumes a common core of its positive comparison operator. Local normality transfers affiliated local fields and local energy bounds. It does not establish (3) for the state's global support, nor identify \(M'\xi\) with that comparison core.

The finite-circle scalar ground is grade diagonal, so its own one-chiral grade cutoffs have the centralizer property. That fact is not a cutoff theorem in the limiting line representation. The inherited occupied grade is of order \((gL_{\rm circ})^2\), where \(L_{\rm circ}\) denotes circumference; fixed finite grade projections do not become a local exhausting family in that limit. No positive one-chiral grade generator affiliated with the limiting coefficient algebra has been identified by this argument.

The lifted state is invariant under spatial translations. This supplies a standard implementer fixing \(\xi\) and preserving \(p\mathcal H\); it does not identify that implementer with a positive affiliated one-chiral Sugawara generator. In particular, smoothing by the commutant alone preserves \(p\mathcal H\) but gives no left-current regularity unless a relation such as (4) or (11) is supplied.

The concrete remaining domain task is therefore to establish (3) for an actual local or global positive-energy comparison family having the stated current core, or to obtain another graph approximation with the same two properties: support preservation and transport of (2). The present physical second-moment theorem supplies neither domination nor that approximation. The argument narrows the needed input without adding it to the established current-support conclusion.
