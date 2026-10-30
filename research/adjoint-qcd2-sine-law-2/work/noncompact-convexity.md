# A negative geodesic Hessian of the noncompact gauge action

Date: 2026-10-30. Status: an explicit smooth SU(2) family disproves geodesic convexity of the local effective action $S_{\rm YM}-3N S(H)$ on positive Hermitian fields. Frequency scaling makes the counterexample work for every fixed $g>0$. A cutoff construction places it on the plane with $H=I$ outside a compact set. This is an obstruction to a convexity argument, not a counterexample to a mass overlap or to the target sine law.

## Convention

Use anti-Hermitian gauge potentials, $\operatorname{tr}(T^aT^b)=\delta^{ab}/2$ for Hermitian fundamental generators, and

$$
A_z=-\partial M M^{-1},\qquad
A_{\bar z}=M^{\dagger-1}\bar\partial M^\dagger,
\qquad H=M^\dagger M.
\tag{1}
$$

The Yang–Mills convention is

$$
S_{\rm YM}=-\frac1{g^2}\int\operatorname{tr}F_{12}^2,
\tag{2}
$$

and the WZW normalization is the one in [noncompact-measure.md](noncompact-measure.md). For a field depending only on $x$, write $J=H^{-1}H'$. The Wess–Zumino term vanishes and

$$
S(H)=-\frac1{8\pi}\int\operatorname{tr}J^2,
\qquad
S_{\rm YM}=\frac1{4g^2}\int\operatorname{tr}(J')^2.
\tag{3}
$$

For the second identity, $F_{12}=-(i/2)M J'M^{-1}$, up to the harmless sign from the orientation of the complex coordinate. Thus $-\operatorname{tr}F_{12}^2=\operatorname{tr}(J')^2/4$. A different positive overall normalization of (2) changes the frequency threshold below, not the conclusion.

## A family of target-space geodesics

Let $G(x)\in SL(2,\mathbb R)$ be smooth and periodic, and put

$$
d_t=\begin{pmatrix}e^t&0\\0&e^{-t}\end{pmatrix},
\qquad H_t(x)=G(x)^T d_tG(x).
\tag{4}
$$

At every $x$, this is a geodesic in $SL(2,\mathbb C)/SU(2)$ with its invariant metric: $H_t^{-1}\dot H_t=G^{-1}\sigma_3G$ is independent of $t$. Every $H_t$ is positive Hermitian with determinant one. Suppose

$$
B:=G'G^{-1}=\begin{pmatrix}a&b\\0&-a\end{pmatrix}.
\tag{5}
$$

Then

$$
J_t=G^{-1}K_tG,\qquad
K_t=B+d_t^{-1}B^T d_t
=\begin{pmatrix}2a&b\\e^{2t}b&-2a\end{pmatrix}.
\tag{6}
$$

Differentiating the conjugation gives $J_t'=G^{-1}(K_t'+[K_t,B])G$, not $K_t'+[B,K_t]$. Direct multiplication yields

$$
\frac12\operatorname{tr}J_t^2
=4a^2+e^{2t}b^2,
\tag{7}
$$

and

$$
\frac12\operatorname{tr}(J_t')^2
=4(a')^2+e^{4t}b^4
+e^{2t}\bigl[(b'+2ab)^2-4a'b^2\bigr].
\tag{8}
$$

The last coefficient in (8) has no fixed sign even after integration over a period.

## An explicit negative coefficient

For $\alpha>0$, define

$$
q(x)=-\frac\alpha2\cos2x,
\qquad
r(x)=e^{2\alpha}\int_0^{\sin x}e^{-4\alpha s^2}\,ds,
\qquad
G(x)=
\begin{pmatrix}e^q&0\\0&e^{-q}\end{pmatrix}
\begin{pmatrix}1&r\\0&1\end{pmatrix}.
\tag{9}
$$

Both $q$ and $r$ are smooth and $2\pi$-periodic. Equation (5) holds with

$$
a=\alpha\sin2x,
\qquad b=e^{\alpha\cos2x}\cos x,
\qquad b'+2ab=-e^{\alpha\cos2x}\sin x.
\tag{10}
$$

Write

$$
C_\alpha=
\int_0^{2\pi}\bigl[(b'+2ab)^2-4a'b^2\bigr]dx.
\tag{11}
$$

Using the defining integral of the modified Bessel functions gives

$$
C_\alpha=
\pi\bigl[(1-4\alpha)I_0(2\alpha)
-(1+8\alpha)I_1(2\alpha)-4\alpha I_2(2\alpha)\bigr].
\tag{12}
$$

In particular, the fixed choice $\alpha=1/4$ gives

$$
\boxed{\quad
C:=C_{1/4}=-\pi\bigl[3I_1(1/2)+I_2(1/2)\bigr]<0.
\quad}
\tag{13}
$$

Strict positivity of $I_1(1/2)$ and $I_2(1/2)$ follows immediately from their power series. Set

$$
A=\int_0^{2\pi}b^4dx>0,
\qquad B_2=\int_0^{2\pi}b^2dx>0.
\tag{14}
$$

As a diagnostic of the explicit formula, direct smooth quadrature gives $C\simeq-2.53083$, $A\simeq4.86521$, and $B_2\simeq4.15123$. No numerical estimate is needed for the sign proof.

## The complete local action

On the flat torus $0\leq x<2\pi$, $0\leq y<\ell$, replace $G(x)$ by $G(nx)$ with integer $n\geq1$. The Yang–Mills coefficients in (8) scale as $n^4$ and the WZW coefficients in (7) as $n^2$. Up to a term independent of $t$, the action is exactly

$$
\mathcal V_n(t):=S_{\rm YM}[H_t]-3N S(H_t)
=\ell\left[
\frac{n^4A}{2g^2}e^{4t}
+\left(\frac{n^4 C}{2g^2}
+\frac{3Nn^2 B_2}{4\pi}\right)e^{2t}
\right]+\text{constant}.
\tag{15}
$$

For SU(2), $N=2$. Embedding the same $2\times2$ block into SU($N$) preserves every fundamental trace and gives the same statement with the displayed coefficient $3N$.

Choose $n$ so that

$$
n^2>\frac{3Ng^2B_2}{-2\pi C}.
\tag{16}
$$

Then the coefficient $c_n=n^4 C/(2g^2)+3Nn^2B_2/(4\pi)$ of $e^{2t}$ is negative. Consequently

$$
\mathcal V_n''(t)
=4\ell e^{2t}\left[
\frac{2n^4A}{g^2}e^{2t}+c_n
\right]<0
\tag{17}
$$

for all sufficiently negative, finite $t$. Thus adding the positive Donaldson/WZW contribution does not restore geodesic convexity. This remains a smooth finite-amplitude example; no singular field or limiting metric is required.

## A plane version and the scope of the conclusion

The counterexample can be put on the plane with compact support. Fix $n$ and a finite $t_0$ satisfying (17). On a large rectangle, use the periodic functions above, and choose a smooth cutoff $\chi$ equal to one on the interior and zero outside a boundary strip of fixed width. Set

$$
G_R=
\begin{pmatrix}e^{\chi q(nx)}&0\\0&e^{-\chi q(nx)}\end{pmatrix}
\begin{pmatrix}1&\chi r(nx)\\0&1\end{pmatrix},
\qquad
H_t=G_R^T e^{t\chi\sigma_3}G_R.
\tag{18}
$$

This is still a pointwise geodesic for every spatial point, and $H_t=I$ outside a compact set. The bulk contribution to the Hessian at $t_0$ is a fixed negative number per period per unit $y$ length, hence scales with the area. All cutoff contributions have bounded density, with constants depending on the fixed $n,t_0$ and cutoff profile, and scale with the perimeter. The WZW second variation is local; its additional terms occur only in the boundary strip. Taking both side lengths large therefore leaves a strictly negative total Hessian on the plane.

Equation (18) also admits the smooth normalized complex gauge representative $M_t=e^{t\chi\sigma_3/2}G_R$, with $M_t=I$ outside the support. Thus the example lies in the ordinary topologically trivial plane chart.

The result concerns the local action in the precise measure candidate analyzed in [noncompact-measure.md](noncompact-measure.md). It does not identify the complete finite-volume measure with that local expression when spin, determinant-line, kernel, or holonomy factors remain. On the plane it already prevents invoking geodesic log-concavity of this action to obtain physical curvature control or a lower bound for the mass vertex. A different coercive estimate could still hold; geodesic convexity is the specific claim disproved here.
