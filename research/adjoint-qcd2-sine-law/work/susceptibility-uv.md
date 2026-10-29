# Ultraviolet cancellation in mass susceptibility differences

For the Hamiltonian normalization in the input, the common free ultraviolet vacuum-energy divergence is

$$
e_a(m)-e_a(0)=-\frac{N^2-1}{4\pi}m^2\log\frac1{a\mu}+\text{finite at fixed }m,\mu.
$$

Its second mass derivative is $-(N^2-1)/(2\pi)\log(1/a\mu)$. The corresponding short-distance mass-density correlator has coefficient $(N^2-1)/(4\pi^2|x|^2)$. This identity singularity is independent of a flux sector or vacuum branch and therefore cancels in their susceptibility difference at the free ultraviolet fixed point and in local perturbative renormalization. The first branch-dependent terms allowed by the ordinary local-operator OPE are integrable in two dimensions.

The calculations below establish the coefficient, a free fixed-holonomy cancellation bound, and a conditional interacting OPE majorant. They do not establish a cutoff-uniform nonperturbative OPE for the interacting sector ground states. No failed limit or other counterexample to the input proposition was found by this route.

## Normalization

Write $D=N^2-1$. The source uses $\{\chi_j^A,\chi_k^B\}=\delta_{jk}\delta^{AB}$ and $\operatorname{tr}_{\rm fund}(T^AT^B)=\delta^{AB}/2$. Thus its continuum mass density is

$$
O=\operatorname{tr}_{\rm fund}(\bar\psi\psi)=\frac12\bar\psi^A\psi^A,
\qquad V=\frac{\partial H}{\partial m}=\int dx\,O(x),
$$

with the continuation to Euclidean signature understood in a consistent Majorana convention. Equivalently, in canonical chiral variables one may use $O=i\sum_A\psi_L^A\psi_R^A$, up to the simultaneous convention for the sign of $m$. The squared correlator coefficient is unaffected by that sign. These are the mass and condensate conventions of [Dempsey et al., equations (1.1), (2.1), (2.8), and (3.14)–(3.15)](https://arxiv.org/abs/2409.19164v2).

For a pure branch with differentiable energy density, the formal susceptibility relation is

$$
e_\alpha''(m)=-\int d^2x\,C_\alpha(x;m),
\qquad C_\alpha=\langle O(x)O(0)\rangle_{\alpha,m}^{\rm connected}.
$$

The sign follows equally from second-order ground-state perturbation theory. A scalar energy counterterm contributes a contact term. It cancels in $e_\alpha''-e_\beta''$ when it is the same in both branches. As explained in [the spectral bridge](spectral-bridge.md), the existence of a suitable pure-branch continuation and interchange of derivatives with limits are separate assumptions.

## Exact free staggered coefficient

Set the link matrices to the identity to extract the ultraviolet free fermion normalization. This auxiliary free problem does not retain the interacting flux-sector structure. Group the sites in pairs and Fourier transform. For a momentum $q$ in the reduced Brillouin zone,

$$
\varepsilon_a(q)=\sqrt{a^{-2}\sin^2(aq)+m^2\cos^2(aq)},
\qquad -\frac\pi{2a}\leq q<\frac\pi{2a}.
$$

There is one complex oscillator per two lattice sites and per adjoint color component, with zero-point energy $-\varepsilon_a/2$. The infinite-volume free energy density is therefore

$$
\begin{aligned}
e_a^{\rm free}(m)
&=-\frac D2\int_{-\pi/(2a)}^{\pi/(2a)}\frac{dq}{2\pi}\,\varepsilon_a(q)\\
&=-\frac{D}{2\pi a^2}\,\mathcal E(1-a^2m^2),
\end{aligned}
$$

where the argument of $\mathcal E(t)=\int_0^{\pi/2}\sqrt{1-t\sin^2u}\,du$ is the elliptic parameter, not the modulus. In particular $e_a^{\rm free}(0)=-D/(2\pi a^2)$.

For $b=a|m|\downarrow0$,

$$
\mathcal E(1-b^2)
=1+\frac{b^2}{2}\left[\log\frac4b-\frac12\right]+O\left(b^4\log\frac1b\right).
$$

This is also obtained from the complementary-modulus expansion in [DLMF 19.12.2](https://dlmf.nist.gov/19.12.E2), translating its modulus convention. Hence

$$
\boxed{
e_a^{\rm free}(m)-e_a^{\rm free}(0)
=-\frac{D m^2}{4\pi}\left[\log\frac4{a|m|}-\frac12\right]
+O\left(Da^2m^4\log\frac1{a|m|}\right).
}
$$

At fixed positive $m$ this gives

$$
\partial_m e_a^{\rm free}(m)
=-\frac{Dm}{2\pi}\left[\log\frac4{am}-1\right]+o(1),
$$

$$
\partial_m^2e_a^{\rm free}(m)
=-\frac D{2\pi}\left[\log\frac4{am}-2\right]+o(1).
$$

The finite constants depend on the regulator. For comparison, a sharp continuum momentum cutoff gives

$$
-\frac D{2\pi}\int_0^\Lambda\left(\sqrt{k^2+m^2}-k\right)dk
=-\frac{Dm^2}{4\pi}\left[\log\frac{2\Lambda}{|m|}+\frac12\right]+o(1).
$$

The logarithmic coefficient agrees. The $m\to0$ logarithm in the auxiliary free theory is an infrared singularity and should not be confused with the cutoff divergence. To isolate the ultraviolet coefficient uniformly near $m=0$, integrate only momenta above a fixed matching scale $\mu\gg m$; that contribution is $-Dm^2/(4\pi)\log(1/a\mu)$ plus finite terms.

## Local free operator product

Normalize the free massless chiral propagators by

$$
\langle\psi_L^A(z)\psi_L^B(0)\rangle=\frac{\delta^{AB}}{2\pi z},
\qquad
\langle\psi_R^A(\bar z)\psi_R^B(0)\rangle=\frac{\delta^{AB}}{2\pi\bar z}.
$$

Double Wick contraction gives

$$
O(x)O(0)=\frac{D}{4\pi^2|x|^2}\mathbf1+\text{less singular operator terms}.
$$

Integrating the identity term on $a<|x|<r_0$ gives $D/(2\pi)\log(r_0/a)$. With the susceptibility sign above, it reproduces the free staggered result.

One can check the entire free massive connected correlator. The Euclidean scalar Green function is $G_m(r)=K_0(|m|r)/(2\pi)$ and the Dirac Green function is $(m-\not\partial)G_m$. The closed Majorana loop carries half the Dirac factor, giving

$$
C_{\rm free}(r;m)
=\frac{Dm^2}{4\pi^2}\left[K_1(|m|r)^2-K_0(|m|r)^2\right].
$$

Since $K_1(t)=t^{-1}+O(t\log t)$ and $K_0(t)=-\log(t/2)-\gamma+O(t^2\log t)$,

$$
C_{\rm free}(r;m)=\frac{D}{4\pi^2r^2}
+O\left(Dm^2[1+|\log(|m|r)|^2]\right).
$$

All terms in this particular vacuum formula are state-independent reference contractions. Their logarithmic corrections are integrable at the origin.

## Fixed holonomy and finite circumference

The ultraviolet logarithm does not depend on a free boundary phase. Let $q_{n,\alpha}=2\pi(n+\alpha)/L$, with $\alpha$ in a fixed bounded interval; adjoint holonomy eigenphases supply precisely such shifts in the free background-field problem. A single Majorana component contributes formally

$$
e_\alpha''(m)=-\frac1{2L}\sum_{n\in\mathbb Z}f_m(q_{n,\alpha}),
\qquad f_m(k)=\frac{k^2}{(k^2+m^2)^{3/2}}.
$$

Use the same symmetric ultraviolet cutoff in the two sums and set aside finitely many low modes. For $|k|\geq\mu\geq2m_0$ and $0\leq m\leq m_0$,

$$
f_m'(k)=\frac{k(2m^2-k^2)}{(k^2+m^2)^{5/2}},
\qquad |f_m'(k)|\leq\frac{3}{2|k|^2}.
$$

The mean-value theorem then bounds the difference of the $n$th summands by a constant times $|\alpha-\beta|L/n^2$. After the prefactor $1/(2L)$, the ultraviolet tail beyond $|n|\geq K$ is bounded by

$$
C\,|\alpha-\beta|\sum_{n\geq K}\frac1{n^2}
\leq\frac{C'|\alpha-\beta|}{K-1},
$$

uniformly in $0\leq m\leq m_0$. Thus the free susceptibility difference has an absolutely convergent ultraviolet limit at every fixed $L$, without interchanging the circumference and cutoff limits. Summing over finitely many adjoint components preserves this property for each fixed $N$.

An exactly zero momentum may contribute a finite-volume $-|m|/(2L)$ term and requires one-sided differentiation. It is a low-mode issue and does not change the ultraviolet cancellation. This free fixed-holonomy result is not a bound on the interacting gauge-field average or on flux-sector ground states; their local regularity still has to be proved.

## State dependent OPE term

The following classification uses ordinary gauge-invariant local polynomial operators at the free ultraviolet fixed point, in a Wilsonian scheme at scale $\mu$. It assumes that no independent marginal four-fermion coupling changes that fixed point.

* The identity has dimension zero and coefficient $D/(4\pi^2r^2)$. Corrections involving $m$ or $g$ can contain logarithms, but multiply the same identity. They cancel between branches.
* The only dimension-one scalar fermion singlet is the mass density $O$. There is no color-singlet operator linear in the non-Abelian field strength. At $m=0$, the local chiral transformation makes $O$ odd and $O(x)O(0)$ even, so the Wilson coefficient of $O$ vanishes. At nonzero mass it requires an odd mass spurion; the free short-distance contraction starts at $m\log(\mu r)$, rather than $1/r$.
* Dimension-two operators include the stress tensor, gauge-invariant quartic fermion operators, and the gauge kinetic density in canonical gauge-field normalization. Their coefficients have no negative power of $r$ at tree level; interaction and mixing effects may supply logarithms. In a scalar rotationally invariant state the spin-two stress-tensor contributions are further constrained, but that improvement is unnecessary for integrability.
* Operators of larger dimension have positive powers of $r$, up to logarithms, in this dimensional expansion.

The single-contraction terms of the massless free product do not introduce a dimension-one chiral singlet: the coincident same-color product $\psi_L^A\psi_L^A$ vanishes, and the first surviving Taylor term contains a derivative and has dimension two. This makes the absence of a $1/r$ scalar term explicit.

Gauge coupling $g$ has dimension one. At a hard scale $k$ its perturbative effects are suppressed by powers of $g^2/k^2$. For the susceptibility, already logarithmic at zero gauge coupling, these insertions reduce the superficial ultraviolet degree; subdivergences are handled by common local counterterms. This supports the universality of the displayed logarithmic coefficient to finite orders in local perturbation theory. It does not bound the nonperturbative remainder or prove that the specified lattice sequence reaches this ultraviolet description without an additional effective interaction.

Define renormalized condensates $\sigma_\alpha=\langle O_R\rangle_\alpha$ and renormalized dimension-two condensates $Q_{i,\alpha}$. The OPE structure suggests

$$
\begin{aligned}
C_\alpha(r;m)-C_\beta(r;m)
={}&O\!\left(m\,\Delta\sigma\,[1+|\log(\mu r)|^k]\right)\\
&+\sum_iO\!\left(\Delta Q_i[1+|\log(\mu r)|^k]\right)
-\Delta(\sigma^2)+\text{higher-dimensional remainder},
\end{aligned}
$$

for some finite logarithmic degree at any fixed perturbative order. This is an OPE assertion, not a demonstrated bound on the exact interacting correlator. At $m=0$ the first line vanishes. Every displayed branch-dependent term is ultraviolet integrable.

Connected correlators are unchanged by replacing $O$ by $O+c(m,a)\mathbf1$. Consequently the additive mass-dependent renormalization of the condensate does not obstruct this cancellation. One must take the connected combination before interpreting bare condensates: separately expanding $\sigma_{\alpha,\rm bare}^2-\sigma_{\beta,\rm bare}^2$ can create apparent cutoff logarithms that cancel against disconnected terms in the full two-point function.

## Conditional uniform majorant

A usable sufficient hypothesis is that the renormalized branch condensate differences above are bounded uniformly in $0\leq m\leq m_0$, and that the OPE remainder obeys a uniform integrable estimate for the actual cutoff states. For example, suppose at every fixed $N$ and fixed physical matching radius $r_0$ one can prove

$$
|C_{\alpha,a}(x;m)-C_{\beta,a}(x;m)|
\leq B_N\left[1+\left|\log\frac{r+a}{r_0}\right|^k\right]
+D_N(r+a)^{-2+\eta},
\quad r=|x|<r_0,
$$

with $\eta>0$ and constants independent of $a,m,L$ in the required range. The power term permits a weaker estimate than the operator classification predicts. The core $r\lesssim a$ must also satisfy the estimate; control only at fixed $r>0$ is insufficient.

The right-hand side is uniformly integrable near the origin. For the logarithmic part,

$$
\int_0^{r_0}r\left|\log\frac r{r_0}\right|^kdr
=\frac{r_0^2 k!}{2^{k+1}}.
$$

The power part integrates to $r_0^\eta/\eta$, up to the angular factor. This supplies the ultraviolet half of the susceptibility estimate in [the spectral bridge](spectral-bridge.md). Infrared clustering, phase continuation, and exhaustiveness of the mass-deformed vacuum list are still needed.

There is also an exact free-field version of a weaker bound. For quasifree states with propagators $S_\alpha=S_{\rm sing}+R_\alpha$, where the common singular part is $O(r^{-1})+O(m\log r)$ and the regular remainders and their differences are uniformly bounded, Wick's theorem gives

$$
|C_\alpha-C_\beta|\leq B(r^{-1}+1+|m\log r|).
$$

This is integrable in two dimensions even without using scalar or parity cancellations. The elementary estimate follows by expanding the difference of the two propagator products: the common singular-square term cancels, leaving a singular factor times a bounded remainder and bounded products. It illustrates the kind of regularity estimate required. Interacting adjoint-QCD vacua are not quasifree, and the corresponding connected four-point remainder must also be controlled.

## Nonperturbative limitation

Equality of the leading $r^{-2}$ coefficients alone is weaker than an integrable bound. A hypothetical difference $1/[r^2\log(r_0/r)]$ is subleading relative to $r^{-2}$ but has a divergent two-dimensional integral. A quantitative remainder estimate is indispensable.

A second qualification concerns the one-form symmetry. A decomposed two-dimensional gauge theory admits topological point operators or central projectors distinguishing universes. They are not ordinary local polynomial fields, so a list of positive-dimension polynomial operators does not by itself exclude every sector-dependent dimension-zero contribution. Perturbative local contractions fix the same identity singularity in each universe, but a nonperturbative proof must establish a sufficiently rapid suppression of any additional sector-sensitive contribution. Simply invoking locality or the absence of a polynomial singlet of dimension below one does not establish that bound.

The most focused next step is therefore a uniform short-distance estimate for the connected mass-density difference in two flux-sector ground states of the specified staggered Hamiltonian, including separations of order $a$. The free calculations determine the necessary subtraction and show no ultraviolet obstruction at that level. They do not supply the required interacting estimate.

Status on 2026-10-29: the free normalization and fixed-holonomy tail bound are explicit derivations; the interacting OPE classification is perturbative; the uniform interacting susceptibility bound and the target spectral limits remain unproved.
