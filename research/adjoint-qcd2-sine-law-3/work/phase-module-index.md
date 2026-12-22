# Haar compression and phase multiplicity

Status: exact operator-algebra consequences of the accepted physical completely positive Haar bound, 2026-11-01; awaiting independent review. The Haar expectation need not descend to the full GNS operator algebra of an invariant state. Its compression by the central support of the restricted state always has a normal descent with the same completely positive bound. Actual central phase blocks survive this compression and acquire normalized corner expectations. This gives a sharp threshold for a nontrivial corner and, when the compressed fixed algebra is a factor, an integer relative-commutant bound. It does not construct a physical fusion module category or identify a current central sequence with a GNS central operator.

## Input and distinction

Use the actual physical test algebra \(\mathfrak A\), its Haar-fixed algebra \(\mathfrak B\), and the conditional expectation

\[
E:\mathfrak A\longrightarrow\mathfrak B,
\qquad
E-D_N^{-1}\operatorname{id}_{\mathfrak A}\geq_{\mathrm{CP}}0,
\qquad
D_N=\sqrt{\operatorname{Dim}\mathrm{SU}(N)_N}.
\tag{1}
\]

These are the physical maps of [twisted-adjoint.md](twisted-adjoint.md) and [haar-index-bound.md](haar-index-bound.md), including their actual flux and electric core. No independent flux tensor factor is introduced here. The argument below applies more generally with any finite constant \(D\geq1\) replacing \(D_N\).

Let \(\Omega\) be an \(E\)-invariant state, write \(\sigma=\Omega|_{\mathfrak B}\), and set

\[
M=\pi_\Omega(\mathfrak A)'',
\qquad
N=\pi_\Omega(\mathfrak B)''.
\tag{2}
\]

The Haar operation always has its Hilbert-space implementation

\[
e_E\pi_\Omega(a)\Omega
=\pi_\Omega(E(a))\Omega.
\tag{3}
\]

Schwarz and \(\Omega E=\Omega\) make (3) a contraction. Bimodularity and idempotence make it the orthogonal projection onto \(\overline{\pi_\Omega(\mathfrak B)\Omega}\). This is enough for the accepted Hilbert-space adjoint identities and phase-kernel detailed balance. It is a different assertion to require a normal operator expectation on all of \(M\) obeying

\[
\widetilde E(\pi_\Omega(a))=\pi_\Omega(E(a)).
\tag{4}
\]

Equation (4) requires preservation of the representation kernel, not merely of the state-null vectors appearing in (3).

## Full GNS descent can fail

Here is a finite-dimensional counterexample to inferring (4) from (1). It is an operator-algebra obstruction, not a proposed phase of adjoint QCD.

Take

\[
\mathfrak A=M_2(\mathbb C)\oplus\mathbb C,
\qquad
\mathfrak B=\{\operatorname{diag}(x,y)\oplus x:x,y\in\mathbb C\}.
\]

For \(0<\alpha<1\), define

\[
E(a\oplus s)
=\operatorname{diag}\bigl(\alpha a_{00}+(1-\alpha)s,a_{11}\bigr)
\oplus\bigl(\alpha a_{00}+(1-\alpha)s\bigr).
\tag{5}
\]

This is a conditional expectation. Moreover

\[
E-c\operatorname{id}\geq_{\mathrm{CP}}0
\quad\text{if}\quad
0<c\leq\min\left\{\frac{\alpha}{1+\alpha},1-\alpha\right\}.
\tag{6}
\]

To check complete positivity, decompose the domain and target into their matrix summands. The only nontrivial matrix-to-matrix Choi block is

\[
\begin{pmatrix}
\alpha-c&-c\\
-c&1-c
\end{pmatrix},
\]

on the span of \(|00\rangle,|11\rangle\). Its determinant is \(\alpha-c(1+\alpha)\). The scalar-to-scalar component requires \(c\leq1-\alpha\); the other components are positive.

Choose \(\sigma(x,y)=y\). Then

\[
\Omega(a\oplus s)=\sigma E(a\oplus s)=a_{11}.
\]

Its GNS representation is faithful on the \(M_2\) summand and kills the scalar summand. Nevertheless,

\[
\pi_\Omega(0\oplus1)=0,
\qquad
\pi_\Omega(E(0\oplus1))
=\operatorname{diag}(1-\alpha,0)\neq0.
\tag{7}
\]

Thus (4) is not even well defined. The vector in (3) is still zero in this example, because the matrix on the right of (7) kills the cyclic vector. Neither the established Haar contraction nor the physical phase-kernel adjoint argument is invalidated by this distinction.

## Central-support compression always descends

Let \(p\in Z(N)\) be the central support of the normal vector state \(\Omega|_N\). Thus \(p\Omega=\Omega\), and the state is faithful on \(Z(Np)\). The relevant compressed inclusion is

\[
Np\subset pMp.
\tag{8}
\]

There is always a normal conditional expectation

\[
\boxed{\quad
F:pMp\longrightarrow Np,
\qquad
F-D^{-1}\operatorname{id}_{pMp}\geq_{\mathrm{CP}}0,
\qquad
\Omega F=\Omega.
\quad}
\tag{9}
\]

Its action on compressed represented tests is

\[
F\bigl(p\pi_\Omega(a)p\bigr)
=p\pi_\Omega(E(a))p.
\tag{10}
\]

Here is a proof that keeps the representation kernel explicit. Regard \(\mathfrak B^{**}\) as its canonical normal subalgebra of \(\mathfrak A^{**}\), and use the normal extension \(E^{**}\). The extension and its finite-index inequalities are standard; see [Frank–Kirchberg, *On conditional expectations of finite index*, Theorem 1 and its bidual proof](https://arxiv.org/abs/math/9804074). Complete positivity also extends directly by taking the bidual of the CP map \(E-D^{-1}\operatorname{id}\).

Let \(e\in Z(\mathfrak A^{**})\) be the central support of the normal extension of \(\Omega\), so the normal extension of \(\pi_\Omega\) has kernel \((1-e)\mathfrak A^{**}\). Let \(f\in Z(\mathfrak B^{**})\) be the central support of \(\sigma\). Since \(1-e\) commutes with \(\mathfrak B^{**}\), bimodularity gives

\[
b:=E^{**}(1-e)\in Z(\mathfrak B^{**})_+,
\qquad
\sigma(b)=\Omega(1-e)=0.
\]

The definition of \(f\) implies \(fb=0\). The positive-order part of (1) then gives

\[
0=fbf\geq D^{-1}f(1-e)f.
\]

As \(e\) is central in \(\mathfrak A^{**}\), this proves

\[
f\leq e.
\tag{11}
\]

Consequently \(\pi_\Omega\) is faithful and normal on \(f\mathfrak A^{**}f\), and identifies this corner with \(pMp\), where \(p=\pi_\Omega(f)\). It identifies \(f\mathfrak B^{**}\) with \(Np\). Bimodularity makes the restriction

\[
E^{**}:f\mathfrak A^{**}f\longrightarrow f\mathfrak B^{**}
\]

a normal conditional expectation. Restricting the complete inequality proves (9), and bimodularity proves (10). This also identifies \(p\) with the stated central support in \(N\).

In particular, if \(\Omega\) is faithful on \(Z(N)\), then \(p=1\) and (9) is a full normal descent to \(M\). A factor \(N\) is sufficient. Such factoriality is not implied merely by factoriality of the GNS representation of the restricted state on its own cyclic subspace: the representation of \(\mathfrak B\) on the full \(\mathfrak A\)-GNS space can contain additional components.

The projection \(p\) need not be central in \(M\). Compression therefore retains the invariant state and the phase blocks below, but does not establish a representation of every original product by multiplying its separately compressed factors.

There is also a smaller faithful-state corner. Let \(s\) be the support projection of \(\sigma\) in \(\mathfrak B^{**}\), and let \(t\) be the support projection of \(\Omega\) in \(\mathfrak A^{**}\). Since \(\Omega(1-s)=0\), one has \(t\leq s\). Conversely,

\[
\sigma\bigl(E^{**}(1-t)\bigr)=0
\quad\Longrightarrow\quad
sE^{**}(1-t)s=0
\quad\Longrightarrow\quad
s(1-t)s=0,
\]

where the last implication uses the same positive-order bound. Thus \(s\leq t\), and

\[
\boxed{\qquad s=t.\qquad}
\tag{11a}
\]

For \(r=\pi_\Omega(s)\leq p\), this gives a normal expectation \(rMr\to rNr\) with the same complete bound, preserving a faithful normal state \(\Omega\). The cyclic vector is cyclic and separating for this corner, so standard-form arguments can be made there without assuming global state faithfulness. The projection \(r\) generally is not central in \(N\); (11a) does not prove factoriality or preserve multiplication of arbitrary separately compressed tests.

## Actual phase block

For a finite physical Haar orbit use the invariant mixture

\[
\Omega=\sum_{x\in\mathcal O}\nu_x\omega_x,
\qquad \nu_x>0.
\tag{12}
\]

The accepted [phase-selector realization in the continuation input](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/joint-selection.md), now applied to the actual core as in [physical-defect-adjoint.md](physical-defect-adjoint.md), gives mutually orthogonal projections \(P_x\in Z(M)\) with

\[
\sum_xP_x=1,
\qquad
\Omega(P_xa)=\nu_x\omega_x(a).
\tag{13}
\]

The following use of (13) requires actual central selectors; a Markov matrix by itself would not supply them. The phases of a Haar orbit all have the same restriction to \(\mathfrak B\): for \(b=E(b)\),

\[
\omega_x(b)=(\omega_xE)(b)=\Omega(b).
\tag{14}
\]

Set \(q_x=pP_x\). These are nonzero central projections in \(pMp\), sum to \(p\), and have \(\Omega(q_x)=\nu_x\). Since \(F\) is bimodular,

\[
F(q_x)\in Z(Np).
\]

Equations (13)–(14), extended normally from represented fixed tests, imply

\[
\Omega\bigl((F(q_x)-\nu_xp)n\bigr)=0,
\qquad n\in Np.
\]

Choose \(n=F(q_x)-\nu_xp\). Faithfulness of \(\Omega\) on \(Z(Np)\) proves

\[
\boxed{\qquad F(q_x)=\nu_xp.\qquad}
\tag{15}
\]

Thus every actual phase survives the compression, including its exact Haar weight.

The map \(n\mapsto nq_x\) from \(Np\) to \(Nq_x\) is faithful: if \(nq_x=0\), applying \(F\) to \(n^*nq_x\) gives \(\nu_xn^*n=0\). The normalized phase-corner expectation is therefore

\[
F_x:(pMp)q_x\longrightarrow Nq_x,
\qquad
F_x(a)=\nu_x^{-1}F(a)q_x.
\tag{16}
\]

Compression of (9) yields the stronger, weight-dependent coefficient

\[
\boxed{\quad
F_x-\frac1{D\nu_x}\operatorname{id}_{(pMp)q_x}
\geq_{\mathrm{CP}}0.
\quad}
\tag{17}
\]

Applying (17) to its unit first recovers \(\nu_x\geq D^{-1}\). Equation (17) is more information than that scalar atom inequality.

## Threshold for a proper corner

For any unital conditional expectation \(G\), a bound

\[
G-c\operatorname{id}\geq_{\mathrm{CP}}0,
\qquad c>\frac12,
\tag{18}
\]

forces \(G=\operatorname{id}\). Indeed, if \(c=1\), the CP remainder has value zero at the unit and vanishes. If \(1/2<c<1\), the map

\[
Q=\frac{G-c\operatorname{id}}{1-c}
\]

is unital CP and hence contractive. For \(a\in\ker G\), it satisfies \(Q(a)=-c(1-c)^{-1}a\), whose eigenvalue has modulus greater than one. Thus \(\ker G=0\); an injective idempotent is the identity.

Applying this to (17) gives

\[
\boxed{\quad
\nu_x<\frac2D
\quad\Longrightarrow\quad
(pMp)q_x=Nq_x.
\quad}
\tag{19}
\]

Equivalently, a proper phase-corner inclusion requires \(\nu_x\geq2/D\). Equality at \(2/D\) is allowed. At the smaller atom bound \(\nu_x=1/D\), the corner is necessarily trivial. No factoriality, spectral gap, or infrared TQFT is used in (19).

This is a statement about the compressed inclusion. In particular, equality in (19) does not recover ambient source-junction operators that compression may remove, and it does not identify the physical action with a specified categorical module.

## Integer relative multiplicity

Suppose now that \(Np\) is a factor. Define the phase-corner relative commutant

\[
C_x=(Nq_x)'\cap(pMp)q_x.
\tag{20}
\]

Its expectation is scalar:

\[
F_x(a)=\varphi_x(a)q_x,
\qquad a\in C_x,
\]

for a faithful normal state \(\varphi_x\). The positive-order part of (17) implies that every nonzero projection \(r\in C_x\) has

\[
\varphi_x(r)\geq\frac1{D\nu_x}.
\]

There cannot be arbitrarily many nonzero orthogonal projections. A von Neumann algebra with this property is finite dimensional, so write

\[
C_x\cong\bigoplus_jM_{n_{xj}}(\mathbb C),
\qquad
\varphi_x(a)=\sum_j\operatorname{Tr}(\rho_{xj}a_j),
\qquad
\sum_j\operatorname{Tr}\rho_{xj}=1.
\tag{21}
\]

Each \(\rho_{xj}\) is strictly positive. Restrict the complete inequality to the input and output of the same matrix summand. Its Choi matrix is

\[
\rho_{xj}^{\mathsf T}\otimes I_{n_{xj}}
-\frac1{D\nu_x}|\Omega_{n_{xj}}\rangle\langle\Omega_{n_{xj}}|,
\]

where \(|\Omega_n\rangle=\sum_{i=1}^n|ii\rangle\) is unnormalized. Positivity of this rank-one perturbation gives

\[
\frac1{D\nu_x}\operatorname{Tr}(\rho_{xj}^{-1})\leq1.
\]

By Cauchy–Schwarz,

\[
\operatorname{Tr}\rho_{xj}
\geq\frac{n_{xj}^2}{D\nu_x}.
\]

Sum over the blocks to obtain the integer constraint

\[
\boxed{\quad
r_x:=\dim_{\mathbb C}C_x
=\sum_jn_{xj}^2\in\mathbb N,
\qquad
r_x\leq D\nu_x.
\quad}
\tag{22}
\]

Consequently

\[
\sum_{x\in\mathcal O}r_x\leq D.
\tag{23}
\]

For the physical inclusion, put \(D=D_N\). Each sector has total Haar weight \(1/N\), so the stronger sector form is

\[
\sum_{x\in\mathcal O\cap X_k}r_x\leq\frac{D_N}{N}.
\tag{24}
\]

The scalar case \(r_x=1\) recovers the existing atom bound. An actual matrix multiplicity \(M_n\subset C_x\) costs at least \(n^2/D_N\) of unconditional Haar weight. A proper irreducible corner can still have \(r_x=1\); the separate threshold (19) then remains stronger than (22).

Factoriality in this section is an explicit premise. Without it, the relative commutant contains \(Z(Np)\), which may be diffuse, so its total complex dimension need not be finite. If an appropriate central decomposition of that relative commutant over \(Z(Np)\) is supplied, the same scalar-state proof applies fiber by fiber. No common central decomposition of the full algebras \(Np\) and \(pMp\) is being assumed.

There is a separate finite-center criterion if a *full phase algebra* \(MP_x\) is known to be a factor. Its nonzero corner \((pMp)q_x\) is then a factor. Equation (17) implies

\[
\dim_{\mathbb C}Z(Np)=\dim_{\mathbb C}Z(Nq_x)
\leq D\nu_x.
\tag{24a}
\]

To see this, take \(m\) nonzero orthogonal central projections \(z_i\) of \(Nq_x\). In the ambient factor choose matrix units \(e_{ij}\) with nonzero \(e_{ii}\leq z_i\). Bimodularity gives \(F_x(e_{ij})=0\) for \(i\neq j\), and \(F_x(e_{ii})\leq z_i\). The positive element \(X=\sum_{i,j}e_{ij}\) has norm \(m\), while the positive-order part of (17) gives

\[
\frac{X}{D\nu_x}\leq F_x(X)
=\sum_iF_x(e_{ii})\leq\sum_i z_i\leq q_x.
\]

Thus \(m\leq D\nu_x\), which excludes a diffuse center and proves (24a). Minimal central corners of \(Np\) are then factors and admit the integer argument above. This criterion requires a separate full-phase factor theorem; spatial ergodicity alone is not substituted for that premise.

## Current central sequence

Suppose a separate current estimate produces bounded sequences \(S_{i,L}\) such that, in the actual state norm,

\[
\sum_i\|[V,S_{i,L}]X_L\|^2\longrightarrow0
\]

for every fixed smooth current word \(V\), while their angular quadratic sum has a nonzero limit. This is not by itself an element of \(N'\cap M\), nor does it show that an angular limit belongs to \(Z(M)\). It concerns a relative sequence algebra, and the state-null quotient and products must first be constructed. Statewise null vectors do not automatically form the two-sided ideal needed for an operator quotient, just as (3) did not imply (4).

Even when a bounded sequence construction and a compatible expectation are available, commutation with each fixed current word describes a relative sequence algebra of the form \(M^\omega\cap N'\). Its expectation takes values in a current sequence algebra such as \(N^\omega\cap N'\), which can be diffuse even if \(N\) is a factor. The integer proof (21)–(22) requires a scalar expectation on the relevant fiber; it does not apply to that entire sequence algebra.

An elementary operator-algebra illustration is the infinite tensor product of matrix algebras in its tracial factor representation. Translate a bounded diagonal tail algebra farther out along the tensor factors. It commutes asymptotically with every fixed finite tensor word and gives a diffuse algebra of central sequences. The identity inclusion has \(E=\operatorname{id}\) and \(D=1\) throughout. Thus no CP-index bound alone can prohibit diffuse angular central sequences or bound their total Hilbert-space dimension. This illustration is not a QCD counterexample.

What remains bounded is multiplicity relative to the unchanged current sequence algebra, once that inclusion and its expectation have been constructed. In a commutative angular realization, a scalar conditional Haar fiber satisfying (1) has at most \(\lfloor D\rfloor\) atoms, but there can be diffusely many such fibers. Likewise, anticommutation of an actual primary with a Clifford-valued angular limit does not by itself make its different translates matrix units in (20). Their multiplication, current-commutant membership, and scalar expectation would have to be proved before (22) bounds their number.

## Physical boundary

The unconditional new statements are the compression theorem (9), the preservation of actual central phase blocks (15), their corner inequality (17), and the proper-corner threshold (19), given the accepted physical Haar bound and central selector realization. The integer relative-multiplicity inequalities (22)–(24) additionally require factoriality of the compressed fixed algebra, or a supplied scalar central-fiber formulation.

None of these results gives an action of source junctions on physical phase objects. That further statement needs the actual intertwiners to survive physical reclosure coherently. The index controls a completed inclusion once it exists; it does not manufacture its missing fusion associators, identify its matrix summands with fusion-channel multiplicities, force atom saturation, or establish a nonzero mass response.
