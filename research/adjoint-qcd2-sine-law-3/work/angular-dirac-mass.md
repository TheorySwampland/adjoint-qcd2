# Dirac symmetry of the angular mass trial operator

Status: a new all-rank constraint on the actual angular tangent response. The normalized cubic Dirac anticommutator is controlled after summing an entire fixed physical fermion band, uniformly on bounded angular symbols. Its error is polylogarithmic, hence subextensive. The physical mass trial operator consequently commutes with both left and right multiplication by the unit Clifford vector $c(s)$. This removes the radial Clifford-bivector part of the mixed response. It does not give a positive scalar mass Gram or determine the remaining tangential response.

## Actual angular family and normalization

Use the physical neutral scalar family $Z_{u_L}$ constructed in [cubic-angular-instrument.md](cubic-angular-instrument.md), with

$$
u_L\to\infty,\qquad u_L=o(K_L),\qquad K_L\asymp_NgL.
$$

Write

$$
G_h=\mathcal G_h,\qquad
D_h=c_*+G_h^2,\qquad
\mathscr S_h=G_hD_h^{-1/2}
=\sum_{i=1}^{r}S_i(h)\otimes c_i,
\qquad r=N-1.
\tag{1}
$$

The $S_i=Q_iD_h^{-1/2}$ strongly commute, $\sum_iS_i^2\leq I$, and $\mathscr S_h$ is odd under the physical Clifford grading $\alpha$. Every fixed smooth bounded Clifford-valued symbol $A$ gives the actual tangent trial

$$
Y_{A,L}=A(S)(Z_{u_L}\otimes I)
$$

of [angular-clifford-variation.md](angular-clifford-variation.md), with its center projection when a definite sector is required. All such trials commute with $D_h$, $L_0$ and the residual Cartan family. For either $Y_{A,L}Y_{A,L}^\dagger$ or its opposite product,

$$
\operatorname{Tr}(Y^\dagger YD_h^{-1})
\leq\|A\|_\infty^2z_{1,L},
\qquad
z_{1,L}:=\operatorname{Tr}(X_L^2D_h^{-1})
\leq C_NK_L^{-2}[\log(e+K_L)]^{B_N}.
\tag{2}
$$

The last bound follows from the exact-ground fractional moments; the Gaussian channel preserves them. Traces include holonomy and the normalized Clifford trace. No eigenvalue of $X_L$ or $Z_{u_L}$ is inverted.

## Anticommutator functional calculus

Let $f(x)=x/\sqrt{c_*+x^2}$. Its oddness and the scalar estimate proved in [cubic-current-centrality.md](cubic-current-centrality.md) imply

$$
\sup_x\left|\frac{f(x)+f(\lambda)}{x+\lambda}\right|
\leq\frac{C}{\sqrt{c_*+\lambda^2}}.
\tag{3}
$$

For a bounded fermion mode $F_\nu$, on the $G_h$-eigenspace of eigenvalue $\lambda$,

$$
\{f(G_h),F_\nu\}P_\lambda
=g_{-\lambda}(G_h)\{G_h,F_\nu\}P_\lambda,
\qquad
g_{-\lambda}(x)=\frac{f(x)+f(\lambda)}{x+\lambda}.
\tag{4}
$$

This formula does not require the mode to be Hermitian or unitary. The value at $x=-\lambda$ is defined by continuity.

For any Hilbert–Schmidt amplitude $Y$ commuting with $D_h$, retain its two possible input Dirac signs within each $D_h$ block. Equation (3) and the exact Ward identity

$$
\{G_h,F_\nu\}=\kappa^{-1/2}C_\nu,
\qquad
C_\nu=J_\nu-\kappa h_\nu\mathbf1_{n=0}I,
\qquad \kappa=N/2
$$

then give

$$
\|\{\mathscr S_h,F_\nu\}Y\|_2^2
\leq C_N\operatorname{Tr}
\left[\rho_Y^{G}D_h^{-1/2}C_\nu^\dagger C_\nu D_h^{-1/2}\right],
\tag{5}
$$

where

$$
\rho_Y^{G}=P_+YY^\dagger P_++P_-YY^\dagger P_-+P_0YY^\dagger P_0.
$$

This auxiliary pinching preserves every $D_h$ moment and the grade/Cartan block structure. It is not asserted to be a new scalar or low-energy state. Equation (5) is first a finite-grade identity and bound; the current form estimate on its right supplies the closure. The left side is already a bounded fermion/bounded-transform pairing.

## A complete physical-band sum

Let $0\leq\eta_{Q,\nu}(h)\leq1$ be the inherited physical mass-band weights, supported on $|p_\nu|\leq CQL+C$. At fixed $Q/g$, the number of modes is $O_N(K_L)$, and all unshifted indices lie in $|n|\leq C_{Q/g}K_L$.

Enlarge this finite set to the complete symmetric Fourier band with all adjoint colors. Positivity permits this enlargement. Sugawara bounds its annihilation and zero-current terms by $C_N(1+L_0)$. Reversing the negative-frequency terms adds the affine central sum $O_N(K_L^2)$. In a root basis, any retained Cartan drift is bounded by $C_NK_LD_h^{1/2}$ and absorbed in $C_N(D_h+K_L^2)$. The finite covariant zero-mode subtraction in $C_\nu$ has the same bound. Therefore

$$
\sum_\nu\eta_{Q,\nu}C_\nu^\dagger C_\nu
\leq C_{N,Q/g}(D_h+K_L^2I).
\tag{6}
$$

Combining (2), (5), and (6) proves the stronger summed estimate

$$
\boxed{\quad
\sum_\nu\eta_{Q,\nu}
\|\{\mathscr S_h,F_\nu\}Y_{A,L}\|_2^2
\leq C_{N,Q/g}\|A\|_\infty^2
\bigl(1+K_L^2z_{1,L}\bigr)
\leq C_{N,Q/g,A}[\log(e+K_L)]^{B_N}.
\quad}
\tag{7}
$$

The same bound holds for $\sum_\nu\eta_{Q,\nu}\|Y_{A,L}\{\mathscr S_h,F_\nu\}\|_2^2$, by adjunction and the symmetric enlarged band. It also holds after applying the Clifford grading to $Y_{A,L}$.

In particular, (7) is $o(L)$ after summing the whole physical band. It is stronger than summing a separate fixed-packet estimate with an uncontrolled packet constant. Soft and zero frequencies have not been divided out; they are included through the undivided anticommutator Ward identity.

## The two physical mass commutators

In the inherited normalization, absorb fixed positive factors into the band coefficients and write

$$
M_{Q,L}(Z)=-\sum_\nu\eta_{Q,\nu}
F_\nu\alpha(Z)F_\nu^\dagger.
\tag{8}
$$

Let $\mathsf L_{\mathscr S}$ and $\mathsf R_{\mathscr S}$ denote left and right multiplication. Since $\alpha(\mathscr S)=-\mathscr S$, the exact algebraic differences are

$$
[M_{Q,L},\mathsf L_{\mathscr S}]Z
=\sum_\nu\eta_{Q,\nu}
\{F_\nu,\mathscr S\}\alpha(Z)F_\nu^\dagger,
\tag{9}
$$

$$
[M_{Q,L},\mathsf R_{\mathscr S}]Z
=\sum_\nu\eta_{Q,\nu}
F_\nu\alpha(Z)\{\mathscr S,F_\nu^\dagger\}.
\tag{10}
$$

The grading is essential: it cancels the minus sign from primary anticommutation. These are commutators of the physical mass map, not anticommutators.

Pair (9) with $Y_{A,L}$ and apply Cauchy–Schwarz in the direct sum over $\nu$. The first factor is bounded by (7); the second obeys the elementary CAR count

$$
\sum_\nu\eta_{Q,\nu}
\|\alpha(Y_{B,L})F_\nu^\dagger\|_2^2
\leq C_{N,Q/g}K_L\|Y_{B,L}\|_2^2.
$$

Use the adjoint version for (10). For either side one obtains

$$
\boxed{\quad
\left|\langle Y_{A,L},
[M_{Q,L},\mathsf L_{\mathscr S}]Y_{B,L}\rangle\right|
+\left|\langle Y_{A,L},
[M_{Q,L},\mathsf R_{\mathscr S}]Y_{B,L}\rangle\right|
\leq C_{N,Q/g,A,B}
\sqrt{K_L(1+K_L^2z_{1,L})}=o(L).
\quad}
\tag{11}
$$

No claim of an operator-norm commutator bound for the extensive mass map is needed.

## Passage to the actual angular trial space

The angular trial construction gives a limiting probability measure $\mu$ on the unit sphere and the bounded self-adjoint response operator

$$
M_{\rm ang}\quad\text{on}\quad L^2(\mu;\mathrm{Cl}_r).
$$

Put $c(s)=\sum_i s_ic_i$. On this space $c(s)^2=I$. Left multiplication is represented exactly at finite circumference:

$$
\mathscr S_hY_{A,L}=Y_{cA,L}.
$$

For right multiplication the actual angular commutator estimate gives

$$
\begin{aligned}
\|Y_{A,L}\mathscr S_h-Y_{Ac,L}\|_2^2
&\leq\|A\|_\infty^2\sum_i\|[S_i,Z_{u_L}]\|_2^2\\
&\leq\frac{r\|A\|_\infty^2}{2u_L}\longrightarrow0.
\end{aligned}
\tag{12}
$$

At each fixed physical band, $\|M_{Q,L}\|\leq C_{N,Q/g}K_L$. Thus replacing the right-multiplied vectors by the genuine angular-symbol trials in (11) costs only $O_{N,g,Q,A,B}(u_L^{-1/2})$ after division by $L$.

First take the circumference limit at fixed $Q$, and only then remove the physical band using the inherited complete tangent-source theorem for the genuine angular trials. No energy estimate is required for an auxiliary right-multiplied vector in that passage. The result is

$$
\boxed{\quad
[M_{\rm ang},L_{c(s)}]=0,
\qquad
[M_{\rm ang},R_{c(s)}]=0.
\quad}
\tag{13}
$$

Both multiplication operators are bounded self-adjoint unitaries on the limiting angular space. The identities are first established on smooth symbols and extend by boundedness. They preserve center sectors, since $c(s)$ is neutral under the joint Coxeter action, while reversing Clifford parity. In particular every angular trial and its left or right $c(s)$ transform have identical response and norm in this limiting variational problem. This is not an assertion about the full massive spectrum.

## A remaining response constraint

Let $B(s)=M_{\rm ang}\mathbf1$. Equation (13) implies

$$
c(s)B(s)=B(s)c(s)
\qquad\mu\text{-almost everywhere}.
\tag{14}
$$

For a scalar input, the mass map contains two Clifford-linear fields, so this vector has only scalar and bivector grades. The bivector part of (14) is therefore tangent to the sphere: if its coefficient two-form is $\omega(s)$, then

$$
\iota_s\omega(s)=0.
$$

Equivalently, every admissible radial bivector symbol $i[c(s),c(v(s))]$ has zero mixed response with the identity. The further reality, positivity and tangential-response calculation is developed in the companion angular-variation work. The present theorem does not remove the tangential bivector space or determine the scalar component of $B$.

All these identities allow $M_{\rm ang}=0$. A positive one-point CAR norm or the almost-unitarity of $\mathscr S_h$ has not been substituted for an actual cross-angular primary affinity. The new advance is a full-band transport theorem and the resulting two-sided Dirac symmetry of the physical angular response; its nonzero value remains a dynamical task.
