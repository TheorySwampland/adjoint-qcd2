# Fundamental cap kernel

Status: new all-rank categorical calculation, 2026-11-01; awaiting independent review. The quantum dimensions and the unitary Hecke blocks above the affine Weyl-vector object give an explicit positive circulant cap kernel. Its nonconstant Fourier spectrum is exactly a negative sine profile. Two conditional-expectation identities then evaluate capped crossings without any rank enumeration. The calculation stops before identifying these crossings with the physical mixed-induction mass coefficient: the intervening dual-leg rotation remains unresolved. The companion categorical-mass-metric.md treats Cartan normalization using an explicit reflected-sewing premise.

## Fundamental path

Work in the unitary category of integrable SU(N)$_N$ representations. Put

$$
\theta=\frac{\pi}{2N},\qquad q=e^{i\theta},\qquad
[m]=\frac{q^m-q^{-m}}{q-q^{-1}}=\frac{\sin(m\theta)}{\sin\theta},
\qquad d_f=[N]=\csc\theta.
\tag{1}
$$

Let $\rho$ have all $N$ affine Dynkin labels equal to one. Index those labels cyclically. Fusion with the minuscule fundamental moves one unit between adjacent affine labels, so

$$
\rho\star f=\bigoplus_{i\in\mathbb Z_N}a_i,
\qquad a_i=\rho-e_i+e_{i+1}.
\tag{2}
$$

The simple current rotates these $N$ channels, hence their quantum dimensions are equal. Quantum-dimension multiplicativity gives

$$
\frac{d_{a_i}}{d_\rho}=c,\qquad c=\frac{d_f}{N}.
\tag{3}
$$

After the first move $i$, label $i$ is zero. A second fundamental move therefore uses $j\ne i$. For each unordered pair $\{i,j\}$, its two orders reach the same object

$$
b_{ij}=\rho-e_i+e_{i+1}-e_j+e_{j+1}.
\tag{4}
$$

No other unordered pair has this affine label: equality would say that the difference of the two indicator vectors is invariant under a cyclic shift, hence constant; its zero sum makes it zero. Consequently

$$
\operatorname{End}(\rho\star f)\cong\mathbb C^N,
\qquad
\operatorname{End}(\rho\star f\star f)
\cong\bigoplus_{i<j}M_2(\mathbb C).
\tag{5}
$$

The formulas include $N=2$. They do not require treating that rank as a separate computation.

## Quantum dimension

Define, for $d\in\mathbb Z_N$,

$$
b_d=
\begin{cases}
0,&d=0,\\[2pt]
\displaystyle\frac{[2d]^2}{[2d-1][2d+1]},&1\leq d<N.
\end{cases}
\tag{6}
$$

Then

$$
\boxed{\qquad
\frac{d_{b_{ij}}}{d_\rho}=c^2b_{j-i}.
\qquad}
\tag{7}
$$

Here is the Weyl-product calculation. Use the finite partition for $\rho$, with row lengths $N-r$, $1\leq r\leq N$. The shifted row coordinates have separation $D=2(s-r)$ between rows $r<s$. A fundamental move adds one box to a row, with a full column removed when needed to return to the SU(N) convention. In the quantum Weyl dimension product, the mutual root factor for these two rows changes by $[D+1]/[D]$ when only the first row is incremented, and by $[D-1]/[D]$ when only the second is incremented. If both rows are incremented, their mutual factor is unchanged. Every other root factor is the product of its two separate changes. Thus the ratio between the double increment and the product of the two single-increment ratios is

$$
\frac{[D]^2}{[D-1][D+1]}.
$$

Both single-increment ratios equal $c$ by (3), proving (7). This argument uses the ordinary quantum Weyl product on the allowed alcove paths; it introduces no reflected or forbidden path.

All factors in (6) are positive, and $b_{N-d}=b_d$. In trigonometric form,

$$
b_d=
\frac{\sin^2(\pi d/N)}
{\sin(\pi d/N-\theta)\sin(\pi d/N+\theta)}.
\tag{8}
$$

Fusion from any fixed $a_i$ gives the first normalization check:

$$
\sum_{j\ne i}d_{b_{ij}}=d_{a_i}d_f
\quad\Longrightarrow\quad
\sum_{d=0}^{N-1}b_d=N.
\tag{9}
$$

## Fourier transform

Let $\zeta=e^{2\pi i/N}$ and define $\widehat b_h=\sum_d b_d\zeta^{-hd}$. The exact answer is

$$
\boxed{\qquad
\widehat b_0=N,
\qquad
\widehat b_h=-N\tan\theta\sin\frac{\pi h}{N},
\quad 1\leq h<N.
\qquad}
\tag{10}
$$

The proof begins with the identity

$$
b_d=1+\frac{\tan\theta}{2}
\left[
\cot\left(\frac{\pi d}{N}-\theta\right)
-\cot\left(\frac{\pi d}{N}+\theta\right)
\right].
\tag{11}
$$

It also holds at $d=0$, where the right side is zero. For real $a\notin\mathbb Z$, the finite cotangent transform is

$$
\sum_{d=0}^{N-1}\cot\frac{\pi(d+a)}N\,\zeta^{-hd}
=
\begin{cases}
N\cot(\pi a),&h=0,\\[2pt]
N e^{2\pi iha/N}\bigl(\cot(\pi a)-i\bigr),&1\leq h<N.
\end{cases}
\tag{12}
$$

For completeness, set $t=e^{2\pi ia/N}$ and use $\cot x=i-2i/(1-e^{2ix})$. The finite geometric-series identity

$$
\sum_{d=0}^{N-1}\frac{\zeta^{-hd}}{1-t\zeta^d}
=\frac{Nt^h}{1-t^N},\qquad 0\leq h<N,
$$

first holds for $|t|<1$ and then by rational continuation whenever its denominator is nonzero. It gives (12). At $a=-1/2$ and $a=1/2$, the difference of the nonconstant transforms in (12) is

$$
-iN\left(e^{-\pi ih/N}-e^{\pi ih/N}\right)
=-2N\sin\frac{\pi h}{N}.
$$

Substitution in (11) proves (10), including the constant mode.

Thus $p_d=b_d/N$ is a positive, zero-diagonal stochastic circulant kernel. Its nonconstant eigenvalues are $-\tan\theta\sin(\pi h/N)$. If $S$ is the cyclic shift, $P_0$ is the constant-vector projection, and $\Delta=2I-S-S^\dagger$, this can also be written

$$
(p_{j-i})_{i,j}=P_0-\frac{\tan\theta}{2}\sqrt\Delta.
\tag{13}
$$

Equation (13) identifies a specific categorical dimension kernel with the cyclic square-root Laplacian. It does not identify that kernel with a physical tension operator.

## Hecke block

Use the two ordered paths $|i,j\rangle$, $|j,i\rangle$ in the block $b_{ij}$, with $i<j$ and $D=2(j-i)$. In a unitary path gauge, the Hecke-normalized fundamental braid has the block

$$
R_{ij}=
\begin{pmatrix}
q^D/[D] & \sqrt{[D-1][D+1]}/[D]\\
\sqrt{[D-1][D+1]}/[D] & -q^{-D}/[D]
\end{pmatrix}.
\tag{14}
$$

This is the usual seminormal fundamental Hecke block, with axial distance equal to the difference of the contents of the two added boxes. For the staircase those contents differ by $2(j-i)$. The Hecke convention is

$$
R-R^{-1}=(q-q^{-1})I,
\qquad\operatorname{spec}R_{ij}=\{q,-q^{-1}\}.
\tag{15}
$$

The quantum-number identity $[D-1][D+1]=[D]^2-1$ and $q=e^{i\theta}$ verify directly that (14) is unitary and obeys (15). Reversing the ordering of the two paths changes the sign of $D$ in the diagonal formula. The squared moduli are

$$
|(R_{ij})_{ii}|^2=\frac1{[D]^2},
\qquad
|(R_{ij})_{ij}|^2=1-\frac1{[D]^2}=\frac1{b_{j-i}}.
\tag{16}
$$

The braid is Hecke normalized. The ribbon braiding of SU(N) can carry a common framing phase relative to (14); that phase must be retained when comparing a crossing without its adjoint to a physical diagram. It cancels in conjugation by $R$.

The underlying seminormal construction is the standard fundamental quantum-group/Hecke path representation; see, for example, [Ram, *Seminormal representations of Weyl groups and Iwahori–Hecke algebras*, §3](https://arxiv.org/abs/math/9511223). Only its two-path block is used here. The formulas above give the specialized normalization and direct algebraic checks needed in this calculation.

## Conditional expectation

Let

$$
\mathcal A=\operatorname{End}(\rho\star f),
\qquad
\mathcal B=\operatorname{End}(\rho\star f\star f),
$$

with inclusion $a\mapsto a\otimes1_f$. An element $a\in\mathcal A$ is a vector $(a_i)$ and acts in block $ij$ as $\operatorname{diag}(a_i,a_j)$. The normalized categorical traces are

$$
\operatorname{tr}_{\mathcal A}(a)=\frac1N\sum_i a_i,
\qquad
\operatorname{tr}_{\mathcal B}(X)
=\sum_{i<j}\frac{b_{j-i}}{N^2}\operatorname{Tr}_2(X_{ij}).
\tag{17}
$$

The trace-preserving conditional expectation $E:\mathcal B\to\mathcal A$ therefore satisfies

$$
E(X)_i=\sum_{j\ne i}\frac{b_{j-i}}N(X_{ij})_{ii}.
\tag{18}
$$

Its weights are the actual quantum-dimension ratios $d_{b_{ij}}/(d_{a_i}d_f)$; they are not ordinary matrix multiplicities. Write $\langle a\rangle=N^{-1}\sum_i a_i$.

The first exact identity is

$$
\boxed{\qquad E\bigl(R(a\otimes1)R^\dagger\bigr)
=\langle a\rangle I.\qquad}
\tag{19}
$$

Indeed, the coefficient of $a_j$ in output $i$, for $j\ne i$, is $b_{j-i}/N$ times the off-diagonal squared modulus $1/b_{j-i}$, namely $1/N$. The coefficient of $a_i$ is

$$
\frac1N\sum_{d\ne0}\frac{b_d}{[2d]^2}
=\frac1N\sum_{d\ne0}(b_d-1)=\frac1N,
$$

by (9). This proves complete averaging.

The second identity, which is not a completely positive conjugation, is

$$
\boxed{\qquad E\bigl(R(a\otimes1)R\bigr)
=\langle a\rangle I-2\sin^2\theta\,a.\qquad}
\tag{20}
$$

The off-diagonal path contribution again gives $a_j/N$. For fixed $i$, the remaining diagonal coefficient is

$$
\frac1N\sum_{d\ne0}(b_d-1)\zeta^d
=\frac1N-2\sin^2\theta.
\tag{21}
$$

To obtain (21), use (10) at $h=N-1$, together with $\sum_{d\ne0}\zeta^d=-1$ and $\tan\theta\sin(\pi/N)=2\sin^2\theta$. Combining that diagonal coefficient with the off-diagonal sum proves (20). In particular $E(R^2)=\cos(2\theta)I$.

The single-crossing caps are also explicit. With $\delta=q-q^{-1}=2i\sin\theta$,

$$
\boxed{\qquad E(R)=\frac\delta2 I,\qquad
E(R^{-1})=-\frac\delta2 I.\qquad}
\tag{21a}
$$

Indeed, the $i$th diagonal expectation is $N^{-1}\sum_{d\ne0}b_dq^{2d}/[2d]$. Pair $d$ with $N-d$. Since $q^{2N}=-1$, their two diagonal braid coefficients sum to $\delta$, while their weights $b_d$ agree. If $N$ is even, the unpaired term $d=N/2$ already has coefficient $\delta/2$. Equation (9) therefore gives $E(R)=\delta I/2$. The inverse identity follows from (15). These caps are nonzero; a skein expansion cannot discard a linear crossing term merely because it contains only one crossing.

By bimodularity and trace preservation, (20) has the polarized form

$$
\boxed{\quad
\operatorname{tr}_{\mathcal B}\bigl((a\otimes1)R(b\otimes1)R(c\otimes1)\bigr)
=\langle ac\rangle\langle b\rangle
-2\sin^2\theta\,\langle abc\rangle.
\quad}
\tag{22}
$$

For Fourier diagonal elements $D_h(i)=\zeta^{hi}$ and $h\ne0$, this gives

$$
\operatorname{tr}_{\mathcal B}
\bigl((D_{-b}\otimes1)R(D_h\otimes1)R(D_{-\ell}\otimes1)\bigr)
=-2\sin^2\theta\,\delta_{h,b+\ell\;({\rm mod}\;N)}.
\tag{23}
$$

Equations (19)–(23) are actual evaluated capped Hecke expressions. They use no assumed infrared dynamics.

## Remaining identification

The mixed-induction mass coefficient in [source-mass-channel.md](source-mass-channel.md) contains $\bar f\otimes f$ and a mixed over/under crossing of an adjoint field. Equations (19)–(23) concern two parallel fundamental legs with a categorical conditional expectation. Passing between these expressions requires an explicit Frobenius rotation of the dual legs, including the middle $f$–$\bar f$ crossing, evaluation and coevaluation normalizations, and ribbon phases. No equality between (22) and the desired physical cup column has been proved here.

In particular, comparing the mixed crossing with a uniformly braided crossing by the Hecke skein relation produces linear cap terms as well as a double smoothing. The linear caps can be nonzero by (21a). Their relative orientations and their positions with respect to the three path insertions must be identified before asserting cancellation. The present calculation does not supply that oriented diagram identity or any nonvanishing statement for an off-diagonal physical mass coefficient.

There is a separate normalization issue. Under the Frobenius identification of $\operatorname{Hom}(\rho,\rho\bar f f)$ with the fundamental path algebra, the cup is the normalized constant vector and the adjoint channel is its orthogonal complement. A categorical Fourier basis is therefore available. The physical intertwiners instead use the Cartan zero-mode normalization fixed in the inherited mass-matrix construction. If their relation is $y_h=\tau_h\widetilde y_h$, then a recoupling coefficient transforms by

$$
C^{bh}_{\mathrm{physical}}
=\frac{\tau_h}{\tau_b}C^{bh}_{\mathrm{categorical}}.
\tag{24}
$$

In a conjugation-compatible convention, a proposed exchange ratio between the coefficients with indices $(-v,u)$ and $(-u,v)$ consequently acquires $|\tau_u|^2/|\tau_v|^2$. The sine spectrum in (10) does not itself prove that these normalization squares are proportional to sine. The companion [categorical mass-metric argument](categorical-mass-metric.md) identifies those squares using the canonical reflected current pairing and the existing Cardy minima. That distinct sewing premise must remain visible; it is not a consequence of the dimension kernel.

The remaining oriented skein step also cannot be dropped. Put $\delta=q-q^{-1}$. Replacing the mixed crossings by positively oriented crossings produces two linear terms in $\delta$ and a double smoothing proportional to $\delta^2$. The single-crossing caps obey $E(R)=\delta I/2$ and $E(R^{-1})=-\delta I/2$, from the same path blocks and their conjugates. Therefore tracelessness of the Fourier insertions does not make both linear terms vanish. Their cancellation requires the actual dual-leg rotation to supply the appropriate opposite orientations and signs. This has not been established here. In particular, the evaluated positive cap kernel does not yet prove that any physical recoupling edge is nonzero.

The follow-up [oriented mass-cap theorem](oriented-mass-cap.md) bypasses this unresolved cancellation for the purpose of connectivity. It evaluates the sum of the two monodromy orientations spectrally and identifies inverse orientation with the conjugate source by a typed Yang–Baxter identity. This proves a nonzero bound for reflected edge pairs and the folded graph's completeness. It does not evaluate the individual coefficients by the tentative parallel-cap identification discussed here.
