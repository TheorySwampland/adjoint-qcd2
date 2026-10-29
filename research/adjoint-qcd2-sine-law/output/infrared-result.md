# All rank infrared sine profile and the remaining spectral problem

The all-rank vacuum-minimization step can be derived in the proposed infrared Cardy description of adjoint QCD2. This remains a conditional infrared result, awaiting independent review. The literal regulated proposition has subsequently been [resolved negatively](counterexample.md) by a separate sector comparison, without using this infrared derivation.

A subsequent [source-convention analysis](../work/sector-convention.md) found a consequential issue: the positive-heavy-mass origin is bare link-zero sector $N/2$ for even rank, whereas the input fixes bare sector zero. Thus the positive sine profile below is a profile relative to the category's neutral origin. Under conventional continuum matching, the input's even-rank differences would instead be negative. The heavy calibration alone did not prove that small-mass conclusion; the later coarse-Wilson comparison supplies the required nonpositive rank-two continuum ordering.

## Result

Fix $N\geq2$. Assume the infrared theory and mass-primary identification used in the gauged-WZW description. In a normalization with positive mass selecting the neutral vacuum, its condensate values have the form

$$
u(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N},
\qquad S\subseteq\{1,\ldots,N-1\},
$$

and the flux of the corresponding vacuum is

$$
p(S)=\sum_{j\in S}j\pmod N.
$$

The bosonic category has some paired vacua with identical values; the formula already includes every possible value relevant to minimization. Fermionization retains the corresponding sector minima.

For any subset in sector $p$, the elementary inequality

$$
\left|1-\prod_{j\in S}e^{2\pi ij/N}\right|
\leq\sum_{j\in S}|1-e^{2\pi ij/N}|
$$

implies

$$
u(S)\geq-\cot\frac{\pi}{2N}+2\sin\frac{\pi p}{N}.
$$

The singleton $\{p\}$ attains this bound when $p\ne0$, and the empty subset minimizes sector zero. Hence the exact normalized sector-minimum differences are $2\sin(\pi p/N)$ for every rank.

If a gauge theory has these vacuum responses multiplied by a nonzero positive coefficient $\kappa_N g$, and if the thermodynamic mass response is controlled, this calculation gives the tension relative to the category's neutral origin,

$$
\mathcal T_{N,p}(m,g)=2\kappa_N gm\sin\frac{\pi p}{N}+o(gm).
$$

Those physical requirements are additional hypotheses, not outputs of the category calculation. For the input's bare labels, retaining the positive-heavy calibration $s_N=N(N-1)/2\pmod N$ would instead give $T_{N,p}=\mathcal T_{N,(p-s_N)\bmod N}-\mathcal T_{N,(-s_N)\bmod N}$. At even rank this is $2\kappa_Ngm[|\cos(\pi p/N)|-1]+o(gm)$. This conversion preserves the stipulated reference rather than retuning it.

## Algebraic mechanism

The necessary all-rank category data are available in [Edie-Michell–Wenzl, arXiv:2504.07201v1, Theorem 4.16 and Corollary 4.17](https://arxiv.org/html/2504.07201v1), using the category identification of [Edie-Michell–Snyder, arXiv:2503.13641v2](https://arxiv.org/html/2503.13641v2). They concern exactly the level-$N$ conformal embedding in this problem.

On normalized fermion-invariant orbit states labeled by $S$, fundamental fusion is

$$
T=2\sum_{j=1}^{N-2}\sigma_j^-\sigma_{j+1}^+
+\sqrt2\,(\sigma_1^++\sigma_{N-1}^-).
$$

Let $\theta=\pi/(2N)$, and let $w$ be its positive dimension vector, with $Tw=T^\dagger w=\csc\theta\,w$. The diagonal matrix $D_{SS}=u(S)$ obeys the directly calculable identity

$$
[T^\dagger,[T,D]]=16\sin^2\theta\,D.
$$

The matrix $T$ is normal. Therefore $Dw$ can have support only at fusion eigenvalues a distance $4\sin\theta$ from $\csc\theta$. The modular-character description makes those eigenvalues sums of selected vertices of a regular $2N$-gon. The determinant-one constraint requires a nontrivial selection to replace at least two vertices of the vacuum selection. Equality at that distance is possible only for the adjoint selection. Thus $Dw$ is the unique adjoint/vector column. The Cardy condensate formula divides this column by $w$, giving $D_{SS}$.

This argument identifies the entire condensate vector and then minimizes it. The [full proof](../work/interpolation-category.md) includes the folding factors, commutator calculation, eigenvalue-isolation argument, and low-rank cases.

A separate route identifies the relevant abelian-ideal graph with a quadratic-fermion operator. Its joint spectrum with the center action has the same subset formula. The [graph derivation](../work/hasse-spectrum.md), [mass-support argument](../work/ir-all-rank.md), and [character/residue calculation](../work/neighbor-character.md) preserve that complementary route.

## What remains for the original proposition

The original statement fixes a full untruncated staggered Hamiltonian and the order continuum at fixed circumference, then infinite circumference, then positive mass tending to zero. An exact identity already reduces its coupling dependence to

$$
T_{N,p}(m,g)=g^2T_{N,p}(m/g,1)
$$

whenever the required limits exist. The hard remaining assertions are existence of those limits and their matching to the infrared result.

The [spectral-bridge analysis](../work/spectral-bridge.md) shows why finite-volume perturbation theory does not settle this. Its operator-norm bound diverges with the cutoff, and even gapped free fields exhibit ultraviolet sequences that invalidate a naive condensate-continuity assumption. A useful sufficient replacement is a bound on sector or phase differences of renormalized mass susceptibilities, together with uniform clustering and an exhaustive treatment of vacuum branches.

The [negative-resolution argument](counterexample.md) now proves a nonpositive limsup of the stipulated rank-two energy difference at fixed circumference and fixed positive mass. This refutes the literal proposition regardless of whether its required limits exist. The category calculation here remains useful for the conventional vacuum-referenced law, but neither it nor the negative argument establishes all the individual spectral limits or the nonzero matching coefficient.
