# Charged local defect maps at low rank

Date: 2026-10-29. Status: an actual charged local automorphism is identified at SU(2), including the inherited gauge-center lift and the normalized fundamental mass-loop action. At SU(3), an explicit UCP map is constructed on the local fermion algebra from the current-subnet extension. Its charged physical tangent lift is now supplied by [gauged-cup.md](gauged-cup.md), using mixed chiral spin sectors and physical reclosure. An exact finite-Ramond-circle obstruction below explains why a stronger energy-preserving extension cannot be imposed. A separate SU(4) positivity calculation forces exact sine weights whenever such a finite-circle mass-Ward channel exists. No infrared TQFT is assumed.

## The SU(2) gauge-local automorphism

At zero mass the staggered one-site translation $T_a$ is an exact unitary symmetry of the full untruncated Hamiltonian. It sends the mass parameter to its negative:

$$
T_aH_a(m)T_a^\dagger=H_a(-m).
\tag{1}
$$

Gauss law says adjacent fine-link N-alities differ by $s_N$. Consequently its action on the revised center operator is

$$
T_aZT_a^\dagger=\zeta^{s_N}Z.
\tag{2}
$$

The scalar phase used to calibrate the revised reference does not change this commutator. These are the exact translation/chiral and center anomaly relations of [2409.19164, §2.3](https://arxiv.org/html/2409.19164v2#S2.SS3). For SU(2), $s_2=1$ and (2) is $T_aZT_a^\dagger=-Z$.

In the local blocked frame, translation exchanges the two real fields $e,o$, up to their vanishing displacement. For $\psi_\pm=(e\pm o)/\sqrt2$, its continuum action is

$$
\tau_L(\psi_L)=-\psi_L,\qquad
\tau_L(\psi_R)=\psi_R.
\tag{3}
$$

The choice of which chirality is called left only exchanges the two induced orientations. On a Wilson-transported smeared CAR seed, the displacement error is bounded by the one-particle $L^2$ translation error of its smooth smearing. In an interval axial frame the Wilson transports cancel from this estimate; equivalently the constant-Cartan frame has uniformly bounded holonomy shifts. This establishes the local limit without assuming operator-norm convergence of every microscopic gauge link.

Equation (3) is an automorphism of the full local fermion algebra. It leaves both affine currents, the massless stress tensor and the vector Gauss generators fixed. Its lift preserves periodic gauge gluing. In the canonical massless current frame it is independent of holonomy and fixes every retained positive soft form, the rotor form and the renormalized hard-current form. It therefore preserves the inherited closed Hamiltonian domain and commutes with $H_0$. Compact spacetime filtering extends the same action to the dynamical test algebra. The exact finite-regulator relation (2) fixes the lift on the additional central observable.

Thus at every fixed continuum circumference, and on the limiting physical test algebra,

$$
\boxed{\quad
\Phi_{\mathrm f}=\tau_L,\qquad
\Phi_{\mathrm f}(Z)=-Z,\qquad
\Phi_{\mathrm f}(B_Q)=-B_Q,\qquad N=2.
\quad}
\tag{4}
$$

Here $B_Q$ is the physical filtered mass probe. Its covariant band multiplier is unchanged and its single left fermion changes sign, so the mass identity holds already at fixed physical band. This avoids a separate composite-source Ward limit.

The dual state map is trace preserving and has zero massless energy cost. It maps $\mathcal T_0$ bijectively onto $\mathcal T_1$, including arbitrary current/multiplicity entanglement and the entire vanishing-excess-density class. It also preserves spatial ergodicity. Every ergodic tangent state therefore lies in a two-point charged orbit, with opposite physical mass values. This is an actual realization of the SU(2) kernel needed in defect-kernel.md; it still does not prove that the orbit amplitude is nonzero or that competing orbits have the same orientation.

## Which spin defect this represents

For $\mathrm{SU}(2)_2$, the left NS fermion algebra has current modules $j=0$ and $j=1$, distinguished by left fermion parity. The normalized fundamental loop character is

$$
\frac{S_{\frac12,j}}{\sqrt2\,S_{0,j}}
=\begin{cases}+1,&j=0,\\-1,&j=1.\end{cases}
\tag{5}
$$

Therefore the plus-induced fundamental closed-loop action is exactly (3) on the genuine local fermion algebra; the minus-induced action is $\tau_R$. Gauge dressing uses current operators, which are fixed, so this identification extends to the physical Wilson-CAR seeds. It identifies a local loop map, not conjugation by the bare circle defect operator.

The bosonic simple-current line has eigenvalue $+1$ on both NS modules and $-1$ on the spinor module. After fermionization it is the parity-shift line $\Pi$, which is distinct from the total fermion-parity symmetry $\gamma=(-1)^F$. The physical q-type fusion is $X^\dagger X=I\oplus\Pi$. On NS local fields its normalized fusion reduces to $\tau_L^2=I$. The distinction between $\Pi$ and $\gamma$ follows directly from the fermionization rule in [2008.07567, Appendix G.1](https://arxiv.org/html/2008.07567v2#A7.SS1).

For example, the gauge-invariant odd chiral field $\epsilon_{abc}\psi_L^a\psi_L^b\psi_L^c$ is odd under $\tau_L$ and even under $\tau_R$. The average $(\tau_L+\tau_R)/2$ annihilates it. That average is a valid UCP map and agrees with $\tau_L$ on the even algebra and on parity-invariant states, but it is not the single plus-induced fundamental map on all local tests.

In the full Ramond factorization, choose multiplicity Majoranas $\gamma_L=\sigma_x/\sqrt2$ and $\gamma_R=\sigma_y/\sqrt2$. The actual chiral automorphisms are implemented by $\operatorname{Ad}\sigma_y$ and $\operatorname{Ad}\sigma_x$, respectively, and total parity by $\operatorname{Ad}\sigma_z$. The intertwiner identity

$$
\psi_L^a=Y_L^a\otimes\gamma_L,\qquad
\psi_R^a=Y_R^a\otimes\gamma_R
$$

from mass-matrix.md shows that the chiral map retains the full affine primary intertwiners. It is not an arbitrary reset of the two-dimensional multiplicity.

The ordinary fundamental circle character at the Ramond affine exponent vanishes. This does not contradict (4): a spatial q-line trace and a normalized loop acting on a local NS insertion are different operations. The global anomalous chiral symmetry is implemented on the complete Ramond Hilbert space with both parities, while the undecorated q-line circle amplitude can vanish.

## An explicit SU(3) matter-local map

Let $\mathcal F_L$ be the left local CAR algebra, $\tau_L$ its grading automorphism, and

$$
E_L=\frac{\mathrm{id}+\tau_L}{2}.
$$

Its range is the even chiral net $\mathcal A=\mathrm{Spin}(8)_1$. The conformal embedding has the simple-current extension

$$
\mathcal B=\mathrm{SU}(3)_3\subset\mathcal A,\qquad
\mathcal A=\mathcal B\oplus J\oplus J^2,\qquad J^3=I,
\tag{6}
$$

where $J=(3,0)$ and $\rho=(1,1)$ is the odd NS module. This is the branching in [2008.07567, equation (F.5)](https://arxiv.org/html/2008.07567v2#A6.SS2).

The dual automorphism $\eta$ of this $\mathbb Z_3$ extension fixes $\mathcal B$ pointwise and acts by $\omega^j$ on its $J^j$ field component. Grading of the multiplication and adjoint proves that this is a local $*$-automorphism. It is compatible on overlapping intervals; it is not merely a choice of phases on a ground vector.

At the current-generator level it is explicit: $\mathfrak{so}(8)$ decomposes under the embedded $\mathfrak{su}(3)$ as $\mathbf8\oplus\mathbf{10}\oplus\overline{\mathbf{10}}$. On the quadratic left fermion currents, $\eta$ acts by $1,\omega,\omega^2$ on these three components. The Lie brackets respect this grading and the affine central form is preserved. This exhibits the local even-net action without discarding any of its non-current primary fields. It is an outer triality action and does not arise from a linear rotation of the eight adjoint fermions.

Since the range of $E_L$ is even, it commutes ordinarily with the right CAR algebra. Consequently

$$
\boxed{\qquad
\Phi_+=(\eta\otimes\mathrm{id}_R)E_L,\qquad
\Phi_-=(\eta^2\otimes\mathrm{id}_R)E_L
\qquad}
\tag{7}
$$

are actual unital completely positive maps on the full left-right local CAR algebra. They fix both current subalgebras. They kill every odd-left field, in particular the mass bilinear, and their actions on the left NS branching modules are

$$
\begin{array}{c|cccc}
&0&J&J^2&\rho\\ \hline
\Phi_+&1&\omega&\omega^2&0\\
\Phi_-&1&\omega^2&\omega&0 .
\end{array}
\tag{8}
$$

Up to interchanging the line orientation, these are precisely $S_{\mathrm f,\lambda}/(2S_{0,\lambda})$. Thus the normalized fundamental mass eigenvalue zero is realized on the matter-local algebra, with the primary modules retained.

The maps obey

$$
\Phi_+^2=\Phi_-,\qquad
\Phi_-^2=\Phi_+,\qquad
\Phi_+\Phi_-=E_L,\qquad
\tau_L\Phi_\pm=\Phi_\pm\tau_L=\Phi_\pm.
\tag{9}
$$

The physical q-lines have quantum dimension $2$. Restoring their normalization gives $X_+^2=2X_-$ and, on NS local fields, $X_+X_-=2(I+\chi_L)$. Before identifying $\Pi$ on these fields, the latter identity is $I\oplus\Pi\oplus\chi_L\oplus\Pi\chi_L$. These agree with [the induced-line data in Appendix G.2](https://arxiv.org/html/2008.07567v2#A7.SS2).

The reduced local hypergroup has Haar average

$$
E_{\mathcal B}
=\frac{\mathrm{id}+\tau_L+2\Phi_++2\Phi_-}{6}.
\tag{10}
$$

One can also obtain (10) by pushing the $\mathrm{SU}(3)_3$ fusion Haar average through induction: its three dimension-one simple currents give the identity map, its adjoint gives $(\mathrm{id}+2\tau_L)/3$, and the two charge classes of dimension-two primaries give $\Phi_\pm$. Thus a successful charged tangent lift of these particular maps would have defect orbits of at most six points. The q-type identity multiplicity is why the reduced weights are $(1,1,2,2)$, rather than the squares of the displayed quantum dimensions.

## The gauge charge and the circle kernel

On the even NS chiral Hilbert space, the vacuum implementer of $\eta$ acts as

$$
U_\eta|_{V_{J^j0}}=\omega^jI.
$$

Center spectral flow $C_L$ cycles $V_{J^j0}\to V_{J^{j+1}0}$. Hence

$$
U_\eta C_L=\omega C_LU_\eta.
$$

The vacuum-GNS contraction implementing (7) is

$$
T_+=U_\eta P_{\mathrm{even}},\qquad
T_+C_L=\omega C_LT_+,\qquad
T_+^\dagger T_+=P_{\mathrm{even}}.
\tag{11}
$$

The odd module is fixed by spectral flow and killed by $T_+$. Equation (11) detects the correct charge, including the noninvertible kernel.

It does not define a normalized state channel on an arbitrary physical circle. The operation $\rho\mapsto T_+\rho T_+^\dagger$ has trace $\rho(P_{\mathrm{even}})$, which can vanish. Dividing by that trace is not affine. Nor does simply extending (7) by the identity on the entire canonical gauge algebra produce the required center shift.

The local construction is consistent with the finite-index UCP framework of [Bischoff–Del Vecchio–Giorgetti, §6](https://arxiv.org/html/2204.14105v2#S6). Its gauge lift must retain source or spin-sector data at the cup; [gauged-cup.md](gauged-cup.md) now supplies that explicit realization. The following obstruction rules out obtaining it by demanding a normal zero-energy channel on the same full Ramond circle.

## Exact SU(3) finite-circle obstruction

Suppose $\widehat\Phi_\pm,\widehat\tau_L$ extend (9) to normal UCP maps on all bounded physical circle observables. Assume their dual maps preserve exact massless ground states and $\widehat\Phi_+$ has charge one. These are stronger requirements than a local map with bounded endpoint energy.

The exact Ramond ground multiplicities are $(2,1,1)$ in the three flux sectors. Its bounded physical ground algebra is

$$
\mathcal A_G=M_2\oplus\mathbb C\oplus\mathbb C.
\tag{12}
$$

Ground-state preservation permits compression of the maps to this algebra, preserving unitality and composition. In a Stinespring representation, no ground input has an excited output component; equivalently the CP Schwarz inequality annihilates the corresponding ground/excited cross terms.

The chiral symmetry fixes each flux sector and exchanges the two opposite mass eigenvectors in the neutral two-dimensional block. This follows either from the Clifford realization or from $t_1=t_2>0$ in mass-matrix.md and $\tau_L(M)=-M$. On each one-dimensional charged block it acts trivially as an automorphism. Therefore

$$
\operatorname{ran}E_L|_{\mathcal A_G}
\simeq\mathbb C^4,
\tag{13}
$$

with primitive projection counts $(2,1,1)$ by flux.

By (9), $\widehat\Phi_+^3=E_L$ and $E_L\widehat\Phi_+=\widehat\Phi_+E_L=\widehat\Phi_+$. Its restriction to (13) is a UCP bijection with UCP inverse $\widehat\Phi_+^2$. The Schwarz inequalities for it and its inverse force multiplicativity, so it is an order-three $*$-automorphism of $\mathbb C^4$.

But charge one requires that automorphism to cyclically permute the three spectral projections of $Z$. It would have to preserve their numbers of primitive summands. The counts $(2,1,1)$ make this impossible. Thus

$$
\boxed{\quad
\text{The SU(3) local fusion maps have no normal,
exact-ground-preserving charged extension of this kind
on a fixed Ramond circle.}
\quad}
\tag{14}
$$

The argument does not require a conjectural small-circle spectrum. It uses the established exact current-ground construction and its stated dependencies. It does not exclude a local gauge lift realized through defect/source Hilbert spaces, an $O(1)$ endpoint energy cost, or its action on the bulk tangent class.

## SU(4) mass convexity forces the sine ratio

A second diagnostic uses only positivity and the mass Ward equation. In the exact Ramond ground matrix put

$$
a=t_1=t_3>0,\qquad b=t_2>0,\qquad r=\sqrt2-1.
$$

After subtracting the common identity component, the ground mass ranges in sectors $0,1,2,3$ are the convex hulls of

$$
\begin{array}{c|c}
0&-a-b/2,\ a-b/2\\
1&-b/2,\ b/2\\
2&-a+b/2,\ a+b/2\\
3&-b/2,\ b/2.
\end{array}
\tag{15}
$$

Any positive charge-one state channel preserving this ground space and obeying the normalized fundamental mass identity must send every value $v$ in one sector to the mean $rv$ of a probability distribution in the next.

Apply this to $v=-a-b/2$ in sector zero. The lower endpoint in sector one gives

$$
-r(a+b/2)\geq-b/2
\quad\Longrightarrow\quad b\geq\sqrt2\,a.
$$

Apply it to $v=-b/2$ in sector one. The lower endpoint in sector two gives

$$
-rb/2\geq-a+b/2
\quad\Longrightarrow\quad b\leq\sqrt2\,a.
$$

Therefore

$$
\boxed{\qquad b=\sqrt2\,a\qquad}
\tag{16}
$$

is necessary for such a finite-circle channel. This is the exact sine-weight ratio, not a consequence of arbitrary current-multiplicity maps. The leading periodic small-circle Hamiltonian instead has equal Cartan fermion mass coefficients, as shown in [2406.17079, §2](https://arxiv.org/html/2406.17079#S2). In that isotropic limit the first inequality already fails: $-3(\sqrt2-1)/2<-1/2$. Equation (16) is exact; no new error bound for the published small-circle expansion is asserted here.

SU(2) has the required charged local state map. At SU(3), the explicit source/spin cup and bounded-cost physical reclosure are now constructed in [gauged-cup.md](gauged-cup.md). They act on the whole tangent class while respecting the finite-circle obstruction above. The combined continuum, current-form and sewing derivation awaits independent review; it does not prove a nonzero mass coefficient.

## The remaining endpoint estimate

The triality automorphism permutes the three Spin(8) modules $\mathbf8_{\mathrm v},\mathbf8_{\mathrm s},\mathbf8_{\mathrm c}$. All restrict to $V_\rho$ as current modules, but they have different fermionic spin realizations. Thus a Stinespring/cup realization of (7) can retain the current representation while changing the spin or defect sector. This is the specific information missing from an arbitrary multiplicity reset.

The finite-index construction of the local UCP maps does not itself bound the energy of a localized cup in the gauged Hamiltonian. Positive-energy soliton results, such as [Del Vecchio–Iovieno–Tanimoto](https://arxiv.org/abs/1811.04501), give a lower spectral bound for a representation; they do not give an $O(1/\ell)$ energy increase for a normalized source insertion on every input with bounded regional energy. No theorem supplying that stronger estimate was identified in this batch.

A useful lifting lemma avoids normalizing a successful branch by its expectation. Suppose the bounded gauge-compatible cup and sewing have produced an isometry $V$ into a target sector circle and an auxiliary source complement. Use positive excess Hamiltonians $h_{\mathrm{in}},h_{\mathrm{out}}$; the latter includes the auxiliary Hamiltonian above its fixed lower bound. This requires the actual source-complement lower bound. Smooth the two-Hamiltonian orbit with a nonnegative compact smooth approximate identity:

$$
V_\epsilon=\int f_\epsilon(t)e^{ith_{\mathrm{out}}}
V e^{-ith_{\mathrm{in}}}\,dt,\qquad
\|V_\epsilon\|\leq1,\qquad
\|h_{\mathrm{out}}V_\epsilon-V_\epsilon h_{\mathrm{in}}\|
\leq d_\epsilon:=\|f_\epsilon'\|_1.
\tag{17}
$$

The strong operator integral has a bounded weak derivative by integration by parts. It therefore intertwines the operator domains with the displayed bounded defect.

For positive operators $A,B$ and a contraction $T$ with $\|AT-TB\|\leq d$, the Sylvester integral gives

$$
\sqrt{A+\mu}\,T-T\sqrt{B+\mu}
=\int_0^\infty e^{-t\sqrt{A+\mu}}
(AT-TB)e^{-t\sqrt{B+\mu}}\,dt,
$$

whose norm is at most $d/(2\sqrt\mu)$. This identity first holds on the operator cores and extends to the square-root domains by the bounded integral. Squaring the triangle estimate and taking $\mu=d$ gives the form inequality

$$
T^\dagger A T\leq2B+3dI.
\tag{18}
$$

The case $d=0$ follows by $\mu\downarrow0$. Thus the successful part of (17) has excess energy at most twice the input excess plus $3d_\epsilon$.

Let $\sigma_{k+q,L}$ be a parity-averaged target-sector ground density. Complete (17) to the exact channel

$$
\mathcal D_{\epsilon,L}(\rho)
=\operatorname{Tr}_{\mathrm{aux}}(V_\epsilon\rho V_\epsilon^\dagger)
+\operatorname{Tr}\!\left[\rho(I-V_\epsilon^\dagger V_\epsilon)\right]
\sigma_{k+q,L}.
\tag{19}
$$

It is completely positive and trace preserving, retains the target flux, and satisfies

$$
\operatorname{Tr}\!\left(h_{\mathrm{target}}\mathcal D_{\epsilon,L}(\rho)\right)
\leq2\operatorname{Tr}(h_{\mathrm{in}}\rho)+3d_\epsilon.
\tag{20}
$$

The reset branch has zero excess energy. A bounded-density reference state would also work if its failure probability tends to zero; the exact ground reference makes that energy term unnecessary.

The remaining local condition is precise. The positive orbit-difference operators $(V_t-V_s)^\dagger(V_t-V_s)$ must be supported in fixed enlarged endpoint collars and converge strongly to zero there, uniformly under the geometric identification of the circles. On a trace-norm compact family of regional density matrices, bounded strong convergence gives uniform convergence of their expectations. Since every $V_t$ is an isometry,

$$
I-V_\epsilon^\dagger V_\epsilon
=\frac12\int ds\,dt\,f_\epsilon(s)f_\epsilon(t)
(V_s-V_t)^\dagger(V_s-V_t),
\tag{21}
$$

so this condition makes the failure probability tend uniformly to zero. The same Cauchy–Schwarz estimate compares the successful local expectations with those of $V$. Consequently (19) converges to the original local cup map on the tangent class, preserving its affine dependence on the state. Choosing $\epsilon\downarrow0$ and realizing volumes with $d_\epsilon/L\to0$ makes (20) a tangent-preserving construction. Fusion and the mass identity are inherited from the limiting local map, not asserted for each smoothed channel.

This lemma supplies a concrete route from a bounded localized gauge cup to a finite-energy tangent map. It does not construct that cup. Compact local density families alone do not identify the cup's source representation or prove the uniform endpoint-local strong continuity required in (21). The explicit SU(3) follow-up in [gauged-cup.md](gauged-cup.md) instead constructs a current-intertwining cup into genuine mixed-spin source circles and uses [chiral-spin-sewing.md](chiral-spin-sewing.md) for its physical reclosure. That route supplies the gauge domain and center lift directly, and does not need to invoke the smoothing lemma. No state-dependent normalization of a primary insertion enters either construction.
