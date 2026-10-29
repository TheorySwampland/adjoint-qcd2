# Positive mass and the neutral flux sector

Date: 2026-10-29. Status: an exact Fourier-ordering lemma and its conditional continuum application. The missing ingredient for the specified Hamiltonian is a positive, correctly normalized twisted Euclidean representation in its continuum limit. No strict string-tension lower bound or nonzero condensate follows from this argument alone.

Resolution update: [canonical positivity for the coarse Wilson comparison](continuum-positivity.md) and the [uniform sector-energy transfer](sector-form-limit.md) now establish the needed rank-two continuum ordering without asserting pointwise positivity for the fine staggered path integral. See [the negative report](../output/counterexample.md).

**Convention correction.** The subsequent [source and dimer analysis](sector-convention.md) finds that the positive-mass free-fermion vacuum has bare link-zero center character $s_N=N(N-1)/2\pmod N$. Thus, for even rank, the natural positive-reference amplitude would be $\zeta^{-s_Nb}W_b$, not $W_b$. The input's assertion that its bare $p=0$ agrees with the original positive-heavy neutral sector is contradicted by the source equations and exact dimer calibration. This substantially changes the intended application of positivity, while leaving the Fourier lemma intact.

## Exact trace identity

Let $U$ be the center generator with eigenvalue $\zeta^p$ on flux sector $p$, where $\zeta=e^{2\pi i/N}$. Suppose $H$ commutes with $U$ and has trace-class heat kernel. Define

$$
Z_p(\beta)=\operatorname{Tr}_{\mathcal H_p}e^{-\beta H},\qquad
W_b(\beta)=\operatorname{Tr}(U^b e^{-\beta H}).
$$

The sector projection gives the exact finite Fourier transform

$$
Z_p=\frac1N\sum_{b=0}^{N-1}\zeta^{-pb}W_b.
$$

If $W_b\geq0$ for every $b$, then

$$
0<Z_p=|Z_p|\leq\frac1N\sum_bW_b=Z_0.
$$

Taking $-\beta^{-1}\log$ and then $\beta\to\infty$ gives

$$
E_p\geq E_0.
$$

More generally, if $\widetilde W_b=\zeta^{-qb}W_b\geq0$, the same argument gives $Z_p\leq Z_q$ and $E_p\geq E_q$. A background contact phase is therefore consequential when the reference sector is fixed.

This is a statement about every finite circumference for which the hypotheses hold. If the continuum and thermodynamic limits of these energy differences exist, their limits remain nonnegative. Strict inequality between partition functions at finite temperature does not imply a strictly positive difference of ground energies or energy densities.

The Fourier identity holds for the exact finite regulator in the input, since its center sectors and trace-class heat kernel are well defined. Positivity of all the twisted traces is an additional hypothesis; positivity of the untwisted trace or of the sector traces does not imply it.

## Continuum Pfaffian orientation

For a real adjoint representation on an orientable Euclidean surface, nonzero massless Dirac eigenvalues occur in quartets, while zero modes occur in opposite-chirality pairs. With a positive heavy Pauli–Villars reference mass, the relative Majorana Pfaffian on a fixed gauge background has factors

$$
\left(\frac{m}{M_{\rm PV}}\right)^{\nu}
\prod_{\text{independent nonzero quartets}}
\frac{\lambda^2+m^2}{\lambda^2+M_{\rm PV}^2},
\qquad m,M_{\rm PV}>0.
$$

Here $\nu$ counts the zero-mode pairs. Every factor is positive. Removing a regulator by real local scalar subtractions preserves its sign, provided that construction exists. The nonzero-mode positivity and zero-mode pairing are established in [Cherman–Jacobson–Tanizaki–Ünsal, arXiv:1908.09858v3, §4.1 and Appendix A](https://arxiv.org/abs/1908.09858v3); the argument here uses only those spectral facts, not that paper's proposed massless confinement scenario.

The positive heavy reference matters. Comparing positive and negative masses instead produces the mod-two-index phase. Adding a discrete topological contact term $\zeta^{qb}$ would also relabel which Fourier sector is neutral. The input fixes its reference by the literal Hamiltonian and bare link-zero N-ality; the descriptive heavy-mass claim cannot override these definitions. The phase cannot be adjusted to rescue a failed limit.

The center-twisted amplitude is represented in the usual continuum formulation by a gauge integral in a background with 't Hooft flux $b$. The adjoint fermion is well defined in such a background. The spin structure is periodic in the spatial direction and antiperiodic in Euclidean time, since this is an ordinary thermal trace, not a supertrace. If the regulated measure has positive Yang–Mills weight and the above Pfaffian orientation, the amplitude in that orientation is nonnegative. Matching it to $\widetilde W_b=\zeta^{-s_Nb}W_b$ would imply $E_p\geq E_{s_N}$, which at even rank is different from ordering relative to the input's $p=0$.

This application assumes the existence of that continuum integral and its equality, including the contact phase, to the trace with the input's sector labels. It does not establish either fact for the displayed staggered Hamiltonian. In particular, a pointwise positivity theorem for a continuum Dirac Pfaffian is not automatically a theorem about a temporally Trotterized staggered Hamiltonian: the latter has a bond mass and two sites per fermion cell, with distinct gauge transport at the two sites. The [exact negative-weight example](staggered-positivity.md) rules out that simple pointwise argument. A transfer-matrix regrouping or convergence argument must supply the identification.

## Consequence for the infrared sign

Suppose the complete infrared condensate spectrum in [the category calculation](interpolation-category.md) is physically realized with an a priori real nonzero coefficient $K_N$:

$$
\sigma(S)=K_Ng\left[-C_N+2\sum_{j\in S}s_j\right],
\qquad C_N=\cot\frac{\pi}{2N},\quad s_j=\sin\frac{\pi j}{N}.
$$

Let $p_*=\sum_{j=1}^{N-1}j\pmod N$. Complementation gives

$$
p(S^c)=p_*-p(S),\qquad u(S^c)=-u(S).
$$

For odd $N$, $p_*=0$. Either sign of $K_N$ gives the same positive sine profile of sector-minimum differences, with coefficient $2|K_N|$.

For even $N$, $p_*=N/2$. If $K_N<0$, sector $N/2$ contains the globally selected full subset and its leading energy lies below that of sector zero. Explicitly, the first-response difference is

$$
\min_{p(S)=N/2}\sigma(S)-\min_{p(S)=0}\sigma(S)=-2|K_N|g.
$$

Consequently, ordering relative to the category's neutral origin rules out the negative orientation at even rank, provided the mass-response identification has also been justified. This separates the sign question from the magnitude question. Positivity can select the orientation; it does not exclude $K_N=0$. The category's origin must still be translated into the input's bare flux label. The positive-heavy calibration gives that origin as $s_N$, so it would imply a nonpositive, rather than positive, tension relative to bare $p=0$ for even rank. This is still conditional on the interacting continuum identification.

## Next use

The most useful further step is to derive the twisted-trace Pfaffian representation directly from the gauge-projected staggered transfer matrix, with its contact term fixed at positive heavy mass, or to obtain it as a consequence of a sector-compatible continuum-convergence theorem. Merely citing a positive continuum determinant would skip precisely the regulator identification required by the input.
