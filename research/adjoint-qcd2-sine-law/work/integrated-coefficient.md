# Positive integrated hopping coefficient

Date: 2026-10-29. The scalar function derived below is strictly positive for every positive inverse temperature and electric coupling. Its role as the second-order coefficient of the two-site SU(2) gauge-integrated hopping expansion is established separately in [the integrated expansion](integrated-positivity.md). This result does not prove positivity of the complete twisted partition function, an all-coupling ground-energy ordering, or any continuum limit.

## Coefficient

For $\beta,c>0$, define

$$
E_k=c\left[k(k+1)-\frac12\right],\qquad
\Delta_k=2ck,\qquad
a_k^2=\frac{k^2-1}{4k^2},
$$

$$
D_k=\frac{(k+2)^2}{16k^2}-\frac{(k-1)^2}{16(k+1)^2},
\qquad k\geq1.
$$

In particular $a_1=0$. The coefficient under consideration is

$$
F(\beta,c)=\sum_{k=1}^{\infty}(-1)^{k+1}e^{-\beta E_k}
\left[
\frac{\beta^2D_k}{2}
-\beta\left(\frac{a_k^2}{\Delta_k}+\frac{a_{k+1}^2}{\Delta_{k+1}}\right)
\right].
$$

The sum converges absolutely for every $\beta,c>0$. The result is

$$
\boxed{F(\beta,c)>0\quad\text{for every }\beta,c>0.}
$$

For $0<\beta c\leq1$, the proof gives the explicit lower bound

$$
F(\beta,c)\geq\frac{\beta^2e^{\beta c/2}}{192}.
$$

This bound concerns the expansion coefficient itself, without any unspecified positive proportionality factor in its application to the trace difference.

## Theta reduction

Put $s=\beta c$, $r_k=k(k+1)$, and

$$
I_n(s)=\sum_{k=1}^{\infty}
\frac{(-1)^{k+1}(2k+1)e^{-sr_k}}{r_k^n},
\qquad n=1,2,3.
$$

The elementary identities

$$
\frac{D_k}{2}=\frac{2k+1}{8}\left(\frac1{r_k}+\frac1{r_k^2}\right),
$$

$$
\frac{a_k^2}{\Delta_k}+\frac{a_{k+1}^2}{\Delta_{k+1}}
=\frac{2k+1}{8c}\left(\frac1{r_k}-\frac1{r_k^2}-\frac1{r_k^3}\right)
$$

give

$$
F(\beta,c)=\frac{\beta^2e^{s/2}}8
\left[
\left(1-\frac1s\right)I_1(s)
+\left(1+\frac1s\right)I_2(s)
+\frac{I_3(s)}s
\right].
$$

Define the antipodal spherical heat-kernel series

$$
K(s)=\sum_{k=0}^{\infty}(-1)^k(2k+1)e^{-sk(k+1)}.
$$

Jacobi's cubic product identity, with $q=e^{-2s}$, states

$$
\sum_{k=0}^{\infty}(-1)^k(2k+1)q^{k(k+1)/2}
=\prod_{n=1}^{\infty}(1-q^n)^3.
$$

Consequently,

$$
K(s)=\prod_{n=1}^{\infty}(1-e^{-2ns})^3\in(0,1).
$$

Termwise integration at positive $s$ yields

$$
I_n(s)=\frac1{(n-1)!}\int_s^{\infty}(u-s)^{n-1}[1-K(u)]\,du>0.
$$

For $s\geq1$, every coefficient of $I_n$ in the expression for $F$ is nonnegative, and the $I_2,I_3$ terms are strictly positive. Hence $F>0$ in this range.

## Small electric-time parameter

For $0<u\leq1$, the product representation implies

$$
K(u)\leq(1-e^{-2u})^3.
$$

Since $\operatorname{artanh}u\geq u$ on $[0,1)$,

$$
e^{-2u}\geq\frac{1-u}{1+u},
\qquad
1-e^{-2u}\leq\frac{2u}{1+u}.
$$

Finally,

$$
(1+u)^3-8u^2=(1-u)(1+4u-u^2)\geq0
$$

on $[0,1]$. Together these inequalities prove the useful elementary estimate

$$
0<K(u)\leq u\qquad(0<u\leq1).
$$

The initial values needed below are

$$
I_1(0)=1,\qquad I_2(0)+I_3(0)=1.
$$

For the first identity, use $(2k+1)/r_k=1/k+1/(k+1)$ and telescope the alternating series. For the second, use

$$
(2k+1)\left(\frac1{r_k}-\frac1{r_k^2}-\frac1{r_k^3}\right)
=\left(\frac1k-\frac1{k^3}\right)
+\left(\frac1{k+1}-\frac1{(k+1)^3}\right).
$$

Its alternating sum telescopes to zero. These formulas hold as the right limits at $s=0$; the first series converges conditionally and the other two converge absolutely. The individual values are $I_2(0)=\pi^2/6-1$ and $I_3(0)=2-\pi^2/6$, but their separate values are unnecessary for the proof.

Set

$$
J(s)=\frac{8sF(\beta,c)}{\beta^2e^{s/2}}
=s(I_1+I_2)-I_1+I_2+I_3.
$$

Integrating

$$
I_1'=K-1,\qquad I_n'=-I_{n-1}\quad(n=2,3)
$$

from zero and using the initial values gives

$$
J(s)=s-s^2+\frac{s^3}{3}+\int_0^s Q_s(u)K(u)\,du,
$$

where

$$
Q_s(u)=s-1-(s+1)(s-u)+\frac{(s-u)^2}{2}.
$$

If $0<s\leq1$ and $0\leq u\leq s$, then $Q_s(u)\leq0$. Using $K(u)\leq u$ therefore gives a lower bound, with the direction of the inequality reversed by the negative kernel:

$$
\begin{aligned}
J(s)
&\geq s-s^2+\frac{s^3}{3}+\int_0^s Q_s(u)u\,du\\
&=s-\frac{3s^2}{2}+\frac{2s^3}{3}-\frac{s^4}{8}\\
&=s\left(1-\frac{3s}{2}+\frac{2s^2}{3}-\frac{s^3}{8}\right).
\end{aligned}
$$

The polynomial in parentheses decreases on $[0,1]$, since its derivative is $-3/2+4s/3-3s^2/8<0$ there. Its value at one is $1/24$. Thus

$$
J(s)\geq\frac{s}{24}>0,
$$

which proves the stated lower bound for $F$ and completes the positivity proof for all $s>0$.

## Research implication

At this order and at two sites, the alternating representation sum becomes positive after gauge integration. Thus the sign obstruction in the unintegrated fermionic weight does not obstruct this particular integrated hopping coefficient. The proof is specific to the displayed second-order coefficient; extending its positivity to all orders or all even site counts requires additional structure.
