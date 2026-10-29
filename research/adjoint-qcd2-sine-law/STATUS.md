# Research status

Updated: 2026-10-29. The exact proposition in [the authoritative input](input/66-adjoint-qcd2-sine-law.md) is **unresolved**. No counterexample has been obtained. The exploration remains active.

## Main finding

The positive-mass sector convention in the input's explanatory text is inconsistent with its literal Hamiltonian and link-zero label. The original SU(2) source defines its neutral center generator as minus the bare link-zero center action; the later source removes that sign but reverses the link parities when citing the positive-heavy-mass calculation. Exact dimers put the positive-heavy free vacuum at bare $p=s_N=N(N-1)/2\pmod N$, which is $N/2$ for even rank. A uniform free-fermion gap and Kato transport preserve this center character for every positive mass. See [the source comparison](work/sector-convention.md) and [the exact holonomy construction](work/holonomy-gluing.md).

This is a confirmed convention discrepancy, **not yet an unconditional small-mass counterexample**. It changes the expected answer under conventional continuum matching: at even rank the input's differences would behave as $2\kappa_Ngm[|\cos(\pi p/N)|-1]$, rather than positive sine tensions. The literal input is retained without relabeling. The priority is now to prove a phase-adjusted ordering inequality, especially for SU(2), or the continuum identification needed to transfer one.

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

A direct finite-CAR argument now bounds the vacuum-subtracted Coulomb tail by $C_{N,mL}R^{-1/2}(\mathcal E+1)$ uniformly in the staggered cutoff. Together with low-mode convergence, this gives low-eigenvalue and heat-trace convergence for an auxiliary frozen-holonomy Coulomb model. The full gauge theory still requires the dynamical holonomy rotor, inherited Weyl-wall domain, and global sector gluing. Exact finite-cutoff formulas for that gluing and cancellation of the apparent Cartan sawtooth connection have been obtained. See [the finite-cutoff estimate](work/lattice-current.md) and [the continuum form calculation](work/coulomb-form.md).

## Requirement status

| Requirement | Current evidence | Status |
| --- | --- | --- |
| Read the root entry in full and begin the exploration | `ENTRY.md` read in full; parallel analytic routes and persistent records created | Done |
| Well-defined finite regulator and nonempty sectors | Compact electric operator, bounded perturbation, alternating representation construction | Established baseline; recorded |
| Treat every $g>0$ | Exact finite-operator scaling $H(m,g,L)=gH(m/g,1,gL)$ | Reduced exactly to $g=1$ |
| All-rank infrared sector minimization | Exact strict-subset fusion matrix, double commutator, unique adjoint eigenmode, polygon inequality | Derived within the specified infrared/Cardy model; awaits review |
| Continuum energy differences for every fixed $L$ | Uniform Coulomb-tail control and auxiliary frozen-holonomy spectral convergence; global dynamical-holonomy construction remains | Open for the full Hamiltonian |
| Infinite-circumference limit in the required order | Infinite-lattice studies take another order; no interchange theorem established | Open |
| Identification of the regulator's infrared theory and mass normalization | Category computation assumes this identification; positive-free-vacuum sector shift is now fixed exactly | Open; source convention discrepancy confirmed |
| Positive finite coefficient of $gm$ and controlled small-mass response | Conditional susceptibility and effective-block estimates are available; their QCD hypotheses remain unproved | Open |
| Strict positivity on a common small-mass interval | Follows from positive slopes once existence and matching are established | Conditional consequence |

These missing items prevent completion of the original research goal. The conditional infrared result is not a replacement proposition.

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

The Python files in `work/` concern finite representation-theoretic graphs. They do not diagonalize the spatial gauge Hamiltonian or fit string tensions. No lattice numerical study was performed.

## Next direction

Do not infer small-mass ordering from the heavy endpoint or assume absence of a phase transition. The most valuable concrete targets are:

1. For SU(2), prove the positive-mass ordering $E_{\mathrm{bare},1}\leq E_{\mathrm{bare},0}$ in the continuum, or a sufficiently uniform finite-cutoff version. Phase-adjusted positive twisted traces would suffice. This would refute the input's strict positivity whenever its limits exist, without needing a nonzero condensate theorem. The direct pointwise staggered Pfaffian argument fails; a regrouping or regulator-identification proof is needed.
2. Complete the full fixed-circle form-convergence construction by combining the finite-CAR tail estimate with global holonomy gluing, inherited Weyl-wall domains, and massive Fock-frame transition convergence. The auxiliary theorem must not be substituted for this full result.
3. If needed for the conventional sine law, establish a nonzero bilinear plateau and uniform renormalized susceptibility differences. A gap and ordinary positivity alone cannot ensure a linear response, as the explicit mass-matching countermodel shows.

The ultraviolet caveat in the spectral-bridge note must be retained: a gap and finitely many vacua alone do not bound an unrenormalized mass-density observable on all states with small excess energy density. A direct application of finite-cutoff Hellmann–Feynman differentiation would leave a real gap.

Resume by reading `ENTRY.md` in full, then this status and the sector-convention note. Existing derivations should not be rechecked without new evidence or a specific doubt; the remaining work is the small-mass sector ordering and full continuum construction.
