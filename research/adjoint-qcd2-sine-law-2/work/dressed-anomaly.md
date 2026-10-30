# A dressed anomaly criterion and its source channel

Date: 2026-10-29. Status: an exact geometric rewriting of a covariant field-strength equation, together with a sufficient relative-remainder criterion for exponential decay. Neither that criterion nor a comparison to the source-free current-factor spectrum has been proved. The calculation explains which operator estimate would turn the covariant anomaly into a useful decay theorem.

## Parallel transport retains a remainder

Use anti-Hermitian gauge connection $A_\mu$, $D_\mu=\partial_\mu+[A_\mu,\cdot]$, and the straight segment $z_s=y+s(x-y)$. Let $W(x,y)$ be its parallel transporter, put $r=x-y$, and define

$$
X(x;y)=W(y,x)E(x)W(x,y).
$$

In the frame transported to $y$, the endpoint connection is

$$
C_\mu(x;y)
=\int_0^1ds\,s r^\nu
W(y,z_s)F_{\nu\mu}(z_s)W(z_s,y).
\tag{1}
$$

The endpoint derivative identity is

$$
(\partial_\mu+[C_\mu,\cdot])X
=W(y,x)D_\mu E(x)W(x,y).
\tag{2}
$$

This is the rigid-path derivative formula; compare [Sazdjian, Wilson-line derivative, p. 3](https://agenda.infn.it/event/4570/contributions/53814/attachments/38570/45353/sazdjian-wqcd12.pdf). It is a geometric identity before taking expectations or invoking equations of motion.

Let $\mu_S^2$ denote the coefficient in a proposed covariant anomaly equation. Applying (2) twice gives

$$
W(y,x)(-D^2+\mu_S^2)E(x)W(x,y)
=(-\partial^2+\mu_S^2)X-\mathcal R_{\mathrm{geom}},
\tag{3}
$$

where

$$
\mathcal R_{\mathrm{geom}}
=2[C_\mu,\partial_\mu X]
+[\partial_\mu C_\mu,X]
+[C_\mu,[C_\mu,X]].
\tag{4}
$$

Consequently the dressed scalar correlator $G(x-y)=\langle\operatorname{tr}E(y)X(x;y)\rangle$ satisfies, away from any explicitly removed contact set,

$$
(-\partial^2+\mu_S^2)G
=R_{\mathrm{geom}}+C_{\mathrm{line}},
\tag{5}
$$

with $R_{\mathrm{geom}}=\langle\operatorname{tr}E(y)\mathcal R_{\mathrm{geom}}\rangle$ and

$$
C_{\mathrm{line}}
=\left\langle\operatorname{tr}E(y)
W(y,x)(-D^2+\mu_S^2)E(x)W(x,y)\right\rangle.
$$

The latter term must be evaluated with the actual path/time-ordering prescription and Gauss domain. [Langmann–Semenoff, equation (25)](https://www.esi.ac.at/preprints/esi110.pdf) writes the covariant field-strength equation weakly on the physical space. In a correlator carrying an open adjoint line, intermediate Gauss constraints contain that source; one cannot set $C_{\mathrm{line}}$ to zero merely by citing the source-free weak equation.

Even for a temporal segment $r=(t,0)$, only $C_t$ vanishes. The transverse component is

$$
C_x=t\int_0^1ds\,s\,\widetilde F_{tx}(st),
$$

and its terms in (4) remain. The right side of (5) contains line-integrated three- and four-field correlations, not just the original two-point function.

## Positivity does not supply the required sign

There is no algebraic sign for the double-commutator contraction even when the undifferentiated color contraction is positive. With Pauli matrices and $C=i\sigma_3$:

* $A=B=\sigma_1$ gives $\operatorname{tr}(AB)=2$ and $\operatorname{tr}A[C,[C,B]]=-8$.
* $A=\sigma_1+2\sigma_3$, $B=-\sigma_1+2\sigma_3$ gives $\operatorname{tr}(AB)=6$ and $\operatorname{tr}A[C,[C,B]]=8$.

Thus positivity of $G$ alone cannot turn (5) into a free massive Green-function inequality. Finite local energy moments also do not give a bound on the remainder relative to $G$ at large separation; the line integrals carry growing separation factors.

## A sufficient relative bound

Suppose a renormalized correlator is rotationally invariant, nonnegative and bounded for $r\geq r_0>0$, and suppose its complete remainder obeys

$$
R_{\mathrm{geom}}(r)+C_{\mathrm{line}}(r)
\leq \eta\mu_S^2G(r),\qquad \eta<1.
\tag{6}
$$

Then $(-\Delta+\mu_S^2(1-\eta))G\leq0$ on that exterior region. The maximum principle, first on finite annuli and then letting the outer radius grow, gives

$$
\boxed{\quad
G(r)\leq
G(r_0)\frac{K_0(\mu_S\sqrt{1-\eta}\,r)}
{K_0(\mu_S\sqrt{1-\eta}\,r_0)}.
\quad}
\tag{7}
$$

Boundedness is enough for the exterior limit: the outer-boundary comparison term contains the ratio of increasing modified-Bessel solutions and vanishes at every fixed interior radius as the outer boundary tends to infinity. Equation (7) supplies exponential decay with rate $\mu_S\sqrt{1-\eta}$.

This is a concrete target, but (6) is presently unproved. Replacing it by an absolute finite bound for each local field insertion would not establish (7).

## Which Hamiltonian the temporal line probes

A straight temporal adjoint Wilson line propagates a static adjoint color index. On each intermediate time slice, Gauss law includes that external source at the spatial location of the line. The transfer-matrix representation is therefore of the form

$$
G(t)=\langle v,e^{-t(H_{\mathrm{adj}}-E_0)}v\rangle,
\tag{8}
$$

with endpoint state $v$ created by the field-strength insertion and a static adjoint source. It is a gluelump channel, not the ordinary source-free current-factor Hamiltonian. This statement is about the Gauss constraint and does not import a higher-dimensional static-line ultraviolet divergence into this two-dimensional problem.

A proof of (6) would consequently bound the spectral support sampled in (8). It would still require a separate charged-to-neutral spectral comparison and a completeness argument to imply a gap for every nonvacuum state of $H_{\mathrm{cur}}$. The direct equal-time Poincaré criterion in [bulk-gap.md](bulk-gap.md) avoids this change of source sector, while the [near-null limit](near-null-limit.md) gives a separate positive-momentum construction.

