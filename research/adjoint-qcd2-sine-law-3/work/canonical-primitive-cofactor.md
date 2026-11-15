# Canonical primitive-flux mass cofactor

Date: 2026-11-15.

Status: an actual closed-torus cofactor identity for the stipulated periodic-spatial Hamiltonian at every fixed \(N,L,T,g\), with \(N\) even and primitive center flux. The actual twisted gauge history, Ramond/NS Clifford sewing, and rough inserted amplitude are matched. A two-replica heat bound supplies uniform integrability at arbitrary fixed area. The positive physical mass band is then removed by monotone convergence and the inherited thermal derivative-form estimate. The revised center selects the positive cofactor; the bare center requires the fixed sign \(-1\). A uniform bulk lower bound remains open. The derivation awaits independent review.

## Statement and normalization

Let \(H_L(m)\) be the inherited continuum Hamiltonian in the specified periodic spatial spin convention, with both physical parities retained. Let

$$
Z_{\rm u}(T,L;0)=\operatorname{Tr}e^{-T H_L(0)},
\qquad
\mathcal C_b^{\rm can}(T,L)
=\left.\partial_m
\operatorname{Tr}\!\left(\mathsf C^b e^{-T H_L(m)}\right)\right|_{m=0},
\tag{1}
$$

where \(N\) is even and \(\gcd(N,b)=1\). Thus \(b\) is odd, and the calibrated bare/revised relation is

$$
U_b=-\mathsf C^b,\qquad \epsilon_b=-1.
\tag{2}
$$

The scalar mass convention in (1) is fixed by the original staggered derivative. No new mass normalization is selected.

Use the positive twisted gauge reference \(\mu_b\) and its normalization \(Z_{b,T}^{\rm rad}\) from [center-twisted-history.md](center-twisted-history.md). Let \(C_{A,b}(W)\) be the positive rough Pfaffian cofactor with the CAR-sewn normalization of [primitive-mass-pfaffian-sewing.md](primitive-mass-pfaffian-sewing.md), and let \(F_{A,0}\) be the ordinary positive Ramond/NS Majorana amplitude. Both use one common local ultraviolet subtraction. All finite spin, bundle, and complementary-spectrum factors remain in these amplitudes.

There is one finite positive deterministic conversion \(\lambda_{N,L,T,g}\), common to these components, such that

$$
\boxed{\qquad
\mathcal C_b^{\rm can}
=\lambda_{N,L,T,g}\,Z_{b,T}^{\rm rad}
\int C_{A,b}(1)\,d\mu_b(A),
\qquad
Z_{\rm u}
=\lambda_{N,L,T,g}\,Z_{0,T}^{\rm rad}
\int F_{A,0}\,d\mu_0(A).
\qquad}
\tag{3}
$$

The conversion is the limit of the prescribed canonical/reference scalar ratio, not an adjustable factor for a flux component. In particular the normalization-free identity is

$$
\boxed{\qquad
\frac{\mathcal C_b^{\rm can}}{Z_{\rm u}}
=
\frac{Z_{b,T}^{\rm rad}\int C_{A,b}(1)d\mu_b}
{Z_{0,T}^{\rm rad}\int F_{A,0}d\mu_0}.
\qquad}
\tag{4}
$$

Every integral in (3) is finite at arbitrary fixed positive \(L,T,g\). The ordinary denominator is positive. The primitive cofactor is strictly positive, as explained below. These are finite-volume statements; they do not imply a lower bound after dividing by \(gTL\).

## Exact history and chiral parity

The actual bare-center history has radial endpoint

$$
h_T=\sigma_bh_0
\tag{5}
$$

and retained seam

$$
w_{b,R}(x)
=q_R(T,x)\,r_b(x;h_0)\,t\,q_R(0,x)^{-1},
\qquad
r_b(x+L;h_0)=z^b r_b(x;h_0),
\qquad t\in T.
\tag{6}
$$

The scalar twisted bridge has the exact bounded proper-prefix density from center-twisted-history.md. Its current white noise is unconditioned. The actual coweight implementer, its spectral-flow range, and residual Haar projection are retained. A finite current cutoff is treated as a bounded center insertion, even when it is not center invariant.

The finite Clifford sewing identity includes its exact coherent-state vacuum factors and ordinary temporal minus sign. It identifies the physical mass bilinear with the pencil

$$
D_A-mJW.
\tag{7}
$$

One mass insertion is odd in each chiral Pfaffian line and even in total physical parity. The protected-pair trace \(2\sinh(Tm/2)\), with both states retained, fixes the mass gap to \(m\) and the derivative normalization. The center-fixed free holonomy and inherited revised-center calibration fix the positive orientation to \(\mathsf C^b\), as in (2). No sign or positive constant is chosen separately for the twisted bundle.

For a compatible odd \(J\)-complex spectral window, the first mass coefficient is

$$
C_{A,b}(W)=h_A^\dagger W h_A\geq0,
\tag{8}
$$

including its retained positive complementary factor. The finite-dimensional minor vector \(h_A\) carries the odd chiral line. This construction does not force the same even-dimensional chiral cutoff onto ordinary and odd-index components.

## Positive physical band

Choose the inherited smooth mass-band weights monotonically, and let \(V_Q\) denote their bounded physical CAR mass insertion. Its one-particle Euclidean kernel \(W_Q\), transported by the same actual gauge history, satisfies

$$
0\leq W_Q\leq W_{Q'}\leq I\quad(Q\leq Q'),
\qquad
W_Q\longrightarrow I\quad\text{strongly}.
\tag{9}
$$

Every instantaneous covariant zero mode is retained. The operator is spin-complex linear and gauge covariant. At fixed \(Q\), it is a bounded Hamiltonian insertion with a norm bound depending only on \(N,L,Q\). Its possible normal-ordering identity term multiplies the identically zero odd-flux uninserted amplitude.

Write \(H_R\) for the renormalized canonical current cutoff, and \(C_R\) for its prescribed common hard subtraction. The exact fixed-\(R\) temporal history theorem and the smooth Clifford insertion identity give

$$
\mathcal C_{b,R,Q}^{\rm can}
=
Z_{b,T}^{\rm rad}\,
\mathbb E_{\mu_{b,R}}
\left[e^{TC_R}C_{A_R,b}(W_{Q,R})\right].
\tag{10}
$$

The notation \(\mu_{b,R}\) means the actual coupled current-cutoff history with bridge (5), not an independently chosen geometric regulator. Its scalar rotor/current probability space can be kept fixed as \(R\) varies. At finite \(R\), the left side is the full time-ordered bounded-source derivative

$$
-\int_0^T
\operatorname{Tr}\!\left(
\mathsf C^b e^{-(T-s)H_R}V_Qe^{-sH_R}
\right)ds.
\tag{11}
$$

No commutation of \(\mathsf C^b\) with a finite cutoff is used to replace (11) by a single-time expression. After removing \(R\), the exact center symmetry does permit the usual cyclic formula.

## Probability limit without a weak-area restriction

The twisted current history has the same local enhanced convergence as the ordinary history, now on the actual spin and flux bundle. Proper-prefix bounds, the transported smooth seam, and the polynomial wall exhaustion give convergence in probability of its regular local representatives and their quadratic enhancement at any fixed coupling and area.

For the inserted amplitude, the finite-window cofactor and its complementary regularized determinant give a probability limit through all kernel jumps. An equivalent inverse-free description is useful. The squared Majorana amplitude is a Dirac determinant. In the odd component,

$$
F_A(mW)=m\,C_A(W)+O(m^2),
\qquad
C_A(W)^2
=\frac12\left.\partial_m^2 F_A(mW)^2\right|_{m=0}.
\tag{12}
$$

Using a fixed invertible smooth reference on this same bundle, the regularized Fredholm factor is entire and continuous in its Schatten-three perturbation, including in the bounded mass direction. At zero mass its determinant and first mass derivative vanish because the complexified real kernel has dimension at least two. Therefore derivatives of mass-dependent linear or quadratic counterterms multiply zero in (12). Only the existing gauge quadratic factor at \(m=0\) remains. Its phase and finite reference factor are the CAR-sewn ones.

This gives probability convergence of the positive cofactor by taking the nonnegative square root of the limiting coefficient in (12). The same conclusion follows from the local odd spectral window and its invertible complementary factor. Neither argument uses an inverse of the massless Dirac operator.

For one common deterministic geometric subtraction \(c_R\), define

$$
G_{0,R}=e^{c_R}F_{A_R,0},
\qquad
G_{b,R,Q}=e^{c_R}C_{A_R,b}(W_{Q,R}).
\tag{13}
$$

Then \(G_{0,R}\to G_0\geq0\) and \(G_{b,R,Q}\to G_{b,Q}\geq0\) in probability. The limits are the ordinary and inserted geometric amplitudes in (3), with their fixed relative normalization. At fixed \(Q\), the transported band kernels converge in norm; strong convergence against the limiting trace-class cofactor also suffices.

This probability statement uses the Fredholm/minor construction. It is not an extrapolation of a weak-area \(L^p\) estimate to large area.

## Actual replica bound

The canonical replica heat bound in [massless-determinant-amplitude.md](massless-determinant-amplitude.md#canonical-replica-heat-bound) is now applied to its actual history, rather than to an unmatched elliptic integral. Take \(r\) Ramond adjoint Majorana copies with one shared rotor and diagonal Gauss constraint. Their total currents have level \(rN\), and their free comparison energy is the sum of the \(r\) free grades.

The representation-independent current-tail estimate gives

$$
H_{r,R}+C_r\geq c_r(K_{\rm free}+\Delta_{\rm rad}+1),
\qquad
\sup_R\operatorname{Tr}e^{-tH_{r,R}}<\infty
\quad(t>0).
\tag{14}
$$

The original replica proof uses NS modes only in its final elementary free heat product. For Ramond modes that product has integer frequencies and a finite extra zero-mode Clifford factor; it is still finite for every positive time. The same positive soft terms, total-current estimate, and wall closure therefore prove (14) without another dynamical assumption.

The subtraction of the replicated form is exactly \(rC_R\). At fixed smooth history, the \(r\) fermionic factors multiply, including the same residual Haar seam. The base gauge coordinate is shared only once. The tensor-product seam is an actual unitary of norm one; no claim about a new replica reference sector is needed.

For \(r=2\), inserting one bounded \(V_Q\) in each flavor gives

$$
\begin{aligned}
&Z_{b,T}^{\rm rad}\,
\mathbb E\left[
\left(e^{TC_R}C_{A_R,b}(W_{Q,R})\right)^2
\right]\\
&\qquad
=
\left.\partial_{m_1}\partial_{m_2}
\operatorname{Tr}\!\left(
B_{b,2}\,
e^{-T(H_{2,R}+m_1V_{Q,1}+m_2V_{Q,2})}
\right)\right|_{m_1=m_2=0}.
\end{aligned}
\tag{15}
$$

Here \(B_{b,2}\) is the retained diagonal seam, including the square of the prescribed one-copy phase. The right side is real and nonnegative because the left side is the square of the positively oriented cofactor. Time-ordered Duhamel differentiation and Schatten Hölder bound its absolute value by

$$
T^2\|V_{Q,1}\|\,\|V_{Q,2}\|
\operatorname{Tr}e^{-TH_{2,R}}.
\tag{16}
$$

This bound requires neither center invariance of the finite cutoff nor a massless propagator inverse. Equations (14)–(16) prove

$$
\boxed{\qquad
\sup_R
\mathbb E\left|
e^{TC_R}C_{A_R,b}(W_{Q,R})
\right|^2<\infty
\quad\text{for each fixed }Q,N,L,T,g.
\qquad}
\tag{17}
$$

The same two-copy argument without mass insertions gives a uniform \(L^2\) bound for \(e^{TC_R}F_{A_R,0}\). Its positivity is the ordinary Ramond/NS counterpart of the already established \(J\)-orientation: the temporal antiperiodicity keeps the free reference invertible and its momentum pairs have even \(J\)-complex dimension.

This is the missing identification needed to use the old replica bound. The moment identity is taken in the already proved canonical white-time history; its geometric probability limit was established independently above. It is not used circularly to identify an unknown colored generator.

## Common deterministic conversion

Set

$$
\lambda_R=e^{TC_R-c_R},
\qquad K_{0,R}=\lambda_R G_{0,R}.
\tag{18}
$$

The ordinary canonical trace gives

$$
\mathbb E K_{0,R}
=\frac{\operatorname{Tr}e^{-TH_R}}{Z_{0,T}^{\rm rad}}
\longrightarrow \mu_*>0,
\tag{19}
$$

and the replica argument bounds \(\sup_R\mathbb E K_{0,R}^2\). The geometric probability limit \(G_0\) is positive on a set of positive probability. This follows already from the ordinary smooth-support event; the stronger almost-sure invertibility result of [conditional-cap-positivity.md](conditional-cap-positivity.md) applies as well.

These facts force \(\lambda_R\) to converge to a finite positive number. To see this without calculating a new finite counterterm, choose an event on which \(G_0>\varepsilon\). Probability convergence and the \(L^2\) bound on \(K_{0,R}\) bound \(\lambda_R\) from above. If a subsequence had \(\lambda_R\to0\), tightness of \(G_{0,R}\) would give \(K_{0,R}\to0\) in probability; uniform integrability would contradict (19). Thus \(\lambda_R\) is also bounded away from zero.

Along any convergent subsequence \(\lambda_R\to\lambda>0\), the probability limit is \(K_{0,R}\to\lambda G_0\). Uniform integrability implies

$$
\lambda\,\mathbb E G_0=\mu_*.
\tag{20}
$$

The expectation is finite by the same \(L^2\) bound and positive. Equation (20) determines the subsequential limit uniquely, proving full convergence

$$
\lambda_R\longrightarrow\lambda_{N,L,T,g}\in(0,\infty).
\tag{21}
$$

All finite bundle-dependent factors are inside \(G_0,G_{b,Q}\). The number in (21) is a single deterministic change of the common local vacuum convention. It cannot be chosen independently in a twisted component.

Now (13), (17), and (21) give probability convergence and uniform integrability of the canonically normalized fixed-band cofactor. Passing the expectation in (10) yields

$$
\mathcal C_{b,Q}^{\rm can}
=\lambda_{N,L,T,g}\,
Z_{b,T}^{\rm rad}
\int C_{A,b}(W_Q)\,d\mu_b(A)
\tag{22}
$$

for arbitrary fixed positive \(L,T,g\). Thus the weak-area restriction has been removed for this particular inserted amplitude.

## Physical mass limit

The inherited high/low derivative construction gives, as continuous forms at fixed \(N,L,g\),

$$
|\mathfrak v_Q-V_Q-b_QI|
\leq C_{N,L,g}Q^{-1/2}\mathcal G,
\qquad
\operatorname{Tr}(\mathcal G e^{-TH_0})<\infty.
\tag{23}
$$

The unprojected operator estimates underlying this bound are spelled out in odd-cofactor-variation.md. Changes between finite splits are legitimate bounded-generator form commutators. Their center-twined thermal trace vanishes; no infinite bare commutator is discarded.

The scalar term multiplies \(\operatorname{Tr}(\mathsf C^b e^{-TH_0})=0\). Summing (23) against the heat trace therefore proves

$$
\lim_{Q\to\infty}\mathcal C_{b,Q}^{\rm can}
=
\left.\partial_m
\operatorname{Tr}(\mathsf C^b e^{-TH_L(m)})\right|_0.
\tag{24}
$$

The derivative is that of the inherited fixed-circle analytic family. Its Gibbs trace is analytic near zero by the common-domain coercivity and heat-trace estimate. Neither \(L\) nor \(T\) is sent to infinity here.

On the geometric side, positivity and (9) give

$$
C_{A,b}(W_Q)\uparrow C_{A,b}(1).
\tag{25}
$$

Monotone convergence in (22), together with the finite canonical limit (24), proves finiteness and the first identity in (3). The ordinary identity follows from (19)–(21). This proves (3)–(4) with the physical mass normalization and without a bulk-limit interchange.

For a bounded nonnegative local scalar profile \(w\), use
\(W_{Q,w}=W_Q^{1/2}wW_Q^{1/2}\).
Although this need not be monotone in \(Q\), it converges strongly to \(w\) and obeys
\(0\leq W_{Q,w}\leq\|w\|I\). The integrable full cofactor dominates it. Dominated convergence therefore identifies the limit of the actual bounded-band time-ordered local mass insertions with the integral of \(C_{A,b}(w)\). For \(w=1\) it is exactly (24); no separate local massive Hamiltonian family is assumed for a general spacetime profile.

## Positivity and the remaining bulk question

The rough kernel and conditional Gaussian theorem in conditional-cap-positivity.md gives one complex zero mode almost surely for primitive flux at even rank and nontrivial torus spin, including the present Ramond/NS spin. The matched complementary factor is finite and strictly positive by odd-cofactor-variation.md and the probability construction above. Hence

$$
C_{A,b}(1)>0\quad\mu_b\text{-almost surely},
\qquad
0<\mathcal C_b^{\rm can}(T,L)<\infty.
\tag{26}
$$

A nonzero nonnegative smooth local profile also has positive pairing with the kernel by holomorphic unique continuation. Its integrated cofactor is finite and positive. Consequently the conditional inserted-cap integrals are finite and strictly positive for almost every admitted exterior; this supplies the normalization and integrability qualification in the conditional-cap result.

Nonprimitive odd twists remain excluded from a linear lower-bound argument. Their higher protected kernel multiplicity and the canonical Clifford selection rule make both sides of the linear identity zero. Primitive twists all probe the middle Ramond mass channel and do not determine the full sine profile.

Equations (3) and (26) close the canonical cofactor and parity-changing closed-torus matching required by odd-flux-cofactor.md. They do not prove its exterior-uniform estimate, a positive lower bound on
\(\mathcal C_b^{\rm can}/(gTL Z_{\rm u})\), or sine-law saturation. Pointwise or almost-sure positivity can still have a ratio tending to zero along a thermodynamic zero-temperature sequence.

## Large-area reference weight

The explicit pure-gauge factors in (4) do not create an additional bulk suppression. Set $a=g^2LT$. In the normalized irreducible-character basis of class functions, the radial heat and center translation give

$$
Z_{b,T}^{\rm rad}
=\sum_\lambda \zeta^{\pm b p(\lambda)}
e^{-a C_2(\lambda)/2},
\qquad
Z_{0,T}^{\rm rad}=\sum_\lambda e^{-a C_2(\lambda)/2}.
\tag{27}
$$

The sign is fixed by the endpoint convention in (5) and does not affect the following bound. The twisted sum is positive by its heat-kernel integral, and the trivial representation contributes one. Thus

$$
|Z_{b,T}^{\rm rad}-1|\leq Z_{0,T}^{\rm rad}-1.
\tag{28}
$$

Let $\gamma_N=\min_{\lambda\ne0}C_2(\lambda)>0$. For any fixed $a_0>0$ and $a\geq a_0$, the finite heat trace gives

$$
Z_{0,T}^{\rm rad}-1
\leq e^{-(a-a_0)\gamma_N/2}
\sum_{\lambda\ne0}e^{-a_0 C_2(\lambda)/2}.
\tag{29}
$$

Consequently $Z_{b,T}^{\rm rad}/Z_{0,T}^{\rm rad}\to1$ exponentially as $g^2LT\to\infty$, uniformly over the finite set of twists at each fixed rank. This removes the pure-gauge normalization from the remaining large-area uncertainty in (4). The unknown quantity is the relative fermionic cofactor weight itself; (29) supplies no lower bound for it.
