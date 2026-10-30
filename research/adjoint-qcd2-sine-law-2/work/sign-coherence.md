# Supercharge sign reduction on the actual tangent class

Date: 2026-10-30. Status: an actual SU(2) gauge-domain variational comparison. A smooth covariant-supercharge instrument sends every grade-diagonal positive neutral scalar-current tangent family to another such family that commutes with the covariant supercharge, at subextensive energy cost. Its two positive sign branches are exchanged by the center; **neither branch individually belongs to the neutral sector**. Their positive sum is neutral, and its possible extensive mass response is entirely the cross-sign fermion Gram pairing. That pairing is not bounded below here. The construction does not preserve the input mass response and does not prove bulk nonvanishing. A separate all-rank lemma strengthens low-grade escape to a logarithmic-square bound for exact and approximate ground amplitudes.

## Input and covariant sign

Use the canonical massless current form, with the physical-local scalar convention and inherited gauge domain of [current-saturation.md](current-saturation.md). Put

$$
\ell=gL,\qquad s_L=g^2L,
\qquad h_L=H_{0,L}^{\mathrm{loc}}-E_*(L)\geq0.
\tag{1}
$$

The neutral minimizing class may be restricted by [the canonical-mixture argument](gram-rigidity.md) to normalized positive scalar current sections satisfying

$$
X(h)\geq0,\qquad [X(h),L_0]=[X(h),J_0^3]=0,
\qquad \mathcal CX=X,
\qquad \|X\|_2=1.
\tag{2}
$$

All traces and norms below include the Haar-weighted holonomy integral. Write $\rho(h)=X(h)^2$. The statements concern inputs with $h_L[X]\leq C s_L$, with a fixed constant, and specialize to tangent inputs with $h_L[X]=o(s_L)$. Fixed $g>0$ is understood.

The retained stability estimates give

$$
\operatorname{Tr}(\rho(L_0+1))\leq C(1+\ell^2),
\qquad
\int J(h)\|\partial_hX(h)\|_2^2\,dh\leq C,
\tag{3}
$$

and a uniform budget for all retained positive electric terms through a fixed physical scale. The low-grade escape proof recorded below also gives

$$
e_L:=\operatorname{Tr}\bigl(\rho(L_0+1)^{-1/2}\bigr)
\longrightarrow0.
\tag{4}
$$

It applies throughout the bounded-density class in (3); no thermal approximation enters (4).

In the SU(2) root coordinate $0\leq h\leq1$, use the covariant cubic of [supercharge-support.md](supercharge-support.md):

$$
G_h=G_0-hF_0^3,
\qquad
G_h^2=L_0-\frac1{16}-hJ_0^3+\frac{h^2}{2},
\qquad
SG_{1-h}S^\dagger=-G_h.
\tag{5}
$$

It commutes with $L_0$ and $J_0^3$. There is one possible zero eigenvalue: on the no-oscillator primary vector $v$ with $J_0^3v=v/2$,

$$
G_hv=(1/2-h)v/\sqrt2.
$$

On $v^\perp$, $G_h^2\geq1/8$, and on sufficiently large grades it is bounded below by a constant times $L_0+1$. These facts follow from the free charged excitation costs and Sugawara, as detailed in supercharge-support.md. The only sign crossing occurs on $v$ at $h=1/2$.

Fix $0<\varepsilon<1/(2\sqrt2)$ and smooth nonnegative functions with

$$
f_+^2+f_-^2=1,
\qquad f_+(-t)=f_-(t),
$$

which equal the sharp positive and negative sign indicators outside $|t|<\varepsilon$. Define

$$
K_\sigma(h)=f_\sigma(G_h),
\qquad
Y_\sigma(h)=\bigl(K_\sigma\rho K_\sigma\bigr)^{1/2},
\qquad
Z(h)=\bigl(Y_+^2+Y_-^2\bigr)^{1/2}.
\tag{6}
$$

The instrument preserves the trace pointwise:

$$
\sum_\sigma\operatorname{Tr}Y_\sigma(h)^2
=\operatorname{Tr}\rho(h).
\tag{7}
$$

Every output is positive and remains grade diagonal and Cartan neutral. Center covariance gives $\mathcal CY_+=Y_-$ and $\mathcal CZ=Z$. In particular,

$$
\boxed{\|Y_+\|^2=\|Y_-\|^2=\frac12,
\qquad \|Z\|=1.}
\tag{8}
$$

The equal branch norms are global holonomy-integrated statements. They do not put either branch in a center eigenspace.

## An instrument inequality for a current pair

The needed estimate works with the normal-ordered current form and keeps only annihilator errors. For one current annihilator $J$, set

$$
q_J[X]=2\operatorname{Tr}(X^2J^\dagger J)
-2\operatorname{Tr}(XJXJ^\dagger).
\tag{9}
$$

Introduce a two-dimensional auxiliary space and the isometry

$$
V\xi=\sum_\sigma K_\sigma\xi\otimes|\sigma\rangle,
\qquad V^\dagger V=I,
\qquad \widehat J=J\otimes I,
$$

$$
D=\widehat JV-VJ,
\qquad D_0=V^\dagger D,
\qquad a=\|DX\|_2^2,
\qquad d=\|[J,X]\|_2^2.
\tag{10}
$$

The positive square root of the lifted density $V\rho V^\dagger$ is $VXV^\dagger$. Dephasing the auxiliary index turns its density into the block diagonal matrix with blocks $K_\sigma\rho K_\sigma$. Its positive square root is $\bigoplus_\sigma Y_\sigma$. Since $\widehat J$ commutes with that dephasing, Lieb concavity of the square-root affinity gives

$$
\sum_\sigma q_J[Y_\sigma]
\leq q_{\widehat J}[VXV^\dagger].
\tag{11}
$$

The positive one-chiral term is unchanged under the auxiliary dephasing; the current affinity can only increase. Direct expansion of the lifted form gives the exact identity

$$
\begin{aligned}
q_{\widehat J}[VXV^\dagger]-q_J[X]
={}&2a+4\operatorname{Re}\langle[J,X],D_0X\rangle\\
&-2\operatorname{Tr}(XD_0XD_0^\dagger).
\end{aligned}
\tag{12}
$$

The last trace is a nonnegative squared Hilbert–Schmidt norm, and $\|D_0X\|\leq\|DX\|$. Therefore

$$
\boxed{
\sum_\sigma q_J[Y_\sigma]-q_J[X]
\leq2a+4\sqrt{da}.
}
\tag{13}
$$

In particular, no creation-side sum $\sum\|XD\|^2$ appears. Estimating such a sum separately would introduce an unnecessary vacuum logarithm.

For a covariant root pair, the passage from the raw symmetric square to (9) also retains a Cartan-current drift besides the scalar. Both are preserved by the instrument because $[K_\sigma,J_0^3]=0$ and $\sum K_\sigma^2=I$. Thus (13) compares the actual root form with its inherited normal-order convention.

## Divided differences and the soft wall

Choose each covariant positive-frequency current as the annihilator of its adjoint pair. The free cubic identities give

$$
[G_h,J_\lambda]=-\lambda F_\lambda,
\tag{14}
$$

up to fixed root-basis normalization factors. The possible frequencies are $n$, $n+h$, and $n-h$, with the appropriate positive orientation. This includes the soft root frequencies $h$ and $1-h$.

Functional calculus expresses $[J_\lambda,f_\sigma(G_h)]$ by the divided difference of $f_\sigma$ times $[J_\lambda,G_h]$. If the divided difference is nonzero away from the fixed transition block, the two supercharge eigenvalues have opposite signs. Its denominator is then the sum of their magnitudes. Consequently its norm on an input grade $q$ is bounded by $C_\varepsilon(q+1)^{-1/2}$ after extracting the factor $\lambda$ in (14). The finite transition block obeys the same bound after enlarging the constant.

When $X$ is not already diagonal in the supercharge sign, one must first separate its two input sign blocks. It is not legitimate to discard their possible interference inside $F_\lambda X$. Define the auxiliary density

$$
\rho^{\mathrm G}
=P_+\rho P_++P_-\rho P_-+P_0\rho P_0,
\tag{15}
$$

with the zero projection included at its isolated holonomy point. In the present grade- and Cartan-diagonal class this is also the density $Z^2$ in (6). It has exactly the same grade probabilities as $\rho$. The finite number of sign blocks permits the bound

$$
\frac{a_\lambda}{\lambda^2}
\leq C_\varepsilon\operatorname{Tr}
\left(\rho^{\mathrm G}\frac{F_\lambda^\dagger F_\lambda}{L_0+1}\right),
\qquad
a_\lambda=\sum_\sigma\|[J_\lambda,K_\sigma]X\|^2.
\tag{16}
$$

Here and below trace notation includes the holonomy integral. The exact factor $\lambda$ cancels the electric inverse square. Thus there is no inverse-wall remainder in (16). At a wall where $\lambda=0$, the instrument commutes with the enhanced stabilizer.

Pauli filling gives an operator bound for the covariant annihilation occupation,

$$
\mathcal N_{\mathrm{cov}}\leq C\sqrt{L_0+1}.
$$

The finitely many soft zero-mode occupations are included in this bound. Summing (16) gives

$$
\sum_{\lambda>0}\frac{a_\lambda}{\lambda^2}
\leq C_\varepsilon e_L.
\tag{17}
$$

Through the fixed physical splitting scale, the retained positive electric budget bounds $\sum d_\lambda/\lambda^2$ uniformly. Equation (13) and Cauchy–Schwarz therefore bound the change of those terms by

$$
C_\varepsilon s_L\bigl(e_L+\sqrt{e_L}\bigr).
\tag{18}
$$

This includes the soft root terms with their exact covariant denominators.

## The hard normal-ordered tail

For positive Fourier indices $n>M\asymp\ell$, the root shifts are uniformly harmless. Set

$$
u_n=\operatorname{Tr}\left(\rho\sum_aJ_{-n}^aJ_n^a\right),
\qquad
b_n=\operatorname{Tr}\left(
\rho^{\mathrm G}\frac{\sum_aF_{-n}^aF_n^a}{L_0+1}\right).
\tag{19}
$$

The divided-difference bound, the affine central term, Sugawara, and the free-fermion grade identity give

$$
a_n\leq C_\varepsilon n^2b_n,
\qquad d_n\leq4u_n+Cn,
\qquad
\sum_nu_n\leq C(1+\ell^2),
\qquad
\sum_nnb_n\leq C.
\tag{20}
$$

The last bound uses $\rho^{\mathrm G}$ rather than $\rho$, but their grade distributions agree. It is therefore independent of any unproved sign coherence of the input.

The tail of (13), divided by $s_L$, is at most a constant times

$$
\sum_{n>M}b_n
+\sum_{n>M}\frac{\sqrt{u_nb_n}}n
+\sum_{n>M}\sqrt{\frac{b_n}n}.
$$

The three terms obey, respectively,

$$
\sum_{n>M}b_n\leq\frac CM,
$$

$$
\sum_{n>M}\frac{\sqrt{u_nb_n}}n
\leq\left(\sum_nu_n\right)^{1/2}
\left(\sum_{n>M}\frac{b_n}{n^2}\right)^{1/2}
\leq\frac{C(1+\ell)}{M^{3/2}},
$$

$$
\sum_{n>M}\sqrt{\frac{b_n}n}
\leq\left(\sum_nnb_n\right)^{1/2}
\left(\sum_{n>M}n^{-2}\right)^{1/2}
\leq\frac C{\sqrt M}.
\tag{21}
$$

Thus the hard contribution is $o(s_L)$, and is $O(s_L\ell^{-1/2})$ when $M$ is a fixed multiple of $\ell$. This estimate concerns the convergent normal-ordered difference. It does not assume a finite infinite-band raw electric budget.

## Radial and free terms

The smooth functions in (6) remove the rank-one sign jump. On each affine grade,

$$
\|\partial_hK_\sigma|_{V_\rho[q]}\|
\leq C_\varepsilon(q+1)^{-1/2}.
\tag{22}
$$

For large grades this follows by differentiating $G_h(G_h^2)^{-1/2}$ and using $|J_0^3|\leq C\sqrt{L_0+1}$. On the fixed low-grade transition it follows from smooth functional calculus. Hence

$$
a_{\rm rad}:=\sum_\sigma\int J(h)
\|\partial_hK_\sigma\,X\|^2\,dh
\leq C_\varepsilon e_L.
\tag{23}
$$

Hellinger contraction under the auxiliary dephasing applies to nearby holonomy points. Before dephasing,

$$
\partial_h(VXV^\dagger)
=VX'V^\dagger+V'XV^\dagger+VXV'^\dagger.
$$

The last two terms each have norm at most $\sqrt{a_{\rm rad}}$ after integration. Using the radial budget in (3), the increase of the radial form is consequently at most

$$
C_\varepsilon s_L(e_L+\sqrt{e_L}).
\tag{24}
$$

The free covariant one-chiral generator is a linear combination of $L_0$, $J_0^3$, and a scalar. It commutes with every $K_\sigma$. Its expectation is therefore preserved exactly. The common scalar subtraction, including any holonomy-dependent scalar, is also preserved pointwise by (7).

These estimates first apply on the inherited interior form core. The exact soft-charge divisibility, stabilizer covariance, radial bound, and convergent hard difference then extend the construction to the actual closed form domain. Weyl and periodic-gauge gluing are inherited by covariant functional calculus. Center exchanges the two branches instead of imposing a new gauge identification.

## An actual tangent comparison

Combine (18), (21), and (24), and then use canonical RMS merging of the two positive amplitudes. This gives

$$
\boxed{
q_{L,0}[Z]\leq
\sum_\sigma q_{L,0}[Y_\sigma]
\leq q_{L,0}[X]
+C_\varepsilon s_L\bigl(e_L+\sqrt{e_L}+\ell^{-1/2}\bigr).
}
\tag{25}
$$

For a tangent input, all terms on the last line beyond its ground energy are $o(s_L)$. Thus $Z$ is an actual positive neutral scalar-current tangent amplitude. In particular, the construction can start with the exact finite-circle current ground $X_L$ and produces states whose energies approach its true bulk density. This is stronger than comparison with the thermal trial density.

There is also an exact algebraic improvement. The only block on which the smooth instrument differs from a sharp sign instrument is the one-dimensional line $v$. Since $X$ commutes with grade and Cartan weight, its density is already scalar on that line and has no matrix elements connecting it to another block. The identity $f_+^2+f_-^2=1$ therefore leaves that density unchanged. Outside it, the instrument is precisely sign dephasing. Hence

$$
\boxed{[Z(h),G_h]=0,}
\tag{26}
$$

and $Z^2$ is the exact density (15), defined through the isolated kernel by continuity. The smooth instrument is a way of proving the form estimate; it does not introduce a residual sign-mixing error in $Z$.

This theorem does **not** assert $\Gamma_Q[Z]=\Gamma_Q[X]+o(L)$ or a monotonicity of that response under the sign instrument. Only the energy and structural statements in (25)–(26) are established. Under the separate hypothesis $\mu_0=0$, the complete saturation theorem applies to the new neutral tangent family and forces its fixed-band Gram density to vanish.

## The remaining cross-sign response

The individual branch pairings have vanishing physical-band density. Away from $v$, the same-sign identity

$$
P_\sigma F_n^aP_\sigma
=\frac{\sigma P_\sigma J_n^aP_\sigma}
{\sqrt{G_h^2|_{\rm out}}+\sqrt{G_h^2|_{\rm in}}}
\quad(n\ne0)
\tag{27}
$$

and Sugawara give the same estimate as in supercharge-support.md:

$$
\Gamma_M[A]\leq C\sqrt{M+1}\,\|A\|^2
\tag{28}
$$

for a positive grade-diagonal amplitude supported in one sign and orthogonal to $v$. The constants are uniform in $h$, since $G_h^2\geq c(L_0+1)$ on $v^\perp$. The proof uses Cauchy–Schwarz between the annihilation sum bounded by Sugawara and the creation sum bounded by that same term plus $CM$. The bounded zero modes contribute only $C\|A\|^2$.

Decompose $Y_\sigma=A_\sigma+y_\sigma P_v$. Its low-line squared norm is bounded by $p_0(X)$, the total grade-zero probability. A fixed physical-band mass superoperator has Hilbert-space norm at most $C_QL$. Consequently its cross contribution with this line is bounded by $C_QL\sqrt{p_0(X)}$. Combining this with (28), for each fixed $Q$,

$$
\boxed{
\frac{\Gamma_{Q,L}[Y_\sigma]}L
\leq C\sqrt{\frac QL}+\frac CL
+C_Q\sqrt{p_0(X)}
\longrightarrow0.
}
\tag{29}
$$

The physical covariant band weights are nonnegative and bounded, and include only $|n|\leq CQL+C$, so the unweighted estimate implies (29).

The branch overlap is confined to the same line:

$$
0\leq\tau_L:=\langle Y_+,Y_-\rangle
\leq\frac12p_0(X)\longrightarrow0.
\tag{30}
$$

Since $h_L\geq0$ on the full physical current space, (25) implies that each $\sqrt2Y_\sigma$ is tangent. Positivity also bounds the cross energy by the geometric mean of the two branch excesses. Thus

$$
W_\pm=
\frac{Y_+\pm Y_-}{\sqrt{1\pm2\tau_L}}
\tag{31}
$$

are tangent vectors with current-center characters $\pm1$. The vector $W_+$ is positive; $W_-$ need not be. Their construction does not assert a vanishing finite-circle current gap, because a bounded positive excitation energy is already subextensive.

Let $\Phi_{Q,L}$ denote the scalar positive mass map and define the nonnegative cross affinity

$$
\mathcal B_{Q,L}
=\langle Y_+,\Phi_{Q,L}(Y_-)\rangle\geq0.
\tag{32}
$$

The neutral positive response is exactly

$$
\Gamma_{Q,L}[W_+]
=\frac{\Gamma_{Q,L}[Y_+]+\Gamma_{Q,L}[Y_-]
+2\mathcal B_{Q,L}}{1+2\tau_L}.
\tag{33}
$$

Equations (29)–(30) show that its only possible nonzero limiting density is $2\mathcal B_{Q,L}/L$. The canonical output $Z$ has the same fixed-band limiting response as $W_+$, since their difference is confined to the vanishing low-line weight. If $\mu_0=0$, applying saturation to $W_+$ therefore forces

$$
\frac{\mathcal B_{Q,L}}L\longrightarrow0
\quad\text{for every fixed }Q.
\tag{34}
$$

A positive lower bound for (32) on one resulting actual tangent family would prove neutral nonvanishing. Center covariance, occupation, and the subextensive sign reduction do not supply that lower bound by themselves.

## Low-grade escape from the retained electric budget

For completeness, the inverse-grade input (4) has an elementary all-rank proof. Set $c_0=\kappa(N^2-1)$ and let $K_L\asymp_N gL$ be the retained positive-mode cutoff of [current-occupation.md](current-occupation.md). Its budget is

$$
\sum_{n=2}^{K_L}\frac{q_n(X)}{n^2}\leq C_{\rm soft},
\qquad q_n(X)=\sum_a\|[J_n^a,X]\|^2.
\tag{35}
$$

Let $\Pi_R$ project onto affine grades at most $R$, $X_R=\Pi_RX\Pi_R$, and $p_R=\|X_R\|^2$. For $n>R$,

$$
\Pi_R[J_n^a,X]=\Pi_RJ_n^aX-X_RJ_n^a.
$$

The second term has summed norm squared $c_0np_R$, since $J_n$ annihilates the low grades. The first sees only input grades $n,\ldots,n+R$. Sugawara bounds its squared norm by $C_Nn p_{[n,n+R]}$. Hence

$$
q_n(X)\geq\frac{c_0n}{2}p_R-C_Nn p_{[n,n+R]}.
\tag{36}
$$

For each input grade, at most $R+1$ windows in the sum over $n>R$ include it, and each factor $1/n$ is at most $1/(R+1)$. Therefore $\sum_{n>R}p_{[n,n+R]}/n\leq1$. Equations (35)–(36) give

$$
\boxed{
p_R\leq
\frac{2(C_{\rm soft}+C_N)}
{c_0\log[(K_L+1)/(R+1)]},
\qquad1\leq R<K_L.
}
\tag{37}
$$

Taking $R=\lfloor\sqrt{K_L}\rfloor$ shows, for every fixed $\beta>0$,

$$
\operatorname{Tr}\bigl(\rho(L_0+1)^{-\beta}\bigr)
\leq\frac{C_{N,\beta}}{\log(gL)}
+O_{N,\beta}((gL)^{-\beta/2}).
\tag{38}
$$

This estimate controls the probability of low grades rather than only the mean occupation. It applies to the whole normalized bounded-density grade-diagonal class, not only exact ground amplitudes.

## A logarithmic-square bound near the actual ground

The actual ground equation improves (37) at each fixed grade cutoff. The following statement holds at every rank. Let $X$ be positive, neutral, grade diagonal, normalized, and initially in the operator domain, with

$$
\|h_LX\|\leq\eta s_L.
\tag{39}
$$

Choose an alcove cutoff $\chi$ supported away from the affine wall while allowing the ordinary Weyl walls. In affine barycentric coordinates, one may take $\chi=1$ where $t_0\geq1/N$ and $\chi=0$ where $t_0\leq1/(2N)$. All remaining singular currents on this patch have Fourier index zero and preserve affine grade. Nonzero-mode coefficients are bounded by $Cs_L/n^2$.

On the grade-diagonal Hilbert space, the off-diagonal current-jump operator from grades at most $R$ to higher grades has norm at most $C_{N,R}s_L$ on this patch. Indeed, $\|J_{-n}\Pi_q\|^2\leq C_{N,R}(n+1)$ for $q\leq R$. Each output grade receives at most $R+1$ input grades, so orthogonality of distinct output grades makes the squared tail summable as $\sum n^{-2}$. The zero-mode singular terms, radial operator, free operator, and scalar terms have no low-to-high grade block. Thus no inverse-wall coefficient occurs in this off-diagonal estimate.

Set $U=\chi X_R$. For $n>R$, $J_nU=0$ and the central term gives $q_n(U)=c_0n\|U\|^2$. The retained positive band and the extensive ground upper bound imply

$$
h_L[U]\geq
s_L\left[c_N\log\frac{K_L}{R+2}-C_N\right]\|U\|^2.
\tag{40}
$$

Test (39) weakly against $\chi^2X_R$. The off-diagonal grade term is at most $C_{N,R}s_L\|U\|$. The residual contributes at most $\eta s_L\|U\|$. The radial IMS error has the same linear bound: choose $\chi\geq0$ smooth, so $|\nabla\chi|^2\leq C\chi$, and use

$$
\int J|\nabla\chi|^2\|X_R\|^2
\leq C\|\chi X_R\|\|X_R\|
\leq C\|U\|.
\tag{41}
$$

Equations (40)–(41) therefore give

$$
\|\chi X_R\|
\leq\frac{C_{N,R}(1+\eta)}{\log(gL)}
\tag{42}
$$

for sufficiently large $gL$, with the threshold allowed to depend on $R$.

The $N$ center rotations cover the alcove by these patches. Current-center invariance transports each patch estimate to the base patch. Spectral flow sends $L_0$ to $L_0-\lambda\cdot J_0$ plus a scalar. The zero-mode Sugawara bound consequently sends a fixed grade cutoff into another fixed cutoff $R'(N,R)$. Applying (42) with that cutoff on each patch proves

$$
\boxed{
p_R(X)\leq
\frac{C_{N,R}(1+\eta)^2}{\log^2(gL)}.
}
\tag{43}
$$

For the exact current ground, $\eta=0$. No asymptotic formula for the common scalar $c_L$ was used.

Finally, for a form-domain input with $h_L[X]\leq\delta s_L$, apply the established positive smoothing $e^{-h_L/s_L}$ and normalize. It preserves center and grade diagonality, changes $X$ by at most $C\sqrt\delta$ in norm, and has residual (39) with $\eta\leq C\sqrt\delta$. Thus

$$
\boxed{
p_R(X)\leq\frac{C_{N,R}}{\log^2(gL)}+C\delta,
\qquad0\leq\delta\leq\delta_0.
}
\tag{44}
$$

The constants are not asserted uniform in $R$. Equation (38) remains the convenient uniform inverse-grade input for the sign instrument; (43)–(44) provide a sharper fixed-cutoff estimate near the actual ground.

## Remaining dynamical question

The new comparison reaches the true tangent energy density and preserves the full gauge domain and neutral center condition. It reduces the mass problem to the cross-sign affinity (32), rather than evaluating a thermal ansatz or excluding only a fixed support code. The construction also explains why occupying high grades and suppressing the same-sign fermion Gram are compatible: those same-sign sandwiches are controlled by a current divided by the square root of the grade.

What is still absent is an extensive lower bound for the cross-sign pairing of the center-related branches. The zero-neutral-minimum hypothesis would make that pairing vanish on the new actual tangent family by (34), but no contradiction with the current, radial, or center equations has been derived. The sine coefficient and strict bulk nonvanishing remain open.
