# Universal primary support and induced return

Status: exact support and domination consequences of zero neutral response, 2026-11-01; awaiting later independent review. Convexity upgrades the statewise primary code to one universal tangent support. Physical cup closure and the complete current-index bound place that support in the current bidual without first proving that every individual support is current central. Cups and all full-junction instruments preserving their current action leave this support closed, including off-diagonal junction matrix entries. A primary-induced current functional instead lies entirely on the complementary support. A positive domination theorem for that functional would therefore exclude zero response; the existing cup/junction domination is explicitly different.

Update, 2026-11-15: [current-jensen-support.md](current-jensen-support.md) proves strong reduction under every full current loop for each admitted support. Together with the bidual inclusion below, this makes the universal support current central. The primary-induced functional therefore occupies a complementary central component; its return to the tangent current folium remains unproved.

## The common tangent support

Let \(A=\mathfrak C\) be the actual inductive anchored left CAR algebra of [anchored-coefficient-algebra.md](anchored-coefficient-algebra.md). Let \(\mathcal S\) be the closed convex class of its lifts from translation-invariant neutral physical tangent states. Parity and anchor color are averaged. Convexity here is physical: mixtures of tangent realizations remain tangent, and the lift is affine.

Assume \(\beta_0=0\). The [canonical primary realization](canonical-primary-realization.md) then gives, for every \(\varphi\in\mathcal S\) and every normalized real compact primary packet \(U=\sqrt2\psi_L(f)\),

\[
U=U^*,\qquad U^2=1,
\qquad
p_\varphi U p_\varphi=0,
\tag{1}
\]

where \(p_\varphi\) is the ordinary state support in \(A^{**}\). Define

\[
P=\bigvee_{\varphi\in\mathcal S}p_\varphi.
\tag{2}
\]

This is ordinary joint state support, not the central representation support of the physical tangent folium in [universal-tangent-support.md](universal-tangent-support.md).

For a finite set \(F\subset\mathcal S\), choose strictly positive weights and form \(\varphi_F=\sum_{\varphi\in F}t_\varphi\varphi\). Its support is

\[
p_F=\bigvee_{\varphi\in F}p_\varphi.
\]

Since \(\varphi_F\in\mathcal S\), equation (1) applies to \(p_F\). The finite sets are directed by inclusion and \(p_F\uparrow P\) strongly in \(A^{**}\). Boundedness of \(U\) gives

\[
\boxed{\qquad PUP=0.\qquad}
\tag{3}
\]

Thus all cross-support primary matrix elements vanish as well: \(p_\varphi U p_\psi=0\) for every pair in the class. No countable dominating mixture is assumed. A weak-star dense countable family of states would not by itself justify such an ordinary-support assertion.

Equation (3) has the exact complementary form

\[
UPU\leq1-P,
\qquad
PU(1-P)UP=P.
\tag{4}
\]

For every \(\varphi\in\mathcal S\), the state \(\varphi_U=\varphi\circ\operatorname{Ad}U\) therefore has

\[
p_{\varphi_U}=Up_\varphi U\leq1-P,
\qquad
\varphi_U(1-P)=1.
\tag{5}
\]

The entire primary image is outside the universal tangent support. It need not be a translation-invariant state, so (5) alone is not a contradiction.

## Physical cup closure puts the support in the current bidual

Let \(B\subset A\) be the current fixed algebra, and let

\[
E:A\to B,
\qquad
E-c\operatorname{id}_A\geq_{\mathrm{CP}}0,
\qquad c=D_N^{-1}>0,
\tag{6}
\]

be the actual chiral Haar expectation. The normalized physical cups fix \(B\), and \(E\) is their finite Haar average.

The settled physical interface gives closure of \(\mathcal S\) under these cup outputs. A cup and its reclosure first give a physical tangent state in its shifted sector, with left local state \(\varphi\Phi_\lambda\). Proper-block extraction applies in that fixed sector with the corresponding auxiliary. The ordinary one-sided positive modulus is neutral, preserves the complete left marginal, and has excess bounded by twice the input excess. Translation averaging leaves \(\varphi\Phi_\lambda\) unchanged by covariance. Thus

\[
\varphi\in\mathcal S
\quad\Longrightarrow\quad
\varphi\Phi_\lambda\in\mathcal S,
\qquad
\varphi E\in\mathcal S.
\tag{7}
\]

The scalar convention and one-sided estimate are those of [chiral-absorption.md](chiral-absorption.md) and [canonical-primary-realization.md](canonical-primary-realization.md). This is a use of the actual neutralization, not an assertion that a charged cup itself stays in the neutral sector.

The positive part of (6) gives \(\varphi E\geq c\varphi\), so

\[
p_\varphi\leq p_{\varphi E}.
\tag{8}
\]

The state \(\varphi E\) is \(E\)-invariant. The support-equality theorem in [phase-module-index.md](phase-module-index.md) puts its support in the normally embedded \(B^{**}\). Because the screened states are themselves in \(\mathcal S\), (8) proves

\[
\boxed{\qquad
P=\bigvee_{\varphi\in\mathcal S}p_{\varphi E}
\in B^{**}.
\qquad}
\tag{9}
\]

No current-loop support theorem is required for (9). The current variation result in [current-loop-defect.md](current-loop-defect.md) presently gives the vector-domain condition \((1-p_\varphi)S_f^a\xi_\varphi=0\) for each full smooth current packet. Affiliation propagates it to \(M'\xi_\varphi\), but density of that subspace does not by itself make it an operator core or imply commutation with \(e^{itS_f^a}\). If a separate current-specific core or spectral-invariance argument proves strong current reduction, it strengthens (9) to \(P\in Z(B^{**})\). That stronger conclusion is not used in the cup and junction statements below.

Every cup fixes \(B^{**}\) pointwise and is bimodular over it. Hence

\[
\Phi_\lambda^{**}(P)=P,
\qquad
\Phi_\lambda^{**}(PaP)
=P\Phi_\lambda^{**}(a)P.
\tag{10}
\]

For a Stinespring realization \(\Phi_\lambda(a)=V_\lambda^*\sigma_\lambda(a)V_\lambda\), its exact projection relation is

\[
\sigma_\lambda^{**}(P)V_\lambda=V_\lambda P.
\tag{11}
\]

Thus cup closure preserves the ordinary support, not just its central carrier. Equations (10)–(11) also show why applying more normalized cups cannot alone open (3).

## Full-junction matrix entries preserve the same compression

Use actual source representations \(\sigma_a,\sigma_b\), a current-intertwining cup \(V_a\), and a finite family of full field junctions \(T_i:a\to b\). The common source/current actions and the full-junction relations are those of [physical-junction-module.md](physical-junction-module.md) and [neutral-source-junction.md](neutral-source-junction.md). Put

\[
\Gamma_{ij}(a)
=V_a^*T_i^*\sigma_b(a)T_jV_a.
\tag{12}
\]

This is the matrix of a completely positive instrument before any environment trace. A represented formulation uses the corresponding input image of \(P\); no global charge-normality assumption is needed to extend a representation normally from \(A\) to its universal bidual.

Since currents are even, every homogeneous full junction intertwines their action without a grading sign. Thus (12) is \(B\)-bimodular in every entry, and normal extension gives

\[
\boxed{\qquad
P\Gamma_{ij}^{**}(U)P
=\Gamma_{ij}^{**}(PUP)=0.
\qquad}
\tag{13}
\]

In particular, off-diagonal junction coherences \(i\neq j\) do not evade the support obstruction. The entries need not be positive individually; the conclusion uses their actual bimodule relation.

The source version is equally explicit. Write \(Q_a=\sigma_a^{**}(P)\) and \(Q_b=\sigma_b^{**}(P)\). Then

\[
Q_aV_a=V_aP,
\qquad
T_iQ_a=Q_bT_i,
\qquad
Q_b\sigma_b(U)Q_b=0.
\tag{14}
\]

On a nonzero supported source component,

\[
Q_b\sigma_b(U)(1-Q_b)\sigma_b(U)Q_b=Q_b.
\tag{15}
\]

The primary therefore maps that supported component entirely into its complementary source component. Saturating the cup image by these full junctions preserves (14); it does not include the complementary primary image merely by taking off-diagonal junction entries.

## The positive domination supplied by full junctions

There is a useful positive comparison, but it stays on the preserving side of (14). First take even full junctions. The matrix

\[
C_T=[T_i^*T_j]_{i,j}
\]

is positive, belongs to the commutant of the amplified source representation, and satisfies

\[
0\leq C_T\leq\|T_{\mathrm{row}}\|^2I,
\qquad
T_{\mathrm{row}}(\xi_1,\ldots,\xi_m)=\sum_iT_i\xi_i.
\]

Commutant functional calculus then gives the complete-order inequality

\[
\boxed{\qquad
[\Gamma_{ij}]
\leq_{\mathrm{CP}}
\|T_{\mathrm{row}}\|^2
\operatorname{diag}(\Phi_a,\ldots,\Phi_a).
\qquad}
\tag{16}
\]

For homogeneous junctions of parities \(\epsilon_i\), use the amplified input representation with entries \(\sigma_a\circ\vartheta^{\epsilon_i}\). The same proof gives (16) with the \(i\)-th diagonal map replaced by \(\Phi_a\circ\vartheta^{\epsilon_i}\). Because every \(\varphi\in\mathcal S\) and every cup output is parity invariant, applying \(\varphi\) removes these twists. In particular, for every scalar column \(z\),

\[
\varphi\!\left(\sum_{i,j}\overline z_i\Gamma_{ij}(\,\cdot\,)z_j\right)
\leq
\|T_{\mathrm{row}}\|^2\|z\|^2\,
\varphi\Phi_a.
\tag{17}
\]

Every positive junction branch is consequently supported below \(p_{\varphi\Phi_a}\leq P\), whether or not its normalized state has separately been shown translation invariant. This is a genuine domination by an admitted tangent cup output. It proves preservation of the support and cannot supply a positive primary component on the complement in (5).

In a common full field enlargement, an observable-cyclic source envelope can additionally contain vectors such as \(\sigma_b(U)Q_b\xi\). An isolated anchored primary is not itself a gauge-invariant physical test, so the existing physical observable-envelope theorem does not automatically include that field vector. Even when an appropriate physical combination belongs to that envelope, normality in its central tangent folium is not the assertion that the vector lies in the ordinary support \(Q_b\), and is not a proof of joint zero energy and momentum. A primary insertion \(\sigma_b(U)\) is not a full junction commuting with the represented field action; the domination argument (16) does not apply to it.

## Exact support criterion for an additional operation

Let \(\Xi:A\to A\) be a normalizable CP operation whose dual sends every state in \(\mathcal S\) to a positive functional supported below \(P\). A normalized tangent-preserving channel is one example. Positivity gives

\[
\varphi\bigl(\Xi^{**}(1-P)\bigr)=0
\quad(\varphi\in\mathcal S).
\]

The positive square root of \(\Xi^{**}(1-P)\) kills every \(p_\varphi\), hence their join. Therefore

\[
\boxed{\qquad
P\Xi^{**}(1-P)P=0.
\qquad}
\tag{18}
\]

Conversely, (18) says that \(\Xi\) preserves the entire normal positive face supported by \(P\). In a Stinespring representation it is precisely

\[
(1-\pi_\Xi(P))V_\Xi P=0.
\tag{19}
\]

For the primary congruence \(\operatorname{Ad}U\), (4) instead gives

\[
P\operatorname{Ad}U(1-P)P=P.
\tag{20}
\]

Thus there is no positive coefficient \(\varepsilon>0\) for which

\[
\Xi-\varepsilon\operatorname{Ad}U\geq0
\tag{21}
\]

when \(\Xi\) has property (18). The normally extended difference evaluated at \(1-P\), and compressed by \(P\), equals \(-\varepsilon P\). This rules out positive domination, and therefore also CP domination, of any nonzero primary-conjugation branch by the known support-preserving cup/junction operations. The positive identity summand in (6) is compatible with (18), since the identity map preserves \(P\); it cannot be reassigned to a primary conjugation.

## The induced current functional that would have to return

Choose a screened state \(\varphi=\varphi E\in\mathcal S\), and write \(\sigma=\varphi|_B\). The actual primary packet defines a normal UCP map on the current bidual,

\[
\mathcal K_U(b)=E^{**}(U b U),
\qquad b\in B^{**}.
\tag{22}
\]

Its induced current state is

\[
\mu_U(b)=\sigma(\mathcal K_U(b))=\varphi(UbU).
\tag{23}
\]

Using (3)–(4) and current bimodularity gives the exact two blocks

\[
\boxed{\qquad
P\mathcal K_U(P)P=0,
\qquad
P\mathcal K_U(1-P)P=P.
\qquad}
\tag{24}
\]

Thus

\[
\mu_U(P)=0,
\qquad \mu_U(1-P)=1.
\tag{25}
\]

Equation (22) retains the actual primary insertion. It is not identified with a single DHR endomorphism without supplying its charged-field decomposition. It is nevertheless a precise current-support test for primary-sector absorption.

A physical theorem giving, for this \(\mu_U\), a positive domination

\[
\mu_U\leq C\,\tau|_B,
\qquad \tau\in\mathcal S,
\qquad C<\infty,
\tag{26}
\]

would contradict (25) immediately. More generally, placing its support in \(P\) would suffice. If \(P\) is separately proved central in \(B^{**}\), normality in that *current* tangent folium would provide such support inclusion, but that is exactly a global charge-absorption statement; local normality and finite index do not supply it. Without centrality, normality in a representation with the same central carrier is weaker than support inclusion in \(P\).

The existing full-junction bound (17) dominates cup-source branches. It is not (26), because the primary insertion in (22) lies in the complementary block (15). A genuine source-ground return or a physical induction theorem must control that block. No KMS assumption or global charge-normality theorem has been inserted here.

## Consequence

Under zero neutral response, physical neutralized cup closure yields the nonzero projection \(P\in B^{**}\) with \(PUP=0\) for every real compact primary unitary. Full-junction matrix maps preserve this equation exactly, including their off-diagonal entries, and their available positive domination stays inside \(P\). They therefore do not force primary-induced support invariance.

The sharp missing result is return of the actual current functional (23), or another positive primary-containing operation, to the universal tangent support. Equations (18)–(25) state both the necessary support criterion and why a positive primary subchannel cannot already be hidden in the existing cup/index decomposition.
