# The \(N=2\) small-mass result

Date: 2026-11-15. **Status: established by the recorded derivations within the inherited continuum/tangent framework; awaiting independent review.** This document consolidates the \(N=2\) conclusion for the [specified revised spectral problem](../input/66-adjoint-qcd2-sine-law.md). It is not an independent certification of that proof chain. **The conclusions below do not extend to \(N\geq3\); the all-rank proposition remains unresolved.**

## Model and convention

Fix \(g>0\), \(m>0\), \(L>0\), an even number \(M\) of sites, and \(a=L/M\). The gauge group is \(\mathrm{SU}(2)\), with generators normalized by \(\operatorname{tr}(T^AT^B)=\delta^{AB}/2\), \(A=1,2,3\). The unconstrained Hilbert space is \(L^2(\mathrm{SU}(2)^M)\otimes\mathcal F_{2,M}\), where \(\mathcal F_{2,M}\) is the irreducible complex Clifford module of dimension \(2^{3M/2}\). Each link retains all of \(L^2(\mathrm{SU}(2))\). The Majoranas obey

$$
\{\chi_j^A,\chi_\ell^B\}=\delta_{j\ell}\delta^{AB},
\qquad \chi_{j+M}^A=\chi_j^A,
\qquad
U_j^{AB}=2\operatorname{tr}(T^AU_jT^BU_j^{-1}).
$$

Both fermion parities are included. The operators \(L_j^A\) and \(R_j^A\) are the left- and right-invariant electric generators on link \(j\). On the Gauss-law subspace
\(L_j^A-R_{j-1}^A-Q_j^A=0\), with
\(Q_j^A=-\tfrac i2\epsilon^{ABC}\chi_j^B\chi_j^C\), use the stipulated self-adjoint Hamiltonian

$$
H_{2,M,L}(m,g)
=\sum_{j=0}^{M-1}
\left[
\frac{g^2a}{2}L_j^AL_j^A
-\frac i2\bigl(a^{-1}+(-1)^jm\bigr)
\chi_j^AU_j^{AB}\chi_{j+1}^B
\right].
$$

The Hamiltonian is defined by its closed electric quadratic form plus the bounded hopping term at fixed \(M\), restricted to the physical subspace. There is no representation cutoff, added interaction, or modification of this finite Hamiltonian. Common scalar conventions used in the continuum analysis cancel from the sector differences.

The revised label is essential: \(s_2=1\). If \(p(r_0)\) is the link-0 representation's \(\mathbb Z_2\) N-ality, then

$$
\mathcal H_k:\quad p(r_0)=1+k\pmod2.
$$

Thus \(k=0\) is bare odd N-ality and \(k=1\) is bare even N-ality. Let \(\mathcal E_{2,k}(M,L;m,g)\) be the spectral infimum in this sector, and define

$$
D_{2,k}(L;m,g)
=\lim_{\substack{M\to\infty\\M\ {\rm even}}}
\left[\mathcal E_{2,k}(M,L;m,g)-\mathcal E_{2,0}(M,L;m,g)\right],
\qquad
T_{2,k}(m,g)=\lim_{L\to\infty}\frac{D_{2,k}(L;m,g)}L.
$$

Every claim uses the order **continuum at fixed circumference, then infinite circumference, then small positive mass**. In particular, a finite-circle mass derivative is not substituted for the bulk-first derivative.

## Exact conclusion

There are constants \(c_2\in(0,\infty)\) and \(\delta_2>0\), independent of \(g\), such that for every \(g>0\):

* For \(0<m<\delta_2g\), \(D_{2,k}(L;m,g)\) exists as a finite real number for every \(L>0\), and \(T_{2,k}(m,g)\) exists and is finite.
* \(D_{2,0}=T_{2,0}=0\), while \(T_{2,1}(m,g)>0\) throughout that interval.
* The first tension coefficient is

    $$
    \boxed{\quad
    \lim_{m/g\downarrow0}\frac{T_{2,k}(m,g)}{gm}
    =c_2\sin\frac{\pi k}{2},
    \qquad k=0,1.
    \quad}
    $$

There is only one nonzero center label at \(N=2\), so the sine-shape assertion here has no independent ratio to compare. Its substantive content is the finite, strictly positive coefficient \(c_2\), together with the specified limit order and sector convention.

More precisely, use the inherited centered physical mass source. Let \(\mathcal T_k\) be the compact class of parity-even, spatially averaged massless tangent states obtained from ordinary physical families whose excess energy per unit length tends to zero. Let \(f_g(\omega)\) be their centered mass-response density, defined through the physical-band source limit, and put

$$
\beta_k(g)=\min_{\omega\in\mathcal T_k} f_g(\omega),
\qquad A(g)=-\beta_0(g).
$$

The recorded results give

$$
\boxed{\quad
0<A(g)<\infty,\qquad
\beta_0(g)=-A(g)<0,\qquad
0\leq\beta_1(g)\leq A(g).
\quad}
$$

The tangent-source theorem identifies the tension slope as

$$
\boxed{\quad
c_2=\alpha_{2,1}
=\frac{\beta_1(g)-\beta_0(g)}g,
\qquad
0<\frac{A(g)}g\leq c_2\leq\frac{2A(g)}g<\infty.
\quad}
$$

The nonzero common amplitude \(c_2\) and the neutral response magnitude \(A(g)\) are distinct quantities. No value of either is computed, and \(c_2=2A(g)/g\) is not asserted. The sign of \(\beta_0\) refers to the fixed centered mass-source convention; the tension coefficient is invariant under a common scalar shift of sector responses.

## Assumption and proof boundary

The conclusion relies on the continuum construction and tangent-state results accepted by [ENTRY.md](../ENTRY.md), together with the subsequent work listed below. In particular:

* The preceding unit supplies the ordered continuum and bulk limits, the finite nonnegative right mass slope, exact scaling, the tangent variational principle, and uniform removal of the physical mass band.
* The current unit supplies actual gauge-compatible source and block channels, canonical chiral joining, finite current mixing slopes, infrared electric control, and calibrated physical center transport. Their domains, Gauss constraints, parity factors and common scalar conventions are part of the derivations.
* The local identification \(\mathrm{SU}(2)_2=\mathrm{SO}(3)_1=\mathfrak F^{\rm even}\), and the localized vector-sector intertwiner, are used as chiral operator-algebra identities in the actual locally normal representation. They do not assume that the interacting infrared theory is a gauged-WZW model.

No uniform excitation gap, spatial-translation KMS property, unique vacuum, numerical Hamiltonian calculation, or interchange of the finite-circle derivative with the bulk limit is assumed. The result is subject to review of these inherited and new interfaces; the links below are the derivation chain, not a claim that independent review has already occurred.

## Chain for the neutral mass response

The direct conclusion \(\beta_0(g)<0\) is [pointed-primary-return.md](../work/pointed-primary-return.md), equations (6)–(11). Its chain is:

1. [anchored-coefficient-algebra.md](../work/anchored-coefficient-algebra.md), [proper-block-extraction.md](../work/proper-block-extraction.md), and [chiral-absorption.md](../work/chiral-absorption.md) construct the actual coefficient channel and ordinary physical reconstruction. [canonical-joining-comparison.md](../work/canonical-joining-comparison.md) and [canonical-primary-realization.md](../work/canonical-primary-realization.md) identify its canonical primary pairing.
2. If \(\beta_0=0\), [tangent-support-induction.md](../work/tangent-support-induction.md) produces a universal support projection \(P\) detecting every compact primary as an error: \(PUP=0\). The current mixing estimates in [current-loop-refresh.md](../work/current-loop-refresh.md) and [current-loop-defect.md](../work/current-loop-defect.md), followed by [current-jensen-support.md](../work/current-jensen-support.md), make \(P\) central in the represented current algebra.
3. [infrared-current-rotation.md](../work/infrared-current-rotation.md) normally implements the asymptotic center seam in the cyclic representation of the current restriction. At the dimension-one boundary, compact Majorana conjugation is the vector simple-current sector and is locally inner-equivalent to this seam. [pointed-primary-return.md](../work/pointed-primary-return.md) retains the local intertwiner, anchor, parity and Klein conventions in making that identification.
4. Under the assumed zero response, the current state has value one on \(P\), whereas the primary-induced current functional has value zero. Centrality makes \(P\) the identity in the cyclic current representation. Normality of the induced functional would therefore give it value one on \(P\), a contradiction.

The inherited neutral minimum is finite and nonpositive. Excluding zero proves \(A(g)>0\). This support argument by itself does not prove positive tension; the next chain supplies phase selection.

## Chain for the nonzero tension amplitude

The strongest recorded comparison is [current-fixed-algebra.md](../work/current-fixed-algebra.md), equations (19)–(22):
\(A/g\leq\alpha_{2,1}\leq2A/g\). Its physical chain is:

1. The preceding unit's [tangent-cone.md](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md) supplies both neutral polar moduli of a charged tangent family and the mass inequality averaging their responses. [polar-current-canonicality.md](../work/polar-current-canonicality.md) identifies the intrinsic smooth-current pairings.
2. [current-fixed-algebra.md](../work/current-fixed-algebra.md) uses a Jones basic-construction state to transfer the all-angle mixing-slope bound. This proves equality for the actual bounded current unitaries and words, rather than inferring a self-adjoint domain from a symmetric \(L^2\) vector.
3. [exterior-electric-metric.md](../work/exterior-electric-metric.md) and [electric-infrared-tightness.md](../work/electric-infrared-tightness.md) control the original charged family's radial energy and broad current return. [polar-finite-transport.md](../work/polar-finite-transport.md) then retains the exact center/winding compensation and proper gauge kernels. Its local completion is supplied by the physical fixed-block construction. [electric-infrared-rate.md](../work/electric-infrared-rate.md) is a quantitative strengthening; a rate is not needed for the strictness conclusion.
4. At \(N=2\), even CAR is the current net. Consequently both polar moduli have the charged state's same physical Haar image. [physical-defect-adjoint.md](../work/physical-defect-adjoint.md) and [haar-index-bound.md](../work/haar-index-bound.md) give the actual Haar operation and positive phase atoms. The preceding unit's [defect-kernel.md](../../adjoint-qcd2-sine-law-2/work/defect-kernel.md) supplies the two-sector orbit law \(f|_{\mathcal O\cap X_k}=(-1)^k c_{\mathcal O}\). Polar comparison orients every such orbit by a neutral minimum, so \(c_{\mathcal O}\leq0\) and \(\beta_1\geq0\).
5. The actual charged cup in [endpoint-descent.md](../work/endpoint-descent.md), with its character from [antisymmetric-cup.md](../work/antisymmetric-cup.md), has multiplier \(r_{2,1}=-1\). A neutral minimizing input therefore gives a charged trial of response \(A\), proving \(\beta_1\leq A\).

The identification
\(\alpha_{2,1}=(\beta_1-\beta_0)/g\)
uses the preceding unit's [mass-tangent.md](../../adjoint-qcd2-sine-law-2/work/mass-tangent.md) and [tangent-mass-source.md](../../adjoint-qcd2-sine-law-2/work/tangent-mass-source.md). The two bounds on \(\beta_1\), together with \(A>0\), prove \(c_2\in(0,\infty)\).

There is also an earlier, weaker route to strictness: [pointed-polar-rigidity.md](../work/pointed-polar-rigidity.md) makes a hypothetical zero-gap charged joining canonical on bounded CAR pairs; [polar-finite-transport.md](../work/polar-finite-transport.md), equations (16)–(17), then contradicts the orbit sign law. The later Jones argument proves the quantitative comparison above and should not be confused with an unproved assumption of canonicality for every higher-rank field joining.

## Chain for the small-mass interval

The preceding unit's [continuum-thermodynamic.md](../../adjoint-qcd2-sine-law-2/work/continuum-thermodynamic.md) establishes the ordered spectral limits. Its [bulk-mass-bound.md](../../adjoint-qcd2-sine-law-2/work/bulk-mass-bound.md) and [bulk-response.md](../../adjoint-qcd2-sine-law-2/work/bulk-response.md) establish the finite right slope and exact scaling. Combined with the strict slope proved above,

$$
T_{2,1}(m,g)=g^2T_{2,1}(m/g,1),
\qquad
\frac{T_{2,1}(m,g)}{gm}\longrightarrow c_2>0.
$$

Choose \(\delta_2>0\) within the established small-mass domain so that
\(T_{2,1}(\mu,1)/\mu\geq c_2/2\) for \(0<\mu<\delta_2\). Scaling then gives the explicit qualitative bound

$$
\boxed{\qquad
T_{2,1}(m,g)\geq \frac{c_2}{2}\,gm>0
\quad\text{for every }g>0,\quad 0<m<\delta_2g.
\qquad}
$$

This selects revised \(k=0\) as the unique minimizing **bulk energy-density sector** on that interval. It does not assert a unique vacuum within that sector or the same ordering at every finite circumference.

## Scope beyond the boundary

**None of the \(N=2\) nonvanishing, positive-amplitude, or strict-tension conclusions above is established for \(N\geq3\) by this argument.** At higher rank the even fermion extension of the current net is nontrivial and the adjoint primary has quantum dimension greater than one. The seam-equivalence return and the even-CAR/current identification used above are therefore unavailable.

The general-rank electric, current-word and bilateral-orbit results remain useful, but they supply neither the missing noninvertible primary return nor saturation of the charged mass lower bound. [STATUS.md](../STATUS.md) and the [batch handoff](../work/batch-handoff.md) record those open tasks. The full all-rank proposition has not been marked complete.
