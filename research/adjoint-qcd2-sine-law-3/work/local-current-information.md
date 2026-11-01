# Local current diffusion and binary information

Status: an all-rank estimate for finitely many actual smooth current directions, with the complete oscillator exterior retained. Over a fixed physical time, their isolated diffusion transfers only $O((gL)^{-1})$ probability out of an oscillator-parity code. Consequently its binary Holevo deficit is at most $O(\log(gL)/(gL))$. A corresponding statement for positive amplitudes retains the Hilbert–Schmidt return norm. This does not describe the full normal-ordered ground evolution, and the parity-coded inputs are not asserted to be physical tangent states.

## Actual current and its bounded odd part

Fix $N\geq2$ and write $d=N^2-1$. In a fixed Ramond current frame, use

$$
\{F_p^A,F_q^B\}=\delta^{AB}\delta_{p,-q},
\qquad (F_p^A)^\dagger=F_{-p}^A,
$$

and let $\Pi$ be parity of the nonzero oscillator modes. Thus $\Pi F_0^A\Pi=F_0^A$ and $\Pi F_n^A\Pi=-F_n^A$ for $n\ne0$. Put $P_\pm=(I\pm\Pi)/2$.

The full current modes are

$$
J_n^A=-\frac i2 f^{ABC}\sum_p:F_p^BF_{n-p}^C:.
$$

For $n\ne0$, precisely the two summands containing one zero mode are parity odd. Antisymmetry of $f^{ABC}$ and the CAR give

$$
(J_n^A)_{\rm o}=-if^{ABC}F_0^BF_n^C.
\tag{1}
$$

For a real smooth zero-mean profile $f$, set

$$
f_n=L^{-1}\int_0^Lf(x)e^{-2\pi inx/L}\,dx,
\qquad J^A(f)=\sum_{n\ne0}f_{-n}J_n^A=E^A(f)+O^A(f),
$$

where $E$ commutes with $\Pi$ and $O$ anticommutes with it. Equation (1), the bounded zero-mode Clifford algebra and Parseval imply

$$
\boxed{\quad
\|O^A(f)\|\leq C_N\frac{\|f\|_2}{\sqrt L}.
\quad}
\tag{2}
$$

The same all-rank argument gives a bounded commutator even though $E^A(f)$ itself is unbounded:

$$
\boxed{\quad
\|[E^A(f),O^A(f)]\|
\leq C_N\frac{\|f\|_\infty\|f\|_2}{\sqrt L}.
\quad}
\tag{3}
$$

To see (3) without estimating the norm of the full current, use its quadratic one-particle action. Up to the fixed color normalization it is multiplication by $f(x)\operatorname{ad}(T^A)$. Let $Q$ project onto constant one-particle functions, of dimension $d$. Its parity-odd block is

$$
B_{\rm o}=QB(I-Q)+(I-Q)BQ,
$$

of rank at most $2d$, with Hilbert–Schmidt norm bounded by $C_N\|f\|_2/\sqrt L$. Its even block satisfies $\|B_{\rm e}\|\leq C_N\|f\|_\infty$. Hence $[B_{\rm e},B_{\rm o}]$ has rank at most $4d$ and norm bounded by their product. Clifford quantization of a finite-rank skew matrix has operator norm bounded by a rank-dependent multiple of its matrix norm. The possible scalar term from normal ordering is zero here: the commutator is parity odd, while a scalar is even. This proves (3).

One can first make this calculation with a symmetric finite CAR cutoff containing the zero block. Compression does not increase the multiplication-operator norm, and the odd block still has uniformly bounded rank. The estimates therefore survive removal of that auxiliary cutoff on the smooth-current core. This is a bound for the full current, not a replacement by its finite-orbital compression.

For a fixed finite family of color profiles, the same bounds hold with a larger constant depending on the family and $N$. All constants are unchanged after tensoring an arbitrary exterior factor, including inputs entangled with that factor.

## Diffusion with the exterior retained

Consider the actual-current diffusion

$$
\dot\rho_t=-i[K,\rho_t]
-\frac12\sum_\mu\kappa_\mu[J_\mu,[J_\mu,\rho_t]],
\qquad \kappa_\mu\geq0,
\tag{4}
$$

where each $J_\mu$ is one of the full smooth currents above and the drift satisfies $[K,\Pi]=0$. At finite cutoff this is an ordinary random-unitary channel. The bounds below are uniform in that cutoff and apply to any limiting diffusion for which the same core approximation is available.

Let $\rho_0$ be any normalized positive density supported in $P_+$, and put

$$
p(t)=\operatorname{Tr}(P_-\rho_t),\qquad
\epsilon_\mu=\|O_\mu\|,\qquad
c_\mu=\|[E_\mu,O_\mu]\|,
$$

$$
a=\sum_\mu\kappa_\mu\epsilon_\mu^2,
\qquad b=\sum_\mu\kappa_\mu c_\mu.
\tag{5}
$$

The commutator algebra gives

$$
[J_\mu,[J_\mu,\Pi]]
=2([E_\mu,O_\mu]+2O_\mu^2)\Pi.
$$

Consequently

$$
p'(t)=\sum_\mu\kappa_\mu
\left\{\operatorname{Tr}(\rho_tO_\mu^2\Pi)
+\frac12\operatorname{Tr}(\rho_t[E_\mu,O_\mu]\Pi)\right\}.
\tag{6}
$$

The first term is at most $\epsilon_\mu^2$. The operator $[E_\mu,O_\mu]\Pi$ is Hermitian and parity odd. Positivity of the $2\times2$ parity-block density, or Cauchy–Schwarz in its purification, gives

$$
|\operatorname{Tr}(\rho_t[E_\mu,O_\mu]\Pi)|
\leq2c_\mu\sqrt{p(t)(1-p(t))}.
$$

Therefore

$$
p'(t)\leq a+b\sqrt{p(t)},\qquad p(0)=0.
$$

The function $(\sqrt{at}+bt/2)^2$ is a supersolution. Scalar comparison, initially with a positive regularization at $t=0$, yields

$$
\boxed{\quad
p(t)\leq q(t):=\left(\sqrt{at}+\frac{bt}{2}\right)^2.
\quad}
\tag{7}
$$

No current norm or exterior energy moment appears in (7). The commutator estimate (3) is essential for multiple noncommuting diffusion directions; applying a single-current Gaussian estimate separately at infinitesimal Trotter times would not by itself control their accumulation.

A bounded parity-odd unitary drift can also be included: its contribution is at most $2\|K_{\rm o}\|\sqrt p$, so replace $b$ by $b+2\|K_{\rm o}\|$. An uncontrolled odd drift is outside the estimate.

## Physical scale

The inherited [current extraction](../../adjoint-qcd2-sine-law-2/work/current-refresh.md) supplies actual smooth directions with rates $\kappa_\mu=O_N(g^2\ell)$ for a fixed profile family of width $\ell$. For fixed-shape profiles, $\|f_\mu\|_2^2=O(\ell)$ and $\|f_\mu\|_\infty=O(1)$. Thus

$$
a\leq C_N\frac{g^2\ell^2}{L},
\qquad
b\leq C_Ng^2\ell\sqrt{\frac\ell L}.
$$

For $\ell=c_\ell/g$ and $0\leq t\leq c_t/g$, with fixed $c_\ell,c_t$,

$$
\boxed{\quad p(t)\leq\frac{C_{N,c_\ell,c_t}}{gL}.\quad}
\tag{8}
$$

The total local current rate remains $O(g)$. Its oscillator-parity transfer is smaller because the only parity-odd current terms contain the normalized global zero mode.

## Binary Holevo deficit

Let $U=U^\dagger$, $U^2=I$, and $\Pi U\Pi=-U$. A normalized real Majorana packet with no zero-mode component has this property. Put $\sigma_t=U\rho_tU$ and

$$
\chi_t=D\left(\rho_t\middle\Vert\frac{\rho_t+\sigma_t}{2}\right),
\qquad \delta_t=\log2-\chi_t.
$$

The symmetry under $U$ makes $\chi_t$ the Holevo information of the equal-prior binary ensemble $\{\rho_t,\sigma_t\}$. Measuring oscillator parity produces the two classical distributions $(1-p,p)$ and $(p,1-p)$. Their mutual information is $\log2-h_2(p)$, where

$$
h_2(p)=-p\log p-(1-p)\log(1-p).
$$

Data processing for this measurement therefore gives

$$
\boxed{\quad
0\leq\delta_t\leq h_2(p(t)).
\quad}
\tag{9}
$$

For $q(t)\leq1/2$, the upper bound is $h_2(q(t))$. In particular, (8) implies

$$
\delta_t=O_N\left(\frac{\log(gL)}{gL}\right).
\tag{10}
$$

The same parity information bounds the actual primary affinity from above. Insert $P_++P_-=I$ between the square roots and apply Hilbert–Schmidt Cauchy–Schwarz separately to the two terms:

$$
\Gamma_t=\operatorname{Tr}\sqrt{\rho_t}\sqrt{\sigma_t}
\leq\sum_{\eta=\pm}
\sqrt{\operatorname{Tr}(P_\eta\rho_t)
\operatorname{Tr}(P_\eta\sigma_t)}
=2\sqrt{p(t)(1-p(t))}.
\tag{11}
$$

Thus an input-independent fixed positive entropy deficit or affinity cannot follow from this isolated local diffusion. Equations (9)–(11) keep the entire exterior state and its record of the parity label; no exterior reset is used.

## Positive amplitude and return normalization

The ground-state current cone acts on positive Hilbert–Schmidt amplitudes, so the distinction between evolving $\rho$ and evolving $X=\sqrt\rho$ must be retained.

The estimate extends to a parity-preserving nonnegative killing drift. Let

$$
\mathcal L(Y)=-i[K,Y]-\{h,Y\}
-\frac12\sum_\mu\kappa_\mu[J_\mu,[J_\mu,Y]],
\qquad h\geq0,\quad [h,\Pi]=[K,\Pi]=0.
\tag{12}
$$

Its finite-cutoff path representation is $\mathcal S_t(Y)=\mathbb E(V_tYV_t^\dagger)$, with $V_t$ a contraction. For a normalized vector initially in $P_+$, the expected leaked squared norm obeys the same inequality as (6): the killing contribution is nonpositive, and the total expected norm is at most one. Therefore

$$
P_+\mathbb E(V_t^\dagger P_-V_t)P_+\leq q(t)P_+.
\tag{13}
$$

Now take $X\geq0$, $\|X\|_2=1$, $X=P_+XP_+$, and set $Y_t=\mathcal S_t(X)$ and $r_t=\|Y_t\|_2$. Jensen in Hilbert–Schmidt norm, the contraction property and (13) imply

$$
\begin{aligned}
\|P_-Y_t\|_2^2
&\leq\mathbb E\|P_-V_tXV_t^\dagger\|_2^2\\
&\leq\mathbb E\|P_-V_tX\|_2^2\\
&=\operatorname{Tr}\left[X^2\mathbb E(V_t^\dagger P_-V_t)\right]
\leq q(t).
\end{aligned}
$$

The normalized chiral density associated with this amplitude is $\widehat\rho_t=Y_t^2/r_t^2$. Hence

$$
\boxed{\quad
\operatorname{Tr}(P_-\widehat\rho_t)\leq\frac{q(t)}{r_t^2}.
\quad}
\tag{14}
$$

Equations (9) and (11) apply with this normalized leakage. A return bound $r_t\geq r_*>0$ therefore retains the scaling (10), with a changed constant. No such return bound is asserted for arbitrary parity-coded inputs. Dropping $r_t$ would incorrectly transfer a trace-preserving density estimate to the normalized ground-amplitude problem.

## Scope in the gauge theory

The extracted directions in (4) and (12) are genuine full currents; no one-leg or exterior current term is compressed away. The statement nonetheless concerns their isolated diffusion under the stated parity-preserving drift. The physical current-cone generator also contains the retained normal-ordered killing, all remaining currents, and the rotor. They cannot be replaced by (12) without proving the corresponding operator/form split and parity conditions. A positive form extraction of a current jump alone does not justify that replacement.

Moreover, oscillator parity is defined in the chosen Ramond frame. Holonomy-dependent frames, Weyl-wall domains and calibrated center spectral flow can move the zero/nonzero mode split. A rotor extension of this estimate requires a globally defined parallel parity projection, or explicit bounds on its covariant derivatives and transition terms. This note does not supply those bounds. The fixed-frame parity code need not satisfy the physical center gluing or Gauss law and is not claimed to be tangent. The separate exclusion of certain physical parity-supported tangent families is compatible with this result.

The conclusion is limited but quantitative: finitely many extracted smooth local current directions do not themselves erase an oscillator-parity record on time scale $g^{-1}$. A positive mass witness must use additional physical dynamics, a state-specific bound excluding that record, or a mechanism involving more than this finite local noise family.
