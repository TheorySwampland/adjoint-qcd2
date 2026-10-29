# Research status

Updated: 2026-10-29. The exact proposition in [the authoritative input](input/66-adjoint-qcd2-sine-law.md) is **unresolved**. No counterexample has been obtained. The exploration remains active.

## Main advance

A complete all-rank derivation of the sine profile has been obtained **inside the proposed infrared Cardy theory**, using the conformal-embedding category described by Edie-Michell–Snyder and Edie-Michell–Wenzl. This derivation is new to this research record and awaits independent review; no claim about priority in the wider literature is made.

Its normalized condensates are indexed by subsets $S\subseteq\{1,\ldots,N-1\}$:

$$
u(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N},
\qquad p(S)=\sum_{j\in S}j\pmod N.
$$

The sector minimum is attained by $S=\{p\}$ for $p\ne0$, and by the empty subset for $p=0$. Therefore

$$
\min_{p(S)=p}u(S)-\min_{p(S)=0}u(S)=2\sin\frac{\pi p}{N}.
$$

The proof controls every vacuum of this infrared model, not only selected candidate vacua. See [the result report](output/infrared-result.md) and [the full category derivation](work/interpolation-category.md).

## Requirement status

| Requirement | Current evidence | Status |
| --- | --- | --- |
| Read the root entry in full and begin the exploration | `ENTRY.md` read in full; parallel analytic routes and persistent records created | Done |
| Well-defined finite regulator and nonempty sectors | Compact electric operator, bounded perturbation, alternating representation construction | Established baseline; recorded |
| Treat every $g>0$ | Exact finite-operator scaling $H(m,g,L)=gH(m/g,1,gL)$ | Reduced exactly to $g=1$ |
| All-rank infrared sector minimization | Exact strict-subset fusion matrix, double commutator, unique adjoint eigenmode, polygon inequality | Derived within the specified infrared/Cardy model; awaits review |
| Continuum energy differences for every fixed $L$ | No sector-compatible convergence theorem for this exact cutoff sequence has been established | Open |
| Infinite-circumference limit in the required order | Infinite-lattice studies take another order; no interchange theorem established | Open |
| Identification of the regulator's infrared theory and mass normalization | Category computation assumes this identification; ultraviolet matching arguments alone do not prove it | Open |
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

The Python files in `work/` concern finite representation-theoretic graphs. They do not diagonalize the spatial gauge Hamiltonian or fit string tensions. No lattice numerical study was performed.

## Next direction

The priority has shifted from computing more infrared spectra to constructing the continuum bridge. Two concrete targets are:

1. A sector-compatible convergence theorem at fixed circumference for the displayed staggered Hamiltonian, after a common scalar vacuum subtraction, followed by the thermodynamic limit in the stipulated order. A concrete sufficient route is convergence of positive thermal trace ratios together with a cutoff-uniform excitation partition bound; the continuum-construction note proves this implication.
2. Cancellation of the common short-distance singularity in differences of mass susceptibilities, with uniform clustering and complete control of the relevant vacuum branches. This would make the category minima into the leading thermodynamic energy slopes.

The ultraviolet caveat in the spectral-bridge note must be retained: a gap and finitely many vacua alone do not bound an unrenormalized mass-density observable on all states with small excess energy density. A direct application of finite-cutoff Hellmann–Feynman differentiation would leave a real gap.

Resume by reading `ENTRY.md` in full, then this status and the category proof. Existing derivations should not be rechecked without new evidence or a specific doubt; the remaining work is the continuum construction and matching.
