# Research status

Updated: 2026-10-29. The [revised proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The reference-sector correction removes the previous counterexample. This unit has obtained new analytic arguments for fixed-circle continuum convergence and nonnegative sector ordering at every fixed rank, together with a fixed-spacing thermodynamic theorem. The new derivations await independent review; they are not being substituted for the still-missing continuum-first thermodynamic and mass-response arguments.

## Main advance

For every fixed $N\geq2$ and $L,m,g>0$, the [continuum construction](work/continuum-limit.md) gives a sector-independent scalar $C_M$ such that the fixed low eigenvalues of $H_{N,M,L}(m,g)-C_M$ converge along the full even-$M$ sequence. In particular, it derives the finite fixed-circle differences required in the question:

$$
D_{N,k}(L;m,g)=\lim_{M\to\infty,\ M\ {\rm even}}
\bigl[\mathcal E_{N,k}(M,L;m,g)-\mathcal E_{N,0}(M,L;m,g)\bigr].
$$

The scalar cancels from this expression and does not modify the stipulated Hamiltonian. The argument uses the old unit's finite-CAR interaction estimates, with new control of the global holonomy geometry:

* [Weyl-wall capacity](work/wall-capacity.md) proves that the walls have zero weighted radial form capacity. Recovery sequences can avoid them, while positive soft Coulomb forms give the lower bound by interior exhaustion.
* [Free holonomy convergence](work/free-holonomy-limit.md) proves uniform convergence of the exact staggered vacuum potential and fixes its periodic finite part. A naive symmetric continuum mode sum misses the finite quadratic contribution supplied by high lattice modes.
* The massive free-vacuum Berry connection is locally flat, and its exact dimer center character fixes the discrete phase. Strong convergence of the center action and exact finite center projection preserve every revised sector.
* Coercivity, radial compactness, and min–max give spectral convergence. A fixed-circle heat-trace convergence statement follows as well.

The separate [all-rank comparison](work/all-rank-ordering.md) extends the reviewed SU(2) sign argument to every fixed rank:

$$
\liminf_{M\to\infty,\ M\ {\rm even}}
\bigl[\mathcal E_{N,k}(M,L;m,g)-\mathcal E_{N,0}(M,L;m,g)\bigr]\geq0.
$$

Exact blocking sends bare link character $p=s_N+k$ to coarse Wilson character $k$. The finite Wilson positivity theorem already applies to every rank. The new transfer argument handles simultaneous Weyl walls by separate cancellation of each root-mode pole and gives uniform trial bounds in all center sectors. Combining these two derivations gives $D_{N,k}(L;m,g)\geq0$.

Neither result proves strict positivity of a bulk tension. All constants may depend on $L$ and on the fixed positive mass.

The subsequent [extensive stability bound](work/extensive-stability.md) improves the circumference dependence at fixed positive mass. In a common local scalar convention it gives $H^{\mathrm{loc}}\geq K^\nabla+F_m/2-C_{N,m,g}L$, with an $O(L)$ trial upper bound in every sector. Ground states therefore have bounded massive excitation energy density, and

$$
0\leq D_{N,k}(L;m,g)\leq C'_{N,m,g}L,\qquad L\geq m^{-1}.
$$

This bounds the possible bulk-density limits without proving that they converge. Its weighted-CAR proof uses massive quasiparticle energy directly and retains the finite periodic holonomy potential. It does not insert the ultraviolet-divergent physical massless energy into a massive-state estimate.

## Thermodynamic advance and obstruction

At every fixed spacing $a>0$, the [open-interval and reflected-gluing argument](work/thermodynamic-limit.md) proves existence of

$$
\epsilon_{a,k}=\lim_{K\to\infty}\frac{\mathcal E_{N,k}(2K,2aK;m,g)}{2aK}
$$

for every sector and all cell-count parities, with no representation truncation. For even $K$ it gives the explicit relative surface estimate

$$
\left|\mathcal E_{N,k}-\mathcal E_{N,0}
-2aK(\epsilon_{a,k}-\epsilon_{a,0})\right|
\leq6B_a,
\qquad B_a=\frac{N^2-1}{4}|a^{-1}-m|.
$$

This takes volume to infinity before removing the spacing. The surface constant diverges as $a^{-1}$, so this theorem does **not** establish the required order. The note isolates a sufficient next target: a bounded sector-relative gluing defect after the fixed-circle continuum limit, or an equivalent comparison with the external-source static potential having sublinear endpoint cost.

It also identifies a scale mismatch in a tempting mass-response argument. A norm-based finite-volume perturbation remainder $O(m^2L^2)$ needs $mL\to0$, whereas an $O(1)$ surface error divided by $mL$ needs $mL\to\infty$. An extensive renormalized response bound or a seam response vanishing with $m$ is needed to avoid this conflict.

## Infrared reduction

The old unit's all-rank subset spectrum remains a conditional input:

$$
u(S)=-\cot\frac{\pi}{2N}+2\sum_{j\in S}\sin\frac{\pi j}{N},
\qquad k(S)=\sum_{j\in S}j\pmod N.
$$

Its category-sector minimum difference is $2\sin(\pi k/N)$. The new [matching analysis](work/infrared-matching.md) removes two ancillary assumptions from its application:

* A nonzero real mass overlap $\kappa_N$ is sufficient as far as its sign is concerned. At odd rank either sign gives $c_N=2|\kappa_N|$. At even rank a negative sign would give a negative cosine profile and is excluded by sector nonnegativity.
* In the assumed semisimple spin TQFT, the periodic spatial circle contains every vacuum mass/center eigenvalue when both fermion parities are included. It therefore has the same sector minima as the local vacuum algebra.

These conclusions still require actual regulator-to-infrared operator matching, the correct center grading, completeness of the relevant vacuum branches, and a controlled first bulk response. The August 2026 topological-coset source still treats its gauge-theory infrared identification as conjectural. Neither the symmetry category nor positivity alone proves $\kappa_N\ne0$.

The [mass-response note](work/mass-response.md) gives a quantitative alternative target. If the limiting mass-channel correlation has positive spectral measure and a gap $\Delta$, then for $0<t_1<t_2$,

$$
C_\infty\geq\max\left\{0,
\frac{C(t_2)-e^{-\Delta(t_2-t_1)}C(t_1)}{1-e^{-\Delta(t_2-t_1)}}\right\}.
$$

A strictly positive lower bound on the numerator would certify nonzero vacuum overlap using finite positive times, avoiding an ultraviolet-divergent equal-time norm. No such dynamical lower bound has yet been obtained. Historical null-circle condensate formulas bounded by $C/L$ do not supply the required spacelike bulk coefficient.

The new [SU(2) insertion formula](work/nonzero-overlap.md) gives an actual positive functional: in an odd center background, the first mass derivative is the reduced positive Pfaffian times the normalized zero-mode density. Its integral is one, so the needed extensive coefficient requires the remaining determinant ratio $B_1/W_0$ to grow as $g\beta L$. A flat twisted background proves a strictly positive finite-volume contribution; it does not prove that growth. The constant-harmonic bosonization integral omits precisely this nonzero-mode factor. The [normal-product calculation](work/defect-overlap.md) separately shows why setting current descendants to zero cannot be used as a multiplicative proof of nonzero mass overlap.

The same note derives a grade-uniform positive invariant-mass bound in the conformally embedded affine-current model, including every primary module. For a singlet of grade $n\geq1$ and total weight $K=h_\lambda+n$, Sugawara and $J_r\psi=0$ for $r>n$ give $K\sum_{r>0}r^{-2}\|J_r\psi\|^2\geq k+h^\vee$. Finite spectator color spaces admit a related bound after excluding primary states. This controls a propagating current spectrum; unrestricted holonomy charge, light-front equivalence to the specified regulator, and vacuum mass overlap remain separate obligations.

The [zero-mode follow-up](work/zero-mode-gap.md) proves the exact regulator bound $H_E\geq g^2L\mathcal Q_0^2/(8\pi^2)$. It controls total vector color, not either chiral color separately. An explicit affine-current state shows why the equal-time pair terms prevent converting that estimate into the one-chiral invariant-mass gap. This rules out a specific shortcut without weakening the fixed-circle construction.

## Requirement status

| Requirement of the revised proposition | Evidence and status |
| --- | --- |
| Full untruncated finite Hamiltonian and revised sector | Retained in every argument; exact coarse label is $k$ |
| All $g>0$ with one coefficient and interval per rank | Exact scaling $H(m,g,L)=gH(m/g,1,gL)$ reduces this to $g=1$ |
| Fixed-circle continuum difference for every $L>0$ | New all-rank convergence derivation at every fixed $m>0$; awaits review with its imported finite-CAR dependencies |
| Infinite-circumference limit after the continuum limit | Open; two-anchor sewing now preserves the cores and controls source Casimirs, but its final buffer energy bound is missing |
| Reference sector minimizes bulk energy | Nonnegativity follows whenever the bulk limits exist; uniqueness and strictness remain open |
| Nonzero finite coefficient of $gm$ | Open; actual mass-channel overlap and response control are missing |
| All-rank sine profile | Derived in the proposed infrared category; application to the regulator remains conditional |
| Strict positivity on a common small-mass interval | Would follow from the finitely many positive sine slopes and exact scaling; not yet established |
| No interchange of the stipulated limits | Preserved; the fixed-spacing theorem is explicitly distinguished from the requested order |

## Next direction

The leading constructive target is a cutoff-independent bound on the sector-dependent cost of joining long intervals. The [smooth-gluing calculation](work/smooth-gluing.md) supplies an exact parity-based kinetic bound $O(\ell^{-1})$, an anchored Wilson-line dressing preserving Gauss law and N-ality, and free-vacuum cancellation leaving electric cost $O(g^2\ell)$. The new [local-current estimate](work/local-current.md), using the massive weighted-CAR lemma, bounds the connected-current remainder by $C_{N,m,\ell}(1+e_m+\sqrt{e_m})$ for the supplied translation-invariant CAR states. A quasifree state with the same covariance removes the need for a pointwise four-point bound.

The [averaged-electric calculation](work/averaged-electric.md) now completes the electric square exactly and controls the mean-field response for a right-anchored smooth exchange. The [mixed-current estimate](work/mixed-buffer-current.md) permits unequal source circles. These close the auxiliary mean-electric estimate under their stated source-state hypotheses.

The old crossed-projection shortcut is excluded by [edge-reconnection.md](work/edge-reconnection.md): matching N-ality alone does not control its Gram operator, and an averaged electric field is not a genuine group generator. The new preferred [two-anchor sewing](work/two-anchor-sewing.md) avoids that projection. It adds a normalized auxiliary bridge, uses an exact Haar coordinate change, and retains a color environment until its representation is transferred. The construction preserves both long electric cores and the revised sector. Exact Gauss identities express both genuine environment charges as collar electric averages plus mixed currents, yielding a uniform bound on $\langle C_2(R_A)+C_2(R_B)\rangle$. These are actual compact-group source representations.

The [smooth CAR sewing](work/car-sewing.md) supplies an explicit fermion channel into the joined circle and a short periodic environment. Its collar coefficients preserve the short-distance singularity and give a finite kinetic cost. A raw concatenation, even followed by a continuous color rotation, would fail this ultraviolet test. The [one-anchor Haar construction](work/holonomy-sewing.md) remains a useful intermediate, but it can change a long core's electric energy extensively; the two-anchor version is needed.

For source absorption, the [fresh-buffer construction](work/screening-buffer.md) encodes every center-neutral $R$ with free energy at most $C_{N,m,\ell}[1+C_2(R)]$. The [occupied-buffer isometry](work/occupied-buffer.md) removes the empty-mode requirement at the CAR level using even orbital shifts and explicit occupation markers. Its proved free-energy bound has a translation hypothesis that is not automatic after extracting the collar-dependent source representation. Neither free-energy theorem alone controls the electric derivative or the ultraviolet interface of the actual output state.

The [electric screening estimate](work/screening-electric.md) now proves Casimir-linear electric cost for the prepared multiplet and a full fixed-circle static-source trial. Its direct finite-particle proof retains all pair-creation vacuum leakage. This does not yet implement absorption into the occupied sewn state: a sharp independent buffer reset produces an extra anchor logarithm. The [local Pauli bound](work/local-pauli.md) controls the scalar quasiparticle contribution, while physical pairing and gauge-connection terms still require the output-state estimate stated explicitly in equation (18) of the electric screening note.

The leading remaining task is now the complete collar-and-screening energy estimate for the two-anchor output. It is enough to prove an upper joining inequality with a fixed added buffer length: $E_k(L_1+L_2+b)\leq E_k(L_1)+E_k(L_2)+C$. A shift of the length variable makes this ordinary subadditivity; exact addition of circumferences and a two-sided seam bound are unnecessary. Further normalization or category-minimum calculations would not replace this energy-domain step.

The extensive stability estimate uses a positive-mass physical subtraction scheme. The earlier fixed-circle subtraction may contain an $L\log L$ scalar; it cannot be mistaken for an extensive convention. The scalar cancels from sector differences, but matters in auxiliary lower bounds.

A distinct [determinant-seam route](work/determinant-seam.md) proves $\|1_A\mathscr D_a^{-1}1_B\|\leq(2/m)e^{-m d(A,B)/2}$ uniformly in spatial cutoff, volume, temperature and gauge history. The [boundary-trace follow-up](work/boundary-trace.md) upgrades this to an $O(\beta)$ transmission trace bound for arbitrary static Cartan backgrounds and gives a separated trace estimate for bounded-background families. Noncommuting time-dependent histories, rough gauge integration, local boundary normalization and center-resolved gluing remain open. A smooth SU(2) zero-mode family rules out a gauge-independent global Schatten shortcut, while the earlier Fourier-projection example explains why accurate twisted amplitudes alone do not control sector energies.

The [spatial-reflection route](work/reflection-thermodynamic.md) gives another precise target: a fixed-sector partition Schwarz inequality would imply concavity of the locally subtracted energy in $L$, and the extensive bound would then prove the thermodynamic limit. The fixed-N-ality gauge kernel is positive, but the required generic spatial reflection positivity fails even after Gauss projection: an exact SU(2), $M=4$, revised-$k=1$ calculation gives a negative reflected norm for sufficiently large $g$ at fixed spacing. This excludes a proof by imposing that property at every finite regulator; it does not refute the sine-law conjecture or continuum concavity. A direct continuum argument or a sectorwise periodic/antiperiodic comparison remains possible. Ordinary Euclidean rotation produces a supertrace and does not settle it.

In parallel, the dynamical target is a nonzero long-distance projection of the specified staggered mass source, together with a volume-uniform renormalized susceptibility bound. The finite-time spectral test and the identity-interface formulation of the proposed infrared flow give concrete versions of those targets. An additional evaluation of the already-known category minima would not settle them.

The original input and the old unit are unchanged. No lattice diagonalization, DMRG, or numerical tension fit has been performed. The full research goal remains active.
