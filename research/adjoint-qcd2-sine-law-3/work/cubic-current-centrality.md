# Statewise cubic centrality and primary transport

Status: new estimates on the actual all-rank current ground, and on the Gaussian angular outputs that preserve its moments. Fixed physical-width current-loop words asymptotically commute with the normalized cubic coordinates in the ground state seminorm. A normalized primary Majorana packet instead asymptotically anticommutes with the full normalized Clifford Dirac operator. The estimates retain the occupied-scale moments and the two Dirac input signs; they do not use inverse eigenvalues of the chiral density. They constrain the transport mechanism without proving a positive cross-component affinity.

## Notation

Use the actual commuting coordinates of [primary-code-energy.md](primary-code-energy.md), and write

$$
A_h=\mathcal G_h=\sum_{i=1}^{r}Q_i(h)\otimes c_i,
\qquad
D_h=c_*+A_h^2,
\qquad c_*>0,
\qquad r=N-1.
$$

The constant is chosen so $D_h\geq1$ and $D_h\asymp_N1+L_0$. The bounded transform is

$$
\mathscr S_h=f(A_h),\qquad
f(x)=\frac{x}{\sqrt{c_*+x^2}},
\qquad
\mathscr S_h=\sum_iS_i(h)\otimes c_i,
\quad S_i=Q_iD_h^{-1/2}.
\tag{1}
$$

Let $X_L(h)\geq0$ be the normalized exact scalar current ground, $\rho_L=X_L^2$, and $K=K_L\asymp_NgL$. Include the Haar integral and the normalized Clifford trace in every full-field norm. The accepted/current-unit moment theorem gives

$$
z_{1,L}:=\operatorname{Tr}(\rho_LD_h^{-1})
\leq C_NK^{-2}[\log(e+K)]^{B_N}.
\tag{2}
$$

This follows from its explicit $\beta<1$ estimate by $D^{-1}\leq D^{-\beta}$ and $\beta=1-1/\log(e+K)$. It is a polylogarithmic critical bound, not a uniform constant at exponent one. Also $\operatorname{Tr}(\rho_LD_h^{-1/2})\leq C_N/K$.

## A weighted bounded-transform lemma

For the scalar function in (1), there is a constant depending only on $c_*$ such that

$$
\sup_{x\in\mathbb R}
\left|\frac{f(x)-f(\lambda)}{x-\lambda}\right|
\leq\frac{C}{\sqrt{c_*+\lambda^2}}.
\tag{3}
$$

For $|x-\lambda|$ comparable to $\sqrt{c_*+\lambda^2}$, boundedness of $f$ proves this directly. In the complementary region use its derivative; away from the origin that derivative decays faster than the right side, and the remaining compact region has a fixed bound.

Let $A'=A+B$ be self-adjoint on the relevant common core, and let $Y$ be Hilbert–Schmidt with $[Y,A^2]=0$. On an $A$-eigenprojection $P_\lambda$,

$$
(f(A')-f(A))P_\lambda
=g_\lambda(A')BP_\lambda,
\qquad
g_\lambda(x)=\frac{f(x)-f(\lambda)}{x-\lambda}.
$$

Each $A^2$ block has only the two possible eigenvalues $\pm|\lambda|$. Retaining both input signs and applying (3) therefore gives

$$
\boxed{\quad
\|(f(A')-f(A))Y\|_2^2
\leq C\sum_\lambda
\frac{\|BP_\lambda Y\|_2^2}{c_*+\lambda^2}.
\quad}
\tag{4}
$$

Orthogonality of the input $A^2$ columns justifies the sum; the at-most-two sign interference changes only $C$. For bounded $B$ this implies

$$
\|(f(A')-f(A))Y\|_2^2
\leq C\|B\|^2\operatorname{Tr}(Y^\dagger Y D^{-1}).
\tag{5}
$$

Equation (4) also applies to the unbounded current source below when its displayed weighted sum is finite. The identity is first taken on finite joint grade blocks and then closed using that sum. This is a bound in the actual occupied vector, rather than an operator-norm comparison of two infinite-volume states.

## Current-loop transport

For a real smooth anchored current profile $a$ supported in a fixed physical interval, let

$$
J(a)=\sum_\nu a_{-\nu}J_\nu,
\qquad V_a=e^{iJ(a)}.
$$

The cubic Ward identity gives a bounded CAR commutator

$$
[J(a),A_h]=\sqrt\kappa\sum_\nu p_\nu a_{-\nu}F_\nu,
\qquad \kappa=N/2.
$$

Its norm obeys

$$
\|[J(a),A_h]\|^2
\leq C_N\mathfrak p_L(a),
\qquad
\mathfrak p_L(a)=\sum_\nu p_\nu^2|a_\nu|^2
\leq C_NL\int|D_Aa(x)|^2dx.
\tag{6}
$$

For an anchored parallel-transport profile the last derivative is the ordinary derivative of its scalar shape. At fixed shape and physical width $\ell\asymp g^{-1}$, $\mathfrak p_L(a)=O_N(K)$ uniformly over holonomy.

Integrating the exact current action on the smooth positive-energy core gives

$$
V_a^\dagger A_hV_a-A_h
=\int_0^1 e^{-itJ(a)}(-i[J(a),A_h])e^{itJ(a)}dt.
\tag{7}
$$

The right side is bounded by (6), and hence defines the closed-operator identity as well. For any fixed finite word $V=V_{a_1}\cdots V_{a_s}$, telescoping (7) gives

$$
\|V^\dagger A_hV-A_h\|^2\leq C_{N,V}K.
\tag{8}
$$

Apply (5) with $A'=V^\dagger A_hV$ and $Y=X_L\otimes I$. The input commutes with $A_h^2$, even though it need not commute with $A_h$. Clifford trace orthogonality then proves

$$
\boxed{\quad
\sum_i\|[V,S_i]X_L\|_2^2
\leq C_{N,V}Kz_{1,L}
\leq C_{N,V}\frac{[\log(e+K)]^{B_N}}K
\longrightarrow0.
\quad}
\tag{9}
$$

The word length and the physical profiles are fixed before $L\to\infty$. This retains full loop-group unitaries, not just their finite-orbital compressions. Every gauge-invariant finite combination covered by this fixed-chart field estimate inherits it.

The same result holds with $X_L$ replaced by any Gaussian output $Z_u$: it remains grade/Cartan diagonal, commutes with $D_h$, and preserves $z_{1,L}$ exactly. It is uniform in $u$ as an operator-on-state estimate, independently of whether a chosen $u(L)$ lies in the proved tangent-energy regime.

For another fixed current word $W$,

$$
[V,S_i]WX_L=[VW,S_i]X_L-V[W,S_i]X_L.
$$

Thus (9) extends to the current cyclic core generated by such bounded words. Right current multiplication commutes with left $S_i$ exactly, and bounded holonomy multiplication also commutes with them. No extension to uncontrolled electric derivatives or every operator in a thermodynamic von Neumann closure is being asserted.

## Nontriviality and current expectations

Neutral center covariance and the absence of a fixed vector in the Cartan Coxeter representation imply

$$
\int J(h)\operatorname{Tr}(\rho_L(h)S_i(h))dh=0.
$$

On the other hand,

$$
\boxed{\quad
\sum_i\operatorname{Tr}(\rho_LS_i^2)
=1-c_*z_{1,L}\longrightarrow1.
\quad}
\tag{10}
$$

Consequently these bounded coordinates are not disappearing in the state norm while their current-word commutators vanish. They form a concrete statewise current-central sequence with nonzero total variance. Individual components need not have a uniform positive variance.

This does not prove multiple quasilocal current phases. The operators are global, their weak limit in a chosen GNS representation may be zero, and a central sequence is not automatically a nontrivial center of that representation. Equation (10) must not be substituted for a phase-classification theorem.

There is also an observable consequence for the constructed angular channel. Its unitaries $U_t=e^{it\cdot S}$ preserve the $D$ blocks. The proof of (9) therefore applies uniformly to $U_tX_L$ as the input. Duhamel in $t$ gives

$$
\|[V,U_t]X_L\|_2
\leq C_{N,V}|t|\sqrt{Kz_{1,L}}.
$$

For the Gaussian density $\rho_u$, this implies

$$
\boxed{\quad
\left|\operatorname{Tr}[(\rho_u-\rho_L)V]\right|
\leq C_{N,V}\sqrt{uKz_{1,L}}.
\quad}
\tag{11}
$$

For example, every $u=K^a$ with fixed $0<a<1$ preserves these one-chiral bounded current-word expectations asymptotically, while producing the angular tangent reduction already proved. Equation (11) concerns the chiral density restriction. It does not identify every two-chiral reflected observable of $Z_u$ with its ground value, or prove uniqueness of the full physical Haar restriction.

## Actual primary packet reverses the full Dirac transform

Let $U_\varphi=\sqrt2F(\varphi)$ be a real normalized Majorana packet, so $U_\varphi^2=I$. Its fixed physical width is $\ell\asymp g^{-1}$, and its Fourier coefficients satisfy

$$
\sum_{n,A}|\varphi_n^A|^2=1,
\qquad
\sup_{n,A}|\varphi_n^A|^2\leq C_\varphi/K,
\qquad
\sum_{n,A}|n|\,|\varphi_n^A|^2\leq C_\varphi K.
\tag{12}
$$

The anchored covariant profiles have the same bounds uniformly in the compact holonomy. The anticommutator Ward identity is

$$
\{A_h,U_\varphi\}
=\sqrt{2/\kappa}\,[J(\varphi)-\kappa h\cdot\varphi_0 I].
\tag{13}
$$

This is a current packet, not a bounded scalar. Set

$$
A'=-U_\varphi A_hU_\varphi,
\qquad
B=A'-A_h=-U_\varphi\{A_h,U_\varphi\}.
$$

The smooth packet preserves the cubic form/operator core by (13) and its current energy bound. Since $f$ is odd, (4) bounds the desired anticommutator $\{\mathscr S_h,U_\varphi\}(X_L\otimes I)$.

The two input signs must still be retained. Define the auxiliary sign-pinched density

$$
\rho^{A}=P_+\, (\rho_L\otimes I)\,P_+
+P_-\, (\rho_L\otimes I)\,P_-
+P_0\, (\rho_L\otimes I)\,P_0,
\tag{14}
$$

where $P_\pm$ are the full cubic signs. This density is used only inside the estimate. It preserves the grade, Cartan and $D$ distributions; no trial-state energy or scalarity is inferred for it.

For a positive density $\sigma$ with those preserved distributions, grade and Cartan diagonality eliminate interference between distinct Fourier/charge current blocks. Sugawara, (12), and the affine central relation give

$$
\operatorname{Tr}\left[
\sigma D^{-1/2}J(\varphi)^\dagger J(\varphi)D^{-1/2}\right]
\leq C_{N,\varphi}\left[
K^{-1}+\operatorname{Tr}(\sigma D^{-1/2})
+K\operatorname{Tr}(\sigma D^{-1})\right].
\tag{15}
$$

The annihilator term uses the Fourier supremum $O(K^{-1})$ and $\sum J_{-n}J_n\leq C_NL_0$. The reversed order contributes the central sum $O(K)$ times the inverse moment. Its Cartan drift is bounded by $C_ND^{1/2}$, producing the middle term. The zero-current term is covered by the same Sugawara estimate and Fourier supremum. Thus the complete exterior and all current color components remain in (15).

Apply (15) to (14), retain the scalar in (13), and use (4). The result is

$$
\boxed{\quad
\|\{\mathscr S_h,U_\varphi\}(X_L\otimes I)\|_2^2
\leq C_{N,\varphi}\left[K^{-1}+Kz_{1,L}\right]
\leq C_{N,\varphi}\frac{[\log(e+K)]^{B_N}}K
\longrightarrow0.
\quad}
\tag{16}
$$

Every Gaussian angular output satisfies the same bound, since its grade/Cartan diagonality and relevant moments are unchanged. The source is a gauge-covariant anchored primary field; (16) is a transport estimate in the retained chiral field extension, not an assertion that a single charged chiral field is itself a physical neutral trial.

## What the new transport does and does not determine

Equations (9), (10), and (16) identify a genuine contrast in the actual state: smooth current words are asymptotically even with respect to the normalized cubic structure, while a primary packet is asymptotically odd with respect to its full Clifford Dirac transform. Also $\operatorname{Tr}\rho_L(\mathscr S_h^2-I)^2\to0$, so its failure to square to one disappears in the occupied state norm.

At rank above two, (16) is an identity for $\sum_iS_i\otimes c_i$, not a statement that a primary reverses every current coordinate. The Clifford factor can account for oddness through transverse transport near one current direction, as well as through transport between separated directions. The [extremal-angle construction](cubic-extremal-angle.md) independently shows that the actual affine joint spectrum has dense angular directions even at fixed Cartan weight; ground occupation of those directions is a further question.

These results therefore do not create a positive current-coordinate cross-affinity. They show concretely why local-current stationarity and finite-circle current irreducibility alone can fail to control that affinity: a nontrivial normalized cubic label becomes invisible to fixed current words while the primary remains sensitive to its graded extension. The exact [angular stationarity identity](angular-stationarity.md) retains the corresponding square-root and unsigned double-commutator terms. A bound on the conditional primary return between occupied components is still needed for a nonzero mass coefficient.
