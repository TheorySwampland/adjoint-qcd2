# Two-output sewing at physical zero mass

Date: 2026-10-29. Status: a physical two-output reconnection estimate, including its disjoint many-output version, in the fixed smooth reference at scale $g$. The construction preserves the joint algebra of the unchanged cores and controls the sum of output energies. It does not take a limit of constants obtained with a positive physical mass. The derivation uses the local absorption, current-form, and fixed-circle construction established in this unit and remains subject to later independent review.

## Two-output statement

Fix $N\geq2$ and $g>0$. Choose a collar width $\ell$ of order $g^{-1}$, with fixed smooth profiles and fixed flat margins, and an auxiliary circumference

$$
b=4\ell.
$$

Increase all fixed minimum-length constants if necessary to accommodate the enlarged comparison and encoding collars. Let a physical periodic source circle have circumference $L$ and revised sector $k$, and let an independent auxiliary physical periodic circle of circumference $b$ have the same sector. The auxiliary density $\sigma_{b,k}$ is fixed once; it may be a translation- and parity-averaged massless ground density.

For $R$ and $S=L+b-R$ above a fixed $R_0(N,g,\ell)$, there is a trace-preserving physical channel

$$
\Phi_{L,b;R,S}:
\mathcal H_{L,k}\otimes\mathcal H_{b,k}
\longrightarrow
\mathcal H_{R,k}\otimes\mathcal H_{S,k}
\tag{1}
$$

at the level of normal states. Both outputs are periodic and lie in the actual uncharged Gauss kernels. No color representation is discarded before its genuine source factor is absorbed.

For a translation-invariant, parity-even input density $\rho_L$ with

$$
\langle F_g+\mathcal P_g\rangle_{\rho_L}\leq C_0g^2L,
\tag{2}
$$

one has

$$
\boxed{\quad
\operatorname{Tr}\left[(H_{R,0}^{\mathrm{loc}}+H_{S,0}^{\mathrm{loc}})
\Phi_{L,b;R,S}(\rho_L\otimes\sigma_{b,k})\right]
\leq\operatorname{Tr}(H_{L,0}^{\mathrm{loc}}\rho_L)
+E_{*,k}^{\mathrm{loc}}(b)+C_{N,g,\ell,C_0}.
\quad}
\tag{3}
$$

The fixed auxiliary energy may be absorbed into the constant. The same local form estimate applies to arbitrary correlated input states when its right side retains the corresponding unconditional collar moment forms. Translation averaging is used only to bound those moments by a constant in (3).

The channel is the identity, under the prescribed arc identifications, on the joint algebra of gauge-invariant observables supported in the unchanged cores. Thus it preserves their correlations as well as their individual expectations. The part of the long input inherited by the $R$ output has a core of length $R-O(b)$; the fixed geometric offset is stated explicitly below.

## Fixed-gap coordinates at zero physical mass

Use the reference symbol

$$
b_g(p)=\frac{g^3}{p^2+g^2},\qquad
h_g^{\mathrm{ref}}(p)=p\sigma_3+b_g(p)\sigma_1,
\qquad
\epsilon_g(p)=\sqrt{p^2+b_g(p)^2}.
\tag{4}
$$

Its energy satisfies $\epsilon_g\geq c g$ and $\epsilon_g\geq|p|$. Its projection is smooth and has an analytic strip of width $c g$: after scaling $p=gz$, its possible branch points are the nonreal roots of $z^2(z^2+1)^2+1$. Its high-momentum mixing is $O(g^3/p^3)$. Hence its coordinate kernel has the standard local Cauchy singularity and exponentially decaying separated parts, with constants set by $g$.

The [fixed-reference massless estimate](soft-reference-occupied.md) supplies the local current, mixed-current, electric-average, physical-shift, and occupied-source bounds in these coordinates. Its useful additional estimate is

$$
\|b_g(D)1_I\|_1\leq C(g+g^2|I|),
\qquad
\|S_J^\dagger b_g(D)S_J-b_g(D)\|_1
\leq C(g+g^2|I|),
\tag{5}
$$

independent of the encoding size $J$. It follows directly from the exponential kernel of $b_g(D)$: its inside block has trace $O(g^2|I|)$ and its two inside/outside blocks have rank two and trace norm $O(g)$.

Thus the physical massless free form differs locally from the fixed-gap reference form by a controlled trace-class quadratic term. The physical Hamiltonian remains $H_0$ throughout. No positive physical mass is inserted, and no estimate with an uncontrolled $m^{-1}$ constant is specialized to $m=0$.

Uniform hybrid stability bounds $F_g$ and the positive low electric form $\mathcal P_g$ by $H_0+C_Ng^2L$. This proves (2) for massless ground states and, with a changed constant, for any family with bounded excess energy density.

## Four arcs and exact length accounting

Cut the long circle at two collars and call its intervening cores $I_1,I_2$, of lengths $r_1,r_2$. Cut the auxiliary circle at two aligned collars, with intervening cores $J_1,J_2$ of lengths $a_1,a_2$. Each collar has length $\ell$. Thus

$$
L=r_1+r_2+2\ell,
\qquad b=a_1+a_2+2\ell.
$$

Re-pair the arcs so that output 1 uses $I_1,J_2$ and output 2 uses $I_2,J_1$. The two rows of each collar rotation are retained as physical output fields. Therefore

$$
R=r_1+a_2+2\ell,
\qquad S=r_2+a_1+2\ell,
\qquad R+S=L+b.
\tag{6}
$$

For $a_1=a_2=\ell$, the chosen $b=4\ell$ gives

$$
r_1=R-3\ell,\qquad r_2=L-R+\ell.
$$

The large core $I_1$ is preserved exactly. Comparison collars may be enlarged by fixed flat-profile margins; this changes the size of the protected interior by another fixed amount, not the circumference identity (6).

At one collar the scalar rotation goes from the unmixed order to the swapped order; at the other it uses the inverse orientation. The two signs on the intervening swapped core agree. Hence each reconnected circle is periodic when both source circles are periodic. On the finite staggered regulator, all cuts and collars contain whole two-site cells and preserve the bond staggering.

## Haar bridge map

Choose residual gauge frames $A,B$ at the two long-circle cuts and $C,D$ at the auxiliary cuts. Write the oriented source arc holonomies as

$$
U_1:A\to B,\quad U_2:B\to A,
\qquad
V_1:C\to D,\quad V_2:D\to C.
$$

Add independent normalized constant Haar variables $X_A:A\to C$ and $X_B:B\to D$. A convenient output gauge-frame choice is

$$
\begin{array}{ll}
C_1=X_A^{-1}U_1X_B,&D_1=V_2,\\
C_2=X_AV_1X_B^{-1},&D_2=U_2,\\
Z_A=X_A,&Z_B=X_B.
\end{array}
\tag{7}
$$

The first output circle has arcs $C_1:C\to D$, $D_1:D\to C$; the second has $C_2:A\to B$, $D_2:B\to A$. The inverse is

$$
U_1=Z_AC_1Z_B^{-1},\quad
V_1=Z_A^{-1}C_2Z_B,\quad
U_2=D_2,\quad V_2=D_1.
\tag{8}
$$

Haar invariance proves exact unitarity of this coordinate change. Left and right multiplication by bridge matrices only parallel-transports the corresponding core electric generator; its Casimir is unchanged. In unreduced link coordinates, the new crossing links are the old cut links multiplied by $X_A^{\pm1},X_B^{\pm1}$. The lifted collar paths avoid every long core. Consequently the core electric forms and the core local gauge-invariant observable algebra intertwine exactly.

Every source arc has N-ality $k$. Multiplying either output arc in (7) by the center produces character $k$. Multiplying $Z_A$ by the center changes $U_1,V_1$ by opposite center factors, which cancel; the same holds for $Z_B$. Thus both output circles retain $k$, and both bridge environments are center neutral.

## Local CAR/color completion

In a local common color frame at a bridge $Z$, a useful explicit matrix is

$$
M_Z(\theta)
=\operatorname{diag}(\operatorname{Ad}Z^{-1},I)
\begin{pmatrix}cI&sI\\-sI&cI\end{pmatrix}
\operatorname{diag}(I,\operatorname{Ad}Z)
=\begin{pmatrix}
c\operatorname{Ad}Z^{-1}&sI\\
-sI&c\operatorname{Ad}Z
\end{pmatrix}.
\tag{9}
$$

Its rows belong to the two distinct output circles. At $\theta=0$ its diagonal transports cancel the bridge factors in the reconnected cut links. At $\theta=\pi/2$ it is the plain swap with one minus sign. The opposite collar uses the inverse profile and arc orientation. Short Wilson paths extend (9) through nontrivial internal collar links; no holonomy logarithm is used. In a partially tree-fixed description, a constant color frame on an intervening core is transported accordingly, but its spatial derivative is zero and its local gauge-invariant algebra is unchanged.

The resulting real one-particle map is orthogonal from the direct sum of the two output field spaces onto the direct sum of the two input spaces. Unlike the one-output construction, no complementary fermion circle is discarded: both rows are physical outputs, and (6) accounts for all modes. At finite cutoff the corresponding Clifford map is norm preserving. The common constant-Haar bridge factors have norm one, so the complete sewn density is normalized.

For neighboring sites in a collar, the diagonal copy blocks of $M_j^TM_{j+1}$ are $\cos(\theta_{j+1}-\theta_j)I$. Cross-copy bilinears have zero expectation in the product of the long input and the parity-even auxiliary. Hence the same exact kinetic estimate as in car-sewing.md gives a cost $C_N\int|\theta'|^2$ at physical mass zero. No Gaussian property or independence between different parts of the long input is needed.

## Four genuine endpoint sources

The output environment is now only $L^2(Z_A)\otimes L^2(Z_B)$. Its actions at the four output junctions are the left and right regular actions of the two bridges, with opposite Gauss signs. They are genuine commuting compact-group endpoint actions. Each bridge has equal left and right Casimir, and its Peter–Weyl representations have N-ality zero. There is no separately assigned representation of a smoothed current.

The exact source cancellation is local and independent of which output closes through a long or short core. For clarity, let $T$ be an infinitesimal left variation of one bridge. Differentiating (9) gives, in the input frame,

$$
M_Z^T\partial_T M_Z
=\begin{pmatrix}
-c^2T&-cs\,T\operatorname{Ad}Z\\
-cs\,\operatorname{Ad}Z^{-1}T&
 c^2\operatorname{Ad}Z^{-1}T\operatorname{Ad}Z
\end{pmatrix}.
\tag{10}
$$

With the finite Clifford lift, the source connection therefore has diagonal coefficient $f=c^2$ multiplying the relative source current, plus a mixed vector current with coefficient $cs$. The latter vanishes at the collar ends. The sign of the diagonal term is the one obtained from $i\Gamma(M)^\dagger\partial_T\Gamma(M)$; it is the opposite of the quadratic generator of (10).

At a cut with local coordinate directed from the unchanged side toward the rewired side, write the relative transported electric field as

$$
D(x;T)=E_1(x;T)-E_2(x;\operatorname{Ad}Z^{-1}T).
$$

Its Gauss derivative is the corresponding relative charge density. The raw bridge derivative from (8) is its endpoint value with the opposite sign to the boundary term of $Q(f)$. For a decreasing profile, for example, the exact finite identity is

$$
\begin{aligned}
J_Z(T)
&=D(0;T)+Q_1(fT)-Q_2(f\operatorname{Ad}Z^{-1}T)
+J_{\mathrm{mix}}(cs;T)\\
&=-\sum_j D_j(T)\,\Delta f_j
+J_{\mathrm{mix}}(cs;T),
\qquad f(0)=1,\ f(\ell)=0.
\end{aligned}
\tag{11}
$$

The increasing-profile orientation has raw term $-D(\ell;T)$ and gives the same last expression. Equations (8) and (10) fix those endpoint signs; they are not chosen to improve a bound. Constant frame pieces on cores have constant $f$ and contribute no $\Delta f$. Applying the exact source Gauss summation by parts across all such pieces cancels the remaining cut boundary terms. This is precisely the finite graph identity behind (11).

The opposite endpoint action is the transported right regular action of the same bridge and has the same Casimir. Consequently all four source squares are controlled by smooth electric averages and endpoint-vanishing mixed vector currents on the two collar pairs. The fixed-$g$ estimates in soft-reference-occupied.md imply

$$
\left\langle\sum_{\nu=1}^4 C_2(R_\nu)\right\rangle
\leq C_{N,g,\ell,C_0}
\tag{12}
$$

under (2). Coefficients depending on bridge variables remain on the left of the electric operators and have uniformly bounded norms. Apply the estimates in each gauge fiber, then integrate; no conditional holonomy energy bound is assumed.

## Charged output energy and local moments

Keep both charged output Hamiltonians. Their total circumference equals the input total circumference, so the common local scalar density has exactly the same multiplier on the two sides.

On every enlarged comparison collar, retain all enclosed point sources and fix the actual electric integration constant at an endpoint strictly inside an unchanged core. The full Gauss solution is the two-output version of charged-sewing.md, equation (10), including the source step terms. Therefore its mean is a sum of fixed smooth input electric averages, endpoint-vanishing mixed currents, and bounded multiples of the genuine $R_\nu$ generators. This proves a uniform raw mean-square bound, rather than assigning a new bridge mean freely.

Complete each mean square. The remaining centered kernel is $G_D$, with its point-source/current sections included. The fixed-reference local-current theorem controls the complete normal Wick form on the actual output state. The two-output orthogonal transformation preserves the sum of the equal-point color/flavor contraction coefficients; the first separation derivative vanishes. Thus the difference of leading current contractions has a factor $(x-y)^2$, canceling the inverse-square singularity. The scalar cancellation argument of absorption-electric.md applies unchanged with $P_g$. There is no short-fermion environment lower bound in this two-output construction, because every physical fermion row has been retained.

The unconditional local free-energy estimate for the CAR-sewn outputs follows from the same positive covariance inequality used in local-encoding-energy.md, now with the two rows both retained. Every local plane-wave image has the fixed-collar bounds there, with the smooth reference multipliers from (4). Summing the two rows changes only a fixed constant. For non-translation-invariant input, the bound retains the corresponding original unconditional regional collar forms; the commutator of a smooth localization profile with the order-zero reference multiplier has kernel $(\chi(x)-\chi(y))T_g(x-y)$, so its short-distance singularity cancels and its separated pieces are exponentially summable.

It follows that the charged output state satisfies

$$
\left\langle H_{R,0}^{\mathrm{ch,loc}}+H_{S,0}^{\mathrm{ch,loc}}\right\rangle
\leq\left\langle H_{L,0}^{\mathrm{loc}}+H_{b,0}^{\mathrm{loc}}\right\rangle
+C_{N,g,\ell,C_0},
\tag{13}
$$

and has uniform unconditional regional, source-Casimir, and mean-electric moments at all four junctions. All constants are independent of $L,R,S$ above their fixed lower bounds.

## Physical source absorption and the closed domain

Dephase the full bridge source isotypic labels in the charged-output tensor frame. They reduce the sum of the two charged output forms, the gauge and center constraints, the core algebra, and the unconditional local energy forms. Trace only the singlet multiplicity. This preserves (12)–(13) and their local moment bounds.

Absorb each source with an even physical-local implementing multiplet in its assigned output collar. The fixed-$g$ version of physical-occupied.md, proved in soft-reference-occupied.md, bounds its physical $H_0$ free-energy cost by the unconditional regional energy plus $C[1+C_2(R)]$. The full electric comparison in absorption-electric.md uses the same reference projection and has the same source and mean bounds. Physical fields and electric derivatives outside the encoding collar intertwine exactly.

The four collars are disjoint as physical output regions, so the even implementations commute. Their channel is trace preserving. Every output coefficient now satisfies all uncharged Gauss constraints and remains in sector $k$. This gives (1) and (3).

For unbounded source labels, first retain finitely many isotypic blocks. Their uniform energy upper bound is integrable by (12) and the unconditional local moments. The positive shifted closed form then gives the limiting normalized channel state with finite energy. The finite-circle sector core supplies variational cutoff recovery afterward. No proper isometry of an entire finite-dimensional Clifford module is asserted.

## Disjoint many-output version

The two-output operation has an exactly local actual energy defect. Its regional-energy estimates may have decaying tails, but the operation and its Hamiltonian defect are supported in the physical comparison/encoding collars and the associated finite auxiliary bridge factors. Long-core Hamiltonian densities and the joint exterior algebra intertwine exactly.

This permits disjoint operations to be placed in one common enlarged input space. If $\Phi_j$ is one such local channel and $D_j$ its actual energy defect, a different disjoint channel fixes $D_j$ as a local form. Therefore composition gives the exact telescoping identity

$$
D_{\mathrm{total}}=\sum_jD_j.
\tag{14}
$$

It holds on correlated input states. One bounds each term using the original unconditional collar moments; there is no need to assume translation invariance after conditioning on a source representation or after an earlier output is formed.

A useful global arrangement is obtained by inverse chain plumbing. Start conceptually with $n$ intended output circles of lengths $R_1,\ldots,R_n$. Reserve disjoint small arcs for the left and right neighbor in each interior circle. Merge each neighboring pair locally, retaining a physical auxiliary circle of circumference $b$ at that edge. Every actual collar is used once. The result is one circle of length

$$
L=\sum_{j=1}^nR_j-(n-1)b
$$

and $n-1$ auxiliary circles of length $b$. Use the reversed arc arrangement to define fresh directed local sewing maps from $L$ and those auxiliaries to the $n$ physical circles. Only the Haar/CAR geometric identification is reversed; a previously applied dephasing or absorption channel is not inverted. The two-output construction is applied anew in that direction, with its own genuine source absorption at the output junctions. Since the physical supports are disjoint under both arc identifications, (14) applies. Each output retains an original long-circle core of length $R_j-O(b)$, with all joint core correlations preserved.

For $R_j\geq R_0$ and a translation-invariant long input obeying (2), the many-output channel satisfies

$$
\boxed{\quad
\sum_{j=1}^n\operatorname{Tr}(H_{R_j,0}^{\mathrm{loc}}\rho_j^{\mathrm{out}})
\leq\operatorname{Tr}(H_{L,0}^{\mathrm{loc}}\rho_L)
+(n-1)E_*^{\mathrm{loc}}(b)
+C_{N,g,\ell,C_0}(n-1).
\quad}
\tag{15}
$$

The output need not factorize; $\rho_j^{\mathrm{out}}$ denotes its marginal. For a general correlated input family, the right side instead contains the sum of the original collar moment bounds. The auxiliary states remain independent of the original long input, which is enough for the finite-CAR cross-copy kinetic expectation used above.

For nearly equal blocks, choose $n-1$ outputs of circumference $R$ and one remainder

$$
R_n=L-(n-1)(R-b),
\qquad
L+(n-1)b=(n-1)R+R_n.
$$

Choosing $n$ so that $R_n\in[R-b,2(R-b))$ keeps the remainder comparable to $R$. The fixed minimum can be enforced by taking $R$ larger than $R_0+b$. Thus the remaining output is not an extensive complement that must be discarded after each extraction. This is the version useful for averaged block excess energy.

## Scope

Equations (3) and (15) are zero-physical-mass local reconnection bounds in the fixed smooth $g$ reference. They preserve the actual revised center sector and the interior observable algebra. They do not identify a limiting phase by themselves. They supply the physical energy and moment input for the separate tangent-state reblocking and ergodic-realization argument.
