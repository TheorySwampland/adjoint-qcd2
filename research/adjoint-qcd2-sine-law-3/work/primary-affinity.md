# Primary affinity and binary information

Status: an exact entropy criterion for a general-rank neutral mass witness. It replaces the earlier requirement of finite relative entropy between a chiral state and its primary transform by a strict deficit in a bounded binary mixture entropy. A collar identity further reduces the required information to a local deficit and source-specific exterior leakage. No estimate proving that deficit for the specified Hamiltonian is obtained here, so neutral nonvanishing and sector separation remain open.

## The actual scalar-current quantity

The inherited [mass-saturation theorem](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md) reduces neutral nonvanishing to one scalar positive-current tangent family. Write its amplitude as $X_L(h)\otimes I$, with $X_L(h)\geq0$, where $h$ is the holonomy coordinate and $\tau$ is the normalized trace on the retained Clifford multiplicity. Its normalization is

$$
\int J(h)\,\operatorname{Tr}X_L(h)^2\,dh=1.
\tag{1}
$$

The family must have excess massless energy $o(L)$. Exact finite-circle positive current grounds are admissible examples; no assertion that they minimize the bulk mass response is needed for this one-witness route.

At fixed $h$, a normalized real chiral Majorana wavepacket, transported to a common color anchor, gives a self-adjoint unitary $U_a(h)=\sqrt2\,\psi_a(f;h)$ with $\|f\|_2=1$. Use the full chiral Clifford extension, including a harmless parity spectator when needed for an ordinary matrix realization. The inherited field decomposition has the form

$$
U_a(h)=\sum_{i=1}^{N-1}Y_{i,a}(f;h)\otimes c_i,
\qquad \tau(c_i c_j)=\delta_{ij}.
$$

Its reflected pairing is therefore exactly a sum of the current Gram terms measured by the scalar mass source:

$$
\begin{aligned}
\Gamma_a(h)
&=\operatorname{Tr}_{\tau}
\bigl[(\widehat X(h)\otimes I)U_a(h)
(\widehat X(h)\otimes I)U_a(h)\bigr]\\
&=\sum_i\operatorname{Tr}
\widehat X(h)Y_{i,a}(f;h)\widehat X(h)Y_{i,a}(f;h)^\dagger,
\end{aligned}
\tag{2}
$$

where $\widehat X(h)=X_L(h)/\sqrt{\operatorname{Tr}X_L(h)^2}$ on nonzero fibers. The tensor trace uses $\tau$, so the corresponding normalized chiral density is $\rho_h=\widehat X(h)^2\otimes I$ in that trace convention. Equivalently, divide its Clifford factor by its dimension when using the ordinary trace.

In particular,

$$
\Gamma_a(h)=\operatorname{Tr}_{\tau}
\sqrt{\rho_h}\sqrt{U_a(h)\rho_hU_a(h)}.
\tag{3}
$$

This is the affinity of the full chiral density, rather than the affinity of an arbitrary short-circle physical marginal. The color sum is gauge covariant. Neither a single fixed anchor color nor its chiral operator is being treated as a gauge-invariant physical observable on its own.

## A bounded entropy criterion

The following calculation is independent of rank and of the dimension of the environment. Let $\rho$ be a normalized density, $U=U^\dagger=U^{-1}$, and

$$
\sigma=U\rho U,\qquad
\mathcal E_U(A)=\frac12(A+UAU),\qquad
\bar\rho=\mathcal E_U(\rho).
$$

The binary mixture entropy

$$
\chi_U(\rho):=D(\rho\|\bar\rho)
$$

always lies in $[0,\log2]$, because $\bar\rho\geq\rho/2$. Unlike $D(\rho\|U\rho U)$, it never becomes infinite. Set

$$
\Gamma=\operatorname{Tr}\sqrt\rho\,U\sqrt\rho\,U.
$$

The map $\mathcal E_U$ is an orthogonal projection on Hilbert–Schmidt operators, and $\sqrt{\bar\rho}$ is fixed by it. Thus

$$
\begin{aligned}
\left(\operatorname{Tr}\sqrt\rho\sqrt{\bar\rho}\right)^2
&=\left(\operatorname{Tr}\mathcal E_U(\sqrt\rho)\sqrt{\bar\rho}\right)^2\\
&\leq\operatorname{Tr}\mathcal E_U(\sqrt\rho)^2
=\frac{1+\Gamma}{2}.
\end{aligned}
\tag{4}
$$

The entropy–affinity inequality

$$
\operatorname{Tr}\sqrt\rho\sqrt{\bar\rho}
\geq e^{-D(\rho\|\bar\rho)/2}
$$

follows by diagonalizing the two densities and applying scalar Jensen, as in the inherited [local Gram note](../../adjoint-qcd2-sine-law-2/work/local-gram.md). Combining it with (4) gives

$$
\boxed{\quad
\Gamma\geq 2e^{-\chi_U(\rho)}-1.
\quad}
\tag{5}
$$

Consequently,

$$
\chi_U(\rho)\leq\log2-\delta
\quad\Longrightarrow\quad
\Gamma\geq e^\delta-1>0.
\tag{6}
$$

Only a strict deficit from the universal binary information ceiling is needed. The theorem does not require conditional operator domination, finite orbit-pair relative entropy, or a lower eigenvalue bound on $\rho$.

For trace-class densities, the diagonal-eigenbasis Jensen argument and Hilbert–Schmidt Cauchy inequality apply directly, using countable probability arrays and finite partial sums. The always-valid domination $\bar\rho\geq\rho/2$ keeps the relative entropy finite even if the individual von Neumann entropies are infinite. One can also retain finite CAR and spectral cores until the uniform bound (6) has been proved; no unproved entropy convergence is then needed to pass the resulting affinity bound to the physical limit.

## Exact collar identity

Suppose the chiral factor is decomposed as $A\otimes B\otimes C$, and $U$ acts on $A$ alone. Let $B$ contain a chosen collar and $C$ the retained exterior. Begin with finite CAR factors, where all entropies below are ordinary matrix entropies; an exterior of unbounded dimension is allowed when the displayed quantities are finite. Define

$$
\chi_{ABC}=D(\rho_{ABC}\|\bar\rho_{ABC}),
\qquad
\chi_{AB}=D(\rho_{AB}\|\bar\rho_{AB}).
$$

Since $\sigma$ and $\rho$ have the same entropy, and conjugating by $U_A$ leaves $\rho_{BC}$ unchanged,

$$
\begin{aligned}
\chi_{ABC}-\chi_{AB}
&=I_\rho(A:C\mid B)-I_{\bar\rho}(A:C\mid B)\\
&\leq I_\rho(A:C\mid B).
\end{aligned}
\tag{7}
$$

The first equality is obtained directly from

$$
I_\rho(A:C\mid B)=S(\rho_{AB})+S(\rho_{BC})-S(\rho_B)-S(\rho_{ABC}).
$$

There is a sharper source-specific description. Introduce a classical bit $K$ recording whether $U$ was applied:

$$
\Omega_{KABC}
=\tfrac12|0\rangle\langle0|\otimes\rho
+\tfrac12|1\rangle\langle1|\otimes U\rho U.
$$

Both branches have the same relative entropy to their average, by conjugation symmetry. Hence $I(K:ABC)_\Omega=\chi_{ABC}$, $I(K:AB)_\Omega=\chi_{AB}$, and

$$
\boxed{\quad
\chi_{ABC}=\chi_{AB}+I_\Omega(K:C\mid AB).
\quad}
\tag{8}
$$

It is enough to control the exterior's additional information about this one primary flip. Recovering the entire chiral state is unnecessary. Equations (5) and (7) yield the useful sufficient bound

$$
\boxed{\quad
\Gamma\geq
2\exp[-\chi_{AB}-I_\rho(A:C\mid B)]-1.
\quad}
\tag{9}
$$

Thus a local binary deficit $\delta=\log2-\chi_{AB}$ and a collar bound $I_\rho(A:C\mid B)\leq\eta<\delta$ imply $\Gamma\geq e^{\delta-\eta}-1$. Using the smaller quantity in (8) strengthens this criterion.

Increasing the collar by itself is insufficient. Its conditional information may tend to zero while the local deficit also tends to zero. The needed result is the strict quantitative comparison in (9), on at least one suitable tangent family.

## Holonomy and localization

Gauge transport makes the actual $U_a$ depend on $h$. It must not be treated as a fixed operation on $A$ while changing the conditioning system. Apply (4)–(9) **at fixed $h$**, using a measurable transported CAR frame and a factorization in which $U_a(h)$ acts on the chosen inner factor. At finite CAR rank an even number of inner generators gives a matrix factor; a spectator can complete an odd rank. The remainder is retained exactly.

A finite collection of smooth inner and collar modes gives such an algebraic factorization. Calling it a physical collar estimate additionally requires control as the local mode collection is enlarged. No continuum tensor factorization of adjacent type-III interval algebras is assumed.

Put $w_L(h)=J(h)\operatorname{Tr}X_L(h)^2$. Average the conditional entropies over $w_L(h)dh$ and over the $d=N^2-1$ anchor-color channels, without discarding $h$. Write

$$
\overline\chi_{AB,L}
=\frac1d\sum_a\int w_L(h)\,\chi_{AB,a,h}\,dh,
\qquad
\overline\eta_L
=\frac1d\sum_a\int w_L(h)\,I_{\rho_h}(A:C\mid B)\,dh.
$$

Jensen applied after the fiberwise theorem gives

$$
\boxed{\quad
\frac1d\sum_a\int w_L(h)\Gamma_a(h)\,dh
\geq 2e^{-\overline\chi_{AB,L}-\overline\eta_L}-1.
\quad}
\tag{10}
$$

Equivalently, $h$ is a retained classical conditioning variable in every information quantity. There is no entropy assigned to its differential-coordinate measure, and no replacement of the fiber affinity by the larger affinity of a holonomy-averaged density.

For a translation-invariant scalar tangent family, the inherited mass Gram kernel is of positive type. For a real normalized packet of support length $\ell$, Cauchy–Schwarz gives $\|f\|_1^2\leq\ell$ and bounds its reflected pairing above by $\ell$ times the corresponding coincident Gram density. Thus a strictly positive right side of (10), uniform for $\ell=O(g^{-1})$, gives an extensive scalar mass witness of order $gL$, with the fixed positive source normalization retained. The [scalar-current reduction](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md#scalar-current-reduction-at-every-rank) then gives a strictly negative centered neutral tangent minimum.

This passage uses one admissible positive tangent family and the actual physical-band mass identification. It does not interchange finite-circle slopes with bulk derivatives. Nor does it prove that any charged sector has a different minimum.

## What finite index and energy currently supply

A finite-index expectation bounds relative entropy to an averaged state, but the binary expectation already supplies only $\chi\leq\log2$. This is exactly the threshold at which (5) becomes zero. A strict state-dependent deficit remains necessary.

For comparison, the fundamental $SU(N)_N$ statistical dimension is $d_{\omega_1}=\csc(\pi/2N)$. Its usual DHR index $d_{\omega_1}^2$ has logarithm at least $\log2$ at every rank. A universal index cap alone therefore cannot provide the strict binary estimate. The conformal-vacuum entropy/index relations in [Xu, arXiv:1810.10642](https://arxiv.org/abs/1810.10642) and [arXiv:1812.01119](https://arxiv.org/abs/1812.01119) also require a state identification before application to the interacting $X_L(h)^2$.

The geometric energy–entropy bound in [Longo, arXiv:2409.14408](https://arxiv.org/html/2409.14408) concerns a local spacetime algebra and its vacuum modular operator. The required density here belongs to the internal chiral split. Restriction lowers relative entropy and increases affinity, so that geometric estimate has the wrong direction for bounding (3) without an additional comparison. Moreover, the charged theorem in [Hollands–Longo, arXiv:2501.03849, §3.2 and §4](https://arxiv.org/html/2501.03849#S3.SS2) assumes more than one spatial dimension and explicitly leaves the braided $1+1$-dimensional extension open. It cannot be directly applied to the current cups.

A more concrete possible route to (9) is a local Gibbs description of the **chiral modular Hamiltonian** $-\log\rho_h$. [Kato–Brandão, arXiv:1609.06636v3](https://arxiv.org/abs/1609.06636v3) bound conditional mutual information for one-dimensional short-range Gibbs states. Their theorem concerns the state whose Gibbs Hamiltonian is controlled; it does not turn the physical ground-state energy bound into a bound on $-\log X_L(h)^2$. A local modular description would be weaker than the global thermal operator comparison excluded by the preceding unit, but it has not been proved here.

The new dynamical target is therefore a strict averaged binary information deficit in (10), or the smaller source-specific leakage version (8), for one scalar-current tangent family at a fixed physical packet scale. The existing local normality, screening cost and finite-index constructions do not yet establish it.
