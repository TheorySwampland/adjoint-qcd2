# Dirac transport through a continuous rough gauge

Status: a deterministic operator bridge, 2026-11-01; awaiting later independent review. A regular gauge whose potential converges in a small negative Hölder norm determines a closed full Dirac operator on a fixed flat spin torus. Uniform convergence of smooth gauge transformations then transports its norm-resolvent limit to the original rough gauge without requiring the limiting transformation to preserve the ordinary Sobolev domain. Regularized complex determinants and finite unnormalized Dirac minors are continuous in the regular gauge. The subsequent [ordinary Pfaffian orientation](massless-pfaffian-orientation.md) and [coupled torus gauge sewing](rough-gauge-sewing.md) supply additional interfaces; they are not consequences of norm-resolvent convergence alone. Canonical regulator and source matching remain separate.

## Fixed free Dirac datum

Let \(D_0\) be the self-adjoint full Dirac operator on a flat two-dimensional torus with a fixed spin structure and finite-dimensional unitary color representation. Multiply the conventional anti-self-adjoint Euclidean operator by its fixed factor of \(i\) to reach this convention. Assume first that \(D_0\) is invertible, as for the free NSNS datum used in the common-network investigation. Put

\[
P=|D_0|^{-1/2},\qquad J=\operatorname{sgn}(D_0).
\tag{1}
\]

Thus \(P\) is positive, bounded, injective and compact, and \(J=J^*=J^{-1}\) commutes with \(P\). For a real connection \(B\), write \(V_B\) for the Hermitian matrix-valued multiplication perturbation in the full Dirac operator. Its symmetrized potential is

\[
C_B=P V_B P.
\tag{2}
\]

The relative Fredholm perturbation is \(K_B=JC_B\). It need not be self-adjoint, but its Schatten norm equals that of \(C_B\). The two objects should not be confused: self-adjointness below applies to \(C_B\), while the regularized determinant is \(\det_3(1+K_B)\).

All statements are at fixed circumference, Euclidean time length, spin datum and color representation. Constants may depend on these parameters. No uniform large-volume claim is made.

## A deterministic negative-Hölder Schatten estimate

For \(2<p<4\) and \(0<\epsilon<1-2/p\),

\[
\boxed{\qquad
\|P M_B P\|_{\mathcal S_p}
\leq C_{p,\epsilon}\|B\|_{C^{-\epsilon}}.
\qquad}
\tag{3}
\]

Here the product for a distributional \(B\) is defined by the convergent dyadic expansion. The matrix-valued case follows componentwise; fixed Clifford matrices and the finite-dimensional adjoint representation change only the constant.

To prove (3), write \(B=\sum_{j\geq0}B_j\) using an inhomogeneous Littlewood–Paley decomposition, and let \(\Pi_i\) be the free Fourier spectral band of size \(2^i\). Its rank is \(O(2^{2i})\), and \(\|P\Pi_i\|\leq C2^{-i/2}\). The elementary finite-rank Schatten estimate gives

\[
\|\Pi_i P M_{B_j}P\Pi_k\|_{\mathcal S_p}
\leq C\|B_j\|_\infty
2^{-(i+k)/2+2\min(i,k)/p}.
\tag{4}
\]

Fourier support forces \(\max(i,k)\geq j-C\); when \(\max(i,k)\geq j+C\), it also forces \(|i-k|\leq C\). For \(i\leq k\simeq j\), summing (4) over \(i\) uses \(2/p-1/2>0\). For \(i\simeq k\geq j-C\), summing over the common scale uses \(2/p-1<0\). The symmetric low-high region has the same bound. Therefore

\[
\|P M_{B_j}P\|_{\mathcal S_p}
\leq C2^{j(2/p-1)}\|B_j\|_\infty.
\tag{5}
\]

Since \(\|B_j\|_\infty\leq2^{j\epsilon}\|B\|_{C^{-\epsilon}}\), summation proves (3). The argument also proves continuity for a convergent sequence in this norm. In particular,

\[
B_n\longrightarrow B\text{ in }C^{-\epsilon},\quad
0<\epsilon<1/3
\quad\Longrightarrow\quad
K_{B_n}\longrightarrow K_B\text{ in }\mathcal S_3.
\tag{6}
\]

The estimate concerns the fixed flat-torus Fourier realization. A patch with a boundary requires its own self-adjoint boundary datum or a compatible doubling construction before (3) can be applied. A regularity estimate for a connection on a square is not itself such a gluing theorem.

## Closed operator from the symmetrized potential

Let \(C=C^*\) be any compact bounded operator obtained as in (2). For \(z\notin\mathbb R\), define

\[
T_C(z)=J+C-zP^2.
\tag{7}
\]

It is a Fredholm operator of index zero, being a compact perturbation of \(J\). If \(T_C(z)u=0\), then

\[
0=\operatorname{Im}\langle u,T_C(z)u\rangle
=-\operatorname{Im}(z)\|Pu\|^2,
\]

so injectivity of \(P\) gives \(u=0\). Hence \(T_C(z)\) is invertible. Set

\[
R_C(z)=P T_C(z)^{-1}P.
\tag{8}
\]

The usual inverse identity gives

\[
R_C(z)-R_C(w)=(z-w)R_C(z)R_C(w),
\qquad R_C(z)^*=R_C(\bar z).
\tag{9}
\]

Moreover, \(R_C(z)\) and its adjoint are injective, so its range is dense. The resolvent characterization therefore gives a unique self-adjoint operator \(D_C\) with \((D_C-z)^{-1}=R_C(z)\). An explicit domain is

\[
\begin{aligned}
\operatorname{Dom}D_C
&=\{u\in\operatorname{Ran}P:
(J+C)P^{-1}u\in\operatorname{Ran}P\},\\
D_Cu&=P^{-1}(J+C)P^{-1}u.
\end{aligned}
\tag{10}
\]

For smooth \(B\), this recovers \(D_0+V_B\). Thus (6) defines the actual closed distributional full Dirac operator, rather than an inverse specified only away from backgrounds with zero modes. Zero modes of \(D_C\) are allowed; only the spectral parameter in (7) is nonreal.

If \(C_n\to C\) in operator norm, the inverses of \(T_{C_n}(z)\) converge in norm for fixed \(z\notin\mathbb R\). Equation (8) yields

\[
\boxed{\qquad
\|(D_{C_n}-z)^{-1}-(D_C-z)^{-1}\|\longrightarrow0.
\qquad}
\tag{11}
\]

There is also a uniform compactness bound. For any \(r>2\), \(P\in\mathcal S_{2r}\), so

\[
\|R_{C_n}(z)\|_{\mathcal S_r}
\leq\|P\|_{\mathcal S_{2r}}^2\,
\|T_{C_n}(z)^{-1}\|.
\tag{12}
\]

At fixed nonreal \(z\), the right side is bounded along a norm-convergent sequence. This controls the high-energy counting function uniformly. Consequently the compact spectral convergence in (11), followed by a spectral cutoff and (12), gives trace-norm convergence of \(e^{-tD_{C_n}^2}\) for every \(t>0\). This does not supply a renormalized determinant's ultraviolet subtraction.

## Continuous gauge transport of the domain

Suppose smooth pairs \((A_n,g_n)\) satisfy \(B_n=A_n^{g_n}\), with gauge convention chosen so that

\[
D_{A_n}=G_n^{-1}D_{B_n}G_n,
\tag{13}
\]

where \(G_n\) is multiplication by the unitary color representation of \(g_n\). The operators and their boundary data in (13) must be the actual gauge-related ones.

Assume \(B_n\to B\) as in (6) and \(g_n\to g\) uniformly. Compactness of the color group gives \(\|G_n-G\|\to0\). Equations (11) and (13) imply

\[
\boxed{\qquad
(D_{A_n}-z)^{-1}
\longrightarrow
G^{-1}(D_B-z)^{-1}G
\quad\text{in operator norm}.
\qquad}
\tag{14}
\]

The limiting operator is therefore

\[
D_A=G^{-1}D_BG,
\qquad
\operatorname{Dom}D_A=G^{-1}\operatorname{Dom}D_B.
\tag{15}
\]

No assertion that \(g\) is an \(H^1\) multiplier is needed. In particular, one should not replace (15) by the ordinary free \(H^1\) domain or try to differentiate \(g\) against an arbitrary Sobolev spinor. The approximating exact gauge identities and the transported closed domain are sufficient.

For a torus, the \(g_n\) must preserve the chosen spin and color transition functions, or transform those functions as part of (13). Uniform convergence on a cut square does not prove periodic gluing. A center or winding character assigned to an electric/source boundary also cannot be recovered merely from the local adjoint Dirac multiplication operator. These requirements remain even when the adjoint action of a central SU(\(N\)) element is trivial.

## Regularized determinant and finite minor

Schatten convergence in (6) gives

\[
\det_3(1+K_{B_n})\longrightarrow\det_3(1+K_B)
\tag{16}
\]

without excluding zeros. This is the standard continuous entire regularized Fredholm determinant on \(\mathcal S_3\); see [Simon, *Trace Ideals and Their Applications*, Chapter 9](https://doi.org/10.1090/surv/120). The corresponding regularized resolvent numerator is entire across determinant zeros; the classical operator-valued cofactor statement is recalled in [Carleman Factorization of Layer Potentials, Remark 4.6](https://doi.org/10.1007/s00205-025-02106-y).

Finite unnormalized complex-fermion minors can be handled directly. For finite-rank \(F\), the identity

\[
\begin{aligned}
&\det_3(1+K)\det\bigl(1+(1+K)^{-1}F\bigr)\\
&\qquad=
\det_3(1+K+F)
\exp\!\left[\operatorname{Tr}F-\operatorname{Tr}(KF)
-\tfrac12\operatorname{Tr}(F^2)\right]
\end{aligned}
\tag{17}
\]

holds whenever \(1+K\) is invertible and extends analytically across its zeros. The right side is entire in \(K\in\mathcal S_3\) and in the finitely many coefficients of \(F\). Its coefficients are the finite unnormalized minors on the left. For physical smeared spinors the external \(P\) factors are bounded, so (6) and convergence of the smearing vectors give convergence of these regularized minors. Under (14), the smearing vectors are transformed by \(G_n\), and uniform gauge convergence controls them in \(L^2\).

Equation (17) is a complex Dirac statement. Taking a square root does not by itself fix a real Majorana Pfaffian's sign, its determinant-line orientation, or a possible phase from nontrivial spin or center gluing. If a fixed compatible Pfaffian orientation is supplied along the approximating family, it can be transported as additional data; it is not a conclusion of (16).

Finally, neither \(\det_3\) nor the separated low-trace factor is individually gauge invariant relative to the fixed free operator. A physical smooth fermion amplitude combines (16) with its prescribed linear/quadratic subtraction and normalization. The exact gauge identity for that combined amplitude must be established before using

\[
\mathcal W(A_n)=\mathcal W(B_n)
\tag{18}
\]

to transfer a regular-gauge limit to the axial approximants. If (18) holds for the chosen smooth regulator, and if the matched low-trace factor converges in the regular gauge, the equality itself transfers the complete amplitude limit; no raw axial \(\mathcal S_3\) estimate is then necessary. This is the useful analytic bridge. It does not prove (18) for an unmatched Hamiltonian cutoff, uniform integrability of the random amplitudes, or compatibility of a cut-square gauge with a full torus defect network.
