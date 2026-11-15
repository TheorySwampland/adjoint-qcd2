# Interval holonomy from the complete current frame

Date: 2026-11-15.

Status: the scalar holonomy identification in [coulomb-holonomy-diffusion.md](coulomb-holonomy-diffusion.md) extends to every fixed finite spatial subdivision. The complete canonical Coulomb controls and Haar rotor induce independent group Brownian motions on its interval holonomies, with time scale proportional to interval length. A direct carré-du-champ calculation and the exact pushed-forward Haar measure identify the drift as well as the covariance. Gauge closing then gives the heat-kernel Yang--Mills law on every fixed rectangular spacetime graph. The local critical fermion enhancement and its convergence along the canonical cutoff remain separate. The derivation awaits independent review.

## Finite endpoint lift

Fix a partition

$$
0=x_0<x_1<\cdots<x_m=L,
\qquad \ell_j=x_j-x_{j-1}>0.
\tag{1}
$$

Use the Hermitian Cartan coordinate $h$ of the canonical constant-Cartan frame and

$$
D_h=\partial_x+i[h/L,\cdot].
\tag{2}
$$

Thus $D_he^{2\pi inx/L}E_\alpha=i(2\pi n+\alpha(h))e^{2\pi inx/L}E_\alpha/L$, as in white-current-frame.md. Its regular kernel is precisely the constant Cartan subspace. Let $P_0$ be the orthogonal projection onto that subspace, with the $L^2([0,L])$ normalization included.

At each endpoint retain the same loop-control frame $V_j=\gamma(x_j)$, with $V_m=V_0$ by periodicity. Define oriented interval holonomies by

$$
U_j=V_j e^{-i\ell_jh/L}V_{j-1}^{-1}.
\tag{3}
$$

This sign convention is compatible with (2); reversing all spatial transports gives the equivalent opposite convention. The product is

$$
U_m\cdots U_1=V_0e^{-ih}V_0^{-1}.
\tag{4}
$$

The simultaneous right action $V_j\mapsto V_jt$, $t\in T$, leaves (3) unchanged. The coordinate space is therefore the regular alcove times $G^m/T_{\rm diag}$. Its dimension equals that of $G^m$; (3) parametrizes exactly the configurations whose product in (4) is regular.

The original reduced history does not contain independent physical endpoint frames. These are gauge coordinates used to lift it. A common time-independent gauge transformation at the selected vertices acts on all spacetime edge variables and leaves gauge-invariant observables unchanged. Averaging those initial frame coordinates with normalized Haar measure is consequently an ordinary restoration of gauge coordinates, not an additional physical random field or a modification of the source. Every matter or coupon insertion must be transported by the same actual gauge action if it is retained.

## The exact volume identity

Normalize $J(h)dh$ on the alcove so that Weyl integration reads

$$
\int_G f(U)\,dU
=\int_{\mathcal A}J(h)dh\int_G f(Ve^{-ih}V^{-1})\,dV.
\tag{5}
$$

Here $J(h)$ is proportional to $\prod_{\alpha>0}4\sin^2(\alpha(h)/2)$. The pushforward under (3) obeys

$$
\boxed{\qquad
J(h)dh\,\prod_{j=0}^{m-1}dV_j
\ \longmapsto\ \prod_{j=1}^{m}dU_j.
\qquad}
\tag{6}
$$

The redundant normalized diagonal-$T$ integral contributes one. To prove (6), first fix $h,V_0$. The triangular change from $V_1,\ldots,V_{m-1}$ to $U_1,\ldots,U_{m-1}$ preserves their product Haar measure. The last variable is determined by (4). Next (5) makes the total product in (4) Haar. Multiplication by the already independent first $m-1$ interval variables makes $U_m$ Haar as well. This proof is exact at every rank and every partition.

## The canonical finite-control generator

Choose a real orthonormal spatial Fourier basis $e_a$ for the nonzero range of $D_h$, including every soft root mode. A nested cutoff $P_R$ retains its modes through the canonical Fourier window and satisfies

$$
P_RP_0=0,\qquad P_R\uparrow I-P_0.
\tag{7}
$$

On regular alcove domains the actual curvature-aligned controls are

$$
v_a(h,x)=gD_h^{-1}e_a(x),\qquad e_a\in\operatorname{Ran}P_R.
\tag{8}
$$

One control acts simultaneously on all endpoint frames by $V_j\mapsto V_j e^{isv_a(h,x_j)}$. Let $\mathscr X_a$ denote this vector field. It does not differentiate $h$. On the Haar product of the endpoint frames it is divergence free, since it is a fixed linear combination of invariant group derivatives at each fixed $h$.

The rotor is the inherited scalar diffusion with generator

$$
\mathcal L_{\rm rad}
=\frac{g^2L}{2}J^{-1}\operatorname{div}_h(J\nabla_h).
\tag{9}
$$

The finite endpoint process driven by the *same* current Brownian coordinates therefore has generator

$$
\mathcal L_R=\mathcal L_{\rm rad}+\frac12\sum_{a\in R}\mathscr X_a^2.
\tag{10}
$$

The full sum descends through the diagonal-$T$ quotient: complete real root planes transform orthogonally under $T$. Equation (10) is symmetric for the measure on the left of (6). The dependence of (8) on $h$ introduces no derivative term in a vertical square, and rotor/current cross quadratic variations vanish. The nontrivial radial drift in (9) is retained throughout.

This is the finite-dimensional evaluation of the existing canonical loop-control history. Its endpoint stochastic equations close because every coefficient in (8) depends only on $h$, not on the loop between those endpoints. No representation of an ultraviolet rough loop on the fermion Hilbert space is needed for this scalar calculation.

## Interval variation and Parseval identity

For a real loop profile $v$, write $P_{ba}=e^{-i(b-a)h/L}$. Its endpoint variation satisfies

$$
\delta U_{ba}\,U_{ba}^{-1}
=i\operatorname{Ad}_{V_b}
\bigl(v(b)-\operatorname{Ad}_{P_{ba}}v(a)\bigr),
\tag{11}
$$

and the covariant fundamental theorem gives

$$
v(b)-\operatorname{Ad}_{P_{ba}}v(a)
=\int_a^b\operatorname{Ad}_{e^{-i(b-s)h/L}}D_hv(s)\,ds.
\tag{12}
$$

Indeed, differentiate $\operatorname{Ad}_{e^{-i(b-s)h/L}}v(s)$ with respect to $s$. Formula (12) cancels the inverse in (8) before any singular coefficient is estimated.

Let $F$ be a smooth function on $G^m$, and let $\nabla_jF$ be its left group gradient in interval $j$. Define, at a given configuration,

$$
Y_j=\operatorname{Ad}_{V_j^{-1}}\nabla_jF,
\qquad
f_F(s)=\sum_{j=1}^m1_{(x_{j-1},x_j)}(s)
\operatorname{Ad}_{e^{i(x_j-s)h/L}}Y_j.
\tag{13}
$$

Equations (8), (11), and (12) imply

$$
\mathscr X_aF=g\langle f_F,e_a\rangle_{L^2},
\qquad
\sum_{a\in R}|\mathscr X_aF|^2
=g^2\|P_Rf_F\|_2^2.
\tag{14}
$$

For the radial derivative, varying $h$ inside its Cartan algebra in (3) gives

$$
\partial_hF
=-\frac1L\sum_j\ell_j\operatorname{pr}_{\mathfrak t}Y_j.
\tag{15}
$$

The Cartan part is unchanged by the conjugation in (13). Therefore the independent rotor noise supplies exactly the missing constant mode:

$$
L|\partial_hF|^2=\|P_0f_F\|_2^2.
\tag{16}
$$

Combining (7), (14), and (16), the complete carré du champ is

$$
\begin{aligned}
\Gamma_\infty(F)
&=g^2\bigl(\|(I-P_0)f_F\|_2^2+\|P_0f_F\|_2^2\bigr)\\
&=g^2\|f_F\|_2^2
=g^2\sum_j\ell_j|\nabla_jF|^2.
\end{aligned}
\tag{17}
$$

Polarization proves the corresponding cross identity. In particular the instantaneous cross covariance of disjoint interval holonomies vanishes. This is a statement about the actual common canonical noise; it does not condition on a noise-dependent gauge frame or replace that noise by an independent copy.

## Identification of the drift

The covariance (17) alone would leave a possible first-order drift. Here (6) and the symmetry of (10) fix it. In the limit, the closed energy on smooth $F$ is exactly

$$
\mathcal E_\infty[F]
=\frac{g^2}{2}\sum_j\ell_j
\int_{G^m}|\nabla_jF|^2\prod_kdU_k.
\tag{18}
$$

Its self-adjoint Markov generator is uniquely

$$
\boxed{\qquad
\mathcal L_\infty
=\frac{g^2}{2}\sum_{j=1}^m\ell_j\Delta_{G,j}.
\qquad}
\tag{19}
$$

Thus the complete interval process consists of independent group Brownian motions, conditionally on its initial interval holonomies. The singular radial repulsion and the infinite-mode angular contractions have combined into precisely the invariant group drift. Equation (19) is derived from the exact measure and form; neither of those terms has been dropped or declared separately zero.

## Quantitative cutoff passage

At fixed partition, $f_F$ in (13) is piecewise smooth. Its derivative on an open interval is bounded by $C_N|Y_j|/L$, uniformly over the compact alcove, and its finitely many jumps are bounded by the adjacent $|Y_j|$. Integration by parts on those intervals gives, for $|n|$ beyond a fixed low band,

$$
|\widehat f_F(n)|^2
\leq \frac{C_{N,\mathcal P}}{n^2}
\sum_j|\nabla_jF|^2.
\tag{20}
$$

Here $\mathcal P$ denotes the fixed partition. Bounded root-label shifts in the calibrated cutoff have the same tail bound. Consequently,

$$
0\leq \Gamma_\infty(F)-\Gamma_R(F)
=g^2\|(I-P_0-P_R)f_F\|_2^2
\leq\frac{C_{N,\mathcal P}g^2}{R}
\sum_j|\nabla_jF|^2.
\tag{21}
$$

Every pole of $D_h^{-1}$ has disappeared from this estimate through (12). Using $\min_j\ell_j>0$, integration and (18) give

$$
(1-C_{N,\mathcal P}/R)\mathcal E_\infty
\leq\mathcal E_R\leq\mathcal E_\infty,
\qquad \mathcal E_R\uparrow\mathcal E_\infty.
\tag{22}
$$

The regular-coordinate wall closure is the inherited zero-capacity closure. Equivalently, the exceptional set in $G^m$ is where the product (4) is nonregular; the same Haar disintegration (6) transfers that capacity statement. For sufficiently large $R$, (22) gives the ordinary product-group $H^1$ form domain with equivalent norms. No additional boundary condition is introduced at a repeated eigenvalue.

Monotone form convergence gives strong heat convergence. Uniform comparison with the compact product-group Laplacian provides a summable heat eigenvalue envelope. Hence, for each positive time,

$$
\boxed{\qquad
e^{t\mathcal L_R}
\longrightarrow
\bigotimes_{j=1}^m e^{tg^2\ell_j\Delta_G/2}
\quad\text{in trace norm}.
\qquad}
\tag{23}
$$

The estimate is for each fixed partition. Its constants are not claimed uniform as the number of intervals grows or their minimum length tends to zero.

## Rectangular Yang--Mills law

The limiting transition kernel between interval configurations is

$$
\prod_{j=1}^m
K_{g^2\ell_jt}(U'_jU_j^{-1}).
\tag{24}
$$

Insert any fixed finite sequence of bounded spatial-holonomy functions between positive heat intervals, and close the temporal trace by the actual vertex gauge action

$$
(C_wU)_j=w_jU_jw_{j-1}^{-1},
\qquad w_m=w_0.
\tag{25}
$$

Trace-norm convergence (23), boundedness of the insertions, and normalized Haar integration over the $w_j$ justify passage to the limit. At one time interval its closing density is

$$
\prod_{j=1}^m
K_{g^2\ell_jt}
\bigl(w_jU_jw_{j-1}^{-1}U_j^{-1}\bigr)
\prod_jdU_j\prod_jdw_j.
\tag{26}
$$

For several intervals, the intermediate temporal edges are initially in temporal gauge. Independent gauge transformations at the intermediate vertices reintroduce their normalized Haar variables without changing a gauge-invariant test. Formula (24) becomes one heat kernel for every plaquette, with time $g^2$ times its physical area. These are exactly the heat-kernel Yang--Mills distributions on the fixed rectangular graph. The argument retains all compact vertex gauges, not only the conjugacy class of the total spatial holonomy.

A prescribed center multiplier is kept in the appropriate closing plaquette. In the one-interval spatial partition, (26) reduces to the commutator law derived in coulomb-holonomy-diffusion.md. No electric-sector Fourier phase or matter spin lift is reassigned by this reduction.

## Scope of the local identification

The canonical scalar current history now has the correct gauge-invariant holonomy distribution on every fixed finite rectangular graph, including its joint dependence on the rotor and on the common nonzero-mode noise. The result uses a finite-dimensional endpoint lift of that same history; it is stronger than appending the desired global commutator marginal to an unrelated local noise.

The fermionic problem still requires convergence in the stronger enhanced topology used by the local source-amplitude theorem. Finite graph holonomy laws do not determine the critical quadratic subtraction along an approximation. In particular, (23) does not supply an estimate uniform over a refining spatial partition or control an ultraviolet source insertion. The next comparison must combine this graph-law identification with a coupled rough-field and quadratic-enhancement estimate for the actual current-driven gauge frame. Only then can the existing weak-area source bound be applied to identify the canonical normalized source ratio.
