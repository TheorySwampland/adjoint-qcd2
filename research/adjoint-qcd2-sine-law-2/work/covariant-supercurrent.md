# Covariant supercurrent trial and its Ward remainder

Date: 2026-10-29. Status: an admissible bounded family of center-odd trials built from the actual massless current ground, an exact positive energy decomposition, and a finite-band mass Ward identity. The difference between the symmetric and antisymmetric supercurrent trial energies cancels every noncommuting rotor and current remainder; its formal unregularized value is the full favorable mass Gram form times the radial coefficient. The bounded version and its positive lower limit are established without assuming energy convergence of the unbounded insertion. No thermal approximation or omitted current leakage is used. A subextensive trial-energy bound and an extensive mass sign reversal remain unproved.

## Covariant algebra

Use the SU(2) physical normalization of root-coercivity.md. Write

$$
Q_z=G_0-zF_0^3,\qquad
h_z=Q_z^2=L_0-zJ_0^3+\frac{z^2}{2}-\frac1{16}.
$$

The free cubic-field contractions give the exact identities

$$
[J_n^-,Q_z]=(n-z)F_n^-,
\quad [J_n^+,Q_z]=(n+z)F_n^+,
\quad [J_n^3,Q_z]=nF_n^3,
\tag{1}
$$

$$
\{Q_z,F_n^a\}=J_n^a-z\delta^{a3}\delta_{n0}.
\tag{2}
$$

Equation (1) contains the covariant momentum, including its holonomy shift. This is the cancellation needed at a soft root wall. The center transition obeys $SQ_{1-z}S^\dagger=-Q_z$.

The $-zF_0^3$ term cannot be omitted. It is the reduced covariant correction to the cubic field; the nonzero electric contact term in [Klebanov–Pufu–Søgaard–Witten, equations (2.43) and (A.21)](https://arxiv.org/html/2507.17138v2) shows independently why the bare cubic insertion is not a massless conserved charge. The supersymmetric conserved completion in that paper is at nonzero mass and is not used here.

## Bounded physical trials

Let $X(z)$ be the normalized faithful current ground. Translation invariance and residual Cartan Gauss law give

$$
[L_0,X(z)]=[J_0^3,X(z)]=0,\qquad [h_z,X(z)]=0.
\tag{3}
$$

They do not imply $[Q_z,X(z)]=0$. Define, for $\epsilon>0$,

$$
S_{\epsilon,z}=Q_ze^{-\epsilon Q_z^2},\qquad
Y_\epsilon=S_{\epsilon,z}X(z),\qquad
N_\epsilon=\int J\,\operatorname{Tr}(X^2S_\epsilon^2).
\tag{4}
$$

This is a bounded center-odd operator family. Its derivative in $z$ is bounded: $Q'_z=-F_0^3$ is bounded, and the smooth function $s\mapsto se^{-\epsilon s^2}$ is operator Lipschitz. The same functional calculus applied to (1) gives

$$
[J_\nu,S_\epsilon]=p_\nu R_{\nu,\epsilon},
\tag{5}
$$

where $R_{\nu,\epsilon}$ is the divided-difference operator applied to the bounded fermion $F_\nu$. For each fixed $\epsilon$, its norm is bounded uniformly as a soft covariant momentum $p_\nu$ tends to zero.

Thus $S_\epsilon$ preserves the radial domain and every soft-charge domain:
$(J_\nu/p_\nu)S_\epsilon=S_\epsilon(J_\nu/p_\nu)+R_{\nu,\epsilon}$.
It also commutes with the free grade and Cartan charge. The hard-current relative-form estimate then places $Y_\epsilon$ in the full inherited form domain. Its gauge and center transitions are exact. After normalization it is a genuine current-center-odd trial, with the multiplicity factor held fixed.

The unregularized norm is finite,

$$
N=\int J\,\operatorname{Tr}(X^2h_z)<\infty,
\qquad N_\epsilon\longrightarrow N,
\qquad Y_\epsilon\longrightarrow Q_zX
$$

in Hilbert-space norm. Energy convergence does not follow: it would require additional mixed energy moments. The bounded family (4) avoids assuming them.

## Full energy commutator

Write $\mathsf L_A Z=AZ$, $\mathsf C_\nu Z=[J_\nu,Z]$, and

$$
D_\nu=\tfrac12(\mathsf C_\nu^\dagger\mathsf C_\nu+
\mathsf C_\nu\mathsf C_\nu^\dagger).
$$

Use a nonduplicated set of adjoint current pairs, with the actual electric coefficient $w_\nu=\gamma_\nu/p_\nu^2$. This includes the root pairs $p_n=n-z$ and the nonzero Cartan pairs. From (5),

$$
[D_\nu,\mathsf L_{S_\epsilon}]
=\frac{p_\nu}{2}
\left(
\{\mathsf C_\nu^\dagger,\mathsf L_{R_{\nu,\epsilon}}\}
-\{\mathsf C_\nu,\mathsf L_{R_{\nu,\epsilon}^\dagger}\}
\right).
\tag{6}
$$

For the unregularized core expression, $R_{\nu,0}=F_\nu$. One power of the Coulomb denominator cancels, but the remaining current–fermion operator is not zero.

Let $\kappa_L=g^2L/(8\pi^2)$ and $b(z)=J'(z)/J(z)$. The radial commutator is

$$
[H_{\mathrm{rad}},\mathsf L_{S_\epsilon}]
=-\kappa_L\mathsf L_{S_\epsilon''+bS_\epsilon'}
-2\kappa_L\mathsf L_{S_\epsilon'}\partial_z.
\tag{7}
$$

For $S_0=Q_z$, this becomes $\kappa_L\mathsf L_{F_0^3}(2\partial_z+b)$. The free term is $(2\pi/L)\{h_z,\cdot\}$ and commutes with left multiplication by $S_\epsilon$. Scalar subtractions and the Cartan normal-ordering drift commute as well.

Consequently the normalized excess energy is exactly

$$
\boxed{
\mathcal E_\epsilon
=\frac{\operatorname{Re}
\langle S_\epsilon X,[H_{\mathrm{cur}},\mathsf L_{S_\epsilon}]X\rangle}
{N_\epsilon},
}
\tag{8}
$$

with the commutator given by (6)–(7), summed with the inherited coefficients. Derive (8) first with a finite current set and interior core, then use the combined renormalized form. The individual terms of its infinite sum are not asserted to converge absolutely.

The rotor term is essential. For example, the unregularized double commutator contains

$$
[Q_z,[H_{\mathrm{rad}},Q_z]]
=\kappa_L[Q_z,F_0^3](2\partial_z+b)+\kappa_LI.
\tag{9}
$$

It is not merely the positive last term. Equation (8) retains both this noncommuting ground-field derivative and the root-current leakage.

## Finite-band mass Ward identity

Take a finite Hermitian real-mode family $F_i$ representing a paired physical mass band, with nonnegative weights $w_i$. For any Hermitian $Q$, put $J_i^{(Q)}=\{Q,F_i\}$ and

$$
m_R(Z)=\sum_iw_i\operatorname{Tr}(Z^\dagger F_iZF_i),
$$

$$
j_R=\sum_iw_i\operatorname{Tr}(XJ_i^{(Q)}XJ_i^{(Q)}),
\quad
W_R=\sum_iw_i\operatorname{ReTr}(XQ^2F_iXF_i),
$$

$$
D_R=\sum_iw_i\operatorname{Tr}
\left([Q,X](F_iXJ_i^{(Q)}-J_i^{(Q)}XF_i)\right).
$$

The holonomy integral is included in each trace. Expanding $F_iQ=J_i^{(Q)}-QF_i$ gives

$$
\boxed{\quad m_R(QX)=-W_R+\frac12j_R+\frac12D_R.\quad}
\tag{10}
$$

This holds with $Q=S_\epsilon$, where all quantities are bounded-band expressions. With $Q=Q_z$, (2) identifies $J_i^{(Q)}$ with the covariant current, including the zero-mode subtraction.

By (3), $X$ commutes with $Q_z^2$ and with $S_\epsilon^2$, so $W_R\geq0$. However, the remainder $D_R$ need not vanish. On the faithful finite core define

$$
d_R=\sum_iw_i
\|X^{-1/2}[Q,X]F_iX^{1/2}\|_2^2.
$$

Cauchy–Schwarz gives

$$
|D_R|\leq2\sqrt{j_Rd_R}.
\tag{11}
$$

Thus (10) is a quantitative sign-reversal test with an explicit modular remainder. For $N_Q=\|QX\|_2^2$, its normalized form is

$$
m_R(QX/\sqrt{N_Q})+m_R(X)
=\frac{j_R+D_R}{2N_Q}
-\left(\frac{W_R}{N_Q}-m_R(X)\right).
\tag{12}
$$

There is no assumption that the supercurrent commutes with the ground. In fact
$\|[Q_z,X]\|_2^2=2(N-a_Q)$, with
$a_Q=\operatorname{Tr}(XQ_zXQ_z)\geq0$.

Keep (10) combined before increasing the band. The existing energy estimate does not prove separate convergence of the unweighted current Gram $j_R$, the energy-weighted Gram $W_R$, or $d_R$. Finiteness of the ground mass Gram alone is insufficient.

## Positive energy decomposition

There is a useful cancellation in the full energy calculation which is not visible in the single left-insertion commutator (8). It isolates its remaining difficulty in a positive ground-commutator energy.

Write $q_L(Z)=\langle Z,(H_{\mathrm{cur}}-E_L)Z\rangle$ for the closed nonnegative relative form and, for a bounded mode operator or field, put

$$
a_X(A)=\int_0^1J(z)\,\operatorname{Tr}(XA^\dagger XA)\,dz
=\int_0^1J(z)\,\|X^{1/2}AX^{1/2}\|_2^2\,dz.
$$

Take $S=S_{\epsilon,z}$ and define

$$
Y_+=\frac{SX+XS}{2},\qquad
Y_-=\frac{SX-XS}{2},\qquad
e_\pm=q_L(Y_\pm).
\tag{13}
$$

Both are admissible center-odd sections. The current Hamiltonian preserves matrix adjoints, so the Hermitian and anti-Hermitian parts have no real cross term. Consequently

$$
q_L(SX)=e_++e_-,\qquad
q_L([S,X])=4e_-.
\tag{14}
$$

Let $A_\pm=(\mathsf L_S\pm\mathsf R_S)/2$, where $\mathsf R_S Z=ZS$. The ground equation gives $e_\pm=\tfrac12\langle X,[A_\pm,[H_{\mathrm{cur}},A_\pm]]X\rangle$. Because left and right multiplication commute,

$$
e_+-e_-
=\frac12\langle X,[\mathsf L_S,[H_{\mathrm{cur}},\mathsf R_S]]X\rangle.
\tag{15}
$$

The free operator, Cartan drift and scalar subtraction commute with both multiplications. The rotor contributes $2\kappa_L\mathsf L_{S'}\mathsf R_{S'}$ inside the expectation in (15): its terms containing $S''$, $bS'$ and a ground-field derivative cancel in this mixed double commutator. For $A_\nu=[J_\nu,S]$, the current pair gives the exact identity

$$
[\mathsf L_S,[D_\nu,\mathsf R_S]]
=\mathsf L_{A_\nu^\dagger}\mathsf R_{A_\nu}
+\mathsf L_{A_\nu}\mathsf R_{A_\nu^\dagger}.
$$

This retains both adjoint current channels. Thus

$$
\boxed{
\begin{split}
\mathcal D_X(S):=e_+-e_-
&=\kappa_La_X(S')
+\frac12\sum_\nu w_\nu
\bigl[a_X([J_\nu,S])+a_X([J_\nu^\dagger,S])\bigr]\geq0,\\
q_L(SX)&=\mathcal D_X(S)+\frac12q_L([S,X]).
\end{split}
}
\tag{16}
$$

This is a ground-relative identity, not an estimate obtained by discarding the single-insertion leakage. Every such term is retained in the second nonnegative term of (16). The calculation first uses a finite current set and interior smooth fields; the complete closed-form limit is then taken. The positive series on the first line converges because the two bounded trial forms on its left are finite. Raw electric vacuum norms are never separated.

The trial norms are also explicit. With $N_S=\operatorname{Tr}(X^2S^2)$ and $a_S=a_X(S)$, including the holonomy integral,

$$
\|Y_+\|^2=\frac{N_S+a_S}{2},\qquad
\|Y_-\|^2=\frac{N_S-a_S}{2},\qquad 0\leq a_S\leq N_S.
\tag{17}
$$

In particular the symmetric trial has at least half the left-insertion norm. Its energy still contains the actual commutator defect; (17) supplies no bound for that energy.

## The complete mass Gram in the Ward term

Use the physical current normalization of root-coercivity.md. For one root orientation $J_n^-$, $n\in\mathbb Z$, the symmetric pair coefficient is $2\kappa_L/(n-z)^2$; for the Cartan pairs $J_n^3$, $n>0$, it is $2\kappa_L/n^2$. These coefficients reproduce that note's root conductance. Define the CAR-normalized fermion Gram

$$
\mathcal M_L(X)=a_X(F_0^3)
+2\sum_{n>0}a_X(F_n^3)
+2\sum_{n\in\mathbb Z}a_X(F_n^-).
\tag{18}
$$

The equalities $a_X(A)=a_X(A^\dagger)$ pair the opposite Fourier and root channels in this expression. It is the complete mass Gram, not a neutral-mode compression. In the mass-matrix.md normalization, $Y=\sqrt2F$ at SU(2), so $K=2\mathcal M_L(X)$ and the favorable multiplicity state has scalar-free mass expectation $-\mathcal M_L(X)$. In particular (18) is finite and strictly positive at every fixed circumference by the established physical-band source limit.

Substituting the unregularized relations $Q_z'=-F_0^3$ and $[J_\nu,Q_z]=p_\nu F_\nu$ into the positive right side of (16) yields

$$
\mathcal D_X(Q_z)=\kappa_L\mathcal M_L(X).
\tag{19}
$$

The rotor supplies exactly the missing neutral zero mode. The nonzero Cartan and all root terms lose their inverse-square denominators through the covariant momentum in (1). There is therefore no soft-pole remainder in (19), and no unaccounted anomaly term: the covariant correction in $Q_z$ and the rotor term are both necessary for this complete expression.

Equation (19) defines the finite positive commutator-Gram expression. It does not by itself assert $Q_zX$ lies in the physical energy-form domain. There is nevertheless an unconditional limiting consequence for the admissible bounded trials. The functions $s\mapsto se^{-\epsilon s^2}$ have uniformly bounded operator-Lipschitz constants. Their divided differences converge strongly to one on every fixed spectral core. Hence $S_\epsilon'\to-F_0^3$ and $R_{\nu,\epsilon}\to F_\nu$ strongly, with uniform bounds, for every fixed mode. The same is true for their adjoints. Since $X^{1/2}$ is in the fourth Schatten class, each corresponding weighted Hilbert–Schmidt Gram converges. Dominated integration handles the holonomy variable.

Keep a finite set of current modes, pass to $\epsilon\downarrow0$, and then enlarge the set. Positivity gives

$$
\boxed{
\liminf_{\epsilon\downarrow0}\mathcal D_X(S_\epsilon)
\geq\kappa_L\mathcal M_L(X),\qquad
\liminf_{\epsilon\downarrow0}q_L(S_\epsilon X)
\geq\kappa_L\mathcal M_L(X).
}
\tag{20}
$$

No uniform estimate for the sum of the regularized high-mode Grams was used. If the products also converge in the physical form norm and those Gram tails are uniformly integrable, (16) extends to the sharper identity

$$
q_L(Q_zX)=\kappa_L\mathcal M_L(X)
+\frac12q_L([Q_z,X]).
\tag{21}
$$

These are additional convergence hypotheses, not consequences of $\mathcal M_L(X)<\infty$. Without them, (16) and (20) are the established statements. In particular one cannot obtain an upper trial-energy bound by setting the commutator term in (21) to zero.

The already available physical-scale stability estimate gives a useful normalization bound. At $m=0$, the fixed-$g$ reference excitation energy has ground expectation at most $Cg^2L$. Its comparison with the covariant free form costs another $Cg^2L$, and the latter has expectation $(4\pi/L)N$ in the present SU(2) convention. Therefore

$$
0<N\leq C(gL)^2,\qquad L\geq g^{-1}.
\tag{22}
$$

Here positivity follows because the kernel of $h_z$ occurs only at the isolated center-fixed holonomy; a normalized radial section cannot be supported there. Since $N_\epsilon\to N$, (20) and (22) imply

$$
\liminf_{\epsilon\downarrow0}
\frac{q_L(S_\epsilon X)}{N_\epsilon}
\geq\frac{\kappa_L\mathcal M_L(X)}{N}
\geq c\,\frac{\mathcal M_L(X)}L.
\tag{23}
$$

Thus a nonzero bulk mass density would impose a nonzero energy cost on this normalized supercurrent family. The estimate is one-sided and does not prove that density is nonzero. A fixed positive excitation cost is also compatible with the tangent requirement $q_L/L\to0$; (23) is not an extensive center barrier.

## What remains quantitative

Equations (4) and (16) provide admissible charged trials and a positive decomposition of their actual energy cost. The Ward term limits from below to $\kappa_L\mathcal M_L(X)$, while the remaining cost is the physical relative energy of the ground commutator. Equations (10)–(12) independently give their mass response without discarding the modular remainder. The same failure of $Q_z$ to commute with the actual ground enters both calculations.

No available estimate yet makes (16) subextensive after division by $N_\epsilon$, bounds the three normalized terms in (12), or permits $\epsilon\downarrow0$ in energy. Even a normalized $O(g^2L)$ trial bound would not establish a tangent state, whose excess must be $o(L)$. Conversely, a sign reversal would be compatible with confinement rather than a counterexample.

The positive decomposition replaces the separate signed-current and rotor estimates by a sharper target: control $q_L([S_\epsilon,X])/N_\epsilon$ and the regularized Gram tails. A lower bound for the extensive mass Gram remains separate. This is a ground-relative energy–mass Ward identity, not a conserved massless supercharge or a completed bulk estimate.

A different bounded packet construction in [local-cubic-trial.md](local-cubic-trial.md) does give an $O(g)$ current-center-odd excitation and a tangent sequence with reversed current mass density. It uses local time smoothing and fixed-block compactness, rather than an energy-domain assertion for $Q_zX$. Its finite-rank CAR reflection also explains the mass loss of that cheap current-center trial. It does not bound the commutator term in (16).

