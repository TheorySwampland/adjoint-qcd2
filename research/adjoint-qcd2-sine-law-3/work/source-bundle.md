# The gauged current source at general rank

Status: a construction of a massless auxiliary based-gauge source bundle and a closed current/rotor form, using the all-rank punctured cup in [sine-structure.md](sine-structure.md). The cup is parallel for the associated electric connection and intertwines that closed source form exactly. Identification of its calibrated center lift with the N-ality of an actual cut-arc electric endpoint is still missing. That additional identification, together with physical reclosure, is required before this auxiliary form supplies a charged channel in the stipulated model. The derivation and its inherited current-form identification await later independent review.

Follow-up: [interval-gauge.md](interval-gauge.md) and [endpoint-descent.md](endpoint-descent.md) bypass the isolated input-endpoint extension considered below. They construct genuine *output* anchor groups from two circle gauge actions, identify the ordinary target center through a retained-core winding normalizer, and differentiate the same output groups for the Casimir and reclosure estimate. The based-loop quotient obstruction remains valid; it is not being declared solved by mechanical parallel transport.

## Input

Fix $N\geq2$. Use the current convention

$$
[J_m^A,J_n^B]
=if^{ABC}J_{m+n}^C+\frac N2m\delta^{AB}\delta_{m+n,0},
\qquad
L_0=\frac1{2N}\left(J_0^AJ_0^A+2\sum_{n>0}J_{-n}^AJ_n^A\right).
\tag{1}
$$

The right chirality has the opposite spatial orientation. Write $K=L_{0,L}+L_{0,R}$. The source supplied by sine-structure.md has a locally normal representation of the full graded CAR on the punctured circle, a bounded isometry $V:\mathcal H_{\mathrm i}\to\mathcal H_{\mathrm s}$, and whole-circle positive-energy current representations satisfying

$$
J_{n,\mathrm s}^A V=VJ_{n,\mathrm i}^A,
\qquad
\bar J_{n,\mathrm s}^A V=V\bar J_{n,\mathrm i}^A,
\qquad K_{\mathrm s}V=VK_{\mathrm i}.
\tag{2}
$$

These are closed-generator and square-root form identities, not only formal equalities for currents supported away from the puncture. Finite current induction is the additional input that supplies this distinction. For the fundamental cup its left current content is contained in $V_\rho\star(\mathbf1\oplus\mathrm{adj})$, while the right current and Clifford multiplicity are retained. Every summand has the same compact center character as $V_\rho$. Thus the complete nonchiral constant SU(N) center acts trivially, as it does in the input.

Both vector current representations integrate to genuine periodic SU(N) gauge actions: the left and right affine cocycles cancel. The actual local winding normalizer constructed in sine-structure.md gives, in a fixed orientation,

$$
W_{\mathrm s}V=\zeta VW_{\mathrm i},
\qquad \zeta=e^{2\pi i/N}.
\tag{3}
$$

The same calibrated input algebra element is represented on both sides. Hence (3) fixes a transition character rather than appending an arbitrary scalar to a source representation. Its $N$-th power agrees with the ordinary coroot gauge transition.

The input massless current/rotor form and its scalar convention are inherited from [ramond-current-factor.md](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md) and [mass-domain.md](../../adjoint-qcd2-sine-law-2/work/mass-domain.md). No conclusion about the infrared vacuum algebra is imported.

## The connection from the electric metric

Use the Sobolev completion in which $\mathcal A$ consists of $L^2$ SU(N) connections and $\mathcal G_0$ of based periodic $H^1$ gauge transformations. Holonomy identifies $\mathcal A/\mathcal G_0$ with SU(N). In one dimension this follows directly by solving the parallel-transport ODE and taking the quotient of $H^1$ paths by the loops with both endpoint values fixed. Smooth charts and smooth vectors are used for the displayed calculations. No infinite-dimensional Lebesgue measure on $\mathcal A$ is asserted.

The Sobolev completion matters: a Dirichlet solution on the cut interval need not have matching endpoint derivatives, although its zero endpoint values define a valid $H^1$ loop. Positive-energy SU(N) loop-group representations extend to $H^s$ loops for every $s>1/2$; the needed $H^1$ case is covered by [Panebianco, *Loop Groups and QNEC*, Proposition 30](https://link.springer.com/article/10.1007/s00220-021-04170-3). Cancellation of the two vector affine cocycles survives this continuous extension.

The electric kinetic energy fixes the gauge-field metric

$$
\|\delta A\|^2=\int_0^L\operatorname{tr}(\delta A(x)^2)\,dx.
\tag{4}
$$

Its mechanical connection is obtained by orthogonally splitting $\delta A$ into a horizontal part and $D_A\epsilon$, with $\epsilon(0)=\epsilon(L)=0$. Equivalently, $\epsilon$ solves the Dirichlet equation

$$
D_A^*D_A\epsilon=D_A^*\delta A.
\tag{5}
$$

The Dirichlet operator has no gauge zero mode. The resulting horizontal derivative and vertical inverse metric are the rotor and Gauss-law Coulomb pieces of canonical electric reduction. Subsequent reduction by constant gauge transformations produces the Weyl alcove, its Haar weight, residual Cartan neutrality, and the positive root terms at its walls. This is the same geometric reduction as for the accepted input current form.

Let $U_a$, $a=\mathrm i,\mathrm s$, denote the genuine based-loop actions. Form their associated Hilbert bundles

$$
\mathscr E_a=\mathcal A\times_{\mathcal G_0}\mathcal H_a.
\tag{6}
$$

Equation (2), exponentiated in the connected based gauge group, says $U_{\mathrm s}(u)V=VU_{\mathrm i}(u)$. Therefore

$$
\mathcal V[A,\xi]=[A,V\xi]
\tag{7}
$$

is a well-defined bounded isometric bundle map. Functoriality of an associated connection gives

$$
\nabla_{\mathrm s}\mathcal V=\mathcal V\nabla_{\mathrm i}.
\tag{8}
$$

For completeness, on a smooth local section the two connections have coefficients $dU_a(\omega)$, where $\omega$ is the same based-loop-valued mechanical connection. Differentiating $U_{\mathrm s}(u)V=VU_{\mathrm i}(u)$ gives $dU_{\mathrm s}(\omega)V=VdU_{\mathrm i}(\omega)$, proving (8) on smooth finite-energy vectors. Smooth current smearings are controlled by $(K+1)^{1/2}$, so this is a form-domain identity. The construction uses the electric metric fixed by the input. It does not choose a new Berry connection.

There is a useful concrete chart check. The constant-Cartan section $A_h(x)=h/L$ has horizontal Cartan variations: $D_{A_h}(\delta h/L)=0$. Its radial connection therefore vanishes before any massive quasiparticle change of frame. If $f$ is a smooth profile supported in a fixed collar with $\int_0^L f=1$, and $F(x)=\int_0^xf$, the collar section $A_h(x)=hf(x)$ differs by the smooth periodic gauge transformation

$$
g_h(x)=\exp\!\left(ih\,[F(x)-x/L]\right).
\tag{9}
$$

The sign of $g_h$ is reversed if the opposite gauge-action convention is used. The corresponding frame unitaries $S_a(h)=U_a(g_h)$ satisfy $S_{\mathrm s}(h)V=VS_{\mathrm i}(h)$. Their differentiated connection coefficients consequently obey (8). There is no singular step gauge transformation or unresolved endpoint derivative in (9).

Weyl representatives and coroot transitions are gauge transformations and are intertwined without a phase. A coweight transition is the physical center operation, not an element of the based SU(N) gauge group. Its calibrated normalizer (3) gives

$$
\mathsf C_{\mathrm s}\mathcal V
=\zeta\,\mathcal V\mathsf C_{\mathrm i}.
\tag{10}
$$

Thus a section in revised sector $k$ maps to the auxiliary center eigenspace labelled $k+1$. Tensoring a cup with the identity in an unchanged ordinary link/matter representation would commute with the gauge-only center; (6) instead constructs an auxiliary source bundle with the transition required by its local winding implementation. Equality of this auxiliary label with the electric endpoint label used in physical sewing needs the further construction below.

## A representation-independent hard-current bound

The remaining analytic issue is closure of the source form outside the range of $V$. It can be settled at zero mass directly by current algebra. Neither an ordinary source CAR circle nor a representation cutoff is needed.

For a finite-energy vector $\xi$, Sugawara positivity gives

$$
\sum_{n>0,A}\|J_n^A\xi\|^2\leq N\langle\xi,L_0\xi\rangle,
\qquad
\sum_A\|J_{-n}^A\xi\|^2
=\sum_A\|J_n^A\xi\|^2+\frac{N(N^2-1)}2n\|\xi\|^2.
\tag{11}
$$

The second identity sums over a real orthonormal color basis, so the zero-mode Lie-bracket term cancels. Both statements hold on every unitary positive-energy level-$N$ module, and on arbitrary direct sums and amplifications.

For $n>R$, where $R$ exceeds all possible soft indices in the compact alcove, write the electric kernel as a positive color matrix $B_n(h)$. Its eigenvalues are proportional to $(2\pi n+\alpha(h))^{-2}$, with the Cartan eigenvalue $(2\pi n)^{-2}$. Uniformly in the alcove,

$$
\|B_n(h)\|\leq C_Nn^{-2},
\qquad
B_n(h)=(2\pi n)^{-2}I+O_N(n^{-3}).
\tag{12}
$$

Overall factors such as $g^2L/2$ will be restored after the estimate. Put $Q_n=J_{n,L}+\bar J_{-n,R}$. Reorder the right-moving creation-annihilation part of $Q_n^\dagger B_nQ_n$. It equals the sum of two nonnegative occupation quadratic forms, a pair term, the central scalar

$$
c_n(h)\|\xi\|^2,
\qquad c_n(h)=\frac N2n\operatorname{tr}B_n(h),
\tag{13}
$$

and a term linear in $\bar J_0$. In the last term the identity part of $B_n$ contracts with $f^{AAC}=0$; its coefficient is therefore $O_N(n^{-3})$.

Set

$$
a_n^2=\sum_A\|J_{n,L}^A\xi\|^2,
\qquad b_n^2=\sum_A\|\bar J_{n,R}^A\xi\|^2.
$$

Using (11) and (12), the absolute pair contribution is bounded by a constant times

$$
\sum_{n>R}n^{-2}a_n\sqrt{b_n^2+c_Nn\|\xi\|^2}
\leq
C_NR^{-2}\langle K\rangle_\xi
+C_NR^{-1}\|\xi\|\sqrt{\langle K\rangle_\xi}.
\tag{14}
$$

Here $\sum_{n>R}n^{-3}\leq C/R^2$ controls the central creation part; the occupation part uses $\sum_n a_n^2+\sum_n b_n^2\leq N\langle K\rangle_\xi$. The occupation quadratic forms obey the first term of (14). The zero-mode remainder is bounded by $C_NR^{-2}\|\xi\|\sqrt{\langle K\rangle_\xi}$, since $J_0^2\leq2NL_0$.

Choose the same regular reference holonomy $h_*$ and the same hard-mode scalar subtraction as for the input. Subtract $c_n(h_*)$ in each hard mode, retaining $c_n(h)-c_n(h_*)$. Equation (12) shows that the latter scalar has a summable tail bounded by $C_N/R$, uniformly in $h$. Its leading divergent coefficient depends only on the current level and therefore is identical in all source modules. We obtain the homogeneous form estimate

$$
\boxed{\quad
|q_{>R}^{\mathrm{ren}}[\xi;h]|
\leq C_Ng^2L\left[
R^{-2}\langle K\rangle_\xi
+R^{-1}\|\xi\|\sqrt{\langle K\rangle_\xi}
+R^{-1}\|\xi\|^2
\right].\quad}
\tag{15}
$$

The same estimate for a tail between any two cutoffs proves relative-form Cauchy convergence. Polarization gives the corresponding sesquilinear statement. All constants are independent of the affine primary and of its multiplicity. No fixed small-rank computation enters the argument.

## Closed form and short-circle lower bound

In the constant-Cartan frame take smooth sections supported in the regular alcove interior, with finite current grade and total Cartan charge zero. The source pre-form consists of the following terms with the input coefficients and common scalar convention:

* The radial electric form with Haar weight $J(h)$.
* The covariant Sugawara free energy, whose leading term is $2\pi K/L$, with its zero-mode linear and finite scalar holonomy terms.
* A finite set of positive soft Coulomb squares, including every possible wall pole.
* The hard form defined by (15).

The covariant free zero-mode terms are infinitesimally form bounded relative to $K/L$ by $J_0^2\leq2NL_0$. Every retained fixed current mode is bounded from $D((K+1)^{1/2})$ to the fiber Hilbert space. The radial form, positive soft squares and positive shifted free form therefore have a closed sum on their intersection. Take $R$ sufficiently large at the fixed $N,L,g$; (15) then has arbitrarily small relative bound. It defines a semibounded closed source form $q_{\mathrm s}^{\mathrm{loc}}(L,g)$.

In particular there are constants depending on $N,L,g$, but not on the affine summand or its multiplicity, such that

$$
q_{\mathrm s}^{\mathrm{loc}}[\Psi]+C_{N,L,g}\|\Psi\|^2
\geq
c_{N,L,g}\langle\Psi,K\Psi\rangle
+c'_{N,L,g}\int J(h)\|\partial_h\Psi(h)\|^2\,dh.
\tag{16}
$$

The original local scalar convention is retained. In particular, a fixed-circle subtraction differing by an $L\log L$ term is not silently substituted when using a short complement in a sewing argument.

The estimate (15) and the scalar lower-bound argument are valid on the full current fiber before any singlet or residual Cartan projection. This is useful for a retained charged environment. It does not solve a nonexistent inverse of the zero Cartan Gauss mode: the closed physical circle imposes that constraint, while an auxiliary nonsinglet environment must retain its genuine endpoint sources. Its Hamiltonian can use the same lower-bound extension once the additional source terms have been identified; positive source squares can be discarded for a lower bound, but an unidentified source cross term cannot.

The inherited wall-capacity argument applies unchanged: the Haar weight has quadratic zeroes at alcove faces, the potentially singular soft terms are positive, and finite current grade supplies interior approximation. Thus the specified interior closure introduces no new wall boundary condition. For a finite sum of integrable modules, finite-grade multiplicities and weighted radial compactness also give compact resolvent. An infinite amplification need not have compact resolvent, but its lower bound (16) is unchanged. Consequently an actual short source complement with any positive-energy current-circle representation at these levels has a fixed-length lower bound once its gauge lift and scalar convention are identified.

The center preserves this form. Covariant Sugawara transformation follows from the same level-$N$ affine formula in every representation. In the electric sum, a coweight transformation relabels root modes by bounded integers. On the finite-grade core, the difference between corresponding symmetric hard cutoffs tends to zero: each shifted end contribution is $O(1/R)$. The subtracted divergent scalar is common. Equation (15) extends invariance to the closed domain. Coroot and Weyl gauge invariance follow in the same way, or directly from the associated-bundle construction.

## The cup intertwines the closed form

On the algebraic interior core, (2) intertwines the free term and every Coulomb charge before a wall denominator is applied. Equation (8) intertwines the radial derivative. The scalar subtraction is the same. Hence

$$
q_{\mathrm s}^{\mathrm{loc}}[\mathcal V\Psi]
=q_{\mathrm i}^{\mathrm{loc}}[\Psi].
\tag{17}
$$

After a common lower-bound shift, (17) is an isometry of form norms. Closure therefore gives

$$
\mathcal V D(q_{\mathrm i}^{\mathrm{loc}})
\subseteq D(q_{\mathrm s}^{\mathrm{loc}}),
\qquad
\boxed{\quad
q_{\mathrm s}^{\mathrm{loc}}[\mathcal V\Psi]
=q_{\mathrm i}^{\mathrm{loc}}[\Psi],
\quad
\mathsf C_{\mathrm s}\mathcal V=\zeta\mathcal V\mathsf C_{\mathrm i}.
\quad}
\tag{18}
$$

The positive soft electric and radial moments are intertwined separately. No approximate charge identity is divided by the distance to a Weyl wall. Full current intertwining also transfers translations and the source local stress moments needed for collar estimates.

This is a normalized auxiliary source-circle isometry at every rank, shifting the calibrated source-center character by one. Its target is an auxiliary gauged current circle with punctured CAR. It is not an ordinary-spin Ramond amplification with the unchanged CAR representation. Thus it does not evade or contradict the inherited obstruction to an exact charged mass-Ward channel acting within the ordinary finite-circle ground space.

The same proof applies to every antisymmetric cup constructed in [antisymmetric-cup.md](antisymmetric-cup.md). Replace $V$ by $V_k$, the finite current envelope by $\pi_{\mathrm i}(\bar\omega_k\star\omega_k)$, and $\zeta$ by $\zeta^k$. The fusion product has zero N-ality, so vector gauge invariance is unchanged. Equations (11)–(16) depend only on the common level, not on the selected primary list. Thus all these sources have the same kind of closed form and exact energy intertwiner, with source sector shift $k$.

## The endpoint-lift gap

The based-loop construction does not automatically produce the independent endpoint SU(N) actions needed when the source circle is cut. This distinction is visible before making any estimate.

For a path beginning at the identity, evaluation at the other endpoint gives the group extension

$$
1\longrightarrow\Omega\mathrm{SU}(N)
\longrightarrow P\mathrm{SU}(N)
\longrightarrow\mathrm{SU}(N)
\longrightarrow1.
\tag{19}
$$

Choose local path sections $s(g)$. Their multiplication has a based-loop cocycle,

$$
s(g)s(h)=c(g,h)s(gh),\qquad c(g,h)\in\Omega\mathrm{SU}(N).
\tag{20}
$$

Inducing the nontrivial source representation of $\Omega\mathrm{SU}(N)$ along (19) gives path-group transport. It does not alone turn this transport into an endpoint SU(N) representation: the represented factor $U_{\mathrm s}(c(g,h))$ in (20) need not be the identity or even a scalar. Vector anomaly cancellation removes the affine *central* cocycle; it does not trivialize the action of every based loop. Likewise, parallel transport of the mechanical connection is path dependent in general and cannot simply be declared to be an endpoint group action.

A concrete two-cut Wilson–CAR construction may cancel this factor against the retained gauge-coordinate action. That cancellation must be shown with the actual source gauge representation. It would then identify the central endpoint action of a path with endpoint $z\in Z(\mathrm{SU}(N))$ with the same calibrated winding operator used in (3), including the inherited $s_N$ convention. Without that identification, matching the auxiliary source-center label to an ordinary auxiliary circle's electric N-ality in a Haar bridge would be an unproved step.

Constant vector-center neutrality is already proved by the source fusion envelope, but it is weaker than this independent-endpoint identification. Local normality of the punctured CAR likewise supplies local bounded operators; it does not supply the missing global endpoint lift. This is a precise remaining requirement, rather than a claim that such a lift is impossible.

## Remaining physical step

The construction supplies the associated connection, massless auxiliary current form and an exact isometric form intertwiner, subject to the all-rank cup and the inherited identification of the canonical input current form. To obtain a physical tangent map one must still construct the endpoint lift just specified and reclose the punctured CAR source into the ordinary periodic gauge theory at subextensive cost while preserving the long core and the calibrated center.

The lower bound (16) is available for a retained fixed-length source complement. A local CAR extraction by itself does not establish the required gauge sewing: its copied fields change the current. Genuine endpoint SU(N) generators, their Casimir moments, and the mean-electric integration constant must be retained in that step. The source statistical index or finite number of affine labels does not bound those moments.

The supporting [affine realization](affine-source-realization.md) supplies an auxiliary general-rank free-fermion realization of every current module. Its exact global energy shift can be useful for current estimates. Its local free stress leaks into coset descendants and its center winding changes the auxiliary fermion boundary condition; it cannot replace the source CAR or the physical reclosure.
