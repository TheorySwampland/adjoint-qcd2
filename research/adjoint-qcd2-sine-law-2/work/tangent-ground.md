# Local ground functionals from the bulk tangent class

Date: 2026-10-29. Status: translation averages of every vanishing-excess-density sequence have local weak limits satisfying the algebraic ground-state criterion on the explicit physical test algebra of [tangent-local-core.md](tangent-local-core.md). The physical many-output theorem in [two-output-sewing.md](two-output-sewing.md), with the zero-mass local estimates of [soft-reference-occupied.md](soft-reference-occupied.md), makes this tangent class closed under spatial ergodic disintegration. Its bulk mass minimum is attained on a spatial ergodic ground state. Locality, bounded energy defects, and the ultraviolet source identification are supplied by actual regulator constructions; no finite-volume gap or projection onto exact ground vectors is assumed. The derivation and its imported estimates await later independent review. Identification with a complete infinite-line gauge-field net or a finite vacuum algebra, nonzero mass overlap, and the sine profile remain open.

## State class and local test

Fix $N,g$ and the common massless form, with its scalar subtraction at physical scale $g$. Set

$$
h_L=H_{0,L}^{\mathrm{loc}}-E_*(L)\geq0.
\tag{1}
$$

A tangent sequence consists of sector-$k$ density matrices $\rho_L$ such that

$$
\rho_L(h_L)/L\longrightarrow0.
\tag{2}
$$

The use of density matrices does not enlarge the tangent minimum in [mass-tangent.md](mass-tangent.md). Its upper and lower variational Taylor arguments apply verbatim to density matrices, because the form estimates and expectations are affine. They give the same bulk derivative. In particular one may average a sequence over translations and fermion parity without changing (2), its sector, or its integrated mass response. Make both averages from now on.

Use the norm-continuous physical test algebra $\mathfrak A$ constructed in tangent-local-core.md. It contains bounded gauge-invariant CAR polynomials with Wilson transport, compact spacetime smoothing, their norm limits, and the central flux observable $Z$. Its time derivation is

$$
\delta(A)=i[H_0,A].
\tag{3}
$$

On its local energy-smooth core, $A$ and $\delta(A)$ have uniformly bounded norms and fixed physical supports. At finite cutoff, both have exactly local representatives up to the exponentially vanishing error recorded there. The continuum operators are supported in a fixed enlarged interval. This localization follows from a propagation estimate for the unreduced local regulator, before Gauss reduction.

All tests act on the original physical Hilbert space and commute with the center projector. Odd homogeneous gauge-invariant tests may be used as Kraus operators in a parity-preserving channel. Their energy defects are even, so disjoint-support commutation below is ordinary commutation. A countable norm-dense family of smearing functions, filters and physical mass bands suffices; its invariant completion gives a separable test algebra when sequential compactness is desired.

## A local channel cannot extract bulk energy

Let $K_1,\ldots,K_s$ be bounded homogeneous local core operators with

$$
\sum_{a=1}^sK_a^\dagger K_a=I.
\tag{4}
$$

The associated trace-preserving completely positive map on states has dual

$$
\mathcal T^*(B)=\sum_aK_a^\dagger B K_a.
$$

It preserves the sector and the energy form domain. Its energy defect is the bounded, self-adjoint, even local operator

$$
D_{\mathcal T}
=\sum_aK_a^\dagger[H_0,K_a]
=-i\sum_aK_a^\dagger\delta(K_a).
\tag{5}
$$

Equation (5) follows from (4); a common scalar in $H_0$ cancels exactly. Bounded commutators justify it on the form domain, rather than merely on formal field polynomials.

Choose a fixed physical spacing $r$ large enough that the supports of the translated Kraus operators and all their defects are disjoint. A circle of length $L$ admits

$$
n_L\geq L/r-C
$$

such translated channels. Every translated channel fixes the even defects of the others. Composing them therefore gives the exact form identity

$$
\mathcal T_1^*\cdots\mathcal T_{n_L}^*(H_0)
=H_0+\sum_{j=1}^{n_L}\sigma_{x_j}(D_{\mathcal T}).
\tag{6}
$$

There is no product-state assumption. Equation (6) holds for arbitrarily entangled input states. At the regulator, one can first use the exactly local truncated-time representatives and then take the fixed-circle continuum limit; the exponentially small errors vanish before $L$ grows.

The output is a normalized state in the same sector. Positivity of (1) and translation invariance of the input give

$$
0\leq\rho_L(h_L)+n_L\rho_L(D_{\mathcal T}),
\qquad
\rho_L(D_{\mathcal T})\geq-\frac{\rho_L(h_L)}{n_L}.
\tag{7}
$$

For a tangent sequence, the last expression tends to zero. Hence every local weak limit $\omega$ satisfies

$$
\boxed{\quad \omega(D_{\mathcal T})\geq0.\quad}
\tag{8}
$$

Only the energy density was small. A fixed local channel can lower a non-ground local state by a fixed amount, and its disjoint translates would then lower the total energy by order $L$; (7) is the precise contradiction.

## Stationarity and positive time generator

For an even self-adjoint local core element $B$, apply (8) to the unitary channel with $U_t=e^{itB}$. Its bounded defect has the norm expansion

$$
U_t^\dagger H_0U_t-H_0=t\delta(B)+O(t^2).
$$

Both signs of $t$ are allowed, so $\omega(\delta B)=0$. Parity invariance makes the same expectation vanish for odd $B$. Density and compact time filtering extend this to time stationarity of $\omega$ on $\mathfrak A$.

For an arbitrary homogeneous local core element $A$ and $0<\varepsilon<\|A\|^{-2}$, use

$$
K_1=\sqrt\varepsilon A,
\qquad
K_0=(I-\varepsilon A^\dagger A)^{1/2}.
\tag{9}
$$

The functional calculus has a fixed spectral margin, so both Kraus operators remain in the bounded-commutator domain. Expansion in that graph norm gives

$$
D_\varepsilon
=-i\varepsilon\left[A^\dagger\delta(A)
-\frac12\delta(A^\dagger A)\right]+O(\varepsilon^2).
\tag{10}
$$

Stationarity removes the second term in expectation. Equations (8) and (10) yield

$$
\boxed{\quad -i\omega\bigl(A^\dagger\delta(A)\bigr)\geq0.\quad}
\tag{11}
$$

Parity invariance removes even-odd cross terms, extending (11) to general $A$ in the core. By stationarity, time evolution is implemented in the GNS representation by $U(t)=e^{itK}$ with $K\Omega_\omega=0$. On the core,

$$
\langle\pi(A)\Omega_\omega,K\pi(A)\Omega_\omega\rangle
=-i\omega(A^\dagger\delta A)\geq0.
$$

The core is dense and closed under compact smooth time convolution. Approximating the spectral time filters by such convolutions shows that a negative spectral subspace of $K$ would violate this inequality. Thus $K\geq0$.

Every tangent local weak limit is consequently an algebraic ground state of the actual induced dynamics on $\mathfrak A$. This is stronger than stationarity. It is weaker than a classification of all infinite-volume ground representations, and it does not require $\rho_L$ to approach an exact finite-circle ground projector.

## A fixed physical mass band can be time filtered

Let $V_{Q,L}^{\mathrm{phys}}$ be the physical-band source of [tangent-mass-source.md](tangent-mass-source.md), with fixed $Q\geq g$. Write its spatial density as $A_{Q,L}(x)$, using a smooth square factor of the nonnegative covariant momentum cutoff. The CAR norm bound is

$$
\|A_{Q,L}(x)\|\leq C_NQ.
\tag{12}
$$

Truncating the two Schwartz-smoothed field legs to physical radius $R$ gives local gauge-invariant seeds with norm error $C_{N,p}Q(QR)^{-p}$. This is uniform in the gauge connection, because adjoint parallel transport is unitary. Compact spacetime filtering puts these approximants in the local core. Their norm limit is a well-defined element of $\mathfrak A$.

It remains to justify that time filtering preserves the limiting mass expectation. One should not assume norm-time continuity of the unfiltered band density. A direct variational stationarity estimate supplies the needed result.

The integrated finite-band operator is bounded at fixed $L$ and has norm $O_N(QL)$. Its physical gauge-covariant definition preserves every flux sector. Consider the exact isospectral form orbit

$$
q_t[\psi]=q_{L,0}[e^{itV_{Q,L}^{\mathrm{phys}}}\psi].
\tag{13}
$$

Its one-particle generator has the smooth compact momentum symbol $i(1-\chi(p/Q))\sigma_1$. The divided-difference argument in [density-stationarity.md](density-stationarity.md) applies componentwise to this matrix symbol. It has no ultraviolet tail, its divided soft-charge commutator is regular at every wall, and its holonomy derivative is absolutely summable. The exponent therefore preserves the inherited common form domain and center transition. The physical finite normal-ordering term is retained in this orbit. If it is represented as a holonomy-dependent scalar, its electric derivative must also be retained; only a genuinely constant common subtraction commutes and drops out.

More explicitly, for $w(p)=1-\chi(p/Q)$, put $R_g(p)=(p-ig)^{-1}$, $u(p)=(p-ig)w(p)$ and $v(p)=(p-ig)^2w(p)$. The exact identity

$$
\frac{w(x)-w(y)}{x-y}
=R_g(x)R_g(y)\left[-u(x)-u(y)
+\frac{v(x)-v(y)}{x-y}\right]
$$

has a finite two-smoothed-leg integral representation, because $u$ is bounded and $v$ is smooth with compact support, so $\int|t\widehat v(t)|dt<\infty$. Multiplication by the fixed spin matrix does not alter the estimate. The finite normal-ordering scalar has the same shifted-grid derivative bounds: a holonomy derivative contributes a factor $L^{-1}$ to the sum of the derivative of a smooth band profile, giving a cutoff-uniform bound at fixed $g,Q$. Its electric connection contributes at most another extensive term. This gives the needed wall-uniform connection bound, including for the $\sigma_1$ orbit rather than only the $\sigma_2$ coordinate orbit.

For clarity, the free second orbit derivative has one-particle size bounded by $C|p|(1-\chi(p/Q))^2$, whose shifted-grid trace sum is $O_N(Q^2L)$. The electric derivatives are bilinears with two smoothed field legs, obtained by the same two-resolvent divided-difference identity as in density-stationarity.md. At fixed $Q/g$ their pointwise, Fourier and vacuum-contraction bounds are finite and uniform in $L$. The rotated reference has squared Hilbert–Schmidt distance $O_N(QL)$ from the original one. The retained positive electric form and the hard-current bound consequently give, for a fixed orbit interval,

$$
|q_t''[\psi]|
\leq C_{N,g,Q}\bigl(\mathcal R_g[\psi]+L\|\psi\|^2\bigr).
\tag{14}
$$

The notation allows dimensionful fixed constants. Stability bounds $\rho_L(\mathcal R_g)$ by $C_N[\rho_L(h_L)+g^2L]$. The positivity-discriminant proof of density-stationarity.md now gives

$$
\frac{|\rho_L(i[H_0,V_{Q,L}^{\mathrm{phys}}])|}{L}
\leq C_{N,g,Q}\bigl(\sqrt{\delta_L}+\delta_L\bigr),
\qquad \delta_L=\rho_L(h_L)/L.
\tag{15}
$$

This estimate also holds for the time-evolved density matrix, since $h_L$ is conserved. Integrating the form derivative in time yields

$$
\frac{|\rho_L(\alpha_t(V_{Q,L}^{\mathrm{phys}})
-V_{Q,L}^{\mathrm{phys}})|}{L}
\leq C_{N,g,Q}|t|\bigl(\sqrt{\delta_L}+\delta_L\bigr).
\tag{16}
$$

No norm-continuity assumption on the unfiltered source enters (16).

Choose real compact smooth time and spatial filters $f,\eta$ of integral one, and let $B_Q\in\mathfrak A$ be the corresponding spacetime-filtered density at the origin. Translation invariance, (16), and (2) imply along every tangent weak-limit subsequence

$$
\boxed{\quad
\omega(B_Q)
=\lim_{L\to\infty}\frac{\rho_L(V_{Q,L}^{\mathrm{phys}})}{L}.
\quad}
\tag{17}
$$

The displayed limit is along that subsequence. Thus the local ground functional retains the physical mass response, even though the original sequence need not consist of stationary finite-circle states.

## Compact tangent ground class and mass minimum

Let $\mathcal T_k$ be the weak-* closure of all translation- and parity-invariant local limits of tangent sequences in sector $k$, in the common test algebra. Diagonal choices of volume and excess density realize this closure. Convex mixtures are realized by convex mixtures of the finite-circle density matrices, so $\mathcal T_k$ is compact and convex. It is nonempty, consists of ground states by (11), and obeys

$$
\omega(Z)=\zeta^k,\qquad \omega\in\mathcal T_k.
\tag{18}
$$

The central observable keeps the revised flux label; it is not inferred from fermion correlation functions.

The uniform physical-source theorem gives, on every such sequence,

$$
\limsup_{L\to\infty}
\left|\frac{\rho_L(v_{g,L})}{L}-b(g)
-\frac{\rho_L(V_{Q,L}^{\mathrm{phys}})}{L}\right|
\leq\epsilon_Q,
\qquad
\epsilon_Q=C_Ng\left(\frac gQ+\sqrt{\frac gQ}\right)\longrightarrow0.
\tag{19}
$$

Combining (17) and (19) shows that $\omega(B_Q)$ is uniformly Cauchy on $\mathcal T_k$. Therefore

$$
\mathfrak m(\omega)=\lim_{Q\to\infty}\omega(B_Q)
\tag{20}
$$

is a continuous affine functional on $\mathcal T_k$. The convergence is uniform only after passage to the tangent class; $Q$ was held fixed in the stationarity argument.

Every realizing tangent sequence has response lower limit at least $s_k^{\mathrm{tan}}$. Conversely, a diagonal sequence of the finite-volume constrained minimizers in mass-tangent.md has a tangent local limit, and (19) carries its response into (20). Hence

$$
\boxed{\quad
s_k^{\mathrm{tan}}=b(g)+\min_{\omega\in\mathcal T_k}\mathfrak m(\omega),
\qquad
\alpha_{N,k}
=\frac{\min_{\mathcal T_k}\mathfrak m
-\min_{\mathcal T_0}\mathfrak m}{g}.
\quad}
\tag{21}
$$

The minimum is attained by compactness. A common scalar derivative cancels in the second equation. Equation (21) reduces the response to actual ground functionals on a physical local test algebra, while retaining every branch that can arise from states of vanishing excess energy density.

## A global selector preserves the tangent class

There is a useful closure operation inside $\mathcal T_k$. Let $C=C^\dagger$ be an even local core test and, at circumference $L$, define

$$
C_L^{\mathrm{av}}=\frac1L\int_0^L\sigma_x(C_L)\,dx.
\tag{22}
$$

Its norm and the norm of its energy derivative are bounded uniformly. Locality of both $C_L$ and $\delta(C_L)$ gives

$$
\|[C_L^{\mathrm{av}},\delta(C_L^{\mathrm{av}})]\|
\leq C_C/L.
\tag{23}
$$

Indeed, the double spatial integral has a nonzero commutator only when the two fixed physical supports overlap. The allowed pairs have area $O(L)$, while the normalization is $L^{-2}$.

Choose finitely many real smooth functions $f_j$ with $\sum_jf_j^2=1$ on the spectrum of $C_L^{\mathrm{av}}$, and put $F_j=f_j(C_L^{\mathrm{av}})$. The functions can have compact smooth extensions, with finite Fourier moments $M_1(f_j)=\int|t\widehat f_j(t)|\,dt$ in a fixed Fourier convention. Functional calculus and two Duhamel expansions give

$$
\begin{aligned}
B_L&=\sum_jF_jH_0F_j-H_0
=\frac12\sum_j[F_j,[H_0,F_j]],\\
\|B_L\|&\leq\frac12\sum_j M_1(f_j)^2
\|[C_L^{\mathrm{av}},[H_0,C_L^{\mathrm{av}}]]\|
\leq C_{C,f}/L.
\end{aligned}
\tag{24}
$$

The identity and bound concern a bounded defect of the unbounded Hamiltonian. The first commutators are bounded because the core has bounded energy derivative. No second derivative $[H_0,[H_0,C]]$ is required.

If $p_{j,L}=\rho_L(F_j^2)$ stays bounded away from zero, the selected branch

$$
\rho_{j,L}(A)=\rho_L(F_jAF_j)/p_{j,L}
\tag{25}
$$

is exactly translation invariant, has the same sector, and satisfies

$$
\rho_{j,L}(h_L)
\leq\frac{\rho_L(h_L)+C_{C,f}/L}{p_{j,L}}=o(L).
\tag{26}
$$

Here positivity of $h_L$ bounds each branch by the sum of all branch energies. Thus every branch limit with positive weight belongs to $\mathcal T_k$.

For a fixed local $A$, asymptotic centrality gives $\|[C_L^{\mathrm{av}},A]\|=O_A(L^{-1})$. Consequently

$$
\sum_jF_jAF_j-A\longrightarrow0
\tag{27}
$$

in norm. Along a common subsequence, (25) therefore supplies a genuine decomposition $\omega=\sum_jp_j\omega_j$ of the local limiting state. If $\omega$ minimizes the continuous affine mass functional (20), every positive-weight branch also minimizes it. An extreme point of that minimizing face can be chosen by compactness. Its global empirical averages (22) concentrate at its one-point expectation: otherwise a smooth selector separating two empirical values would give a nontrivial decomposition whose branches have different expectations of $C$.

This selector argument by itself concerns full-circle averages. The physical reblocking below supplies the additional step needed for spatial ergodic realization.

## Ground ergodic component

The ground property itself passes to spatial ergodic components. Here is an explicit argument on the separable local test algebra. In the GNS representation of a translation-invariant state, the spatial Cesàro means of a bounded even local $C$ converge strongly to a central operator $\overline C$. The mean-ergodic theorem gives convergence on the cyclic vector; $\|[C_R,A]\|=O_A(R^{-1})$ for local $A$ then extends it to the dense set $\pi(A)\Omega$. Such central means generate the spatial invariant decomposition of the asymptotically abelian local algebra.

For a ground state, the whole center is fixed by time evolution. To see this, let $z=z^\dagger$ be central and let $K\geq0$ implement time translation with $K\Omega=0$. The function

$$
F_z(t)=\langle z\Omega,e^{itK}z\Omega\rangle
=\omega(z\alpha_t(z))
\tag{28}
$$

is even, by stationarity and central commutativity. Its spectral measure is supported on $[0,\infty)$ and is symmetric, so it is concentrated at zero. Thus $z\Omega\in\ker K$. The cyclic vector is separating for the center, and hence $\alpha_t(z)=z$. Every positive central conditioning is represented by $z^{1/2}\Omega\in\ker K$ and is again a ground state. Central disintegration gives the same conclusion for almost every spatial ergodic component. The flux relation (18) is retained. Spatial ergodicity here is the weak spatial-clustering property of this test algebra, not an asserted pointwise massive clustering estimate.

The GNS argument alone does not place these components in $\mathcal T_k$. A naive whole-circle selector can miss macroscopic phase separation. For example, translation-average a circle with phase A on half of it and phase B on the other half, with subextensive interface energy. Its local limit is a mixture of A and B, while every full-circle mean can already have a sharp value. A selector on a mesoscopic interval can resolve A locally, but subsequently averaging that finite-circle branch over all translations restores the macroscopic mixture. Its local mass expectation need not equal the original global mass density.

Accordingly, mesoscopic conditioning followed immediately by a whole-circle translation average does not establish tangent realizability or preservation of the minimum in (21). This is a limitation of that naive procedure. The physical reblocking construction below first replaces the large circle by finite physical block circles with controlled average energy. Their empirical averages then recover the central spatial law, which resolves the realization issue.

## Physical reblocking and ergodic realization

Equation (15) of [two-output-sewing.md](two-output-sewing.md) supplies the required physical many-output theorem at zero mass. Its local insertion and moment estimates are established in [soft-reference-occupied.md](soft-reference-occupied.md), using the fixed smooth reference at scale $g$ while keeping the physical Hamiltonian massless. Start with a long sector-$k$ circle of length $L$, together with $n-1$ independent auxiliary sector-$k$ circles of a fixed length $b$ in fixed massless ground densities. Disjoint collars map them to $n$ physical sector-$k$ circles, with total output length $L+(n-1)b$. The imported bound is

$$
\sum_{a=1}^n\langle H_{0,R_a}^{\mathrm{loc}}\rangle_{\mathrm{out}}
\leq\langle H_{0,L}^{\mathrm{loc}}\rangle_{\mathrm{in}}
+(n-1)E_{\mathrm{aux}}+C(n-1),
\qquad E_{\mathrm{aux}}=E_*(b),
\tag{29}
$$

with constants uniform in the long lengths. The same theorem proves that the output channel preserves the entire observable algebra on every unchanged long interior, including products and correlations. Its hypothesis of bounded reference-energy density follows from stability and (2). The collar cost is estimated on this unconditioned translation-invariant input; conditioning is performed only after the operation.

Disjoint physical collar defects add on arbitrary correlated inputs: each collar channel fixes the even energy defect supported in another collar. The inverse-chain arrangement in two-output-sewing.md uses every collar once and retains all physical outputs, so its actual defects telescope before their unconditional moment bounds are applied. The source geometry, center-neutral bridge absorption, and preservation of the joint core algebra are part of that theorem. Thus (29) does not rely on conditional translation invariance or on specializing positive-mass constants to zero mass.

Choose a fixed $R$ above the imported minimum length plus $b$, and set $n=\lfloor L/(R-b)\rfloor$. Take $n-1$ output lengths equal to $R$ and one remainder $R_n=L-(n-1)(R-b)\in[R-b,2(R-b))$. Their total length is exactly $L+(n-1)b$. Average the first $n-1$ output density matrices, and then average their translations and parity. The remaining output has a lower energy bound $-C_R$, harmless when divided by $n$. Since the input satisfies (2) and $E_*(L)/L\to e_*$, taking $L\to\infty$ at fixed $R$ in (29) gives

$$
\limsup\langle H_{0,R}^{\mathrm{loc}}\rangle_{\mathrm{block}}
\leq e_*R+C_0,
\qquad C_0=E_{\mathrm{aux}}-e_*b+C',
\tag{30}
$$

with a fixed enlarged constant. Thus its excess-energy density is bounded by

$$
\frac{\langle h_R\rangle_{\mathrm{block}}}{R}
\leq\frac{e_*R-E_*(R)}R+\frac{C_0}R+o_L(1)
\longrightarrow0
\tag{31}
$$

when $R\to\infty$ afterward. Crucially, the input's *density* error enters (31), rather than its total excess energy. There is no requirement $R\gg\rho_L(h_L)$.

Each output contains an unchanged input interval of length $R-O(1)$. A bounded test of fixed support fails to lie entirely inside that interval only for an $O(R^{-1})$ fraction of its translations. Preservation of the full interior algebra therefore compares any fixed polynomial in output spatial averages with the corresponding polynomial in averages over the original input interval, with norm error $O(R^{-1})$. For a fixed $R$, choose $L$ sufficiently large that the original state matches its local limit $\omega$ on this finite family of interval observables. Then let $R\to\infty$. The empirical operator law of the reblocked circles converges to the joint law of the central means $\overline C$ in the GNS representation of $\omega$.

One may now apply the **global** selectors (24) to these reblocked $R$ circles. For a fixed smooth selector $f$ with $p=\omega(f(\overline C)^2)>0$, their branch states converge on local tests to

$$
\omega_f(A)
=\frac{\omega(f(\overline C)^2A)}p.
\tag{32}
$$

Their exact translation invariance and tangent energy follow from (26), with $L$ there replaced by $R$. The comparison of local expectations uses the output translation average of $A$; its central limit is $\overline A$, and translation invariance gives $\omega(f(\overline C)^2\overline A)=\omega(f(\overline C)^2A)$.

Finite sequences of smooth selectors treat a finite family of central means. Their finite-circle commutators are $O(R^{-1})$, and their limits commute. Refining a countable family of such central partitions gives the spatial ergodic decomposition. For almost every component, each finite cell containing it has positive probability. Choose $R$ at each refinement so that its tangent-density error divided by that cell probability tends to zero, and choose the original $L$ afterward to achieve all required finite-interval moment approximations. This diagonal order realizes almost every spatial ergodic component by exactly translation-averaged finite-circle tangent states.

Thus $\mathcal T_k$ is closed under spatial ergodic disintegration. Uniform convergence in (20) permits integration of $\mathfrak m$ over that decomposition. Every component belongs to $\mathcal T_k$ almost everywhere, so its mass functional is at least the minimum in (21); if the original state minimizes, equality holds for almost every component. Writing $\mathcal T_k^{\mathrm{erg}}$ for the spatial ergodic members, one obtains

$$
\boxed{\quad
s_k^{\mathrm{tan}}
=b(g)+\min_{\omega\in\mathcal T_k^{\mathrm{erg}}}\mathfrak m(\omega).
\quad}
\tag{33}
$$

The minimum is attained. Together with (21), this identifies every bulk sector slope through spatial ergodic physical ground functionals on the explicit test algebra. It is an exhaustion statement for the tangent minimum, not a classification or a count of the resulting representations.

## Scope

The conclusion does not identify $\mathcal T_k$ with all algebraic ground states of a separately specified full observable net, prove that it has finitely many extremal states, or establish a nonzero mass expectation. The local core contains the filtered physical mass probes and the central sector observable, so those missing classifications cannot be bypassed by replacing $\mathcal T_k$ with the exact finite-circle ground space.

For an infrared matching argument, the remaining requirement is now confined to genuine spatial ergodic ground representations: determine their relevant boundary representation and the mass-source Ward eigenline, and establish that the predicted vacuum algebra exhausts the minimizing branches. The reduction does not prove a nonzero overlap $\kappa_N$, a positive bulk coefficient, or the proposed sine profile.
