# Functional calculus of the current mixing defect

Status: a structural obstruction to an additional proposed estimate. The Wigner–Yanase mixing defect does not satisfy a state-independent ordinary functional-calculus bound, even when the two states differ by a unitary function of the selected current. The obstruction is an intermediate support return. This is an operator-algebra counterexample to the auxiliary inequality, not a counterexample to the specified QCD2 proposition or an asserted physical tangent state.

## The proposed bound

For normal states \(\varphi_0,\varphi_1\), let \(\varphi_t=(1-t)\varphi_0+t\varphi_1\), and use the canonical pairing \(Q_\varphi(S)=q_\varphi(S,S)\). The positive mixing defect is

\[
\delta_S(\varphi_0,\varphi_1;t)
=2\left[Q_{\varphi_t}(S)
-(1-t)Q_{\varphi_0}(S)-tQ_{\varphi_1}(S)\right].
\tag{1}
\]

It is the convexity remainder of the actual current commutator square used in [current-convexity-defect.md](current-convexity-defect.md). The proposed extra step would have been

\[
\delta_{f(S)}\leq C_f\delta_S,
\tag{2}
\]

with a finite constant depending only on a bounded real function \(f\), for example \(C_f=\operatorname{Lip}(f)^2\). Such a bound would permit a bounded spectral function to inherit an extracted physical-current estimate. Equation (2) is false in this generality.

## An intermediate support return

Take three mutually orthogonal isomorphic corners \(P_0,Q,P_1\), with arbitrary common multiplicity. Choose partial isometries

\[
v_0^*v_0=P_0,\quad v_1^*v_1=P_1,
\qquad v_0v_0^*=v_1v_1^*=Q,
\]

and set

\[
S=v_0+v_0^*+v_1+v_1^*.
\tag{3}
\]

This bounded self-adjoint operator has no direct \(P_0\)-to-\(P_1\) component. Its square does have that component:

\[
P_0SP_1=0,
\qquad
P_0S^2P_1=v_0^*v_1.
\tag{4}
\]

On \((P_0+P_1)\mathcal H\), after the displayed identifications,

\[
S^2=\begin{pmatrix}I&I\\I&I\end{pmatrix},
\qquad
V=e^{i\pi S^2/2}
=-\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\tag{5}
\]

Thus \(V\) exchanges the two end corners and commutes with \(S\).

Let \(\varphi_0\) be any normalized normal state supported in \(P_0\), and let \(\varphi_1(a)=\varphi_0(V^*aV)\). The transported state has support in \(P_1\), and its internal density is the same after identifying the corners. Their equal mixture has canonical square root equal to the direct sum of their square roots divided by \(\sqrt2\).

Every canonical compression of \(S\) within these two occupied corners vanishes. Consequently

\[
Q_{\varphi_0}(S)=Q_{\varphi_1}(S)
=Q_{(\varphi_0+\varphi_1)/2}(S)=0,
\qquad \delta_S=0.
\tag{6}
\]

For \(S^2\), the diagonal blocks in (5) give

\[
Q_{\varphi_0}(S^2)=Q_{\varphi_1}(S^2)=1,
\]

while the transported off-diagonal blocks give an additional equal contribution in the mixture:

\[
Q_{(\varphi_0+\varphi_1)/2}(S^2)=2,
\qquad
\boxed{\quad\delta_{S^2}=2>0=\delta_S.\quad}
\tag{7}
\]

Choose a bounded smooth real \(f\) agreeing with \(s^2\) on a neighborhood of \(\operatorname{spec}S\). Then \(f(S)=S^2\), so (7) disproves every finite bound of the form (2), including a Lipschitz bound. Moreover, (5) already makes the second input a unitary-function orbit of the first:

\[
\varphi_1=\varphi_0\circ\operatorname{Ad}(V^*),
\qquad V=e^{i\pi f(S)/2},\qquad [V,S]=0.
\tag{8}
\]

Thus merely requiring the refresh unitary to commute with the selected current does not repair the estimate. Both inputs also have the same finite \(S^2\) expectation.

Faithfulness does not restore a uniform constant. Add the same arbitrarily small faithful normal state on the three corners, chosen invariant under \(V\), to each input. The orbit relation survives. Norm continuity of canonical square roots makes \(\delta_S\to0\) and \(\delta_{f(S)}\to2\). Therefore faithful inputs have arbitrarily large ratios in (2). This regularization retains the arbitrary corner multiplicity and does not use any fixed gauge rank or finite Hamiltonian calculation.

## What the KMS joining map does imply

This obstruction does not invalidate the faithful normal joining-map statement in [canonical-joining-comparison.md](canonical-joining-comparison.md). Its assumptions are essential. When the marginal \(\varphi_t\) is faithful and the joining is separately normal, the commutant Radon–Nikodym construction gives a normal \(\varphi_t\)-preserving UCP map \(\mathcal T\) with

\[
\frac12\delta_S
=q_{\varphi_t}\bigl(S,(I-\mathcal T)S\bigr).
\tag{9}
\]

For faithful matrix densities, with \(X=\rho_t^{1/2}\) and \(X_i=\rho_i^{1/2}\), it is explicitly

\[
\mathcal T(B)
=X^{-1}\left[(1-t)X_0BX_0+tX_1BX_1\right]X^{-1}.
\tag{10}
\]

The normalization \((1-t)X_0^2+tX_1^2=X^2\) makes this map unital; the same identity makes it state preserving. The canonical pairing makes its implementation symmetric. Thus the defect does have the stated KMS symmetric Markov implementation.

The ordinary functional calculus in (2) is a different operation. The symmetric embedding of an observable is

\[
\iota_\varphi(A)=h_\varphi^{1/4}A h_\varphi^{1/4}.
\tag{11}
\]

It preserves positivity and the relevant order interval, but it does not preserve products or functional calculus. The Hilbert-space projection used by the natural-cone Markov property therefore need not equal \(\iota_\varphi(f(S))\). Equation (9) cannot justify (2).

There is a weaker exact consequence under faithfulness. If \(\delta_S=0\), positivity of the implementation of \(I-\mathcal T\) gives \(\mathcal T(S)=S\). Kadison's inequality and faithful state preservation then put \(S\) in the multiplicative domain of \(\mathcal T\), as recorded in the joining note. The exactly zero example (6) has a nonfaithful marginal, and \(S\) leaves its support; it cannot be inserted into that faithful corner argument. The faithful approximations show why the exact multiplicative-domain statement nevertheless gives no uniform estimate (2).

The physical conclusion is limited but useful: an estimate for the extracted full-current mixing defect cannot automatically be transferred to a bounded function of that current. A state-dependent modular estimate, a direct physical bound for the bounded function, or an invariant-core argument is still needed to upgrade the vector-domain support statement from [square-root-support.md](square-root-support.md) to strong spectral reduction.
