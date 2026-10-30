# A physically local Dirichlet-shift endomorphism

Date: 2026-10-29. Status: analytic implementability and vacuum-energy estimates for an even Dirichlet shift acting on the full physical two-component Majorana test space. This addresses the physical-locality defect of the scalar positive-energy shift. It does not yet bound the full interacting electric form on arbitrary occupied source states.

## Result

Let $I=(0,\ell)$ lie in a circle of length $L\geq2\ell$. On scalar $L^2(I)$, let

$$
f_j(x)=\sqrt{2/\ell}\sin(\pi jx/\ell),\qquad j\geq1.
$$

For an even integer $J\geq2$, define the real isometry $S_J f_j=f_{j+J}$ and set $S_J=1$ on $L^2(I^c)$. Apply it identically to the two physical Majorana components and every adjoint color. Thus this is an isometry of the physical test space, rather than a shift made after positive-energy projection.

Let

$$
h_m(p)=p\alpha+m\beta,\qquad
\epsilon_m(p)=\sqrt{p^2+m^2},\qquad
P_m(p)=\tfrac12(1+h_m(p)/\epsilon_m(p)),\qquad Q_m=1-P_m.
$$

At $m=0$, choose any fixed self-dual polarization of the finite zero-mode space. Write $d=N^2-1$. Then

$$
\|P_0S_JQ_0\|_{\mathrm{HS}}^2
+\|Q_0S_JP_0\|_{\mathrm{HS}}^2\leq C dJ,
\tag{1}
$$

and

$$
\bigl\||D|^{1/2}P_0S_JQ_0\bigr\|_{\mathrm{HS}}^2
+\bigl\||D|^{1/2}Q_0S_JP_0\bigr\|_{\mathrm{HS}}^2
\leq C d\,J^2/\ell.
\tag{2}
$$

For fixed $m>0$ and $L\geq\max(2\ell,m^{-1})$,

$$
\|[P_m,S_J]\|_{\mathrm{HS}}^2\leq C d(J+1+m\ell),
\tag{3}
$$

and the weighted off-diagonal estimate is

$$
\boxed{\quad
\|\epsilon_m^{1/2}P_mS_JQ_m\|_{\mathrm{HS}}^2
+\|\epsilon_m^{1/2}Q_mS_JP_m\|_{\mathrm{HS}}^2
\leq C d\left(J^2/\ell+mJ\right).\quad}
\tag{4}
$$

The constants are independent of the circumference. Consequently the physical-local self-dual CAR endomorphism satisfies the Shale–Stinespring condition. A finite-energy choice of its defect polarization has vacuum preparation energy $O_d(J^2/\ell+mJ)$.

For odd $J$, the interval shift changes the right endpoint value by a minus sign while fixing the exterior. Generic smooth inputs acquire a jump. The corresponding full-space commutator with $D$ is not bounded and the even-$J$ argument fails; endpoint matching is material.

## Kernel and bounded derivative commutator

Put $k=J\pi/\ell$. The sine-to-cosine transform $\mathcal H_I f_j=\sqrt{2/\ell}\cos(\pi jx/\ell)$ is an isometry onto the zero-average cosine space. Inside $I$,

$$
S_J f=\cos(kx)f+\sin(kx)\mathcal H_I f.
\tag{5}
$$

Its distribution kernel is

$$
H_I(x,y)=\frac1{2\ell}\left[
\cot\frac{\pi(y+x)}{2\ell}
+\cot\frac{\pi(y-x)}{2\ell}\right].
\tag{6}
$$

The second term is a principal-value kernel. On interior smooth functions, integration by parts gives

$$
[\partial_x,\mathcal H_I]f(x)
=-\frac{\pi}{2\ell^2}\int_0^\ell
\csc^2\frac{\pi(x+y)}{2\ell}\,f(y)\,dy.
\tag{7}
$$

The endpoint terms vanish because $H_I(x,0)=H_I(x,\ell)=0$. The kernel in (7) has only the two endpoint singularities $(x+y)^{-2}$ and $(2\ell-x-y)^{-2}$.

Since $J$ is even, $\cos(kx)=1$ at both ends and $\sin(kx)=0$ there. For smooth global $f$, the difference $(S_J-1)f$ has zero endpoint values; its possible $x\log x$ endpoint term is continuous. Thus differentiating its zero extension produces no delta function. With $D=-i\partial_x$,

$$
[D,S_J]
=-ik\sin(kx)-ik\cos(kx)\mathcal H_I
-i\sin(kx)[\partial_x,\mathcal H_I],
\tag{8}
$$

inside $I$, and zero outside.

The first two terms have norm at most $k$. For the last term use

$$
|\sin(kx)|\leq k\min(x,\ell-x).
$$

The resulting endpoint kernels are bounded by constants times

$$
k\frac{x}{(x+y)^2},\qquad
k\frac{\ell-x}{(2\ell-x-y)^2}.
$$

The weighted Schur test with weight $x^{-1/2}$ proves boundedness of the first kernel: both integrals reduce to finite integrals of $t^{\pm1/2}/(1+t)^2$. Reflection gives the other endpoint. Therefore

$$
\boxed{\quad B_J:=[D,S_J]=\mathbf1_I B_J\mathbf1_I,
\qquad\|B_J\|\leq Ck.\quad}
\tag{9}
$$

This proves the bounded-commutator statement on the full circle by closure. It also shows that $S_J$ maps the global $H^1$ domain into itself. The argument includes the endpoint logarithms rather than presuming that $\mathcal H_I$ alone preserves arbitrary nonzero endpoint values.

## High-frequency matrix bound

Let $e_p(x)=L^{-1/2}e^{ipx}$, $p\in(2\pi/L)\mathbb Z$. For $p,q\geq2k$, the kernel decomposition above gives

$$
\boxed{\quad
|\langle e_p,B_Je_{-q}\rangle|
\leq\frac{Ck}{L(p+q)}
\left[1+\log\bigl(1+(p+q)\ell\bigr)\right].\quad}
\tag{10}
$$

Here are the elementary Fourier bounds behind (10).

* Multiplication by $k\sin(kx)\mathbf1_I$ has Fourier coefficient bounded by $Ck^2/(p+q)^2$ when $p+q\geq4k$; the zero endpoint sine values are used.
* The principal kernel $(y-x)^{-1}$ in (6) has the exact double-transform identity, for $u,v>0$ and $s=u+v$,

    $$
    \int_0^\ell dx\int_0^\ell dy\,
    \frac{e^{-iux-ivy}}{y-x}
    =\frac1{is}\left[
    \int_0^\ell\frac{e^{-ivt}-e^{-iut}}t\,dt
    +e^{-is\ell}\int_0^\ell\frac{e^{ivt}-e^{iut}}t\,dt\right].
    $$

    It is bounded by $C[1+\log(1+s\ell)]/s$. Multiplication by $\cos(kx)$ replaces $u$ by $p\pm k$, both at least $k$.
* The endpoint kernel $(x+y)^{-1}$ is the Laplace integral of $e^{-t(x+y)}$. Its double transform is bounded by

    $$
    C\int_0^\infty\frac{dt}{\sqrt{t^2+u^2}\sqrt{t^2+v^2}}
    \leq\frac{C[1+|\log(u/v)|]}{u+v}.
    $$

    The reflected endpoint has the same estimate.
* For the derivative endpoint kernel, use $(x+y)^{-2}=\int_0^\infty t e^{-t(x+y)}dt$ and, since $k\ell=J\pi$ with even $J$,

    $$
    \int_0^\ell\sin(kx)e^{-(t+ip)x}dx
    =\frac{k[1-e^{-(t+ip)\ell}]}{(t+ip)^2+k^2}.
    $$

    For $p\geq2k$, its modulus is at most $Ck/(t^2+p^2)$. The remaining integral is bounded by

    $$
    Ck\int_0^\infty\frac{t\,dt}{(t^2+p^2)\sqrt{t^2+q^2}}
    \leq\frac{Ck[1+|\log(p/q)|]}{p+q}.
    $$

    Reflection treats the right endpoint.

After these singular kernels are removed, the cotangent and cosecant kernels have smooth remainders whose derivatives are bounded by the corresponding powers of $\ell^{-1}$. Integration by parts in both variables bounds their high-frequency transforms by the right side of (10). All normalizations contribute the common factor $L^{-1}$. Since $p,q\geq2k\geq4\pi/\ell$, the ratio logarithms are bounded by $C[1+\log(1+(p+q)\ell)]$.

The commutator identity now yields

$$
|\langle e_p,S_Je_{-q}\rangle|
=\frac{|\langle e_p,B_Je_{-q}\rangle|}{p+q}
\leq\frac{Ck[1+\log(1+(p+q)\ell)]}{L(p+q)^2}.
\tag{11}
$$

## Massless Hilbert–Schmidt sum

Split the positive and negative momentum spaces at $2k$. Let $D_J=S_J-1$; it is supported in $I$ and has norm at most two. The low-output block obeys

$$
\|P_{0<p\leq2k}D_JP_{q<0}\|_{\mathrm{HS}}^2
\leq4\operatorname{Tr}(\mathbf1_I P_{0<p\leq2k})
\leq C\ell k.
\tag{12}
$$

Multiplication by the output energy adds at most $2k$, giving $C\ell k^2$. For low input and high output, use $S_{p,-q}=(B_J)_{p,-q}/(p+q)$ and (9). Then

$$
\sum_{p>2k,\ 0\leq q\leq2k}p|S_{p,-q}|^2
\leq\frac1{2k}\|B_JP_{-2k\leq q\leq0}\|_{\mathrm{HS}}^2
\leq C\ell k^2.
\tag{13}
$$

The unweighted version is bounded by $C\ell k$. Finite zero-mode choices contribute only the same bounded low-mode terms.

For the block with $p,q>2k$, (11) and comparison of the uniform mesh sums with integrals give

$$
\sum_{p,q>2k}|S_{p,-q}|^2
\leq C\bigl[1+\log^2(1+k\ell)\bigr],
$$

and

$$
\sum_{p,q>2k}p|S_{p,-q}|^2
\leq Ck\bigl[1+\log^2(1+k\ell)\bigr].
\tag{14}
$$

For the weighted integral, set $s=p+q$ and use $\int_0^s p\,dp=s^2/2$; the remaining tail is $k^2\int_{4k}^\infty[1+\log(1+s\ell)]^2s^{-2}ds$. The momentum mesh is at most $\pi/\ell\leq k/2$, so the constants are uniform in $L$.

Because $J\geq2$ and $k\ell=\pi J$, $1+\log^2(1+k\ell)\leq CJ$. Combining (12)–(14) proves (1)–(2), first for one chiral scalar block and then for the two components and $d$ colors. Reality of $S_J$ gives the identical estimate for the opposite momentum orientation.

## Massive polarization

For ordinary implementability, put $r_m=P_m-P_0$. Its multiplier obeys $\|r_m(p)\|\leq C\min(1,m/|p|)$, including finitely many zero modes. Since $S_J=1+D_J$ and $D_J$ is supported in $I$,

$$
[r_m,S_J]=r_mD_J-D_Jr_m,
\qquad
\|r_m\mathbf1_I\|_{\mathrm{HS}}^2
=\frac\ell L\sum_p\|r_m(p)\|_{\mathrm{HS}}^2
\leq C(1+m\ell).
\tag{15}
$$

Thus (1) and (15) imply (3). This is a local Hilbert–Schmidt estimate; the global $O(mL)$ norm of $r_m$ is not used.

The energy weight requires an additional cancellation. Since $S_J$ is scalar in spin,

$$
\operatorname{tr}\bigl(P_m(p)Q_m(q)\bigr)
=\frac12\left[1-\frac{pq+m^2}{\epsilon_m(p)\epsilon_m(q)}\right].
\tag{16}
$$

For opposite signs of $p,q$, this is at most one. Their weighted contribution is therefore bounded by the massless energy estimate plus $m$ times the massless Hilbert–Schmidt estimate.

For $pq\geq0$, the two unit Bloch vectors have nonnegative dot product. The squared sine of their angle gives

$$
\operatorname{tr}\bigl(P_m(p)Q_m(q)\bigr)
\leq C\frac{m^2(p-q)^2}{\epsilon_m(p)^2\epsilon_m(q)^2}.
\tag{17}
$$

Using $(p-q)S_{pq}=(B_J)_{pq}$, the same-sign weighted contribution is bounded by

$$
Cm^2\|\epsilon_m^{-1/2}B_J\epsilon_m^{-1}\|_{\mathrm{HS}}^2
\leq Cm\|B_J\epsilon_m^{-1}\|_{\mathrm{HS}}^2.
$$

The localization and norm in (9) give

$$
\|B_J\epsilon_m^{-1}\|_{\mathrm{HS}}^2
\leq Ck^2\operatorname{Tr}(\epsilon_m^{-1}\mathbf1_I\epsilon_m^{-1})
= Ck^2\frac\ell L\sum_p\frac1{p^2+m^2}
\leq Ck^2\ell/m,
\tag{18}
$$

where $mL\geq1$ handles the zero mode uniformly. The preceding two displays give $Ck^2\ell=CJ^2/\ell$. Combining this with the opposite-sign contribution proves (4). This argument avoids the incorrect estimate obtained by weighting $P_m-P_0$ separately, whose ultraviolet trace would be logarithmically divergent.

## Physical locality and defect energy

The isometry is real and is the identity on physical test functions supported outside $I$. It therefore defines a self-dual CAR endomorphism that fixes that exterior physical algebra exactly. Its real defect space consists of the first $J$ Dirichlet orbitals in both components and all colors, and has dimension $2Jd$.

The general implementability criterion for a non-surjective Bogoliubov map is the Hilbert–Schmidt polarization condition; this extension of Shale–Stinespring is proved in [Binnenhei, *Implementation of Endomorphisms of the CAR Algebra*, physics/9701009](https://arxiv.org/abs/physics/9701009). Equations (3)–(4) verify the criterion and the stronger energy condition for this explicit map.

Choose any self-dual polarization $P_{\mathrm{def}}$ of the finite defect space. Then

$$
P'=S_JP_mS_J^\dagger+P_{\mathrm{def}}
$$

is a basis projection. Its quasifree state is normal in the original Fock representation. The excitation energy is bounded by the two off-diagonal terms in (4) plus the defect energy trace. Since each zero-extended sine function is in $H^1$,

$$
\langle f_j,\epsilon_m f_j\rangle
\leq\sqrt{m^2+(\pi j/\ell)^2}
\leq m+\pi j/\ell.
$$

Consequently

$$
\operatorname{Tr}(\epsilon_m P_{\mathrm{defect}})
\leq Cd\left(mJ+J^2/\ell\right).
\tag{19}
$$

This proves the finite-energy vacuum preparation statement. The defect supplies $Jd$ complex fermionic modes after choosing its polarization, so the representation encodings of the screening-buffer construction can be placed in it. A full source/exterior insertion theorem additionally needs the compression of the interacting electric form on occupied inputs; that is not inferred from (19).

## Odd shift and scope

For odd $J$, equation (5) has $\cos(k\ell)=-1$. If a smooth global $f$ has $f(\ell)\ne0$, then $S_Jf$ has a jump between its interior right limit $-f(\ell)$ and unchanged exterior limit $f(\ell)$. The positive fractional form across the endpoint contains a constant multiple of

$$
\int_0^\delta du\int_0^\delta dv\,(u+v)^{-2}=\infty.
$$

In particular, choose one negative-momentum plane wave in the negative-energy chiral subspace. The nonzero endpoint jump gives positive-output Fourier coefficients $c/p+o(p^{-1})$ with $c\ne0$. Hence even one column of the weighted off-diagonal operator has divergent norm, $\sum_{p>0}p|c/p|^2=\infty$. The same argument works at fixed positive mass: choose a negative-energy spinor at a negative input momentum; its overlap with the positive high-momentum limiting spinor is nonzero. Thus the odd shift has infinite energy-weighted off-diagonal Hilbert–Schmidt norm, not merely a failure of a convenient domain estimate. The even shift removes this ultraviolet defect and satisfies the stronger estimates proved above.

The result gives an exactly physical-local CAR route with finite free vacuum energy and fixed finite corank. The additional occupied, source-correlated free-energy estimate is proved in [physical-occupied.md](physical-occupied.md), and the gauged electric estimate is proved in [absorption-electric.md](absorption-electric.md). Those statements use this quantitative vacuum bound but are not consequences of implementability alone.
