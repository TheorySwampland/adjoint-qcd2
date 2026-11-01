# Local primary repair and its spatial dilution

Status: an exact all-rank primary-repair identity and a spatial obstruction for the actual anchored CAR state. A single primary refresh converts a two-primary canonical return into one-primary affinity. If the original translation-invariant state detects every primary, however, the spatial Cesàro mean of that return is necessarily zero. Thus the bounded-cost local repair does not by itself produce a homogeneous mass witness. A separate current-support statement below is conditional on membership of the support in the current bidual and, where stated, strong current reduction. No nonzero bulk coefficient is proved.

## Canonical support and a binary refresh

Let \(\varphi\) be an even translation-invariant anchored coefficient state obtained from the physical construction in [canonical-primary-realization.md](canonical-primary-realization.md). Suppose

\[
pUp=0,\qquad p=s(\varphi),
\tag{1}
\]

for every normalized real compact primary \(U=\sqrt2\,\psi(f)\). Under \(\beta_0=0\), that theorem establishes (1) for every admitted neutral tangent lift. All support and canonical-vector operations below occur in the common universal standard form; no trace-class infinite-volume density is assumed.

Fix another normalized compact real primary \(V\), and write

\[
\varphi_V=\varphi\circ\operatorname{Ad}V,\qquad
\sigma_t=(1-t)\varphi+t\varphi_V,\qquad 0<t<1.
\]

The support of \(\varphi_V\) is \(VpV\), orthogonal to \(p\) by (1). The representing natural vectors therefore add exactly:

\[
\xi_{\sigma_t}
=\sqrt{1-t}\,\xi_\varphi+\sqrt t\,VJVJ\xi_\varphi.
\tag{2}
\]

For a unitary \(W\), use
\(\Gamma_\varphi(W)=\langle\xi_\varphi,WJWJ\xi_\varphi\rangle\).
For real primaries, the CAR give

\[
VUV=2(f,g)_{\mathbb R}V-U.
\tag{3}
\]

This is again a normalized real primary. Hence both diagonal terms in the affinity of (2) vanish. The two cross terms are \(\Gamma_\varphi(UV)\) and \(\Gamma_\varphi(VU)\); they agree because \(VU=(UV)^*\) and canonical affinity is unchanged by inversion. Consequently

\[
\boxed{\qquad
\Gamma_{\sigma_t}(U)
=2\sqrt{t(1-t)}\,\Gamma_\varphi(UV).
\qquad}
\tag{4}
\]

The right side is nonnegative. In particular, a nonzero two-primary compression \(pUVp\) supplies positive one-primary affinity after the binary repair. At \(U=V\), its value is exactly \(2\sqrt{t(1-t)}\). This is stronger than a support-only assertion and holds in arbitrary von Neumann type.

The conclusion does not require the support to reduce any current. It also does not say that the repaired state is translation invariant or a physical ground state.

## The gauge-compatible color operation

An individual anchored color primary is not a gauge-invariant physical unitary. The actual local density operation uses its full adjoint color multiplet \(V_a=\sqrt2\,\psi_a(f)\), \(d=N^2-1\):

\[
\chi_t=(1-t)\varphi+\frac td\sum_{a=1}^{d}
\varphi\circ\operatorname{Ad}V_a.
\tag{5}
\]

The Wilson-dressed physical implementation, its right-chiral screening, and its complete energy estimate are the inherited [primary refresh](primary-refresh-energy.md) and [chiral absorption](chiral-absorption.md). For a fixed packet width of order \(g^{-1}\), its known cost is \(O_N(tg)\), independent of the long circumference. It retains the neutral center and parity. Equation (5) is its left coefficient marginal, with the anchor and color sum retained.

For each color \(a\), the subfunctional
\((1-t)\varphi+(t/d)\varphi_{V_a}\) is dominated by \(\chi_t\). Monotonicity of canonical affinity in each positive argument and the unnormalized form of (4) give

\[
\boxed{\qquad
\Gamma_{\chi_t}(U)
\geq2\sqrt{\frac{t(1-t)}d}\,
\Gamma_\varphi(UV_a).
\qquad}
\tag{6}
\]

No orthogonality is asserted between the different \(V_a pV_a\). Their overlaps are themselves two-primary returns; replacing the square root of their sum by a sum of square roots would be incorrect.

Thus a gauge-compatible local operation really can repair the code at one location. Its known finite energy cost preserves vanishing *energy density* for a single insertion. That fact does not make its unaveraged local limit a homogeneous ground state.

## An exact Cesàro obstruction

Let \(V_x=\tau_x(V)\), and define
\(\sigma_{t,x}=(1-t)\varphi+t\varphi\circ\operatorname{Ad}V_x\).
For a fixed local even CAR observable \(a\), graded locality gives \(V_xaV_x=a\) whenever the packet is disjoint from its support. For an odd \(a\), the conjugate is \(-a\), whose expectation is still zero because \(\varphi\) is even. Hence the spatially averaged state

\[
\overline\sigma_{t,R}
=\frac1{2R}\int_{-R}^{R}\sigma_{t,x}\,dx
\tag{7}
\]

converges to \(\varphi\) on every local CAR polynomial and then, by norm density, on the full anchored CAR algebra. For a fixed local test the discrepancy is bounded by its overlap fraction, \(O(R^{-1})\). Translation invariance of \(\varphi\) identifies this with averaging translations of the single repaired state.

Canonical affinity is concave under forgetting a classical preparation record. Therefore

\[
\Gamma_{\overline\sigma_{t,R}}(U)
\geq\frac1{2R}\int_{-R}^{R}
\Gamma_{\sigma_{t,x}}(U)\,dx
=2\sqrt{t(1-t)}
\frac1{2R}\int_{-R}^{R}\Gamma_\varphi(UV_x)\,dx.
\tag{8}
\]

There is no appeal to continuity of global affinity under weak state convergence. Instead take an increasing family of finite CAR matrix algebras containing \(U\) and exhausting the coefficient algebra. On each one, (7) converges in state norm and its finite-dimensional affinity is continuous. Restriction increases affinity, so

\[
\limsup_{R\to\infty}\Gamma_{\overline\sigma_{t,R}}(U)
\leq\Gamma_{\varphi|\mathfrak C_n}(U).
\]

The monotone canonical restriction theorem used in [canonical-joining-comparison.md](canonical-joining-comparison.md) sends the right side down to \(\Gamma_\varphi(U)=0\). Combining this squeeze with (8) proves

\[
\boxed{\qquad
\lim_{R\to\infty}\frac1{2R}
\int_{-R}^{R}\Gamma_\varphi(UV_x)\,dx=0.
\qquad}
\tag{9}
\]

Smooth packet translations are norm continuous in the CAR norm, so the state integrals and their finite-mixture approximations are legitimate. The classical-record argument can equivalently be made first for finite convex sums.

The return in (9) is nonnegative and can be nonzero at every fixed separation. Equation (9) asserts neither pointwise decay nor vanishing of the two-primary operator compression. It says that the exact local repair mechanism has no persistent spatial mean under the primary-code hypothesis.

The same argument applies to the actual color-averaged operation (5). Averaging a fixed local refresh over space returns the original homogeneous coefficient state. The known sparse multi-packet protocol likewise makes no new homogeneous state when its total mixing weight per unit length tends to zero: the difference on a fixed local test is bounded by the expected fraction of packets intersecting that test. The available additive energy upper bound certifies that sparse regime. It does not prove that every positive-density protocol has a positive energy cost, and no such converse is inferred.

## What a current-fixed operation can change

There is a separate useful support statement, with an explicit premise. Let \(\mathfrak B\subset\mathfrak C\) be the current coefficient subnet and suppose

\[
p\in\mathfrak B^{**}\subset\mathfrak C^{**}.
\tag{10}
\]

If a unital completely positive map \(\Phi\) fixes \(\mathfrak B\) pointwise, its normal bidual extension fixes \(p\). Therefore

\[
(\varphi\Phi)(p)=1,\qquad
s(\varphi\Phi)\leq p.
\tag{11}
\]

Thus (1) persists for its output. This applies to the actual normalized current-fixing cups once their coefficient realization and (10) are in place. Finite compositions and convex mixtures give the same conclusion. The argument concerns the state support, not merely equality of finitely many current expectations.

If, more strongly, \(p\) is central in the current bidual, current Kraus operations preserve its corner as well. A bounded normal operator in the current commutant also commutes with \(p\); a multiplicity-Clifford operation with such an implementation cannot move the support. These statements do not cover a purported Clifford operation that has no normal thermodynamic realization in that representation.

Neither (10) nor strong centrality is inferred here from a formal equation \(qS\xi_\varphi=0\) for an unbounded current. The actual Haar-invariance and strong-reduction premises must be supplied separately. A weak quasilocal limit can also leave a specified normal folium; a support-preserving normal protocol is not a theorem that every thermodynamic limiting protocol stays in that corner.

## Consequence for the remaining task

A two-primary return can indeed be converted into one-primary canonical compression by a bounded local refresh, with a known physical color-averaged implementation. Equations (4) and (6) quantify that conversion exactly. Equation (9) explains why this repair does not automatically become an extensive mass witness: its spatial average is forced to disappear if every original primary is detected.

To obtain a contradiction from this route, one would need an actual dynamical lower bound on a persistent two-primary return, or a homogeneous support-changing operation whose tangent energy and normal-folium return are established. Current-fixed cups cannot provide that repair under (10). The existing local current coherence controls short-distance two-error returns and does not supply the long-distance lower bound in (9). No new counterexample, nonvanishing theorem, or sine-law conclusion is claimed.

