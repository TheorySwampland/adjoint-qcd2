# Spatial reflection positivity with antiperiodic fermions

Date: 2026-10-29. Status: an analytic reflection-positivity theorem for the actual finite staggered gauge Hamiltonian with antiperiodic spatial fermions, both fermion parities, the full Gauss projection, and a fixed revised flux sector. It is proved on the subsequence $M=4K$, sufficient for the inherited continuum limit. The proof uses a half-link enlargement and retains every electric representation. It gives a spatial partition-function Schwarz inequality and concavity of the antiperiodic continuum sector energy in circumference. It does not give a nonzero bulk mass coefficient by itself.

## Finite-regulator statement

Change only the wrap hopping sign of the input Hamiltonian to impose antiperiodic spatial fermions. Write $c_j^A=\sqrt2\chi_j^A$ and

$$
t_e=\frac{a^{-1}+m}{4},\qquad
t_o=\frac{a^{-1}-m}{4}.
$$

Take $M=4K$ and split the sites into $\Lambda_- =\{0,\ldots,2K-1\}$ and its reflected complement under $j\mapsto4K-1-j$. Both reflection seams are odd links. Let $\Theta$ be the anti-linear bond reflection, including reversal of gauge-link orientation. Let $A$ be an even gauge-invariant operator supported in one open half, preserving the sector. Then

$$
\boxed{\quad
\operatorname{Tr}_{\mathcal H_k}
\big[(\Theta A)A\,e^{-\beta H^{\mathrm{NS}}}\big]\geq0,
\qquad \beta>0.
\quad}
\tag{1}
$$

The theorem applies to every rank, spacing, and coupling in the continuum-relevant range $0\leq ma<1$. The same even-algebra proof also permits a common negative odd-seam hopping coefficient; that extension is not needed here. There is no fermion-parity projection.

This is ordinary reflection positivity on the even half-algebra. It is not pointwise positivity of the fermion functional at every gauge history, and it is not an assertion about periodic spatial fermions. The latter fails in the actual projected regulator as shown in reflection-thermodynamic.md.

## Half-link enlargement

At each reflection seam, orient the link from the left half to the right half and write

$$
U=v_-v_+^{-1}.
\tag{2}
$$

For the wrap seam this uses the inverse of the original oriented link. The map $f(U)\mapsto f(v_-v_+^{-1})$ is an isometry for normalized Haar measure. Its image is the subspace invariant under the auxiliary midpoint action

$$
(v_-,v_+)\mapsto(v_-h,v_+h).
$$

Put half the original electric coefficient on each half-link. On the midpoint-invariant subspace both half Casimirs equal the original Casimir, so their sum is exactly the original electric term. This enlargement introduces no physical degree of freedom after midpoint projection.

Reflect the two half-links into one another and complex conjugate wavefunctions. Define the bounded odd dressed fields

$$
a_-^A=(\operatorname{Ad}v_-^{-1})^{AB}c_-^B,
\qquad
a_+^A=(\operatorname{Ad}v_+^{-1})^{AB}c_+^B.
\tag{3}
$$

Their coefficients are real, so $\Theta a_-^A=a_+^A$. The within-half Hamiltonians, including the half-link electric terms, obey $H_+=\Theta H_-$.

At the first seam the hopping is $-it_o\sum_Aa_-^Aa_+^A$. At the wrap seam the antiperiodic sign first changes the original oriented hopping to $+it_o c_+\cdot\operatorname{Ad}(U)c_-$. Moving the left odd field first and using (2) changes it to the same $-it_o\sum_Aa_-^Aa_+^A$. Thus the enlarged Hamiltonian is

$$
\widetilde H=H_-+\Theta H_-
-it_o\sum_{b=1}^{2}\sum_A a_{-,b}^A\Theta(a_{-,b}^A).
\tag{4}
$$

The two seams have the same odd coupling sign. With periodic spatial fermions they have opposite signs, which is the obstruction in the earlier note.

## Positive boundary-word expansion

The common-sign condition is the Majorana even-algebra condition of [Jaffe–Pedrocchi, equation (III.8) and Theorem 3](https://arxiv.org/html/1305.1792v3#S3). Their algebraic proof extends to the present bosonic tensor factors because these commute with the Majoranas, the reflection exchanges the two bosonic halves, and the half traces factor. The following expansion makes that extension explicit.

Use the Duhamel expansion around $H_-+\Theta H_-$. A term with $n$ seam insertions has one odd field in each half per insertion. Moving every left field before every right field gives the sign $(-1)^{n(n-1)/2}$. The hopping expansion contributes $i^nt_o^n$. A trace with an even observable in each half vanishes for odd $n$, since each half trace is parity invariant. For $n=2r$,

$$
i^{2r}(-1)^{(2r)(2r-1)/2}=1.
\tag{5}
$$

The remaining coefficient is $t_o^{2r}\geq0$. The right-half trace is the complex conjugate of the left-half trace, including the reflected heat intervals and bosonic coefficients. Every term is therefore a positive weight times an absolute square. One may equivalently use the twisted reflection cone of [Jaffe–Janssens, Theorem 1.1](https://arxiv.org/html/1506.04197v2#S1); the odd twist is common to both seams, while (1) concerns its untwisted even part.

The electric half-Hamiltonians have trace-class heat kernels at each positive time. Their fermion-link perturbations and the crossing term are bounded at finite spacing and site count. Schatten Hölder bounds on the heat intervals justify the trace Duhamel expansion and its absolute convergence. Thus no electric representation cutoff is needed in this argument.

Consequently the unprojected enlarged Gibbs functional is reflection positive on every even half-operator for which the displayed trace is defined.

## Physical and sector projection

The remaining point is not automatic from positive gauge weights. The exact projection argument is given in [ns-projection.md](ns-projection.md).

The auxiliary midpoint projector is

$$
P_{\mathrm{mid},b}
=\int dh\,R_{-,b}(h)\Theta(R_{-,b}(h)),
\tag{6}
$$

with normalized Haar measure. Physical-site Gauss projectors occur in reflected pairs $P_-\Theta P_-$. To impose a flux on one seam, observe that

$$
D_r(v_-v_+^{-1})_{ij}
=\sum_aD_r(v_-)_{ia}\overline{D_r(v_+)_{ja}}.
$$

An original representation of N-ality $p$ therefore becomes half-link representations of N-alities $p$ and $-p$. Complex conjugation in $\Theta$ sends the first projector to the second. Hence $P_{p,-}\Theta(P_{p,-})$ imposes exactly the original flux on the midpoint-invariant subspace. It does not require $p=-p$.

Choose an odd seam, where the fine-link N-ality is the revised label $k$. All other link labels follow from the physical Gauss constraint and the onsite spinor center character. The complete physical-sector projection has the form

$$
P_{\mathrm{phys},k}
=\int dh_1dh_2\,C(h_1,h_2)\Theta(C(h_1,h_2)),
\tag{7}
$$

where $C=P_-P_{k,-}R_{-,1}(h_1)R_{-,2}(h_2)$ is an even left-half operator. The commuting projection factors reduce $\widetilde H$. For an even physical $A$, the projected trace is the Haar integral of the unprojected reflected pairing for $AC$. Equation (1) follows from the unprojected theorem. The half-link isometry identifies it with the trace of the stipulated untruncated gauge Hamiltonian with the antiperiodic wrap sign.

## Partition-function Schwarz inequality

The same positive boundary-word expansion also compares different half lengths. Take two half chains with respectively $2K_1$ and $2K_2$ fine sites at the same spacing, mass, and coupling. Both seam hopping coefficients are the same $t_o$, and the two midpoint Haar variables and seam-word labels form a common boundary index space. Each half contributes its own heat-trace amplitude $F_i(\gamma)$, including its physical Gauss and flux projector. Equation (5) gives a positive measure $d\nu(\gamma)$ such that

$$
Z^{\mathrm{NS}}_k(L_1+L_2)
=\int d\nu(\gamma)\,F_1(\gamma)\overline{F_2(\gamma)},
\qquad L_i=2aK_i.
\tag{8}
$$

The doubled-half norm is $Z^{\mathrm{NS}}_k(2L_i)$, with the same antiperiodic closing sign. Trace normalizations are kept in $F_i$; there is no length-dependent normalization omitted from (8). Cauchy–Schwarz gives

$$
\boxed{\quad
Z^{\mathrm{NS}}_k(\beta,L_1+L_2)^2
\leq Z^{\mathrm{NS}}_k(\beta,2L_1)
Z^{\mathrm{NS}}_k(\beta,2L_2).
\quad}
\tag{9}
$$

This is also the boundary-word form of the reflection bound in Jaffe–Pedrocchi, Proposition 8. Different half-chain sizes do not require identifying their whole Hilbert spaces; only the seam index space in (8) is shared.

A scalar subtraction equal to a common local density times circumference cancels exactly from (9). The antiperiodic fixed-circle convergence described in spin-structure.md and the heat-trace convergence argument of continuum-limit.md permit its continuum passage. First use compatible commensurate lengths; fixed-circle form continuity in $L>0$ then extends it to arbitrary positive lengths. Taking $\beta\to\infty$ gives

$$
E^{\mathrm{NS}}_k(L_1+L_2)
\geq\frac{E^{\mathrm{NS}}_k(2L_1)+E^{\mathrm{NS}}_k(2L_2)}2.
\tag{10}
$$

Thus the locally subtracted antiperiodic sector energy is concave in circumference. This supplies a separate thermodynamic-limit route for NS sectors; the physical sewing argument already identifies their bulk densities with the requested periodic ones.

## Mass-response scope

Neither (1) nor (10) proves $\alpha_{N,k}>0$. Subtracting two concave sector energies need not leave a concave difference. At $m=0$, the length inequality can have strict slack common to all sectors, so differentiating it does not automatically produce a reflection inequality for the first mass splittings. The thermodynamic equality of spin structures also does not identify their finite-circle mass derivatives.

For a logical diagnostic at $g=1$, the following functions are both concave in $L$, share the massless energy, and have uniform extensive first/second mass bounds on a smaller fixed mass interval. Their difference has strictly positive fixed-circle derivative $1/L$, but bulk tension $m^3$ and zero linear coefficient. This is an energy-function example showing insufficiency of those inequalities, not an RP Hamiltonian or gauge-model counterexample:

$$
E_{0,1}(L,m)=e_*L-\frac CL
\mp\left(\frac m{2L}+\frac{m^3L}{2}\right),
\qquad C>0,\quad L\geq1,\quad 0<m<2C.
$$

A nonvanishing argument would need a quantitative mass-channel estimate, such as an infrared or chessboard bound leaving strictly positive long-distance mass weight after the ultraviolet contribution is controlled. Ordinary reflection positivity supplies the sign of reflected norms, not such a positive lower bound. The current result removes the actual NS Gauss/flux reflection obstruction and proves the sectorwise Schwarz relation; it does not establish that additional mass-channel estimate.
