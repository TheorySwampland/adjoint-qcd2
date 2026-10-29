# All rank infrared sine profile and the remaining spectral problem

The all-rank vacuum-minimization step can be derived in the proposed infrared Cardy description of adjoint QCD2. The exact regulator proposition remains unresolved: its continuum and infinite-volume limits, the nonzero mass-operator matching, and the passage to the small-mass derivative have not been established. The infrared derivation below awaits independent review.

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

If the specified gauge Hamiltonian has these vacuum responses multiplied by a nonzero positive coefficient $\kappa_N g$, and if the thermodynamic mass response is controlled, this calculation gives

$$
T_{N,p}(m,g)=2\kappa_N gm\sin\frac{\pi p}{N}+o(gm).
$$

Those physical requirements are additional hypotheses, not outputs of the category calculation.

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

No counterexample to the prescribed Hamiltonian has been found. The current result narrows the unresolved work to the regulator and dynamical bridge; it does not prove the displayed spectral limits or the positive finite coefficient demanded by the input.
