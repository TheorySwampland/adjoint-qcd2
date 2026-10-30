# Holonomy sewing and the combined color source

Date: 2026-10-29. Status: exact finite-regulator algebra for a norm-preserving color-environment sewing channel, an explicit two-collar color transport, and cancellation of every sharp boundary-electric term in its genuine source generator. The resulting source is a sum of smooth electric averages and mixed collar currents. This supplies the missing endpoint identity for a Casimir estimate. A complete target electric-energy comparison and a controlled continuum implementation of source transfer are still required before asserting thermodynamic subadditivity.

The subsequent [two-anchor construction](two-anchor-sewing.md) retains both endpoint group actions and preserves both long electric cores. It is the preferred continuation: screening only the single global source here can change the electric energy over an entire second core, as its pure-gauge test shows.

## Haar sewing and sector

Work with the exactly blocked coarse Wilson description. Its sector label is the revised label $k$; each coarse cell has a complex adjoint fermion and trivial global gauge-center action. This avoids reintroducing the fine-site shift $s_N$ during sewing. The [all-rank comparison](all-rank-ordering.md) identifies its fixed-circle sector differences with the original regulator in the continuum limit.

Let $U,V\in G=\mathrm{SU}(N)$ be the two source tree holonomies. Their wavefunctions obey

$$
F_i(gXg^{-1})=\mathcal R_i(g)F_i(X),
\qquad F_i(zX)=\zeta^kF_i(X).
\tag{1}
$$

Haar invariance makes the change of variables $W=UV$, $V=V$ unitary:

$$
\boxed{\quad
G(W,V)=F_1(WV^{-1})\otimes F_2(V).
\quad}
\tag{2}
$$

It satisfies

$$
G(gWg^{-1},gVg^{-1})
=(\mathcal R_1(g)\otimes\mathcal R_2(g))G(W,V),
\tag{3}
$$

and, for equal source sectors,

$$
G(zW,V)=\zeta^kG(W,V),\qquad G(W,zV)=G(W,V).
\tag{4}
$$

There is no matching-representation projection or normalization loss in (2). The full relative holonomy is retained as an environment coordinate.

## The sign of the environment action

Use the input differential convention and put

$$
C_V^A=L_V^A-R_V^A.
$$

The representation on relative-holonomy wavefunctions is the pullback

$$
(\mathsf C(g)f)(V)=f(g^{-1}Vg).
$$

For $g=e^{itT^A}$, this is $e^{-itC_V^A}$, whereas the fermion fiber representation in (1) is $e^{itQ^A}$. Thus, when $G$ is regarded as a function of $W$ valued in $\mathcal F_1\otimes\mathcal F_2\otimes L^2(V)$, its target Gauss law is

$$
(L_W-R_W)G=(Q_1+Q_2-C_V)G.
\tag{5}
$$

After a CAR splitting into target and complementary fermions, the genuine color source is therefore

$$
\boxed{\quad J_{\mathrm{env}}^A=Q_\perp^A-C_V^A.\quad}
\tag{6}
$$

Equivalently, define the conjugation representation's generator as $J_V=-C_V$ and write $J_{\mathrm{env}}=Q_\perp+J_V$. The sign in (6) is essential for the endpoint cancellation below.

## Transfer before tracing

The environment is

$$
\mathcal H_{\mathrm{env}}=L^2(G)_{\mathrm{center}\,0}\otimes\mathcal F_\perp,
\qquad
\mathcal R_{\mathrm{env}}(g)=\mathsf C(g)\otimes\mathcal R_\perp(g).
\tag{7}
$$

It has a genuine compact-group decomposition

$$
\mathcal H_{\mathrm{env}}\simeq\bigoplus_R V_R\otimes\mathcal M_R.
\tag{8}
$$

Every $R$ has N-ality zero, and $\mathcal M_R$ is gauge singlet. On each summand, $J_{\mathrm{env}}^2=C_2(R)I$. If no CAR complement is used, (8) is the conjugation decomposition of $L^2(G)$ alone; in Peter–Weyl variables its multiplicity is

$$
\mathcal M_R=\bigoplus_{p(\lambda)=0}
\operatorname{Hom}_G(V_R,V_\lambda\otimes V_\lambda^*).
$$

Write the sewn wavefunction coefficients as $\psi_{R,\mu}(W)\in\mathcal F_{\mathrm{target}}\otimes V_R$. They obey target equivariance with the extra $V_R$ factor. If

$$
I_R:\mathcal F_{\mathrm{target}}\otimes V_R
\longrightarrow\mathcal F_{\mathrm{target+buffer}}
\tag{9}
$$

is a gauge-equivariant isometry, then

$$
\boxed{\quad
\rho_{\mathrm{out}}=\sum_{R,\mu}
|I_R\psi_{R,\mu}\rangle\langle I_R\psi_{R,\mu}|,
\qquad \operatorname{Tr}\rho_{\mathrm{out}}=1
\quad}
\tag{10}
$$

is supported in the actual target Gauss-law kernel and retains flux $k$. The proof uses the unitary map (2), the orthogonal decomposition (8), and the isometry (9). Only singlet multiplicity is traced.

Tracing a color environment before transferring $V_R$ would generally produce a density commuting with gauge transformations but having support in charged subspaces. Equation (10) avoids that error. The [fresh-buffer](screening-buffer.md) and [occupied-buffer](occupied-buffer.md) constructions supply free-CAR source-transfer isometries with their stated energy and locality qualifications.

At a finite spatial cutoff, a finite fermion buffer cannot encode every unbounded $R$ in (8). A continuum Fock buffer permits the full direct-sum map, but a controlled finite-cutoff approximation and finite-energy statement require a genuine source moment and representation-tail control. The norm identity alone does not supply those estimates.

## Exact two-collar color transport

Use the two source arcs, overlap collars, and complementary short circle of [car-sewing.md](car-sewing.md). The source tree connections are identities except for their cut links $U,V$. In the first collar, the profile $\theta$ increases from $0$ to $\pi/2$; in the second it again increases from $0$ to $\pi/2$, with the source roles reversed. Put $c=\cos\theta$, $s=\sin\theta$, and write adjoint matrices as $\operatorname{Ad}U$, etc.

Choose the field transformation in the first collar to be

$$
\begin{pmatrix}\psi_T\\ \psi_\perp\end{pmatrix}
=M_A\begin{pmatrix}\psi_1\\\psi_2\end{pmatrix},
\qquad
M_A=
\begin{pmatrix}
cI&s\,\operatorname{Ad}W\\
-sI&c\,\operatorname{Ad}W
\end{pmatrix}.
\tag{11}
$$

In the second collar choose

$$
M_B=
\begin{pmatrix}
sI&cI\\
-c\,\operatorname{Ad}U&s\,\operatorname{Ad}U
\end{pmatrix}.
\tag{12}
$$

Both are exactly orthogonal. They can be written $M_A=O_\theta\operatorname{diag}(I,\operatorname{Ad}W)$ and $M_B=\operatorname{diag}(I,\operatorname{Ad}U)O_{\pi/2-\theta}$, where $O_\phi=\left(\begin{smallmatrix}\cos\phi&\sin\phi\\-\sin\phi&\cos\phi\end{smallmatrix}\right)$.

The target core belonging to source 1 has its original frame. In the other core, its frame is $\operatorname{Ad}W$ on the side of the first collar and the identity on the side of the second. Place the target tree cut between these pieces. Its link is exactly $W$.

The complementary field at the two sides of the source-1 cut is $-\psi_1$ and $-\operatorname{Ad}U\psi_1$. Its transformed cut link is therefore

$$
U\,U^{-1}=1.
$$

At the source-2 cut its frames are $\operatorname{Ad}U$ and $\operatorname{Ad}W$, so that cut link becomes

$$
U V W^{-1}=1.
\tag{13}
$$

Thus the complementary short fermion circle has identity links at both inherited cuts. No antiperiodic sign is inserted: the two minus signs at the source-1 identification cancel, as in the scalar CAR construction.

All matrices in (11)–(12) depend on holonomies only through their adjoint action. Coarse-cell lifts therefore preserve (4), with no additional center phase. The construction uses group products and inverse group elements; no logarithm chart is needed for these endpoint identities.

## Fermion energy identity

Within either collar the holonomies in (11)–(12) are constant parameters. For adjacent sites, $M_j^TM_{j+1}$ has diagonal copy blocks $\cos(\theta_{j+1}-\theta_j)I$; its other blocks are cross-copy bilinears, with bounded adjoint transport. The source cut links and target link agree exactly by (13).

For a product source state even under each copy's parity, all cross-copy bilinear expectations vanish. The exact finite-CAR estimate therefore gives

$$
\left|\left\langle
\mathcal U_M(H^F_T(W)+H^F_\perp(1))\mathcal U_M^{-1}
-\bigl(H^F_{L_1}(U)+H^F_{L_2}(V)\bigr)
\right\rangle\right|
\leq C_N(1+|m|a)\sum_{\text{collar}}\int|\theta'|^2.
\tag{14}
$$

Here the implementation convention may equivalently be reversed along with the displayed conjugations. The right side is $O_N(\ell^{-1})$. The statement is uniform in the two holonomies, not restricted to initially aligned color backgrounds. The common scalar density cancels because target and environment lengths sum to the two input lengths.

This proves the fermion part of the sewing comparison. The electric form changes under the holonomy-dependent matrices and still requires its own analysis.

## Pullback of the source generator

The raw relative derivative has a simple exact expression. At fixed $W$, let $V\mapsto e^{itT}Ve^{-itT}$. Then

$$
U=WV^{-1}\mapsto Ue^{it\operatorname{Ad}(V)T}e^{-itT}.
$$

Define

$$
B=(\operatorname{Ad}V-1)T,
\qquad A_0=\operatorname{Ad}(U^{-1})T-B.
\tag{15}
$$

On the original physical inputs,

$$
C_V(T)=Q_{2,\mathrm{tot}}(T)+R_1(B).
\tag{16}
$$

The derivative of the CAR completion must also be retained. The first matrix $M_A$ is independent of $V$ at fixed $W$. For the second,

$$
(\partial_t M_B)M_B^{-1}
=i\,P_\perp\,\operatorname{ad}(\operatorname{Ad}U\,B),
\tag{17}
$$

in one-particle generator notation. Its Fock lift supplies the corresponding complementary color-charge connection. With the convention $\Gamma(M)^\dagger\chi\Gamma(M)=M\chi$, the pullback of (6) has the collar current coefficient $M_A^TP_\perp T M_A$ in the first collar and

$$
M_B^TP_\perp\bigl(T-\operatorname{Ad}U\,B\bigr)M_B
\tag{18}
$$

in the second, together with $-C_V$. The sign in (18) follows from the minus derivative in (6).

Expanding these quadratic currents yields

$$
J_{\mathrm{env}}(T)
=-R_1(B)+Q_1(f_1)+Q_2(f_2)+J_{\mathrm{mixed}}(T).
\tag{19}
$$

Here $Q_i(f_i)$ is a spatially weighted charge in the fixed tree frame. The profiles have the following exact values:

* For source 1, $f_1=s^2T$ in its end collar, $f_1=c^2A_0$ in its start collar, and zero in its core.
* For source 2, first form $f_{2,\mathrm{loc}}=c^2\operatorname{Ad}(W^{-1})T$ in its start collar and $f_{2,\mathrm{loc}}=s^2A_0$ in its end collar, with zero in its core. Then $f_2=f_{2,\mathrm{loc}}-T$.

In particular,

$$
\begin{array}{c|cc}
 & x=0 & x=L_i\\ \hline
f_1 & A_0 & T\\
f_2 & \operatorname{Ad}(W^{-1})T-T
& \operatorname{Ad}(U^{-1})T-\operatorname{Ad}V\,T .
\end{array}
\tag{20}
$$

The mixed term is supported only in the collars, has coefficient proportional to $cs$, and vanishes smoothly at all collar ends. In the first collar it is the cross-copy color current with the $W$ transport and generator $T$; in the second it is the corresponding current with generator $A_0$. Both color coefficients have a uniform norm bound on compact $G\times G$.

## Exact cancellation by Gauss law

For a source circle with tree holonomy $X$, transported internal electric fields satisfy $E_j-E_{j-1}=Q_j$. The two boundary fields are $R_X$ and $L_X$, with

$$
L_X(T)=R_X(\operatorname{Ad}(X^{-1})T).
$$

Discrete summation by parts therefore gives, with a consistent left multiplication order for the coefficient matrices,

$$
Q(f)
=R_X\bigl(\operatorname{Ad}(X^{-1})f(L)-f(0)\bigr)
-\sum_{\text{internal }j} E_j(\Delta f_j).
\tag{21}
$$

This is an exact finite Gauss-law identity, not a continuum integration-by-parts approximation. Coefficients depending on $U,V$ are kept to the left of the electric derivative. No derivative of such a coefficient is silently discarded.

For source 1, equations (15) and (20) give

$$
\operatorname{Ad}(U^{-1})f_1(L_1)-f_1(0)
=\operatorname{Ad}(U^{-1})T-A_0=B.
$$

Its boundary term is precisely $R_1(B)$ and cancels the explicit first term of (19). For source 2,

$$
\begin{aligned}
\operatorname{Ad}(V^{-1})f_2(L_2)-f_2(0)
&=\operatorname{Ad}(V^{-1}U^{-1})T-T\\
&\quad-\operatorname{Ad}(W^{-1})T+T=0.
\end{aligned}
$$

Thus the genuine source generator has the globally valid identity

$$
\boxed{\quad
J_{\mathrm{env}}(T)
=-\sum_j E_{1,j}(\Delta f_{1,j})
-\sum_j E_{2,j}(\Delta f_{2,j})
+J_{\mathrm{mixed}}(T).
\quad}
\tag{22}
$$

Every difference $\Delta f_i$ is supported in a fixed physical collar and is a bounded holonomy-dependent color matrix times the discrete derivative of $s^2$ or $c^2$. Its total variation is bounded independently of the cutoff and the circumference. There is no remaining sharp anchor field, no inverse Weyl-wall denominator, and no logarithm-chart transition in (22).

The full operator in (22) remains a true compact-group generator because it was derived from (6). Individual electric averages need not satisfy a Lie algebra; assigning a representation Casimir to them separately would still be incorrect. The actual Casimir to estimate is the square of the entire sum.

## What the source identity now permits

Equation (22) reduces the source-Casimir estimate to two physical bounds:

* A raw norm bound for smooth electric averages over a fixed physical collar, including holonomy-dependent bounded color coefficients kept on the left.
* A raw norm bound for mixed-copy currents with smooth coefficients vanishing at collar endpoints.

The first belongs to the mean-electric/anchor calculation. The second uses the massive local-current estimates and translation or seam averaging, with the full conditional state dependence retained. If those bounds are uniform on the product ground states used in the variational comparison, (22) gives a uniform expectation of the genuine $C_2(R)$ in (8). The source-transfer estimates can then be applied to that actual representation distribution.

A global energy bound alone does not automatically establish either localized norm bound after conditioning on holonomy. The passage from a circle ground state to the required averaged collar state must be specified. Equation (22) removes the previous algebraic ambiguity; it does not replace the analytic state estimate.

## Why the raw source was insufficient

Without the CAR complement and its connection, the source is only $-C_V$. In a positive-mass tree-gauge vacuum, the total color charge in (16) becomes a current smeared by a function whose two endpoint values differ by $\operatorname{Ad}(V^{\pm1})T-T$. Its Fourier coefficient is $O(1/n)$ with a nonzero jump coefficient. The ultraviolet current contraction grows as $|n|$, giving

$$
\|Q_{2,\mathrm{tot}}(T)\Omega_m^{\mathrm{tree}}(V)\|^2
=c_N\|\operatorname{Ad}V\,T-T\|^2\log(\text{cutoff})+O(1),
\qquad c_N>0.
\tag{23}
$$

For product free-vacuum sections, the charge expectation is zero, so this term cannot cancel against the first-copy derivative in (16) by an expectation cross term. Such sections have finite renormalized energies but an unbounded raw source moment at generic holonomy.

The complement in (6) is therefore material. Its connection and endpoint transports produce the cancellations in (21)–(22). Merely changing the notation of the raw Haar map to a massive frame would preserve the divergent Casimir rather than prove (22).

There is also a separate free-fermion issue with sharp concatenation: the joined polarization has a cross-seam $1/(x-y)$ kernel while the product polarization has a zero cross-copy block. The integral $\int_0^\ell du\int_0^\ell dv\,(u+v)^{-2}$ diverges. The smooth CAR inclusion in car-sewing.md removes that defect because its singular coefficient is $\chi_1(x)\chi_1(y)+\chi_2(x)\chi_2(y)=1-O((x-y)^2)$. A continuous color loop alone would not remove it.

## Remaining thermodynamic requirement

The sewing route now has explicit norm, sector, color, and endpoint formulas. In particular, it avoids both an uncontrolled crossed-projection probability and a falsely smoothed source Casimir. The fermion energy comparison (14) and the source identity (22) are exact finite-cutoff statements.

A proof of the desired upper joining inequality still needs the analytic source bound on the actual ground-state family, the continuum implementation and representation-tail control of source transfer, and a comparison of the full target electric form after that transfer. The last issue includes the relative-holonomy multiplicity degrees of freedom; transferring their color representation does not by itself prove that discarding the remaining multiplicity cannot increase the target electric energy.

A fixed added buffer length is sufficient for the thermodynamic argument. Once a common local scalar convention gives $E_k(L_1+L_2+b)\leq E_k(L_1)+E_k(L_2)+C$ for fixed $b,C$, the shifted-length subadditivity argument in car-sewing.md applies. The present record supplies the geometric and charge identities needed for that bound, but does not yet assert it.
