# Uniform operator norm on a thermal current vector

Date: 2026-10-30. Status: an exact thermal-current covariance identity and an operator-domain estimate at fixed trivial holonomy. For thermal scale $s=\tau/(gL)$, the normalized vector has Hamiltonian norm $O_{N,\tau}(g^2L)$, not merely energy expectation of that order. The common local scalar subtraction is retained. A global holonomy section, rotor, and center projection require their own domain estimates; this note does not silently add them to the fixed-fiber result.

## Fixed-fiber statement

Let $V_\rho$ be the adjoint Ramond affine module, with $d=N^2-1$, and use a current normalization

$$
[J_n^a,J_m^b]=if^{ab}{}_cJ_{n+m}^c+\kappa n\delta^{ab}\delta_{n+m,0},
\qquad
f^{acd}f^{bcd}=C_{\mathrm{adj}}\delta^{ab}.
$$

The constants $\kappa,C_{\mathrm{adj}}>0$ are fixed by the chosen normalization. Put $A_n=\sum_aJ_{-n}^aJ_n^a$ for $n>0$. Consider the fixed-holonomy current operator on Hilbert–Schmidt representatives,

$$
HX=\frac aL\{L_0,X\}
+bg^2L\sum_{n>0}\frac{\{A_n,X\}-\sum_a(J_{-n}^aXJ_n^a+J_n^aXJ_{-n}^a)}{n^2}
+c_{\mathrm{loc}}(L,g)X,
\tag{1}
$$

where $a,b>0$ are fixed convention constants. This is the normal-ordered current expression used in [current-cone.md](current-cone.md), specialized to trivial holonomy. For

$$
X_s=e^{-sL_0},\qquad \widehat X_s=X_s/\|X_s\|_{\mathrm{HS}},
$$

one has $X_s\in D(H)$ for every $s>0$. In a physical local scalar convention,

$$
c_{\mathrm{loc}}(L,g)
=b\kappa d\,g^2L\log(gL)+O_N(g^2L)+O_N(L^{-1}).
\tag{2}
$$

For every fixed $\tau>0$, and all sufficiently large $gL$,

$$
\boxed{\quad
\|(H-E_*)\widehat X_{\tau/(gL)}\|_{\mathrm{HS}}
\leq C_{N,a,b,\tau}g^2L
\quad}
\tag{3}
$$

whenever $|E_*|\leq C_Ng^2L$. The scalar $E_*$ may be any number with this bound; (3) does not identify the fixed-fiber vector with a global ground state.

## Thermal two- and three-current identity

Write $\beta=2s$ and $\omega_\beta(B)=\operatorname{Tr}(e^{-\beta L_0}B)/Z_\beta$. Color invariance gives

$$
\omega_\beta(J_r^aJ_{-r}^b)=\delta^{ab}C_\beta(r),
\qquad
C_\beta(r)=\frac{\kappa r}{1-e^{-\beta r}}\quad(r\ne0).
\tag{4}
$$

At zero mode, define instead

$$
C_\beta(0)=c_0(\beta):=\omega_\beta((J_0^a)^2).
$$

There is no assumption that $c_0(\beta)=\kappa/\beta$. The actual horizontal-color variance must be retained.

Thermal cyclicity and $[L_0,J_r]=-rJ_r$ give $\omega_\beta(J_rB)=e^{\beta r}\omega_\beta(BJ_r)$. For $r\ne0$ and $r+t+u=0$, commuting the rightmost $J_r$ back to the left therefore yields

$$
\boxed{\quad
\omega_\beta(J_r^aJ_t^bJ_u^c)
=-if^{abc}\frac{C_\beta(t)-C_\beta(-u)}{1-e^{-\beta r}}.
\quad}
\tag{5}
$$

Central terms multiplying one-current expectations vanish by color invariance. Formula (5) remains valid when $t$ or $u$ is zero, with the actual value $c_0(\beta)$.

## Exact covariance of the annihilation sums

Let $q_n=e^{-\beta n}$. Moving $J_{-n}$ around the trace gives

$$
(1-q_n)\omega_\beta(A_nA_m)
=q_n\kappa dn\,\omega_\beta(A_m)+q_n B_{nm},
$$

where

$$
B_{nm}=\sum_{a,b}\omega_\beta\left(J_n^a[J_{-m}^bJ_m^b,J_{-n}^a]\right).
$$

Expand the inner commutator. Its central term is $\kappa m\delta_{nm}J_{-m}^a$; its other two terms are

$$
if^{bac}\left(J_{-m}^bJ_{m-n}^c+J_{-(m+n)}^cJ_m^b\right).
$$

Using (4)–(5) and $\sum_{a,b,c}(f^{abc})^2=C_{\mathrm{adj}}d$ proves

$$
\boxed{\begin{aligned}
\operatorname{Cov}_\beta(A_n,A_m)
={}&\delta_{nm}\frac{\kappa^2d\,n^2q_n}{(1-q_n)^2}\\
&+\frac{C_{\mathrm{adj}}d\,q_n}{(1-q_n)^2}
\left[C_\beta(n-m)+C_\beta(-n-m)-2C_\beta(-m)\right].
\end{aligned}}
\tag{6}
$$

The covariance is symmetric in $n,m$; cyclicity of the trace makes this manifest before evaluation. Formula (6) includes the non-Abelian connected contribution and the zero-mode term on its diagonal.

## Uniform weighted second moment

Define

$$
c_n(s)=\frac{\cosh(sn)-1}{n^2},\qquad
T_s=\sum_{n>0}c_n(s)A_n,
\qquad
f_n(s)=\frac{c_n(s)\sqrt{q_n}}{1-q_n}
=\frac{\tanh(sn/2)}{2n^2}.
\tag{7}
$$

First, $\omega_\beta(A_n)=\kappa dnq_n/(1-q_n)$, so

$$
0\leq\omega_\beta(T_s)
=\frac{\kappa d}{2}\sum_{n>0}\frac{e^{-sn}\tanh(sn/2)}n
\leq\frac{\kappa d}{4}\frac{s}{e^s-1}\leq\frac{\kappa d}{4}.
\tag{8}
$$

For $0<s\leq1$, elementary splitting at $n=s^{-1}$ gives

$$
\sum_nf_n\leq C s\log(2/s),\qquad
\sum_nf_n^2\leq Cs^2,\qquad
\sum_nn^2f_n^2\leq Cs.
\tag{9}
$$

The first term of (6), after multiplication by $c_nc_m$, is bounded by the last sum in (9). For the non-Abelian diagonal, use

$$
|C_\beta(0)+C_\beta(-2n)-2C_\beta(-n)|
\leq c_0(\beta)+C_N/s.
$$

Its contribution is at most $C_N[s^2c_0(\beta)+s]$.

For $n>m$, all three arguments in the bracket of (6) are nonzero. Equation (4) gives

$$
|C_\beta(n-m)+C_\beta(-n-m)-2C_\beta(-m)|
\leq C_N[(n-m)+s^{-1}].
$$

Also

$$
c_nc_m\frac{q_n}{(1-q_n)^2}
=f_nf_m e^{-s(n-m)}\frac{1-q_m}{1-q_n}
\leq f_nf_m e^{-s(n-m)}.
$$

Since $e^{-sr}(r+s^{-1})\leq C/s$, both off-diagonal halves are bounded in absolute value by

$$
\frac{C_N}{s}\left(\sum_nf_n\right)^2
\leq C_Ns\log^2(2/s).
\tag{10}
$$

The Ramond branching used in [ramond-current-factor.md](ramond-current-factor.md) gives, up to a constant multiplicity,

$$
Z_\beta=e^{-\beta h_\rho}\prod_{r\geq1}(1+e^{-\beta r})^d.
$$

Differentiating this convergent product proves

$$
\omega_\beta(L_0)\leq C_Ns^{-2},\qquad
\omega_\beta(L_0^2)\leq C_Ns^{-4}.
\tag{11}
$$

The positive Sugawara decomposition gives $\sum_a(J_0^a)^2\leq C_NL_0$, hence $c_0(\beta)\leq C_Ns^{-2}$. Combining (6)–(11) yields the required uniform bound

$$
\boxed{\quad \omega_{2s}(T_s^2)\leq C_N,
\qquad 0<s\leq1.\quad}
\tag{12}
$$

The same estimates give absolute summability of the weighted covariance double series at each fixed $s>0$. Its tails, and the mean tails, tend to zero. Thus the partial sums $T_{s,R}X_s$ converge in Hilbert–Schmidt norm. This is stronger than a formal bound on the expectation of the Coulomb form.

## Hamiltonian action and physical scalar

The relations $J_nX_s=e^{-sn}X_sJ_n$ and $J_{-n}X_s=e^{sn}X_sJ_{-n}$ give exactly

$$
HX_s=\left[\frac{2a}{L}L_0-2bg^2L T_s+S_s\right]X_s,
\qquad
S_s=c_{\mathrm{loc}}(L,g)+b\kappa d\,g^2L\log(1-e^{-s}).
\tag{13}
$$

The free term is Hilbert–Schmidt by (11), the current term by (12), and the scalar series is convergent. The thermal vector is already in the current form domain by the exact regularized-gluing calculation in current-gluing-response.md. Equation (13), first tested against the finite-grade core and then extended by closure, therefore proves that $X_s\in D(H)$.

From (11)–(13),

$$
\|H\widehat X_s\|_{\mathrm{HS}}
\leq C_N\frac{a}{Ls^2}+C_Nbg^2L+|S_s|.
\tag{14}
$$

The scalar in (2) is necessary. With a physical momentum cutoff $\Lambda$, the index cutoff is $R\simeq\Lambda L/(2\pi)$. Replacing the index harmonic subtraction by the local subtraction at physical scale $g$ leaves the finite term $b\kappa d\,g^2L\log(gL)$, up to a fixed density and finite-circle scalar. At $s=\tau/(gL)$,

$$
gL(1-e^{-s})
=\tau\frac{1-e^{-s}}s
$$

is bounded above and below by positive constants depending only on $\tau$, once $s\leq1$. Thus (2) cancels the otherwise spurious $L\log L$ term in $S_s$, and $|S_s|\leq C_{N,\tau}g^2L$. Substitution into (14), followed by the stated bound on $E_*$, proves (3).

## Scope of extension

At a fixed regular holonomy, hard root-mode coefficients are comparable to $n^{-2}$, while zero-current drifts and finite scalars can be retained separately. A uniform bound over a holonomy support requires keeping its distance from any untreated soft wall fixed. A smooth compactly supported gauge-coordinate profile has rotor cost of order $g^2L$, but one must still implement the actual Weyl/center transitions and control normalization after projection.

None of those global steps is asserted by (3). The result needed here is the fixed-fiber operator norm with explicit uniform thermal constants. It can be used where that precise current model is the object being compared; it is not a nonzero bulk-condensate theorem.
