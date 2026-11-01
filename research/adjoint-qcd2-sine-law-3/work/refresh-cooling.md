# Cooling a refreshed current amplitude

Status: normalized imaginary-time evolution turns a fixed-density packet refresh into an actual neutral scalar-current tangent family, with an explicit energy-density bound and no spectral-gap assumption. The argument retains the physical gauge domain and the common scalar convention. It does not prove that the created primary Gram survives cooling. The exact Gram evolution and the available energy-speed estimate expose that remaining dynamical issue.

Follow-up: the [ground-normalized pairing](doob-primary-pairing.md) identifies the primary Gram as a ratio of positive two-leg functionals and proves a quantitative conditional-amplification constraint on the actual refreshed family. The [electric heat calculation](electric-mass-heat.md) retains the physical band's electric edge/connection leakage. These results do not provide the missing nondecaying lower bound.

## Input and the empty refresh branch

Let $X_L\geq0$ be the normalized unique current-factor ground amplitude at fixed $N,L,g$, and put

$$
h_L=H_{\mathrm{cur},L}^{\mathrm{loc}}-E_*(L)\geq0,
\qquad h_LX_L=0.
\tag{1}
$$

The inherited current-cone construction supplies positivity preservation of $e^{-s h_L}$ in the actual gauge domain, including its holonomy walls. Multiplication by the common scalar $e^{sE_*}$ does not alter that cone property.

Apply the disjoint packet refreshes of [primary-refresh-energy.md](primary-refresh-energy.md), with parameters $t_j\in[0,1)$, and then the scalar-current reduction and translation average used there. Denote the resulting positive normalized scalar amplitude by $P_L$. Before taking a square root, the chiral density is a positive sum over refresh words. Its empty word has weight

$$
p_{\mathrm{empty},L}=\prod_{j=1}^{M_L}(1-t_j).
\tag{2}
$$

Consequently the refreshed density dominates $p_{\mathrm{empty},L}X_L^2$ pointwise in the gauge coordinate. The Clifford conditional expectation and translation averaging preserve this inequality because they fix $X_L^2$. Operator monotonicity of the square root gives

$$
\boxed{\quad
P_L\geq a_LX_L,\qquad
a_L=\sqrt{p_{\mathrm{empty},L}}
=\prod_j\sqrt{1-t_j}.
\quad}
\tag{3}
$$

This is an inequality of positive Hilbert–Schmidt fields, with holonomy conditioned before integration. It is not inferred from a comparison of density matrices after averaging holonomy.

The refresh estimate also gives

$$
\Delta_L:=\langle P_L,h_LP_L\rangle
\leq C_Ng\sum_jt_j.
\tag{4}
$$

For equal $t>0$ and $M_L\asymp_N gL$, the initial fixed physical-band Gram is extensive, while (4) allows excess energy density $O_N(g^2t)$.

## A gap-free normalized cooling bound

For $s>0$ define

$$
Y_{L,s}=e^{-s h_L}P_L,\qquad
Z_L(s)=\|Y_{L,s}\|^2,\qquad
\widehat P_{L,s}=Z_L(s)^{-1/2}Y_{L,s}.
\tag{5}
$$

The cone inequality (3) and $e^{-s h_L}X_L=X_L$ imply

$$
Y_{L,s}\geq a_LX_L,\qquad
a_L^2\leq Z_L(s)\leq1.
\tag{6}
$$

The output is positive, normalized, scalar-current, and neutral. It retains the form domain and all gauge transitions. If $P_L$ was translation invariant, so is $\widehat P_{L,s}$.

Let $\nu_L$ be the spectral probability measure of $h_L$ in $P_L$. Then

$$
Z_L(s)=\int_{[0,\infty)}e^{-2sE}\,d\nu_L(E),
\qquad
\mathcal E_L(s):=
\langle\widehat P_{L,s},h_L\widehat P_{L,s}\rangle
=-\frac12\frac{d}{ds}\log Z_L(s).
\tag{7}
$$

The function $\log Z_L$ is convex. Its tangent slope at $s$ is at least its secant slope from zero, so

$$
\mathcal E_L(s)
\leq-\frac{\log Z_L(s)}{2s}
\leq-\frac{\log a_L}{s}.
\tag{8}
$$

Cooling also makes the mean energy nonincreasing. Thus

$$
\boxed{\quad
\mathcal E_L(s)
\leq
\min\!\left\{
C_Ng\sum_jt_j,\;
\frac1{2s}\sum_j[-\log(1-t_j)]
\right\}.
\quad}
\tag{9}
$$

This uses an extensive logarithm of the empty-branch weight, rather than an exponentially bad inverse of that weight. No bound on a second current moment or on the finite-circle spectral gap is required.

For equal $t\in(0,1)$ and $M_L/L\leq c_Ng+o_L(1)$,

$$
\frac{\mathcal E_L(s)}{g^2L}
\leq
\min\!\left\{
C'_Nt,\;
\frac{c_N[-\log(1-t)]}{2gs}
\right\}+o_L(1).
\tag{10}
$$

Choose any $s_L$ with $gs_L\to\infty$. The normalized amplitudes $\widehat P_{L,s_L}$ then have vanishing excess energy density. The accepted stability estimate supplies bounded reference energy density; translation invariance supplies the corresponding local moments. These are genuine scalar-current tangent families, rather than states in a different source theory or a reversed order of the continuum and volume limits.

The scalar convention causes no extra term in this argument. Both the refresh estimate and $h_L$ use the same physical local convention, and subtracting $E_*(L)$ removes the common energy offset exactly.

## Why the Gram does not follow from (9)

At a fixed physical band $Q$, let $\mathcal M_{Q,L}$ be the bounded self-adjoint current-space operator representing the positive mass Gram on positive amplitudes:

$$
\Gamma_Q(P)=\langle P,\mathcal M_{Q,L}P\rangle,
\qquad
\|\mathcal M_{Q,L}\|\leq C_NQL.
\tag{11}
$$

It is a completely positive sum of primary sandwiches as a map of amplitudes. It is not asserted positive as an operator on arbitrary sign-indefinite Hilbert–Schmidt vectors, nor does it commute with $h_L$.

For $s>0$, spectral smoothing puts $\widehat P_{L,s}$ in the operator domain of $h_L$. Direct differentiation gives the exact identity

$$
\boxed{\quad
\frac{d}{ds}\Gamma_Q(\widehat P_{L,s})
=-2\operatorname{Re}
\langle h_L\widehat P_{L,s},
\mathcal M_{Q,L}\widehat P_{L,s}\rangle
+2\mathcal E_L(s)\Gamma_Q(\widehat P_{L,s}).
\quad}
\tag{12}
$$

No action of $h_L$ on $\mathcal M_{Q,L}\widehat P_{L,s}$ is needed for this formula. Cone positivity of the heat evolution does not give a sign to its right side. The current Hamiltonian and the primary map are different completely positive structures; their composition has no established comparison in either direction.

The actual finite-circle spectral limit makes the issue especially clear. The current ground is simple and

$$
\langle X_L,P_L\rangle\geq a_L>0.
$$

Therefore, for every fixed circumference,

$$
\widehat P_{L,s}\longrightarrow X_L
\quad\text{in norm as }s\to\infty,
\qquad
\Gamma_Q(\widehat P_{L,s})\longrightarrow\Gamma_Q(X_L).
\tag{13}
$$

The right side is strictly positive at each fixed circumference but has no established positive density lower bound. Cooling is therefore compatible with losing the new extensive coherence and returning to the already unresolved current-ground Gram. Equation (13) is a statement about the actual model, not a finite-dimensional analogy or a proposed counterexample.

## What cone domination retains

The inequality (6) does retain one Gram lower bound. Positivity of both differences in the sandwich expansion gives

$$
\Gamma_Q(Y_{L,s})\geq a_L^2\Gamma_Q(X_L),
$$

and hence

$$
\boxed{\quad
\Gamma_Q(\widehat P_{L,s})
\geq\frac{a_L^2}{Z_L(s)}\,\Gamma_Q(X_L).
\quad}
\tag{14}
$$

This bound retains the *old ground* witness. It does not retain the newly created packet witness. For a fixed positive refresh density $a_L^2$ is exponentially small in $L$, and the unknown $\Gamma_Q(X_L)/L$ remains on the right side. Adding more positive current-word terms to the heat evolution does not convert (14) into a lower bound on the refreshed packet component without a quantitative comparison of their primary sandwiches.

## The available energy-speed bound has a volume loss

The normalized flow satisfies

$$
\partial_s\widehat P_{L,s}
=-(h_L-\mathcal E_L(s))\widehat P_{L,s},
$$

$$
\|\partial_s\widehat P_{L,s}\|^2
=\operatorname{Var}_{L,s}(h_L),
\qquad
\partial_s\mathcal E_L(s)
=-2\operatorname{Var}_{L,s}(h_L).
\tag{15}
$$

Consequently, for $0<r<s$,

$$
\|\widehat P_{L,s}-\widehat P_{L,r}\|
\leq
\sqrt{\frac{s-r}{2}
\left[\mathcal E_L(r)-\mathcal E_L(s)\right]}.
\tag{16}
$$

Combining this with the bounded-band norm (11) gives

$$
\left|
\frac{\Gamma_Q(\widehat P_{L,s})-\Gamma_Q(\widehat P_{L,r})}{L}
\right|
\leq
C_NQ
\sqrt{(s-r)
\left[\mathcal E_L(r)-\mathcal E_L(s)\right]}.
\tag{17}
$$

The energy on the right is the total energy, not its density. With only (9), it can be of order $L$, so (17) loses a factor $\sqrt L$ at fixed physical times. Replacing it by the energy density would be unjustified. A local or connected-correlation estimate would be needed to improve this step.

The same limitation applies to a direct norm comparison with the uncooled state. It can be useful on times of order $L^{-1}$, but it gives no retention estimate on the increasing times needed by (10) for a fixed nonzero refresh density.

## Consequence for the nonvanishing route

The energy part of refresh followed by cooling is now controlled: fixed nonzero refresh strength can be cooled to the actual tangent class without a gap hypothesis, using (9). The missing part is a lower bound on the primary Gram along that same normalized flow, at one fixed physical band chosen before the volume limit.

Neither semigroup cone positivity, the logarithmic overlap bound, nor the scalar energy decrease supplies it. Even a bound that decayed as $e^{-Cgs}$ would tend to zero on the cooling times in (10). One needs a retained mass-channel component or another mechanism that does not vanish as the excess energy density is removed.

This note does not infer a nonzero tangent response, a string-tension slope, or a finite-mass energy expansion from cooling. It isolates a concrete actual-model bottleneck after establishing that the cooling states themselves are admissible and energetically tangent.
