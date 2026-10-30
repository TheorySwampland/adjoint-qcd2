# Mass response of states with vanishing excess energy density

Date: 2026-10-29. Status: an exact variational characterization of the bulk derivatives derived in [bulk-response.md](bulk-response.md), using the uniform form estimates in [bulk-mass-bound.md](bulk-mass-bound.md). It identifies the state class on which a nonvanishing or defect-matching argument must act. It does not equate this class with the finite-circle ground space.

## Tangent functional

Fix $N,g$ and the common rational mass coordinates with physical reference scale $Q=g$. Write $q_{L,m}$ for the locally subtracted form, and

$$
v_L=\left.\partial_m q_{L,m}\right|_{m=0}.
$$

This is the complete renormalized derivative form, including its coordinate connection. It is not an unregularized bare bilinear. The common massless ground energy is $E_*(L)$ in every sector, by ramond-current-factor.md. Put

$$
h_L[\psi]=q_{L,0}[\psi]-E_*(L)\|\psi\|^2\geq0.
$$

For $\delta>0$, define

$$
r_{k,L}(\delta)=
\inf\left\{\frac{v_L[\psi]}L:
\psi\in\mathcal H_k,\ \|\psi\|=1,\
\psi\in D(q_{L,0}),\ h_L[\psi]\leq\delta L\right\},
\tag{1}
$$

and

$$
s_k^{\mathrm{tan}}(g)
=\lim_{\delta\downarrow0}\liminf_{L\to\infty}r_{k,L}(\delta).
\tag{2}
$$

The limit in $\delta$ exists because the admissible sets shrink as $\delta$ decreases. The uniform first-form bound and coercivity make (1) uniformly bounded for $\delta$ in a fixed bounded interval. Ground vectors ensure that its admissible set is nonempty.

Then

$$
\boxed{\quad
e_k'(0+)=s_k^{\mathrm{tan}}(g),\qquad
\alpha_{N,k}=\frac{s_k^{\mathrm{tan}}(g)-s_0^{\mathrm{tan}}(g)}g.
\quad}
\tag{3}
$$

Here $e_k(m)=\lim_{L\to\infty}E_k(L,m)/L$, and its finite right derivative is the one established by semiconcavity. Thus the relevant states have arbitrarily small **excess energy density**, with volume taken large first. They need not have small total excess energy or large overlap with the exact finite-circle ground projection.

## Uniform Taylor comparison

For a normalized vector satisfying $h_L[\psi]\leq\delta L$, coercivity gives $\mathcal R_L[\psi]\leq C(g^2+\delta)L$. The absolute second-form bound on the common domain consequently yields

$$
\left|q_{L,m}[\psi]-q_{L,0}[\psi]-m v_L[\psi]\right|
\leq C\left(1+\frac\delta{g^2}\right)m^2L
\tag{4}
$$

throughout a fixed small-mass interval. The constant is independent of $L$. This is a form Taylor estimate on a controlled state family. It does not require differentiability of the minimizing vector or a uniform spectral gap.

For fixed $m>0$ and $\delta>0$, use an approximate minimizer of (1) as a trial vector. Equation (4) gives

$$
\frac{E_k(L,m)}L
\leq\frac{E_*(L)}L+\delta+m r_{k,L}(\delta)
+C(1+\delta/g^2)m^2+o(1).
$$

Take a subsequence realizing the lower limit in (2). Both energy-density limits exist, so

$$
e_k(m)\leq e_*+\delta
+m\liminf_{L\to\infty}r_{k,L}(\delta)
+C(1+\delta/g^2)m^2.
$$

Sending $\delta\downarrow0$ at this fixed mass and then $m\downarrow0$ gives $e_k'(0+)\leq s_k^{\mathrm{tan}}(g)$.

Conversely, let $\psi_{L,m}$ be a normalized sector ground vector at positive mass. The uniform ground-energy Lipschitz estimate and the first-form bound give

$$
h_L[\psi_{L,m}]\leq Cg mL.
\tag{5}
$$

Its fixed reference energy is also bounded by $Cg^2L$. Equation (4), now evaluated on this state and using $h_L\geq0$, implies

$$
\frac{E_k(L,m)}L
\geq\frac{E_*(L)}L
+m r_{k,L}(Cgm)-Cm^2.
$$

Taking the volume limit and then the right mass derivative yields the reverse inequality in (3). The common massless density $e_*$ exists by bulk-response.md. No finite-circle derivative has been interchanged with this argument.

## Remaining dynamical input

The positive Gram matrix in [mass-matrix.md](mass-matrix.md) computes $v_L$ on the exact finite-circle ground space. In (1), that is the smaller set with $h_L=0$. Replacing (1) by this set requires a separate argument controlling the response on states whose energy excess is $o(L)$.

This formulation gives two concrete ways to complete the remaining problem. One could identify the limiting tangent functionals with the predicted vacuum algebra and prove its mass coefficient nonzero. Alternatively, a direct inequality separating $s_k^{\mathrm{tan}}$ from $s_0^{\mathrm{tan}}$ would prove a positive bulk slope without first classifying every limiting vacuum. A claim about exact finite-circle ground vectors alone proves neither statement.

An additive change $v_L\mapsto v_L+bL I$ shifts every $s_k^{\mathrm{tan}}$ by the same $b$ and cancels from (3), as required for the reference-relative tension. The formula is stated in the fixed rational coordinate. The companion [physical tangent-source theorem](tangent-mass-source.md) now supplies the ultraviolet and domain control on this entire state class: after the excess density tends to zero, the tangent minimum is the limit of physical-band mass minima as their auxiliary cutoff tends to infinity. Its coordinate commutator is controlled by variational stationarity, not discarded by a ground-eigenvector identity.
