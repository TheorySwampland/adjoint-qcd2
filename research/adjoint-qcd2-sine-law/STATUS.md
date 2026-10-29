# Research status

Updated: 2026-10-29. The exact proposition in [the authoritative input](input/66-adjoint-qcd2-sine-law.md) is **false already for $N=2$**, by the analytic comparison below. The derivation is complete in this research record and awaits independent review. The original input is unchanged.

## Resolution

For every fixed $L,g,m>0$, the specified untruncated Hamiltonian satisfies

$$
\limsup_{\substack{M\to\infty\\M\ \mathrm{even}}}
\bigl[E_{2,1}(M,L;m,g)-E_{2,0}(M,L;m,g)\bigr]\leq0.
$$

Consequently, if the required continuum and infinite-circumference limits exist, the stipulated $T_{2,1}$ is nonpositive. If a required limit fails, the existence clause fails instead. Either case contradicts the proposition. The argument keeps positive $m$ fixed during the cutoff limit and never substitutes a different reference sector into the input.

Read [the negative-resolution report](output/counterexample.md). Its proof chain is:

1. [Exact blocking](work/blocked-gauge.md) identifies the fine and coarse physical Hilbert spaces, preserves the fermion Hamiltonian, and gives the center conversion $q=p-1$ for SU(2).
2. [Canonical Wilson positivity](work/continuum-positivity.md) proves $E^W_q\geq E^W_0$ at every finite coarse cutoff, with arbitrary time-dependent gauge histories.
3. [Uniform sector comparison](work/sector-form-limit.md) proves $(E^f_1-E^f_0)-(E^W_0-E^W_1)\to0$ along the full even-$M$ sequence, using the direct finite-CAR tail estimates and common finite form domain.

No infrared assumption, nonzero condensate, mass adiabatic continuation, or proof of the individual limits is needed for this negative conclusion. Independent review is outstanding; it is not being substituted for further work on an unresolved proof step.

## Main finding

The positive-mass sector convention in the input's explanatory text is inconsistent with its literal Hamiltonian and link-zero label. The original SU(2) source defines its neutral center generator as minus the bare link-zero center action; the later source removes that sign but reverses the link parities when citing the positive-heavy-mass calculation. Exact dimers put the positive-heavy free vacuum at bare $p=s_N=N(N-1)/2\pmod N$, which is $N/2$ for even rank. A uniform free-fermion gap and Kato transport preserve this center character for every positive mass. See [the source comparison](work/sector-convention.md) and [the exact holonomy construction](work/holonomy-gluing.md).

The heavy calibration alone did not settle small mass. The subsequent exact blocking and uniform Wilson comparison now supply the required continuum-sign obstruction without extrapolating from that endpoint. Under conventional infrared matching, the shifted even-rank profile would be $2\kappa_Ngm[|\cos(\pi p/N)|-1]$, but the negative resolution does not depend on that stronger conditional formula.

## Infrared advance

A complete all-rank derivation of the sine profile has been obtained **inside the proposed infrared Cardy theory**, using the conformal-embedding category described by Edie-Michell–Snyder and Edie-Michell–Wenzl. This derivation is new to this research record and awaits independent review; no claim about priority in the wider literature is made.

Its normalized condensates are indexed by subsets $S\subseteq\{1,\ldots,N-1\}$. Here $k$ denotes the category sector with its unit vacuum at zero; it must not be silently identified with the input's bare link-zero label:

$$
u(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N},
\qquad k(S)=\sum_{j\in S}j\pmod N.
$$

The category-sector minimum is attained by $S=\{k\}$ for $k\ne0$, and by the empty subset for $k=0$. Therefore

$$
\min_{k(S)=k}u(S)-\min_{k(S)=0}u(S)=2\sin\frac{\pi k}{N}.
$$

The proof controls every vacuum of this infrared model, not only selected candidate vacua. See [the result report](output/infrared-result.md) and [the full category derivation](work/interpolation-category.md).

## Continuum advance

A direct finite-CAR argument bounds the vacuum-subtracted Coulomb tail by $C_{N,mL}R^{-1/2}(\mathcal E+1)$ uniformly in the staggered cutoff. It also gives low-eigenvalue and heat-trace convergence for an auxiliary frozen-holonomy Coulomb model. For the resolution, these estimates are used to compare the two full finite gauge Hamiltonians on the same physical Hilbert space, including the rotor and soft modes. This bypasses a separate global continuum construction. See [the finite-cutoff estimate](work/lattice-current.md), [the continuum form calculation](work/coulomb-form.md), and [the decisive comparison](work/sector-form-limit.md).

## Requirement status

| Requirement | Current evidence | Status |
| --- | --- | --- |
| Read the root entry in full and begin the exploration | `ENTRY.md` read in full; parallel analytic routes and persistent records created | Done |
| Well-defined finite regulator and nonempty sectors | Compact electric operator, bounded perturbation, alternating representation construction | Established baseline; recorded |
| Treat every $g>0$ | Exact finite-operator scaling $H(m,g,L)=gH(m/g,1,gL)$ | Reduced exactly to $g=1$ |
| All-rank infrared sector minimization | Exact strict-subset fusion matrix, double commutator, unique adjoint eigenmode, polygon inequality | Derived within the specified infrared/Cardy model; awaits review |
| Continuum energy differences for every fixed $L$ | Full fine/coarse sector comparison gives nonpositive limsup; individual limits need not be established to refute the conjunction | Not separately asserted |
| Infinite-circumference limit in the required order | Every existing inner difference is nonpositive, so every existing subsequent tension is nonpositive | Existence not needed for the contradiction |
| Identification of the regulator's infrared theory and mass normalization | Not used in the negative proof; exact finite blocking fixes the required sector shift | Remains a separate physical problem |
| Positive finite coefficient of $gm$ | Nonpositive stipulated tension is incompatible with the demanded positive sine slope whenever the limits exist | Excluded for the literal rank-two formulation |
| Strict positivity on a common small-mass interval | Exact comparator ordering plus uniform sector comparison gives nonpositive tension if defined | Contradicted already at $N=2$ |

The research goal is resolved negatively by contradicting the specified conjunction. The unproved individual existence and conventional mass-matching questions are not required to strengthen this contradiction and are not claimed as solved.

## Record map

* [Category proof](work/interpolation-category.md): preferred short route to the full condensate spectrum and its minima.
* [Infrared induction](work/ir-all-rank.md): simple fundamental-induced vacua, exact candidate values, and mass-matrix support on the abelian-ideal graph.
* [Neighbor character](work/neighbor-character.md): local character independence and a residue proof of the graph's induced eigenpairs.
* [Graph spectrum](work/hasse-spectrum.md): explicit quadratic-fermion diagonalization of the representation-theoretic graph, including center sectors.
* [Subset spectrum](work/subset-spectrum.md): center-character calculation, discovery record, and the limits of Perron-vector constraints.
* [Regulator limit](work/regulator-limit.md): finite-operator identities, spin-structure check, ultraviolet matching estimate, and remaining convergence requirements.
* [Spectral bridge](work/spectral-bridge.md): exact scaling, mass-selection theorem, ultraviolet obstruction to a naive bounded-perturbation argument, and sufficient renormalized-response estimates.
* [Continuum construction](work/continuum-construction.md): the nearest constructive sources and a heat-trace-ratio criterion that would imply the fixed-circle ground-energy limit.
* [Sector convention](work/sector-convention.md): original/later source discrepancy, exact heavy calibration, and the conditional negative even-rank profile.
* [Holonomy gluing](work/holonomy-gluing.md): exact finite-cutoff gauge chart, center transitions, wall domain, and positive free-vacuum center class.
* [Lattice current](work/lattice-current.md): uniform finite-CAR Coulomb-tail bound and auxiliary spectral convergence.
* [Coulomb form](work/coulomb-form.md): current-model construction, massive dressing, and holonomy estimates.
* [Susceptibility ultraviolet estimate](work/susceptibility-uv.md): exact free staggered logarithm and integrable state-dependent singularity estimates.
* [Mass matching](work/mass-matching.md): quantitative nonvanishing criterion and a countermodel to positivity/gap shortcuts.
* [Sector positivity](work/sector-positivity.md), [staggered positivity](work/staggered-positivity.md), and [positive-mass ordering](work/positive-mass-ordering.md): the useful Fourier ordering lemma, failure of pointwise Trotter positivity, and the remaining SU(2) ordering target.
* [Blocked gauge](work/blocked-gauge.md), [Wilson positivity](work/continuum-positivity.md), and [sector form comparison](work/sector-form-limit.md): the three components of the completed negative argument.
* [Wall form](work/wall-form.md): a separate route to singular-form convergence and the obstruction to a naive cutoff embedding.
* [Integrated positivity](work/integrated-positivity.md) and [integrated coefficient](work/integrated-coefficient.md): useful finite-parameter side results from the alternative direct ordering route.

The Python files in `work/` concern finite representation-theoretic graphs. They do not diagonalize the spatial gauge Hamiltonian or fit string tensions. No lattice numerical study was performed.

## Handoff

Independent review should start with the negative-resolution report and its three proof dependencies. Earlier route notes retain their local hypotheses and failed attempts; statements about an unresolved direct finite-cutoff ordering problem do not override the later continuum comparison.

The conventional sine law referenced to the actual positive-mass vacuum, a complete continuum construction, and a nonzero bilinear plateau remain possible future research topics. They are distinct from resolving the literal candidate, and the input has not been revised to substitute them.
