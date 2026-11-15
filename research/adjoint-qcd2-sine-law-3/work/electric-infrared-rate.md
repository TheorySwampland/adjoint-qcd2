# A quantitative infrared electric bound

Date: 2026-11-15. Status: a power-law refinement of [electric-infrared-tightness.md](electric-infrared-tightness.md), using a long one-sided exponential exterior mean and a signed-kernel recurrence; awaiting independent review. For every fixed exponent below one, the complete electric covariance has a uniform finite-circle infrared bound with an explicit excess-density term. The proof retains the negative part of the covariance kernel and the actual rotor atom. It uses no mass gap or KMS assumption and does not identify a physical charged winding or a primary transport operator.

## Ensemble and result

Fix \(N\) and \(g>0\). Use the ordinary neutral positive ensembles admitted by exterior-electric-metric.md, with translation and parity averaging retained. Put

$$
\bar E_L=\sum_jp_{L,j}q_{0,L}^{\rm loc}[P_{L,j}],
\qquad
\eta_L=\frac{\bar E_L-E_*(L)}{g^2L}\geq0.
\tag{1}
$$

Assume a fixed upper bound on \(\eta_L\); all constants below are uniform on that class. Tangent families have \(\eta_L\to0\). Denote their complete parallel-frame electric covariance by \(\tau_L\), as in electric-infrared-tightness.md. It includes the Cartan rotor atom at zero and the positive nonzero covariant-current weights. No exact covariant Gauss zero mode is inverted.

For every fixed \(0<\gamma<1\), there is a finite constant \(C_{N,\gamma}\), also depending on the stated energy-density bound, such that for all sufficiently large \(gL\) and every \(\varepsilon\geq0\),

$$
\boxed{\qquad
\tau_L([-\varepsilon,\varepsilon])
\leq C_{N,\gamma}
\left[
\left(\frac{\varepsilon}{g}\right)^\gamma
+(gL)^{-\gamma}+\eta_L
\right].
\qquad}
\tag{2}
$$

Constants are not optimized and need not remain bounded as \(\gamma\uparrow1\). In particular, the endpoint exponent one is not claimed.

## Bounded finite-size energy error

The required finite-size bound follows from the existing massless physical sewing, with its common local scalar. Freshly apply the two-input, two-output construction of [two-output-sewing.md](../../adjoint-qcd2-sine-law-2/work/two-output-sewing.md) to independent translation-averaged ordinary massless ground circles. Retain a fixed admissible short output of circumference \(b\asymp g^{-1}\), large enough for all comparison and absorption collars. The other output has circumference \(L_1+L_2-b\). Uniform fixed-\(g\) collar moments and the complete scalar cancellation give

$$
E_*(L_1+L_2-b)+E_*(b)
\leq E_*(L_1)+E_*(L_2)+C_0.
\tag{3}
$$

The four input/output lengths have the same total. Thus the common vacuum-energy density cancels exactly in this comparison. This is a newly directed joining operation; no dephasing or absorption channel is inverted, and no positive-mass collar constant is sent to zero mass.

Set \(C_{\rm j}=C_0-E_*(b)\). Iterating (3) on independent circles of circumference \(R\), for \(R\) above the fixed collar threshold, yields

$$
E_*\bigl(n(R-b)+b\bigr)
\leq nE_*(R)+(n-1)C_{\rm j}.
\tag{4}
$$

Divide by the circumference and let \(n\to\infty\). The accepted bulk limit gives
\(E_*(R)\geq e_*(R-b)-C_{\rm j}\).
Conversely, the no-subtraction instance of the actual canonical block comparison, exterior-electric-metric.md equation (9), gives \(E_*(R)\leq e_*R+C_{\rm cut}\) by sending the input circumference to infinity at fixed \(R\). Consequently

$$
\boxed{\qquad
|E_*(R)-e_*R|\leq C_{N,g}
\qquad(R\geq R_0).
\qquad}
\tag{5}
$$

With every collar length proportional to \(g^{-1}\), massless scaling gives \(R_0=c_N/g\) and \(C_{N,g}=C_Ng\). A change of common scalar density leaves the difference in (5) unchanged.

## An exterior mean with a controlled negative part

Place the protected core \(J_R\) immediately to the left of zero, with length \(r_R=R-O(g^{-1})\) and \(r_R/R\in[1/2,1]\). Its fixed collars lie a distance \(O(g^{-1})\) from its ends. Choose a nonnegative \(\zeta\in C_c^\infty((2,3))\) with integral one and write \(\zeta_R(x)=R^{-1}\zeta(x/R)\).

Let \(K>1\) be a dimensionless constant to be chosen. The ideal exterior profile is the convolution of \(\zeta_R\) with the one-sided exponential of width \(KR\):

$$
h_{KR}(x)=\frac{e^{-x/(KR)}}{KR}\,\mathbf1_{x\geq0},
\qquad b_{R,K}=\zeta_R*h_{KR}.
\tag{6}
$$

Its support is outside the full retained interval. It is smooth, but initially has an infinite tail. We will truncate that tail before applying the finite-circle channel.

Use the Fourier convention \(\widehat f(p)=\int e^{ipx}f(x)\,dx\), and put

$$
u=KRp,\qquad
a_R(p)=\frac1{r_R}\int_{J_R}e^{ipx}\,dx,
\qquad
c_R(u)=a_R\!\left(\frac{u}{KR}\right)
\overline{\widehat\zeta(u/K)}.
\tag{7}
$$

Then \(\widehat b_{R,K}(p)=\widehat\zeta(u/K)/(1-iu)\). The ideal kernel from the actual electric subtraction is exactly

$$
k^\infty_{R,K}(p)
=\frac{2\operatorname{Re}c_R(u)
+2u\operatorname{Im}c_R(u)-|\widehat\zeta(u/K)|^2}
{1+u^2}.
\tag{8}
$$

The relative displacement entering \(c_R\) is a random variable in \([2,4]\), in units of \(R\). Thus, uniformly in \(r_R/R\),
\(\operatorname{Re}c_R(u)\geq1-Cu^2/K^2\) and
\(u\operatorname{Im}c_R(u)\geq-Cu^2/K\).
Since \(|\widehat\zeta|\leq1\),

$$
k^\infty_{R,K}(p)
\geq\frac1{1+u^2}-\frac{C}{K}.
\tag{9}
$$

This lower bound is deliberately signed. The positive Lorentzian is exact only when the activation and core are collapsed relative to the exponential width. For large \(|u|\), the smooth activation supplies the additional bound

$$
|k^\infty_{R,K}(p)|
\leq\frac{C_s}{1+|u|}
\left(1+\frac{|u|}{K}\right)^{-s}
\qquad(s>0).
\tag{10}
$$

Now choose a fixed smooth cutoff \(\chi_M\), equal to one on \([0,M]\), zero on \([M+1,\infty)\), and between zero and one, with transition derivatives bounded independently of \(M\). Replace (6)'s exponential by

$$
h_{KR,M}(x)
=\frac{e^{-x/(KR)}\chi_M(x/(KR))}
{KR\,Z_M}\mathbf1_{x\geq0},
\qquad
Z_M=\int_0^\infty e^{-s}\chi_M(s)\,ds.
\tag{11}
$$

Thus \(1-e^{-M}\leq Z_M\leq1\). The normalized exterior mean
\(b_{R,K,M}=\zeta_R*h_{KR,M}\)
is smooth and compactly supported in \([2R,(3+K(M+1))R]\), entirely outside the retained input interval.

If \(H_M(u)\) denotes the Fourier transform of the normalized exponential factor in its scaled variable, then

$$
\left|H_M(u)-\frac1{1-iu}\right|
\leq\frac{C e^{-M}}{1+|u|}.
\tag{12}
$$

For \(|u|\leq1\) this follows from the omitted mass and normalization. For \(|u|>1\), integrate the omitted tail once by parts; its derivative has \(L^1\) norm \(O(e^{-M})\). The normalization term is a multiple \(O(e^{-M})/(1-iu)\), so it has the same decay. This retains both errors rather than comparing an unnormalized truncated mean.

Let \(k_{R,K,M}\) be the actual kernel
\(2\operatorname{Re}(a_R\overline{\widehat b}_{R,K,M})-|\widehat b_{R,K,M}|^2\).
Equation (12) and the smooth activation imply

$$
|k_{R,K,M}-k^\infty_{R,K}|
\leq
\frac{C_s e^{-M}}{1+|u|}
\left(1+\frac{|u|}{K}\right)^{-s}.
\tag{13}
$$

All constants in (9)–(13) are uniform in sufficiently large \(R\). In particular the fixed collar correction to the core length causes no loss.

## A contracting signed-kernel recurrence

Fix \(0<\gamma<1\). Choose \(K\) and then \(M\), both finite and independent of \(L,R\), so that

$$
k_{R,K,M}(p)\geq a_0:=\tfrac14
\quad\text{when } |u|\leq1.
\tag{14}
$$

For \(j\geq0\), let \(q_j\) be an upper bound, divided by \(a_0\), for the negative part of this kernel on
\(2^j<|u|\leq2^{j+1}\), uniform in the permitted core-length ratios. Equations (9)–(10) show that the ideal negative part is at most \(C/K\) for \(1\leq|u|\leq K\), and at most \(C_sK^s/|u|^{s+1}\) beyond \(K\). Equation (13) controls the truncation error. Summing these dyadic bounds gives

$$
\boxed{\quad
\sum_{j\geq0}q_j\,2^{(j+1)\gamma}
\leq C_\gamma K^{\gamma-1}+C_\gamma e^{-M}.
\quad}
\tag{15}
$$

For the truncation term, \(\sum_j2^{j\gamma}/(1+2^j)<\infty\) is the reason for requiring \(\gamma<1\). Choose \(K,M\) sufficiently large that the right side is a number \(q_\gamma<1\). Then also \(q_0^{\rm tot}:=\sum_jq_j<1\). No positivity of \(k\) outside its first band has been assumed.

The exterior profile fits on the input circle whenever

$$
L\geq C_{\rm fit}\bigl(3+K(M+1)\bigr)R.
\tag{16}
$$

The canonical block comparison is a finite-circle inequality with a collar constant independent of \(L,R\) once this geometric condition holds. It does not require a many-output limit. Combining that comparison with (1) and (5) gives

$$
\int k_{R,K,M}(p)\,d\tau_L(p)
\leq C_N\left(\frac1{gR}+\frac1{gL}+\eta_L\right).
\tag{17}
$$

The original scalar subtraction is the same on both sides of the underlying energy inequality. The integral in (17) consists only of finite smoothed electric means.

Set \(m_L(s)=\tau_L([-s,s])\) and \(\varepsilon=(KR)^{-1}\). Condition (16) allows
\(\varepsilon_{\min}(L)\leq\varepsilon\leq\varepsilon_0\),
where \(\varepsilon_{\min}(L)=C_{K,M}/L\) and
\(\varepsilon_0=(KR_0)^{-1}\).
Equations (14)–(17), retaining every negative dyadic contribution, imply

$$
\boxed{\quad
m_L(\varepsilon)
\leq A_N\frac{\varepsilon}{g}+B_N\eta_L
+\sum_{j\geq0}q_jm_L(2^{j+1}\varepsilon).
\quad}
\tag{18}
$$

Constants here may depend on the now fixed \(K,M,\gamma\). The \(1/(gL)\) term has been absorbed into \(\varepsilon/g\) on this range.

The raw electric measure is not finite at arbitrarily high momentum, but its interval masses have the uniform bound

$$
m_L(s)\leq C_N\bigl[1+\log_+(s/g)\bigr],
\qquad s\geq g,
\tag{19}
$$

and a fixed bound on \(0\leq s\leq g\). Indeed, the retained positive band controls low momentum and the rotor. Above that band, \(q_n\leq C_N(a_n+n)\) and
\(\sum_na_n\leq C_N(1+g^2L^2)\)
bound the occupation contribution, while the affine central sum is harmonic. Bounded covariant root shifts affect only the constants. Equation (19) justifies summing the negative tails in (18); an unweighted finite total electric variance is never assumed.

Choose \(D_N\geq B_N/(1-q_0^{\rm tot})\), and put
\(u_L(s)=(m_L(s)-D_N\eta_L)_+\).
Subtracting the constant excess term from (18) gives

$$
u_L(\varepsilon)\leq
A_N\frac{\varepsilon}{g}
+\sum_{j\geq0}q_j u_L(2^{j+1}\varepsilon).
\tag{20}
$$

For any \(t\geq\varepsilon_{\min}(L)\), the number

$$
M_{L,t}=\sup_{s\geq t}
\frac{u_L(s)}{(s/g)^\gamma}
\tag{21}
$$

is finite by (19). On \(s\geq\varepsilon_0\), it has a uniform bound independent of \(L,t\). On \(t\leq s\leq\varepsilon_0\), (15) and (20) give

$$
\frac{u_L(s)}{(s/g)^\gamma}
\leq A_N(\varepsilon_0/g)^{1-\gamma}
+q_\gamma M_{L,t}.
\tag{22}
$$

Taking the supremum proves a bound on \(M_{L,t}\) independent of \(L,t\), since \(q_\gamma<1\). No finite bound on this ratio at zero was assumed. At \(t=\varepsilon_{\min}(L)\), it follows that
\(m_L(\varepsilon)\leq C_{N,\gamma}(\varepsilon/g)^\gamma+D_N\eta_L\)
for \(\varepsilon\geq\varepsilon_{\min}(L)\). For smaller \(\varepsilon\), monotonicity bounds its mass by the value at \(\varepsilon_{\min}(L)\). This proves (2), including the finite-circle term \((gL)^{-\gamma}\).

## Broad electric mean

Let \(c\) be any fixed Schwartz function. Apply (2) to the band \(|p|\leq R^{-1}\) and to successive dyadic annuli, and use the rapid decay of \(c(Rp)\). For \(R\geq g^{-1}\),

$$
\boxed{\quad
\int |c(Rp)|^2\,d\tau_L(p)
\leq C_{N,c,\gamma}
\left[(gR)^{-\gamma}+(gL)^{-\gamma}+\eta_L\right].
\quad}
\tag{23}
$$

This integral includes the rotor. On nonzero covariant current modes it is the inverse-square commutator measure weighted by the broad profile. Thus the standard-vector estimate for a broad asymptotic current seam has the square root of the right side of (23), whenever that seam is represented by the calibrated current construction. In the ordered tangent limit, its squared metric is \(O((gR)^{-\gamma})\).

The constants \(K,M\), the activation shape and the collar convention are fixed before any circumference limit. Equation (23) also allows a joint choice of increasing \(R\) and \(L\); geometric realization of a particular seam still has to respect its own supports and winding convention. The estimate does not replace that physical identification, does not determine a commutant phase, and does not turn a current path into a noninvertible primary transporter.
