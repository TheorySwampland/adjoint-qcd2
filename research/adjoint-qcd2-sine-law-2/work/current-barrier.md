# Thermal current barrier and the ground-state grade tail

Date: 2026-10-29. Status: an exact thermal-operator calculation and a positive-grade tail bound for the current ground. Thermal operators give a one-sided energy barrier, but no scalar lower barrier. The actual faithful ground has an algebraic integrated grade tail and therefore admits no global Loewner upper comparison with a thermal exponential. A local Gram inequality is isolated below as the comparison that would suffice for a nonzero mass density. It is not proved here.

## Fixed-holonomy current operator

First isolate the current operator with trivial fixed holonomy and its zero-mode singlet constraint. This calculation is a primitive for the full theory, not a replacement of its rotor or holonomy domain. Use $V_\rho$ and the level-$N$ convention of [bulk-gap.md](bulk-gap.md):

$$
[L_0,J_n^a]=-nJ_n^a,\qquad
[J_n^a,J_{-n}^a]=\kappa nI,\qquad \kappa=N,
\qquad d=N^2-1.
$$

The repeated color index is summed only when explicitly indicated. Put

$$
A_n=\sum_aJ_{-n}^aJ_n^a,\qquad
H X=\frac aL\{L_0,X\}
+b g^2L\sum_{n>0}\frac{\{A_n,X\}-\sum_a(J_{-n}^aXJ_n^a+J_n^aXJ_{-n}^a)}{n^2}
+c_LX,
\tag{1}
$$

where $a,b>0$ retain the chosen kinetic and current normalizations. The scalar $c_L$ converts the current-vacuum subtraction to the common local convention. In particular, it cannot be dropped when discussing a large-circle energy density. Equation (1) is the normal-ordered split used in current-cone.md.

For $s>0$, let $X_s=e^{-sL_0}$. The commutation relations give

$$
J_{-n}X_sJ_n=e^{sn}A_nX_s,
\qquad
J_nX_sJ_{-n}=e^{-sn}(A_n+\kappa dn)X_s
$$

after summing color. Hence

$$
\boxed{
HX_s=\left[
\frac{2a}{L}L_0
-2bg^2L\sum_{n>0}\frac{\cosh(sn)-1}{n^2}A_n
+S_s\right]X_s,
\qquad
S_s=c_L+b\kappa d g^2L\log(1-e^{-s}).
}
\tag{2}
$$

The negative sign of the $A_n$ term is essential. These are equations between Hilbert–Schmidt operators, with the domain justification below.

## Operator domain, not only form domain

Write $P_q$ for affine grade $q$ and $d_q=\dim V_\rho[q]$. The free-fermion branching gives subexponential grade growth; alternatively its product character bounds $d_q\leq C\exp(C\sqrt q)$. Sugawara implies

$$
0\leq A_m|_{V_\rho[q]}\leq C_N(q+1)I.
$$

For $q\geq n$, cyclicity between grades $q$ and $q-n$ and the current commutator give

$$
\operatorname{Tr}_{V_\rho[q]}A_n
=\operatorname{Tr}_{V_\rho[q-n]}(A_n+\kappa dn)
\leq C_N(q+1)d_{q-n}.
$$

For $q<n$ the trace vanishes. Consequently, for $n\geq m\geq1$,

$$
0\leq\operatorname{Tr}(X_s^2A_nA_m)
\leq C_s(n+1)^2e^{-2sn}.
\tag{3}
$$

Indeed, bound $A_m$ on each grade, use the preceding trace identity for $A_n$, and sum with $q=n+j$. The remaining $j$ sum converges by the subexponential bound.

The coefficient of $A_n$ in (2) is at most $C e^{sn}/n^2$ in absolute value. The squared Hilbert–Schmidt norm is therefore bounded by a constant times

$$
\sum_{m\geq1}\frac1{m^2}\sum_{r\geq0}e^{-sr}<\infty.
$$

The part with a current index above $R$ has squared norm $O_s(R^{-1})$. Thus the current action converges in Hilbert–Schmidt norm, while $L_0X_s$ is plainly Hilbert–Schmidt. The closed current operator therefore has $X_s$ in its operator domain. A triangle estimate on the separate current terms would instead give an unhelpful harmonic series and would miss this conclusion.

## One-sided scalar barrier

The color estimate in bulk-gap.md gives, on every grade including the primary space,

$$
\sum_{n>0}A_n
\geq NL_0-\|\rho\|\sqrt{2NL_0}
\geq\frac N2L_0-\|\rho\|^2I.
\tag{4}
$$

Using $\cosh(sn)-1\geq s^2n^2/2$ in (2) yields the Loewner inequality

$$
\boxed{
HX_s\leq
\left[S_s+bg^2Ls^2\|\rho\|^2\right]X_s
\quad\text{if}\quad
s^2\geq\frac{4a}{bNg^2L^2}.
}
\tag{5}
$$

All operators inside the square bracket in (2) preserve grade and hence commute with $X_s$. The finite-grade form inequality therefore extends to the ordinary positive-operator cone by (3).

If the fixed-holonomy model has a positive ground representative $X_*$, pairing (5) with $X_*$ gives

$$
E_*\leq S_s+bg^2Ls^2\|\rho\|^2.
\tag{6}
$$

With $s$ proportional to $(gL)^{-1}$, the local scalar conversion cancels the circumference logarithm in $S_s$, and (6) is an extensive energy upper bound. It is not a comparison between $X_*$ and $X_s$.

There is no finite scalar lower barrier $HX_s\geq EX_s$. To see this, take a nonzero primary vector $v$ and a Cartan current, and normalize

$$
v_n=\frac{J_{-n}^Hv}{\sqrt{\kappa n}\,\|v\|}.
$$

It has grade $n$ and $\langle v_n,A_nv_n\rangle\geq\kappa n$. Dropping the other negative terms in (2) gives

$$
\frac{\langle v_n,HX_sv_n\rangle}{\langle v_n,X_sv_n\rangle}
\leq\frac{2a}{L}(h_\rho+n)
-\frac{2b\kappa g^2L}{n}(\cosh(sn)-1)+S_s
\longrightarrow-\infty.
\tag{7}
$$

This failure occurs for every $s>0$, not only for an inconvenient thermal scale.

## Translation makes the actual ground grade diagonal

Return to the full holonomy-dependent current Hamiltonian of [current-cone.md](current-cone.md), and denote its normalized positive faithful ground by $X_L(h)$. Spatial translations act in the constant-Cartan current frame by

$$
X(h)\longmapsto e^{itL_0}X(h)e^{-itL_0}.
$$

This preserves the Hamiltonian and the positive cone. It is also compatible with the inherited transitions: affine spectral flow changes $L_0$ by a Cartan zero-mode term and a scalar, and the physical fields satisfy $[J_0^H,X(h)]=0$. Weyl transformations cause no additional grade defect. Simplicity of the positive ground therefore gives

$$
[L_0,X_L(h)]=0\quad\text{for almost every }h.
\tag{8}
$$

In particular its grade blocks $X_{L,n}=P_nX_LP_n$ are positive and $X_{L,n}\leq X_L$. This compression inequality uses (8); it would be false for a general positive Hilbert–Schmidt operator.

## Algebraic grade tail of the actual ground

Choose a nonzero smooth $\varphi\geq0$ compactly supported in the regular alcove, and a compact regular set $\Omega'$ containing its support and all its derivatives. Test the actual ground equation against the finite-grade operator field $\varphi(h)P_n$.

In the normal-ordered split $H_{\mathrm{cur}}=K_{\mathrm{rad}}+\{h_\infty,\cdot\}-\Phi$, the one-chiral bound on $\Omega'$ gives

$$
\|h_\infty(h)|_{V_\rho[n]}\|\leq C_{L,\Omega'}(n+1).
$$

Integration by parts moves the radial operator onto $\varphi$; its result is bounded on $\Omega'$. Thus the non-jump side of the tested equation is at most

$$
C_{L,\varphi}(n+1)
\int_{\Omega'}J(h)\operatorname{Tr}X_{L,n}(h)\,dh.
\tag{9}
$$

Every jump contribution is nonnegative. Retain only the Cartan jump from grade zero to grade $n$. Its coefficient is a positive constant times $g^2L/n^2$, and

$$
J_n^HJ_{-n}^H|_{V_\rho[0]}=\kappa nI.
$$

Equation (8) permits the primary block to be retained in cone order. The resulting lower contribution is

$$
\frac{b_N\kappa g^2L}{n}
\int\varphi(h)J(h)\operatorname{Tr}X_{L,0}(h)\,dh.
$$

The last integral is strictly positive by faithfulness. Combining with (9) proves

$$
\boxed{
\int_{\Omega'}J(h)\operatorname{Tr}X_{L,n}(h)\,dh
\geq\frac{c_{L,\varphi}}{n(n+1)},\qquad n\geq1,
\qquad c_{L,\varphi}>0.
}
\tag{10}
$$

The finite-grade test has an ultraviolet-finite current action by the same estimate behind (3). Equivalently, retain finitely many jumps first and then use their positivity and the closed-form limit. No pointwise derivative of the ground field or trace-class assumption on the full $X_L$ is needed.

Since $d_n$ grows subexponentially, (10) excludes

$$
X_L(h)\leq f(h)e^{-sL_0}
$$

for any $s>0$ and any nonnegative $f$ locally integrable on $\Omega'$. Integrating the proposed inequality would bound its left side in (10) by $C d_ne^{-s(h_\rho+n)}$, a contradiction. Thus a global two-sided thermal comparison cannot be the missing bulk argument. This does not rule out good Hilbert–Schmidt approximation or a comparison restricted to a finite local algebra.

The constant in (10) contains the primary-block weight and is not uniform in $L$. Even in the thermal family itself, the normalized primary trace is exponentially small at $s\asymp(gL)^{-1}$: the Ramond character product gives

$$
\operatorname{Tr}\!\left(P_0\frac{X_s}{\|X_s\|_2}\right)
=\sqrt{\dim V_\rho[0]}\prod_{n\geq1}(1+e^{-2sn})^{-d/2},
\qquad
\log(\text{left side})=-\frac{d\pi^2}{48s}+O(1).
\tag{11}
$$

Therefore primary-weight propagation alone supplies no positive density bound.

## A local comparison that would suffice

Let $Y_{v,n}^a$ be a real linear combination of the $N-1$ chiral mass intertwiners in [mass-matrix.md](mass-matrix.md), with unit coefficient vector $v$. Define its positive mode Gram weights, integrated over holonomy, by

$$
G_{v,n}=\int J(h)\sum_a
\operatorname{Tr}\bigl(X_LY_{v,n}^aX_LY_{v,n}^{a\dagger}\bigr)\,dh.
$$

For a normalized physical wavepacket $f$ supported in an interval of length $\ell$, its Fourier coefficients obey $|f_n|^2\leq\ell/L$. Grade invariance (8) removes cross terms of unequal Fourier index. Consequently

$$
\mathcal G_{L,v}(f):=
\int J\sum_a\operatorname{Tr}\bigl(X_LY_v^a(f)X_LY_v^a(f)^\dagger\bigr)
=\sum_n|f_n|^2G_{v,n}
\leq\frac\ell L\sum_nG_{v,n}.
\tag{12}
$$

The same statement holds with anchored covariant smearing: root phases change the Fourier coefficients but retain the uniform $\ell/L$ bound, and Cartan neutrality removes the incompatible color terms. A lower bound $\mathcal G_{L,v}(f)\geq c_N>0$ for wavepackets of length $\ell\asymp g^{-1}$, uniform in large $L$ and $v$, would give a positive lower bound of order $g$ on the finite-circle mass Gram density.

Faithfulness gives strict positivity at each fixed circle, but not this uniform constant. The finite positive-word argument for the current cone is global; using its thermal energy barrier over a time of order $g^{-1}$ retains an energy-density error of order $g^2$ in an exponential factor of order $e^{-C gL}$. A successful local comparison must cancel the exterior energy before extracting its finite-current-word contribution, or otherwise bound the finite local Gram matrix directly. Neither (5) nor (10) performs that cancellation.

Even a uniform finite-circle Gram density would still have to be related to the larger near-ground state class in mass-tangent.md before proving the stipulated bulk-first slope. The results here specify why a global thermal barrier is insufficient and what local improvement would be relevant; they do not establish a nonzero bulk coefficient or the sine profile.
