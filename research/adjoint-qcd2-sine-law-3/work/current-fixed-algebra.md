# A fixed current and its bounded algebra

Date: 2026-11-15. Status: a new fixed-algebra theorem using the all-angle finite mixing-slope theorem of [current-jensen-support.md](current-jensen-support.md). For a faithful state-preserving normal UCP map, a fixed symmetric current vector and the finite slope bound force the actual current unitaries to be fixed. The Jones basic construction converts the fixed-point algebra into a state-support question without choosing a self-adjoint extension of a symmetric restriction. Applied to the tangent joining maps, it gives oriented bounded current-word and physical Haar comparisons. At the dimension-one boundary, the even CAR/current identity makes both modulus comparisons valid and gives the quantitative bound (22). The derivation awaits independent review. It does not identify a charged polar intertwiner as internal or prove strict charged tension and sine equality at higher rank.

## The fixed-algebra theorem

Let $\varphi$ be a faithful normal state on a von Neumann algebra $M$, and let $\Theta:M\to M$ be normal, unital, completely positive, and $\varphi$-preserving. Assume its symmetric $L^2$ implementation $\widehat\Theta$ is a contraction. Let $S=S^*$ be affiliated with $M$, with

$$
\varphi(S^2)<\infty,\qquad
\widehat\Theta\,\iota_\varphi(S)=\iota_\varphi(S),
\qquad
\iota_\varphi(S)=h_\varphi^{1/4}S h_\varphi^{1/4}.
\tag{1}
$$

For $U_s=e^{isS}$ put $\varphi_s=\varphi\circ\operatorname{Ad}U_s^*$. Suppose the actual Wigner–Yanase current energy obeys

$$
0\leq D_{\varphi,S}(s,t)
:=\mathcal E_S(\varphi)
-\mathcal E_S((1-t)\varphi+t\varphi_s)
\leq C(s)t+o_s(t),
\tag{2}
$$

with $C$ locally bounded in $s$. Then

$$
\boxed{\qquad
\Theta(e^{isS})=e^{isS}\qquad(s\in\mathbb R).
\qquad}
\tag{3}
$$

Consequently every bounded Borel function of the specified self-adjoint $S$ is fixed. If (1)–(2) hold for a family of currents, the normal map fixes their generated von Neumann algebra pointwise. Each of its elements belongs to the multiplicative domain of $\Theta$.

The symmetric implementation in the application is a self-adjoint contraction; positivity of that implementation is unnecessary for this theorem once the fixed-vector statement (1) is known.

## The bounded fixed algebra and its projection

Let

$$
N=\{a\in M:\Theta(a)=a\}.
\tag{4}
$$

This is a von Neumann algebra. Indeed, for a bounded fixed element $a$, Schwarz and state preservation give

$$
\Theta(a^*a)-a^*a\geq0,\qquad
\varphi(\Theta(a^*a)-a^*a)=0.
$$

Faithfulness makes the difference zero, and likewise for $aa^*$. Thus every bounded fixed element is in the multiplicative domain; products of fixed elements are fixed.

The Cesàro averages of $\Theta$ give the normal $\varphi$-preserving conditional expectation $E:M\to N$. This fixed-point expectation is also stated in [Gohm–Haag–Kümmerer, Theorem 5.3](https://arxiv.org/abs/1605.00315). Its normality can be seen directly from faithfulness and preservation of $\varphi$: a positive gap between $E(\sup a_i)$ and $\sup E(a_i)$ for an increasing bounded net would have zero faithful state value. The mean-ergodic theorem on symmetric $L^2$ gives

$$
\widehat E\,\iota_\varphi(S)=\iota_\varphi(S).
\tag{5}
$$

The expectation makes $N$ invariant under the modular group of $\varphi$, by [Takesaki's conditional-expectation theorem](https://doi.org/10.1016/0022-1236(72)90004-3). Therefore the standard $L^2(N,\varphi|_N)$ space embeds isometrically in $L^2(M,\varphi)$, and its orthogonal projection $e_N$ is simultaneously the GNS and symmetric implementation of $E$.

Put $M_1=\langle M,e_N\rangle$ in this standard representation. The basic relations are

$$
e_N a e_N=E(a)e_N,
\qquad
e_N M_1e_N=Ne_N,
\qquad
N=\{a\in M:[a,e_N]=0\}.
\tag{6}
$$

No finite-index hypothesis is needed. The corner relation follows by compressing words in $M$ and $e_N$ and repeatedly applying the first identity. The map $n\mapsto ne_N$ is faithful because $e_N\xi_\varphi=\xi_\varphi$ and $\xi_\varphi$ separates $M$. If $a$ commutes with $e_N$, then $a\xi_\varphi=E(a)\xi_\varphi$, giving the last relation in (6).

## A normal state supported on the Jones projection

Transport the faithful state $\varphi|_N$ to the corner $Ne_N=e_NM_1e_N$, and extend it by compression to a normal state $\vartheta$ on $M_1$:

$$
\vartheta(x)=\varphi|_N\!\left((n\mapsto ne_N)^{-1}(e_Nxe_N)\right).
\tag{7}
$$

It has

$$
\boxed{\qquad
s(\vartheta)=e_N,\qquad \vartheta|_M=\varphi.
\qquad}
\tag{8}
$$

The first equality uses faithfulness of the corner state. The second uses $e_Nae_N=E(a)e_N$ and $\varphi E=\varphi$.

For bounded $a,b\in M$, the canonical pairing of this nonfaithful state only sees their $e_N$ compressions. Modular compatibility of the $N$ inclusion then gives

$$
\begin{aligned}
q_\vartheta(a,b)
&=q_{\varphi|_N}(E(a),E(b))\\
&=\langle\widehat E\,\iota_\varphi(a),
\widehat E\,\iota_\varphi(b)\rangle.
\end{aligned}
\tag{9}
$$

Regard the same specified self-adjoint $S$ as affiliated with $M_1$. Its moment is finite because its spectral projections lie in $M$ and $\vartheta|_M=\varphi$. For bounded spectral truncations $S_n$, equation (9) applies directly. The second moment gives $\iota_\varphi(S_n)\to\iota_\varphi(S)$ and the corresponding convergence for $\vartheta$. Equations (5) and (9) therefore yield

$$
q_\vartheta(S,S)=\|\widehat E\,\iota_\varphi(S)\|^2
=q_\varphi(S,S),
\qquad
\mathcal E_S(\vartheta)=\mathcal E_S(\varphi).
\tag{10}
$$

This uses the ambient self-adjoint operator throughout. It does not divide a symmetric vector by the density or identify a Dirichlet restriction with its ambient closure.

## The full slope transfers to the larger algebra

Define $\vartheta_s=\vartheta\circ\operatorname{Ad}U_s^*$ on $M_1$. Its restriction to $M$ is $\varphi_s$. Hence the affine mixture $\vartheta_{t,s}=(1-t)\vartheta+t\vartheta_s$ restricts to $\varphi_{t,s}=(1-t)\varphi+t\varphi_s$.

Standard-form affinity increases under restriction. Apply that comparison to the pair consisting of either mixture and its conjugate by $e^{iuS}\in M$, and expand at $u=0$. Finite $S^2$ moments justify the expansion in the natural-vector Hilbert norm, including for nonfaithful $\vartheta_{t,s}$. It gives

$$
\mathcal E_S(\vartheta_{t,s})
\geq\mathcal E_S(\varphi_{t,s}).
\tag{11}
$$

Both original orbit energies are constant. Combining (10) and (11) proves the exact defect comparison

$$
\boxed{\qquad
0\leq D_{\vartheta,S}(s,t)
\leq D_{\varphi,S}(s,t).
\qquad}
\tag{12}
$$

Thus the auxiliary normal state $\vartheta$ has the same locally bounded finite-slope hypothesis (2). It need not be a physical tangent state: its only role is to convert the already proved physical slope into a mathematical support problem.

Apply the general [finite-slope support theorem](current-jensen-support.md#the-general-standard-form-theorem) to $\vartheta$ on $M_1$. Equations (8) and (12) give

$$
[e_N,U_s]=0\qquad(s\in\mathbb R).
\tag{13}
$$

By (6), $U_s\in N$. This proves (3). Bounded functional calculus and arbitrary finite current words now follow inside the bounded fixed-point algebra, where ordinary multiplicative-domain and normality arguments are valid.

The momentum/Dirichlet conditional-expectation example in [polar-current-canonicality.md](polar-current-canonicality.md#why-the-bounded-word-conclusion-is-still-separate) does not contradict this theorem. Its symmetric fixed vector alone is insufficient; if its faithful marginal satisfied the full locally bounded all-angle slope bound, (12)–(13) would force the interval projection to reduce translations, which it does not. The additional physical finite-slope bound excludes precisely that example's domain behavior.

## Positive tangent joining

For a positive tangent joining with marginal $\varphi$, [polar-current-canonicality.md](polar-current-canonicality.md) supplies its normal state-preserving joining map and the fixed symmetric current vector (1). Passing to the faithful marginal support corner is legitimate because [current-jensen-support.md](current-jensen-support.md) proves strong reduction by the actual current unitaries there. The same note supplies (2) for each full smooth packet.

The theorem therefore fixes every bounded current word under the joining map. The positive reflected joining map is KMS self-adjoint, so a fixed current word can be moved to the other side of its canonical pairing. With $C$ such a word and $B$ any bounded coefficient in the faithful corner, the joining satisfies

$$
\boxed{\qquad q_\omega(C,B)=q_\varphi(C,B).\qquad}
\tag{14}
$$

The analogous identity holds with the current word on the other leg. Equality extends normally to the represented von Neumann algebra generated by the current unitaries. No assumption that all bounded CAR coefficients are fixed is used.

## Charged tangent joining

Let $\chi$ be a charged tangent joining, with its two polar modulus marginals $\varphi_R$ and $\varphi_P$. Use their faithful support corners and the two normal KMS-adjoint joining maps

$$
F:M_P\to M_R,\qquad G:M_R\to M_P,
$$

$$
\chi(a,b)=q_{\varphi_R}(a,F(b))
=q_{\varphi_P}(G(a),b).
\tag{15}
$$

On $M_R\oplus M_P$ put

$$
\Phi=\tfrac12(\varphi_R\oplus\varphi_P),\qquad
\Theta(a,b)=(F(b),G(a)),\qquad
\mathbf S=(S_R,S_P).
\tag{16}
$$

This is a normal $\Phi$-preserving UCP map. Its symmetric implementation is self-adjoint and contractive. The established intrinsic polar equality fixes $\iota_\Phi(\mathbf S)$. Both marginal states are admitted canonical tangent lifts, so the finite-slope bound for $\Phi$ is the arithmetic mean of their bounds. The theorem gives

$$
F(e^{isS_P})=e^{isS_R},\qquad
G(e^{isS_R})=e^{isS_P}.
\tag{17}
$$

Apply this to each full current packet. The unitaries $(e^{isS_R},e^{isS_P})$ belong to the multiplicative domain of $\Theta$, so (17) extends to every common bounded word $C$ in them:

$$
F(C_P)=C_R,\qquad G(C_R)=C_P.
\tag{18}
$$

Substituting into (15), and then using (14) for the corresponding positive modulus joining, yields

$$
\boxed{\begin{aligned}
\chi(C_R,B)&=q_{\varphi_P}(C_P,B)=q_{\omega_P}(C_P,B),\\
\chi(A,C_P)&=q_{\varphi_R}(A,C_R)=q_{\omega_R}(A,C_R).
\end{aligned}}
\tag{19}
$$

Here $A$ and $B$ are arbitrary bounded coefficients on the indicated other leg; they need not be currents. Physical coefficients are compressed to the marginal supports, as required by the normal joining. The current compressions are their actual bounded unitary restrictions by strong support reduction.

The orientation in (19) is essential: a current word on the left compares the charged joining with its right modulus, whereas a current word on the right compares it with its left modulus. The first line cannot also be identified with $q_{\varphi_R}(C_R,B)$. Already at $C=1$, the unrestricted other-leg expectation is the right marginal, which need not equal the left marginal. Thus the two lines do not assert equality of the same one-sided Haar operation with both modulus joinings.

Equation (19) retains the two marginal corners and does not identify the charged polar map with a bounded operator internal to one coefficient algebra.

## The oriented physical Haar consequence

The [finite-transport theorem](polar-finite-transport.md), equations (3), (8), and (13), applies to the original charged tangent family without a primary-canonicality premise. It reduces an actual left-Haar-fixed kernel to bounded current coefficients on the left and arbitrary bounded coefficients on the right, after retaining and compensating the calibrated winding factor. Its fixed-block norm compactness permits the resulting bounded local current-loop and kernel completion. Only the first line of (19) is needed for that comparison; equality on all CAR pairs would be stronger than necessary.

Consequently the actual left physical Haar operation satisfies

$$
\boxed{\qquad
\omega_Z\widehat{\mathscr E}_L
=\omega_P\widehat{\mathscr E}_L.
\qquad}
\tag{20}
$$

The reflected construction gives
\(\omega_Z\widehat{\mathscr E}_R=\omega_R\widehat{\mathscr E}_R\).
The two operations have different chiral orientations. Their commutation and any joint-orbit conclusion require the actual mirrored gauge construction; neither is used in (20).

For an ergodic charged phase, (20) puts the right modulus's ergodic components in its left fusion orbit by the established Haar disintegration and positive self-atom argument. It does not put the left modulus there. The mass inequality averages both moduli, so this one-sided conclusion alone does not orient every left fusion orbit by its neutral minimum.

## The pointed even-algebra consequence

There is a stronger conclusion at the dimension-one boundary, where the locally normal even CAR net is exactly the current net. It uses (19) for every charged tangent family, without a zero charged-slope premise.

The reciprocal maps in (18) are inverse isometries on the symmetric vectors of the common bounded current algebra: each is contractive and their composition is the identity there. Polarization therefore gives

$$
q_{\varphi_P}(C_P,D_P)=q_{\varphi_R}(C_R,D_R)
\qquad(C,D\text{ bounded currents}).
\tag{21}
$$

Both modulus joinings are canonical on these pairs by (14). Thus the charged joining and both modulus joinings agree on every current-current test.

After the exact winding compensation of polar-finite-transport.md, a physical even left-Haar-fixed coefficient has a current-even left leg. Its right leg must consequently be even too; physical parity averaging annihilates the odd alternative. At this boundary the right even CAR leg is also current. All parallel and periodic current factors in the finite-transport proof retain that parity. Hence (21) supplies both modulus comparisons on the entire physical left-Haar range for every tangent family.

The phase-disintegration argument now puts both neutral modulus components in each charged phase's same left fusion orbit. The mass polar inequality therefore orients every such orbit by a neutral minimum. Its exact two-sector law is \(f|_{\mathcal O\cap X_k}=(-1)^k c_{\mathcal O}\), so \(c_{\mathcal O}\leq0\) and \(\beta_1\geq0\). With \(A=-\beta_0>0\) from [pointed-primary-return.md](pointed-primary-return.md) and the inherited sine upper envelope, this proves

$$
\boxed{\qquad
\frac{A}{g}\leq\alpha_{2,1}\leq\frac{2A}{g}.
\qquad}
\tag{22}
$$

This strengthens the zero-gap-only argument in polar-finite-transport.md; its former restriction on the quantitative lower bound is removed by the new all-state current theorem. It does not extend to higher rank, where the even CAR extension of the current net is nontrivial. The one-sided distinction following (20) remains necessary there.

## Boundary of the finite-extension continuation

Two exact operator observations delimit a subsequent higher-rank route. First, let \(E:A\to B\) be a faithful normal conditional expectation and \(\psi\) a normal state on \(B\). Then

$$
s_A(\psi E)=s_B(\psi).
\tag{23}
$$

Indeed, put \(q=s_B(\psi)\). The extended state has value one on \(q\), so its support is at most \(q\). If \(x\in qAq\) is positive and \(\psi(E(x))=0\), bimodularity puts \(E(x)\) in \(qBq\); faithfulness of \(\psi\) on that corner gives \(E(x)=0\), and faithfulness of \(E\) gives \(x=0\). Thus the extension is faithful on \(qAq\). If strong current reduction also applies, (23) makes \(q\) central in \(B\), but it need not be central in \(A\). Passing to an expectation-preserving state therefore does not itself return a primary field to that current component.

Second, current bimodularity need not localize a global map, even for an actual proper irreducible finite conformal extension \(B\subset F\). In its vacuum representation let \(e_B\) project onto \(\overline{B_{\mathrm{global}}\Omega}\). Finite branching makes this a nontrivial current-branch projection. It commutes with every global current, and hence

$$
e_B\in B(I^c)'\cap F_{\mathrm{global}},
\qquad e_B\notin F(I).
\tag{24}
$$

The second assertion follows from local irreducibility: otherwise \(e_B\in B(I)'\cap F(I)=\mathbb C\). Thus the proposed current-relative identity \(B(I^c)'\cap F_{\mathrm{global}}=F(I)\) already fails in this vacuum representation.

More concretely, \(U_t=\exp(it(1-e_B))\) gives globally normal current-bimodular automorphisms. For \(t\notin\pi\mathbb Z\), they do not preserve any local field algebra \(F(I)\). If they did, recurrence of this two-eigenvalue unitary would make the inclusion onto; vacuum preservation would then make \(U_t\) commute with the local modular conjugation \(J_I\). But \(e_B\) is also the vacuum expectation's local Jones projection, so \(J_Ie_BJ_I=e_B\), and anti-linearity gives \(J_IU_tJ_I=U_t^*\ne U_t\).

The branch projection commutes with the conformal Hamiltonian. A faithful density \(f(L_0)>0\), with sufficiently rapid spectral decay, is therefore preserved by these maps and can have every energy moment. A constant such family is trace-norm compact. This shows why local finite index, normal current bimodularity, and energy compactness do not alone put the joining map in the local physical-cup span. It is a conformal-extension obstruction, not a counterexample among the gauged tangent families: their electric infrared tightness and variational tangency have not been supplied for this construction. A higher-rank localization or primary-return argument must use additional actual dynamical information.
