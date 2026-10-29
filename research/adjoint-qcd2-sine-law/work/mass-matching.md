# Mass matching and nonvanishing

Status: analytic reduction and obstruction to several proposed shortcuts, 2026-10-29. No proof of a nonzero matching coefficient for the specified regulator is obtained. This record does not revisit the category calculation in [interpolation-category.md](interpolation-category.md).

The later [sector-convention finding](sector-convention.md) shifts the positive-heavy origin by $N/2$ at even rank. The coefficient considered here is that of the conventional infrared mass channel; a nonzero value alone would not establish the input's positive tension relative to bare sector zero. A proof of the opposite sector ordering could refute that positivity without resolving the nonvanishing question.

## Exact operator to match

The mass source is fixed by the problem. At finite cutoff its derivative is

$$
V_{M,L}:=\frac{\partial H_{N,M,L}}{\partial m}
=-\frac{i}{2}\sum_{j=0}^{M-1}(-1)^j\chi_j^A U_j^{AB}\chi_{j+1}^B.
$$

The spatially averaged mass density is $\mathcal M_{M,L}=V_{M,L}/L$. This definition retains the source's positive-mass convention; no sign change or counterterm is introduced.

Suppose the continuum theory and its vacuum-space limit have been constructed. In the category normalization already derived, the desired matching is

$$
\mathcal M_{\mathrm{IR}}=g\kappa_N D,
\qquad
D(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N}.
\tag{1}
$$

A sector-independent identity contribution cancels from the tension; it may be removed when discussing (1). At the massless point the chiral symmetry makes the nontrivial component odd. The target needs a finite $\kappa_N\ne0$ and the sign aligned with the positive-mass reference. For the positive orientation in (1), the category result gives $c_N=2\kappa_N$.

There are two distinct matching questions. The ultraviolet question identifies the staggered source with the canonical continuum bilinear. The infrared question asks whether that particular bilinear has a nonzero projection onto the dimension-zero mass channel. A perturbative ultraviolet renormalization calculation does not by itself settle the second question.

## What the operator-flow source supplies

[Delmastro–Gomis, arXiv:2211.09036, equations (1.7)–(1.9) and §2.4](https://arxiv.org/html/2211.09036) identifies current-primary fermion operators with nontrivial infrared operators. Its adjoint mass example maps the one-box Schur operator to the adjoint/vector topological primary. Accepting this **operator map**, including its asserted nontriviality, supplies $\kappa_N\ne0$; one should not then count nonvanishing as another independent assumption.

However, matching the list of vacua or the symmetry category alone is weaker than matching this operator. The source explicitly conditions its full infrared identification on equating the deep infrared with the strict strong-coupling gauged-WZW limit. It does not give a volume-uniform lower bound for the long-distance correlator of the specified staggered bilinear. Establishing that operator-level bridge remains necessary for the regulated proposition.

The distinction is particularly sharp in a topological infrared theory. A UV operator can transform in the correct symmetry channel yet have zero projection on the vacuum space, with all of its spectral weight in massive excitations. Symmetry permits a nonzero projection; it does not generally force it for an arbitrarily specified UV operator.

## A quantitative sufficient condition

Let $P$ project onto a degenerate vacuum multiplet and let $\mathcal M$ denote a Hermitian mass-density observable in a construction where this projection is well defined. The zero-energy part of its two-point function in the uniform vacuum mixture is

$$
\lim_{\tau\to\infty}\frac1d\operatorname{Tr}\big(P\mathcal M(\tau)\mathcal M(0)P\big)
=\frac1d\operatorname{Tr}\big((P\mathcal M P)^2\big)
=\frac1d\|P\mathcal M P\|_{\mathrm{HS}}^2.
\tag{2}
$$

Equation (2) follows by inserting energy eigenstates. A gap suppresses matrix elements involving excited states, but it gives no lower bound on the remaining vacuum matrix element.

For the fermionic NS vacuum basis labeled by all subsets $S\subset\{1,\ldots,N-1\}$, one has

$$
2^{-(N-1)}\operatorname{Tr}D=0,
\qquad
2^{-(N-1)}\operatorname{Tr}D^2
=\sum_{j=1}^{N-1}\sin^2\frac{\pi j}{N}
=\frac N2.
\tag{3}
$$

Indeed, $D=\sum_j(2n_j-1)\sin(\pi j/N)$, and the independent uniform signs have zero mean and unit variance. Therefore the plateau in (2), if the matching (1) holds, is

$$
\frac N2\,g^2\kappa_N^2.
\tag{4}
$$

A strictly positive lower bound of order $g^2$ on this plateau would prove nonvanishing without computing $\kappa_N$. Reflection positivity supplies nonnegativity only. Applying (2) to the actual regulator requires constructing the vacuum multiplet and respecting continuum first, infinite volume second. It does not justify interchanging those limits with the small-mass derivative.

The ordinary susceptibility measures different data. For a nondegenerate finite-volume ground state of $H_0+mV$,

$$
-E_0''(0)=2\sum_{n>0}\frac{|\langle n|V|0\rangle|^2}{E_n-E_0}\ge0.
\tag{5}
$$

It can be positive even when $PVP=0$. Thus a positive susceptibility cannot replace the lower bound in (4).

## Explicit obstruction to a positivity shortcut

The following finite-dimensional example is not a counterexample to adjoint QCD. It shows that several proposed general arguments cannot establish its linear coefficient without an additional mass-overlap input.

Take two superselection sectors and, for $\Delta>0$, define

$$
H_0(m)=\begin{pmatrix}0&m\\m&\Delta-m\end{pmatrix},
\qquad
H_1(m)=\begin{pmatrix}0&m\\m&\Delta+m\end{pmatrix}.
\tag{6}
$$

These Hamiltonians depend affinely on the mass. At $m=0$ they have degenerate sector ground energies and a gap $\Delta$. Let $U=\operatorname{diag}(I_2,-I_2)$, $S=\operatorname{diag}(1,-1)$, and

$$
C=\begin{pmatrix}0&S\\S&0\end{pmatrix}.
$$

Then

$$
CU=-UC,
\qquad CH(m)C=H(-m),
\tag{7}
$$

for $H=H_0\oplus H_1$. This is the center/chiral anticommutation pattern of the rank-two case.

For $m>0$, $H_1-H_0=\operatorname{diag}(0,2m)$ is positive. Both eigenvalues increase strictly, so $Z_0(\beta,m)>Z_1(\beta,m)>0$ for every $\beta>0$. Both center-twisted traces, $Z_0+Z_1$ and $Z_0-Z_1$, are positive. The Euclidean transfer-matrix construction is reflection positive.

Nevertheless, the ground energies are

$$
E_p(m)=\frac{d_p-\sqrt{d_p^2+4m^2}}2,
\qquad d_0=\Delta-m,\quad d_1=\Delta+m,
$$

and hence

$$
E_1(m)-E_0(m)=\frac{2m^3}{\Delta^2}+O(m^5),
\qquad
-E_p''(0)=\frac2\Delta>0.
\tag{8}
$$

The linear projection is zero: $PVP=0$. Thus strict ordering, a gap, positive twisted amplitudes, reflection positivity, positive susceptibility, and the mass-sign symmetry all coexist with a vanishing linear coefficient. Taking homogeneous tensor copies separately within each superselection sector makes (8) extensive while keeping its cubic leading dependence. This construction only demonstrates the logical insufficiency of the listed principles; it does not preserve all microscopic structure of the target gauge theory.

At the level of an infrared effective potential, the same issue appears if the symmetry-allowed coefficient is $g^2f(m/g)$ with $f(x)=x^3$ rather than $f(x)=x$. The sector permutation under $m\mapsto-m$ is unchanged, while the required $T/(gm)$ limit vanishes.

## Index information and its limitation

[Cherman–Jacobson–Tanizaki–Ünsal, arXiv:1908.09858v3, §4 and Appendix A](https://arxiv.org/html/1908.09858v3) gives the nonzero-mode quartet structure and the mod-two index. On a torus with center background $k$,

$$
\zeta=(N^2-1)\operatorname{Arf}(s)+(N-1)k\pmod2.
\tag{9}
$$

With antiperiodic Euclidean time, this implies the finite-volume relation

$$
\mathcal Z_k(-m)=(-1)^{(N-1)k}\mathcal Z_k(m).
\tag{10}
$$

For odd $N$, every such finite-volume amplitude is even in $m$. A one-sided nonzero condensate therefore necessarily relies on a nonuniform infinite-volume limit. For even $N$, an odd background can have a single zero-mode pair and a term $mB_k+O(m^3)$ with positive $B_k$ in a positive Pfaffian convention. The existence of this finite-volume term gives no uniform lower bound on $\mathcal V^{-1}\partial_m\log Z$ as the Euclidean volume $\mathcal V$ diverges.

The stronger historical zero-mode count in special Cartan backgrounds is not protected. [Smilga, arXiv:2104.06266v2, §5](https://arxiv.org/html/2104.06266v2#S5) demonstrates lifting of additional zero-mode pairs. Neither the special-background count nor the surviving mod-two index is an all-rank proof of an extensive bilinear condensate.

## Dirac-spectrum reformulation

There is a complementary positive-measure criterion. In a constructed continuum functional integral with the positive-heavy-mass Pfaffian orientation, write the anti-Hermitian Dirac eigenvalues as $i\lambda_n$. The reference-sector measure can be expressed as the equal sum over center backgrounds, as in [sector-positivity.md](sector-positivity.md). First keep an ultraviolet cutoff. For a Majorana fermion,

$$
\partial_m\log\operatorname{Pf}(D+m)
=\frac12\operatorname{Tr}(D+m)^{-1}.
\tag{11}
$$

If $\rho_{\mathcal V,m}(\lambda)$ is the ensemble-averaged spectral density per Euclidean volume, counting the full $\pm\lambda$ spectrum including its multiplicities, then

$$
\frac1{\mathcal V}\partial_m\log Z
=\frac12\int_{\mathbb R}\rho_{\mathcal V,m}(\lambda)
\frac{m}{\lambda^2+m^2}\,d\lambda.
\tag{12}
$$

The zero eigenvalues can equivalently be separated as $\langle n_0\rangle/(2m\mathcal V)$. Removing the ultraviolet cutoff in two dimensions requires the usual sector-independent vacuum-energy subtraction: the unrenormalized condensate has a term proportional to $m\log\Lambda$. A chirally even local subtraction does not change the one-sided coefficient at $m=0$ after renormalization. If the infinite-volume and small-mass density limits are regular enough for the approximate-delta-function argument, the renormalized version of (12) becomes the Majorana version of the [Banks–Casher relation](https://doi.org/10.1016/0550-3213(80)90255-2):

$$
\Sigma_N:=\lim_{m\downarrow0}\lim_{\mathcal V\to\infty}
\frac1{\mathcal V}\partial_m\log Z
=\frac\pi2\rho(0).
\tag{13}
$$

Here $\Sigma_N=-\partial_m e_0(0^+)$ in the positive orientation. Under (1), $\Sigma_N=g\kappa_N\cot(\pi/2N)$, so a positive density $\rho(0)$ would establish the desired nonzero coefficient. Formula (13) is a criterion, not a proof that $\rho(0)>0$. A protected finite number of zero modes is insufficient to produce an extensive accumulation of near-zero eigenvalues. The mass dependence of the measure and the order of limits must also be controlled.

## Most useful next input

The cleanest missing input is a positive long-distance mass-bilinear plateau, or an equivalent nonzero vacuum projection, for the continuum limit of $V_{M,L}$. A proof of the full operator-flow map from the specified regulator would supply it directly. A controlled lower bound on the near-zero Dirac spectral density would supply another route, but is a substantial dynamical assertion. Positivity and anomaly identities help fix signs and permitted patterns; they do not remove this dynamical obligation.
