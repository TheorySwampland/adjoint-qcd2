# Research status

Updated: 2026-10-30. The [revised proposition](input/66-adjoint-qcd2-sine-law.md) remains **unresolved**. The reference-sector correction removes the previous counterexample. This unit now has new analytic derivations of both ordered spectral limits, nonnegative tension, and a finite nonnegative bulk first mass coefficient at every fixed rank. It also derives the massless fixed-circle ground multiplicity and strictly positive fixed-circle mass splittings. These derivations await independent review with their imported finite-CAR estimates. Nonvanishing of the **bulk** coefficient and its all-rank sine profile remain open.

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

This supplies the density bounds used in the new thermodynamic argument below. Its weighted-CAR proof uses massive quasiparticle energy directly and retains the finite periodic holonomy potential. It does not insert the ultraviolet-divergent physical massless energy into a massive-state estimate.

## Thermodynamic advance

The [continuum-first thermodynamic synthesis](work/continuum-thermodynamic.md) now derives, for every fixed $N\geq2$ and $m,g>0$,

$$
T_{N,k}(m,g)=\lim_{L\to\infty}\frac{D_{N,k}(L;m,g)}L\in[0,\infty).
$$

The length runs through positive real values. The key new estimate, in a common physical local scalar convention, is

$$
E_k(L_1+L_2-2\ell)\leq E_k(L_1)+E_k(L_2)+C_{N,m,g,\ell}
$$

for sufficiently large $L_1,L_2$. The [charged sewing theorem](work/charged-sewing.md) preserves both long electric cores, retains the short environment until its renormalized lower bound is used, and bounds the genuine source Casimirs, unconditional regional energies, and covariant mean-electric squares. The [local source channel](work/local-absorption-channel.md) dephases the full source isotypic labels, traces only singlet multiplicity, and transfers the two source representations into existing target collars. It introduces no independent physical workspace circle.

The [physical shift](work/physical-shift.md), [occupied-state free-energy bound](work/physical-occupied.md), and [electric absorption estimate](work/absorption-electric.md) control that same physical-local channel on source-correlated inputs. The electric estimate includes pairing leakage, the mean-field defect, the common scalar subtraction, and exact exterior preservation. A length shift turns the joining inequality into ordinary eventual subadditivity. Extensive lower and upper bounds then give every sector energy density and hence its difference from sector zero. All operations occur after fixed-circle continuum convergence; no order of limits is interchanged.

The sewing constants need not stay bounded as $m\downarrow0$. A separate uniform mass-form argument, described next, supplies the bulk slope; strict positivity remains open.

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

This earlier theorem takes volume to infinity before removing the spacing. Its surface constant diverges as $a^{-1}$, so it remains distinct from the continuum-first result. No equality between the two orders has been inferred.

It also identifies a scale mismatch in a tempting mass-response argument. A norm-based finite-volume perturbation remainder $O(m^2L^2)$ needs $mL\to0$, whereas an $O(1)$ surface error divided by $mL$ needs $mL\to\infty$. An extensive renormalized response bound or a seam response vanishing with $m$ is needed to avoid this conflict.

## Mass-response advance

The [uniform mass-form bound](work/bulk-mass-bound.md) and its [electric component](work/electric-mass-response.md) use a fixed physical scale $Q=g$, a smooth gapped reference polarization, and rational Bogoliubov coordinates. They give a common positive reference form, extensive stability, and first/second mass-form bounds uniform in circumference. Ground energies are therefore uniformly Lipschitz and semiconcave after division by $L$.

The [bulk response argument](work/bulk-response.md) passes these inequalities to the already established positive-mass density limits. Exact massless sector equality supplies a common endpoint value. Semiconcavity then gives finite right derivatives without a volume-uniform gap or an interchange of derivatives and volume limits:

$$
\boxed{\quad
\alpha_{N,k}:=\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}
\in[0,\infty),\qquad \alpha_{N,0}=0.
\quad}
$$

Exact scaling makes these coefficients independent of $g$. The same estimates give $0\leq T_{N,k}(m,g)\leq C_Ngm$ on a rank-dependent small-mass interval. The missing conclusion is $\alpha_{N,k}=c_N\sin(\pi k/N)$ with $c_N>0$.

At fixed circumference, [mass-domain.md](work/mass-domain.md) resolves the ultraviolet obstruction to the bare affine mass perturbation: massive and massless Fock spaces are unitarily equivalent, but their free energy domains differ. High-mode conjugation and an unpolarized low block give the inherited massless regulator limit and an analytic common form domain. The one-sided ground derivative is the least eigenvalue of a finite renormalized response matrix.

The [Ramond current factor](work/ramond-current-factor.md) identifies the full periodic-spin space as a current factor times a $2^{N-1}$-dimensional multiplicity. The center acts on that multiplicity as the exterior representation of the Cartan Coxeter action, with weights $1,\ldots,N-1$. Thus $D_{N,k}(L;0,g)=0$ for every fixed $L$. The [positive current cone](work/current-cone.md) makes the current-factor ground unique and faithful; the exact total ground count is $2^{N-1}$, with sector count

$$
d_N(k)=\#\left\{S\subseteq\{1,\ldots,N-1\}:\sum_{j\in S}j=k\pmod N\right\}.
$$

The [mass-matrix calculation](work/mass-matrix.md) proves that the fermion's action on the multiplicity is Clifford-linear. The projected mass is a quadratic Clifford operator with a real positive-definite Gram coefficient. Its center-compatible weights $t_j(L,g)=t_{N-j}(L,g)>0$ give

$$
\partial_{m+}D_{N,k}(L;0,g)
=\min_{\sum_{j\in S}j=k}\sum_{j\in S}t_j(L,g)>0,
\qquad k\ne0.
$$

These are fixed-circle slopes. Neither $t_j(L,g)/L>c>0$ nor equality between the limit of these slopes and the bulk-first slope has been established. The weights are dynamical; their sine ratios do not follow from the current multiplicity alone.

The [spin-structure comparison](work/spin-structure.md) proves that periodic and antiperiodic spatial fermions have the same bulk sector energies, tensions, and coefficients $\alpha_{N,k}$ at the same revised label. Its explicit two-circle CAR sewing assigns the complementary spin $\eta_{\mathrm e}=\eta_1\eta_2\eta_{\mathrm t}$ and gives two-sided comparisons with a fixed length shift. Constants may depend on positive $m$; equality at every such mass suffices to transfer the bulk slope. Finite-circle spectra need not coincide.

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

The same note derives a grade-uniform positive invariant-mass bound in the conformally embedded affine-current model, including every primary module. For a singlet of grade $n\geq1$ and total weight $K=h_\lambda+n$, Sugawara and $J_r\psi=0$ for $r>n$ give $K\sum_{r>0}r^{-2}\|J_r\psi\|^2\geq k+h^\vee$. The new [bulk-gap investigation](work/bulk-gap.md) removes the descendant-color restriction in the Ramond module $V_\rho$: root-mode Pauli filling and an integer positive Sugawara residual give

$$
L_0\sum_{r>0}r^{-2}J_{-r}\cdot J_r
\geq\frac1{\lceil2(N^2-1)/3\rceil}
$$

on every positive-grade descendant, with arbitrary color. Grade-zero primaries remain in its kernel. The note also shows that the faithful equal-time ground has unbounded chiral color support, so the finite topological multiplicity cannot simply replace that support by a finite spectator. The source's corrected light-front momentum has a critical charge subtraction, and its physical constraint and flux domain remain essential. This is a current-model estimate, not a uniform gap theorem for the specified Hamiltonian. An explicit ground-transformed Poincaré inequality is isolated as the remaining equal-time gap target.

The [near-null construction](work/near-null-limit.md) now derives an explicit finite current matrix at each fixed positive momentum integer by shrinking a spacelike circle while boosting it. The surviving space retains the Ramond multiplicity and the constrained right-current grade. Its limiting invariant-mass bound is positive uniformly in the momentum integer, but the convergence error is not uniform in that integer and its subsequent large-resolution limit has not been identified with the spacelike bulk spectrum. The vacuum mass response is outside this argument. The [dressed anomaly calculation](work/dressed-anomaly.md) separately retains the Wilson-line geometric remainder in the covariant field-strength equation and gives a sufficient decay criterion; the required remainder bound and neutral-source spectral comparison remain open.

The [covariant-resolvent calculation](work/covariant-resolvent.md), with its [heat-kernel bound](work/heat-kernel-source.md), tests a path-independent alternative to that dressed equation. Unitary parallel transport gives massive domination for the auxiliary covariant Green kernel, but inserting its field-dependent inverse into the Ward identity produces an additional differentiated-inverse source. An explicit SU(2) curvature model makes that source nonzero even when the underlying Ward remainder vanishes. The exact contact, source, dressing and regulator terms therefore remain necessary; auxiliary-kernel decay is not a physical mass-gap theorem.

The [equal-time oscillator calculation](work/equal-time-oscillator.md) gives an exact current-square factorization, but its first two annihilation modes already forbid a common vacuum. The resulting auxiliary Dirac square contains additional creator-curvature terms. An explicit SU(2) physical-singlet current image has negative commutator curvature; a positive compensation identity exposes the missing chiral Casimir. The rotor and total-color estimate do not supply that term. This excludes the naive free-oscillator gap argument, not the existence of a physical gap.

The [zero-mode follow-up](work/zero-mode-gap.md) proves the exact regulator bound $H_E\geq g^2L\mathcal Q_0^2/(8\pi^2)$. It controls total vector color, not either chiral color separately. An explicit affine-current state shows why the equal-time pair terms prevent converting that estimate into the one-chiral invariant-mass gap. This rules out a specific shortcut without weakening the fixed-circle construction.

The [Cartan unfolding](work/cartan-unfolding.md) retains the Haar-wall domain when combining compact holonomy with the unbounded chiral charge. At SU(2), the resulting Cartan zero-coordinate operator has periodic Dirichlet walls and excitation gaps bounded above by $O(L^{-1})$; replacing it by an unrestricted harmonic oscillator would change that domain. Explicit root-current exchange connects the charge cells, but also couples them to Heisenberg and parafermion excitations with no large-volume separation of scales. A gap for the full theory must control these retained channels.

The [true-ground root reduction](work/root-coercivity.md) avoids that compression. Scalar charge/holonomy amplitudes multiplying the actual faithful ground have an exact Dirichlet energy with full current-Gram conductances. A discrete Hardy criterion isolates the possible extensive barrier in the current-center-odd sector; a separate exact fermionic-Gram identity measures the mass loss of those same charged amplitudes. Broad charge probability alone controls neither quantity. Their joint rigidity, and the identification of a minimizing bulk tangent family, remain necessary before using this construction to prove or refute a tension coefficient.

Its exact SU(2) supercurrent construction also rules out a proposed shortcut: globally SU(2)-invariant current amplitudes can approach the center-odd subspace arbitrarily closely, so a uniform angle between those two constraints is unavailable. The covariant cubic insertion remains a possible energy–mass tradeoff probe; its actual Hamiltonian cost has not been bounded.

The [covariant-supercurrent Ward calculation](work/covariant-supercurrent.md) now isolates that cost in a positive identity, $q(SX)=\mathcal D_X(S)+\tfrac12q([S,X])$, for bounded regularizations of the actual ground insertion. The formal unregularized first term is the full favorable mass Gram form times the radial coefficient, with a rigorous positive lower-limit statement; the remaining commutator energy is retained. A different [local cubic trial](work/local-cubic-trial.md), using fixed-block compactness and time smoothing, proves $\Delta_{\mathrm{cur},-}(L,g)\leq Cg$ at SU(2) for large $gL$. Its current component reverses the mass density with a bounded finite-rank remainder. Thus an extensive barrier on the **full** current-center-odd space is excluded; the restricted scalar-amplitude barrier and the required energy–mass tradeoff remain separate questions.

The cubic construction now applies to every scalar positive tangent sequence, including one realizing the neutral mass minimum: a bounded square-root energy commutator controls its filtered insertion without an exact ground equation. The resulting charged tangent has the opposite response; it is not shown to minimize that sector. The separate [arbitrary-coefficient supercurrent analysis](work/supercurrent-energy.md) gives an upper constraint on the absolute mass response, not the missing lower bound, and retains the ultraviolet scalar needed before using a square as a positive operator.

## Requirement status

| Requirement of the revised proposition | Evidence and status |
| --- | --- |
| Full untruncated finite Hamiltonian and revised sector | Retained in every argument; exact coarse label is $k$ |
| All $g>0$ with one coefficient and interval per rank | Exact scaling $H(m,g,L)=gH(m/g,1,gL)$ reduces this to $g=1$ |
| Fixed-circle continuum difference for every $L>0$ | New all-rank convergence derivation at every fixed $m>0$; awaits review with its imported finite-CAR dependencies |
| Infinite-circumference limit after the continuum limit | New derivation from physical-local source absorption and shifted subadditivity, at every fixed positive mass; awaits review |
| Reference sector minimizes bulk energy | Nonnegative tension follows from the ordered limits and all-rank comparison; uniqueness and strictness remain open |
| Finite coefficient of $gm$ in the stipulated order | New derivation by uniform mass-form bounds and bulk semiconcavity; coefficient is nonnegative and may be zero |
| Nonzero bulk coefficient | Open despite strictly positive fixed-circle slopes; a volume-uniform nonvanishing mechanism is missing |
| All-rank sine profile | Derived in the proposed infrared category; application to the regulator remains conditional |
| Strict positivity on a common small-mass interval | Would follow from the finitely many positive sine slopes and exact scaling; not yet established |
| No interchange of the stipulated limits | Preserved; the fixed-spacing theorem is explicitly distinguished from the requested order |

## Next direction

The leading task is nonvanishing and identification of the established bulk mass coefficient. The scalar-current reduction makes one extensive positive-current Gram witness the concrete neutral nonvanishing target; a uniform local modular, controlled Gaussian-path or current-refresh estimate could supply it. Current occupation is now forced to be extensive, but that is not yet primary-fermion coherence. Aligned physical reblocking supplies local normality, and minimizing ergodic ground functionals can retain equal-time reflection positivity. Charged tangent maps are now constructed at SU(2) and SU(3); the SU(3) orbit description isolates strictness as a comparison of neutral and charged phase amplitudes. Higher-rank source constructions and dynamical control of these amplitudes remain necessary. Semiconcavity already supplies existence of the first response; another evaluation of the known category minima would not settle its nonzero value or its application to these states.

The [mass tangent formula](work/mass-tangent.md) identifies the exact remaining state class: the bulk derivative minimizes the renormalized response density over sector states with arbitrarily small excess **energy density**, taking volume large before that density tends to zero. The exact finite-circle ground matrix covers a smaller class. A nonvanishing inequality or a defect-matching argument must control this larger variational class, or justify reducing it to the predicted vacuum algebra.

The [physical tangent-source estimate](work/tangent-mass-source.md) now identifies this entire variational functional with the ordered limit of physical-band mass minima, up to a common scalar. It keeps the energy reference at $g$ while removing the auxiliary mass-source cutoff. The [density-stationarity bound](work/density-stationarity.md) controls coordinate commutators by a positive isospectral orbit and its second-form estimate; it applies to mixed near-ground states without a gap assumption. The ultraviolet identification previously known only on exact finite-circle ground vectors is therefore available on the actual tangent class.

The [local-ground reduction](work/tangent-ground.md) identifies translation-averaged tangent limits as algebraic ground functionals on an [explicit physical local test algebra](work/tangent-local-core.md). Tiling disjoint trace-preserving local channels rules out local energy extraction. The physical-band mass functional is continuous on the resulting compact tangent class and attains its minimum there. The new [two-output sewing theorem](work/two-output-sewing.md), using the [fixed-$g$ massless insertion estimate](work/soft-reference-occupied.md), supplies simultaneous physical reblocking with cost proportional to the number of collars and preservation of joint interior observables. Reblocking before global phase selectors realizes spatial ergodic components within the same tangent class. Thus each sector's mass minimum is attained on a spatial ergodic ground functional. This does not classify the full infinite-line observable net or prove that the relevant ground family is the proposed finite vacuum algebra.

The [tangent cone calculation](work/tangent-cone.md) handles arbitrary entanglement with the Clifford multiplicity. Its two positive modulus states lie in the neutral sector and remain tangent, while the original center charge is retained by the polar factor. Exact current and completely positive mass identities split the charged response into a neutral-modulus response and nonnegative polar costs. A concrete odd-rank Clifford-corner state makes the polar mass cost identically zero, even in the exact massless ground space. Therefore a polar-cost lower bound alone cannot prove the all-rank result: the neutral-modulus response deficit must be controlled as well.

The [mass-saturation reduction](work/mass-saturation.md) now removes Clifford entanglement from the neutral nonvanishing question. For a positive neutral amplitude $P$, the scalar-current amplitude $X\otimes I$, with $X=\sqrt{(\operatorname{id}\otimes\tau)(P^2)}$, preserves norm and sector and lowers the full massless energy. Lieb trace concavity retains at least $1/(N-1)$ of its nonnegative physical mass overlap. Hence the neutral tangent overlap is nonzero if and only if an extensive scalar positive-current Gram witness exists; at SU(2), the constrained neutral mass minima coincide exactly. If the scalar-free neutral minimum vanishes, every physical-band mass expectation on every sector's tangent class vanishes. These are reductions of the nonvanishing problem, not its solution or a proof of sector separation.

The [SU(2) current-saturation theorem](work/current-saturation.md) now excludes exact fixed oscillator-parity support and its Hilbert–Schmidt approximation in the full gauge domain. A mode-two completely positive bridge, weighted wall estimates and projection of its output give a positive extensive excess-energy penalty; this strengthens the earlier frozen-holonomy result. General small-Gram saturation need not have this support. The [supercharge-support construction](work/supercharge-support.md) supplies a different low-Gram mechanism in the frozen current theory, while showing how its sign supports are exchanged by the physical center. The [center-support analysis](work/center-support.md) also constructs an exact neutral finite-grade CAR code, so center covariance alone cannot exclude zero compression. Its radial/supercurrent leakage inequality isolates a further quantitative condition rather than claiming such a code is tangent.

The [Gram-rigidity extension](work/gram-rigidity.md) proves the same uniform extensive penalty for exact support in any fixed oscillator-number residue class, with no dependence on the modulus. It also reduces the scalar neutral search to single grade-diagonal positive amplitudes and records an actual heat-branch criterion. A separate [current-occupation theorem](work/current-occupation.md) uses the affine central term and the retained positive electric budget to force $\langle L_0\rangle\geq c_N(gL)^2$ and positive covariant free-excitation density on that tangent class. Bounded-grade zero-Gram examples consequently have excess density growing at least as $g^2\log(gL)$ and cannot be tangent. Occupation alone still does not bound the fermionic Gram form below.

The [occupation-coherence estimate](work/occupation-coherence.md) sharpens this to escape from low grades and constraints on the differences of occupied grades. Single high-grade supports and exact affine-grade residue supports, including growing moduli, also have logarithmic excess density. In an approximate residue support, a Hilbert–Schmidt-small complement must still carry a macroscopic grade-energy moment. The [covariant sign instrument](work/sign-coherence.md) reaches the actual SU(2) tangent energy: it produces positive supercharge-sign branches with vanishing same-sign mass pairing, but the center exchanges the branches and neither is an individual neutral state. The neutral sum retains their cross-sign pairing. Its strictly positive extensive lower bound remains unproved.

The [cross-sign identity](work/cross-sign-affinity.md) now identifies the complete current and radial energy coupling between those branches as a positive fermion pairing weighted by $(|G_+|+|G_-|)^{-2}$. The rotor supplies the neutral zero mode. Its controlled tangent limit makes the weighted pairing $o(1)$, which remains compatible with an unweighted mass pairing of order $gL$ and a total energy splitting of order $g$. A useful lower bound therefore needs control of the pair spectral measure at the occupied scale, not only the known one-point grade moment.

The current-occupation argument now also forces a nonzero **current** Gram pairing in a fixed physical packet for grade-diagonal amplitudes. This is a quartic fermion coherence constraint. It does not justify taking a square root to infer the primary-fermion pairing measured by the mass source.

The [defect-response analysis](work/defect-response.md) isolates a sufficient matching condition on that class: the actual cluster-vacuum boundary representation, its positive Frobenius weights, the mass-channel Ward eigenline, and exhaustion of the tangent minima. The source's exact encircling eigenvalue is not a defect-crossing identity; crossing produces additional defect-local terms. Periodic/antiperiodic bulk-energy equality supplies no disk/operator matching by itself. An explicit SU(4) two-copy logical model shows why positive finite slopes and the stated weaker data need not force sine ratios; it is not a counterexample to the specified Hamiltonian.

The [defect-kernel reduction](work/defect-kernel.md) gives a new conditional route from these ergodic states to finite mass problems. A normalized positive action of a finite fusion algebra would force every phase to lie in a finite defect orbit, even if the complete phase space were infinite. The mass-loop Ward identity then acts on each orbit by finite stochastic matrices. It fixes opposite equal-magnitude values at SU(2), and zero sectorwise orbit means at higher rank, without fixing all sector minima. At general rank the needed charged endpoint channels, their energy bounds and their closed-loop action on the mass source remain unconstructed. Local physical Kraus maps alone cannot change the central flux.

The [low-rank charged-map construction](work/charged-defect-map.md) realizes the SU(2) normalized local loop by the anomalous chiral automorphism, including the actual center shift and mass sign at every physical band. The new [SU(3) gauged cup](work/gauged-cup.md) lifts its explicit triality/parity matter map through ordinary and mixed-chiral-spin source circles. Two normalized Kraus intertwiners preserve the full current/rotor form and shift the inherited center. The [odd-site auxiliary regulator](work/mixed-spin-regulator.md) fixes the mixed-spin domain and phase, and [componentwise chiral sewing](work/chiral-spin-sewing.md) recloses it to the stipulated periodic circle with bounded collar cost. This constructs actual charged maps on the complete tangent class and their zero mass Ward identity, without the impossible exact-ground-preserving map on a fixed Ramond circle.

Every resulting SU(3) defect orbit contains one chiral-symmetry orbit of size one or two in each flux sector, so it has three to six points. If $A_k$ is the largest mass amplitude in sector $k$, then $\alpha_{3,k}=(A_0-A_k)/g$, with $A_1=A_2$ and $A_0\geq A_1$. The positive linear coefficient remains the unproved strict inequality $A_0>A_1$; equality would still allow a positive higher-order tension. At SU(4), positivity forces $t_2=\sqrt2t_1$ for the overly strong finite-circle Ward-channel ansatz, exposing its failure in the isotropic small-circle regime. The abstract positive-kernel example still shows why a mass eigenchannel without the appropriate dynamical representation does not prove sector separation.

The [joint SU(3) construction](work/joint-defect.md) adds the physical right cup and its commuting action. The joint phase quotient has three or nine points; restoring chiral pairs gives orbits of three to six or nine to eighteen points. Its index bound and phase-level RP still permit equal nonzero amplitudes in all fluxes. Even homogeneous fermionic junction data admit shifted copies of a graded phase module; excluding such competing physical components requires exhaustion or dynamical selection, not only more fusion identities.

The [SU(4) local cup](work/general-cup.md) now realizes the normalized fundamental operation on the full local fermion algebra, including its odd mass primary, by a spectator-stabilized finite-index construction. Its bounded Stinespring isometry gives a locally normal matter representation on a punctured circle and exactly intertwines compactly supported currents and stress. The [collar winding construction](work/center-cup.md) supplies a bounded normalizer and fixes the source matter cocycle $q\mapsto i^q$, with the total-parity correction retained. This fixes the winding data needed by a source gauge bundle; it is not yet a realization of the gauge-only electric center. The source electric connection, its form domain and finite-cost reclosure remain open. Exact NS and Ramond representation obstructions rule out replacing this source by an ordinary-spin zero-energy dilation; the isotropic finite-ground positivity test also fails at every $N\geq4$.

The [current induction theorem](work/current-cup-induction.md) now extends that source's current representation to the whole circle. The descended Haar expectation gives canonical finite-index induction; complete-positive domination puts the fundamental cup in its reducing subrepresentation. An explicit SU(4) fusion calculation bounds the current content by finitely many positive-energy modules, and the cup intertwines their full current stress. The additional weights $5/16$ and $9/16$ modulo integers explain how this source avoids the ordinary-spin obstruction. This is a current-circle extension, not a full CAR-circle extension or a source electric theorem.

The [punctured stress bound](work/punctured-stress.md) gives a useful independent source estimate. Local normality transfers the affiliated-operator quantum energy inequality, so the source kinetic energy trimmed by two collars of width $\ell$ is bounded below by $-C_N/\ell$, independently of the retained core length. The cup intertwines those local stress forms exactly. This avoids assuming a global ordinary-spin source rotation generator, while retaining the separate renormalized electric and source-complement requirements.

The [smooth punctured extraction](work/punctured-extraction.md) then gives a normalized normal matter channel to an ordinary-spin circle, exactly preserving the long source core. Its free-energy criterion uses the retained local stress moment and a scalar collar cost $C_N/\ell$. The copied auxiliary fields change the local current, so imposing Gauss law and controlling the physical electric reclosure remain separate requirements.

The [source-index calculation](work/source-index-energy.md) distinguishes those requirements from statistical finiteness. An exact compact-equivariant endpoint transport has index one but electric cost $g^2\ell C_2(R)/2$, arbitrarily large at fixed center charge; a normal source can even have infinite Casimir moment. Finite affine-module lists also retain unbounded compact charges among their descendants. The useful alternative is an actual endpoint-generator identification together with a controlled conformal-energy moment, for which Sugawara gives $C_2\leq8L_0$ at SU(4).

The [mass witness](work/mass-witness.md) supplies cutoff-uniform filtered observables and quantitative trial-to-ground projection criteria. The earlier [current-gluing family](work/current-gluing-response.md) has a nonzero mass overlap and an explicit SU(2) coherence penalty, but its extensive variational energy error does not meet the required total-energy accuracy. A modular-cone criterion would give strict infinite-volume overlap if the physical chiral algebras had the needed standard-form identification; geometric Reeh–Schlieder alone does not supply it for these gauge-charged chiral fields.

The [current barrier calculation](work/current-barrier.md) gives a further precise limitation. Thermal current operators provide only a one-sided energy barrier. The actual positive ground is affine-grade diagonal and has algebraic grade tails, which exclude a global thermal upper comparison. The coefficient in that tail bound is not uniform in circumference. A uniform local Gram bound at physical width $O(g^{-1})$ would be useful for nonvanishing, but is not implied by the global thermal construction.

The [local Gram theorem](work/local-gram.md) supplies sharper sufficient conditions: conditional density domination, a bounded local modular-energy cost, or a completely positive local refresh estimate retaining the exterior dynamics. In particular, $\operatorname{Tr}\sqrt\rho\sqrt{U\rho U^\dagger}\geq\exp[-D(\rho\Vert U\rho U^\dagger)/2]$ turns one uniform local relative-entropy bound into a positive mass-band witness. An exact faithful finite-factor family shows why ordinary local energy bounds and faithful marginals do not supply this conditional control. The required gauge-compatible refresh or modular bound remains open.

Its improved refresh lemma needs only a Hilbert–Schmidt return bound for the remaining completely positive part, rather than conditional operator domination, and yields an explicit local Gram constant. The [current-refresh construction](work/current-refresh.md) extracts actual smooth local current jumps at rates of order $g$, uniformly in circumference, and proves controllability and parity-block refresh for their autonomous finite-mode compression. Exact exterior leakage terms prevent transferring that compressed theorem directly to the full dynamics. In SU(2), the oscillator-parity-changing strength of a fixed-width smooth current is only $O(L^{-1})$; a positive total local jump rate is therefore not a uniform parity refresh rate.

The [Gaussian current-path calculation](work/gaussian-current.md) gives an exact positive two-path formula for the finite-CAR Gram form and a fixed-time criterion in terms of local control action and tilted entropy, retaining the exterior normalization. It uses the raw current double-commutator diffusion; the normal-ordered one-chiral killing contains quartic terms and is not a Gaussian flow. The required endpoint control and entropy bound for the actual current dynamics are still unproved.

The [actual current-control theorem](work/current-control.md) removes a genuine unbounded smooth-current jump as a small form-bounded CP subchannel. Its expectation on the translation-invariant ground is $O(g)$, giving a positive subamplitude whose norm stays bounded below over a fixed physical time. The exact marked-jump count also gives a uniform finite-current-word approximation, retaining the empty word. It supplies neither a nonempty-word mass witness nor a fermionic Gram lower bound. The [path-control calculation](work/current-path-control.md) shows that the free drift together with pointwise current controls still cannot directly implement the required Majorana endpoint reflection. The supporting [thermal current norm](work/thermal-current-norm.md) controls a frozen-holonomy comparator's Hamiltonian norm without identifying it with the ground.

The [current-word construction](work/current-word-algebra.md) does produce an actual annular cubic witness on the sign-coherent tangent class: its reflected squared norm is at least $c(gL)^2$. An exact anticommutator cancels the current and fermion central terms, so no unproved supercharge-tail estimate is used. With the physical Coulomb weights, the guaranteed mixed mass/current pairing is only $cg$. The witness can be entirely sign diagonal, and removing its full annular current family costs order $g^2L$ in the available heat-return estimate. Thus this new coherence constraint still does not supply a uniformly weighted extensive single-fermion mass witness.

The new [electric susceptibility theorem](work/electric-ir-bound.md) proves $\chi_H(f)\leq g^{-2}\|f\|_2^2$ for nonzero, holonomy-adapted Cartan electric probes on the reduced current space. It also bounds their spectral weight below energy $\epsilon$ by $\epsilon\|f\|_2^2/(2g^2)$. This is not a mass gap or an all-color local variance bound. The exact f-sum for the same probe contains a non-Abelian discrete-kernel remainder: a shifted soft pole multiplies a different current from the one controlled by the original positive form. A near-wall high-grade mixture makes this remainder arbitrarily large while keeping the first energy moment small, even after embedding in any fixed total sector. Actual-ground regularity or correlation control is needed. The separate [Wilson-dressed f-sum](work/electric-fsum.md) records the corresponding static-source and electric-derivative terms.

The [mass-Griffiths investigation](work/mass-griffiths.md) identifies why complete positivity alone gives no missing monotonicity theorem. The natural doubled mass-difference operator is nonzero and trace annihilating, hence not positive on the canonical doubled cone. An exact Clifford current model has a negative time-integrated mass/current covariance despite a completely positive semigroup and faithful positive ground. It is not a counterexample to the SU(N) Hamiltonian; a model-specific doubled-cone argument would be required before using current-coupling or volume monotonicity.

The actual SU(2) color sum adds a useful distinction: its Fierz identity produces a square of a **bilocal** left-right mass contraction. Independent local chiral flips preserve the electric current form while reversing the local mass, excluding its replacement by an intersite ferromagnetic local-mass interaction. The kinetic term must enter any valid mass-ordering argument.

A distinct [vortex argument](work/vortex-source.md) bounds the cost of an isolated Cartan center vortex of area $O(m^{-2})$, suggesting a possible positive $O(m^2)$ confinement scale. It does not prove an area law. A gauge-integrated physical-block contraction is still needed; finite vortex action, nonzero one-block conditional probabilities, and the bound $\|\mathscr D_m^{-1}\|\leq m^{-1}$ are individually insufficient. An explicit large-field determinant family rules out a background-uniform pointwise insertion bound.

The [physical center-block construction](work/center-block.md) now integrates the pure-gauge heat kernels before estimating center probabilities. Its [spread-vortex entropy calculation](work/center-entropy.md) bounds the annealed gauge-action change by $\|H\|^2/(4\sum_p t_p)$, uniformly under refinement at fixed block area. For the complete exterior-dependent Pfaffian weight $W$, the scalar-independent Jensen gap $\log\nu(W)-\nu(\log W)$ gives an explicit sufficient bound for annealed one-block center contraction. A Gaussian benchmark shows cancellation of the divergent first trace in this quantity. The actual Pfaffian bound and composable multi-block contraction are still missing; the [retained boundary identity](work/center-transfer.md) and [reflection analysis](work/center-reflection.md) explain why neither center blindness nor a positive closed trace supplies them automatically.

The [Pfaffian entropy follow-up](work/pfaffian-entropy.md) proves three actual regulator estimates: the exact decomposition into discrete center entropy and within-bridge entropy, an exterior-volume-uniform Schur-complement bound at fixed mesh, and a cutoff-uniform Hilbert–Schmidt bound for the quadratic fermion polarization. The supporting [curvature](work/pfaffian-curvature.md), [boundary](work/pfaffian-boundary.md) and [spectral](work/pfaffian-spectrum.md) calculations retain the complete fermion weight. A centered heat-trace covariance bound would control the full nonlinear Jensen gap; that estimate, the discrete center comparison and the composable transfer bound remain open.

The [nonlinear Pfaffian analysis](work/pfaffian-fluctuation.md) now bounds the complete low-mode factor of the canonical regulator, uniformly in mesh and exterior history, using a covariant finite-rank cutoff and Schur accretivity. Separately, for mollifications of a specified fixed-torus Yang–Mills representative, rough Gaussian-plus-regular-field estimates give nonlinear logarithmic determinant convergence, positive moments and a Jensen bound; the actual interacting exterior average is retained. The [low-mode](work/pfaffian-low-mode.md), [remainder](work/pfaffian-remainder.md) and [inverse-determinant](work/determinant-inverse.md) notes state their precise hypotheses. These results do not yet identify the simultaneous canonical-regulator limit, prove representative independence, match the required center-conditioned bridges, or give constants uniform in a growing exterior volume.

The [local Pfaffian construction](work/local-pfaffian.md) now removes exterior volume from the deterministic local inverse, compact-source third variation and the difference between full and patch first variations. Its [resolvent](work/local-resolvent.md), [variation](work/local-pfaffian-variation.md) and [moment](work/local-pfaffian-moment.md) estimates retain the complete exterior inverse. Pure-Yang–Mills collar domination supplies local inverse moments under the refreshed-core law with the actual interacting outer marginal. The normalized conditional weight moment is still needed to transfer these bounds to the interacting core and control its Jensen gap. Lower-order scores, center-fiber comparison and canonical random-link matching are also retained as separate requirements.

The [noncompact gauge route](work/noncompact-gauge.md) gives a different local reduction. On a zero-free plane chart, the adjoint Majorana determinant and orbit Jacobian give the positive weight $e^{3NS(H)-S_{\rm YM}(H)}$, with $H=M^\dagger M$ and $S(H)\leq0$. The actual mass insertion retains free fermions and global bundle data; its separated two-point function requires an adjoint relative-metric moment growing as $g^2r^2$ for a nonzero plateau. The [measure](work/noncompact-measure.md) and [insertion](work/noncompact-insertion.md) calculations keep those factors. The [explicit nonconvexity example](work/noncompact-convexity.md) shows that the complete local action is not geodesically convex, even at SU(2). Pointwise positivity and the convexity of the WZW part alone therefore do not supply the missing growth or the prescribed sector response.

The thermodynamic construction's useful intermediate results remain available. The [smooth kinetic calculation](work/smooth-gluing.md), [averaged electric identity](work/averaged-electric.md), and [unequal-circle mixed-current bound](work/mixed-buffer-current.md) supply its local primitives. The [local encoding-energy theorem](work/local-encoding-energy.md) removes the conditional-translation restriction from source-correlated quasiparticle encoding and bounds the actual sewn state's regional energy. The [full local-current form bound](work/local-current-form.md) retains all Wick terms and controls arbitrary occupied outputs.

The older [fresh screening construction](work/screening-buffer.md), [occupied quasiparticle encoding](work/occupied-buffer.md), and [prepared electric screening estimate](work/screening-electric.md) remain valid under their stated scopes. The final joining proof uses the physical-local channel, which fixes the exterior physical field algebra exactly and avoids the quasiparticle construction's electric tail comparison. The [environment-absorption analysis](work/environment-absorption.md) explains why a direct independent buffer insertion or promotion of the relative gauge coordinate would fail: it changes the graph or leaves an additional anchor logarithm.

The [crossed-projection obstruction](work/edge-reconnection.md), [one-anchor limitation](work/holonomy-sewing.md), and [smooth CAR construction](work/car-sewing.md) record why the two-anchor, norm-preserving construction is needed. Matching N-ality alone does not control a projection's norm; an averaged electric field is not a genuine group generator; raw concatenation does not preserve the ultraviolet fermion correlations.

The physical local scalar convention is retained in every auxiliary lower bound and sewing comparison. A different fixed-circle subtraction may contain an $L\log L$ term and cannot be mistaken for an extensive convention, even though it cancels from each sector difference.

A distinct [determinant-seam route](work/determinant-seam.md) proves $\|1_A\mathscr D_a^{-1}1_B\|\leq(2/m)e^{-m d(A,B)/2}$ uniformly in spatial cutoff, volume, temperature and gauge history. The [boundary-trace follow-up](work/boundary-trace.md) upgrades this to an $O(\beta)$ transmission trace bound for arbitrary static Cartan backgrounds and gives a separated trace estimate for bounded-background families. Noncommuting time-dependent histories, rough gauge integration, local boundary normalization and center-resolved gluing remain open. A smooth SU(2) zero-mode family rules out a gauge-independent global Schatten shortcut, while the earlier Fourier-projection example explains why accurate twisted amplitudes alone do not control sector energies.

The earlier [spatial-reflection obstruction](work/reflection-thermodynamic.md) remains valid for periodic fermions, including its exact SU(2) Gauss-projected counterexample. The new [NS reflection theorem](work/ns-reflection.md), with its [projection construction](work/ns-projection.md), proves reflection positivity for antiperiodic fermions with full Gauss law, fixed flux, and no representation cutoff on the $M=4K$ subsequence. Its boundary expansion gives a partition Schwarz inequality and concavity of the continuum NS energy in circumference. Together with the established spin comparison this supplies useful bulk constraints, but concavity alone does not give a positive mass coefficient.

The [mass-reflection reduction](work/mass-reflection.md) realizes every bulk tangent minimum on a ground functional with a jointly realized reflection-positive extension to the equal-time quasilocal Wilson–CAR and flux algebra. The new [local-normality theorem](work/local-normal-tangent.md) preserves fixed local observables exactly in aligned short-circle outputs with a uniform energy bound. Compact resolvent then supplies uniform state-norm approximation by time-smoothed tests. This makes the physical extension canonical and compatible with disintegration; [reflection-ground-extension.md](work/reflection-ground-extension.md) consequently realizes a mass minimum on a spatial ergodic ground functional whose equal-time extension is RP. No norm identification of the two algebras, RP for the entire dynamical test algebra, or complete gauge-net reconstruction is claimed. The resulting reflected correlation inequalities still give no positive one-point mass bound. A separate exact CAR calculation shows why a bare mass rotation cannot supply the usual infrared Gaussian estimate: even a constant angle changes the ultraviolet kinetic principal symbol and costs order $L\Lambda^2$.

The [NS defect analysis](work/ns-defect.md) states the additional physical q-type defect trace criterion needed by the rotated thermal argument; arbitrary decorated insertions are not covered by ordinary NS reflection positivity. It also derives an actual SU(3) small-circle contrast: the NS ground has three paired even-module branches and zero first mass slopes, while the R first slopes are positive. Both spin structures nevertheless have the same bulk-first response. This illustrates concretely why the finite-circle ground space cannot be substituted for the tangent class or the limiting boundary representation.

The original input and the old unit are unchanged. No lattice diagonalization, DMRG, or numerical tension fit has been performed. Work is paused at Owner's request after completing the present natural batch; the research proposition remains unresolved. The next concrete tasks are the SU(4) source electric bundle and physical reclosure, and a dynamical lower bound for the SU(2) opposite-sign fermion pair measure. The completed source and coherence estimates above should be retained rather than rederived on resumption.
