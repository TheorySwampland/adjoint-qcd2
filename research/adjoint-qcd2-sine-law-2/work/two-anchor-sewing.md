# Two-anchor sewing with preserved electric cores

Date: 2026-10-29. Status: exact Haar and CAR sewing formulas preserve the two long electric cores, and both genuine endpoint-source generators reduce to smooth collar observables. The existing averaged-electric and mixed-current estimates then bound their Casimir moments on the source ground-state family. Screening and a complete collar energy estimate after source transfer remain necessary for the final thermodynamic joining inequality.

## Why two anchors are needed

The one-source construction in [holonomy-sewing.md](holonomy-sewing.md) solves a normalization problem but does not by itself preserve both long electric cores. In the pure-gauge test

$$
F_1(U)=\chi_a(U),\qquad F_2(V)=\chi_b(V),
\qquad p(a)=p(b)=k,
$$

the coordinate $W=UV$ keeps its Peter–Weyl representation $a$ in $\chi_a(WV^{-1})\chi_b(V)$. Screening only the global conjugation charge at one short buffer can leave representation $a$ over the second long empty core. Its electric energy can exceed the input by

$$
\frac{g^2L_2}{2}\bigl[C_2(a)-C_2(b)\bigr].
\tag{1}
$$

That is extensive. Norm preservation and global Gauss law alone cannot exclude it. The construction below retains two independent endpoint actions until each is screened.

## A normalized auxiliary bridge

Use the coarse Wilson formulation and cuts on whole cells. Add an auxiliary group coordinate $X\in G$ with normalized constant wavefunction $1$. It is a bridge from source anchor 1 to source anchor 2, transforming as $X\mapsto g_1Xg_2^{-1}$. Its initial electric representation is trivial; no electric-energy term is assigned to this auxiliary coordinate.

Define

$$
A=UX,\qquad B=VX^{-1},\qquad Z=X,
$$

so that

$$
U=AZ^{-1},\qquad V=BZ.
\tag{2}
$$

The transformation is Haar unitary on the three group coordinates. Thus

$$
\boxed{\quad
\Psi(A,B,Z)=F_1(AZ^{-1})\otimes F_2(BZ)
\quad}
\tag{3}
$$

has norm one. Under the two independent anchor transformations,

$$
\begin{aligned}
A&\mapsto g_AAg_B^{-1},&
B&\mapsto g_BBg_A^{-1},&
Z&\mapsto g_AZg_B^{-1},\\
\Psi&\mapsto
\bigl(\mathcal R_1(g_A)\otimes\mathcal R_2(g_B)\bigr)\Psi.
\end{aligned}
\tag{4}
$$

The variables $A,B$ are the two oriented arc holonomies of the reconnected target circle. Their product is the total target holonomy; the relative orientation supplied by $X$ is retained, not fixed by postselection.

For equal source flux $k$, multiplication of either $A$ or $B$ by the center gives character $k$, whereas multiplication of $Z$ by the center gives character zero. The target therefore has the required sector and the auxiliary source is center neutral.

## Core electric operators

At fixed $B,Z$, a left variation of $A$ is exactly the same left variation of $U$. Similarly a left variation of $B$ is the same variation of $V$. Hence

$$
\boxed{\quad L_A=L_U,\qquad L_B=L_V\quad}
\tag{5}
$$

on the transformed wavefunction. Write the electric field along each source arc using its left endpoint generator and the successive transported matter charges. Since those charges and the left derivatives in (5) are unchanged, every electric term on the corresponding long arc intertwines exactly before the collar transformation.

In particular, the pure-gauge state in (1) retains representation $a$ on arc $A$ and representation $b$ on arc $B$. Its core energy remains $g^2[L_1C_2(a)+L_2C_2(b)]/2$. The radial information about the two input representations has not been discarded.

This equality has a local interpretation before tree gauge fixing. The crossing links are the original two cut links multiplied by $X$ or $X^{-1}$. The bridge joins their nearby cut endpoints. Parallel transports used below can be chosen entirely in the cut collars and this zero-length bridge. The lifted fiber rotation therefore commutes with electric derivatives on the long cores. In tree coordinates, apparent rotor corrections must be combined with their Gauss-prefix terms; treating a rotor derivative alone would obscure this locality.

## The two genuine sources

Differentiating (4), with the input's left/right conventions, gives

$$
(L_A-R_B+L_Z)\Psi=Q_1\Psi,
\qquad
(L_B-R_A-R_Z)\Psi=Q_2\Psi.
\tag{6}
$$

Thus the target Gauss constraints have additional source charges $-L_Z$ at anchor $A$ and $+R_Z$ at anchor $B$. They are commuting compact-group actions.

The smooth CAR completion below places its complementary fermion circle in the frame of anchor $A$. The full endpoint sources are consequently

$$
\boxed{\quad J_A=Q_\perp-L_Z,\qquad J_B=R_Z.\quad}
\tag{7}
$$

The environment is decomposed under this actual $G_A\times G_B$ action. Without complementary fermions, Peter–Weyl decomposition supplies conjugate factors at the two ends of $Z$. Including the complementary fermions can change the individual irreducible labels, but both remain center neutral. Write the complete decomposition as

$$
\mathcal H_{\mathrm{env}}
=\bigoplus_{R_A,R_B}
V_{R_A}\otimes V_{R_B}\otimes\mathcal M_{R_A,R_B},
\tag{8}
$$

with gauge-singlet multiplicity. The genuine source moment is

$$
\langle J_A^2+J_B^2\rangle
=\sum_{R_A,R_B}\bigl[C_2(R_A)+C_2(R_B)\bigr]
\,\|\Psi_{R_A,R_B}\|^2.
\tag{9}
$$

Each representation factor must be transferred to a buffer at its own target junction before the multiplicity is traced. A single global conjugation factor is insufficient for the core test (1).

## Explicit CAR and color completion

Use the two overlap collars of [car-sewing.md](car-sewing.md), with $\theta$ increasing from $0$ to $\pi/2$ in each collar and flat near its endpoints. Put $c=\cos\theta$, $s=\sin\theta$, and

$$
D=UB^{-1}=AZ^{-1}B^{-1}.
\tag{10}
$$

The first collar transformation is

$$
M_1=
\begin{pmatrix}
cI&s\,\operatorname{Ad}A\\
-sI&c\,\operatorname{Ad}A
\end{pmatrix},
\tag{11}
$$

with first row the target field and second row the complement. In the second collar take

$$
M_2=
\begin{pmatrix}
s\,\operatorname{Ad}B&cI\\
-c\,\operatorname{Ad}U&s\,\operatorname{Ad}D
\end{pmatrix}.
\tag{12}
$$

Both matrices are orthogonal. For example,

$$
M_2=\operatorname{diag}(\operatorname{Ad}B,\operatorname{Ad}U)
\,O_{\pi/2-\theta}\,
\operatorname{diag}(I,\operatorname{Ad}B^{-1}).
$$

Place target cut links $A,B$ at the adjacent collar/core interfaces. Outside the collars the target fields have the original source frames. The environment field at the two sides of the source-1 cut is $-\psi_1$ and $-\operatorname{Ad}U\psi_1$, so its cut transporter is $UU^{-1}=1$. At the source-2 cut its frames are $\operatorname{Ad}D$ and $\operatorname{Ad}A$, giving

$$
DVA^{-1}=UB^{-1}BZ A^{-1}=1.
\tag{13}
$$

The complementary short fermion circle is therefore periodic with identity gauge links. It transforms only at anchor $A$: $D\mapsto g_ADg_B^{-1}$, and both rows defining the complement transform with $\operatorname{Ad}g_A$.

The source-center and target-center phases are preserved because all matrices use adjoint transports and whole coarse cells. The finite Clifford lift is fixed by the actual finite orthogonal transformation; no phase is chosen by appealing to a continuum vacuum line.

The same finite-CAR calculation as in car-sewing.md now works for arbitrary source gauge backgrounds after these local transports. Diagonal hopping terms acquire $\cos(\theta_{j+1}-\theta_j)$ and cross-copy terms have zero expectation in a product source state even in each parity. The fermion energy defect is bounded by $C_N(1+|m|a)\int|\theta'|^2$, summed over the two collars.

## Pullback of the left source

Hold $A,B$ fixed. A left change $Z\mapsto e^{itT}Z$ gives

$$
U\mapsto Ue^{-itT},\qquad
V\mapsto Ve^{it\operatorname{Ad}(Z^{-1})T}.
$$

Therefore, on the original inputs,

$$
-L_Z(T)=R_1(T)-R_2(\operatorname{Ad}(Z^{-1})T).
\tag{14}
$$

Only the second matrix (12) varies with $Z$. Its target row is fixed; its complementary row has the common left factor $\operatorname{Ad}U$. The corresponding left variation is $-\operatorname{Ad}U\,T$ in that output row. In the pullback of $Q_\perp-L_Z$, this adds, rather than subtracts, the same complementary color generator.

Set

$$
A_0=\operatorname{Ad}(U^{-1})T+T.
\tag{15}
$$

Expanding the diagonal current part gives

$$
J_A(T)=R_1(T)-R_2(\operatorname{Ad}(Z^{-1})T)
+Q_1(f_1^A)+Q_2(f_2^A)+J_{\mathrm{mixed}}^A(T).
\tag{16}
$$

The profiles vanish in the cores and have endpoints

$$
\begin{array}{c|cc}
 &0&L_i\\ \hline
f_1^A&A_0&T\\
f_2^A&\operatorname{Ad}(A^{-1})T&\operatorname{Ad}B\,A_0 .
\end{array}
\tag{17}
$$

More explicitly, $f_1^A=c^2A_0$ in the source-1 start collar and $s^2T$ in its end collar. The source-2 profiles are $c^2\operatorname{Ad}(A^{-1})T$ in its start collar and $s^2\operatorname{Ad}B\,A_0$ in its end collar. The mixed terms are proportional to $cs$ and vanish smoothly at collar ends.

For a tree circle with holonomy $X$, exact Gauss summation by parts is

$$
Q(f)=R_X\bigl(\operatorname{Ad}(X^{-1})f(L)-f(0)\bigr)
-\sum_j E_j(\Delta f_j),
\tag{18}
$$

with coefficient matrices multiplying the electric derivative from the left. The source-1 boundary coefficient in (17) is $-T$. The source-2 coefficient is

$$
\operatorname{Ad}(V^{-1}B)A_0-\operatorname{Ad}(A^{-1})T
=\operatorname{Ad}(Z^{-1})T,
$$

because $V=BZ$ and $UZ=A$. These cancel both explicit derivatives in (16). Hence

$$
\boxed{\quad
J_A(T)=-\sum_jE_{1,j}(\Delta f_{1,j}^A)
-\sum_jE_{2,j}(\Delta f_{2,j}^A)+J_{\mathrm{mixed}}^A(T).
\quad}
\tag{19}
$$

## Pullback of the right source

A right change $Z\mapsto Ze^{itT}$ gives

$$
R_Z(T)=-R_1(\operatorname{Ad}Z\,T)+R_2(T).
\tag{20}
$$

The complementary-row variation of (12) is now $-\operatorname{Ad}A\,T$. Since the source is $+R_Z$, its pullback has this negative current connection. Thus

$$
J_B(T)=-R_1(\operatorname{Ad}Z\,T)+R_2(T)
+Q_1(f_1^B)+Q_2(f_2^B)+J_{\mathrm{mixed}}^B(T),
\tag{21}
$$

where only the second collar contributes to the profiles:

$$
f_1^B=-c^2\operatorname{Ad}Z\,T,
\qquad
f_2^B=-s^2\operatorname{Ad}V\,T.
$$

Their endpoint values are

$$
\begin{array}{c|cc}
 &0&L_i\\ \hline
f_1^B&-\operatorname{Ad}Z\,T&0\\
f_2^B&0&-\operatorname{Ad}V\,T .
\end{array}
\tag{22}
$$

Equation (18) supplies boundary terms $+R_1(\operatorname{Ad}Z\,T)$ and $-R_2(T)$, canceling (20). Therefore

$$
\boxed{\quad
J_B(T)=-\sum_jE_{1,j}(\Delta f_{1,j}^B)
-\sum_jE_{2,j}(\Delta f_{2,j}^B)+J_{\mathrm{mixed}}^B(T).
\quad}
\tag{23}
$$

Equations (19) and (23) are exact finite-cutoff identities at every holonomy, including degeneracies. No logarithm chart, inverse root denominator, or independently chosen wall condition has entered. The full operators remain commuting genuine group generators; their individual smoothed summands need not satisfy a Lie algebra.

## Uniform genuine Casimir moment

Each electric term in (19) and (23) is a fixed-shape smooth electric average over a physical collar, multiplied on the left by a bounded color matrix. Its weight is a derivative of $s^2$ or $c^2$, has bounded total variation, and is supported in width $\ell$. The [averaged-electric bound](averaged-electric.md), equations (15)–(18), extends to these weights by replacing the box multiplier with their Fourier transform. The low part is controlled by the positive low Coulomb form and rotor; the high squared multiplier divided by $q^2$ is integrable against the massive current vacuum and obeys the weighted-CAR bound.

The mixed terms have smooth $cs$ profiles vanishing at both collar ends. Their raw squared norms are controlled by [mixed-buffer-current.md](mixed-buffer-current.md). No masslike mixed bilinear is introduced: the same rotation is used on both components of a coarse cell.

For translation-averaged source ground states, the extensive stability bounds control the required electric and massive-excitation densities. Holonomy-dependent color matrices in (19) and (23) have uniformly bounded norms and remain to the left of the electric operator. They therefore do not require pointwise bounds on a conditional ground-state energy: apply the norm estimates fiberwise, then integrate and use Cauchy–Schwarz/Jensen with the global density bounds. The extra bridge $X$ initially has normalized Haar density, and the constants are uniform in it.

Consequently these exact source observables obey

$$
\boxed{\quad
\left\langle C_2(R_A)+C_2(R_B)\right\rangle
=\langle J_A^2+J_B^2\rangle
\leq C_{N,m,g,\ell},
\quad L_i\geq L_0(N,m,g,\ell).
\quad}
\tag{24}
$$

The bound concerns the true representation decomposition (8), not the Casimir of a separately averaged field. It is established in the continuum source form and for the smooth fixed-circle recovery states used to approach it. No simultaneous uniform theorem in arbitrary lattice spacing and arbitrary volume is asserted.

For each fixed pair of source circumferences, the finite moment in (24) permits representation truncation followed by removal of that truncation in the source-transfer energy bound. Its tail need not be uniform over all volumes for that fixed-circle approximation; the final bound in (24) itself is uniform.

## Norm-preserving two-source transfer

Decompose the complete environment under $G_A\times G_B$ as in (8). Transfer $V_{R_A}$ into a buffer at anchor $A$ and $V_{R_B}$ into a buffer at anchor $B$, using equivariant isometries. Only the multiplicity factor is traced. Each resulting coefficient satisfies both target Gauss constraints, and its trace is exactly one.

The free source-encoding cost is bounded by a constant times $1+C_2(R_A)+C_2(R_B)$, by [screening-buffer.md](screening-buffer.md), or by the corresponding occupied-buffer estimate. Equation (24) therefore controls that part of the cost. Keeping the two endpoint factors, rather than only their diagonal conjugation representation, preserves the electric representation carried by each long core. All source encodings must be implemented inside the reserved junction buffers so that the core intertwining remains valid.

A fixed extra buffer length is allowed by the shifted subadditivity criterion in car-sewing.md. This avoids requiring an encoding into a buffer with a fixed finite number of modes for arbitrarily large source irreps.

## Remaining energy comparison

The exact channel now preserves normalization, the revised sector, both target Gauss constraints after source transfer, and the long-core electric operators. It also has a uniform genuine two-source Casimir moment and a finite fermion sewing cost.

The remaining step is the full collar-and-screening electric comparison after the representation transfer. The free encoding theorem alone does not bound its electric derivatives or its correlations with the adjoining electric field. A fresh-buffer construction must preserve the ultraviolet correlations at its two new boundaries; an occupied-buffer construction must control its holonomy and electric connection. Those are energy-domain statements about the actual output state.

Thus (24) removes the former sharp-source obstruction and the two-anchor map removes the extensive core mismatch (1). A proof of the final upper joining inequality still requires the stated buffer electric estimate. It is not being inferred merely from the kinematic channel or from the free source-encoding energy.
