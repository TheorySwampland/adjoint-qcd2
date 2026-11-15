# Odd-flux cofactor and the bulk mass response

Date: 2026-11-01; flux and matching scope updated 2026-11-15. Status: an inverse-free reduction for every even $N$, awaiting later independent review. The linear positive-mass cofactor in an odd center-flux bundle is a sum of squared chiral Pfaffian minors, including for a nonnegative local mass profile. Its canonical trace constructs an explicit positive tangent trial. The subsequent [canonical primitive-cofactor theorem](canonical-primitive-cofactor.md) now supplies the closed-torus parity-changing sewing, original Ramond mass normalization, and finite inserted integrals at arbitrary fixed area. A uniform local cap comparison in **primitive flux** would therefore prove $\beta_0<0$ by adding local cofactors, without independence of vortex containers or exchanging the mass derivative with a thermodynamic limit. That uniform comparison remains open; finite-volume strict positivity gives no nonzero bulk bound.

The subsequent [torus kernel theorem](torus-kernel-multiplicity.md) restricts the usable flux: if $d=\gcd(N,b)$ and $N/d$ is even, every smooth connection with nontrivial torus spin has at least $d$ zero-mode doublets. Thus for even $N$ and nonprimitive odd $b$, every linear cofactor below is identically zero. The [canonical Clifford selection rule](center-mass-selection.md) independently gives the corresponding trace zero. The minor identity remains valid in these components, but a strictly positive comparison such as (20), (22), or (25) is impossible there. The choice $b=1$ remains available at every even rank and is used for the strict background construction below.

The later [sphere cap theorem](sphere-cap-selection.md) also restricts the *boundary test space*: for $N>2$, the ordinary cap and the once-inserted flux cap occupy different affine current modules. Thus (25) cannot hold on the whole boundary Hilbert space or a test space containing the ordinary vacuum cap. The viable target is (22), or a comparison paired only with the actual torus exterior cone. The [conditional Gaussian theorem](conditional-cap-positivity.md), combined with canonical integrability, now gives a finite strictly positive cap ratio almost surely under the ordinary fermion-weighted exterior law. The [free-exterior estimate](free-exterior-cap-decay.md) excludes a pointwise all-exterior constant at higher even rank. A lower bound on a set of uniformly positive probability remains viable and unproved.

## The positive local cofactor

Use the real adjoint Majorana structure in [massless-pfaffian-orientation.md](massless-pfaffian-orientation.md):

$$
D^*=-D,\qquad J^*=-J,\qquad J^2=-1,\qquad DJ=-JD.
\tag{1}
$$

In $J$-complex coordinates, $Dz=B\overline z$ with $B^{\mathsf T}=-B$. For an even rank and an odd PSU($N$) center flux, any torus spin structure with at least one antiperiodic cycle has odd mod-two index. Thus an invariant low spectral window has odd complex dimension $n=2r+1$. This is the setting of [Cherman–Jacobson–Tanizaki–Ünsal, Theorem 2](https://arxiv.org/html/1908.09858v3#S4.SS3); the nonzero-spectrum orientation is the one already fixed in the companion note.

Define the complex Pfaffian-minor vector

$$
v_i=(-1)^{i+1}\operatorname{Pf}(B_{\widehat i}),
\qquad h=\overline v,
\tag{2}
$$

where $B_{\widehat i}$ deletes row and column $i$. Let $W\geq0$ be a complex-linear Hermitian mass profile. In the positive-mass real pencil $K(m)=D-mJW$, the exact finite-dimensional identity is

$$
\boxed{\displaystyle
C_D(W):=\left.\frac{d}{dm}\operatorname{Pf}_{J}(D-mJW)\right|_{m=0}
=h^\dagger Wh\geq0.
}
\tag{3}
$$

Here the sign of the real pencil fixes the positive coefficient convention. Passing to another Majorana convention changes a fixed component phase; its matching to the canonical center trace is retained explicitly below. In particular, a phase between ordinary and twisted bundles is not inferred from ordinary massless positivity.

To prove (3), apply skew-unitary congruence to $B$. If its complex kernel is one dimensional, the nonzero part consists of $2\times2$ skew blocks. Only the mass entry on the remaining complex line contributes at first order. Its coefficient is the product of the squared block parameters times the quadratic form of $W$ on that line. The cofactor vector (2) has exactly this squared norm and spans the real-operator kernel in $J$-complex coordinates. If the complex kernel has dimension at least three, all $(n-1)$-dimensional Pfaffian minors vanish, and no linear term is possible. Both sides are polynomials in the matrix entries, so the identity also holds at every rank drop.

For $W=I$,

$$
\boxed{\displaystyle
C_D(1)=\sum_i\left|\operatorname{Pf}(B_{\widehat i})\right|^2.
}
\tag{4}
$$

If the complex kernel is one dimensional and $u$ is its normalized $J$-complex zero mode, the local scalar profile $w\geq0$ gives

$$
C_D(w)=C_D(1)\langle u,wu\rangle,
\qquad \|u\|=1.
\tag{5}
$$

Equivalently, the local cofactor density is the total cofactor times one half of the real kernel-projector density. It is nonnegative and integrates to $C_D(1)$. This is a special property of the scalar mass insertion. General zero-mode-saturating source minors need not have a sign.

A positive real local renormalization factor preserves (3). Its mass derivative contributes nothing at $m=0$, since the odd-flux uninserted Pfaffian vanishes there. A common scalar subtraction consequently cannot create or remove the linear cofactor. The rough inserted limit and physical mass normalization are now supplied by [odd-cofactor-variation.md](odd-cofactor-variation.md) and [canonical-primitive-cofactor.md](canonical-primitive-cofactor.md); they do not follow from ordinary uninserted convergence alone.

## Finite-volume strictness at every even rank

There is an all-rank background with exactly the protected zero mode. Choose clock and shift holonomies $P,Q\in\mathrm{SU}(N)$, with determinant-correcting central phases, satisfying

$$
PQ=\zeta QP,\qquad \zeta=e^{2\pi i/N}.
\tag{6}
$$

Their adjoint actions commute, so they define a flat PSU($N$) connection of flux one. In the complexified adjoint color space, the basis $T_{a,b}=P^aQ^b$, excluding $(a,b)=(0,0)$, has adjoint holonomy eigenvalues

$$
\operatorname{Ad}P:\ \zeta^b,
\qquad
\operatorname{Ad}Q:\ \zeta^{-a}.
\tag{7}
$$

For NSNS spin, a zero momentum requires both eigenvalues to be $-1$. At every even $N$, the unique color label is $(a,b)=(N/2,N/2)$. Its complex line is stable under adjoint conjugation and is the complexification of one real color line. The two real spin components therefore give exactly one $J$-complex zero mode. With periodic spatial and antiperiodic temporal spin, the same argument uses $(a,b)=(N/2,0)$, after assigning the spatial cycle to $P$. All other modes have nonzero momentum.

Hence (4) is strictly positive at this smooth flat connection, and remains positive in a sufficiently small smooth neighborhood. This is a smooth strictness witness. The later conditional Gaussian and canonical replica theorems supply the stronger almost-sure positivity and all-area finite integrals; those conclusions are not inferred from this background alone.

The normalized zero mode at the flat connection has constant density $1/\mathcal A$, where $\mathcal A$ is the torus area. Consequently a fixed disk captures only its area fraction in (5). A nonzero cofactor and zero classical curvature cost do not supply a lower bound for its density as the torus grows. Index information controls the parity of the kernel, not the extensive normalization of the inserted gauge integral.

## The canonical positive-state bridge

This part is an exact Hamiltonian identity before any Euclidean identification. Let $T$ denote inverse temperature and let $L$ denote circumference. Include both fermion parities. Write

$$
Z_{\rm u}(T,L;m)=\operatorname{Tr}e^{-TH_L(m)},
\qquad
\rho_{T,L}=\frac{e^{-TH_L(0)}}{Z_{\rm u}(T,L;0)},
\qquad
V_L=\left.\partial_mH_L(m)\right|_{0}
\tag{8}
$$

in the inherited centered mass convention. At the stipulated regulator $V_L$ is the actual staggered hopping derivative, not an unproved additive Euclidean mass insertion. Its continuum use below is through the inherited physical-source limit.

Let $U_b$ be the bare center unitary for flux $b$. If $\mathsf C$ denotes the revised-sector unitary, then

$$
U_b=\zeta^{s_Nb}\mathsf C^b;
\tag{9}
$$

for even $N$ and odd $b$, the prefactor is $-1$. Retain a further fixed matching phase $\epsilon_b$, if required by the supplied spin and Pfaffian sewing, and put

$$
\mathcal Z_b(T,L;m)
=\epsilon_b\operatorname{Tr}(U_be^{-TH_L(m)}),
\qquad
R_b=\operatorname{Re}(\epsilon_bU_b).
\tag{10}
$$

Thus $R_b=R_b^*$, $\|R_b\|\leq1$, and $R_b$ commutes with $H_L(m)$ and the sector projectors. Suppose the odd-flux massless identity and the centered chiral identity hold:

$$
\mathcal Z_b(T,L;0)=0,
\qquad
\operatorname{Tr}(\rho_{T,L}V_L)=0.
\tag{11}
$$

For the stipulated periodic spatial fermions, the first identity already follows from the accepted canonical Ramond factorization. Namely, [ramond-current-factor.md](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md) gives $H_L(0)=H_{\mathrm{cur},L}\otimes I$ and $U=U_{\mathrm{cur}}\otimes W$, with

$$
\operatorname{Tr}_{\mathcal M}W^b
=\prod_{j=1}^{N-1}(1+e^{2\pi ibj/N})=0
\qquad(N\text{ even},\ b\text{ odd}).
\tag{11a}
$$

The factor $j=N/2$ vanishes. Consequently $\operatorname{Tr}(R_b F(H_L(0)))=0$ for every trace-class spectral function for which the displayed product is defined. This is stronger than the partition identity and requires no Euclidean matching. The second identity in (11) uses the full parity/sector trace and the chiral mass-sign transformation. The separate canonical-primitive-cofactor.md theorem now matches the positive integral to (12), fixing $\epsilon_b=-1$ for primitive flux in the stated Ramond/NS convention.

Assume that the matched derivative

$$
\mathcal C_b(T,L)
:=\left.\partial_m\mathcal Z_b(T,L;m)\right|_0
\tag{12}
$$

is real and nonnegative, as supplied by the cofactor integral when that representation is available. Cyclic Duhamel differentiation gives

$$
\operatorname{Tr}(R_bV_L\rho_{T,L})
=-\frac{\mathcal C_b(T,L)}{T Z_{\rm u}(T,L;0)}.
\tag{13}
$$

Now define the actual physical density matrix

$$
\boxed{\displaystyle
\rho_{b,T,L}=(1+R_b)\rho_{T,L}.
}
\tag{14}
$$

It is positive, since the two factors commute and $1+R_b\geq0$. Equation (11) makes its trace exactly one. Its centered mass density is exactly

$$
\boxed{\displaystyle
\frac1L\operatorname{Tr}(V_L\rho_{b,T,L})
=-\frac{\mathcal C_b(T,L)}{TL\,Z_{\rm u}(T,L;0)}.
}
\tag{15}
$$

Moreover, (11a) shows that (14) preserves the entire massless energy distribution. In particular, for $h_L=H_L(0)-E_*(L)$,

$$
\boxed{\displaystyle
\operatorname{Tr}(h_L\rho_{b,T,L})
=\operatorname{Tr}(h_L\rho_{T,L}).
}
\tag{16}
$$

The coarser inequality with factor two would follow from positivity alone, but is unnecessary for this actual even-rank canonical trace.

Thus every cofinal zero-temperature sequence for which the ordinary Gibbs states have vanishing excess energy density gives a tangent sequence through (14). One can first take the fixed-circle zero-temperature limit, or choose $T=T(L)$ large enough for the same excess-density condition. The physical continuum limit and mass-source identification precede these limits. No derivative at positive mass has been passed through a volume limit.

The inherited tangent theorem and sector ordering identify $\beta_0$ as the least centered response over the union of the sector tangent faces. They apply to the sector mixture (14), by its finite central decomposition. Therefore

$$
\boxed{\displaystyle
\liminf_{L\to\infty}
\frac{\mathcal C_b(T(L),L)}{g\,T(L)L\,Z_{\rm u}(T(L),L;0)}
\geq c>0
\quad\Longrightarrow\quad
\beta_0\leq-cg<0.
}
\tag{17}
$$

This is stronger than a formal pressure-derivative criterion: (14) explicitly realizes its negative response as a positive massless tangent trial. It also avoids an inverse Pfaffian or a signed trial density. It does not establish a strict separation of all electric-sector responses or the sine profile.

## An additive local comparison

Fix a primitive odd flux $b$. The matched Euclidean representation on the physical Ramond/NS torus is now supplied by canonical-primitive-cofactor.md, with common local subtraction and relative topological normalization. In (18), use $d\mu_0,d\mu_b$ for its **unnormalized** positive gauge references, including their exact gauge-sector normalization and common deterministic canonical conversion. If normalized probability measures are used instead, the factors $\lambda Z_{0,T}^{\rm rad}$ and $\lambda Z_{b,T}^{\rm rad}$ in that theorem must remain explicit. The fermions are retained in the following weights, rather than silently absorbed into a new Markov law:

$$
Z_{\rm u}(0)=\int W_0(A)\,d\mu_0(A),
\qquad
\mathcal C_b=\int C_A(1)\,d\mu_b(A).
\tag{18}
$$

For disjoint fixed-physical-size disks, or smooth nonnegative profiles with $\sum_jw_j\leq1$, (3) gives

$$
\boxed{\displaystyle
\mathcal C_b\geq\sum_j\mathcal C_b(w_j),
\qquad
\mathcal C_b(w)=\int C_A(w)\,d\mu_b(A).
}
\tag{19}
$$

Every term belongs to the same flux-$b$ bundle ensemble. Moving a chosen clutching disk uses a genuine bundle identification; it does not insert multiple fluxes into one configuration.

Take a disk area $a_0\asymp_Ng^{-2}$ and a fixed profile $w_D$ supported inside it. A sufficient fixed-scale estimate is

$$
\boxed{\displaystyle
\mathcal C_b(w_D)\geq\frac{c_N}{g}\,Z_{\rm u}(0),
\qquad c_N>0,
}
\tag{20}
$$

uniformly in exterior size, for every translated admissible disk. Since the number of disjoint disks is bounded below by a positive constant times $g^2TL$, summing (20) in (19) proves the hypothesis of (17), with a changed positive constant.

No product of partition functions, independence of interiors, or center-character contraction is used in this step. This differs from the [vortex area-law criterion](../../adjoint-qcd2-sine-law-2/work/vortex-source.md), where a product estimate was essential. Here the local cofactor is a positive additive source.

Translation invariance alone does not prove (20). It merely identifies a local cofactor integral as its area fraction of $\mathcal C_b$. Likewise, translating one finite-cost vortex construction can count the same configurations repeatedly. The nontrivial content must come from a comparison of the local inserted weight with the ordinary partition, with the exterior retained.

## The exterior-conditioned theorem that is missing

Remove the disk and retain its actual collar data $\eta$. A flux-$b$ bundle and the ordinary bundle can be compared on this common punctured exterior, while their disk clutching data differ. Disintegrate the positive gauge reference measures before integrating the fermions. Define

$$
F_0(\eta)
=\int_{\text{ordinary cap}}W_0(A_{\rm cap},\eta)\,d\mu_0^\eta,
$$

$$
F_b^D(\eta)
=\int_{\text{flux-}b\text{ cap}}C_{(A_{\rm cap},\eta)}(w_D)\,d\mu_b^\eta.
\tag{21}
$$

All full-operator exterior dependence remains in these integrands. With the matched common-exterior disintegration and relative normalizations retained, the sufficient conditional statement is

$$
\boxed{\displaystyle
F_b^D(\eta)\geq\frac{c_N}{g}F_0(\eta).
}
\tag{22}
$$

It suffices for (22) to hold on a set carrying a uniformly positive fraction $p_N$ of the ordinary fermion-weighted exterior measure; (3) lets one discard its complement and replaces $c_N$ by $p_Nc_N$. Pure Yang–Mills probability of that set does not establish its probability after the ordinary Pfaffian reweighting.

The new matching fixes these conditional normalizations explicitly. With a common unnormalized exterior reference, the measures $d\mu_b^\eta$ in (21) include the disk heat-kernel factor. In terms of normalized disk bridges, the two conditional weights are proportional to

$$
K_{g^2a_0}(H_\eta)\,\mathbb E_0^\eta W_0,
\qquad
K_{g^2a_0}(\zeta^bH_\eta)\,\mathbb E_b^\eta C_A(w_D),
\tag{22a}
$$

with the same common exterior factor; the opposite boundary convention inverts the holonomies. The ratio of these two heat-kernel factors is bounded above and below by positive constants on the compact group at the fixed cap area. Thus the almost-sure positivity and the positive-probability-set criterion are equivalent in the normalized-bridge convention of conditional-cap-positivity.md and the matched convention of (21). No component-dependent constant is freely adjusted.

There is a concrete inverse-free boundary formulation of (22). Suppose parity-changing chiral determinant-line sewing has been established in a common boundary space. For an exterior chiral amplitude $e$, an ordinary cap amplitude $a_0$, and the flux-$b$ cap amplitudes $a_{b,j}$ with one chiral insertion in the profile $w_D$, Pfaffian Laplace expansion gives

$$
W_0=|\langle e,a_0\rangle|^2,
\qquad
C_b(w_D)=\sum_j|\langle e,a_{b,j}\rangle|^2.
\tag{23}
$$

After cap integration set

$$
Q_0(\eta)=\int|a_0\rangle\langle a_0|\,d\mu_0^\eta,
\qquad
Q_b^D(\eta)=\int\sum_j|a_{b,j}\rangle\langle a_{b,j}|\,d\mu_b^\eta.
\tag{24}
$$

A sufficient local operator estimate is

$$
\boxed{\displaystyle
Q_b^D(\eta)\geq\frac{c_N}{g}Q_0(\eta)
}
\tag{25}
$$

on the actual exterior-accessible space, uniformly in the continuum cutoff and exterior volume. More minimally, it need only hold when paired with the cone of actual exterior Grams. Equation (23) retains all boundary fermion minors and has no Schur-complement inverse.

A constructive way to prove (25) would be a cap transport whose measure has lower Jacobian-density bound $q_N>0$, together with

$$
a_0=\sum_jr_j a_{b,j},
\qquad
\sum_j|r_j|^2\leq R_N,
\tag{26}
$$

uniformly along that transport and in the retained collar data. Cauchy–Schwarz then gives $Q_b^D\geq(q_N/R_N)Q_0$. The required physical scaling is $q_N/R_N\gtrsim_Ng^{-1}$. Bounded gauge-action cost can contribute to the measure comparison $q_N$; it supplies neither the spanning identity nor the uniform coefficient bound in (26).

The sewing qualification is essential. The odd-dimensional spectral-minor identity (3) cannot simply be identified with a cap vector from a fixed even-dimensional local lattice cutoff. A local cutoff preserving the same $J$-anticommutation and unchanged complex dimension cannot represent both mod-two parities. The parity change and relative Pfaffian line must be built into the sewing, or obtained by matched convergence from the stipulated regulator.

Even after this interface is supplied, positivity of both operators in (24) does not imply (25). At finite boundary dimension, one needs at least $\ker Q_b^D\subseteq\ker Q_0$ and a quantitative positive generalized-eigenvalue bound. Strict positivity at every finite cutoff could still have a comparison constant tending to zero as the boundary modes grow. The mod-two index gives a global zero mode, whereas (25) controls its inserted cap overlap against every relevant exterior amplitude. The massive local-resolvent estimates in [local-pfaffian-variation.md](../../adjoint-qcd2-sine-law-2/work/local-pfaffian-variation.md) do not supply this massless cofactor bound; their inverse constants deteriorate at zero mass and they vary within a fixed bundle.

The remaining target is the fixed-scale actual-exterior estimate (22), or a relative minor-Gram estimate (25) on a justified restricted exterior cone. The canonical closed-torus matching and almost-sure finite cap positivity are now supplied by the cited follow-up theorems. The full-boundary version is excluded at $N>2$, and free-exterior-cap-decay.md excludes a pointwise volume-uniform comparison in the natural smooth-exterior extension. What is still needed is a lower comparison on a set of uniformly positive ordinary fermion-weighted exterior probability. Once supplied, positivity and additivity complete the bulk-first mass-response argument through the explicit state (14). For odd $N$, the adjoint torus mod-two index is zero for these center twists, so this particular forced linear-cofactor mechanism does not apply.
