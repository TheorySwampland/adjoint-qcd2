# Colored-time convergence at a fixed current cutoff

Status: a fixed-spatial-cutoff identification of smooth Gaussian current histories with the canonical source heat trace. The proof uses the actual finite-current vector loop action, uniform relative-form convergence on regular gauge domains, a deterministic Gibbs trace bound, and uniform rotor-wall exhaustion. It includes the matched scalar and any fixed finite sequence of bounded full-field junctions. Constants may depend on the spatial cutoff. No joint spatial/temporal limit, independent rewhitening across gauge charts, or quarter-turn identity is asserted.

The previously established [trace-tail theorem](renormalized-trace-tail.md) concerns the canonical spatial cutoff after the temporal limit. It explicitly did not identify a colored-time history integral. The present result supplies that separate fixed-cutoff interface for the time regularization specified below.

## The fixed source operator

Fix $N,L,g$, a finite source-module sum, and a spatial cutoff $R$. Use the real Hermitian covariance and source placement of [current-control-bundle.md](current-control-bundle.md). With the positive soft block retained in the backbone, the physical cutoff form is

$$
H_R=A+\frac12\sum_{j=1}^{d_R}L_j^2-C_R I,
\qquad
L_j(h)=Q(f_j(h,\cdot)).
\tag{1}
$$

Here $A$ includes the covariant free stress, compact rotor with its inherited mechanical connection, every positive soft-wall term, and the finite scalar convention. The $f_j$ are real finite Fourier profiles for the retained hard modes. The finite zero-mode ordering term identified in current-control-bundle.md is included if that ordering is used on the nonsinglet comparison space. It vanishes on the physical residual-Gauss subspace. The scalar $C_R$ is the actual canonical hard-mode subtraction.

Individual current controls are represented on the enlarged current-section Hilbert space; they need not preserve Gauss neutrality. The physical restriction is taken after the gauge-covariant average. No Gauss projection is inserted after every infinitesimal colored-control step.

First restrict the rotor coordinate to a smooth regular Dirichlet domain $\Omega$ compactly inside the alcove. After a harmless scalar shift, the backbone has a Gibbs semigroup and its form domain is

$$
V_\Omega=D(G_\Omega^{1/2}),
\qquad
G_\Omega=1+K+\Delta_{\Omega},
\qquad
A_\Omega\geq c_\Omega G_\Omega-C_\Omega,
\tag{2}
$$

with equivalent form norms. This follows from the inherited fixed-circle current estimate: all retained inverse covariant frequencies are bounded on $\Omega$, each smooth current is $(K+1)^{1/2}$-bounded, and the finite soft sum is positive and $K$-form bounded there. The finite-source affine character estimate supplies the Gibbs property, not merely compact resolvent.

## A specified temporal Gaussian approximation

Let $B=(B^1,\ldots,B^{d_R})$ be independent standard real Brownian motions on $[0,t]$. A convenient periodic white-noise realization is $B^j(s)=\xi^j(1_{[0,s]})$, where $\xi^j$ is white noise on the time circle of length $t$. Its constant Fourier coefficient supplies the Brownian endpoint; the remaining coefficients supply the bridge. The process is not pinned to return to zero.

Choose real even nonnegative periodic approximate-identity kernels $k_S$, for example the periodic heat kernel with Fourier multiplier $e^{-\omega^2/(2S^2)}$. Put

$$
\eta_S^j=k_S*\xi^j,
\qquad B_S^j(s)=\int_0^s\eta_S^j(r)\,dr.
\tag{3}
$$

These are smooth Gaussian histories with covariance multiplier $\chi_S=|\widehat k_S|^2$. Their natural enhanced paths converge to the ordinary Stratonovich Brownian rough path, for every roughness exponent $p>2$.

For this particular approximation the covariance hypothesis can be checked directly. The mixed second derivatives of the covariances of $(B_S,B)$ are $k_S*k_S$, $k_S$, and the periodic delta measure. They are nonnegative measures with uniformly bounded mass on $[0,t]^2$. Thus their joint covariances have uniformly bounded two-dimensional $1$-variation. Also

$$
\sup_{0\leq s\leq t}\mathbb E|B_S(s)-B(s)|^2
=\sup_s\|k_S*1_{[0,s]}-1_{[0,s]}\|_2^2\longrightarrow0.
\tag{4}
$$

The Gaussian rough-path comparison theorem then gives the stated enhanced convergence. A primary formulation is [Friz–Victoir, Theorem 1 and Section 2](https://arxiv.org/html/0711.0668). Their Karhunen–Loève approximation result also covers the corresponding finite Fourier projections. The stochastic area is part of this assertion: convergence of the scalar covariance alone would not exclude an additional bracket drift.

The finite family $f_j$ is fixed in the canonical current frame. A change of gauge frame transports that entire family and the actual mechanical connection. A holonomy-dependent rewhitening followed by a fresh declaration of the same colored Gaussian law is a different regulator, since it changes its two-time covariance. The theorem may be applied separately to both regulators. [White-current-frame.md](white-current-frame.md) proves that, for an orthogonal change restricted to fiber-current directions in the same retained range, both white-time limits have exactly the same $H_R$; no finite-colored-law equality is needed.

## Smooth loop flow and its source representation

For the control in (3), solve

$$
\partial_s g_S(s,h,x)
=i\sum_j f_j(h,x)g_S(s,h,x)\eta_S^j(s),
\qquad g_S(0,h,x)=I.
\tag{5}
$$

At every $h$ this is a smooth periodic $\mathrm{SU}(N)$ loop in $x$. Its limit is the solution of the same finite-driver rough differential equation with the Stratonovich Brownian enhancement.

On compact $\overline\Omega$, the profiles and any prescribed finite number of their $h,x$ derivatives are bounded. Differentiating (5) with respect to those parameters gives the corresponding finite system of linear variation equations. Rough differential-equation continuity therefore gives, in probability and along almost-sure subsequences,

$$
g_S\longrightarrow g
\quad\text{uniformly in time in }C_h^1C_x^k(\overline\Omega\times S^1)
\tag{6}
$$

for every fixed finite $k$ needed below. The parameter norms of both $g_S$ and their inverses remain bounded along each convergent sample sequence. This is finite-driver smooth spatial control; it makes no assertion about loop representations at the spatial white-noise threshold.

Let $U_S(s)$ be multiplication by the actual vector-current source unitary $\pi(g_S(s,h,\cdot))$. The left and right affine cocycles cancel, so this is a genuine loop action. Its strong continuity in the admitted smooth-loop topology gives strong-star convergence of $U_S$ to $U$, uniformly on compact time intervals on each fixed vector.

The deterministic controlled evolution is

$$
\partial_s W_S(s,r)
=\left[-A_\Omega+i\sum_j\eta_S^j(s)L_j\right]W_S(s,r).
\tag{7}
$$

It is understood through the common-form evolution, equivalently the backbone heat/current-unitary product limit. Gauging away the noise gives

$$
W_S(s,0)=U_S(s)T_S(s,0),
\qquad
\partial_sT_S=-U_S(s)^*A_\Omega U_S(s)T_S.
\tag{8}
$$

## Verification of common-form convergence

On $\Omega$, a smooth vector loop and its inverse preserve $V_\Omega$. This is an energy-domain statement, not operator-norm continuity of the unbounded-generator representation.

The needed facts follow from the actual current Ward formulas. For a smooth current profile $v$, conjugation has the form

$$
U(g)^*Q(v)U(g)=Q(\operatorname{Ad}(g^{-1})v)
\tag{9}
$$

in the anomaly-free vector representation. The one-chiral Sugawara terms acquire their usual smooth current and scalar terms; both are retained. Covariant differentiation gives

$$
U(g)^*\nabla_hU(g)=\nabla_h+iQ(a_g(h,\cdot)),
\tag{10}
$$

with the actual connection included in $a_g$. In the constant-Cartan massless frame the radial connection is zero; in another frame (10) transports it. Scalar connection terms, when present in an individual chiral description, are retained before using vector anomaly cancellation.

Smooth-current energy bounds control every $Q(v)$ in (9)–(10) from $D((K+1)^{1/2})$ to the fiber Hilbert space. The transformed free, finite soft-square, and radial forms are therefore continuous in the profiles and the finite derivatives in (6), relative to $G_\Omega$. In particular, on each convergent sample sequence there are random finite constants $c_*>0$, $C_*$ and errors $\epsilon_S\to0$ such that

$$
\begin{aligned}
a_S(s)[\zeta]+C_*\|\zeta\|^2
&\geq c_*\|\zeta\|_{V_\Omega}^2,\\
|a_S(s)(\zeta,\theta)-a(s)(\zeta,\theta)|
&\leq\epsilon_S\|\zeta\|_{V_\Omega}\|\theta\|_{V_\Omega},
\end{aligned}
\tag{11}
$$

uniformly in $s$, where $a_S(s)=q_{A_\Omega}(U_S(s)\cdot,U_S(s)\cdot)$ and $a$ uses $U$.

For the soft squares, (9) is applied before their bounded-on-$\Omega$ coefficients are estimated. For the rotor, (10) retains its cross term with $\nabla_h$ and its current square. This is why neither a missing rotor connection nor an unproved wall-domain invariance is hidden in (11). No operator-norm estimate for $U_S-U$ is claimed.

The [colored-time trace lemma](time-colored-trace.md) now applies. Its forward/backward form-energy estimate turns (11) into operator-norm convergence of $T_S$. Frozen conjugated-backbone products have the same free-heat singular-value envelope. This upgrades the convergence to trace norm, and strong-star endpoint convergence in (8) gives

$$
\boxed{\qquad
W_S(t,0)\longrightarrow W(t,0)
\quad\text{in probability in }\mathcal S_1.
\qquad}
\tag{12}
$$

The pathwise bound is deterministic:

$$
\|W_S(t,0)\|_1,\ \|W(t,0)\|_1
\leq\operatorname{Tr}e^{-tA_\Omega}.
\tag{13}
$$

Thus the possibly large random constants in (11) need no exponential-moment estimate. Equation (13) turns (12) into $L^1(\mathcal S_1)$ convergence.

## Identification of the annealed generator

To identify the limit without an additional operator-core claim, compare it with independent-coordinate Gaussian kicks. On a time mesh of size $\delta$, use backbone factors $e^{-\delta A_\Omega}$ and, once per coordinate in a fixed order, current unitaries $e^{i\sqrt\delta Z_jL_j}$.

Each coordinate has the exact spectral average

$$
\mathbb E e^{i\sqrt\delta Z_jL_j}
=e^{-\delta L_j^2/2}.
\tag{14}
$$

Independence gives the product of these positive heat factors. The finite closed-form product theorem consequently identifies their averaged limit as

$$
e^{-t(A_\Omega+\frac12\sum_jL_j^2)}.
\tag{15}
$$

The precise form-product statement and its source are recorded in time-colored-trace.md. It does not require the chosen Dirichlet form core to be an operator core for every generator.

The coordinate-axis Brownian interpolation has the same Stratonovich rough-path limit as (3). Its extra within-mesh antisymmetric areas have mean zero and total variance $O(\delta)$; there is no deterministic area drift. In the current interaction frame its product is exactly a product of frozen conjugated backbone forms. Equations (6), (11), and the same trace lemma therefore identify its pathwise limit with $W$. Passing expectations in the deterministic trace envelope (13) proves

$$
\boxed{\qquad
\mathbb EW(t,0)
=e^{-t(A_\Omega+\frac12\sum_jL_j^2)},
\qquad
\mathbb EW_S(t,0)\longrightarrow
e^{-t(A_\Omega+\frac12\sum_jL_j^2)}
\text{ in }\mathcal S_1.
\qquad}
\tag{16}
$$

In stochastic notation the contact is the usual Stratonovich correction $-\tfrac12\sum_jL_j^2$. There is no additional affine central contact in the vector loop action. The separate canonical vacuum subtraction has not yet been applied in (16).

## Compact rotor and soft-wall passage

The wall estimate in [current-control-bundle.md](current-control-bundle.md) is uniform in the deterministic colored history. Its fiber bound uses free covariant heat, unitary current and connection transports, and positive soft contractions:

$$
\|\mathcal V[\text{rotor path}]\|_2
\leq e^{Ct}\bigl(\operatorname{Tr}e^{-2ctK}\bigr)^{1/2}.
\tag{17}
$$

The difference between the full and killed kernels is bounded by (17) times the scalar rotor kernel of paths exiting $\Omega$. The accepted wall-capacity exhaustion therefore gives a Hilbert–Schmidt error tending to zero uniformly in $S$. Splitting a positive time interval into two halves and using the same control on both halves upgrades that error to trace norm. Temporal colored correlations across the halves do not enter this deterministic bound.

Hence the $\Omega$-limit can be interchanged with the fixed-$R$ temporal limit in (16). The resulting white-time operator is the original closed canonical source form, with all positive soft terms and stabilizer constraints retained.

There is also a full-linearization version when the history definition requires Gaussian controls for the retained soft modes themselves. Use the paired real comparison extension: its difference from a one-sided complex ordering is the residual-Gauss term, which vanishes on the physical subspace. On each regular $\Omega$ include those finitely many real directions among the $L_j$ and use the free/rotor backbone. The preceding proof applies because their coefficients are smooth and bounded there. Define the global colored history by the killed-rotor exhaustion. Bound (17) remains valid: the removed soft heat contractions are replaced by current unitaries of norm one. Its uniform wall estimate therefore again permits the two limits to commute. In the white-time limit the positive soft squares are reconstructed before the canonical wall closure is taken. No inverse is assigned to an exact stabilizer zero mode, and no individual soft-control unitary is declared to preserve the global wall form domain. A singular nonsinglet ordering drift is not moved into the free backbone and then treated as a uniformly bounded scalar.

This is an exhaustion of the gauge coordinate at fixed spatial cutoff, not a new spatial regulator estimate.

## The matched scalar

Let $C_{R,S}^{\mathrm{ref}}$ be the colored reference normalization obtained from the same canonical reference covariance and scalar convention as $C_R$. At fixed $R$ it is a finite sum of temporally mollified reference contractions, so

$$
C_{R,S}^{\mathrm{ref}}\longrightarrow C_R.
\tag{18}
$$

For example, in the untwisted reference convention of [two-cutoff-current-scalar.md](two-cutoff-current-scalar.md), the Ornstein–Uhlenbeck multiplier gives

$$
C_{R,S}^{\mathrm{ref}}
=\gamma_{L,g}c_N\sum_{n\leq R}\frac1n\frac{S}{S+\kappa n},
\qquad
C_R=\gamma_{L,g}c_N\sum_{n\leq R}\frac1n.
\tag{19}
$$

Any specified low-mode or reference-holonomy finite correction remains matched on both sides. A plane-reference scalar cannot replace it without its explicit finite difference. Scalar holonomy terms already in $A$ are likewise unchanged.

Multiplying the complete colored history by $e^{tC_{R,S}^{\mathrm{ref}}}$, equations (16)–(18) yield

$$
\boxed{\qquad
e^{tC_{R,S}^{\mathrm{ref}}}\mathbb EW_{R,S}(t,0)
\longrightarrow e^{-tH_R}
\quad\text{in trace norm at fixed }R.
\qquad}
\tag{20}
$$

All constants and scalar bounds here may depend on $R$. In particular (18) is not the uniform spatial estimate that would justify exchanging the two ultraviolet limits.

## Finite bounded full-field junctions

Use one common finite direct sum of all source Hilbert spaces appearing in the network. The controlled currents and backbone are block diagonal; each actual full-field junction is a fixed bounded rectangular block. Its current, connection, parity and winding relations are those in current-control-bundle.md and [temporal-source-trace.md](temporal-source-trace.md).

For finitely many positive time segments and bounded insertions $T_j$, the pathwise product has the deterministic bound

$$
\left|\operatorname{Tr}\bigl(T_mW_{R,S}(t_m)\cdots T_1W_{R,S}(t_1)\bigr)\right|
\leq
\left(\prod_j\|T_j\|\right)
\operatorname{Tr}e^{-(\sum_jt_j)A_\oplus},
\tag{21}
$$

before restoring the common scalar. Zero-length adjacent segments can be combined into one bounded insertion; total positive heat time is required. The same trace-ideal argument gives convergence after any fixed bounded center insertion. A center insertion at a finite cutoff is not relabeled as a sector restriction if that cutoff fails to commute with spectral flow.

Pathwise trace convergence, (21), and Gaussian comparison give the actual canonical network limit with $e^{-t_jH_{R,a_j}}$ on its source segments. The colored portions need not be independent at finite $S$; independence is used only in the white-time comparison construction. The number of junctions is fixed. Full junctions are not replaced by current-only maps or by cup compressions, and both fermion parities remain in the ordinary trace.

## Stability under a vanishing repaired control

The proof after (6) is pathwise and does not require the approximants themselves to retain an exactly Gaussian law. It applies whenever their enhanced finite-driver controls converge to the same canonical Brownian enhancement, with the required smooth parameter dependence on a regular gauge domain. A vanishing finite-variation correction is one sufficient case.

A more relevant case is a correction with a small random endpoint parameter $d_S$, multiplying an additional component of a jointly enhanced Gaussian driver. If $d_S\to0$ in probability, the joint enhanced drivers are tight, and the control transformation is smooth in $d_S$ with its first $h$-derivatives, rough-path continuity makes the resulting loop/form difference vanish. Cross iterated integrals must be retained. A small parameter multiplying white-time noise is not in general a small-total-variation correction, and its endpoint dependence is handled as a pathwise parameter rather than by an anticipative Itô rule. The deterministic bounds (13), (17), and (21) still supply trace uniform integrability.

This stability covers a fixed-spatial-projection endpoint repair once its control is expressed in this same canonical current frame and those enhanced-path hypotheses are verified. It does not identify a complete axial-curvature mollification with the canonical driver or prove gauge-patch law matching. The allowed same-range fiber-current frame changes are separately characterized in white-current-frame.md; changes involving rotor directions or a different projection range are not covered by that lemma.

## Remaining white-time gauge-law identification

After the temporal limit, applying the covariant spatial derivative to its inverse Coulomb covariance cancels that inverse on the retained nonzero-mode range. This algebraic cancellation, together with the separately retained rotor zero mode, is a useful starting point for identifying the canonical curvature law as $R\to\infty$. It does not by itself identify the complete torus law, its endpoint conditioning, or the renormalized critical quadratic functional along that approximation.

In particular, an adapted orthogonal change of a white-noise driver can preserve its Brownian law, whereas the same holonomy-dependent change before removal of the time coloring generally does not. A proposed white-time identification must retain the actual adapted transport, compact holonomy boundary condition, and the comparison between the covariant mode projection and the chosen rough-gauge approximation. Agreement of Wilson-loop laws alone would not prove convergence of the critical quadratic subtraction or of a decorated source amplitude.

No such last identification is proved here. The canonical fixed-$R$ histories and a separately constructed endpoint-repaired axial family are not silently identified because each has a limit. The result of this note is (20), with the actual rotor, scalar, Gauss restriction and finite full-field network retained. The subsequent gauge-law/critical-quadratic comparison, joint cutoff, and quarter-turn problems remain separate. For a normalized source/ordinary trace ratio, an identified common source-independent finite scalar cancels within each orientation; absolute finite-scalar matching is not an extra requirement for that ratio. The precise distinction is recorded in [white-current-frame.md](white-current-frame.md).
