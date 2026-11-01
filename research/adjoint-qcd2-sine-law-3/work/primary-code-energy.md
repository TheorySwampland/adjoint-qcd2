# Cubic current coordinates and primary code energy

Status: new general-rank structure and an actual energy exclusion. The covariant free cubic supercharge has $N-1$ mutually commuting current components. A scalar primary code that reduces all of these components must also kill every detected nonzero current mode; the actual electric budget then forces logarithmically divergent excess energy density. General approximate primary codes need not reduce these coordinates. No positive bulk mass coefficient is established.

The accompanying [current-ground moment theorem](current-ground-moment.md) extends the authoritative cache's exact-ground fractional inverse moments to every rank. It controls the radial size of this new commuting coordinate vector at the occupied scale. The cache's SU(2) sign-family results are accepted as input, not rederived or assumed unchanged at higher rank.

## Covariant cubic identity

Put $d=N^2-1$ and $\kappa=N/2$. Use the canonical chiral fermions and currents

$$
\{F_n^A,F_m^B\}=\delta^{AB}\delta_{n,-m},
\qquad
J^A=-\frac i2 f^{ABC}:F^BF^C:.
$$

Define the normalized free supercurrent

$$
\mathcal G(z)
=-\frac{i}{6\sqrt\kappa}f^{ABC}:F^AF^BF^C:(z)
=\frac1{3\sqrt\kappa}:J^AF^A:(z).
\tag{1}
$$

Wick contraction, $f^{ACD}f^{BCD}=N\delta^{AB}$ and Jacobi give

$$
\mathcal G(z)\mathcal G(w)
\sim\frac{d/3}{(z-w)^3}+\frac{2T(w)}{z-w},
\qquad
\mathcal G(z)F^A(w)\sim\frac{J^A(w)}{\sqrt\kappa(z-w)}.
$$

The quartic term cancels by Jacobi. The full triple contraction of the unnormalized cubic has coefficient $Nd/6$; dividing by $\kappa$ gives $d/3$, fixing the normalization. This is the free Kac–Todorov construction; see [Dolan, *Free Fermion Constructions of Super Virasoro and Super Kac–Moody Algebras*, equations (2), (4), (5)](https://s3.cern.ch/inspire-prod-files-e/e98da101ca3b097a0932b9f99b013bb0).

The Ramond zero mode consequently satisfies

$$
\mathcal G_0^2=L_0-\frac d{48},
\qquad
\{\mathcal G_0,F_n^A\}=\kappa^{-1/2}J_n^A,
\qquad
[J_n^A,\mathcal G_0]=\sqrt\kappa\,nF_n^A.
\tag{2}
$$

In the fixed dimensionless Cartan holonomy chart, retain the covariant correction

$$
\mathcal G_h=\mathcal G_0-\sqrt\kappa\,h\cdot F_0.
$$

Its square and Ward identities are

$$
\boxed{\quad
\mathcal G_h^2=K_h
=L_0-h\cdot J_0+\frac\kappa2|h|^2-\frac d{48},
\quad}
\tag{3}
$$

$$
[J_\nu,\mathcal G_h]=\sqrt\kappa\,p_\nu F_\nu,
\qquad
\{\mathcal G_h,F_\nu\}
=\kappa^{-1/2}(J_\nu-\kappa h_\nu\mathbf1_{n=0}),
\tag{4}
$$

where $p_{n,\alpha}=n+\alpha(h)$ for a current of root charge $\alpha$, and $h_\nu$ is nonzero only for the corresponding Cartan zero mode. Also $\partial_{h^H}\mathcal G_h=-\sqrt\kappa F_0^H$.

These are identities of the free current representation retained inside the gauge Hamiltonian. They do not assert a conserved massless gauge-theory supercharge. The electric anomaly and the physical Hamiltonian commutator are not discarded.

## Commuting current components

Use the inherited full Ramond Clifford factorization, with $r=N-1$ Hermitian Clifford generators $c_i$ and faithful normalized trace. Write the chiral field in the normalization

$$
F_\nu=\sum_{i=1}^rF_{i,\nu}\otimes c_i.
\tag{5}
$$

The coefficients $F_{i,\nu}$ are the inherited current intertwiners with their fixed Clifford normalization absorbed. The scalar mass Gram is a fixed positive multiple of the sum of their reflected pairings.

Equation (1) is a current times one fermion. The currents act trivially on the multiplicity algebra, so normal ordering leaves the cubic **Clifford linear**:

$$
\mathcal G_h=\sum_{i=1}^rQ_i(h)\otimes c_i.
\tag{6}
$$

The $Q_i$ are self-adjoint and preserve each finite joint grade/Cartan block. Expanding the square gives

$$
\mathcal G_h^2
=\sum_iQ_i(h)^2\otimes I
+\sum_{i<j}[Q_i(h),Q_j(h)]\otimes c_ic_j.
$$

The scalar and bivector Clifford coefficients are independent in the faithful algebra. Comparing with (3) proves

$$
\boxed{\quad
[Q_i(h),Q_j(h)]=0,
\qquad \sum_iQ_i(h)^2=K_h.
\quad}
\tag{7}
$$

Because the calculation holds on finite invariant blocks, their direct-sum self-adjoint closures strongly commute. This is more information than the existence of a single squared supercharge. It supplies an actual joint current spectrum at each holonomy, with radius fixed by the covariant free grade.

Comparing the linear and scalar Clifford coefficients of (4) gives

$$
\boxed{\quad
[J_\nu,Q_i(h)]=\sqrt\kappa\,p_\nu F_{i,\nu},
\qquad
\sum_i\{Q_i(h),F_{i,\nu}\}
=\kappa^{-1/2}(J_\nu-\kappa h_\nu\mathbf1_{n=0}).
\quad}
\tag{8}
$$

The bivector coefficients additionally give $[Q_i,F_{j,\nu}]=[Q_j,F_{i,\nu}]$. The derivative identity in (4) supplies $\partial_{h^H}Q_i=-\sqrt\kappa F_{i,0}^H$; zero covariant frequencies cannot simply be divided out of the first equation in (8).

The physical covariant cubic is center neutral. Its Clifford generators transform by the inherited Cartan Coxeter matrix $w$. Consequently the current vector $(Q_1,\ldots,Q_r)$ transforms by the inverse matrix, with the actual holonomy pullback and current intertwiner retained. Its radius is invariant. No component $Q_i$ is thereby declared center neutral on its own.

## Exact spectral transport

At fixed $h$, let $E_h(q)$ denote a joint spectral projection of the commuting vector $Q(h)$ on a finite grade block. For $p_\nu\ne0$, equations (7)–(8) give

$$
\boxed{\quad
E_h(q)F_{i,\nu}E_h(q')
=\frac{q_i'-q_i}{\sqrt\kappa\,p_\nu}
E_h(q)J_\nu E_h(q').
\quad}
\tag{9}
$$

The same block is zero unless

$$
|q'|^2-|q|^2=p_\nu.
\tag{10}
$$

Here (10) follows from $[K_h,J_\nu]=-p_\nu J_\nu$ and also holds for the fermion coefficient. The primary error is therefore a finite displacement of an actual commuting current coordinate; it is not an arbitrary matrix error on a code space.

At the occupied scale $|q|\asymp gL$ and for a fixed physical momentum band $|p_\nu|=O(L)$, equation (10) fixes the two **rescaled radii** to agree asymptotically. At $r>1$ it does not fix their angular separation. Importing the cache's one-dimensional positive-diagonal conclusion without this additional angular datum would lose part of the general-rank problem.

The exact-ground result in [current-ground-moment.md](current-ground-moment.md) shows that the one-point joint spectral measure has polynomial lower radial tails and a first-moment upper tail on this scale. It does not show that the amplitude commutes with every $Q_i$, or give a positive two-point primary measure. Such a commutation or pinching must not be inserted silently when using (9).

## An extensive exclusion for cubic-invariant codes

Let $X(h)\geq0$ be a normalized scalar-current physical amplitude, grade and Cartan diagonal and current-center neutral. Put $P(h)=\operatorname{supp}X(h)$. Suppose:

* $P(h)$ reduces every $Q_i(h)$, in the strong spectral sense;
* the full current-intertwiner family in one fixed physical band is detected: $PF_{i,\nu}P=0$ for every $i$ and all modes needed below.

Take $\nu=(n,A)$ with $2\leq n\leq K_L\asymp_N gL$, where the physical band is chosen to contain these modes and their bounded root shifts. Since $n\ne0$, (8) gives

$$
PJ_n^AP
=\sqrt\kappa\sum_i
\{PQ_iP,PF_{i,n}^AP\}=0.
\tag{11}
$$

Every relevant current sandwich vanishes, even though the current itself is a sum over fermion modes outside the band. This is where the exact cubic Ward identity is stronger than truncating the current to two band fermions.

Define the inherited current quantities

$$
q_n=\sum_A\|[J_n^A,X]\|_2^2,
\qquad
a_n=\sum_A\operatorname{Tr}(X^2J_{-n}^AJ_n^A),
\qquad
b_n=\sum_A\operatorname{Tr}(XJ_n^AXJ_{-n}^A).
$$

The affine central term is $c_0=\kappa d$, and the exact identity is

$$
q_n=2a_n+c_0n-2b_n.
$$

Equation (11) gives $b_n=0$. The actual retained-current coercivity, in the common local scalar convention, therefore implies

$$
\begin{aligned}
\frac{q_{L,0}[X]-E_*(L)}{g^2L}
&\geq a_N\sum_{n=2}^{K_L}\frac{q_n}{n^2}-b_N\\
&\geq a_Nc_0\sum_{n=2}^{K_L}\frac1n-b_N.
\end{aligned}
$$

Thus

$$
\boxed{\quad
q_{L,0}[X]-E_*(L)
\geq c_Ng^2L\log(gL)-C_Ng^2L
\quad}
\tag{12}
$$

for every cubic-invariant exact band code above. Its support can have arbitrarily high grade, arbitrary rank and arbitrary exterior correlations. No oscillator-number residue or parity assumption appears. Such a family cannot be tangent.

This theorem imposes reduction of the support projection, not commutation of $X$ with $Q_i$ inside that support. It is therefore a support-level exclusion. The multipliers and projections are tested on the already physical input; no arbitrary spectral projection is assumed to preserve the gauge form domain.

## The remaining syndrome return

Without reduction of $P$, the same exact Ward identity instead reads, for $n\ne0$ and a detected primary mode,

$$
PJ_n^AP
=\sqrt\kappa\sum_i\left[
PQ_i(1-P)F_{i,n}^AP
+PF_{i,n}^A(1-P)Q_iP\right].
\tag{13}
$$

Thus a general primary code can retain the current coherence demanded by the electric budget through leakage of the cubic current coordinates into its complementary support. Equation (13) identifies the missing dynamical object; discarding the complement would falsely turn every detected code into (12).

The [syndrome-return analysis](primary-syndrome-return.md) gives a complementary exact statement using ordinary band CAR errors. If the code also corrects their pair products, the detected-band part of a nonzero current has zero compression, and the retained exterior current must provide a logarithmically growing harmonic return. First-error detection by itself does not imply that correction property.

Neither argument currently controls approximate band-Gram saturation. On occupied blocks $|q|\asymp gL$, the factor $Q_i$ in (8) is large. A small primary sandwich can therefore support a much larger current sandwich. The radial displacement permitted by (10) is of order one when $p_\nu\asymp gL$; (9) then has a factor of order $(gL)^{-1}$. This is consistent with substantial current coherence and subextensive primary pairing. It is a permitted Ward scaling, not a constructed neutral tangent counterexample.

The genuine new restriction is (12): a low-energy primary code must leak out of its support under at least one commuting cubic coordinate, or fail exact primary detection. To turn this into the desired positive mass coefficient requires a quantitative bound on that leakage and on the occupied angular/exterior pairing. The all-rank radial moment estimate supplies occupation control, but does not supply those lower bounds.
