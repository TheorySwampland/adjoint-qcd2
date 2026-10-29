# Spatial reflection and the thermodynamic limit

Date: 2026-10-29. This route does not prove the continuum-first thermodynamic limit. The gauge heat-kernel factor retains a positive boundary inner product after restricting Peter–Weyl representations to one N-ality. However, the ordinary spatial reflected pairing fails for the **actual Gauss-projected SU(2) regulator in revised sector $k=1$**, at four sites and sufficiently strong electric coupling. An exact gauge-invariant Majorana composite gives the negative reflected norm. This rules out an unrestricted finite-regulator reflection-positivity proof; it does not refute the revised spectral proposition or rule out a sufficiently fine-cutoff or continuum-specific reflection argument.

## Inequality that would suffice

Suppose the fixed-sector partition functions admitted a spatial gluing inequality

$$
Z_k(\beta,L_1+L_2)^2
\leq Z_k(\beta,2L_1)Z_k(\beta,2L_2),
\qquad L_1,L_2>0.
\tag{1}
$$

The inequality must concern the direct fixed-sector trace, not only positive center-twisted traces before Fourier projection. If (1) were established at compatible cutoffs, a vacuum subtraction consisting of a common scalar density times circumference would cancel from it exactly. The fixed-circle thermal convergence in [continuum-limit.md](continuum-limit.md) would then permit its continuum passage at each fixed $\beta,L_1,L_2$.

Taking $\beta\to\infty$ gives

$$
E_k(L_1+L_2)\geq\frac{E_k(2L_1)+E_k(2L_2)}2.
\tag{2}
$$

Thus the useful conclusion is midpoint **concavity** of the locally subtracted sector ground energy, rather than an assumed subadditivity inequality $E_k(2L)\leq2E_k(L)$. Local boundedness upgrades midpoint concavity to concavity. For fixed $L_0$, the secant slopes

$$
\frac{E_k(L)-E_k(L_0)}{L-L_0},\qquad L>L_0,
$$

are then nonincreasing. The linear lower and upper bounds proved in [extensive-stability.md](extensive-stability.md) force a finite limit, which is also $\lim_{L\to\infty}E_k(L)/L$. Applying this separately to $k$ and zero would prove existence of the required relative density. This derivation requires (1) for all real lengths after the continuum passage, or a dense-length version with sufficient continuity. It is a genuine alternative to an ultraviolet-uniform sharp-seam norm estimate.

## Gauge boundary positivity survives a sector restriction

The heat kernel of the electric Laplacian has the Peter–Weyl expansion

$$
K_t(U,V)=\sum_r\sum_{i,j}e^{-tC_2(r)}
\phi_{r,ij}(U)\overline{\phi_{r,ij}(V)},
\qquad
\phi_{r,ij}(U)=\sqrt{\dim r}\,D_r(U)_{ij}.
$$

Restricting the sum to $p(r)=k$ defines a positive-semidefinite boundary kernel:

$$
\int dU\,dV\,\overline{f(U)}K_{t,k}(U,V)f(V)
=\sum_{p(r)=k,i,j}e^{-tC_2(r)}
|\langle\phi_{r,ij},f\rangle|^2\geq0.
\tag{3}
$$

This is positivity as an integral operator; the kernel need not be pointwise nonnegative. Reflection and charge conjugation exchange the endpoint color factors with their duals, just as in the reflected open-interval construction of [thermodynamic-limit.md](thermodynamic-limit.md). Thus there is no need to introduce Fourier coefficients with cancellations merely to specify the boundary flux. Matching representations at both ends must still be retained when composing kernels.

Equation (3) establishes the favorable gauge ingredient. It does not prove positivity of the coupled gauge-fermion reflected pairing. A nonnegative measure over gauge histories does not turn an indefinite fermionic pairing into a positive one automatically. The projected SU(2) example below shows that Gauss projection does not remove the obstruction in general.

## Majorana sign at the two seams

Let a periodic even Majorana ring be reflected through two bonds. An anti-linear reflection sends $i\mapsto-i$ and reverses the locations of the two endpoints of every internal bond. Reordering the reflected odd operators cancels the change of $i$, so identical positive hopping amplitudes are compatible with reflection invariance in each half.

The two cross-plane bonds nevertheless have opposite orientations when both are written with the left-half Majorana first. They therefore enter the odd cross-plane coupling matrix with opposite signs. The condition $ma<1$ makes both hopping magnitudes positive; it does not change this relative sign.

[Jaffe–Pedrocchi, arXiv:1305.1792v3, equation (III.8), Theorem 3 and Corollary 4](https://arxiv.org/pdf/1305.1792) require the odd cross-plane couplings to have one common sign in their Majorana reflection-positivity theorem. Their Proposition 8, equation (VIII.5), supplies the associated partition-function Schwarz inequality once that hypothesis holds. [Jaffe–Janssens, arXiv:1506.04197v2, Theorems 1.1 and 4.2](https://arxiv.org/pdf/1506.04197) give a positivity characterization in terms of the cross-plane coupling matrix. The following calculation shows that the periodic sign issue is substantive, rather than merely a failure to recognize an applicable sufficient condition.

## Exact even-algebra obstruction

Take four Hermitian Majoranas with $\{c_i,c_j\}=2\delta_{ij}$ and use the full four-dimensional Clifford representation. Put

$$
H=-i\left[t_e(c_0c_1+c_2c_3)+t_o(c_1c_2+c_3c_0)\right],
\qquad t_e,t_o>0.
\tag{4}
$$

This test has the same alternating hopping and periodic wrap sign as one color of the stipulated fermion chain. With $c_j=\sqrt2\chi_j$, the input's free-link coefficients would be $t_e=(a^{-1}+m)/4$ and $t_o=(a^{-1}-m)/4$. The calculation below therefore includes the positive-mass region $t_e>t_o>0$. It neither gauges this test nor restricts it to an SU(N) flux sector.

Reflect $0\leftrightarrow3$ and $1\leftrightarrow2$ anti-linearly. Define even half-algebra observables

$$
A=ic_0c_1,\qquad B=\Theta A=ic_2c_3,
\qquad P=AB,
\qquad X=ic_1c_2,\qquad Y=ic_3c_0.
$$

The CAR imply $A^2=B^2=X^2=Y^2=1$, $XY=-P$, $B=PA$, and $Y=-PX$. Since $P$ commutes with $H$,

$$
H=-t_e(1+P)A-t_o(1-P)X.
\tag{5}
$$

The two $P$ eigenspaces are two dimensional. Taking their traces directly, without numerical diagonalization, gives

$$
D=\cosh(2\beta t_e)+\cosh(2\beta t_o),
\qquad
\langle A\rangle=\langle B\rangle=\frac{\sinh(2\beta t_e)}D,
$$

$$
\langle BA\rangle=
\frac{\cosh(2\beta t_e)-\cosh(2\beta t_o)}D.
$$

Hence the normalized reflected Gram matrix on $\{1,A\}$ is

$$
G=\begin{pmatrix}
1&\sinh(2\beta t_e)/D\\
\sinh(2\beta t_e)/D&
[\cosh(2\beta t_e)-\cosh(2\beta t_o)]/D
\end{pmatrix},
$$

and

$$
\boxed{\det G=-\frac{\sinh^2(2\beta t_o)}{D^2}<0.}
\tag{6}
$$

Equivalently the even observable $A-\langle A\rangle I$ has a negative reflected norm. Both fermion-parity sectors are included throughout. The usual graded-reflection factor $\zeta=\pm i$ affects odd observables only and cannot repair (6).

Flipping the wrap bond to antiperiodic spatial boundary conditions changes this test. Its corresponding determinant is

$$
\det G_{\mathrm{AP}}
=\frac{t_o^2}{t_e^2+t_o^2}
\tanh^2\!\left(\beta\sqrt{t_e^2+t_o^2}\right)\geq0.
\tag{7}
$$

The seam signs then agree with the Majorana positivity hypothesis. Equation (7) is a comparison for the test system, not a proof of spatial reflection positivity for the interacting gauge model with changed spin structure.

## Exact projected SU(2) obstruction

At SU(2), this sign is not automatically removed by imposing Gauss law. Normalize $c_j^A=\sqrt2\chi_j^A$, and define the gauge-invariant odd composite

$$
\Gamma_j=-ic_j^1c_j^2c_j^3.
$$

Direct Clifford algebra gives

$$
\{\Gamma_j,\Gamma_\ell\}=2\delta_{j\ell},
\qquad [\Gamma_j,Q_\ell^A]=0,
\qquad c_j^A=2\Gamma_jQ_j^A,
\qquad \sum_A(Q_j^A)^2=\frac34.
\tag{P1}
$$

Thus the full finite fermion module factors into a spin-$1/2$ color space at each site and a Clifford module generated by the $\Gamma_j$. Gauss law acts only on the color factor. For $M=4$, in any fixed flux sector,

$$
\mathcal H_{\mathrm{phys},k}
\cong\mathcal H_{\mathrm{color},k}\otimes\mathcal F_\Gamma,
\qquad \dim\mathcal F_\Gamma=4.
$$

This factorization uses both original fermion-parity sectors, exactly as the input requires. Let

$$
X_j=Q_j^A U_j^{AB}Q_{j+1}^B,
\qquad b_j=i\Gamma_j\Gamma_{j+1},
\qquad c_e=a^{-1}+m,\quad c_o=a^{-1}-m.
$$

Then the stipulated Hamiltonian becomes

$$
H=G\mathcal C_{\mathrm{el}}-\sum_{j=0}^3c_jX_jb_j,
\qquad
G=\frac{g^2a}{2},\quad
\mathcal C_{\mathrm{el}}=\sum_jL_j^2,
\quad c_j=c_e\ \text{or}\ c_o.
\tag{P2}
$$

At fixed link configuration $X_j$ is a rotated dot product of two spin-$1/2$ operators, so $\|X_j\|\leq3/4$. Hence the entire hopping term is bounded by $3/a$ when $0<ma<1$, independently of $g$ and of all link representations.

Choose revised sector $k=1$. Since $s_2=1$, its bare even-link N-ality is zero and its odd-link N-ality is one. The electric color ground state has the unique spin-network labels

$$
(r_0,r_1,r_2,r_3)=(0,\tfrac12,0,\tfrac12),
\qquad \mathcal C_{\mathrm{el},0}=\frac32.
\tag{P3}
$$

Adjacent link spins differ by $1/2$ because each vertex contains one color spin $1/2$. For a fixed allowed spin network the SU(2) intertwiner at each vertex is unique. Every even link has integer spin and every odd link has half-integer spin, so (P3) is the unique minimizing color network. Raising one even link from zero to one is allowed and costs two in $\mathcal C_{\mathrm{el}}$; all other nonminimal networks cost at least two. The color electric gap is therefore $2G=g^2a$. All link representations remain present.

Let $P_c$ project onto this one-dimensional color ground space. Its diagonal hopping coefficients are exactly

$$
P_cX_0P_c=P_cX_2P_c=0,
\qquad
P_cX_1P_c=P_cX_3P_c=-\frac34P_c.
\tag{P4}
$$

For an even link, its spin-zero matrix coefficient is constant and the Haar average of $\operatorname{Ad}U_j$ vanishes, proving the first identity. For an odd link the two adjacent color spins are transported into a singlet. Equivalently, the zero outer links and Gauss law identify the two endpoint charges with $L_j$ and $-R_j$; using $L_j^A=U_j^{AB}R_j^B$ gives expectation $-C_2(1/2)=-3/4$. The odd-link operator cannot change its representation with both outer links still zero, so it acts by this scalar on the color ground line.

Now fix $a$, $m$ with $0<ma<1$, and $\beta>0$, and send $g\to\infty$. Subtract the scalar $3G/2$, which has no effect on normalized expectations. The electric operator has compact resolvent and a finite heat trace at every positive time, while its perturbation in (P2) is bounded. The low spectral projection therefore converges to $P_c\otimes I_\Gamma$, and its effective Hamiltonian converges to

$$
H_{\Gamma,\mathrm{eff}}
=u\,(b_1+b_3),
\qquad
u=\frac34(a^{-1}-m)>0.
\tag{P5}
$$

This conclusion can be obtained directly from the electric gap: the off-diagonal color correction to the low operator is $O(\|H_F\|^2/G)$ and tends to zero. For completeness, if $\delta_n$ are the nonzero eigenvalues of $\mathcal C_{\mathrm{el}}-3/2$, min–max bounds the excited thermal tail by

$$
e^{\beta\|H_F\|}\sum_n e^{-\beta G\delta_n},\qquad \delta_n\geq2.
$$

The sum tends to zero by dominated convergence using the finite electric heat trace. Consequently normalized traces with any bounded $\Gamma$ observable converge to their four-dimensional values for (P5). No electric-representation truncation or numerical diagonalization enters this limit.

Use the physical even half-algebra observable

$$
A=i\Gamma_0\Gamma_1.
$$

The ordinary anti-linear bond reflection sends the site Majoranas to the reflected site. Its anti-linearity gives $\Theta\Gamma_j=-\Gamma_{3-j}$, and hence

$$
\Theta A=i\Gamma_2\Gamma_3=:B.
$$

The accompanying link reflection preserves the pattern (P3), the Gauss constraints and sector $k=1$. It maps the full Hamiltonian to itself. The two seam operators commute, square to one, and satisfy $b_1b_3=-AB$. Taking the full Clifford trace in (P5) therefore gives

$$
\boxed{
\lim_{g\to\infty}
\frac{\operatorname{Tr}_{\mathcal H_{\mathrm{phys},1}}
\left[(\Theta A)A\,e^{-\beta H}\right]}
{\operatorname{Tr}_{\mathcal H_{\mathrm{phys},1}}e^{-\beta H}}
=-\tanh^2\!\left[\frac{3\beta}{4}(a^{-1}-m)\right]<0.
}
\tag{P6}
$$

Strict negativity survives at sufficiently large finite $g$. Thus the ordinary periodic spatial reflected pairing fails in an actual physical sector of the specified finite Hamiltonian, even for an even gauge-invariant observable. The ratio $m/g$ can simultaneously be arbitrarily small. In contrast, the reference sector's minimal color network is shifted by one link, so its first-order effective hopping lies within the two reflected halves; that observation does not give a positivity theorem there.

The parameter limit used to establish (P6) is strong electric coupling at a fixed nonzero spacing. The conjecture's continuum sequence at fixed $g$ instead has $ga\to0$. Therefore (P6) rules out a generic finite-regulator reflection argument valid at all couplings; it does not establish failure of continuum midpoint concavity, exclude a suitably restricted fine-cutoff theorem, or refute any claimed string-tension limit.

## Euclidean rotation does not remove the sign

The stipulated ordinary thermal trace has antiperiodic Euclidean time and periodic space. Interchanging the two torus directions makes the new time direction periodic, so the rotated fermion amplitude is a **supertrace**, not the positive Hilbert trace needed for ordinary Cauchy–Schwarz. This observation presumes a continuum Euclidean interpretation and is not being used to identify the finite Hamiltonian with a rotated regulator.

Positivity of a supertrace's numerical value does not suffice. For one fermionic oscillator with $H_{\mathrm{rot}}=\varepsilon(n-1/2)$,

$$
\operatorname{Str}e^{-sH_{\mathrm{rot}}}=2\sinh(s\varepsilon/2)>0,
\qquad
\frac{d^2}{ds^2}\log\operatorname{Str}e^{-sH_{\mathrm{rot}}}
=-\frac{\varepsilon^2}{4}\operatorname{csch}^2(s\varepsilon/2)<0.
\tag{8}
$$

Its logarithmic curvature is opposite to that of a positive sum of transfer eigenvalues. More directly, the supertrace functional is negative on the projector onto its odd state, which is itself an even observable. Thus canonical positivity in the original time direction, and positivity of the Wilson Pfaffian at positive mass, do not establish the spatial reflected pairing required for (1).

## What remains viable

The fixed-N-ality gauge kernel (3) is positive, but the ordinary reflected pairing fails both before projection and, by (P6), in an actual Gauss-projected flux sector. It therefore cannot yield an unrestricted finite-regulator version of (1). In the cited Majorana papers, the phrase “globally gauge invariant” denotes even fermion parity, not the non-Abelian Gauss-law projection of this problem.

Two routes remain concrete:

* Establish a continuum-specific or sufficiently fine-cutoff inequality (1) directly on the gauge-invariant boundary algebra. The proof must retain the periodic closing operator and explain why the strong-electric obstruction (P6) does not apply in its stated regime. A different reflected pairing would have to be related to the original fixed-sector trace explicitly.
* Establish a positive spatial transfer construction with antiperiodic spatial fermions, then prove directly in every flux sector that the periodic and antiperiodic ground energies differ by $o(L)$ after the continuum limit. Componentwise Pfaffian bounds before Fourier projection are insufficient for nonzero sectors, as shown in [determinant-seam.md](determinant-seam.md). A center-resolved operator comparison or positive boundary construction is needed.

No such repair or spin-boundary comparison is proved here. The conditional concavity argument (1)–(2) explains exactly why a successful projected reflection theorem would finish the thermodynamic-existence step using the extensive bound already available. It would still leave strict positivity and the nonzero sine-law mass response to establish.
