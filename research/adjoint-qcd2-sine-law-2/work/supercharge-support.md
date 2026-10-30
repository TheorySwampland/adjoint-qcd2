# Supercharge support and suppressed mass pairing

Date: 2026-10-29. Status: an exact construction in the SU(2) Ramond current model at trivial frozen holonomy, imposing global color neutrality but **no physical center-sector condition**. The sign of the free cubic supercharge supplies positive current amplitudes with vanishing physical-band mass density. Splitting a thermal amplitude between these two signs changes its current energy by only $O(g)$ at a fixed physical thermal scale, and hence leaves its bulk trial-energy density unchanged. This is a different support mechanism from oscillator parity, whose positive density cost was proved in [mass-saturation.md](mass-saturation.md). The current supercharge factor is center odd in a covariant full-theory realization; enforcing neutral center covariance can restore precisely the mass pairing suppressed by the frozen construction. No identification with a gauge-theory tangent family or with the actual ground energy is made.

## Free cubic algebra

Use three chiral Ramond fermions with

$$
\{F_n^a,F_m^b\}=\delta^{ab}\delta_{n,-m},
\qquad (F_n^a)^\dagger=F_{-n}^a,
\qquad
J^a=-\frac i2\epsilon^{abc}:F^bF^c:.
\tag{1}
$$

In this normalization the SU(2) level is two and the equal-color current central coefficient is one:

$$
[J_n^a,J_{-n}^a]=nI
\quad\text{for each }a.
$$

The free cubic field $G(z)=-i:F^1F^2F^3:(z)$ has the superconformal OPE

$$
G(z)G(w)\sim\frac1{(z-w)^3}+\frac{2T(w)}{z-w}.
$$

This follows by contracting the three independent fermions; $c=3/2$. Its self-adjoint Ramond zero mode consequently obeys

$$
\boxed{
G_0^2=K:=L_0-\frac1{16},
\qquad
\{G_0,F_n^a\}=J_n^a,
\qquad
[G_0,J_n^a]=-nF_n^a.
}
\tag{2}
$$

The second identity follows by contracting one fermion in the cubic field. The third also follows immediately from the second: $[G_0,\{G_0,F_n^a\}]=[G_0^2,F_n^a]=[L_0,F_n^a]=-nF_n^a$. These are the three-fermion specialization of the Kac–Todorov construction; its super-Virasoro algebra and fermion/current mixing OPE are recorded in [Dolan, *Free Fermion Constructions of Super Virasoro and Super Kac–Moody Algebras*, pp. 240–241, Eqs. (2), (4), (5)](https://s3.cern.ch/inspire-prod-files-e/e98da101ca3b097a0932b9f99b013bb0). No gauge-theory supersymmetry is assumed.

On the chiral current module $V_\rho$, the primary weight is $3/16$. Writing $q\geq0$ for the affine grade,

$$
K|_{V_\rho[q]}=K_qI,
\qquad K_q=q+\frac18>0.
\tag{3}
$$

The operator $G_0$ is defined grade by grade on the finite-dimensional grade spaces; (2) then makes its direct-sum closure self-adjoint. Set

$$
U=\operatorname{sign}G_0,
\qquad P_\sigma=\frac{I+\sigma U}{2},
\qquad \sigma\in\{+1,-1\}.
\tag{4}
$$

Both projections commute with $L_0$ and $J_0^a$. They therefore preserve positive scalar current amplitudes, spatial translation invariance, and the global color-singlet vector condition in the frozen model. They are not oscillator-parity projections.

For $n>0$, denote the grade-$q$ restriction of $P_\sigma$ by $P_\sigma(q)$. Equations (2) give the exact block identities

$$
P_\sigma(q-n)F_n^aP_\sigma(q)
=\frac{\sigma P_\sigma(q-n)J_n^aP_\sigma(q)}
{\sqrt{K_{q-n}}+\sqrt{K_q}},
\tag{5}
$$

$$
P_{-\sigma}(q-n)J_n^aP_\sigma(q)
=\frac{\sigma n P_{-\sigma}(q-n)F_n^aP_\sigma(q)}
{\sqrt{K_{q-n}}+\sqrt{K_q}},
\tag{6}
$$

when $q\geq n$; otherwise the annihilation block is zero. A fermion within one sign block is controlled by a current divided by the square root of the grade. A current changing the sign is controlled by $n$ times a fermion with the same denominator.

## Physical-band suppression for an arbitrary sign amplitude

Let $A\geq0$ be a normalized Hilbert–Schmidt amplitude such that

$$
[A,L_0]=0,\qquad A=P_\sigma AP_\sigma.
$$

For a positive-mode cutoff $M$, put

$$
\Gamma_M^+(A)=\sum_{n=1}^M\sum_a
\operatorname{Tr}(AF_n^aAF_{-n}^a).
\tag{7}
$$

All summands are nonnegative. Write $A_q$ for the grade block of $A$. Use (5), bound its denominator squared below by $K_q$, and apply Hilbert–Schmidt Cauchy–Schwarz across the grade, mode, and color indices. This gives

$$
\Gamma_M^+(A)\leq\sqrt{S_{\rm ann}S_{\rm cre}},
\tag{8}
$$

where the sign projections can be dropped in the upper bounds

$$
S_{\rm ann}\leq
\sum_q\sum_{1\leq n\leq\min(M,q)}
\frac{\operatorname{Tr}(A_q^2\sum_aJ_{-n}^aJ_n^a)}{K_q},
$$

$$
S_{\rm cre}\leq
\sum_p\sum_{n=1}^M
\frac{\operatorname{Tr}(A_p^2\sum_aJ_n^aJ_{-n}^a)}{K_{p+n}}.
\tag{9}
$$

The SU(2) Sugawara identity bounds $\sum_{n>0,a}J_{-n}^aJ_n^a$ by a fixed multiple of $L_0$. Since $L_0/K$ is bounded, $S_{\rm ann}\leq C$. In the creation term use $K_{p+n}=K_p+n$ and $\sum_aJ_n^aJ_{-n}^a=\sum_aJ_{-n}^aJ_n^a+3nI$. Its annihilation part is again bounded by a constant, and $n/K_{p+n}\leq1$. Thus

$$
\boxed{\Gamma_M^+(A)\leq C\sqrt{M+1}.}
\tag{10}
$$

The negative-mode pairing equals the positive-mode pairing by trace cyclicity. The three zero modes contribute at most $3/2$, since $(F_0^a)^2=I/2$ and Hilbert–Schmidt Cauchy–Schwarz applies. Therefore every such amplitude has

$$
\boxed{
\frac1L\sum_{|n|\leq QL,a}
\operatorname{Tr}(AF_n^aAF_{-n}^a)
\leq C\sqrt{\frac QL}+\frac CL
\longrightarrow0
}
\tag{11}
$$

for each fixed physical band $Q$. This result does not require thermal weights or an energy bound. It establishes the mass-suppression property of the support; it does not establish that applying the support projection preserves a given state's energy density.

## Thermal split and inverse-grade estimate

Let

$$
X_s=Z_s^{-1/2}e^{-sL_0},
\qquad Z_s=\operatorname{Tr}e^{-2sL_0},
\qquad A_{s,\sigma}=X_sP_\sigma,
\qquad s>0.
\tag{12}
$$

These are positive, mutually orthogonal amplitudes and $\sum_\sigma\|A_{s,\sigma}\|_2^2=1$. The corresponding normalized mixed physical vector state is

$$
\varrho_s^{\rm split}
=\sum_{\sigma:\,p_{s,\sigma}>0}
p_{s,\sigma}
\left|\frac{A_{s,\sigma}}{\sqrt{p_{s,\sigma}}}\right\rangle
\left\langle\frac{A_{s,\sigma}}{\sqrt{p_{s,\sigma}}}\right|,
\qquad p_{s,\sigma}=\|A_{s,\sigma}\|_2^2.
\tag{13}
$$

No lower bound on either sign probability is needed. Both signs occur in the full module, but their probabilities need not be computed.

Write $\langle B\rangle_s=\operatorname{Tr}(X_s^2B)$ and $v_s=\langle K^{-1}\rangle_s$. The Ramond character product gives

$$
Z_s=2e^{-3s/8}\prod_{r\geq1}(1+e^{-2sr})^3,
\qquad
\boxed{v_s\leq Cs^2\quad(0<s\leq s_0).}
\tag{14}
$$

Here is a direct proof of the inverse-grade bound. Under the product Gibbs measure, $K=1/8+\sum_{r,a}rN_r^a$. Use $K^{-1}=\int_0^\infty e^{-tK}\,dt$. For $0\leq t\leq s$, the modes $s^{-1}\leq r\leq2s^{-1}$ make the logarithmic derivative of $\langle e^{-tK}\rangle_s$ at most $-c/s^2$. Their number is of order $s^{-1}$ and each contributes order $s^{-1}$. Hence this part of the integral is at most $Cs^2$. For $t\geq s$, monotonicity of the oscillator factor gives the upper bound $e^{-c/s}e^{-(t-s)/8}$, whose integral is negligible. This proves (14) without estimating an inverse of the mean grade.

Put $\mathcal A_n=\sum_aJ_{-n}^aJ_n^a$ and $\mathcal N_n=\sum_aF_{-n}^aF_n^a$. Weighted thermal cyclicity and $K_{q+n}=K_q+n$ give

$$
\boxed{
\left\langle\frac{\mathcal A_n}{K}\right\rangle_s
\leq\frac{3n}{e^{2sn}-1}v_s,
\qquad
\left\langle\frac{\mathcal N_n}{K}\right\rangle_s
\leq\frac{3}{e^{2sn}+1}v_s.
}
\tag{15}
$$

For example, if $T_n=\langle K^{-1}\mathcal A_n\rangle_s$, moving $J_n$ through the thermal trace gives

$$
T_n=e^{-2sn}\left\langle(K+n)^{-1}(\mathcal A_n+3n)\right\rangle_s
\leq e^{-2sn}(T_n+3nv_s).
$$

The fermion calculation replaces $\mathcal A_n+3n$ by $3-\mathcal N_n$ and yields the second inequality in (15).

## Mass pairing of the thermal split

Define the total same-sign mass pairing at positive mode $n$ by

$$
f_n(s)=\sum_{\sigma,a}
\operatorname{Tr}(A_{s,\sigma}F_n^aA_{s,\sigma}F_{-n}^a).
$$

Thermal cyclicity and (5) imply

$$
f_n(s)\leq e^{sn}\left\langle\frac{\mathcal A_n}{K}\right\rangle_s
\leq\frac{3nv_s}{2\sinh(sn)}.
\tag{16}
$$

Since $\sum_{n\geq1}n/\sinh(sn)\leq C/s^2$, equations (14) and (16), together with the zero-mode bound, prove

$$
\boxed{
\Gamma(\varrho_s^{\rm split})
:=\sum_{\sigma}\sum_{n\in\mathbb Z,a}
\operatorname{Tr}(A_{s,\sigma}F_n^aA_{s,\sigma}F_{-n}^a)
\leq C.
}
\tag{17}
$$

The bound includes every momentum mode, not only a fixed physical band. The scalar-current mass expectation is proportional to $-\Gamma/L$, so this split family has vanishing bulk mass response.

## Exact current-energy loss

Use the normal-ordered frozen current Hamiltonian of [current-barrier.md](current-barrier.md), with constants $a,b>0$ retaining the kinetic and Coulomb normalization:

$$
HX=\frac aL\{L_0,X\}
+bg^2L\sum_{n>0}\frac{
\{\mathcal A_n,X\}
-\sum_a(J_{-n}^aXJ_n^a+J_n^aXJ_{-n}^a)
}{n^2}+c_LX.
\tag{18}
$$

The common scalar $c_L$ is retained. Since

$$
\sum_\sigma A_{s,\sigma}^2=X_s^2,
$$

the free term, every one-chiral anticommutator term, and the scalar have exactly the same expectation in $\varrho_s^{\rm split}$ and $X_s$. Only the cross-sign current jumps are removed. Define

$$
j_n^{\rm off}(s)=\sum_{\sigma,a}
\operatorname{Tr}(X_sP_{-\sigma}J_n^aX_sP_\sigma J_{-n}^a)\geq0.
\tag{19}
$$

Reversing the current order gives the same total by cyclicity. Thus the exact energy difference is

$$
\boxed{
D_s:=q(\varrho_s^{\rm split})-q(X_s)
=2bg^2L\sum_{n>0}\frac{j_n^{\rm off}(s)}{n^2}\geq0.
}
\tag{20}
$$

Use the opposite-sign identity (6) and then (15):

$$
j_n^{\rm off}(s)
\leq n^2e^{sn}\left\langle\frac{\mathcal N_n}{K}\right\rangle_s
\leq\frac{3n^2v_s}{2\cosh(sn)}.
\tag{21}
$$

Since $\sum_{n\geq1}\operatorname{sech}(sn)\leq C/s$, the final bound is

$$
\boxed{0\leq D_s\leq Cg^2Ls.}
\tag{22}
$$

All comparisons use the normal-ordered expression (18). No norm estimate on a separately divergent raw current commutator is used. For each fixed $s>0$, the thermal grade decay and the finite-grade Sugawara bound make the one-chiral form sum absolutely finite. The jump sums are bounded by the corresponding thermal sums, and (21) bounds their difference. Thus the sign amplitudes lie in the same renormalized form domain, and finite-grade approximation justifies (20) before its limit. The common ultraviolet scalar cancels because the total squared norm is one on both sides.

For any fixed dimensionless $\eta>0$, choose

$$
s=\frac{\eta}{gL}.
$$

The unsplit thermal family has bounded bulk energy density in the common scalar convention, as calculated in [current-gluing-response.md](current-gluing-response.md). Equations (17) and (22) therefore give

$$
\boxed{
\frac{\Gamma(\varrho_{\eta/(gL)}^{\rm split})}{L}\longrightarrow0,
\qquad
0\leq q(\varrho_{\eta/(gL)}^{\rm split})-q(X_{\eta/(gL)})\leq C_\eta g,
}
\tag{23}
$$

and in particular the split and unsplit families have the same limiting variational energy density. The unsplit family has a nonzero mass density of order $g$.

## Scope of the obstruction

The fixed oscillator-parity support penalty does not extend to all supports that suppress the fermion Gram density. The supercharge-sign construction removes the mass pairing at no bulk energy cost relative to the explicit thermal comparator. Its small opposite-sign current blocks depend on the occupied affine grades through (6), so the fixed zero-plus-mode-one bridge does not apply to this support.

This result does not show that a small-Gram state has zero excess density above the true frozen-model ground. The thermal variational density may exceed that ground density by a positive amount. It therefore does not disprove a ground-relative support penalty, although it rules out deriving such a penalty from the thermal comparison alone. Extending the construction from $X_s$ to an arbitrary positive ground amplitude would require new estimates for its off-diagonal blocks in the $G_0$ sign decomposition.

The full gauge problem has additional requirements. The free $G_0$ projection has not been made into a globally admissible section through holonomy, Weyl, and calibrated center transitions, and its radial-energy cost has not been bounded. Moreover, the cubic gauge-invariant current is anomalous at zero mass; [Klebanov–Pufu–Søgaard–Witten, Eq. (2.31)](https://arxiv.org/html/2507.17138v2) explicitly retains its electric-field source. No conservation of a massless gauge-theory supercharge is used here.

## Center covariance can restore the missing pairing

The center issue is stronger than an unestimated surface correction. In the SU(2) Clifford realization of [tangent-cone.md](tangent-cone.md), the odd Clifford generator $\gamma$ is reversed by the calibrated center action. A gauge-invariant cubic chiral field contains an odd number of fermions and has the factorization

$$
\mathcal G(h)=G_{\rm cur}(h)\otimes\gamma.
\tag{24}
$$

Here $G_{\rm cur}(h)$ denotes the covariant current factor, including any holonomy contribution required by the point-splitting convention. It has not been identified with the free $G_0$ used above. Since the full gauge-invariant field is center neutral, its current factor transforms with the opposite sign:

$$
\mathsf C_{\rm cur}G_{\rm cur}\mathsf C_{\rm cur}^{-1}=-G_{\rm cur}.
\tag{25}
$$

The notation includes the pullback on the holonomy coordinate. Thus its positive and negative spectral projections are exchanged, with any zero eigenspace treated separately. In particular, the frozen single-sign projection cannot be declared current-center neutral merely because it commutes with global color.

Suppose, to display the consequence algebraically, that a positive current-center invariant amplitude $X$ commutes with an invertible covariant $G_{\rm cur}$. Put $A_\pm=XP_\pm$. Its center projection as a scalar current amplitude is

$$
\frac12(A_++\mathsf C_{\rm cur}A_+)=\frac12(A_++A_-)=\frac X2.
\tag{26}
$$

Normalization restores the original scalar amplitude and its mass pairing. Alternatively, in $\mathrm{Cl}_1\cong\mathbb C\oplus\mathbb C$, the positive pair $(A_+,A_-)$ is center neutral because the current and Clifford exchanges compensate. The mass map exchanges the two Clifford components. Its pairing consequently uses

$$
\Gamma_{\rm cross}(X)
=\sum_{n,a,\sigma}\operatorname{Tr}
(A_\sigma F_n^aA_{-\sigma}F_{-n}^a),
\qquad
\Gamma(X)=\Gamma_{\rm same}(X)+\Gamma_{\rm cross}(X).
\tag{27}
$$

It uses the cross-sign term, whereas (17) suppressed the same-sign term. For the explicit frozen thermal comparator, $\Gamma_{\rm same}=O(1)$ and $\Gamma(X_s)$ is of order $s^{-1}$. Therefore the cross-sign term retains its nonzero bulk mass density. This observation does not construct the covariant thermal field, but it prevents interpreting the frozen support mechanism as a neutral-sector saturation construction.

Even constructing one zero-mass-response tangent branch would not imply that the neutral tangent minimum vanishes. A different tangent branch could have negative response. The [complete saturation theorem](mass-saturation.md) starts from a zero neutral minimum and forces every tangent band expectation to vanish. The present construction instead explains why a universal lower bound on every positive tangent amplitude would be stronger than the nonvanishing statement actually needed.

## Explicit covariant cubic and its center action

The preceding covariance statement can be made explicit in the standard SU(2) Ramond chart. Let $h\in[0,1]$ be the root holonomy shift, and define

$$
\boxed{
G_h=G_0-hF_0^3,
\qquad
K_h:=G_h^2=L_0-\frac1{16}-hJ_0^3+\frac{h^2}{2}.
}
\tag{28}
$$

The square follows from (2) and $(F_0^3)^2=I/2$. The term linear in the fermion is essential. Treating the point-split cubic as the holonomy-independent $G_0$ would miss it.

For a direct check of the center action, use $F_n^\pm=(F_n^1\pm iF_n^2)/\sqrt2$. The current-factor center intertwiner $S$ can be chosen with

$$
SF_n^+S^\dagger=-F_{n+1}^-,
\qquad SF_n^-S^\dagger=-F_{n-1}^+,
\qquad SF_n^3S^\dagger=F_n^3.
\tag{29}
$$

This is the Weyl reflection followed by one unit of spectral flow, with the additional fermion sign supplied by the calibrated multiplicity factor. Normal ordering the bilinear and cubic gives

$$
\begin{aligned}
SJ_0^3S^\dagger&=1-J_0^3,&
SL_0S^\dagger&=L_0-J_0^3+\frac12,\\
SF_0^3S^\dagger&=F_0^3,&
SG_0S^\dagger&=-G_0+F_0^3.
\end{aligned}
\tag{30}
$$

The last relation is also visible from $G=:J^3F^3:$: spectral flow supplies the extra $F_0^3$. Consequently

$$
\boxed{
SG_{1-h}S^\dagger=-G_h,
\qquad SK_{1-h}S^\dagger=K_h.
}
\tag{31}
$$

The current-center action on sections includes $h\mapsto1-h$. For $P_\pm(h)=\mathbf1_{(0,\infty)}(\pm G_h)$, it exchanges $P_+$ and $P_-$. A section supported globally in just one of these signs therefore cannot be current-center neutral unless it vanishes. For a covariant thermal amplitude $X_s(h)=c_s e^{-sK_h}$, with a common normalizing scalar $c_s$, the center projection is exactly

$$
P_{\mathcal C}\bigl(X_sP_+\bigr)
=\frac12X_s(P_++P_-)
=\frac12X_s
\quad\text{almost everywhere in }h.
\tag{32}
$$

The exceptional kernel described next occurs at one holonomy point and does not change this Hilbert-space identity. This supplies the explicit covariant instance of (26); neutral projection restores the complementary sign contribution.

## The center-fixed crossing is not an extensive radial barrier

Let $v$ be the no-oscillator primary vector with $J_0^3v=v/2$ and $F_0^3v=v/\sqrt2$. The primary Clifford relation gives $G_0v=v/(2\sqrt2)$, so

$$
G_hv=\frac{1/2-h}{\sqrt2}v,
\qquad K_hv=\frac{(h-1/2)^2}{2}v.
\tag{33}
$$

The positive free excitation costs above this line are generated by $h$, $1-h$, and the positive integer Cartan frequencies. Thus, on $v^\perp$,

$$
K_h\geq\frac{(h-1/2)^2}{2}+\min(h,1-h)
\geq\frac18,
\qquad 0\leq h\leq1.
\tag{34}
$$

The first lower bound is understood as the lowest nonzero excitation cost; at an endpoint its zero limit simply gives the two-dimensional primary ground space. Equation (34) is still valid there. Therefore $\operatorname{sign}G_h$ has only a rank-one discontinuity at $h=1/2$. Haar density is positive at that interior point. The unsmoothed thermal section $X_s(h)P_+(h)$ consequently fails the radial $H^1$ condition, despite its good frozen-holonomy form properties.

This failure cannot be used as a volume-uniform energy penalty. The normalized thermal weight $w_s$ of the line $v$ obeys

$$
w_s=\exp\!\left[-\frac{\pi^2}{8s}+O(\log s)\right]
\quad(s\downarrow0),
\tag{35}
$$

uniformly on the compact alcove. The coefficient follows from the three-fermion product character: $\log Z_s=\pi^2/(8s)+O(\log s)$, while the holonomy shift changes only the subleading term. Replace the scalar step on $v$ by a smooth transition across a fixed width $\varepsilon$, choosing complementary transitions under $h\mapsto1-h$. Its derivative contribution to the radial form is at most

$$
Cg^2L\,w_s/\varepsilon.
\tag{36}
$$

On $v^\perp$, the sign is smooth. Since $G_h$ preserves both affine grade and $J_0^3$, differentiation of $G_hK_h^{-1/2}$ can be performed on each finite joint block. Sugawara gives $|J_0^3|\leq C\sqrt{L_0+1}$; together with (34), this yields

$$
\left\|\partial_h\operatorname{sign}G_h
\big|_{V_\rho[q]\cap v^\perp}\right\|
\leq\frac C{\sqrt{q+1}}.
\tag{37}
$$

The inverse-grade thermal estimate is uniform under the bounded holonomy shift. The additional derivative square from this smooth part is therefore bounded by $Cg^2Ls^2$. The derivative of the underlying thermal amplitude itself has at most $Cg^2Ls$ cost, since its charge variance is $O(s^{-1})$. Applying the elementary Leibniz bound gives a radially admissible regularized sign section with radial form bounded by

$$
Cg^2L\left(s+s^2+\frac{w_s}{\varepsilon}\right).
\tag{38}
$$

At $s=\eta/(gL)$ and fixed $\varepsilon>0$, this is subextensive. Equations (36)–(38) address the radial form only; they do not replace the full electric-wall and physical-source checks needed for a gauge-theory construction. More decisively, regularizing the crossing does not make a single-sign section center neutral. The complementary center contribution in (32), and the resulting cross-sign mass pairing, remain.

The explicit covariance therefore narrows the remaining question. Center symmetry relates opposite sign blocks at reflected holonomy, but does not itself bound their fermion affinity from below. A proof of neutral nonvanishing still needs an extensive cross-sign overlap estimate for actual tangent amplitudes, or an admissible operation that lowers their energy when all those overlaps vanish.
