# 66. Small-mass k-string sine law in SU(N) adjoint QCD2

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/hep-th-open-problems-significance-2026-09-28.md#problem-66) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/evaluation-criteria-v2-2026-09-28.md) · [Revision and review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md)

Stable problem ID: 66. Revised 2026-10-29. **Well-posedness: Pass for the specified revised version. Precision: A. Open status: Status uncertain.**

The question is whether a small positive fermion mass produces strictly positive string tensions with a universal sine profile across the flux sectors. The reference sector is fixed below; proving that it is the lowest-energy-density sector is part of the conjecture.

## Specified proposition

### Lattice model

Fix an integer $N\geq2$, gauge coupling $g>0$, fermion mass $m>0$, circumference $L>0$, and an even integer $M\geq2$. Set $a=L/M$. Sites and links are labelled by $j\in\mathbb Z/M\mathbb Z$; link $j$ joins sites $j$ and $j+1$. The gauge group is SU(N), and the fermions obey periodic boundary conditions.

Choose Hermitian fundamental generators $T^A$, $A=1,\ldots,N^2-1$, with

$$
\operatorname{tr}(T^AT^B)=\tfrac12\delta^{AB},
\qquad [T^A,T^B]=if^{ABC}T^C.
$$

Repeated color indices are summed. The unconstrained Hilbert space is

$$
\mathcal H_{\rm full}
=L^2\!\left(\mathrm{SU}(N)^M,d\mu_{\rm Haar}^{\otimes M}\right)
\otimes\mathcal F_{N,M},
$$

where Haar measure is normalized and $\mathcal F_{N,M}$ is the irreducible complex Clifford module of dimension $2^{M(N^2-1)/2}$. Its Hermitian Majorana operators satisfy

$$
\{\chi_j^A,\chi_\ell^B\}=\delta_{j\ell}\delta^{AB}I,
\qquad \chi_{j+M}^A=\chi_j^A.
$$

Both fermion-parity sectors are included. On each link, $U_j$ acts by multiplication by the fundamental SU(N) matrix, and

$$
U_j^{AB}=2\operatorname{tr}(T^AU_jT^BU_j^{-1}).
$$

On smooth wavefunctions, the self-adjoint left and right electric generators are the closures of

$$
L_j^A\Psi=-i\left.\frac{d}{dt}\right|_{t=0}
\Psi(\ldots,e^{itT^A}U_j,\ldots),
\qquad
R_j^A\Psi=-i\left.\frac{d}{dt}\right|_{t=0}
\Psi(\ldots,U_je^{itT^A},\ldots).
$$

Define the fermionic gauge charge and physical Hilbert space by

$$
Q_j^A=-\frac i2f^{ABC}\chi_j^B\chi_j^C,
\qquad
\mathcal H_{\rm phys}
=\bigcap_{j,A}\ker(L_j^A-R_{j-1}^A-Q_j^A).
$$

On this space, use the Hamiltonian

$$
\boxed{
H_{N,M,L}(m,g)=\sum_{j=0}^{M-1}\left[
\frac{g^2a}{2}L_j^AL_j^A
-\frac i2\left(a^{-1}+(-1)^jm\right)
\chi_j^AU_j^{AB}\chi_{j+1}^B
\right].
}
$$

Take the self-adjoint operator defined by the closed electric quadratic form plus the bounded fermion-link term, restricted to $\mathcal H_{\rm phys}$. Every link retains all of $L^2(\mathrm{SU}(N))$: there is no representation cutoff, added counterterm or independent four-fermion interaction. This is the staggered-Majorana model of [2409.19164v2, equations (2.1)–(2.8)](https://arxiv.org/html/2409.19164v2#S2.SS1).

### Flux sector

For an irreducible SU(N) representation $r$, define its N-ality $p(r)\in\mathbb Z/N\mathbb Z$ by

$$
D_r(e^{2\pi i/N}I_N)=e^{2\pi i p(r)/N}I_r.
$$

In the Peter–Weyl decomposition of the link Hilbert spaces, write $r_0$ for the representation on link 0. Set

$$
s_N=\begin{cases}
0,&N\text{ odd},\\
N/2,&N\text{ even}.
\end{cases}
$$

For $k\in\mathbb Z/N\mathbb Z$, let $\mathcal H_k\subset\mathcal H_{\rm phys}$ be the closed subspace with

$$
p(r_0)=s_N+k\pmod N,
\qquad
\mathcal E_{N,k}(M,L;m,g)
:=\inf\operatorname{spec}\!\left(H_{N,M,L}(m,g)\big|_{\mathcal H_k}\right).
$$

The label $k$ is used throughout the tension formula. The reference $k=0$ is bare link-0 N-ality $s_N$, not necessarily bare N-ality zero. For example, at SU(2), $k=0$ selects bare N-ality one and $k=1$ selects bare N-ality zero. This fixes the reference by convention; it does not assume that the interacting vacuum lies there.

### Tension and limit order

For $m>0$, define, if the limits exist,

$$
D_{N,k}(L;m,g):=
\lim_{\substack{M\to\infty\\M\text{ even}}}
\left[\mathcal E_{N,k}(M,L;m,g)-\mathcal E_{N,0}(M,L;m,g)\right],
$$

$$
T_{N,k}(m,g):=\lim_{L\to\infty}\frac{D_{N,k}(L;m,g)}L.
$$

The first limit is at fixed $N,L,m,g$, with $a=L/M$; the second sends $L$ through positive real values. Both energies in each difference use the same Hamiltonian. In particular, $D_{N,0}=T_{N,0}=0$.

### Conjecture

For every $N\geq2$, there exist constants $\delta_N>0$ and $c_N\in(0,\infty)$ such that:

1. For every $g>0$, every $0<m<\delta_Ng$, and every $k=0,\ldots,N-1$, the limit $D_{N,k}(L;m,g)$ exists as a finite real number for every $L>0$, and the subsequent limit $T_{N,k}(m,g)$ exists as a finite real number. Moreover,

    $$
    T_{N,k}(m,g)>0,\qquad 1\leq k<N.
    $$

2. For every fixed $g>0$ and every $1\leq k<N$,

    $$
    \boxed{\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}
    =c_N\sin\!\left(\frac{\pi k}{N}\right).}
    $$

Thus the physical limits are taken in the order **continuum at fixed circumference → infinite circumference → small positive mass**, with $N$ fixed throughout. The coefficient $c_N$ is shared by all $k$ and $g$. In particular,

$$
\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{T_{N,1}(m,g)}
=\frac{\sin(\pi k/N)}{\sin(\pi/N)}.
$$

Strict positivity makes $k=0$ the unique minimizing sector in bulk energy density. It does not require a unique vacuum state within that sector or the same minimizing sector at every finite circumference. No continuation from large mass is assumed. No value of $c_N$, finite-mass correction, uniformity in $N$ or large-$N$ limit is asserted.

**Precision A.** The finite operator, Hilbert space, sector label, reference energy, cutoff sequence and limit order are fixed. Existence of the spectral limits, vacuum-sector selection and a positive finite mass slope are conclusions to prove.

**Scope: candidate regulator formulation of the vacuum-relative sine-law conjecture.** This is a specified spectral problem for the Hamiltonian above. Its identification with continuum adjoint QCD2 and the proposed infrared description is not assumed.

## Existing baseline and remaining advance

[Komargodski–Ohmori–Roumpedakis–Seifnashri, 2008.07567v2, §6.4, equation (6.50)](https://arxiv.org/html/2008.07567v2#S6.SS4) proposes the physical all-rank sine law. Its calculations through $N=5$ use the proposed infrared gauged-WZW description; the all-rank extension involves discrete gauging and vacuum-energy minima. The [2025 Hamiltonian study](https://arxiv.org/html/2409.19164v2#S4) and [2026 infinite-lattice condensate tests](https://arxiv.org/html/2601.16262v1#S4.SS1) provide numerical evidence, not a proof of the ordered spectral limits above.

The [reviewed SU(2) comparison](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md#reviewed-result) implies nonnegativity of the present tension whenever its required limits exist. It establishes neither existence, strict positivity, a nonzero first mass response nor the all-rank sine profile. These remain the target, together with the continuum and infrared identification needed for its physical interpretation.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Affirmative completion would establish the quantitative small-mass confinement law and vacuum-sector selection across this gauge-theory family, beyond low-rank infrared calculations and numerical evidence. It does not solve four-dimensional confinement.

**Mathematics: Tier 2, lower.** The result would control continuum and infinite-volume spectral differences of an interacting gauge Hamiltonian and relate their first mass responses at all ranks. A calculation inside an assumed infrared theory or a nonnegative SU(2) comparison is weaker than this conclusion.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium confidence. Mathematics: Tier 3 upper–Tier 2 lower, medium confidence. These assess affirmative completion of the present proposition. The earlier reference-convention refutation is not assigned these ratings.

## Well-posedness and open-status check

The compact-group electric operator and bounded finite-cutoff fermion term give a well-defined finite spectral problem. The sector, mass sign and limit prescriptions are explicit. The remaining continuum limits and symmetry restoration are proof obligations, not unspecified choices.

**Status uncertain.** The October 29 review supports the reference-sector correction and leaves this exact spectral conjecture unresolved; it is not an exhaustive new literature search. Source support for the physical sine law does not establish the status of every regulator formulation. The superseded bare-reference statement, its reviewed refutation and the convention comparison are retained in the [dated record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/4d6e859aab4cba3611afec312d6fb643a829ba1d/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md).
