# The common current scalar with two ultraviolet cutoffs

Status: an exact all-rank calculation of the central two-current contraction, including temporal smoothing, and a uniform spatial-tail bound after its matching scalar is retained. The calculation applies to the untwisted NSNS free-current reference of the neutral horizontal pair and of finite current-source sums. It is not a construction of the full interacting Euclidean network. The later [four-current estimate](four-current-cutoff.md) controls the first nonlinear term isolated here and resums the two-point polarization rings; the remaining higher-current network is still open.

The new point is that the canonical one-direction scalar cannot be used unchanged before a finite temporal smoothing is removed. The correction is a common auxiliary normalization of the same ultraviolet vacuum contribution. It is not an additional physical term in the specified Hamiltonian.

## Universal two-current trace

Put

$$
d=N^2-1,\qquad \kappa=\frac{2\pi}{L},\qquad
c_N=\frac{Nd}{2},\qquad E_n=\kappa n\quad(n>0).
\tag{1}
$$

Use the free affine reference \(F=\kappa(L_{0,L}+L_{0,R}-c/12)\). This is a matter reference trace, not the divergent \(g=0\) gauge heat trace. It can be taken on any finite direct sum of left/right integrable current modules. A bounded insertion that is scalar on each current isotypic component, such as \(D_\lambda^\dagger D_\lambda\), can also be included. Its trace is denoted \(Z\), and normalized expectations below divide by \(Z\ne0\).

The current convention is

$$
[J_m^A,J_n^B]
=if^{ABC}J_{m+n}^C+\frac N2m\delta^{AB}\delta_{m+n,0}.
\tag{2}
$$

For a real orthonormal color basis, summing \([J_n^A,J_{-n}^A]\) removes the Lie-bracket term. Cyclicity of the trace and \([F,J_n]=-E_nJ_n\) then give

$$
\sum_A\langle J_n^AJ_{-n}^A\rangle
=\frac{c_N n}{1-e^{-\beta E_n}},
\qquad
\sum_A\langle J_{-n}^AJ_n^A\rangle
=\frac{c_N n}{e^{\beta E_n}-1}.
\tag{3}
$$

The argument works separately in each module and hence in any finite multiplicity sum. An insertion commuting with the full currents passes through the same cyclicity argument. Cross-chiral expectations of a nonzero mode vanish because a one-current trace changes affine grade.

For the vector charge \(Q_n=J_{n,L}+\bar J_{-n,R}\), the time-ordered two-current function for \(0<t<\beta\) is therefore exactly

$$
\boxed{\quad
C_n(t):=\sum_A\langle Q_n^A(t)Q_{-n}^A(0)\rangle
=c_N n\,
\frac{e^{-E_nt}+e^{-E_n(\beta-t)}}{1-e^{-\beta E_n}}.
\quad}
\tag{4}
$$

With bosonic Matsubara frequencies \(\omega_j=2\pi j/\beta\), its transform is

$$
\int_0^\beta e^{-i\omega_jt}C_n(t)\,dt
=\frac{2c_N n E_n}{E_n^2+\omega_j^2}.
\tag{5}
$$

The integer frequencies in (5) are those of the currents; the underlying fermions remain NS in both directions. After multiplication by the Coulomb factor \(n^{-2}\), the high-frequency kernel in (5) is proportional to \((\kappa^2n^2+\omega_j^2)^{-1}\). Thus its ultraviolet scalar already has the two-dimensional rather than purely spatial structure.

## Exact effect of temporal smoothing

Let \(\chi_S(\omega)\) be an even temporal low-pass multiplier. Define

$$
F_S^\beta(E)
=\frac1\beta\sum_{j\in\mathbb Z}
\chi_S(\omega_j)\frac{2E}{E^2+\omega_j^2},
\qquad
F_S^\infty(E)
=\int_{\mathbb R}\frac{d\omega}{2\pi}
\chi_S(\omega)\frac{2E}{E^2+\omega^2}.
\tag{6}
$$

The first expression is the full finite-temperature contraction. The second is its zero-temperature reference scalar. With no temporal smoothing, they are respectively \(\coth(\beta E/2)\) and \(1\).

For the Ornstein–Uhlenbeck multiplier

$$
\chi_S(\omega)=\frac{S^2}{S^2+\omega^2},
\tag{7}
$$

partial fractions and the elementary Matsubara sum give

$$
\boxed{\begin{aligned}
F_S^\infty(E)&=\frac{S}{S+E},\\
F_S^\beta(E)&=
\frac{S^2}{S^2-E^2}
\left[\coth\frac{\beta E}{2}
-\frac ES\coth\frac{\beta S}{2}\right].
\end{aligned}}
\tag{8}
$$

At \(S=E\), the second expression is its continuous value

$$
F_E^\beta(E)
=\frac12\coth\frac{\beta E}{2}
+\frac{\beta E}{4}\operatorname{csch}^2\frac{\beta E}{2}.
\tag{9}
$$

Let \(\gamma_{L,g}\) denote the coefficient multiplying \(\sum_{n>0}n^{-2}Q_{-n}\cdot Q_n\) in the chosen canonical current convention. Its precise factor is kept unchanged from that convention. The familiar spatial reference scalar is

$$
C_R^{\mathrm{can}}=\gamma_{L,g}c_N\sum_{n=1}^R\frac1n.
\tag{10}
$$

Before removing the time cutoff, the corresponding reference contraction is instead

$$
\boxed{\quad
C_{R,S}^{\mathrm{ref}}
=\gamma_{L,g}c_N\sum_{n=1}^R
\frac1n\frac{S}{S+\kappa n}.
\quad}
\tag{11}
$$

Writing \(u=S/\kappa\), the summand equals \(1/n-1/(n+u)\). Hence

$$
C_R^{\mathrm{can}}-C_{R,S}^{\mathrm{ref}}
=\gamma_{L,g}c_N\sum_{n=1}^R\frac1{n+u}.
\tag{12}
$$

For \(R\gg u\gg1\), this difference is \(\gamma_{L,g}c_N\log(R/u)+O(\gamma_{L,g})\). At fixed \(S\), (11) converges as \(R\to\infty\); (10) does not. Thus inserting the canonical scalar (10) into a temporally smoothed functional produces a spurious logarithmic mismatch. An absolute trace-norm estimate cannot make that mismatch uniformly small.

Equations (10)–(12) compare two evaluations of the same common vacuum contribution. They do not prescribe a new physical counterterm. In a source-to-ordinary ratio that contribution cancels if both numerator and denominator use the same two-cutoff convention. In an absolute Euclidean trace comparison it must be matched explicitly before either transfer limit is taken.

## Uniform bound for the complete central contraction

There is a useful bound that is uniform in the temporal cutoff and is not restricted to (7). Suppose \(\chi_S\) is nonnegative, even, nonincreasing on \([0,\infty)\), equals one at zero, and has nonnegative inverse Fourier transform. Both a Gaussian multiplier and (7) meet these conditions.

Set

$$
f_{E,S}(\omega)=\chi_S(\omega)\frac{2E}{E^2+\omega^2}.
$$

It is decreasing on the positive axis and \(f_{E,S}(0)=2/E\). Comparing its integral with left and right Riemann sums of mesh \(2\pi/\beta\) gives

$$
F_S^\beta(E)-F_S^\infty(E)\leq\frac{2}{\beta E}.
$$

The inverse Fourier transform of \(f_{E,S}\) is nonnegative, since it is the convolution of the nonnegative transform of \(\chi_S\) with \(e^{-E|t|}\). Poisson summation, or periodicization of that convolution, gives the lower bound. Consequently

$$
\boxed{\qquad
0\leq F_S^\beta(E)-F_S^\infty(E)
\leq\frac{2}{\beta E},
\qquad S>0.
\qquad}
\tag{13}
$$

After the common reference (11), the remaining two-current contribution to a thermal trace has the tail

$$
\begin{aligned}
0&\leq\gamma_{L,g}c_N
\sum_{n>R}\frac{F_S^\beta(E_n)-F_S^\infty(E_n)}n\\
&\leq\frac{2\gamma_{L,g}c_N}{\beta\kappa}
\sum_{n>R}\frac1{n^2}
\leq\frac{2\gamma_{L,g}c_N}{\beta\kappa R}.
\end{aligned}
\tag{14}
$$

This is uniform in \(S\). It controls the entire central two-current coefficient, including its finite-temperature part, for the neutral horizontal insertion and the source multiplicity sums described above. If a Gaussian spatial multiplier replaces the hard cutoff, the same rate follows by splitting the sum at \(R\) and using \(|1-e^{-(n/R)^2}|\leq\min(1,n^2/R^2)\).

In particular, the central contraction has a joint limit after matching its reference normalization. It is not an example of the nonlinear noncommuting-current problem. The latter starts with connected multitime terms that are not determined by (3).

## A rotation-symmetric local reference

A local ultraviolet convention can be chosen symmetrically before evaluating either orientation. At a fixed physical reference scale \(Q>0\), take identical multiplier shapes in both directions and use the scalar density

$$
c_{\Lambda_x,\Lambda_\tau}(Q)
=a_Ng^2\int_{\mathbb R^2}\frac{dp\,d\omega}{(2\pi)^2}
\frac{\chi_{\Lambda_x}(p)\chi_{\Lambda_\tau}(\omega)}
{p^2+\omega^2+Q^2}.
\tag{15}
$$

Here \(a_N\) is fixed by matching the coefficient of the canonical logarithm (10); it is not a new free coupling. Formula (15) is exactly symmetric under exchange of the cutoffs and axes. It has the same ultraviolet central coefficient as (5). The reference scale only selects the common finite local scalar convention.

With the notation (10), this matching is \(a_N=2\pi c_N\gamma_{L,g}/(g^2L)\); the canonical coefficient \(\gamma_{L,g}\) is proportional to \(g^2L\), so \(a_N\) depends only on rank and the fixed normalization.

For the temporal multiplier (7), the \(\omega\) integral in (15) is

$$
\frac{1}{2\sqrt{p^2+Q^2}}
\frac{\Lambda_\tau}{\Lambda_\tau+\sqrt{p^2+Q^2}}.
\tag{16}
$$

Removing \(\Lambda_\tau\) first therefore gives the familiar one-direction vacuum normalization, while a comparable pair of cutoffs gives its joint form. The difference between a continuum-plane reference such as (15) and a finite-circle reference such as (11) contains finite geometry and low-mode terms. Those terms, including the rotor, holonomy and omitted zero modes, must be retained when matching an absolute canonical heat trace. One cannot replace them by a length-dependent scalar and infer a rotated physical trace.

The purpose of (15) is narrower: it supplies an explicit rotation-compatible normalization of the logarithmic ultraviolet part. It shows that the logarithm in (12) is a cutoff-order normalization effect, not a new source-dependent anomaly or a physical counterexample.

## The remaining multitime estimate

The [canonical trace-tail theorem](renormalized-trace-tail.md) controls the actual heat traces when the time limit has already produced the closed Hamiltonians \(H_R\). It applies also with bounded center and defect insertions. Equations (13)–(14) extend the scalar two-current part of that control to a temporally smoothed functional.

They do not bound the higher connected terms. Already the next Gaussian contraction involves the time-ordered connected four-current kernel, schematically

$$
\sum_{n,m>0}\frac{\gamma_{L,g}^2}{n^2m^2}
\int dt_1\cdots dt_4\,
K_S(t_1-t_2)K_S(t_3-t_4)
\left\langle\mathcal T\,
Q_n(t_1)Q_{-n}(t_2)Q_m(t_3)Q_{-m}(t_4)
\right\rangle_{\!c},
\tag{17}
$$

with the actual color contractions and the remaining Gaussian pairings retained. Central disconnected products are removed by the common reference normalization. The non-Abelian current commutators leave additional connected terms. The equal-time hard-current quadratic-form bound does not directly control (17) uniformly in \(S\), because temporal smoothing couples different times and does not define the same Markov generator.

The subsequent [thermal Ward calculation](four-current-ward.md) and [integrated estimate](four-current-cutoff.md) now control (17) in the stated untwisted reference. The nested order needs its time-ordering placement factor; its apparently large mode imbalance cannot be bounded before time integration. The full fourth-order logarithm also retains a separate, finite polarization ring.

A successful completion must still bound the renormalized high-spatial-mode remainder of the complete multitime functional uniformly in its temporal smoothing, or identify an equivalent rotation-compatible transfer approximation whose whole trace norm is controlled. The required all-order bound cannot be obtained by multiplying unrenormalized norms: those norms retain precisely the logarithm removed in (11).

The exact calculation above is untwisted. Center-twined amplitudes require the actual represented winding and the rotated boundary conditions, as specified in current-network-rotation.md. Their local central singularity has the same level and hence the same ultraviolet reference, but the finite twisted correlator is not replaced by (4) without proof. The electric-sector Fourier sum and the NSNS spin data remain part of the common-network problem.

## The small-coupling continuation test

A small-coupling construction followed by holomorphic continuation would be a possible way to go beyond (17), but no convergent majorant has been obtained here. The affine Ward recursion and superficial ultraviolet convergence of higher connected terms control individual expressions, not the sum over their number.

The inherited [nonlinear Pfaffian result](../../adjoint-qcd2-sine-law-2/work/pfaffian-fluctuation.md) does not fill this step. Its inverse-moment argument uses a strictly positive fermion mass and a specified rough Yang–Mills representative, and its canonical-regulator matching remains separate. The present massless NSNS problem has a gapped free Dirac operator, but that does not bound the inverse over arbitrary smooth gauge histories; the background operator can have zero modes. The induced-source and bounded-defect trace is also not automatically the ordinary closed determinant controlled there. These are concrete reasons not to infer a small-coupling normal-family estimate from the available massive theorem.

The outcome is therefore a corrected common two-cutoff scalar, a uniform \(O(R^{-1})\) estimate for its complete thermal two-current remainder, and a quantitative canonical trace-norm comparison. The full interacting uniform Cauchy estimate is still open; no quarter-turn identity is claimed from these partial estimates.
