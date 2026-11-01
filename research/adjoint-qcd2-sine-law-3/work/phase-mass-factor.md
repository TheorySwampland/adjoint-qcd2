# Mass factorization on a small Haar atom

Status: exact factorization in the physical Haar state's support corner, 2026-11-01; awaiting independent review. The physical fusion maps descend normally to that corner because they fix the Haar algebra. Their action on actual phase projections is exactly the phase kernel, and there is a canonical invariant subalgebra consisting of a common fixed-algebra coefficient at each phase. Every bounded mass eigenoperator has a conditional factorization through its finite phase-character space. On an atom of weight less than \(2/D_N\), that conditional factorization equals the complete compressed mass operator. It does not imply that any coefficient has a nonzero state expectation.

## Actual support corner

Use the actual physical test algebra \(\mathfrak A\), its Haar expectation \(E:\mathfrak A\to\mathfrak B\), and its physical UCP fusion maps \(\Phi_\lambda\). The accepted input is

\[
E-D_N^{-1}\operatorname{id}\geq_{\mathrm{CP}}0,
\qquad
\Phi_\lambda|_{\mathfrak B}=\operatorname{id},
\qquad
E\bigl(a\Phi_\lambda(b)\bigr)
=E\bigl(\Phi_{\bar\lambda}(a)b\bigr),
\tag{1}
\]

with the actual fusion relations, flux action, and detailed balance of [twisted-adjoint.md](twisted-adjoint.md), [physical-defect-adjoint.md](physical-defect-adjoint.md), and [haar-index-bound.md](haar-index-bound.md).

Fix one finite physical Haar orbit and its invariant state

\[
\Omega=\sum_{x\in\mathcal O}\nu_x\omega_x,
\qquad
\omega_x\Phi_\lambda
=\sum_yK_\lambda(x,y)\omega_y.
\tag{2}
\]

Let \(s\) be the support of \(\sigma=\Omega|_{\mathfrak B}\) in \(\mathfrak B^{**}\). The support theorem in [phase-module-index.md](phase-module-index.md) proves that \(s\) is also the support of \(\Omega\) in \(\mathfrak A^{**}\). Its image in the GNS algebra gives the actual corner inclusion

\[
S=s\pi_\Omega(\mathfrak B)''s
\subset
R=s\pi_\Omega(\mathfrak A)''s,
\tag{3}
\]

with unit \(s\), a faithful normal state \(\Omega\), and a normal conditional expectation

\[
F:R\to S,
\qquad
F-D_N^{-1}\operatorname{id}_R\geq_{\mathrm{CP}}0.
\tag{4}
\]

Here and below the same symbol \(s\) denotes the universal support and its faithfully represented image. The fixed algebra \(S\) includes the actual Haar-fixed gauge-transport components. It is not identified with a local current algebra or with the algebra of microscopic current densities.

The actual central phase projections compress to \(q_x\in Z(R)\), with

\[
\sum_xq_x=s,
\qquad
F(q_x)=\nu_xs,
\qquad
\Omega(q_xa)=\nu_x\omega_x(a).
\tag{5}
\]

Every phase state is normal and faithful on its own corner \(Rq_x\), since \(\Omega\) is faithful on \(R\). The states have the same restriction \(\sigma\) to \(S\). None of this asserts that \(S\) or \(Rq_x\) is a factor.

## Normal fusion action is obtained from the fixed algebra

Normality of the compressed fusion maps is a conclusion, not a premise. Each \(\Phi_\lambda\) fixes \(\mathfrak B\) pointwise, so the multiplicative-domain theorem makes it \(\mathfrak B\)-bimodular. Its normal bidual extension therefore fixes \(\mathfrak B^{**}\) and satisfies

\[
\Phi_\lambda^{**}(s a s)
=s\Phi_\lambda^{**}(a)s.
\tag{6}
\]

The GNS representation is faithful on \(s\mathfrak A^{**}s\), by the support theorem. Restricting (6) gives normal UCP maps \(\Psi_\lambda:R\to R\) that fix \(S\). The fusion relations, state invariance, and conditional-expectation-valued adjoint identity extend normally and restrict to this corner:

\[
F\bigl(a\Psi_\lambda(b)\bigr)
=F\bigl(\Psi_{\bar\lambda}(a)b\bigr),
\qquad a,b\in R.
\tag{7}
\]

The phase-state equations (2) extend normally as well, since they are equalities of the normal extensions of bounded functionals on \(\mathfrak A\).

These facts determine the action on the phase projections at the operator level. For \(a\in R\),

\[
\begin{aligned}
\Omega\bigl(\Psi_\lambda(q_y)a\bigr)
&=\Omega\bigl(q_y\Psi_{\bar\lambda}(a)\bigr)\\
&=\nu_y\sum_xK_{\bar\lambda}(y,x)\omega_x(a)\\
&=\Omega\left(\left[\sum_xK_\lambda(x,y)q_x\right]a\right).
\end{aligned}
\]

The last line uses actual detailed balance. Faithfulness of \(\Omega\) now gives

\[
\boxed{\qquad
\Psi_\lambda(q_y)
=\sum_xK_\lambda(x,y)q_x.
\qquad}
\tag{8}
\]

Equation (8) concerns these actual central phase projections. It does not identify every spatially invariant vector with a phase selector, and it does not assert that the entire center of \(R\) is exhausted by the \(q_x\).

## Canonical common-coefficient algebra

For each phase, \(n\mapsto nq_x\) is a faithful normal representation of \(S\). Indeed, \(nq_x=0\) implies \(F(n^*nq_x)=\nu_xn^*n=0\). Thus the map

\[
J:\bigoplus_{x\in\mathcal O}S\longrightarrow R,
\qquad
J((n_x)_x)=\sum_xn_xq_x
\tag{9}
\]

is a faithful normal unital *-homomorphism. Its range

\[
T=S\vee\operatorname{span}\{q_x\}
\cong S\,\bar\otimes\,\mathbb C^{\mathcal O}
\tag{10}
\]

is an actual subalgebra of the compressed physical algebra. This tensor description is derived from (5) and the common inclusion of \(S\); it is not an independent matter/flux tensor ansatz.

Bimodularity and (8) give the coherent action

\[
\boxed{\qquad
\Psi_\lambda J((n_y)_y)
=J\left(\left(\sum_yK_\lambda(x,y)n_y\right)_x\right).
\qquad}
\tag{11}
\]

There is no choice of a separate automorphism identifying the fixed algebra in each phase. All coefficients use the same represented algebra \(S\).

For an arbitrary \(a\in R\), define its conditional coefficient at phase \(x\) by

\[
n_x(a)=\nu_x^{-1}F(q_xa)\in S.
\tag{12}
\]

Then

\[
H(a)=\sum_xn_x(a)q_x
\tag{13}
\]

is a normal \(\Omega\)-preserving conditional expectation \(H:R\to T\). It is the direct sum of the normalized phase-corner expectations from phase-module-index.md. Using (7), (8), and detailed balance gives

\[
\begin{aligned}
n_x(\Psi_\lambda(a))
&=\nu_x^{-1}F\bigl(\Psi_{\bar\lambda}(q_x)a\bigr)\\
&=\sum_yK_\lambda(x,y)n_y(a).
\end{aligned}
\tag{14}
\]

Consequently

\[
\boxed{\qquad H\Psi_\lambda=\Psi_\lambda H.\qquad}
\tag{15}
\]

This conditional coefficient map is obtained on the actual physical support corner without assuming factoriality or a normal fusion action in advance.

## Factorization of a bounded mass eigenoperator

Choose the actual bounded centered physical mass-band density \(B_Q\) used in [mass-channel-spectral-projector.md](mass-channel-spectral-projector.md), including its admitted compact time smoothing. Its fixed-band identity is

\[
\Phi_\lambda(B_Q)=r_{\lambda,\mathrm{adj}}B_Q,
\qquad E(B_Q)=0.
\tag{16}
\]

Let \(A_Q=\pi_\Omega(B_Q)\) and \(b=sA_Qs\in R\). Equation (6) retains (16):

\[
\Psi_\lambda(b)=r_{\lambda,\mathrm{adj}}b,
\qquad F(b)=0.
\tag{17}
\]

This is the support-compressed mass operator. Its nonvanishing is not implied by the nonvanishing of \(B_Q\) or of \(A_Q\Omega\). Compression preserves the phase expectations, but it does not preserve arbitrary local products or their quadratic norms.

For the invariant physical ground dynamics, this corner is already supported at zero energy. Its cyclic vector is separating, so its state-preserving standard implementation has a modular conjugation \(J\) with \(JKJ=-K\). It is also the restriction of the physical nonnegative ground generator. Hence \(K=0\) on the corner's GNS space. This argument does not eliminate spatial ground degeneracy or make the corner factorial. It emphasizes that (19) below describes an already compressed ground component, not the complete local mass excitation.

Write \(V_{\mathrm{adj}}\subset\mathbb C^{\mathcal O}\) for the simultaneous phase-character space

\[
V_{\mathrm{adj}}
=\{f:K_\lambda f=r_{\lambda,\mathrm{adj}}f\text{ for every }\lambda\}.
\tag{18}
\]

Choose a \(\nu\)-orthonormal basis \(f_1,\ldots,f_m\) of this finite-dimensional space, and define the central phase operator \(Z_f=\sum_xf(x)q_x\). Equations (14) and (17) show that the \(S\)-valued vector \((n_x(b))_x\) lies in \(S\otimes V_{\mathrm{adj}}\). Hence

\[
\boxed{\quad
H(b)=\sum_{j=1}^m h_j Z_{f_j},
\qquad
h_j=F(Z_{f_j}^*b)\in S.
\quad}
\tag{19}
\]

The formula includes the case \(m=0\), when \(H(b)=0\). Each \(h_j\) is bounded and satisfies \(\|h_j\|\leq\|b\|\): use (12), contractivity of each normalized corner expectation, and \(\sum_x\nu_x|f_j(x)|\leq1\). The use of phase projections and the state support means that \(h_j\) is not automatically local or a microscopic mass/current density.

Define the residual operator

\[
b_{\mathrm{int}}=(1-H)b.
\]

It is another adjoint-character eigenoperator, and has zero conditional coefficient at every phase. The complete decomposition is

\[
\boxed{\qquad
b=\sum_{j=1}^m h_j Z_{f_j}+b_{\mathrm{int}}.
\qquad}
\tag{20}
\]

For an atom with \(\nu_x<2/D_N\), the corner theorem gives \(Rq_x=Sq_x\). Its normalized corner expectation is the identity, so

\[
\boxed{\quad
b_{\mathrm{int}}q_x=0,
\qquad
bq_x=\left(\sum_{j=1}^mf_j(x)h_j\right)q_x,
\qquad \nu_x<\frac2{D_N}.
\quad}
\tag{21}
\]

Thus the complete compressed mass operator factors on every small atom through the finite phase-character space. A single factor \(hZ_f\) follows if that character space has multiplicity one; small Haar weight alone does not prove multiplicity one.

If every atom is small, then \(R=T\), \(H=\operatorname{id}\), and \(b_{\mathrm{int}}=0\) for every mass band. If only some atoms are small, (21) gives no general vanishing result on the other atoms. Invertible fusion labels do preserve the set of trivial corners because their UCP maps have UCP inverses and are automorphisms. A noninvertible transition does not supply that conclusion.

## Exact separation of mass norm and phase expectation

The phase mass expectation is

\[
\omega_x(B_Q)=\omega_x(b)
=\sigma(n_x(b))
=\sum_{j=1}^m\sigma(h_j)f_j(x).
\tag{22}
\]

The internal part contributes no expectation in any phase. Orthogonality of the \(f_j\) gives

\[
\boxed{\qquad
\sum_x\nu_x|\omega_x(B_Q)|^2
=\sum_{j=1}^m|\sigma(h_j)|^2.
\qquad}
\tag{23}
\]

On the other hand, the \(\Omega\)-preserving expectation \(H\) is an orthogonal projection in the GNS norm, and \(F(Z_{f_j}^*Z_{f_k})=\delta_{jk}s\). Therefore

\[
\boxed{\qquad
\Omega(b^*b)
=\sum_{j=1}^m\sigma(h_j^*h_j)
+\Omega(b_{\mathrm{int}}^*b_{\mathrm{int}}).
\qquad}
\tag{24}
\]

The original local mass norm also contains the support leakage:

\[
\boxed{\qquad
\Omega(A_Q^*A_Q)
=\Omega(b^*b)
+\Omega\bigl(A_Q^*(1-s)A_Q\bigr).
\qquad}
\tag{24a}
\]

The second term is nonnegative and need not vanish. This follows simply by inserting \(s+(1-s)\) between the two local operators and using \(s\Omega=\Omega\). In particular, a strictly positive full local mass norm need not supply any nonzero coefficient in (19).

Subtracting (23) from the compressed norm yields the exact nonnegative remainder

\[
\Omega(b^*b)-\sum_x\nu_x|\omega_x(B_Q)|^2
=\sum_j\bigl[\sigma(h_j^*h_j)-|\sigma(h_j)|^2\bigr]
+\Omega(b_{\mathrm{int}}^*b_{\mathrm{int}}).
\tag{25}
\]

For the original local norm, add the support-leakage term in (24a) to the right side of (25).

Even when every atom is small, the first term on the right can exhaust the mass norm. Faithfulness says that a nonzero \(h_j\) has \(\sigma(h_j^*h_j)>0\); it does not say that a nonzero Hermitian \(h_j\) has \(\sigma(h_j)\neq0\). The mass-band operator and its coefficients have no established Hilbert-space positivity that would remove this distinction.

The limitation persists even if the entire given fusion-kernel family is retained. Algebraically take \(R=S\bar\otimes\mathbb C^{\mathcal O}\), \(F=\operatorname{id}_S\otimes\nu\), \(\Psi_\lambda=\operatorname{id}_S\otimes K_\lambda\), and \(\Omega=\sigma\otimes\nu\), with a faithful \(\sigma\). The same complete bound holds whenever the given weights obey \(\nu_x\geq1/D_N\). For any nonzero phase-character vector \(f\) and nonzero Hermitian \(h\) with \(\sigma(h)=0\), the eigenoperator \(hZ_f\) is nonzero and has zero expectation in every phase. Such an \(h\) exists, for example, in a nontrivial matrix algebra with its faithful trace. This is an insufficiency witness for the algebraic inference with the same fusion spectrum; it is not a replacement of the QCD algebra or a physical counterexample.

The left side of (23) is the fixed-band phase mass variance identified with the spatially averaged ground-channel atom in mass-channel-spectral-projector.md. Equations (19)–(25) isolate what remains to be determined: a nonzero state mean of at least one actual fixed-algebra coefficient. They neither supply such a mean nor a uniform lower density estimate as the physical mass band is removed. The coefficient decomposition can depend on the Haar orbit and the physical band, and no uniform source-limit bound is inferred.

## Scope

The normal fusion action, invariant algebra \(T\), commuting expectation \(H\), and low-atom factorization (21) follow from the accepted physical maps, their two-sided Haar adjoint identity, actual central phase selectors, and the CP index bound. They do not require factoriality, an infrared gap, or an independently specified phase module category.

The result is a coherent description of the compressed algebra and its CP maps. It does not by itself descend all source-junction operators, construct a category of physical phase intertwiners, make the fixed-algebra coefficients local, force a one-dimensional mass character, prove a nonzero mass expectation, or select the sine-minimizing orbit.
