# Mass sign and center-sector convention

Status: a confirmed discrepancy between the two lattice sources, 2026-10-29. The supplied problem remains authoritative and is not modified. The discrepancy changes the conditional small-mass prediction at even rank, but the heavy-mass calculation alone is not a counterexample in the required small-mass order of limits.

Resolution update: the later [exact blocking](blocked-gauge.md), [Wilson positivity](continuum-positivity.md), and [uniform sector comparison](sector-form-limit.md) give the required nonpositive rank-two continuum limsup. The [negative report](../output/counterexample.md) resolves the literal proposition without relying on the conditional infrared formula or heavy-mass continuation below.

## Literal comparison

Let $Z_j$ act by $\exp(2\pi i k(r_j)/N)$ on the link-$j$ representation, and set

$$
s_N=\frac{N(N-1)}2\pmod N
=\begin{cases}0,&N\text{ odd},\\N/2,&N\text{ even}.\end{cases}
$$

The original [Dempsey–Klebanov–Pufu–Søgaard SU(2) lattice paper, arXiv:2311.09334v2, equation (4.7)](https://arxiv.org/html/2311.09334v2#S4.SS2.SSS1) defines

$$
\mathcal U_j^{\mathrm{old}}=(-1)^{(j+1)(N-1)}Z_j.
\tag{1}
$$

The later [arXiv:2409.19164v2, equation (2.35)](https://arxiv.org/html/2409.19164v2#S2.SS3), for the generating center element, instead defines

$$
\mathcal U_j^{\mathrm{new}}=(-1)^{j(N-1)}Z_j.
\tag{2}
$$

Both are topological on gauge-invariant states. They differ by the constant center phase

$$
\mathcal U^{\mathrm{old}}=e^{2\pi i s_N/N}\mathcal U^{\mathrm{new}}.
\tag{3}
$$

The problem fixes $p_{\mathrm{bare}}=k(r_0)$, so it uses (2). Thus

$$
p_{\mathrm{old}}=p_{\mathrm{bare}}+s_N\pmod N.
\tag{4}
$$

For even $N$, the old neutral sector is the bare sector $p_{\mathrm{bare}}=N/2$. For odd $N$, the distinction disappears. Equation (4) is a label conversion, not a proposed change to the problem.

## The Hamiltonian did not change

The original source's equation (3.3) and the later source's equation (2.8) both use

$$
H=\sum_j\left[\frac{g^2a}{2}L_j^2
-\frac i2\big(a^{-1}+(-1)^j m\big)\chi_j^A U_j^{AB}\chi_{j+1}^B\right],
\tag{5}
$$

with link $j$ joining sites $j$ and $j+1$. Consequently, at $m=+1/a$, only the even hopping bonds remain. There is no compensating mass-sign change between (1) and (2).

## Original dimer calculation

[Appendix D of arXiv:2311.09334v2](https://arxiv.org/html/2311.09334v2#A4) explicitly takes $m=+1/a$. Its equations (D.1)–(D.2) pair the spins across even links. The text preceding (D.3) fixes a spin $\ell$ on an odd link and finds

$$
\ell_{\mathrm{odd}}=\ell,
\qquad
\ell_{\mathrm{even}}\in\ell\otimes\tfrac12
=\{\ell+\tfrac12,\ell-\tfrac12\}.
\tag{6}
$$

Equation (D.7) gives the first electric correction, apart from a common shift, as $g^2L\ell(\ell+1)/2$. The lowest positive-heavy-mass branch therefore has $\ell=0$ on odd links and $\ell=1/2$ on even links. It is neutral under (1), but its link-0 N-ality is one.

By contrast, the later paper's equation (4.1), citing this same appendix, assigns $r$ to even links and $R\otimes r$ to odd links. Those parities are opposite to (6) for the positive mass in (5). The two statements cannot both describe the same positive-mass dimer point with the same site numbering.

The general-rank dimer wavefunction and its center character are treated separately in the holonomy calculation. The original SU(2) source already confirms the shift without needing that generalization.

## An analytic small-mass check at strong lattice coupling

The original source's equation (5.9a) gives the even-bond action on the minimal electric state with even links $1/2$ and odd links zero:

$$
\left(-\frac i2\chi_{2k}^A U_{2k}^{AB}\chi_{2k+1}^B\right)P
=-\frac34 Z_kP.
$$

Its odd-bond action leaves this minimal electric subspace, so $P B_{2k+1}P=0$. Uniform hopping selects $Z_k=+1$ at the first nontrivial order. Therefore, directly from the displayed Hamiltonian,

$$
\frac1M\left\langle\frac{\partial H}{\partial m}\right\rangle
=-\frac38+O\big((ga)^{-2}\big)
\tag{7}
$$

in the old neutral sector, which is bare $p=1$ for SU(2). Translation gives the opposite slope in bare $p=0$.

This establishes the direction of the perturbative slope at strong **lattice** coupling; it does not control $a\to0$ at fixed $g$. The printed leading sign in the same source's equation (5.21) is positive, while (5.9a), the Hamiltonian derivative (5.20), and the negative condensate discussed afterward give the opposite sign. Equation (7) follows from (5.9a) directly and does not use that inconsistent printed sign or a Padé continuation.

No exact all-spacing sector-ordering theorem was located in the original source. Its continuum condensate value is obtained numerically or by Padé extrapolation. Those calculations are not being used as proof here.

## Conditional small-mass consequence

Suppose the usual continuum operator matching holds with the positive-heavy-mass origin fixed by (6), and write the positive mass matching coefficient as $\kappa_N>0$. The sine law proved in the infrared category then gives, relative to the physically neutral sector $s_N$,

$$
e_p(m)-e_{s_N}(m)
=2\kappa_Ngm\sin\!\left(\frac{\pi((p-s_N)\bmod N)}N\right)+o(gm).
\tag{8}
$$

At even rank, the problem subtracts $e_0$ rather than $e_{s_N}$. Thus its conditional profile is

$$
e_p(m)-e_0(m)
=2\kappa_Ngm\left[\left|\cos\frac{\pi p}{N}\right|-1\right]+o(gm).
\tag{9}
$$

Every nonzero bare sector has a negative leading difference in (9). For $N=2$, it is $-2\kappa_2gm$.

Equation (9) is conditional. The dimer calculation lies at $m/g\to\infty$, whereas the proposition concerns $m/g\downarrow0$ after the continuum and infinite-volume limits. No absence of a phase transition or adiabatic continuation across masses is assumed. Establishing a phase-adjusted positive-twist inequality for the prescribed regulator would prove the relevant ordering directly and would avoid the need to prove nonzero $\kappa_N$; see [sector-positivity.md](sector-positivity.md).

## A limited fixed-background identity

For possible use in that ordering problem, let $S$ be the unitary covariant shift on the periodic even-site chain and let $\Gamma_j=(-1)^j$. Define

$$
K=S-S^\dagger,\qquad V=\Gamma(S+S^\dagger).
$$

Then

$$
\{K,V\}=0,\qquad K^2+V^2=-4I.
\tag{10}
$$

Thus the instantaneous free-fermion spatial matrix proportional to $-i(tK+mV)$ is gapped for every fixed set of spatial links when $t,m>0$. This does not prove positivity of the Euclidean Pfaffian with time-dependent gauge fields: a time-dependent transformation can produce additional connection terms. It is therefore only a possible ingredient in a transfer-matrix or Wilson-operator argument, not a substitute for one.

More concretely, parallel-transporting each odd Majorana to its even partner makes the spatial block resemble an accretive Wilson block, $(t+m)I-(t-m)S_{\mathrm{coarse}}$. The two temporal connections then differ by the electric field of the intra-cell link. This violates the conjugate-block hypothesis of the usual sufficient Majorana-positivity criterion; temporal gauge and constant even spatial links cannot both be imposed on an arbitrary history. The exact pointwise obstruction is recorded in [staggered-positivity.md](staggered-positivity.md). Integrated positivity after gauge averaging, especially for SU(2), is a distinct possibility and has not been excluded by this observation.
