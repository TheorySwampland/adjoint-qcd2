# Physical energy of a local current-loop refresh

Status: a full smooth affine-current loop gives a physical, gauge-averaged density refresh with an energy cost linear in its mixing probability, uniformly in circumference. Disjoint individually averaged packets have additive cost. The proof retains the Wilson derivative, the actual interval electric mean, the centered vector-current form and the common scalar subtraction. An individual anchored color rotation is a covariant auxiliary branch, not by itself a Gauss-invariant physical unitary. No affinity gain, support reduction or positive mass coefficient is asserted here. The derivation uses the inherited continuum form framework and awaits independent review.

This supplies the variational energy estimate for the genuine current packets extracted in [current-support-branch.md](current-support-branch.md). Its local electric decomposition is the one already used for [primary refresh energy](primary-refresh-energy.md). The difference is that the current-loop derivative is an unbounded smooth current, so its full second moment must be retained.

## The physical density operation

Let $X(A)\geq0$ be a normalized even neutral amplitude in the physical current form domain, with $\rho(A)=X(A)^2$. Choose a proper interval $I$ of width $\ell$, an anchor $r\in I$, and a dimensionless real $f\in C_c^\infty(I)$. A zero integral may be imposed when the packet is also to be extracted from the Coulomb covariance; it is not needed for the energy estimate below. Fix a unit color vector $n\in\mathfrak{su}(N)$ and put

$$
v_{n,A}(x)=f(x)\operatorname{Ad}W_A(x,r)n,
\qquad S_{f,n}(A)=J_A(v_{n,A}),
\qquad U_{s,n}(A)=e^{isS_{f,n}(A)}.
\tag{1}
$$

The current in (1) is the complete smooth affine current. It is not a finite-CAR compression or a spectral cutoff declared to be a local current. Smooth loop implementers are bounded unitaries in the local even current algebra. The current energy bounds and the Ward identity below establish their action on the required free form domain; the electric domain is addressed separately below.

With normalized Haar measure define

$$
\mathcal C_{I,s}(\rho)
=\int_{SU(N)}U_{s,\operatorname{Ad}h n}\rho
U_{s,\operatorname{Ad}h n}^{\dagger}\,dh,
\qquad
\rho_t=(1-t)\rho+t\mathcal C_{I,s}(\rho),
\qquad X_t=\sqrt{\rho_t}.
\tag{2}
$$

Under a gauge transformation, the family in (1) rotates its color label by the anchor transformation and otherwise transforms by the common coefficient-frame conjugation. Haar invariance makes (2) equivariant. Its positive square root therefore satisfies the original Gauss law, including the enhanced-stabilizer conditions in a radial chart. Adjoint Wilson transport and even current implementers preserve the calibrated neutral center transition, parity and the original Clifford spectator constraint. Pointwise trace is exactly preserved:

$$
\operatorname{Tr}_{\tau}\rho_t(A)
=\operatorname{Tr}_{\tau}\rho(A).
\tag{3}
$$

Thus every common gauge-dependent scalar in the form has the same expectation before and after the operation.

The current calibration in (1) can be fixed without a chart-dependent scalar ambiguity. The free-normal-ordered chiral current transforms affinely; adding its local connection counterterm gives

$$
J_{\mathrm{cov}}=J_{\mathrm{cons}}\pm\kappa A,
\tag{3a}
$$

with the sign fixed by chirality and the actual gauge convention. This cancels the gauge Schwinger term, so the anchored covariant current transforms by coefficient-frame conjugation and anchor color rotation exactly. The cancellation is explicit in [Langmann–Semenoff, equations (15)–(16)](https://arxiv.org/html/hep-th/9404159); the coefficient here is the actual affine central coefficient. Equivalently, define the current by normal ordering the anchored CAR fields in their local axial frame and transport that operator. In constant Cartan gauge \(A=h/L\), the counterterm in the packet is

$$
\pm\kappa\int f(x)
\langle\operatorname{Ad}W_A(x,r)n,h/L\rangle\,dx
=\pm\kappa\langle n,h/L\rangle\int f.
\tag{3b}
$$

It vanishes for the zero-mean packets used in the extracted-current arguments, so those packets already agree with this covariant calibration. The same local cancellation handles their spectral-flow transitions. A nonlinear function of a current must use this calibrated operator; scalar cancellation in a linear-loop congruence alone would not fix such a function. Under a smooth electric-mean variation the remaining connection scalar is local and bounded by the fixed profile and mean norms, and it is zero for an exterior variation. The proof below only uses its cancellation from (12), and requires no nonlinear functional-calculus inequality.

For a fixed orientation, $U_{s,n}XU_{s,n}^{\dagger}$ need not be a physical section: a residual gauge transformation rotates $n$. It can be used as a covariant branch in the estimates. The physical trial section is $X_t$ after (2). The construction is a nonlinear variational operation on positive amplitudes, not a claimed unitary or linear channel on the full physical density $|X\rangle\langle X|$.

## Anchor independence and exterior locality

Suppose the same packet is first written relative to another anchor. Reanchoring conjugates its color label by the Wilson matrix joining the two anchors. At each fixed gauge coordinate this is a change of Haar integration variable in (2). Consequently the averaged map is exactly independent of that choice, including when $\rho$ depends on the gauge coordinate. It can always be represented using the anchor and paths entirely inside $I$.

An electric variation supported outside $I$ then commutes with all its Kraus fields. For its actual covariant derivative $D_{\mathrm{ext}}$, square-root affinity contraction gives

$$
\|D_{\mathrm{ext}}X_1\|_2^2
\leq\|D_{\mathrm{ext}}X\|_2^2.
\tag{4}
$$

This is an identity of locality before the inverse-Gauss reduction, followed by a derivative contraction. After reduction it includes the cancellation between the radial and Gauss-prefix terms. The derivative is not estimated by separately multiplying a bare holonomy derivative by its large-circle rotor coefficient.

As in primary-refresh-energy.md, (4) is first applied to finitely many smooth electric tests with a common regulator. Their common scalar is unchanged by (3). The inherited local electric form limit then gives the exterior renormalized comparison. No raw continuum electric point square is used.

## Affine Ward identity and free energy

Here is an explicit normalization for the signs. In an interval axial frame use the real Lie bracket and the physical-line central coefficient $\kappa>0$ with

$$
[J(v),J(w)]
=iJ([v,w])-i\kappa\int\langle v,w'\rangle,
\qquad
[T(a),J(v)]=-iJ(av').
\tag{5}
$$

The second relation holds for the one-chiral stress smeared by a real $a$. Reversing the convention for spatial translations changes the corresponding linear signs, without changing any bound below. The numerical conversion between $\kappa$ and the affine mode level depends only on the fixed current convention; with $J(f)=\sum f_{-n}J_n$ and central mode term $k n\delta_{n,-m}$, $\kappa=k/(2\pi)$.

For $v=fn$, define $R_u(x)=e^{u\operatorname{ad}_{v(x)}}$. Since $v$ and $v'$ are parallel in color, the nested central commutators terminate. On the common current form core, and then on the closed forms,

$$
\boxed{\quad
U_{s,n}^{\dagger}J(w)U_{s,n}
=J(R_s w)-s\kappa\int\langle v,w'\rangle,
\quad}
\tag{6}
$$

$$
\boxed{\quad
U_{s,n}^{\dagger}T(a)U_{s,n}
=T(a)+sJ(av')
+\frac{\kappa s^2}{2}\int a|v'|^2\,I.
\quad}
\tag{7}
$$

Indeed, the first commutator of $S=J(v)$ with $T(a)$ is $iJ(av')$. Its second commutator is $-\kappa\int a|v'|^2$, because

$$
\int\langle v,(av')'\rangle
=-\int a|v'|^2.
$$

Every further commutator vanishes. Similarly, the derivative of $\int\langle v,(R_u w)'\rangle$ in $u$ vanishes because $[v,v']=0$, which gives (6). In a supplied gauge frame replace ordinary derivatives by the covariant derivative; $D_Av_{n,A}=f'\operatorname{Ad}W_A(x,r)n$, so the same scalar is obtained. This is the local smooth-loop specialization of the rigorous current and stress adjoint formulas in [Panebianco, *Loop Groups and QNEC*, Theorem 17 and Theorem 19](https://link.springer.com/article/10.1007/s00220-021-04170-3).

Haar averaging kills the linear current term, since $\int\operatorname{Ad}h n\,dh=0$. Thus the one-chiral density expectation obeys the exact identity

$$
\int dh\,\operatorname{Tr}_{\tau}
\bigl(U_{s,\operatorname{Ad}h n}\rho U_{s,\operatorname{Ad}h n}^{\dagger}T(a)\bigr)
=\operatorname{Tr}_{\tau}(\rho T(a))
+\frac{\kappa s^2}{2}\int a|f'|^2\,
\operatorname{Tr}_{\tau}\rho.
\tag{8}
$$

No color invariance of the input density is needed for this cancellation. The reflected physical free form contains the fixed sum of its two equal one-chiral expectations, so (8) gives its corresponding fixed multiple. In particular its total free-energy increase is $C_Ns^2\|f'\|_2^2=O_{N,f,s}(\ell^{-1})$. The same conclusion applies to the local stress with a cutoff equal to one on $\operatorname{supp}f$.

For an individual orientation, the linear term in (7) is controlled by the local current-variance form inequality. Hence every branch also has a finite local free form moment, even though its cost need not be a state-independent scalar.

## The averaged electric derivative

Enlarge $I$ to $I^+$ of width $b=O(\ell)$, retaining disjoint collars for the later multi-packet construction. In an interval axial frame let $D_{w,B}$ denote an electric variation with a smooth mean weight $w$ supported in $I^+$, normalized so that $\|w\|_1=O(1)$, and unit color $B$. Its Wilson variation has the primitive

$$
b_{w,B}(x)=B\int_r^x w(y)\,dy.
\tag{9}
$$

The invariant expression inserts the appropriate adjoint transports. For a fixed-shape mean, $b_{w,B}=O(1)$ and $b_{w,B}'=O(\ell^{-1})$. The actual covariant derivative of (1) is

$$
D_{w,B}S_{f,n}=J([b_{w,B},v])+c_{w,B}I.
\tag{10}
$$

The scalar $c_{w,B}$ allows for the current-bundle normal-ordering connection. It is irrelevant to the congruence, and must not be reinterpreted as an omitted electric scalar. The sign of $b_{w,B}$ is set by the Wilson derivative convention used in (10).

Define the Hermitian logarithmic derivative $K_{w,B}=-iU_{s,n}^{\dagger}D_{w,B}U_{s,n}$. Duhamel's formula and (6) give

$$
\begin{aligned}
K_{w,B}
&=\int_0^s U_{u,n}^{\dagger}
\bigl(D_{w,B}S_{f,n}\bigr)U_{u,n}\,du\\
&=J(k_{w,B})+\text{scalar},\\
k_{w,B}
&=\int_0^sR_u[b_{w,B},v]\,du
=b_{w,B}-R_sb_{w,B}.
\end{aligned}
\tag{11}
$$

The affine scalar in the conjugation of $J([b,v])$ vanishes: $\langle v,[b,v]'\rangle=0$ pointwise for $v=fn$. Any remaining scalar in (11) disappears from the commutator in

$$
\boxed{\quad
D_{w,B}(U_{s,n}XU_{s,n}^{\dagger})
=U_{s,n}\bigl(D_{w,B}X+i[K_{w,B},X]\bigr)U_{s,n}^{\dagger}.
\quad}
\tag{12}
$$

Crucially, $k_{w,B}$ is smooth and compactly supported in $I$, because $R_s=1$ wherever $f=0$. It has fixed-shape bounds

$$
\|k_{w,B}\|_2^2\leq C_{N,f,s}\ell,
\qquad
\|k_{w,B}'\|_2^2\leq C_{N,f,s}\ell^{-1}.
\tag{13}
$$

Choose a smooth stress weight $\chi^2$ equal to one near $\operatorname{supp}f$ and supported in $I^+$. The accepted [local current-variance inequality](https://github.com/TheorySwampland/research-atlas-cache/blob/8000a44a96607970f3a21ddc3136701bfc6eefdd/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/local-current-variance.md), equation (6), applied to (13), gives

$$
J(k_{w,B})^2
\leq C_{N,f,s}\bigl[\ell\mathcal P_{\chi^2}+1\bigr],
\tag{14}
$$

where $\mathcal P_{\chi^2}$ is the QEI-shifted nonnegative local stress form. The bound retains the complete current second moment and arbitrary exterior correlations. It transfers to the physical coefficient realization by the inherited local normality statement.

For positive $X$ and Hermitian $K$, one has $\|[K,X]\|_2^2\leq2\operatorname{Tr}_{\tau}(X^2K^2)$; a harmless factor $4$ also suffices. Apply (12) with the scalar removed, then average the branches and use square-root derivative convexity. For the actual covariant interval mean $\overline E_{I^+}$ this proves

$$
\boxed{\quad
\langle\overline E_{I^+}^{\,2}\rangle_{X_1}
\leq2\langle\overline E_{I^+}^{\,2}\rangle_X
+C_{N,f,s}\bigl[1+\ell\langle\mathcal P_{\chi^2}\rangle_X\bigr].
\quad}
\tag{15}
$$

The flat interval mean is allowed by smooth approximation in the inherited averaged-electric form domain. Its primitive is linear on the support of $f$, so (13) remains uniform during that passage.

There is a specific invalid alternative which (9) avoids. A derivative with respect to an unsmeared electric field at $y$ produces $J(1_{x>y}f(x)[B,n])$. Its profile has a jump at $y$, and its vacuum second moment generally has a logarithmic ultraviolet divergence. Integrating a positive bound for these raw prefix squares does not prove (15) or the complete electric estimate. Only the smooth mean is estimated by (11)–(15); the centered electric form is treated next with its full physical scalar.

## Complete local electric cost

The output of (2) is physical, so its exact interval Gauss decomposition has the actual mean square and the centered physical vector-current term with Dirichlet kernel

$$
G_D(x,y)=\min(x,y)-xy/b,
\qquad x,y\in(0,b).
\tag{16}
$$

There is no unretained anchor source in this decomposition: it is applied to $X_1$, after the color average and square root, not to the individual colored branches. An interior anchor in an individual branch would supply an anchor charge and require its explicit source term; placing that branch's anchor at an interval endpoint moves it to the boundary variable but does not make the branch globally physical. Also, the affine scalar in (6) cancels identically from the physical vector charge, represented by the left-right commutator $\operatorname{ad}_{J(x)}$. This is distinct from retaining the common electric vacuum subtraction.

Apply the ordinary fixed-workspace extraction used in primary-refresh-energy.md to a neighborhood of $I$. Equation (8) bounds the output local stress by the input local stress plus $C_{N,f,s}/\ell$. The same workspace Pauli estimate therefore controls its local quasiparticle number square and the full centered vector-current form. In particular the [local-current-form theorem](../../adjoint-qcd2-sine-law-2/work/local-current-form.md) applies to both input and output, including the quartic term, pair creation and annihilation, and the quadratic Wick contraction.

The workspace reference scalar is converted to the same physical local scalar for both states before taking their difference. Their pointwise norms are equal by (3), so the common divergent scalar cancels. Combining the two-sided centered-current bound with (15) yields

$$
q_{E,I^+}^{\mathrm{loc}}[X_1]
-q_{E,I^+}^{\mathrm{loc}}[X]
\leq C_{N,f,s}g^2\ell
\left[
1+\ell\langle\mathcal P_{\chi^2}\rangle_X
+\langle\overline E_{I^+}^{\,2}\rangle_X
+g\ell+(g\ell)^2
\right].
\tag{17}
$$

All terms on the right are unconditional moments of the actual input. There is no fourth-current moment, inverse-density bound, or factor proportional to the full circumference. Exterior electric energy is covered by (4).

The covariance of (2), the free form bounds (7)–(8), the averaged derivative bound (15) and the complete local estimate (17) give a uniform shifted form bound on smooth gauge/current core approximants. Current spectral regularization can be used to justify the affiliated-operator calculations, with the full smooth loop recovered before declaring the local channel. The inherited closed-form and wall-core passage then places $X_1$ and $X_t$ in the original physical domain. This uses the same local electric closure and scalar convention as primary-refresh-energy.md; an independent ultraviolet construction is not being asserted here.

## Linear mixing cost and disjoint additivity

On positive amplitudes the actual massless form is convex as a function of $\rho=X^2$: its one-chiral and scalar parts are linear, and its current and electric derivative parts have the square-root affinity contraction. Thus

$$
q_0[X_t]\leq(1-t)q_0[X]+tq_0[X_1].
\tag{18}
$$

Equations (4), (8), and (17) prove the single-packet estimate

$$
\boxed{\quad
q_0[X_t]-q_0[X]
\leq C_{N,f,s}t
\left\{
\ell^{-1}+g^2\ell
\left[
1+\ell\langle\mathcal P_{\chi^2}\rangle_X
+\langle\overline E_{I^+}^{\,2}\rangle_X
+g\ell+(g\ell)^2
\right]\right\}.
\quad}
\tag{19}
$$

At fixed $g\ell$, the accepted translation-averaged tangent free-density and averaged-electric bounds make the braces $O_N(g)$, uniformly in circumference. The constant may depend on the fixed loop angle $s$ and packet shape; no small-angle estimate is needed to obtain linearity in $t$.

Now choose disjoint enlarged intervals $I_j^+$ and independently Haar-average each packet map. Local even loop unitaries with disjoint supports commute, so the density maps commute. A map on $I_j$ fixes every one-chiral stress or current observable on $I_i^+$, $i\ne j$. It also intertwines electric transport there; after taking the positive square root the corresponding electric mean moment is nonincreasing by (4). Consequently the local inputs in (19) do not grow during a succession of other packet refreshes. For the resulting positive amplitude $X_{\boldsymbol t}$,

$$
\boxed{\qquad
q_0[X_{\boldsymbol t}]-q_0[X]
\leq C_{N,f,s}g\sum_jt_j
\qquad(g\ell\text{ fixed}).
\qquad}
\tag{20}
$$

More generally the right side is the sum of the actual initial local brackets in (19); translation invariance is only one way of uniformly controlling them. Independent packet Haar averages are important in the locality statement. A single shared Haar variable across distant packets retains their relative Wilson-frame information and is not the factorized channel proved here.

For each chosen orientation, $U_{s,n}$ commutes with its own generator $S_{f,n}$. After Haar averaging, however, the packet map need not fix a particular color component $S_{f,n}$, because rotations in different color directions do not commute. A proof of an affinity gain must therefore retain its directional defect before averaging or use the appropriate color-summed comparison. Equations (19)–(20) establish the complete physical cost only.
