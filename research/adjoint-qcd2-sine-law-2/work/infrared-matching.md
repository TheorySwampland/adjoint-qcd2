# Infrared matching after the reference correction

Date: 2026-10-29. This note derives three conditional reductions relevant to the revised proposition: the mass-overlap sign is not an independent assumption once sector ordering is available; periodic spatial fermions retain the infrared vacuum minima when both parity sectors are included; and a vanishing finite-cutoff vacuum bias cannot by itself invalidate the stipulated order of limits. None establishes the nonzero mass overlap or the continuum construction.

## Input and scope

The all-rank category calculation in the old unit gives

$$
u(S)=-C_N+2\sum_{j\in S}\sin\frac{\pi j}{N},\qquad
C_N=\cot\frac{\pi}{2N},\qquad
k(S)=\sum_{j\in S}j\pmod N,
$$

for $S\subseteq\{1,\ldots,N-1\}$. Its sector minimum is

$$
f_N(k):=\min_{k(S)=k}u(S)
=-C_N+2\sin\frac{\pi k}{N},\qquad 0\leq k<N.
\tag{1}
$$

This is imported from the [conditional category derivation](../../adjoint-qcd2-sine-law/work/interpolation-category.md), not asserted as a result about the regulated Hamiltonian. The revised regulator label must still be matched to this category grading. The exact blocking shift $p(r_0)=s_N+k$ makes the proposed matching plausible, but equality of the interacting vacuum representation with the category representation is a separate claim.

Suppose, after the required continuum and infinite-circumference limits, the relevant vacuum branches have first responses

$$
e_S(m,g)=e_*(g)+gm\,[b_N+\kappa_N u(S)]+o(gm),
\tag{2}
$$

with one finite real $\kappa_N$, a common scalar $b_N$, the grading above, and all branches needed to compute the sector infima. The remainder is uniform over this finite vacuum set. The common $b_N$ cancels from tensions. This hypothesis packages operator matching and the control of the small-mass response; it must not be obtained by differentiating finite-regulator eigenvalues before the physical limits.

## Sign of the overlap

The elementary identity

$$
\sum_{j=1}^{N-1}\sin\frac{\pi j}{N}=C_N
$$

gives the exact complement relations

$$
u(S^c)=-u(S),\qquad k(S^c)=s_N-k(S)\pmod N.
\tag{3}
$$

Consequently, the maximum in sector $k$ is $-f_N(s_N-k)$. Under (2), the first tension response is therefore

$$
\tau_N(k):=\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}
=\begin{cases}
2\kappa_N\sin(\pi k/N),&\kappa_N>0,\\[2pt]
|\kappa_N|\,[f_N(s_N-k)-f_N(s_N)],&\kappa_N<0,\\[2pt]
0,&\kappa_N=0.
\end{cases}
\tag{4}
$$

For odd $N$, $s_N=0$ and $f_N(-k)=f_N(k)$. Thus either nonzero sign gives

$$
\tau_N(k)=2|\kappa_N|\sin\frac{\pi k}{N}.
\tag{5}
$$

For even $N$ and $\kappa_N<0$, the result instead is

$$
\tau_N(k)=2|\kappa_N|\left[\left|\cos\frac{\pi k}{N}\right|-1\right].
\tag{6}
$$

It is strictly negative for every nonzero $k$, in particular $\tau_N(N/2)=-2|\kappa_N|$. Hence any independent proof of $T_{N,k}(m,g)\geq0$ on a sequence of positive masses tending to zero rules out $\kappa_N<0$ at even rank. Under that ordering input, (2) needs only $\kappa_N\neq0$; the sign assumption can be removed. It yields $c_N=2|\kappa_N|$ for all ranks, with $\kappa_N>0$ forced at even rank.

The reviewed rank-two comparison supplies the ordering input for $N=2$. The new [all-rank comparison](all-rank-ordering.md) supplies its extension to the remaining even ranks, with that new derivation awaiting review. This reduction does not manufacture a nonzero overlap from ordering: $\kappa_N=0$ remains fully compatible with nonnegative tensions and exact discrete symmetries.

Once every nonzero sector has the positive limit (5), strict positivity on one common small-mass interval follows without another dynamical theorem. For each of the finitely many $k$, choose a threshold where $T_{N,k}/(gm)>|\kappa_N|\sin(\pi k/N)$, and take the minimum of those thresholds. The exact scaling $T(m,g)=g^2T(m/g,1)$ then makes the interval independent of $g$.

## Periodic spatial spin structure

The infrared vacuum algebra is usually described by local operators, or equivalently the Neveu-Schwarz circle. The proposition instead fixes the Ramond circle and includes both fermion parities. This is not an obstruction inside a finite unitary semisimple spin TQFT.

The algebraic input is the classification of simple complex graded algebras into the Morita types $\mathbb C$ and $\mathrm{Cl}_1$. Their NS and R state spaces each have dimension one; the R state is even for the first type and odd for the second. See [Kapustin–Turzillo–You, arXiv:1610.10075v2, §2.1 and §4](https://arxiv.org/html/1610.10075v2).

Here is the resulting reduction for the present application. Decompose the semisimple theory by its primitive even local idempotents $P_S$. Each summand is one of those two Morita types. Its scalar local mass operator acts as $u(S)$ times the identity in both NS and R state spaces. An even topological point operator implementing the one-form center likewise has the same scalar eigenvalue $\exp(2\pi i k(S)/N)$ in both. Thus each pair $(k(S),u(S))$ occurs in the R space, with a parity that may depend on $S$. Taking the infimum over both parities preserves (1).

Equivalently, a simple vacuum can carry an Arf factor $(-1)^{\nu_S\operatorname{Arf}(\eta)}$. On a torus with antiperiodic Euclidean time, the Arf invariant vanishes for either spatial spin structure. The ordinary thermal trace therefore counts each such vacuum with positive multiplicity. A periodic-time supertrace can cancel vacua; it is not the spectral trace used to extract the lowest energy in the question.

This argument closes the spin-structure issue **conditional on the semisimple infrared description and its operator matching**. It says nothing about convergence to that TQFT at fixed finite circumference. Massive finite-size corrections can still depend on the spatial spin structure.

## A finite vacuum bias and the order of limits

Suppose the matched effective vacuum Hamiltonian at a small nonzero cutoff contains an additional Hermitian center-preserving operator $g^2\epsilon(a)B$, with $\epsilon(a)\to0$ and $\|B\|<\infty$ on the finite vacuum space. No commutativity between $B$ and the mass operator is needed. For every sector,

$$
\left|\lambda_{\min}\big(gm\kappa_N D_k+g^2\epsilon B_k\big)
-\lambda_{\min}(gm\kappa_N D_k)\right|
\leq g^2|\epsilon|\|B\|.
$$

Subtracting the reference sector gives

$$
|T^{\mathrm{eff}}_{a,k}(m,g)-T^{\mathrm{eff}}_{0,k}(m,g)|
\leq2g^2|\epsilon(a)|\|B\|.
\tag{7}
$$

For every fixed $m>0$, the error divided by $gm$ tends to zero as $a\to0$. Consequently, an arbitrarily small bias that selects a different vacuum at exactly $m=0$ does not change the continuum-first slope in this effective model. It can change the result of taking $m\to0$ first. The required order does not demand an estimate uniform in $m$ while removing $a$; it does demand convergence at each positive mass, and then a separate bound on the continuum mass response.

The norm assumption in (7) is for the **matched finite vacuum operator**, not the microscopic lattice density. A bare four-fermion term with power-small coefficient may have ultraviolet-sized norm and mix with the identity. Therefore (7) is a useful infrared stability lemma, not a proof that the specified regulator generates only a vanishing harmless perturbation.

The specific marginal-coupling proposal is already constrained by the preceding unit's [ultraviolet estimate](../../adjoint-qcd2-sine-law/work/regulator-limit.md). [Cherman–Neuzil, arXiv:2401.16604v3, §V](https://arxiv.org/html/2401.16604v3#S5) exhibits cutoff-induced couplings suppressed by powers of $ga$, then discusses their possible long-distance growth. For a power-small initial value, the perturbative transmutation scale tends to zero as the cutoff is removed. This supplies no counterexample to the prescribed continuum-first limit. A counterexample based on that mechanism would have to prove a nonvanishing matched deformation or a failure of fixed-positive-mass spectral convergence; neither has been found here.

## Remaining physical bridge

[Delmastro–Gomis, arXiv:2211.09036, §1 and §2.4](https://arxiv.org/html/2211.09036) maps the mass bilinear to a nontrivial adjoint topological operator. Its full coset identification assumes that the deep infrared agrees with the strict strong-coupling gauged-WZW limit, and leaves room for an otherwise missed topological sector. Accepting the complete operator map already supplies nonzero overlap; accepting only the symmetry or vacuum-counting data does not.

The later [Córdova–García-Sepúlveda, arXiv:2412.01877, Appendix B](https://arxiv.org/html/2412.01877#A2) makes the same dynamical issue concrete: after shrinking the Yang–Mills region in the three-dimensional construction, the resulting interface must be the identity interface to recover the proposed topological coset. This is a precise target for a physical proof, not an argument that the identity interface is automatic. The [published August 2026 abstract](https://link.springer.com/article/10.1007/JHEP08%282026%29141) likewise describes the application of topological cosets to the gauge-theory infrared fixed point as conjectural.

An entirely decoupled, center-neutral spectator TQFT would not affect the tension if the mass map were $D\otimes I$ (or $\kappa D\otimes I+I\otimes B$): the spectator minimum cancels between sectors. Thus excluding every possible spectator is stronger than necessary. What must be excluded is extra center action, a different mass action, or an additional branch that changes the sector minima. The reduction (4) assumes this issue has been controlled.

The [2026 infinite-lattice study, §5](https://arxiv.org/html/2601.16262v1#S5) reports numerical restoration of the non-invertible symmetry, while explicitly leaving its analytic mechanism unresolved. Its limits start with an infinite lattice and do not prove the specified finite-circle continuum limit. The 2025 Hamiltonian study gives a compatible power-counting argument in [§4.5](https://arxiv.org/html/2409.19164v2#S4.SS5), not a complete matching theorem.

The useful next dynamical input is therefore a proof that the continuum limit realizes the identity infrared interface together with a nonzero projection of the staggered mass source. The sign and spatial spin-structure reductions above then remove two ancillary assumptions from the route to the revised sine law.
