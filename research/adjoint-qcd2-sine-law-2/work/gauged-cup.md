# A gauged SU(3) cup through chiral spin sectors

Date: 2026-10-29. Status: an explicit normalized source-circle channel, followed by the physical reclosure of chiral-spin-sewing.md, constructs the charged SU(3) defect maps on the full tangent ground class. The source channel intertwines the massless current Hamiltonian and periodic SU(3) Gauss domain while shifting the physical center by one unit. Its intermediate outputs include mixed chiral spin structures, so the construction is compatible with the finite-Ramond-circle obstruction in charged-defect-map.md. The resulting phase kernels have orbits of three to six points and an explicit mass-amplitude description; nonzero tension is still not proved. This derivation shares the unit's continuum, current-form and sewing proof dependencies and awaits later review. No infrared vacuum algebra or TQFT is used.

## The local map and the three spin modules

Use the conformal embedding

$$
\mathcal B=\mathrm{SU}(3)_3
\subset \mathcal A=\mathrm{Spin}(8)_1.
$$

Write $\mathcal H_0,\mathcal H_{\mathrm v},\mathcal H_{\mathrm s},\mathcal H_{\mathrm c}$ for the four even-net modules. Their restrictions to the current algebra are

$$
\mathcal H_0=V_0\oplus V_{J0}\oplus V_{J^20},
\qquad
\mathcal H_{\mathrm v}\cong
\mathcal H_{\mathrm s}\cong
\mathcal H_{\mathrm c}\cong V_\rho,
\qquad \rho=(1,1).
\tag{1}
$$

The chiral fermion Hilbert spaces are

$$
\mathcal F_{\mathrm{NS}}=\mathcal H_0\oplus\mathcal H_{\mathrm v},
\qquad
\mathcal F_{\mathrm R}=\mathcal H_{\mathrm s}\oplus\mathcal H_{\mathrm c}.
\tag{2}
$$

Both summands are retained. This is the exact affine branching, not an approximation to a large-circle ground space; see [2008.07567, equation (F.5)](https://arxiv.org/html/2008.07567v2#A6.SS2).

Let $\eta$ be the order-three dual automorphism of the simple-current extension $\mathcal B\subset\mathcal A$. It fixes the embedded $\mathfrak{su}(3)$ currents pointwise and acts by $\omega^a$ on $V_{J^a0}$ in the vacuum module, where $\omega=e^{2\pi i/3}$. At the Lie algebra level it fixes the $\mathbf8$ and rotates the $\mathbf{10},\overline{\mathbf{10}}$ by $\omega,\omega^2$. This is the current-fixing, $A_2$-type representative of outer triality, rather than the usual representative whose fixed Lie algebra is $\mathfrak g_2$.

For a fixed orientation, its action on representations is a cycle

$$
\vartheta:\quad
\mathrm v\longmapsto\mathrm s
\longmapsto\mathrm c
\longmapsto\mathrm v,\qquad 0\longmapsto0.
\tag{3}
$$

The labels $\mathrm s,\mathrm c$ and the orientation can be exchanged without changing the construction. Choose unitary intertwiners

$$
U_j:\mathcal H_j\longrightarrow\mathcal H_{\vartheta(j)},
\qquad
\pi_{\vartheta(j)}(A)U_j
=U_j\pi_j(\eta(A)),
\qquad A\in\mathcal A(I).
\tag{4}
$$

Because $\eta$ fixes the SU(3) current subnet, every $U_j$ intertwines all of its current modes. It also intertwines $L_0$, since the stress tensor is the SU(3) Sugawara tensor. On the vacuum summand $U_0=U_\eta^\dagger$; on the other three summands the current module is the same irreducible $V_\rho$, so the intertwiner is unique up to an immaterial phase.

The desired local UCP map is

$$
\Phi_+=(\eta\otimes\mathrm{id}_R)E_L,
\qquad E_L=\frac{\mathrm{id}+\tau_L}{2},
\tag{5}
$$

with the opposite orientation obtained from $\eta^2$. Its elementary local construction and q-type normalization are given in [charged-defect-map.md](charged-defect-map.md). The present task is its gauge-compatible Hilbert-space realization.

## Two explicit Kraus operators

Fix an input left spin structure $\epsilon_L$ and any right spin structure $\epsilon_R$. Let $j$ run over the two summands of $\mathcal F_{\epsilon_L}$ in (2), and let $P_j$ be their projections. The target for a summand is the full physical fermion representation containing $\mathcal H_{\vartheta(j)}$. Thus an R input has images $\mathcal H_{\mathrm c}$ in an R target and $\mathcal H_{\mathrm v}$ in an NS target; an NS input has images $\mathcal H_0$ in an NS target and $\mathcal H_{\mathrm s}$ in an R target.

A Klein-factor correction is necessary on the full left-right CAR algebra. In an ordered tensor convention the physical right field is $\Gamma_L\otimes\psi_R^{\mathrm{bare}}$. Write $\epsilon_j=\pm1$ for the left parity on $\mathcal H_j$ and choose $t_j\in\{0,1\}$ by

$$
\epsilon_{\vartheta(j)}=(-1)^{t_j}\epsilon_j.
$$

Define

$$
K_j=(U_jP_j)\otimes\Gamma_R^{\,t_j}.
\tag{6}
$$

Each $K_j$ maps into its indicated target spin sector. Their direct-sum Stinespring map is an isometry:

$$
V\psi=\bigoplus_jK_j\psi,
\qquad
\sum_jK_j^\dagger K_j=I.
\tag{7}
$$

Equivalently the source state channel is $\rho\mapsto\bigoplus_jK_j\rho K_j^\dagger$. The Kraus operators are homogeneous in total parity; their degrees can differ. The channel is parity preserving and includes both fermion parities. No success probability or state-dependent division occurs.

For an even-left field, (4) proves the $\eta$ action. A left-odd field has the vector fusion action $0\leftrightarrow\mathrm v$ and $\mathrm s\leftrightarrow\mathrm c$. It sends each selected target image in (3) into its orthogonal complement within that target spin representation. Its compression therefore vanishes. Finally,

$$
K_j^\dagger(\Gamma_L\otimes\psi_R^{\mathrm{bare}})K_j
=\epsilon_{\vartheta(j)}(-1)^{t_j}
P_j\otimes\psi_R^{\mathrm{bare}}
=\epsilon_jP_j\otimes\psi_R^{\mathrm{bare}}.
$$

Thus right-odd fields are unchanged as well. Products give the exact local identity

$$
\boxed{\quad
V^\dagger\pi_{\mathrm{src}}(A)V
=\pi_{\mathrm{in}}\!\left(\Phi_+(A)\right)
\quad}
\tag{8}
$$

on every proper interval avoiding the chosen spin cut. In particular, the mass bilinear is killed. Equation (8) retains the affine primary fields; it is not an action defined only on the finite multiplicity.

The right-parity factor in (6) cannot be omitted. Without it, triality's change of left parity would change the sign of right-odd physical fields. One may equivalently put this correction into a graded auxiliary Majorana space, but (6) makes the full-CAR identity explicit.

## Gauging and the closed current form

Construct the massless source circle for each pair $(\epsilon_L,\epsilon_R)$ from its genuine two-chirality CAR representation, with the same gauge variables and vector SU(3) Gauss law. The two affine current levels remain three and their vector gauge anomalies cancel. Their Fourier transfer indices are integers for every spin pair. Thus the canonical current/rotor expression has the same coefficients and local subtraction convention in every source representation.

This is a direct extension of the fixed-circle current-form construction, rather than an independent boundary condition at a holonomy wall. The free term is the covariant Sugawara operator. Keep all singular soft electric forms positive. The hard-current tail is controlled by affine grade with the same large-index decay; only the finite list of affine modules changes. The rotor and wall-capacity core are unchanged. These observations give the same closed form with compact resolvent in each of the four spin choices.

The unreduced auxiliary regulator realization is given in [mixed-spin-regulator.md](mixed-spin-regulator.md), including the odd-site CAR tail, free scalar and inherited center lift. At $m=0$, the staggered Hamiltonian is defined for odd as well as even numbers $M$ of sites: $8M$ is even, so its full Majorana Hilbert space exists, and the onsite center character $s_3$ is zero. Near the two zeros of the staggered dispersion, an odd periodic chain has one integer and one half-integer momentum grid. Flipping the wrap sign interchanges them. Therefore odd chains realize the mixed chiral spin structures, while even periodic/antiperiodic chains realize R/R and NS/NS. There is no constant mass perturbation on an odd chain being invoked here.

Extend each $K_j$ as the identity on the gauge coordinates. On the canonical current core it intertwines both current algebras and the full vector Gauss generators. Periodic SU(3) gauge transformations belong to the connected loop group, so exponentiation gives the same statement for their unitary action. This includes Weyl representatives and periodic coroot transitions. In the constant-Cartan chart, $K_j$ is independent of holonomy, so it intertwines the rotor derivative as well.

Consequently, for every retained free, radial and Coulomb form,

$$
q_{\mathrm{src},j}[K_j\psi]
=q_{\mathrm{in}}[P_j\psi].
\tag{9}
$$

The soft charges, including their wall denominators, intertwine exactly before any estimate is taken. No small error is divided by the distance to a wall. The hard normal-ordering subtraction is common because the current levels and local scalar convention are common. The positive shifted form norm then extends (9) from the interior core to the inherited closure.

Summing over $j$ gives the exact source energy identity

$$
\boxed{\quad
\sum_j K_j^\dagger H_{0,\mathrm{src},j}^{\mathrm{loc}}K_j
=H_{0,\mathrm{in}}^{\mathrm{loc}}
\quad}
\tag{10}
$$

as a form identity. The individual positive electric and radial moments and the covariant free expectation are preserved too. Positive free excitation references in different spin sectors can differ by a bounded holonomy-dependent Casimir term of order $L^{-1}$; this does not affect their uniform density bound. Spatial translations, generated by the difference of the chiral Sugawara operators, intertwine. Thus a translation-averaged tangent input gives translation-invariant source branches with bounded unconditional regional moments. Estimates should be summed over the unnormalized branches in (7); no lower bound on a branch probability is required.

## The physical center lift

The center generator contains a compensating loop in the embedded $\mathrm{PSU}(3)\subset\mathrm{Spin}(8)$. The current-fixing $\eta$ fixes this subgroup pointwise. On the level-one central extension of the loop group, however,

$$
\widetilde\eta(\widetilde\gamma)\widetilde\gamma^{-1}
$$

can be a central phase. It is trivial on the identity component of $L\mathrm{PSU}(3)$, generated by the fixed currents, and hence is a character of

$$
\pi_0(L\mathrm{PSU}(3))=\mathbb Z_3.
$$

On the vacuum module, center spectral flow cycles $V_{J^a0}$, whereas $U_\eta$ acts there by $\omega^a$. Therefore

$$
U_\eta C_L=\omega C_LU_\eta,
$$

which evaluates this character on a generator. Every $\mathcal H_0,\mathcal H_{\mathrm v},\mathcal H_{\mathrm s},\mathcal H_{\mathrm c}$ has the same level-one central character, so the same phase holds in every intertwiner (4). Rephasing either the lifted loop or $U_j$ cannot change it.

With the orientation in (5), this gives

$$
\boxed{\qquad
Z_{\mathrm{src},j}K_j=\omega K_j Z_{\mathrm{in}}.
\qquad}
\tag{11}
$$

The right-parity correction commutes with the center at SU(3). Hence every Kraus branch has charge one, not merely their average.

The source calibration is not an arbitrary rephasing of a mixed-spin sector. The PSU(3) center loop lifts to a closed Spin(8) loop: the homomorphism $\pi_1(\mathrm{PSU}(3))=\mathbb Z_3\to\pi_1(\mathrm{SO}(8))=\mathbb Z_2$ is trivial. The nonchiral vector Spin(8) loop action has cancelling left/right affine anomalies and is integrated from the actual CAR current generators. The connected loop group supplies no extra component character. Thus it uses one common chiral lift and its contragredient in every spin pair; the common central phase cancels.

This agrees with the finite auxiliary regulator. Its onsite Spin(8) action is the same for odd and even $M$. The constant central element $-1\in\mathrm{Spin}(8)$ acts as $(-1)^M$ on the product of onsite spinors, matching one Ramond factor for mixed spin and zero or two for equal spin. The finite-generator convergence and phase calibration are proved in [mixed-spin-regulator.md](mixed-spin-regulator.md). There is no additional odd-$M$ $\mathbb Z_3$ character. Since $s_3=0$, (11) shifts the actual constant fine-link N-ality by one in the same revised convention as the input.

The one-chiral phase in (11) survives even though the vector gauge anomaly cancels: triality acts only on the left factor. This is precisely the charge that an identity extension on the whole canonical gauge algebra would have missed.

## Source reclosure and tangent preservation

The source channel (7) is an exact finite-circle statement, but its targets include mixed chiral spin structures. It is therefore outside the impossible class of normal, exact-ground-preserving charged maps from one Ramond circle back to itself.

The reclosure is supplied by [chiral-spin-sewing.md](chiral-spin-sewing.md), equation (10). It returns each source branch to an ordinary periodic circle, retaining a long input interval and using a fixed physical collar and an ordinary auxiliary circle. At zero mass the CAR sewing uses the same rotation profile for both chirality rows while their constant boundary frames carry separate spin signs. For each chirality the complementary output sign obeys

$$
\eta_{\mathrm e,s}
=\eta_{1,s}\eta_{2,s}\eta_{\mathrm t,s}.
\tag{12}
$$

The proved energy estimate keeps the shared diagonal profile in Gauss summation by parts, preserves the full joint core algebra, and uses fixed ordinary-spin workspaces for the collar reference estimates. It introduces no globally periodic off-diagonal reference mass on a mixed-spin circle. The complementary mixed-spin circle has fixed length and retains its Hamiltonian until its ultraviolet scalar cancellation and fixed-circle lower bound have been used.

Choose the same auxiliary length $b$ and collar width $\ell$ in both branches. The target length is $T=L+b-2\ell$. The physical channel $\mathcal S_j$ satisfies

$$
\operatorname{Tr}\!\left(H_{0,(R,R)}^{\mathrm{loc}}(T)\,
\mathcal S_j(\rho_{\mathrm{src},j})\right)
\leq
\operatorname{Tr}\!\left(H_{0,\mathrm{src},j}^{\mathrm{loc}}(L)
\rho_{\mathrm{src},j}\right)
+C
\tag{13}
$$

on the unconditional source families. For an unnormalized branch the corresponding form estimate keeps its weight and regional moments. Summing those bounds defines the actual finite-circle channel

$$
\mathcal D_{+,L}(\rho)
=\sum_j\mathcal S_j(K_j\rho K_j^\dagger).
$$

It is trace preserving and maps sector $k$ to the physical sector $k+1$. Equations (10) and (13) bound its total energy by the input energy plus a fixed constant on the tangent family. Since $E_*(L)/L\to e_*$ and $T-L$ is fixed,

$$
\frac{\operatorname{Tr}\bigl[(H_{0,(R,R)}^{\mathrm{loc}}(T)-E_*(T))
\mathcal D_{+,L}(\rho_L)\bigr]}{T}\longrightarrow0
$$

for every tangent input sequence. No finite-volume equality between the source and target ground energies is required.

The channel is controlled by the source spin flag; its branch costs are added with their actual weights. No conditional translation-invariance assumption or normalized postselection is needed. All fixed local tests away from the collars retain (8). Average the collar position, or equivalently average the output translations for a translation-invariant input. A bounded test with fixed support meets a collar only on an $O(L^{-1})$ fraction of positions, so its expectation differs from (8) by $O(\|A\|/L)$. The same estimate on each local test core supplies the bounded limiting UCP map. Thus

$$
F_+(\omega)=\omega\circ\Phi_+,\qquad
F_+(\mathcal T_k)\subseteq\mathcal T_{k+1},
\tag{14}
$$

with the analogous inverse-oriented map $F_-$. Compact-time filters remain valid because (10) intertwines the massless dynamics and the reclosure preserves the local core away from its collars. The finite propagation statement in tangent-local-core.md controls the enlarged support of such a filtered test.

At fixed physical mass band $Q$, truncate the two Schwartz-smoothed field legs to a fixed proper interval. The norm error is bounded uniformly in the gauge connection by the CAR estimate in tangent-local-core.md. The truncated mass test is left odd, so (8) kills it exactly. Remove the interval truncation after the large-circle limit. Then use the uniform physical-source convergence on both $\omega$ and $F_\pm\omega$, which are now known to lie in the tangent class. This proves the actual Ward statement

$$
\boxed{\quad
\mathfrak m(F_\pm\omega)=0,\qquad
\mathfrak m(F_\tau\omega)=-\mathfrak m(\omega),
\quad \omega\in\mathcal T,
\quad}
\tag{15}
$$

where $F_\tau$ is the genuine neutral left-chiral symmetry. The common scalar derivative $b(g)$ of the Hamiltonian subtraction is separate from $\mathfrak m$ and cancels in tensions.

The limiting maps obey the local fusion identities of charged-defect-map.md:

$$
F_+^2=F_-,\qquad F_-^2=F_+,\qquad
F_+F_-=\frac{I+F_\tau}{2},\qquad
F_\tau F_\pm=F_\pm F_\tau=F_\pm.
\tag{16}
$$

These identities hold for the limiting affine maps. They are not imposed on the finite-circle channels containing sewing collars. Their center phases agree on both sides, and (8) proves them on local fields; continuity and compact spacetime filtering extend them to the test algebra.

## The resulting phase orbit

The unique spatial ergodic decomposition from tangent-ground.md now gives actual Markov kernels $P=K_+$ and $\tau=K_\tau$ on the ergodic tangent states. The construction above supplies the physical hypotheses previously left conditional in defect-kernel.md at SU(3). Their Haar average is

$$
E_H=\frac{I+\tau+2P+2P^2}{6}
=\frac{E_\tau+P+P^2}{3},
\qquad E_\tau=\frac{I+\tau}{2}.
$$

Every canonical Haar orbit has at most six points. There is a sharper complete description. Since $\tau$ is an involutive automorphism, its orbits have one or two points. On their quotient, $P^3=E_\tau$ becomes $P^3=I$, and its inverse $P^2$ is positive. A stochastic map with a stochastic inverse is a permutation. The charge-one condition makes its cycles have length three. The support of $E_H$ is precisely one such cycle, so each full defect orbit contains exactly one $\tau$-orbit in each flux sector.

Consequently

$$
\boxed{\quad
n_{\mathcal O,k}\in\{1,2\},\qquad
|\mathcal O|=n_{\mathcal O,0}+n_{\mathcal O,1}+n_{\mathcal O,2}.
\quad}
\tag{17}
$$

The kernel $P$ sends each point uniformly to the next sector's $\tau$-orbit. Uniformity follows from $P\tau=P$; the source-row equality follows from $\tau P=P$. Each point in sector $k$ has Haar weight $1/(3n_{\mathcal O,k})$. This proves the description without assuming a finite total number of phases.

Equation (15) makes the physical mass value zero on a singleton and gives opposite values $\pm a_{\mathcal O,k}$ on a pair, with $a_{\mathcal O,k}\geq0$. Put $a_{\mathcal O,k}=0$ for a singleton and

$$
A_k=\sup_{\mathcal O}a_{\mathcal O,k}.
$$

The tangent mass functional is uniformly bounded, so these numbers are finite. Its attained sector minima and (15) give

$$
\boxed{\quad
\min_{\mathcal T_k}\mathfrak m=-A_k,\qquad
\alpha_{3,k}=\frac{A_0-A_k}{g}.
\quad}
\tag{18}
$$

Charge conjugation gives $A_1=A_2$, and the established sector ordering gives $A_0\geq A_1$. The strictly positive linear coefficient required by the conjecture is therefore precisely the unresolved inequality $A_0>A_1$; that inequality would also imply strictly positive tension for all sufficiently small positive masses. If $A_0=A_1$, a positive higher-order tension is still possible.

The reduced kernel equations allow all triples $(n_0,n_1,n_2)\in\{1,2\}^3$ and do not relate the three nonzero amplitudes. A canonical four-point orbit of type $(2,1,1)$ with $a_{\mathcal O,0}>0$ would contribute the expected neutral splitting, but competing orbits can still increase $A_1=A_2$. Full fermionic junction data or a dynamical bound may restrict which reduced actions occur; no such restriction is inferred from the UCP map alone. The constructed charged gauge map thus closes the SU(3) tangent action and mass Ward identity, while leaving its nonzero tension coefficient open.
