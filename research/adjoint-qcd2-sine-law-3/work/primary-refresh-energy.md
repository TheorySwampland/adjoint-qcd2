# Physical energy of a primary refresh

Status: a single-packet square-root refresh has a circumference-uniform physical energy cost, and disjoint packets admit an additive cost bound. This closes the complete energy comparison left open in [primary-variation.md](primary-variation.md), using the inherited local current and ordinary-workspace estimates. It gives an actual constrained massless energy–Gram tradeoff. The guaranteed Gram density tends to zero with the allowed excess energy density, so it does not prove a nonzero bulk first mass coefficient. The derivation and its inherited continuum estimates await independent review.

Follow-up: [ground stationarity](primary-refresh-stationarity.md) bounds the full exterior electric metric-contraction deficit and its initial susceptibility by the same local packet cost. [Normalized cooling](refresh-cooling.md) removes the excess density even at fixed nonzero refresh strength, without a gap; retention of the newly created fixed-band Gram during that cooling remains open. The [small-refresh calculation](refresh-linear-response.md) quantifies the nonuniform density derivative that prevents a bare first-variation shortcut.

## Physical positive amplitude

Work in the exact reflection/current representation used in the inherited [mass-saturation theorem](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md). Its positive amplitudes are Hilbert–Schmidt fields $P(A)\geq0$, with the normalized Clifford trace retained. Write $\rho(A)=P(A)^2$. The notation $A$ can be used in an unreduced local gauge frame or in the associated holonomy bundle; the two descriptions retain the same covariant derivatives.

Choose a proper interval $I$ of width $\ell$, an anchor $a\in I$, and a real smooth packet $f$ supported away from the ends of $I$, with $\|f\|_2=1$. Define

$$
U_b(A)=\sqrt2\int_I f(x)\,
\operatorname{Ad}W_A(a,x)^{bc}\psi_L^c(x)\,dx,
\qquad b=1,\ldots,d,\quad d=N^2-1.
\tag{1}
$$

All Wilson paths in (1) lie in $I$. At each gauge coordinate the $U_b$ are Hermitian involutions with $\{U_b,U_c\}=2\delta_{bc}$. Define

$$
\mathcal C_I(\rho)=\frac1d\sum_bU_b\rho U_b,
\qquad
\rho_t=(1-t)\rho+t\mathcal C_I(\rho),
\qquad P_t=\sqrt{\rho_t}.
\tag{2}
$$

This is a variational map of positive amplitudes. It is not being identified with a linear quantum channel on the full left-right physical density $|P\rangle\langle P|$.

Gauge covariance is exact. Under a local transformation $g$ the packet family rotates by $\operatorname{Ad}g(a)$ in addition to the common change of frame of $\rho$. Orthogonality of that color rotation makes the sum in (2) equivariant. Functional calculus then gives the same Gauss transformation law for $P_t$ as for $P$. The same argument applies to the calibrated center transformation: its only residual packet frame is the adjoint frame at the anchor. Thus a neutral input gives a neutral output, with the inherited fine-link reference $s_N$ unchanged.

The operation preserves the reflection grading. Each $U_b$ is odd, so conjugation preserves an even $\rho$; its square root is again even. The ordinary matrix/spectator realization when the Clifford rank is odd may be used throughout: conjugation and functional calculus preserve the original physical Clifford subalgebra and its spectator constraint. In particular no extra physical parity sector is inserted.

Pointwise trace is preserved,

$$
\operatorname{Tr}_\tau \rho_t(A)
=\operatorname{Tr}_\tau\rho(A),
\tag{3}
$$

so normalization and every common scalar subtraction in the gauge form are retained exactly.

## Convexity reduces the estimate to full refresh

The massless form on positive amplitudes has three relevant parts:

* One-chiral anticommutator terms are linear in $\rho=P^2$.
* A current square is a Wigner–Yanase Dirichlet form $\|[J,\sqrt\rho]\|_2^2$.
* A radial or unreduced electric derivative is a square-root Hellinger derivative, including its conjugation connection.

Joint concavity of the square-root affinity proves convexity of the latter two forms. For the derivative term, apply affinity concavity to densities at nearby gauge coordinates and take the difference quotient. The gauge connection acts by the same conjugation on both densities, so this argument is covariant. It also proves preservation of the relevant form domain. The scalar term is linear by (3).

Consequently, once the full refresh $P_1=\sqrt{\mathcal C_I(P^2)}$ is in the physical form domain,

$$
q_0[P_t]\leq(1-t)q_0[P]+tq_0[P_1].
\tag{4}
$$

It is enough to bound the cost of $t=1$. This avoids bounding the mixed term of primary-variation.md by a global Cauchy–Schwarz estimate against a divergent raw electric norm.

## Exterior electric contraction

Use the actual unreduced local gauge frame before making any inverse-Gauss decomposition. An electric variation on a link or smooth test support disjoint from $I$ commutes with every Kraus field in (1): both its fermion support and every Wilson path are contained in $I$. Therefore $\mathcal C_I$ intertwines that electric transport.

Petz-affinity contraction under $\mathcal C_I$ then gives, by a difference quotient,

$$
\|D_{\mathrm{ext}}P_1\|_2^2
\leq\|D_{\mathrm{ext}}P\|_2^2.
\tag{5}
$$

The statement is first made for finitely many smooth exterior electric tests. It is not a pointwise estimate on the continuum vacuum field. Sum the corresponding positive regularized squares with the same regulator on both sides. Their state-independent electric scalar is the same because the Hamiltonian and the pointwise norm (3) are unchanged. The established local electric form limit then gives the exterior renormalized comparison. Thus no ultraviolet logarithm is multiplied by a new constant in using (5).

After gauge reduction, (5) includes the cancellation between rotor and Gauss-prefix contributions. Checking only a bare holonomy derivative would miss that cancellation. Conversely, the unreduced support argument does not assume that a color-averaged channel automatically preserves arbitrary exterior electric operators: it uses the actual anchored paths in (1).

## Output local free moment

Choose an enlarged interval $I^+$ of width $b=O(\ell)$, with a smooth cutoff $\chi=1$ on the packet support and $\operatorname{supp}\chi\subset I^+$. Let $T(\chi^2)$ denote the sum of the two physical chiral stress forms in the supplied covariant frame.

Stress expectations on a positive reflected amplitude depend linearly on its one-chiral density. For the one-chiral kinetic generator $H_\chi$, the packet Ward relation is

$$
[H_\chi,U_b(f)]=U_b(D_\chi f).
\tag{6}
$$

Since $\chi=1$ on $\operatorname{supp}f$, $D_\chi f$ is the covariant derivative of the packet there. Its Wilson transport removes the background connection from the derivative of the scalar profile. Hence, for a fixed packet shape,

$$
\left|
\langle T(\chi^2)\rangle_{P_1}
-\langle T(\chi^2)\rangle_P
\right|
\leq C_N\|f'\|_2\leq C_N/\ell.
\tag{7}
$$

The bounded operator behind (7) is the rank-two Majorana-reflection commutator. Its bound is independent of the incoming state, including exterior entanglement.

Extract the fields on a slightly smaller neighborhood of $I$ into an ordinary fixed-size workspace by the smooth two-row CAR construction of [source-reclosure.md](source-reclosure.md). This is a device for evaluating local moments, not an added physical circle. Its free-energy expectation is bounded by the local stress expectation in (7) plus $C_N/\ell$.

On this fixed workspace the smooth reference $F_{g,\mathrm w}$ differs from the physical massless free form by a bounded CAR operator with norm

$$
\|F_{g,\mathrm w}-H_{0,\mathrm w}-c_{\mathrm w}I\|
\leq C_N(g+g^2b).
\tag{8}
$$

The off-diagonal reference kernel is trace class. Its left-right reflected pairing is therefore bounded by its CAR norm; no extra primary affinity estimate is needed to use (8). The finite zero-mode block is retained.

The workspace Pauli bound consequently controls its local-number square and every local Wick-kernel estimate required below. In particular,

$$
\langle F_{g,\mathrm w}\rangle_{P_1}
\leq C_N\left[
\langle T(\chi^2)\rangle_P+\ell^{-1}+g+g^2\ell
\right],
\tag{9}
$$

with the harmless QEI lower-bound scalar understood. The same bound holds for the input. These are unconditional moments on the actual reflected states.

## The actual smooth electric mean

Let $\overline E_{I^+}=b^{-1}\int_{I^+}E(x)\,dx$ be the covariant interval mean used in the exact mean/Dirichlet decomposition. One may first use smooth approximating weights and then take this mean in the inherited averaged-electric form domain. Its normalized spatial weight has $L^1$ norm bounded independently of circumference. Differentiating a Wilson path in (1) under this electric variation multiplies the packet by the integral of that weight along the portion of the path between the anchor and $x$. This multiplier is bounded uniformly.

Thus the derivative of the packet Stinespring isometry has a bounded finite-color defect. One may retain the genuine adjoint anchor ancilla during this calculation; its connection is differentiated at the same anchor. The constant anchor rotation cancels by equivariance. The direct square-root derivative contraction, followed by the elementary squared-norm bound, gives

$$
\boxed{\quad
\langle\overline E_{I^+}^{\,2}\rangle_{P_1}
\leq C_N\left[
\langle\overline E_{I^+}^{\,2}\rangle_P+1
\right].
\quad}
\tag{10}
$$

This mean is the actual covariant averaged electric operator. It is not a raw point field or a separately assigned color charge. Its finite input moment is exactly the one supplied by the inherited averaged-electric estimate.

The explicit centered defect calculated in primary-variation.md is consistent with (10): its total charge vanishes, its primitive is supported in $I$, and its integrated scalar norm is $O_N(\ell)$. For the present full-refresh estimate no sign is assigned to its mixed term.

## Complete interval electric form

Apply the exact Gauss-law decomposition on $I^+$ to the output itself. The output is gauge invariant by (2), so it has no unretained endpoint source. The interval electric form consists of its actual mean square and the centered physical vector-current form with Dirichlet kernel

$$
G_D(x,y)=\min(x,y)-xy/b.
\tag{11}
$$

Use the same physical local scalar convention for input and output. The inherited [local-current-form theorem](../../adjoint-qcd2-sine-law-2/work/local-current-form.md), evaluated on the ordinary workspace, bounds the full centered form above and below by its local-number square, hence by (9). This theorem retains the quartic term, pairing and creation leakage, and the quadratic contraction. No square of a compressed charge is substituted.

The ordinary workspace's convenient vacuum convention is converted to that same physical local scalar before comparison. At its fixed circumference the covariance difference from the supplied large circle is a regular local kernel with a finite scalar correction, covered by the inherited workspace construction. It changes the constant in (12), not a term proportional to the large circumference or an uncanceled cutoff logarithm.

Combining that theorem with (10) bounds the *difference* of the complete input/output interval electric forms:

$$
q_{E,I^+}^{\mathrm{loc}}[P_1]
-q_{E,I^+}^{\mathrm{loc}}[P]
\leq C_N g^2\ell
\left[
1+\ell\langle T(\chi^2)\rangle_P
+\langle\overline E_{I^+}^{\,2}\rangle_P
+g\ell+(g\ell)^2
\right].
\tag{12}
$$

The QEI scalar makes the bracket positive after changing $C_N$. The input and output occupy the same interval with the same norm. Their common electric vacuum scalar cancels before taking the limit. In particular, (12) does not discard a raw positive current square and leave its ultraviolet subtraction behind.

The complement of $I^+$ is covered by (5). The global free-energy cost follows from (6) without a cutoff profile. Together with (4), this proves the single-packet estimate

$$
\boxed{\quad
q_0[P_t]-q_0[P]
\leq
C_Nt\left\{
\ell^{-1}
+g^2\ell
\left[
1+\ell\langle T(\chi^2)\rangle_P
+\langle\overline E_{I^+}^{\,2}\rangle_P
+g\ell+(g\ell)^2
\right]\right\}.
\quad}
\tag{13}
$$

At fixed $g\ell$, a translation-averaged tangent input has bounded bracket by the inherited free-density and smooth-electric estimates. Thus (13) is $O_N(tg)$, independently of $L$.

For the form-domain passage, begin on the smooth gauge/current core with finite CAR approximations to the packet. Equivariance preserves the Gauss and enhanced-stabilizer conditions. Equations (5), (9), and (10), together with the complete interval bound, give uniform shifted form bounds for the square-root outputs. The same affinity contraction supplies convergence of their norms and closed derivative forms. The inherited wall and current-form closure then puts $P_t$ in the original physical domain. This is a continuum variational construction; no proper isometry on a finite Clifford module is asserted.

## Disjoint refreshes do not accumulate an uncontrolled local cost

Choose packets $f_j$ with disjoint supports $I_j$ and disjoint enlarged intervals $I_j^+$ of a fixed multiple of $\ell$. Each packet is anchored and transported inside its own interval. The underlying involutions belonging to different packets anticommute, so their conjugation channels commute:

$$
\mathcal C_{I_i,t_i}\mathcal C_{I_j,t_j}
=\mathcal C_{I_j,t_j}\mathcal C_{I_i,t_i}.
\tag{14}
$$

The gauge-coordinate coefficients commute as well: they are multiplication operators supported on the separate path intervals.

Two facts keep the local input of (13) controlled throughout a sequence of refreshes.

* A refresh on $I_j$ fixes every one-chiral even stress observable supported in $I_i^+$, $i\ne j$. Thus its expectation, linear in the chiral density, is unchanged.
* The same refresh intertwines the smooth electric transport supported in $I_i^+$. The square-root contraction (5) therefore makes the corresponding mean-electric squared norm nonincreasing.

The bounded off-diagonal reference correction (8) is state independent. Consequently no conditional independence, Gaussian approximation, or source-label conditioning is needed at the next packet. Applying (13) successively gives, for $M$ packets and $g\ell$ fixed,

$$
\boxed{\quad
q_0[P_{\boldsymbol t}]-q_0[P]
\leq C_Ng\sum_{j=1}^M t_j
\quad}
\tag{15}
$$

on a family with the stated initial uniform local moments. The successive square roots are exactly the square root of the composed chiral density channels, since each next step starts from the previous amplitude squared.

## Retaining the affinity and a fixed physical band

The packet-affinity bound of primary-variation.md gives, at the refreshed packet,

$$
G_{P_{\boldsymbol t}}(U_{j,a})
\geq 2\sqrt{\frac{t_j(1-t_j)}d}.
\tag{16}
$$

One can also see directly why later packets do not destroy it: their channels commute with $\operatorname{Ad}U_{j,a}$, so Petz-affinity monotonicity makes that affinity nondecreasing. Formula (16) holds pointwise in the conditioned holonomy, multiplied by its unchanged density weight, and then integrates.

For equal $t\in(0,1/2]$, take $M\geq cL/\ell-O(1)$ separated packets. The color packets are an orthonormal family in the covariantly transported one-particle space. Let $P_Q$ be a physical covariant momentum cutoff lying below the plateau of a smooth positive mass band. Smoothness of the fixed packet shape gives

$$
\|(1-P_Q)f_j\|_2\leq C_s(Q\ell)^{-s},
\tag{17}
$$

uniformly in $j,L$ and the compact holonomy. Fix $Q=Q(t)$ large enough that this is less than half the square root of the lower bound in (16). The CAR norm and the Hilbert–Schmidt sandwich inequality then retain a fixed fraction of (16) for $U(P_Qf_j)$.

Since the original packet family is orthonormal,

$$
\sum_{j,a}|P_Qf_{j,a}\rangle\langle P_Qf_{j,a}|
\leq P_Q.
\tag{18}
$$

The map $f\mapsto P_{\boldsymbol t}^{1/2}\psi(f)P_{\boldsymbol t}^{1/2}$ is linear into a Hilbert–Schmidt space. Its positive quadratic form and (18) therefore bound the sum of packet Grams by the actual positive physical-band mass Gram. With its fixed source normalization retained,

$$
\boxed{\quad
\frac{\Gamma_{Q(t)}(P_{\boldsymbol t})}{L}
\geq c_N g\sqrt t-o_L(1),
\qquad
\frac{q_0[P_{\boldsymbol t}]-q_0[P]}{L}
\leq C_Ng^2t+o_L(1).
\quad}
\tag{19}
$$

The band is fixed after choosing $t$, before $L\to\infty$. No compactly supported packet is falsely treated as exactly band limited.

If a scalar-current amplitude is desired, apply the inherited Clifford square-root conditional expectation. It preserves norm and sector, lowers massless energy, and retains at least $1/(N-1)$ of the positive band mass Gram. Absorb that fixed factor into $c_N$ in (19). Translation averaging the squared amplitude and then taking its square root also lowers energy and retains the integrated band Gram by joint affinity concavity. Thus (19) is available on translation-averaged positive scalar-current families.

An exact finite-circle positive current ground supplies an admissible starting family with zero excess energy and the required uniform local moments. The result is therefore an actual constrained massless energy–Gram witness, not only an estimate assuming a preexisting primary affinity.

## What the tradeoff does not establish

For dimensionless excess-density allowance $\varepsilon=(q_0-E_*)/(g^2L)$, equation (19) gives a positive Gram witness of order $g\sqrt\varepsilon$, with a fixed physical band chosen for each $\varepsilon>0$. This tends to zero as $\varepsilon\downarrow0$. The ordered tangent minimization requires that last limit, so the estimate does not prove $\beta_0<0$ or any positive string-tension slope.

Nor is a strict finite-mass quadratic vacuum-energy decrease inferred from (19). Such an inference would have to retain the common mass-coordinate $O(m^2L)$ remainder and its scalar. The present result concerns the actual massless constrained energy and its physical-band Gram alone.

The new conclusion is the complete physical cost of creating local primary coherence and its additive extension to a density of disjoint packets. It controls the gauge mean, the centered Wick form, the shared scalar, and the state correlations that the scalar noise estimate in primary-variation.md did not address.
