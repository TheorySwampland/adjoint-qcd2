# A primary refresh and its actual current defect

Status: an exact all-rank packet refresh, a lower bound on its primary affinity, and a current-algebra calculation of its screened covariance defect. The scalar part of the Coulomb cost is bounded by $O_N(tg^2\ell)$ at packet width $\ell$, uniformly in circumference and soft holonomy shifts. The remaining mixed current/electric term is explicit and is not bounded here by the complete physical local energy. No finite-cost physical refresh theorem, extensive mass witness, or nonzero tangent response is claimed.

Follow-up: [primary-refresh-energy.md](primary-refresh-energy.md) controls the *complete* packet energy by a different comparison: exterior square-root electric contraction, the actual interval mean/Dirichlet decomposition, and input/output ordinary-workspace bounds. Convexity then restores the factor $t$. Its disjoint-packet construction gives a physical-band energy–Gram tradeoff; it does not assign a sign to the cross term in (10), or prove a positive tangent-limit response.

The calculation complements [primary-affinity.md](primary-affinity.md) and the screening analysis. It addresses an actual adjoint-fermion channel rather than another arbitrary finite-dimensional positive map. Its distinction between a finite scalar noise cost and the complete energy cost is essential.

## The color packet channel

Put $d=N^2-1$ and choose a real smooth packet $f$ with $\|f\|_2=1$, supported in a proper interval $I$ of length $\ell$. Transport its adjoint color to a common anchor. At a fixed gauge coordinate the normalized chiral packet fields

$$
U_a=\sqrt2\,\psi_a(f),\qquad a=1,\ldots,d,
\tag{1}
$$

are Hermitian involutions and satisfy $\{U_a,U_b\}=2\delta_{ab}$. Retain the full chiral Clifford extension, with the harmless parity spectator when needed, as in primary-affinity.md. Let $\rho=X^2$, $X\geq0$, and $\operatorname{Tr}\rho=1$.

Define

$$
\mathcal C_f(\rho)=\frac1d\sum_aU_a\rho U_a,
\qquad
\rho_t=(1-t)\rho+t\mathcal C_f(\rho),
\qquad
X_t=\sqrt{\rho_t},
\quad 0\leq t\leq1.
\tag{2}
$$

This is a trace-preserving unital channel on the chiral density. The color sum makes it covariant under the anchor SU(N). With the Wilson dressing retained it is gauge covariant as a pointwise density operation. This observation alone does not prove that its square-root purification has finite full gauge energy, or that the gauge derivatives outside the packet are unchanged.

For any one of the colors,

$$
\boxed{\quad
\operatorname{Tr}X_tU_aX_tU_a
\geq 2\sqrt{\frac{t(1-t)}d}.
\quad}
\tag{3}
$$

Indeed, write $\sigma_a=U_a\rho U_a$. Then

$$
\rho_t\geq(1-t)\rho+\frac td\sigma_a,
\qquad
U_a\rho_tU_a\geq\frac td\rho+(1-t)\sigma_a.
$$

The affinity $\operatorname{Tr}\sqrt A\sqrt B$ is increasing separately in the two positive arguments. For the displayed two-component subdensities, monotonicity of the Petz affinity under the classical-to-quantum preparation map gives the overlap of their two classical weight vectors, namely $2\sqrt{t(1-t)/d}$. This also proves (3) for trace-class densities by finite approximation. No faithfulness of $\rho$ is required.

Equation (3) supplies a genuine local affinity increase even when the original packet affinity vanishes. The missing question is what the square-root operation costs in the actual current Hamiltonian.

## Exact screened Stinespring defect

For a real current profile $h$ set

$$
h_f=\int |f(x)|^2h(x)\,dx,\qquad
r_h=(h-h_f)f.
\tag{4}
$$

The affine Ward identity is

$$
[J^b(h),U_a(f)]
=i f^{bac}U_c(hf).
\tag{5}
$$

Let $t^b$ be the adjoint Hermitian matrix with entries $(t^b)_{ac}=-if^{bac}$ and use the normalized Stinespring isometry

$$
W_f\xi=\frac1{\sqrt d}\sum_aU_a(f)\xi\otimes e_a.
\tag{6}
$$

Its defect relative to a color ancilla placed at the packet's mean profile is

$$
\begin{split}
K_h^b
&=(J^b(h)\otimes I+h_f I\otimes t^b)W_f-W_fJ^b(h)\\
&=\frac i{\sqrt d}\sum_{a,c}f^{bac}U_c(r_h)\otimes e_a .
\end{split}
\tag{7}
$$

The constant-profile part cancels exactly. The SU(N) identity
$\sum_{b,a}f^{bac}f^{bad}=N\delta^{cd}$ and the packet CAR give

$$
\boxed{\quad
(K_h^b)^*K_h^b=\frac Nd\,\|r_h\|_2^2I,
\qquad
\sum_b(K_h^b)^*K_h^b
=N\,\operatorname{Var}_{|f|^2}(h)\,I .
\quad}
\tag{8}
$$

In the first identity $b$ is fixed, not summed. Its contraction matrix in $c,d$ is real symmetric, so the antisymmetric CAR term cancels. This is stronger than an operator-norm bound and holds at every rank.

The ancillary term in (7) is a device for estimating this one current direction. An averaged profile $h_f$ is not being declared to be a representation of the full local gauge Lie algebra. Its commutators would involve averages of products. Thus (8) does not manufacture a physical endpoint group.

## The square-root current inequality retains a cross term

Define the bounded Hermitian operator

$$
A_h^b=W_f^*K_h^b
=\frac i d\sum_{a,c}f^{bac}U_a(f)U_c(r_h).
\tag{9}
$$

Hermiticity follows from $\langle f,r_h\rangle=0$. In particular $A_h^b$ is a mixed bilocal current connecting the packet with its orthogonal complement; it is not a scalar.

Let

$$
\mathcal D_J(X)=\|[J,X]\|_2^2,\qquad
G_X(A)=\operatorname{Tr}(XAXA)\geq0
$$

for Hermitian $A$. On a common finite current/CAR core, monotonicity of the Wigner–Yanase information under partial trace proves

$$
\boxed{\begin{split}
\mathcal D_{J^b(h)}(X_t)
\leq{}&
\mathcal D_{J^b(h)}(X)
+2t\,\operatorname{Re}
\langle[J^b(h),X],[A_h^b,X]\rangle_2\\
&+2t\,\operatorname{Tr}\rho(K_h^b)^*K_h^b
-2t^2G_X(A_h^b).
\end{split}}
\tag{10}
$$

Here is an explicit derivation. Include an identity Kraus leg in
$W_t=\sqrt{1-t}\,I\oplus\sqrt t\,W_f$, and choose the ancillary current to vanish on that leg. Its defect is $\sqrt t\,K_h^b$ and its compression is $tA_h^b$. Put $P_t=W_tW_t^*$ and decompose the defect into its range and orthogonal parts. The derivative of $W_tXW_t^*$ then has orthogonal block decomposition

$$
W_t[J+tA_h^b,X]W_t^*
+K_\perp XW_t^*-W_tXK_\perp^* .
$$

Its squared Hilbert–Schmidt norm is

$$
\|[J+tA_h^b,X]\|_2^2
+2\operatorname{Tr}\rho
\left[t(K_h^b)^*K_h^b-t^2(A_h^b)^2\right].
$$

Partial trace cannot increase this infinitesimal affinity distance. Expanding the first term and using
$\|[A,X]\|_2^2=2\operatorname{Tr}\rho A^2-2G_X(A)$ proves (10).

The last term is favorable and the scalar term is controlled exactly by (8). The cross term has no known sign. Discarding it would be an incorrect current-energy estimate. Its occurrence is not repaired merely by saying that the color average is gauge covariant.

## The scalar Coulomb cost is local

In an unshifted Fourier direction set

$$
\mu(x)=|f(x)|^2,\qquad
\widehat\mu_n=\int_0^L\mu(x)e^{2\pi inx/L}\,dx.
$$

The sum of the cosine and sine profile variances is
$1-|\widehat\mu_n|^2$. Consequently the noise contribution in (10), with the physical inverse-square current weights, is controlled by

$$
\mathcal N_f=
\frac{Ng^2L}{4\pi^2}
\sum_{n>0}\frac{1-|\widehat\mu_n|^2}{n^2}.
\tag{11}
$$

The factor two in (10), and any overall convention for pairing the real Fourier modes, can be restored separately. If $x,y$ lie in the packet interval, take their ordinary interval separation $d_{xy}=|x-y|<L$. The elementary circle Green identity gives the exact formula

$$
\boxed{\quad
\mathcal N_f
=\frac{Ng^2}{4}
\int_{I^2}\mu(x)\mu(y)
\left(d_{xy}-\frac{d_{xy}^2}{L}\right)dx\,dy
\leq\frac{Ng^2\ell}{4}.
\quad}
\tag{12}
$$

Thus the scalar part of the refreshed electric cost is $O_N(tg^2\ell)$, rather than the $O_N(tg^2L)$ bound obtained by treating each unscreened color flip independently.

The same locality survives bounded covariant holonomy shifts. For a shifted momentum $p$,

$$
1-\left|\int\mu(x)e^{ipx}dx\right|^2
\leq \min\{p^2\ell^2,\,1\}.
\tag{13}
$$

Splitting the shifted Fourier sum at $|p|\ell=1$ proves a uniform $O_N(g^2\ell)$ bound for $L\geq2\ell$. In particular the numerator removes every possible soft inverse-square pole. Equation (12) is the unshifted exact identity; (13) is the uniform covariant estimate. Neither uses a fixed small-rank computation.

## A bounded primitive of the missing term

The mixed operator (9) has zero total charge as a function of its test profile. To see its spatial structure, put

$$
F(x)=\int_a^x\mu(y)\,dy,\qquad
r_x=\bigl(1_{[a,x]}-F(x)\bigr)f,
\qquad I=(a,b).
$$

Its primitive is the bounded even operator

$$
\mathcal A^b(x)
=\frac i d\sum_{a',c}f^{ba'c}U_{a'}(f)U_c(r_x).
\tag{14}
$$

It vanishes outside $I$, including both endpoints. Its derivative, in the distributional sense, is the bilocal current density whose pairing with $h$ produces (9), up to integration-by-parts orientation. Applying (8) to the indicator profile gives

$$
\boxed{\quad
\sum_b\mathcal A^b(x)^2
\leq N F(x)(1-F(x))I,\qquad
\int_I\sum_b\mathcal A^b(x)^2dx
\leq\frac{N\ell}{4}I.
\quad}
\tag{15}
$$

Although the indicator current itself need not have a finite raw norm, (14) is a well-defined bounded CAR expression. Equation (15) does not use that ill-defined current.

In a covariant axial frame, the Coulomb-weighted cross term in (10) therefore has the structure of an electric/bilocal-current pairing supported in the packet. One can separate the electric field into a smooth interval mean and a centered Gauss solution. The mean contribution retains the actual mean-electric operator. The centered contribution has kernels built from

$$
G_D(s,y)f(y)f(z)
\quad\text{and}\quad
G_D(s,y)\mu(y)f(u)f(v),
\tag{16}
$$

with all adjoint transports and reflection factors included. This makes a local estimate plausible: $G_D$ is Lipschitz with zero boundary values, while the additional packet legs are smooth. It also identifies what must be checked in the physical gauge form.

Specifically, the gauge derivative of the Wilson-dressed packet, the retained mean field, all quadratic and scalar contractions of (16), and arbitrary input correlations must be controlled together. A bound on the scalar (12) or the bounded primitive (15) alone does not bound their pairing with the unsmeared electric field. Its raw vacuum square is ultraviolet divergent. The inherited local current-kernel estimate is a possible tool for (16), but its application to this square-root channel and its complete gauge connection is not proved here.

## Free energy and the limit of a packet witness

The free part is simpler. In a supplied covariant packet frame the first-order chiral kinetic operator obeys

$$
[H_{\mathrm{free}},U_a(f)]=U_a(Df).
$$

Therefore its change under (2), whose expectation is linear in $\rho$, satisfies

$$
\left|\operatorname{Tr}(\rho_t-\rho)H_{\mathrm{free}}\right|
\leq C_Nt\|Df\|_2
=O_N(t/\ell)
\tag{17}
$$

for a fixed-shape packet. Wilson transport removes the background connection from the derivative of its scalar profile. This is a free-energy estimate at the supplied frame, not the missing full electric estimate.

Even a completed $O_N(tg)$ physical cost at $\ell\asymp g^{-1}$ would require a further argument before proving nonvanishing. Equation (3) is one packet's affinity. A finite-cost change of one packet may survive as an isolated local defect while its contribution to the total mass response is only $O(1)$. Translation averaging cannot be assumed to turn that into an extensive witness.

For disjoint orthogonal packets the algebraic channels commute, and (3) applies at each refreshed packet. To use an extensive family, however, one must prove a summable full-energy estimate for the actual gauge-dressed square-root operations, including their changed state correlations. If an $O(tg)$ cost per packet and a fixed-band mass comparison were both established, their natural scalings would be excess density $O(tg^2)$ and guaranteed Gram density $O(g\sqrt t)$. That tends to zero when the excess-density allowance tends to zero. It would give a quadratic variational mass response, not a strictly nonzero first tangent response by itself. These tiling and density statements are explanatory targets, not theorems asserted in this note.

The exact conclusions are (3), (8), (10), (12), and (15): primary refresh creates affinity, its constant-color charge is screened, its scalar inverse-square cost is local, and its remaining energy obstruction is a specific mixed electric/current term. No positive value of the bulk coefficient follows from them alone.
