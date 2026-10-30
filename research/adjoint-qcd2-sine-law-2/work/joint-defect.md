# Joint chiral defect action at SU(3)

Date: 2026-10-30. Status: the right-handed counterpart of the gauged cup acts on the physical tangent class and commutes with the left action. Their joint phase quotient is a transitive $\mathbb Z_3^2$ set of size three or nine; the corresponding phase orbit has three to six or nine to eighteen points. The joint conditional expectation has a direct positivity bound with constant $1/18$ on the parity-even algebra. An explicit joint-action, index and reflection-positive logical model still permits equal nonzero amplitudes in every flux. Moreover, full homogeneous fermionic junction data admit a grading-shift/direct-sum ambiguity unless additional physical vacuum identification or exhaustion is supplied. These results do not establish a positive SU(3) mass slope.

## The right source cup

Write the actual left local maps from [gauged-cup.md](gauged-cup.md) as

$$
\Phi_{L,+}=(\eta_L\otimes\mathrm{id})E_L,
\qquad
\Phi_{L,-}=(\eta_L^2\otimes\mathrm{id})E_L,
\qquad E_L=\frac{I+\tau_L}{2}.
\tag{1}
$$

Here $\eta_L$ is the current-fixing order-three triality of the even Spin(8) net, and $\tau_L$ is left fermion grading. The physical center charge of the plus-oriented source channel is $+1$.

Use the contragredient right modules and the conjugate current intertwiners $\overline U_j$ of the same construction. Define $\eta_R$ to be this mirrored triality orientation. In the fixed left-first tensor convention,

$$
\psi_L=\psi_L^{\mathrm{bare}}\otimes I,
\qquad
\psi_R=\Gamma_L\otimes\psi_R^{\mathrm{bare}},
$$

the right source Kraus operators can be written

$$
K_j^R=I_L\otimes\overline U_j\overline P_j.
\tag{2}
$$

They satisfy $\sum_j(K_j^R)^\dagger K_j^R=I$. They fix left-odd fields because they act trivially on the first factor. Every right-odd field sends the selected target summand into its orthogonal complement, so its compression vanishes. On the right-even net they implement $\eta_R$. Thus their source compression realizes

$$
\boxed{\quad
\Phi_{R,+}=(\mathrm{id}\otimes\eta_R)E_R,
\qquad
\Phi_{R,-}=(\mathrm{id}\otimes\eta_R^2)E_R,
\qquad E_R=\frac{I+\tau_R}{2}.
\quad}
\tag{3}
$$

The Klein convention matters. In a right-first tensor ordering the mirrored formula includes the left-parity correction, just as the left cup in gauged-cup.md includes a right-parity correction. Formula (2) already uses the left-first ordering, in which the physical right Klein factor $\Gamma_L$ is unchanged. Appending an extra left-parity factor there would incorrectly alter left-odd tests.

The current, free and Gauss intertwinings are the right-handed versions of the exact source form identity in gauged-cup.md. The maps are independent of holonomy and preserve the inherited radial and soft-charge domains. Their targets include mixed chiral spin structures. The ordinary-circle reclosure of [chiral-spin-sewing.md](chiral-spin-sewing.md) applies with the chirality roles interchanged, costs a bounded amount on the unconditional tangent family, and preserves the full long-core algebra. Consequently (3) acts on the actual tangent class, rather than merely on an abstract matter algebra.

The conjugate right loop action conjugates the one-chiral center phase. In this orientation,

$$
Z_{\mathrm{src}}K_j^R
=\omega^{-1}K_j^RZ_{\mathrm{in}},
\qquad \omega=e^{2\pi i/3}.
\tag{4}
$$

Every right plus branch has charge $-1$; the inverse right orientation has charge $+1$. This is the contragredient of the phase calculation in gauged-cup.md, with the same vector-gauge calibration. It is not an independent rephasing of a source spin sector.

Let $P$ and $Q$ denote the limiting state maps dual to $\Phi_{L,+}$ and $\Phi_{R,+}$. Then

$$
P(\mathcal T_k)\subseteq\mathcal T_{k+1},
\qquad
Q(\mathcal T_k)\subseteq\mathcal T_{k-1}.
\tag{5}
$$

Both maps kill the physical mass functional. The fixed-band local proof and the subsequent uniform source limit are exactly those of gauged-cup.md, now applied to the right-odd field for $Q$.

## The common parity and commuting action

The two local maps commute: their grading averages commute, and their triality automorphisms act on distinct even chiral factors. Possible Koszul phases in two source Kraus orderings cancel in the completely positive maps. The limiting identities therefore hold on the physical test algebra, although no exact commutation is imposed on finite-circle reclosure channels with collars.

All tangent states are parity invariant. Since total parity is $\gamma=\tau_L\tau_R$, the two chiral involutions give the same state map on this class. Equivalently, on the total-parity-even observable algebra, $\tau_L=\tau_R$. Denote the common involution by $\tau$, and let $E_\tau=(I+\tau)/2$. The joint relations are

$$
\boxed{
\begin{gathered}
PQ=QP,\qquad P^3=Q^3=E_\tau,\\
P\tau=\tau P=P,\qquad Q\tau=\tau Q=Q,\\
\mathfrak m(P\omega)=\mathfrak m(Q\omega)=0,
\qquad \mathfrak m(\tau\omega)=-\mathfrak m(\omega).
\end{gathered}}
\tag{6}
$$

The same description can be made with a right charge-$+1$ generator by replacing $Q$ with $Q^2$.

## Joint phase orbit

Use the unique spatial ergodic decomposition of the physical tangent states. The involution $\tau$ permutes these phases, with fibers of size one or two. On their quotient, $P$ and $Q$ descend to commuting permutations $p,q$ with

$$
p^3=q^3=I,
\qquad \deg p=1,\qquad\deg q=-1.
$$

Their inverses are positive because they are the squares of the same Markov maps. A positive stochastic inverse forces a permutation, as in gauged-cup.md.

A transitive joint quotient orbit is therefore

$$
\mathbb Z_3^2/H,
\qquad
H\subseteq\ker[(a,b)\mapsto a-b].
\tag{7}
$$

The inclusion is forced by the physical flux: a stabilizer element cannot change it. The kernel in (7) has order three, so $H$ has order one or three. Hence

$$
\boxed{\quad
|\mathcal O/\tau|=3\ \text{or}\ 9,
\qquad
|\mathcal O|\in\{3,4,5,6\}\ \text{or}\ \{9,10,\ldots,18\}.
\quad}
\tag{8}
$$

In the first case there is one $\tau$-fiber per flux; in the second there are three. The right action can therefore connect three of the earlier left orbits rather than reducing their number.

Let $n_y\in\{1,2\}$ be the size of a fiber over a quotient point $y$. The kernel $P$ sends every point over $y$ uniformly to the fiber over $py$; $Q$ does the same for $qy$. The identities involving $\tau$ force both the source-row equality and the uniform target distribution. Their compositions depend only on the target quotient point, so commutation imposes no equality among the $n_y$.

For $r=|\mathcal O/\tau|$, each phase over $y$ has joint Haar weight $1/(r n_y)$. A singleton has mass zero; a pair has values $\pm a_y$. The relations (6) alone impose no equality among the nonnegative amplitudes $a_y$.

## Joint conditional expectation

On the total-parity-even local algebra, the range of $E_\tau$ is the even-even chiral algebra. There $\eta_L$ and $\eta_R$ are commuting order-three automorphisms. The product of the two chiral Haar expectations is consequently

$$
\boxed{\quad
\mathcal E_{LR}
=\frac19\sum_{a,b=0}^{2}\eta_L^a\eta_R^bE_\tau.
\quad}
\tag{9}
$$

It is a conditional expectation onto the simultaneous fixed algebra. Indeed $E_\tau$ is an expectation, the remaining operation is a finite group average on its range, and elements of the final range pass through both averages on either side.

For every positive $A$, all summands in (9) are positive. Retaining the identity summand and then the identity term of $E_\tau$ gives the direct Pimsner–Popa bound

$$
\boxed{\quad
\mathcal E_{LR}(A)\geq\frac1{18}A.
\quad}
\tag{10}
$$

On the full CAR algebra the two grading averages are independent, giving the corresponding bound $1/36$. Restriction to total-even observables removes their redundant total-parity average. No assertion that (10) equals the minimal Jones index of every gauged representation is needed.

The hypergroup Haar barycenter is identified with a conditional expectation in [Bischoff–Del Vecchio–Giorgetti, Theorem 6.8](https://arxiv.org/html/2204.14105v2#S6). Equation (9) is also a direct derivation for the maps at hand. That identification does not classify interacting ground representations. In particular, (10) agrees with the possible eighteen-point orbit in (8) and does not exclude its charged pairs.

## A sharp joint-action and index model

The remaining freedom can be exhibited with exact maps and expectations. This model is a logical test of the derived constraints; it is not a construction of the gauge Hamiltonian or its fermionic junction algebra.

Take the finite phase set

$$
X=\mathbb Z_3^2\times\{+1,-1\},
\qquad k(i,j,s)=i-j,
$$

and work on $C(X)$. Define

$$
\begin{aligned}
(\tau f)(i,j,s)&=f(i,j,-s),\\
(Pf)(i,j,s)&=\frac12\sum_{t=\pm1}f(i+1,j,t),\\
(Qf)(i,j,s)&=\frac12\sum_{t=\pm1}f(i,j+1,t).
\end{aligned}
\tag{11}
$$

They are UCP maps and satisfy every relation in (6). With $Z(i,j,s)=\omega^{i-j}$, one has $PZ=\omega Z$ and $QZ=\omega^{-1}Z$. Their underlying triality automorphisms shift $i$ and $j$ independently.

For arbitrary

$$
a_0\geq a_1=a_2\geq0,
\qquad M(i,j,s)=s\,a_{i-j},
\tag{12}
$$

the exact mass identities are

$$
PM=QM=0,
\qquad \tau M=-M.
\tag{13}
$$

Every flux contains nonzero pairs when its amplitude is positive. The minima are $-a_k$, so the existing sector ordering holds, but $a_0=a_1=a_2>0$ is allowed.

The model also saturates the expectation bound. $E_\tau$ averages a two-point fiber, each chiral Haar expectation averages six points, and $\mathcal E_{LR}$ is the uniform expectation on all eighteen points. For the latter, the functions $\sqrt{18}\,1_{\{x\}}$ form a quasi-basis, giving index $18I$. The chiral and parity expectations similarly have indices $6I$ and $2I$. The finite basic construction and its Jones projection are positive. Thus even these exact index values do not remove the example.

Independent chiral-parity bookkeeping can be restored on $\mathbb Z_3^2\times\{\pm1\}^2$: $\tau_L,\tau_R$ flip their respective signs, total parity flips both, and $M=s_Ls_Ra_{i-j}$. Its total-even fixed algebra is precisely the eighteen-point model. This is bookkeeping of parity automorphisms, not an assertion of fermionic anticommutation in a commutative algebra.

The geometric exchange $(i,j,s)\mapsto(j,i,s)$ interchanges $P,Q$, reverses flux and preserves $M$ when $a_1=a_2$. Separately, put the same commutative algebra on every spatial interval and define the anti-linear physical reflection by pointwise complex conjugation. Every pure phase is spatially ergodic and obeys

$$
\omega_x((\Theta A)A)=|A(x)|^2\geq0,
\qquad \Theta Z=Z^\dagger.
\tag{14}
$$

This supplies phase-level RP as well as both joint actions. It lacks the local CAR and gauge dynamics, so it is not a counterexample to the research proposition. It proves that the commuting actions, index bounds and ordinary reflected Gram positivity do not logically imply $A_0>A_1$.

## What full junction data still cannot fix alone

There is a separate ambiguity that retains more than the reduced kernels. Suppose a phase category $\mathcal M=\bigoplus_{k\in\mathbb Z_3}\mathcal M_k$ has any proposed compatible left and right defect action, with its full associators, duality maps, fermionic junction spaces, q-type endomorphisms and trace. For $r\in\mathbb Z_3$, define a shifted module grading by

$$
\mathcal M^{(r)}_k=\mathcal M_{k-r}.
\tag{15}
$$

Keep every object, morphism and coherence map unchanged. If a defect has charge $q$, its action still obeys

$$
\deg_r(D\triangleright x)=q+\deg_r(x),
$$

and the same statement holds for the right action. Every homogeneous junction equation survives. Fermionic parities and q-type Clifford endomorphisms have not changed.

A module category has no distinguished tensor unit that forbids this operation. The unit of the defect category remains degree zero and continues to act identically. A chosen Q-system and its unit also remain unchanged. What would fix the shift is an additional identification of a particular physical phase with a canonical Q-system module and its calibrated neutral flux. That is a physical vacuum-matching statement. The distinction between defect and boundary-module data is described in [Komargodski et al., Appendix A.3](https://arxiv.org/html/2008.07567v2#A1.SS3).

Now form

$$
\widetilde{\mathcal M}
=\mathcal M^{(0)}\oplus\mathcal M^{(1)}\oplus\mathcal M^{(2)}.
\tag{16}
$$

All junction and trace data extend componentwise; the expectation bounds extend with the same constants. Retain the same mass functional on each copy. Its maximal sector amplitudes then obey

$$
\boxed{\quad
\widetilde A_k=\max_r A_{k-r}=\max_jA_j,
\qquad k=0,1,2.
\quad}
\tag{17}
$$

Thus even a future junction theorem forcing each indecomposable component to have the canonical $(2,1,1)$ pattern would not, by itself, exclude three shifted competing components whose nonzero pairs appear in all three flux sectors. Sector nonnegativity allows the equality in (17).

This construction is an algebraic completion, not a claim that those shifted modules occur as tangent states of the specified Hamiltonian. Its purpose is precise: homogeneous left/right junction identities alone cannot select a preferred absolute neutral amplitude without an additional physical identification, exhaustion, or dynamical selection premise. The conjectural identifications explicitly distinguished in [the source's Appendix G.2](https://arxiv.org/html/2008.07567v2#A7.SS2) cannot replace that premise.

## Reflection and the remaining dynamical requirement

The mirrored chiral cup should not be confused with the established anti-linear spatial RP operation. In [mass-reflection.md](mass-reflection.md), that operation acts on the real chiral components as $\Theta\psi_+(x)=\psi_+(-x)$ and $\Theta\psi_-(x)=-\psi_-(-x)$: it preserves the chiral labels. It does not by itself identify the right cup with an adjoint of the left kernel. The right construction above uses contragredient chiral modules and its own source/reclosure map.

Existing RP applies to bounded even physical observables. A cup Kraus operator instead changes source or spin Hilbert space. It is not such an observable. Applying RP directly to a fermionic cup or junction requires an RP extension to the corresponding defect-field algebra, with its actual source trace and spin signs. Even ordinary pointwise RP of all phases would not suffice by itself, as (14) shows.

The mass coefficient remains

$$
\alpha_{3,1}=\alpha_{3,2}=\frac{A_0-A_1}{g},
\qquad A_0\geq A_1.
\tag{18}
$$

The joint construction supplies no strict inequality. A completion must use the physical dynamics to exclude competing charged amplitude components, identify and exhaust the realized graded vacuum module, or produce a mass-channel estimate that compares their amplitudes. Additional fusion equations, the numerical index, and positivity of the already constructed conditional expectations leave the equality $A_0=A_1$ possible.
