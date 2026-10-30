# Massless defects, their kernel, and sector energy

Date: 2026-10-29. This note isolates what the exact continuum defect construction proves before assuming the proposed infrared coset. It gives a sector-projected thermal argument that removes the noninvertible-kernel problem for a bosonic circle theory under explicit positivity assumptions. The fixed periodic spatial spin structure of the regulated proposition is outside that finite-circle argument; the source's general deconfinement argument concerns bulk vacua.

## Exact continuum construction

In the bosonized continuum theory, let $\mathcal C=\operatorname{Rep}\widehat{\mathfrak{su}}(N)_N$ and let $A$ be the extension algebra for $\mathrm{SU}(N)_N\subset\mathrm{Spin}(N^2-1)_1$. The category ${}_A\mathcal C_A$ consists of defects preserving the gauge-current algebra. They survive gauging and addition of the Yang–Mills kinetic term. The induced line $X=\alpha^+_{\mathrm{fund}}$ has unit center charge. These are statements about the finite-coupling continuum construction, independent of identifying its full infrared TQFT; see [Komargodski–Ohmori–Roumpedakis–Seifnashri, §5.2 and equations (1.11)–(1.12)](https://arxiv.org/html/2008.07567v2#S5.SS2).

Write $Z$ for the local topological generator of the one-form center, $\omega=e^{2\pi i/N}$, and $P_k$ for its spectral projector. When the corresponding circle defect operators are defined on a common continuum Hilbert space, topologicality and unit charge mean

$$
[H,X]=0,\qquad ZX=\omega XZ,\qquad XP_k=P_{k+1}X.
\tag{1}
$$

The first commutator must mean spectral commutation, or equivalently intertwining of the heat semigroup, to be used on the ground eigenspace. A nonzero vector $X\psi$ then has the same energy as $\psi$ and lies in the next sector.

Choose a nonzero simple summand of the homogeneous charge-one line if necessary. Its unitary fusion rule is

$$
X^\dagger X=I+\sum_a n_aY_a,\qquad n_a\in\mathbb Z_{\geq0},
\tag{2}
$$

where all $Y_a$ have zero center charge. The identity summand alone does not imply $X^\dagger X\geq I$ as a Hilbert-space operator: individual $Y_a$ need not be positive.

## Why a kernel is possible

The Ising fusion relations provide an exact algebraic warning. The assignment $X=0$, $Y=-1$ obeys

$$
Y^2=1,\qquad XY=X,\qquad X^2=1+Y.
$$

Thus a unitary representation of the fusion algebra can contain a subspace annihilated by $X$. Equivalently, the regular fusion matrix of the Ising fundamental has a nontrivial kernel. Fusion positivity means nonnegative decomposition coefficients, not positive action of every line on every energy eigenstate.

In a basis of cluster vacua represented by simple boundary conditions, the line action is instead a nonnegative-integer matrix. Rigidity then supplies

$$
\|X|v\rangle\|^2
=\langle v|X^\dagger X|v\rangle
\geq\langle v|v\rangle>0,
\tag{3}
$$

because every diagonal boundary multiplicity appearing on the right of (2) is nonnegative. This is the structure used in [the source's §5.3, equations (5.24)–(5.25)](https://arxiv.org/html/2008.07567v2#S5.SS3): reflection positivity after a quarter-turn identifies those matrix elements with norms. Its chosen large-circle boundary states approximate flat-space cluster vacua; it does not assert that an arbitrary finite-circle eigenvector has nonnegative line expectation values. Repeated charge-one action gives a vacuum in every bulk flux sector with the same energy density, without determining the complete vacuum representation.

## A finite-circle thermal lemma

A different positivity argument can avoid choosing a particular vacuum. Assume a unitary bosonic Euclidean theory has the operators (1)–(2), trace-class heat kernels on every circle, isolated sector ground energies, and the usual positive Hilbert spaces for temporal defects. Assume the local center projectors remain orthogonal projectors in every neutral-$Y_a$ defect Hilbert space. The latter is natural because a neutral line allows a center point operator to pass through unchanged; it is stated explicitly here rather than inferred from a formal fusion ring.

For circumference $L$ and inverse temperature $\beta$, put

$$
F_{k,a}(\beta,L)=\operatorname{Tr}_{\mathcal H(L)}
\big(P_kY_a e^{-\beta H(L)}\big).
$$

Rotate the Euclidean torus by ninety degrees. The line becomes a temporal defect, the two circle lengths exchange, and the center projector remains a local insertion. Thus

$$
F_{k,a}(\beta,L)=
\operatorname{Tr}_{\mathcal H_{Y_a}(\beta)}
\big(P_k^{(Y_a)}e^{-L H_{Y_a}(\beta)}\big)\geq0.
\tag{4}
$$

No assumption that $Y_a$ is a positive operator on the original Hilbert space is used. Applying (2) in the original channel yields

$$
\operatorname{Tr}_{\mathcal H_k(L)}
\big(X^\dagger X e^{-\beta H(L)}\big)
\geq\operatorname{Tr}_{\mathcal H_k(L)}e^{-\beta H(L)}.
\tag{5}
$$

Let $G_k$ be the finite-rank ground projection in sector $k$, with energy $E_k$. Multiply by $e^{\beta E_k}$ and take $\beta\to\infty$. Boundedness of the circle line operators and the assumed heat-trace properties give

$$
\operatorname{Tr}(G_kX^\dagger X)\geq\operatorname{Tr}G_k>0.
\tag{6}
$$

At least one ground vector in sector $k$ survives $X$. Equation (1) implies $E_{k+1}\leq E_k$. Iterating around $\mathbb Z_N$ gives

$$
\boxed{E_0(L)=E_1(L)=\cdots=E_{N-1}(L).}
\tag{7}
$$

This conditional lemma is stronger than assuming a particular boundary-state approximation: it concerns the exact finite-circle ground energies of the bosonic continuum theory. It does not require the map $X$ to be injective on any full sector, nor does it assert equality of all excited spectra. Equation (4), including the sector projector and the absence of an extra phase under rotation, is the decisive additional input beyond fusion.

## Periodic spatial fermions

The regulated question fixes periodic spatial fermions and the ordinary thermal trace, hence torus spin structure $(R,NS)$ in the order (space,time). A quarter-turn gives $(NS,R)$. The rotated channel is a supertrace,

$$
\operatorname{Tr}_{\mathcal H_R(L)}
\big(P_kY_a e^{-\beta H_R(L)}\big)
\longleftrightarrow
\operatorname{Tr}_{\mathcal H_{Y_a,NS}(\beta)}
\big((-1)^F P_k^{(Y_a)}e^{-L H_{Y_a,NS}(\beta)}\big),
\tag{8}
$$

up to the precise fermionic defect decoration. It need not be nonnegative. Including both parities in the original thermal trace does not remove the supertrace on the right. For spatial NS and thermal NS, this particular spin-structure obstruction is absent, but the super-fusion multiplicities and defect decorations must still be checked before applying (4).

This qualification is material: the source treats the bosonic category in §5.2–§5.3 and discusses a super-fusion category in [Appendix G](https://arxiv.org/html/2008.07567v2#A7). Its fermionic SU(3) fundamental induced lines are q-type, so an unqualified bosonic trace argument would omit Majorana defect data. No positivity theorem for the right side of (8) is supplied here.

The existing semisimple-spin-TQFT argument in [infrared-matching.md](infrared-matching.md) retains all cluster-vacuum energy densities on a periodic circle when both parities are kept. It is a bulk infrared statement; it does not promote (7) to arbitrary finite circumference for the regulator. At $N=2$, the invertible lattice translation already exchanges the two sectors at $m=0$, and gives exact degeneracy without this issue. At general even $N$ it only connects sectors differing by $N/2$.

## Use in the revised problem

The continuum defect construction supports equality of massless bulk sector energy densities without assuming the detailed coset vacuum spectrum. Its nonzero-action step is the boundary/NIM-rep positivity (3), not the false operator inequality $X^\dagger X\geq I$. The thermal lemma identifies a possible route to exact finite-circle equality in a bosonic or suitably controlled NS construction. To apply it to the stipulated periodic staggered regulator requires continuum identification and additional fermionic-defect positivity or another argument replacing (8). No nonzero mass response follows from massless degeneracy alone.
