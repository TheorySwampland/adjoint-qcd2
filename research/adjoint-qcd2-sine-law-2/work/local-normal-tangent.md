# Local normality of tangent ground functionals

Date: 2026-10-29. Status: a fixed-block compactness consequence of the physical many-output sewing theorem. Every tangent functional has a normal representative on a fixed interior local algebra, with an energy bound uniform over the tangent class. Short spacetime filters approximate each bounded equal-time Wilson-CAR seed in the corresponding state seminorms. This identifies those physical seeds in the von Neumann closure of the dynamical test algebra and permits a common spatial ergodic decomposition. No identification with a full Haag–Kastler net, local duality theorem, or mass gap is asserted.

## Aligned physical blocks

Use the massless Hamiltonians and the translation- and parity-invariant tangent class $\mathcal T_k$ of [tangent-ground.md](tangent-ground.md). A realizing sequence satisfies

$$
\rho_L(H_{0,L}^{\mathrm{loc}}-E_*(L))=o(L),
\qquad E_*(L)/L\longrightarrow e_*.
\tag{1}
$$

Fix an interval $I$ and choose a physical circumference $R$ so large that $I$, with the additional margins specified below, lies in the unchanged interior of every length-$R$ output of [two-output-sewing.md](two-output-sewing.md). Apply its many-output construction to $\rho_L$ and the fixed auxiliary circles. There are $n-1$ outputs of length $R$ and one remainder of bounded length at this fixed $R$.

Identify the preserved core of each length-$R$ output with the same coordinate interval centered at the origin. Let $\sigma_{a,L,R}$ be its marginal density, and form the aligned average

$$
\sigma_{L,R}=\frac1{n-1}\sum_{a=1}^{n-1}\sigma_{a,L,R}.
\tag{2}
$$

Do **not** average the translations of these output blocks in this construction. Input translation invariance and exact preservation of the joint core algebra give

$$
\operatorname{Tr}(\sigma_{L,R}B_R)=\rho_L(B_L)
\tag{3}
$$

for every bounded physical equal-time test $B$ supported in $I$. Each output pulls the test back to a translated copy in the long input, and those input expectations are equal. The identity includes products of tests. There is no $O(R^{-1})$ error in (3): that error arises only if one subsequently averages the translations of a block, allowing tests to cross its seams.

The energy estimate does not require that subsequent translation average. Equation (29) of tangent-ground.md and the lower bound on the one remainder imply, at fixed $R$,

$$
\limsup_{L\to\infty}
\operatorname{Tr}(\sigma_{L,R}H_{0,R}^{\mathrm{loc}})
\leq e_*R+C_0.
\tag{4}
$$

The constant $C_0$ is independent of the chosen tangent state. Indeed, hybrid coercivity gives a common reference-energy density bound once the excess density in (1) is below a fixed threshold. This is the only density hypothesis used in the local sewing costs. Dividing the input energy by $n-1$ gives $e_*(R-b)$ in the limit; the fixed auxiliary energy and per-collar cost supply $e_*b+C_0$. The remainder contribution divided by $n-1$ vanishes.

## Local time identification

Equation (3) also holds for the dynamical tests needed here. Let a seed have support $I_0$, let its time filters be supported in $[-\tau,\tau]$, and let its spatial filters have fixed compact support. Choose $I$ to include those spatial shifts, the propagation enlargement by $v_N\tau$, and a strictly positive further margin. Place this entire interval inside the preserved core.

The unreduced propagation estimate in [tangent-local-core.md](tangent-local-core.md), equations (4)–(7), compares each full circle evolution with evolution truncated to this same interval. At finite spacing the error is bounded by a polynomial in $a^{-1}$ times $e^{-c/a}$, uniformly in the outer circle. The two truncated local evolutions are intertwined by the core identification: their electric and hopping terms, gauge action, and physical seed are the same there. Taking the fixed-circle continuum limit therefore gives the same bounded evolved local operator in both circles for the stated time window.

Thus the sewing channel preserves these time-filtered tests and their joint products with equal-time core tests. This uses propagation before Gauss reduction, not a locality claim about the gauge-fixed Coulomb kernel. No comparison is made for times whose propagation region reaches an output seam.

## Compactness at fixed circumference

Put

$$
K_R=H_{0,R}^{\mathrm{loc}}-E_*(R)+I\geq I.
$$

The fixed-circle construction gives compact resolvent on sector $k$. Equation (4) bounds $\operatorname{Tr}(\sigma_{L,R}K_R)$ by a finite $C_R$ along a tail of the sequence. For

$$
P_E=1_{[1,E]}(K_R),
$$

the projection has finite rank and

$$
\operatorname{Tr}(\sigma_{L,R}(I-P_E))\leq C_R/E.
\tag{5}
$$

The gentle projection estimate, followed by finite-dimensional compactness on $P_E$, makes this family relatively compact in trace norm. A subsequential limit $\sigma_R$ is a normal density on the physical length-$R$ sector and satisfies $\operatorname{Tr}(\sigma_RK_R)\leq C_R$.

For a joint local weak limit $\omega$ of the input sequence, (3) and its time-filtered version imply

$$
\boxed{\quad
\omega(C)=\operatorname{Tr}(\sigma_R C_R)
\quad}
\tag{6}
$$

on the corresponding interior algebra. The representative need not be unique on the whole circle. Its restriction is normal in the fixed-circle local representation and has the uniform normal extension just constructed. The argument uses a fixed $R$ for a fixed local algebra; it does not take a thermodynamic trace-class limit.

## Uniform approximation by dynamical tests

Let $B$ be a bounded equal-time Wilson-CAR seed of compact support, and choose nonnegative smooth approximate identities $f_\varepsilon,\eta_\varepsilon$ of integral one for time and space. Define

$$
B_\varepsilon
=\int dt\,dx\,f_\varepsilon(t)\eta_\varepsilon(x)
\alpha_t\sigma_x(B)\in\mathfrak A.
\tag{7}
$$

Here $\mathfrak A$ is the dynamical test algebra. The spatial approximation may be omitted when the chosen seed already belongs to its spatially smoothed generating family. The supports in (7) remain in the same fixed preserved interior for all sufficiently small $\varepsilon$.

At fixed circumference $R$, strong continuity of the physical time and spatial translation unitaries gives $B_{\varepsilon,R}\to B_R$ strongly together with adjoints. Write $D_{\varepsilon,R}=B_{\varepsilon,R}-B_R$; its norm is at most $2\|B\|$. For every normal representative in (6), splitting at $P_E$ gives

$$
\begin{split}
\operatorname{Tr}(\sigma_R D_{\varepsilon,R}^\dagger D_{\varepsilon,R})
&\leq2\|D_{\varepsilon,R}P_E\|^2
+8\|B\|^2C_R/E.
\end{split}
\tag{8}
$$

The first term tends to zero because $P_E$ has finite rank. Taking $E\to\infty$ afterward proves

$$
\boxed{\quad
\sup_{\omega\in\mathcal T_k^{\mathrm{joint}}}
\omega\bigl((B_\varepsilon-B)^\dagger(B_\varepsilon-B)
+(B_\varepsilon-B)(B_\varepsilon-B)^\dagger\bigr)
\longrightarrow0.
\quad}
\tag{9}
$$

The superscript denotes jointly realized extensions by the physical equal-time seeds. The constants are uniform over that class. In particular, their values on $B$ are determined by their restrictions to $\mathfrak A$.

For use on GNS vectors, let $C$ be any fixed bounded joint local test and choose a larger fixed $R$ containing both supports and all required time margins. The same argument gives

$$
\omega(C^\dagger D_\varepsilon^\dagger D_\varepsilon C)
\leq2\|D_{\varepsilon,R}C_RP_E\|^2
+8\|B\|^2\|C\|^2C_R/E.
\tag{10}
$$

No energy-domain preservation by $C$ is needed in (10). Its product with the finite-rank $P_E$ still has finite-dimensional range, so strong convergence makes the first term vanish. This proves bounded strong, and strong-adjoint, convergence of $\pi(B_\varepsilon)$ to $\pi(B)$ on the dense joint local GNS vectors.

## Common GNS realization and ergodic restriction

Let $\mathfrak B$ be the equal-time physical Wilson-CAR algebra used in mass-reflection.md. Equations (9)–(10) imply, in every jointly realized tangent representation,

$$
\pi(\mathfrak B)\subseteq\pi(\mathfrak A)'',
\qquad
\overline{\pi(\mathfrak A)\Omega}
=\overline{\pi(\mathfrak A\vee\mathfrak B)\Omega}.
\tag{11}
$$

Thus a spatially ergodic state on $\mathfrak A$ has an ergodic restriction to $\mathfrak B$ in this extension: the latter GNS space is a translation-invariant subspace of the common cyclic space and cannot acquire additional invariant vectors. The same statement applies to the even algebras used for RP; parity is retained throughout.

There is also an affine formulation avoiding an identification of the two invariant centers. The joint extension of a tangent state is unique on each $B$, since $\omega(B)=\lim_{\varepsilon\downarrow0}\omega(B_\varepsilon)$ uniformly over the tangent class. These are uniform limits of continuous affine functionals on its compact state space. The extension therefore commutes with barycentric disintegration. Almost every spatial ergodic component of a minimizing tangent ground state remains in $\mathcal T_k$ by physical reblocking, and its extension restricts to a spatially ergodic state on $\mathfrak B$.

Starting with the RP minimizing extension of [mass-reflection.md](mass-reflection.md), the latter restrictions form its spatial ergodic decomposition on the even physical algebra. The RP closure argument there consequently gives RP and reflection invariance almost everywhere. The mass minimum and ground condition on $\mathfrak A$ are retained by the established tangent disintegration. This supplies the algebraic compatibility that was left open in the earlier RP closure statement.

The conclusion is limited to the explicit physical seed algebra and its dynamical completion. It does not reconstruct arbitrary bounded electric observables or prove a separately postulated full local net to be normal in these representations. It also gives no positive mass one-point lower bound: normality and ergodic RP are compatible with a zero mass expectation.
