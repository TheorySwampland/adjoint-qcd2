# Local gauge moments and the conditional Pfaffian normalization

Date: 2026-10-30. Status: an exact heat-kernel collar comparison, an annealed unweighted local-inverse theorem with arbitrary exterior mixing, and exact conditional-moment reductions. Pure Yang–Mills core laws have uniform densities when a positive-area collar is integrated out, even when their outer boundary is subsequently mixed with the actual interacting exterior law. A randomized local gauge witness transfers fixed-torus rough-gauge moments to exterior-uniform moments of gauge-invariant localized inverse norms under that resampling law. The interacting core law contains an additional normalized conditional Pfaffian. Its missing positive conditional moment is isolated below. No exterior-volume-uniform Pfaffian entropy bound is asserted.

## Pure gauge collar comparison

Let $C$ be a simply connected core strictly inside a simply connected disk $D$, with a collar of positive physical area. Use the heat-kernel action at any finite planar refinement and retain every representation. Denote the corresponding positive heat-kernel times by

$$
T_C>0,\qquad T_B>0,\qquad T_D=T_C+T_B.
$$

They are proportional to the physical areas at fixed coupling. Let $\nu_C$ be the pure Yang–Mills disk law in $C$ with its boundary holonomy integrated, in any fixed local tree gauge. Its based boundary holonomy $H_C$ has density $K_{T_C}(v)\,dv$.

For unbased boundary holonomies $u,v$, the annulus amplitude is

$$
K^{\mathrm{cyl}}_{T_B}(u,v)
=\int_G dh\,K_{T_B}(u h v^{-1}h^{-1}).
\tag{1}
$$

This follows either from gluing a based cylinder and integrating its relative framing, or directly from the character expansion:

$$
K^{\mathrm{cyl}}_{T_B}(u,v)
=\sum_r e^{-T_BC_2(r)}\chi_r(u)\chi_r(v^{-1}).
$$

Heat-kernel convolution gives

$$
\int_Gdv\,K_{T_C}(v)K^{\mathrm{cyl}}_{T_B}(u,v)
=K_{T_D}(u).
$$

Consequently, after fixing the full outer boundary of $D$ up to its gauge-equivalent holonomy $u$ and integrating the collar,

$$
\boxed{\displaystyle
\frac{d\nu_{C\mid u}}{d\nu_C}(U_C)
=\frac{K^{\mathrm{cyl}}_{T_B}(u,H_C(U_C))}{K_{T_D}(u)}.}
\tag{2}
$$

If a relative framing is retained, omit the Haar integral in (1). All bounds below remain unchanged. The same formulas hold at each refinement because they use the exact heat-kernel semigroup, not an approximation to a continuum action.

Define $k_-(T)=\min_{g\in G}K_T(g)>0$ and $k_+(T)=\max_{g\in G}K_T(g)<\infty$. Compactness and strict positivity at positive time imply

$$
\boxed{\displaystyle
a_-:=\frac{k_-(T_B)}{k_+(T_D)}
\leq\frac{d\nu_{C\mid u}}{d\nu_C}
\leq\frac{k_+(T_B)}{k_-(T_D)}=:a_+.}
\tag{3}
$$

The constants depend only on the two physical areas and the coupling, not on the outer holonomy, exterior volume, or refinement. Every positive mixture of allowed outer center lifts obeys the same bounds. A fixed center-lift constraint may restrict which mixtures occur, but does not change (3) for any retained lift.

For every nonnegative local observable $G(U_C)$,

$$
\nu(G\mid\text{all data outside }D)\leq a_+\nu_C(G),
\tag{4}
$$

provided the collar has been integrated and the conditioning is the actual pure-gauge disk disintegration. The positive collar is essential: taking its area to zero destroys the uniform heat-kernel bounds.

## What survives an interacting exterior average

Let $\nu$ be the pure gauge law on the full finite system, $W>0$ the complete canonical Majorana weight, and

$$
\mu=\frac{W\nu}{Z},\qquad Z=\nu(W).
$$

Let $\eta$ denote all retained data outside $D$, let $\nu_\eta$ be the conditional pure law inside $D$, and put

$$
z_\eta=\nu_\eta(W),
\qquad
d\pi_1(\eta)=\frac{z_\eta}{Z}\,d\nu_E(\eta).
\tag{5}
$$

Here $\pi_1$ is the actual interacting exterior marginal. The joint resampling law

$$
\widehat\mu(d\eta,dU_D)=\pi_1(d\eta)\nu_\eta(dU_D)
\tag{6}
$$

keeps that exterior and refreshes the disk with the pure conditional law. Integrating (4) against any exterior distribution, in particular $\pi_1$, gives

$$
\boxed{\quad
\widehat\mu(G_C)\leq a_+\nu_C(G_C).
\quad}
\tag{7}
$$

Thus a local pure-law moment really does survive this actual-exterior mixture. The assertion is uniform in exterior volume. It does not say that $\mu(G_C)$ has the same bound: (6) is not the interacting core marginal.

Any fixed measurable gauge-choice map constructed from the core variables alone preserves (3) and (7) under pushforward. Hence moment or approximation bounds for that same local representative transfer. A globally selected rough gauge on a torus need not be a function of the core variables. In particular, the specific Chevyrev–Shen GFF-plus-remainder coupling used in [pfaffian-remainder.md](pfaffian-remainder.md) cannot be transferred merely by restricting (2) to gauge-equivalence classes. One must first supply a compatible local representative or a gauge-invariant formulation of the needed norm. The distinction is independent of the elementary heat-kernel comparison.

## Gauge-invariant local inverse under the resampling law

For the unweighted localized inverse, gauge invariance resolves the representative issue without constructing a conditional GFF decomposition. The following argument uses a randomized gauge witness from one fixed auxiliary torus. It does not choose an uncontrolled minimizing gauge.

Choose a fixed torus $\Sigma_0$ containing the core disk $C$, with complement of positive heat-kernel time $T_E$. The pure Yang–Mills amplitude of this punctured torus, as a function of the core boundary holonomy $v$, is

$$
F_E(v)=\int_{G^2}dh\,dk\,
K_{T_E}(v^{-1}[h,k]).
\tag{7a}
$$

The commutator orientation is immaterial for the bounds. If $\rho_C$ is the restriction of the normalized fixed-torus Yang–Mills law to the core local gauge class, then disk gluing gives

$$
\frac{d\rho_C}{d\nu_C}(x)
=\frac{F_E(H_C(x))}{Z_{\Sigma_0}},
\qquad Z_{\Sigma_0}=\nu_C(F_E).
$$

Since $k_-(T_E)\leq F_E\leq k_+(T_E)$,

$$
\boxed{\quad
\nu_C(G)\leq\frac{Z_{\Sigma_0}}{k_-(T_E)}\rho_C(G)
\quad(G\geq0).
\quad}
\tag{7b}
$$

Both laws in this formula concern the local gauge class, not a separately imposed gauge fixing. All constants refer to the fixed auxiliary torus.

Use the representative $A^{\mathrm{CS}}$ from [Chevyrev–Shen, Corollary 2.21 and §2.4](https://arxiv.org/pdf/2302.12160v3). It represents the pure Yang–Mills law on $\Sigma_0$ and has every finite local $C^{-\kappa}$ norm moment for each $\kappa>0$. The source uses a Polish rough-connection orbit space and gauge transformations in the closure of smooth $C^\alpha$ maps, with $\alpha>2/3$. For localization, take the standard-Borel core orbit variable $x$, represented equivalently by the corresponding countable local holonomy data, and disintegrate this one fixed representative over $x$:

$$
\kappa_x(dA)=\operatorname{Law}(A^{\mathrm{CS}}\mid x).
\tag{7c}
$$

This is a regular conditional probability kernel on the supplied representative space. It is supported, for $\rho_C$-almost every $x$, on representatives whose restriction has local gauge class $x$. We only restrict its fields to the matching patch and multiply by fixed smooth cutoffs. This construction does not assert that the representative is a deterministic local function, that its GFF decomposition remains independent after conditioning, or that its conditional rough norm is uniformly bounded for every $x$.

Let $\chi$ be a fixed smooth scalar cutoff supported strictly inside $C$. Supply a global massive Dirac realization $D_{\mathrm{glob}}$ which extends the local class $x$, is compatible with the natural rough local domain, and obeys $\|D_{\mathrm{glob}}^{-1}\|\leq1/m$. The exterior may be arbitrary. The unweighted estimate of [local-resolvent.md](local-resolvent.md), for any Schatten exponent $s>2$, has the form

$$
X(D_{\mathrm{glob}})
:=\|\chi D_{\mathrm{glob}}^{-1}\|_{\mathcal S_s}
+\|D_{\mathrm{glob}}^{-1}\chi\|_{\mathcal S_s}
\leq C(1+\|\rho A\|_{C^{-\kappa}})^b,
\tag{7d}
$$

where $\rho$ is a fixed cutoff equal to one on the local matching region, and $A$ is any compatible local representative. The constants depend on the fixed patch, cutoffs, $m$ and $s$, but not on the exterior.

The qualification “any representative” is justified for these unweighted norms. A $C^\alpha$ gauge transformation with $\alpha>2/3$ is a unitary multiplier on $L^2$ and a bounded multiplier on $H^{1/2}$. Distributional Leibniz, or smooth approximation in a slightly weaker Hölder topology, gives

$$
D_{A^g}(g\psi)=gD_A\psi.
$$

It therefore transports the natural domain

$$
\{\psi\in H^{1/2}:D_0\psi+i\gamma\cdot A\psi\in L^2\}
$$

onto the transformed domain. The required products are defined because the gauge regularity exceeds $1/2$ and the connection roughness is below $1/2$. Unitary conjugation preserves the massive inverse norm. Scalar cutoffs commute with the gauge multiplier, so $X$ is unchanged. A local gauge change may be continued arbitrarily outside the matching patch, or the global realization may simply be conjugated by an extending unitary; only its local compatibility and massive inverse bound enter (7d).

For any finite $p\geq1$, put

$$
G_p(x)=\int\kappa_x(dA)\,
(1+\|\rho A\|_{C^{-\kappa}})^{bp}.
$$

This is measurable by disintegration, and $\rho_C(G_p)<\infty$ by the fixed-torus moment theorem. Since (7d) holds in every witness gauge and its left side is invariant,

$$
X(D_{\mathrm{glob}})^p\leq C^pG_p(x)
\tag{7e}
$$

for every supplied compatible exterior, outside a core-law null set. The null set is also null for $\nu_C$ by (7b), and for every pure conditional core law by (3). There is no need to choose a gauge witness depending on the actual exterior.

Combining (7), (7b), and (7e) proves the annealed theorem

$$
\boxed{\displaystyle
\mathbb E_{\widehat\mu}
\left(\|\chi D_{\mathrm{glob}}^{-1}\|_{\mathcal S_s}
+\|D_{\mathrm{glob}}^{-1}\chi\|_{\mathcal S_s}\right)^p
\leq
C^p a_+\frac{Z_{\Sigma_0}}{k_-(T_E)}
\mathbb E_{\mathrm{CS}}
(1+\|\rho A^{\mathrm{CS}}\|_{C^{-\kappa}})^{bp}
<\infty.}
\tag{7f}
$$

This is uniform in the exterior volume and in its mixing law, including the actual interacting exterior marginal $\pi_1$. The global inverse still contains that exterior. The core itself is sampled from the pure conditional law as in (6). The statement applies to the supplied continuum natural rough realizations. Its canonical spatial-regulator analogue additionally requires the uniform local multiplier/matching hypothesis explicitly stated in local-resolvent.md; the continuum gauge representative alone does not verify that hypothesis for the inherited random lattice histories.

Only unweighted Schatten norms have been transferred. Expressions with free Sobolev weights $J_s$ at the ends are not invariant under a rough gauge multiplier without additional control of that multiplier. Rough source norms and coordinate-dependent determinant scores likewise require joint gauge-covariant formulations or separate estimates. Nor does (7f) give the moment under the actual interacting core law; that law has the density (8) below. The theorem supplies a clean hybrid local-inverse moment without assuming a conditional Chevyrev–Shen decomposition.

## Bounded local source consequence

There is an immediate nonlinear consequence for bounded sources. Let $a_1,a_2,a_3$ be Hermitian connection profiles supported where $\chi=1$, and put

$$
V_j=i\gamma\cdot a_j,
\qquad M_j=\|V_j\|_{L^\infty}<\infty.
$$

The full affine-continuum Majorana third variation is the trace from [local-pfaffian-variation.md](local-pfaffian-variation.md):

$$
D^3\log W(A)[a_1,a_2,a_3]
=\frac12\operatorname{Re}\operatorname{Tr}
\left(R_AV_1R_AV_2R_AV_3+R_AV_1R_AV_3R_AV_2\right).
$$

Since $V_j=\chi V_j$, three Schatten-three factors give the direct bound

$$
\boxed{\quad
|D^3\log W(A)[a_1,a_2,a_3]|
\leq\|R_A\chi\|_{\mathcal S_3}^3\prod_{j=1}^3M_j.
\quad}
\tag{7g}
$$

The full global inverse remains in this expression. Equation (7f), with moment exponent $3p$, proves every finite $p$th moment of (7g) under $\widehat\mu$, uniformly in the exterior and its mixing law.

The statement also holds uniformly along a bounded local interpolation $A_t=A+t a$, $0\leq t\leq1$. Use the same witness gauge $g$ chosen for the base field in (7c). The transformed source is $a^g=gag^{-1}$, with unchanged pointwise matrix norm. On the fixed patch,

$$
\|\rho A_t^g\|_{C^{-\kappa}}
\leq\|\rho A^g\|_{C^{-\kappa}}+C\|a\|_{L^\infty}.
\tag{7h}
$$

No derivative of $g$ enters the source term; the embedding of $L^\infty$ into $C^{-\kappa}$ suffices. The perturbed vector connection is still massive and accretive. Applying the deterministic local inverse estimate to (7h) gives the uniform-in-$t$ version of (7f), with a constant polynomial in $1+\|a\|_\infty$.

In particular, the actual bounded-source third-order nonlinear remainder is well defined by the convergent local trace

$$
\mathfrak R_3(A;a)
=\frac12\int_0^1(1-t)^2
\operatorname{Re}\operatorname{Tr}(R_{A_t}V_a)^3\,dt.
\tag{7i}
$$

Equivalently it is $\tfrac12\operatorname{Re}\log\det_3(1+R_AV_a)$, with the continuous branch from $t=0$. The operator $R_AV_a$ is in $\mathcal S_3$, and positive mass excludes a zero on the real interpolation. This definition subtracts the first two relative Taylor terms and does not require assigning either an individual divergent first or second trace. Whenever a matched renormalized full Pfaffian is supplied, it is precisely its Taylor remainder after those two terms.

With $M_a=\|V_a\|_\infty$,

$$
|\mathfrak R_3(A;a)|
\leq\frac{M_a^3}{6}
\sup_{0\leq t\leq1}\|R_{A_t}\chi\|_{\mathcal S_3}^3.
$$

Thus for every finite $p\geq1$,

$$
\boxed{\quad
\mathbb E_{\widehat\mu}|\mathfrak R_3(A;a)|^p
\leq C_{p,m,C,a}<\infty,
\quad}
\tag{7j}
$$

with a constant independent of exterior volume and the exterior mixing law. This is an annealed nonlinear source result under the genuine pure-refresh/actual-exterior hybrid law. It does not use weighted rough-source norms, does not control the first two renormalized relative coefficients, and does not replace $\widehat\mu$ by the actual interacting core law. The affine-continuum convention is material: finite link-Wilson variations also contain the contact terms recorded in local-pfaffian-variation.md.

## The additional interacting density

The normalized conditional Pfaffian is

$$
r_\eta(U_D)=\frac{W(U_D,\eta)}{z_\eta},
\qquad \nu_\eta(r_\eta)=1.
\tag{8}
$$

The actual joint measure is exactly $d\mu=r_\eta\,d\widehat\mu$. For $q>1$, define its annealed conditional positive moment

$$
\boxed{\displaystyle
\mathcal R_q(D)
=\mathbb E_{\pi_1}\nu_\eta(r_\eta^q)
=\frac1Z\int d\nu_E(\eta)\,
z_\eta^{1-q}\nu_\eta(W^q).}
\tag{9}
$$

The factor $z_\eta^{1-q}$ is material. A global positive moment $\nu(W^q)$ is not the expression on the right, and a globally fractional-Pfaffian exterior marginal is not $\pi_1$.

Let $p=q/(q-1)$. Hölder and (7) now give the exact local bridge

$$
\boxed{\displaystyle
\mu(|G_C|)
\leq\mathcal R_q(D)^{1/q}
a_+^{1/p}\|G_C\|_{L^p(\nu_C)}.}
\tag{10}
$$

Thus a uniform bound on the correctly normalized quantity (9) transfers pure core rough-norm moments to the actual interacting core. If a determinant comparison uses a collar norm, that collar must lie inside the core region of a larger disk for (10) to apply. Moving to that larger disk does not make its own quantity $\mathcal R_q$ disappear.

Multiplying $W(U_D,\eta)$ by a factor depending only on $\eta$ leaves $r_\eta$ and every conditional Jensen gap unchanged. It does not authorize changing the physical exterior marginal in (5). When an exterior determinant is factored out, $\pi_1$ must still be the marginal of the original full weight.

## A local logarithmic comparison needs only this positive moment

Write $f=\log W$, and choose any exterior-measurable centering $c_\eta$. Put $F=f-c_\eta$. The reverse conditional Jensen gap is

$$
J_\eta=\log\nu_\eta(e^F)-\nu_\eta(F).
$$

Its forward counterpart is

$$
A_\eta=D(\mu_\eta\Vert\nu_\eta)
=\mu_\eta(F)-\log\nu_\eta(e^F)\geq0.
$$

Their sum is the exact local refresh response

$$
\boxed{\quad
A_\eta+J_\eta=\mu_\eta(F)-\nu_\eta(F).
\quad}
\tag{11}
$$

Consequently

$$
\boxed{\displaystyle
\mathbb E_{\pi_1}J_\eta
\leq\bigl(\mathcal R_q(D)^{1/q}+1\bigr)
\|F\|_{L^p(\widehat\mu)}.}
\tag{12}
$$

This follows by applying Hölder to $\mu(|F|)=\widehat\mu(r|F|)$ and using $\widehat\mu(|F|)\leq\|F\|_p$. Taking $c_\eta=\nu_\eta(f)$ eliminates the second mean in (11); an independently constructed local reference may be more convenient for estimating $F$.

Equation (12) keeps the full exterior determinant and uses no inverse-Pfaffian moment. It shows exactly how an exterior-uniform local inverse/score comparison could finish the logarithmic part of the task: it must control the centered response under the resampling law, while (9) supplies the remaining positive normalization. A polynomial bound in a local rough gauge norm can be integrated using (7) only if its support is resampled and a compatible local representative is available. A retained collar sampled from $\pi_1$ instead requires (10) or another actual-law moment estimate.

## Conditional Nelson estimate and its missing envelope

The fixed-torus Nelson argument in [pfaffian-fluctuation.md](pfaffian-fluctuation.md) has a conditional version with explicit requirements. Suppose, after an exterior-only centering, a mollified response $F_{\eta,\varepsilon}$ obeys

$$
\|F_{\eta,\varepsilon}-F_{\eta,\delta}\|_{L^p(\nu_\eta)}
\leq C_p(\eta)(\varepsilon^\alpha+\delta^\alpha),
\qquad \alpha>0,
$$

$$
F_{\eta,\varepsilon}\leq b(\eta)+c\log(\varepsilon^{-1}),
\qquad
\nu_\eta(F_{\eta,\varepsilon})\geq-M(\eta),
\tag{13}
$$

where $c$ and $\alpha$ are uniform. The first estimate alone controls polynomial logarithmic moments, not the normalized positive moment (9).

For $t\geq4b(\eta)+1$, choose $\varepsilon_t=e^{-t/(2c)}$. At that scale the envelope is at most $3t/4$. Markov's inequality for the two-scale difference gives

$$
\sup_\varepsilon\nu_\eta(F_{\eta,\varepsilon}>t)
\leq C'_p C_p(\eta)^p t^{-p}
e^{-p\alpha t/(2c)}.
\tag{14}
$$

For coarser scales the envelope itself excludes the event. Thus, for each $s>0$ and sufficiently large finite $p$,

$$
\nu_\eta(e^{sF_{\eta,\varepsilon}})
\leq C_{s,p}\bigl(e^{4s b(\eta)}+C_p(\eta)^p+1\bigr).
\tag{15}
$$

Jensen supplies $\nu_\eta(e^{F_{\eta,\varepsilon}})\geq e^{-M(\eta)}$. The corresponding normalized $q$th moment is therefore bounded by

$$
C_{q,p}e^{qM(\eta)}
\bigl(e^{4q b(\eta)}+C_p(\eta)^p+1\bigr).
\tag{16}
$$

Uniform $b,M$ and actual-exterior polynomial moments of $C_p$ would suffice. If instead $b$ or $M$ grows as a polynomial of a retained collar rough norm, all finite polynomial moments of that norm do not supply the exponential averages required by (16). No adverse artificial weight is needed to see the gap: (16) is the exact moment quantity generated by applying this argument to the canonical Pfaffian.

Centering $F$ by its conditional mean sets $M=0$, but shifts the upper envelope by that same mean. It does not remove the missing control of $b$.

## Why the global canonical upper bound does not localize itself

The canonical Schatten-Hölder argument bounds the full smooth-history weight by a free-holonomy constant $C_{\Lambda}$ on the full cylinder. After exterior centering it gives only

$$
f_\eta-c_\eta\leq\log C_{\Lambda}-c_\eta.
\tag{17}
$$

Its right side is not known to depend only on the resampled block. For the canonical centering $c_\eta=\log z_\eta$, the actual-exterior average of the resulting exponential bound contains, exactly,

$$
\mathbb E_{\pi_1}\left(\frac{C_\Lambda}{z_\eta}\right)^q
=\frac{C_\Lambda^q}{Z}
\int d\nu_E(\eta)\,z_\eta^{1-q}.
\tag{18}
$$

This is a conditional inverse-partition moment, not a local consequence of the absolute upper bound. Even at $q=1$, the resulting ratio is $C_\Lambda/Z$, whose available estimates are global. A common ultraviolet scalar cancels from these ratios, so adjusting that scalar cannot repair the missing locality.

The actual constant-Cartan adjoint family in [pfaffian-spectrum.md](pfaffian-spectrum.md) also demonstrates why replacing the exterior normalization by a free-field number is poor: its logarithmic determinant has a field-dependent $-|n|\log|n|$ strong-flux contribution at fixed positive mass. A global absolute upper bound does not cancel that contribution from an exterior reference. This observation concerns the bound in (17); it is not a claim that the true local determinant ratio or local entropy diverges in that family.

## Result for the present route

The pure Yang–Mills part can be made local exactly: a positive-area collar gives (3), and every actual-exterior mixture of the pure refreshed core inherits it. The genuinely interacting step is the normalized conditional positive moment (9). Together with a local logarithmic comparison, it would yield the desired annealed Jensen bound through (12).

The current local inverse and score program can address that logarithmic comparison, but a polynomial collar dependence does not by itself establish the conditional Nelson envelope. The remaining quantitative target is either a local canonical upper envelope whose exterior normalization cancels, an actual-law bound strong enough for (16), or a direct bound on (9). None follows from the full-cylinder Hölder bound, the unconditioned torus GFF decomposition, or the pure collar density comparison alone.
