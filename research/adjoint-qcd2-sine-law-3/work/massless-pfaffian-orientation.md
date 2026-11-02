# Massless Pfaffian orientation on the ordinary NSNS torus

Date: 2026-11-01. Status: an all-rank orientation result for the ordinary massless adjoint-Majorana closed amplitude, with a controlled passage through the rough limit already constructed in this unit; awaiting later independent review. On a fixed oriented flat NSNS torus and the ordinary SU($N$) bundle, free-positive normalization makes the smooth Majorana amplitude nonnegative through every determinant zero. The relevant real Pfaffian line has positive spectral-window transition factors. Thus the existing rough-amplitude limit is the canonical amplitude itself, not merely its modulus. This does not identify gauge laws or unmatched regulators, extend positivity to inserted source networks, or supply spin and center sewing data.

## Actual Majorana convention

Let $d=N^2-1$ and use an orthonormal real basis of the adjoint Lie algebra. The adjoint connection matrices are real skew-symmetric. On the real Hilbert space of two-component NSNS spinors set

$$
\gamma^1=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
\gamma^2=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad
J=\gamma^1\gamma^2.
\tag{1}
$$

The massless Euclidean operator

$$
\mathscr D_A=\gamma^\mu\nabla_{A,\mu}
$$

obeys, with its smooth torus domain,

$$
\mathscr D_A^*=-\mathscr D_A,
\qquad J^*=-J,
\qquad J^2=-1,
\qquad J\mathscr D_A=-\mathscr D_AJ.
\tag{2}
$$

These are real-operator identities. The color representation, the real spin transition signs, and the oriented spin structure all preserve $J$.

One standard Euclidean Majorana convention uses the Grassmann quadratic matrix $i\mathscr D_A$ at zero mass, with chirality $\gamma=iJ$; this is the convention of [Cherman–Jacobson–Tanizaki–Ünsal, *Anomalies, a mod 2 index, and dynamics of 2d adjoint QCD*, Appendix A](https://arxiv.org/pdf/1908.09858). Multiplication of the quadratic matrix by this fixed $i$ contributes a cutoff-dimension-dependent phase to its Pfaffian. It cancels exactly in the ratio to the free Pfaffian at the same cutoff. Another common massless convention uses $J\mathscr D_A$. The real orthogonal matrix $R=e^{-\pi J/4}$ has determinant one on each spin fiber and satisfies

$$
R^{\mathsf T}\mathscr D_A R=J\mathscr D_A.
\tag{3}
$$

Hence that change also leaves the finite normalized Pfaffian unchanged. The proof below works with the real skew matrix $\mathscr D_A$; its normalized result applies to these actual Majorana conventions. The overall phase is fixed once by the positive free NSNS thermal amplitude.

No mass term is included in (2). In particular the massless anticommutation with $J$ must not be asserted for the full massive Majorana quadratic matrix.

## Finite real-to-complex Pfaffian identity

Let $H$ be a finite real Euclidean space with an orthogonal complex structure $J$. Regard it as a complex Hilbert space $H_J$. If a real skew operator $D$ anticommutes with $J$, then in complex coordinates

$$
Dz=B\overline z,
\qquad B^{\mathsf T}=-B.
\tag{4}
$$

Indeed, write $B=A+iC$ with real $A,C$. In a real basis ordered as all real coordinates followed by all imaginary coordinates,

$$
D=\begin{pmatrix}A&C\\C&-A\end{pmatrix},
\qquad A^{\mathsf T}=-A,\quad C^{\mathsf T}=-C.
\tag{5}
$$

If $\dim_{\mathbb C}H_J=2m$, skew unitary congruence reduces $B$ to $m$ blocks $\left(\begin{smallmatrix}0&\lambda_j\\-\lambda_j&0\end{smallmatrix}\right)$ with $\lambda_j\geq0$. The real determinant of the corresponding complex-unitary change of coordinates is positive. Computing on these blocks gives

$$
\operatorname{Pf}_{\mathbb R}(D)
=(-1)^m\left|\operatorname{Pf}_{\mathbb C}(B)\right|^2
\tag{6}
$$

in the all-real-then-all-imaginary ordering. Passing to the complex orientation

$$
(e_1,Je_1,e_2,Je_2,\ldots,e_{2m},Je_{2m})
$$

contributes the same factor $(-1)^m$. Thus in that orientation

$$
\boxed{\operatorname{Pf}_{\mathbb R,J}(D)
=\left|\operatorname{Pf}_{\mathbb C}(B)\right|^2\geq0.}
\tag{7}
$$

The identity includes singular matrices. If the complex dimension is odd, $B$ is singular and the real Pfaffian is identically zero. This parity condition is essential.

## Compatible NSNS cutoff

Choose free-frequency projections $E_Q$ that are real, spin-independent, and invariant under momentum reversal. They commute with $J$ and preserve the NSNS boundary conditions. Both isotropic spectral cutoffs and cofinal rectangular cutoffs can be chosen this way. Put

$$
D_{A,Q}=E_Q\mathscr D_AE_Q\big|_{E_QH}.
\tag{8}
$$

The compressed operator retains (2). Every scalar NSNS momentum belongs to a distinct pair $p,-p$; there is no zero momentum. Consequently the real scalar cutoff dimension is $2M_Q$ for an integer $M_Q$, and

$$
\dim_{\mathbb R}E_QH=4M_Qd,
\qquad
\dim_{\mathbb C}(E_QH)_J=2M_Qd.
\tag{9}
$$

The complex dimension is even for every $N\geq2$. The compressed free operator $D_{0,Q}$ is invertible. Therefore (6) or (7) gives the exact ratio

$$
\boxed{\displaystyle
\frac{\operatorname{Pf}(iD_{A,Q})}
{\operatorname{Pf}(iD_{0,Q})}
=\frac{\operatorname{Pf}(D_{A,Q})}
{\operatorname{Pf}(D_{0,Q})}
=\left|\frac{\operatorname{Pf}_{\mathbb C}(B_{A,Q})}
{\operatorname{Pf}_{\mathbb C}(B_{0,Q})}\right|^2
\geq0.}
\tag{10}
$$

This is a polynomial Pfaffian identity with a fixed nonzero denominator. It does not follow by selecting a square-root branch after computing the Dirac determinant. At a zero it remains valid and permits no sign change.

A free-frequency cutoff need not be gauge covariant at finite $Q$. Equation (10) proves its sign property; gauge covariance of the renormalized scalar amplitude still uses the matched smooth vector-gauge convention. Real local subtraction factors are positive and cannot change (10)'s orientation.

## Continuum line and zero crossing

The finite identity has an intrinsic spectral-window version. For a smooth connection choose a cutoff $\Lambda$ outside the spectrum of $-\mathscr D_A^2$ and use its finite low-energy space

$$
H_\Lambda(A)=1_{[0,\Lambda]}(-\mathscr D_A^2)H.
\tag{11}
$$

It is $J$-invariant. On an invertible difference window, $J$ and $\mathscr D_A/|\mathscr D_A|$ are anticommuting orthogonal complex structures. That window is quaternionic, so its complex dimension relative to $J$ is even. Its real Pfaffian factor in (7) is strictly positive. When the spectral window is enlarged, the determinant-line transition is multiplication by precisely such an invertible-window factor. Hence the $J$ complex orientations agree on every overlap.

This constructs the positive orientation of the real Pfaffian line, including neighborhoods where the kernel changes. A gauge transformation in the real adjoint representation commutes with $J$ and preserves each transported complex orientation. Thus no extra sign is introduced by changing a gauge frame on the same spin and gauge bundle. The anti-linear skew-Fredholm and quaternionic-window mechanism is the one in [Atiyah, *Riemann surfaces and spin structures*, Lemma 1.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/atiyahspin.pdf).

The parity

$$
\nu=\dim_{\mathbb C}(\ker\mathscr D_A,J)\pmod2
\tag{12}
$$

is constant under smooth connection changes. For the ordinary NSNS bundle it is zero, because the free operator is invertible. Its kernel can therefore appear only in real dimensions divisible by four. In particular, all low-energy spaces (11) have even complex dimension in this component, and their finite Pfaffian sections are nonnegative in the compatible orientations.

Normalize the smooth closed Majorana amplitude by its positive free value and retain the real smooth counterterm convention of [massless-determinant-amplitude.md](massless-determinant-amplitude.md). The resulting conclusion is

$$
\boxed{\displaystyle
W_{M,\mathrm{sm}}(A)\geq0,
\qquad
W_{M,\mathrm{sm}}(A)^2=\mathcal D_{\mathrm{sm}}(A),
\qquad
W_{M,\mathrm{sm}}(0)=1.}
\tag{13}
$$

Thus the ordinary smooth Dirac amplitude is nonnegative as well. Its zero set is retained. Strict positivity at every connection is neither needed nor asserted. The same nonzero-spectrum positivity is established directly for adjoint Majorana fermions in §4.1 and Appendix A of the cited adjoint-QCD paper.

## Controlled rough passage

Use the fixed ordinary NSNS datum and the same real approximants as the existing rough construction. The operator theorem in [rough-dirac-domain.md](rough-dirac-domain.md) gives norm-resolvent convergence after multiplying $\mathscr D$ by the fixed factor $i$ to make it self-adjoint. Reality and anticommutation with $J$ pass to the resolvents and their closed domains. They are not assertions that a rough gauge transformation preserves the free Sobolev domain.

For the actual scalar amplitude, write $\mathcal Q_D=2\mathcal Q_M$ and $c_{D,\epsilon}=2c_{M,\epsilon}$. The already proved convergence is

$$
e^{c_{D,\epsilon}}\mathcal D_{\mathrm{sm}}(A_\epsilon)
\longrightarrow
W_D=\det{}_3(1+K(A))e^{-q_D}
\quad\text{in probability},
\tag{14}
$$

where $q_D$ is the real centered-quadratic limit. Every approximating quantity in (14) is nonnegative by (13). Therefore $W_D\geq0$ almost surely. Positive real renormalization preserves the Majorana orientation, and continuity of the nonnegative square root gives

$$
\boxed{\displaystyle
e^{c_{M,\epsilon}}W_{M,\mathrm{sm}}(A_\epsilon)
\longrightarrow
W_M=\sqrt{W_D}
=e^{-q_D/2}\sqrt{\det{}_3(1+K(A))}
\quad\text{in probability}.}
\tag{15}
$$

In the last expression the determinant is the nonnegative real limit selected by these real approximants. In particular no absolute value is necessary, and no orientation branch must be followed through a zero. The same argument works deterministically whenever the Schatten perturbation and the real low-trace factor converge deterministically.

The weak-noise $L^p$ result also transfers with its existing scope. For nonnegative $x,y$,

$$
|\sqrt x-\sqrt y|^2\leq|x-y|.
$$

Thus an $L^p$ Dirac-amplitude estimate implies

$$
\|W_{M,\epsilon}-W_M\|_{L^{2p}}
\leq\|W_{D,\epsilon}-W_D\|_{L^p}^{1/2}.
\tag{16}
$$

The rate is halved, exactly as for the previous modulus estimate. At arbitrary coupling (15) alone does not establish uniform integrability or convergence of expectations.

If smooth approximants are related by real adjoint gauge transformations whose torus transition functions match, and the smooth scalar amplitudes obey the matched gauge identity, the uniformly convergent gauge transport in rough-dirac-domain.md transports this same orientation. No additional gauge-frame sign remains. The equality of complete scalar amplitudes and their counterterms is still required; positivity does not prove that equality for an unmatched regulator or identify a stochastic gauge law.

## Center twist and spin boundary

An ordinary SU($N$) bundle on the two-torus is topologically trivial. A PSU($N$) bundle with center obstruction $k\in H^2(T^2;\mathbb Z_N)$ is different data, even though the adjoint representation is insensitive to the central element pointwise.

For clarity, the map on fundamental groups can be computed without rank enumeration. A representative of the generator of $\pi_1(\mathrm{PSU}(N))$ is the SU($N$) path

$$
g(t)=\operatorname{diag}
\left(e^{i(N-1)t/N},e^{-it/N},\ldots,e^{-it/N}\right),
\qquad 0\leq t\leq2\pi.
$$

Its adjoint action rotates $N-1$ real root planes once. Consequently its image in $\pi_1(\mathrm{SO}(d))$ is $N-1$ modulo two. The torus mod-two index is therefore

$$
\boxed{\displaystyle
\nu(s,k)=
\begin{cases}
\operatorname{Arf}(s)+k\pmod2,&N\text{ even},\\
0,&N\text{ odd}.
\end{cases}}
\tag{17}
$$

This is the adjoint torus index of [Cherman–Jacobson–Tanizaki–Ünsal, Theorem 2, equation (4.20)](https://arxiv.org/pdf/1908.09858). Here $\operatorname{Arf}(s)=1$ only for the torus spin structure periodic on both cycles. In particular ordinary NSNS has $k=0$ and $\nu=0$ at every rank. For even $N$ and odd center flux, NSNS has $\nu=1$: every massless operator then has a zero mode and the uninserted closed massless amplitude vanishes identically. This is a zero-mode statement, not a sign-changing branch of the ordinary amplitude.

Equation (17) also explains why a mass-sign or discrete-chiral comparison can retain a mod-two phase even though the ordinary massless amplitude is nonnegative. Changing spin structure, inserting fermion parity, or changing center-bundle transitions is not a continuation in the fixed ordinary NSNS connection space. Relative normalizations between such components must come from the stipulated spin/gauge sewing. Zero-mode-saturating minors and general source insertions are not nonnegative scalar Pfaffians of the form (10).

## Conclusion for the amplitude construction

For the ordinary fixed NSNS torus, the Pfaffian orientation gap in the earlier modulus statement is removed: equations (13) and (15) identify its limit with the canonically free-positive adjoint-Majorana amplitude itself. This uses the real adjoint operator, the even compatible cutoff, and the actual positive orientation of its continuum line.

The construction still requires the existing rough representative and its matched real subtraction. It adds no torus-gluing theorem to a cut-square gauge, no all-coupling integrability estimate, and no assertion for a network with electric-center, spin, or source junction insertions.
