# The fourth current coefficient with two cutoffs

Status: a uniform two-cutoff estimate for the complete fourth-order coefficient of the untwisted NSNS affine-matter functional after Gaussian gauge-source averaging. It includes the connected four-current contribution and the polarization ring. The connected spatial tail is \(O((1+\log R)/R)\), uniformly in positive temporal pair smoothing. This controls the first nonlinear term left open in [two-cutoff-current-scalar.md](two-cutoff-current-scalar.md). It does not sum the full interacting expansion or identify the gauge-averaged functional with both canonical transfer orientations.

## Reference functional

Fix \(N\geq2\), \(\beta,L>0\), and put

$$
\kappa=\frac{2\pi}{L},\qquad d=N^2-1,
\qquad F=\kappa(L_{0,L}+L_{0,R}-c/12).
\tag{1}
$$

The reference state is a finite positive sum of left/right integrable current-module traces, with a bounded positive insertion \(B\) commuting with both current algebras. This includes the ordinary NSNS matter trace with \(B=D_\lambda^\dagger D_\lambda\), and the untwisted free-current trace of a finite induced source. Normalize by \(\operatorname{Tr}(Be^{-\beta F})>0\).

Let \(Q_n^a=J_{n,L}^a+\bar J_{-n,R}^a\). Use real Gaussian sources expressed in complex modes, \(\xi_{-n}=\overline{\xi_n}\), with covariance

$$
\mathbb E\,\xi_n^a(t)\xi_m^b(s)
=\delta^{ab}\delta_{n,-m}\frac{\chi_R(n)}{n^2}K_{n,S}(t-s),
\qquad n,m\ne0.
\tag{2}
$$

Each \(K_{n,S}\) is even, nonnegative and periodic, and has integral at most one. For a separable temporal cutoff it is independent of \(n\) and has Fourier multiplier \(0\leq\chi_S(\omega_j)\leq1\). Gaussian heat smoothing and Ornstein–Uhlenbeck smoothing have these properties. Mode-dependent positive kernels are also allowed in the four-current estimate below.

At finite cutoffs define the perturbative coefficients of

$$
\mathfrak Z_{R,S}(\gamma)
=\mathbb E_\xi\left\langle
\mathcal T\exp\left(i\sqrt\gamma
\int_0^\beta\sum_{n\ne0,a}\xi_n^a(t)Q_{-n}^a(t)\,dt\right)
\right\rangle.
\tag{3}
$$

The normalization is chosen so that temporally white noise gives the interaction \(\gamma\sum_{n>0}n^{-2}Q_{-n}\cdot Q_n\). The vector-current central terms cancel, so reversing the same-color opposite-mode pair does not change that quadratic generator. Finite-order coefficients of (3) are well defined by thermal current moments. No convergence of its infinite power series is assumed.

The common scalar from two-cutoff-current-scalar.md multiplies (3) by an exponential linear in \(\gamma\). It changes the coefficient of \(\gamma\) in \(\log\mathfrak Z\), but not its coefficient of \(\gamma^2\). Thus the calculation below uses the matched scalar convention without introducing another subtraction at fourth order.

## Exact Gaussian combinatorics

Use a combined index for mode, color and time, and write \(\Gamma\) for the covariance (2), \(C_2\) for the matter two-point function, and \(C_{4,c}\) for the time-ordered matter fourth cumulant. The latter subtracts all three ordered two-point products. Since the one-point function vanishes, Gaussian Wick expansion gives

$$
\boxed{\begin{aligned}
\log\mathfrak Z_{R,S}(\gamma)
={}&-\frac\gamma2\operatorname{Tr}(\Gamma C_2)\\
&+\gamma^2\left[
\frac18\,\Gamma_{12}\Gamma_{34}C_{4,c}(1,2,3,4)
+\frac14\operatorname{Tr}(\Gamma C_2\Gamma C_2)
\right]+O(\gamma^3),
\end{aligned}}
\tag{4}
$$

where repeated combined indices are integrated and summed. Equation (4) is an identity of the finite-order coefficients, not an asserted analytic remainder bound uniform in the cutoffs.

To check its normalization, the fourth moment of the Gaussian source has three pairings, giving \(3/4!=1/8\) after relabeling the symmetric time-ordered variables. Inserting \(C_4=C_{4,c}+C_2C_2+C_2C_2+C_2C_2\), the disconnected product \((\operatorname{Tr}\Gamma C_2)^2/8\) cancels the square of the second-order term in the logarithm. The two remaining products give the ring coefficient \(1/4\). A common vacuum scalar does not remove this ring.

## The non-Abelian current coefficient

The complete color and source dependence is computed in [four-current-ward.md](four-current-ward.md). Here is the notation needed for the cutoff bound:

$$
b=\beta\kappa,\qquad q=e^{-b},\qquad
u_r=1-q^r,\qquad
a_r=\frac{(N/2)r}{1-q^r}\quad(r\ne0),
\qquad a_0=v_0=\frac{\langle J_0^2\rangle}{d}.
\tag{5}
$$

The KMS recursion is

$$
(1-q^r)\langle J_r^aX\rangle
=\langle[J_r^a,X]\rangle.
\tag{6}
$$

Writing \(G_N=C_Ad=N(N^2-1)\) and \(K_{n,m}=a_{n+m}+a_{m-n}-2a_m\), the three positive-frequency representatives have the exact color-contracted fourth cumulants

$$
\begin{aligned}
\mathcal A_{n,m}
&=G_N\frac{q^nK_{n,m}}{u_n^2},\\
\mathcal X_{n,m}
&=G_N\frac{q^na_{n+m}+a_{m-n}-(1+q^n)a_m}{u_n^2},\\
\mathcal N_{n,m}
&=G_N\frac{K_{n,m}}{u_n^2},
\end{aligned}
\tag{7}
$$

for orders \((n,-n,m,-m)\), \((n,m,-n,-m)\), and \((n,m,-m,-n)\), respectively. The oppositely oriented nested word \((n,-m,m,-n)\) has the same connected coefficient \(\mathcal N_{n,m}\); its time exponential is different and must be retained.

All central Wick products and the resonant terms \(n=\pm m\) are included in the derivation. For nonzero paired modes, source dependence enters only through \(v_0\) at resonance. It is a genuine thermal zero-mode Casimir, not the formal limit \(N/(2b)\) of the nonzero-mode formula. The Sugawara inequality makes it finite in the stated finite source traces.

For the vector current, the connected fourth cumulant is the sum of the pure-left and pure-right ones. Mixed two-plus-two terms cancel even for correlated left/right module multiplicities: each nonzero-mode two-point function is universal within every module. The two source constants \(v_{0,L},v_{0,R}\) are retained, and the right contribution uses the reversed mode signs.

## Why temporal ordering supplies the missing power

The crossing term in (7) satisfies

$$
|\mathcal X_{n,m}|
\leq C_{N,b}\bigl(\min(n,m)+1+v_0\delta_{n,m}\bigr).
\tag{8}
$$

The adjacent term is bounded by the same expression without \(\min(n,m)\). A nested term can grow as \((n-m)_+\), so an absolute bound on the current coefficient before time integration is insufficient.

For a positive nested word let \(r\) be the outer pair span and \(s\leq r\) the inner span. The allowed placement of the inner pair has length \(r-s\). Consequently its ordered integral is bounded by

$$
\begin{aligned}
I_{n,m}^{\rm nest}
&\leq\beta\int_0^\beta dr\,K_{n,S}(r)e^{-\kappa nr}
\int_0^r ds\,(r-s)K_{m,S}(s)e^{-\kappa ms}\\
&\leq\frac{\beta}{e\kappa n}.
\end{aligned}
\tag{9}
$$

Only positivity and the two kernel mass bounds are used. The extra \(1/n\) cancels the dangerous outer-mode growth in (7).

For the oppositely oriented nested word, cyclic KMS rebasing lets the larger frequency be the outer one, say \(n\geq m\). Its placement factor is

$$
(r-s)e^{-\kappa n(r-s)-\kappa(n-m)s}
\leq\frac1{e\kappa n}.
\tag{10}
$$

The KMS factor from moving the time cut is canceled by the change of the time exponential; periodicity and evenness leave the pair kernels unchanged. This is why that rebasing is legitimate, rather than a replacement of a thermally suppressed coefficient by its vacuum value. The explicit six-word classification is given in four-current-ward.md.

For adjacent and crossing words, the unrestricted pair-kernel integral is at most \(\beta^2\). Combining (8)–(10) over all permutations and frequency orientations gives

$$
\sum_{\max(n,m)>R}\frac{
\left|\text{integrated connected contribution}\right|}{n^2m^2}
\leq C_{N,\beta,L,B}
\left[\frac{1+\log R}{R}
+\frac{v_{0,L}+v_{0,R}}{R^3}\right].
\tag{11}
$$

The constant is independent of the temporal smoothing. The logarithm comes from \(\sum_{m\leq n}m/m^2=H_n\), followed by \(\sum_{n>R}H_n/n^2\); the two nested classes individually have an \(O(R^{-1})\) bound without it. This proves the uniform connected four-current tail, rather than inferring it from superficial power counting.

## The polarization ring is also uniform

Let \(\chi_{n,S}(\omega_j)\) be the Fourier multiplier of \(K_{n,S}\). Positivity of the Gaussian covariance and the nonnegative kernel mass bound give \(0\leq\chi_{n,S}\leq1\). The exact two-current formula of two-cutoff-current-scalar.md gives the covariance-composed eigenvalue, for each color and each signed nonzero spatial mode,

$$
\lambda_{n,j}
=\frac{N\kappa\,\chi_R(n)\chi_{n,S}(\omega_j)}
{\kappa^2n^2+\omega_j^2},
\qquad \omega_j=\frac{2\pi j}{\beta}.
\tag{12}
$$

There are two real spatial components for each \(n>0\). Thus the ring in (4) is exactly

$$
\frac{\gamma^2}{4}\operatorname{Tr}(\Gamma C_2)^2
=\frac{\gamma^2dN^2\kappa^2}{2}
\sum_{n>0}\sum_{j\in\mathbb Z}
\frac{\chi_R(n)^2\chi_{n,S}(\omega_j)^2}
{(\kappa^2n^2+\omega_j^2)^2}.
\tag{13}
$$

The source coefficients drop out because the nonzero-mode two-point function is universal. Its tail is bounded by the unsmoothed Matsubara sum, including when the temporal smoothing depends on the spatial mode. Differentiating the elementary coth sum gives

$$
\sum_{j\in\mathbb Z}\frac1{(E^2+\omega_j^2)^2}
=\frac\beta{4E^3}\coth\frac{\beta E}{2}
+\frac{\beta^2}{8E^2}\operatorname{csch}^2\frac{\beta E}{2}.
\tag{14}
$$

At fixed \(\beta,L\), this is \(O(n^{-3})\) for \(E=\kappa n\). Hence the ring has a uniform \(O(R^{-2})\) hard spatial tail. Gaussian spatial multipliers give \(O((1+\log R)/R^2)\) by splitting at \(n=R\). No additional scalar subtraction is needed for (13).

## The joint fourth-order limit

At fixed spatial cutoff, let the even positive kernels tend to the periodic delta distribution. The fourth-order moments have a definite symmetric coincidence prescription. Away from equality of the two pair centers, exchanging the two operators within one contracted pair changes the chiral moment only by a central lower-point term; that term cancels in the connected fourth cumulant. The vector opposite-mode, same-color quadratic pair also has zero commutator. The pair-center coincidence set has zero two-dimensional time measure, and all moments are bounded at fixed mode cutoff.

One may therefore remove the temporal smoothing at this fixed order by first excluding a small neighborhood of coincident pair centers, taking the approximate-identity limit on its complement, and then shrinking the neighborhood. This is the fourth-order form of the symmetric white-noise/canonical transfer prescription; it does not assert convergence of the full stochastic exponential.

The uniform bounds (11) and (14) then permit the spatial cutoff to be removed independently. The complete coefficient of \(\gamma^2\) in the renormalized logarithm has a joint two-cutoff limit for the stated untwisted current reference. Its connected high-mode error is \(O((1+\log R)/R)\), and its ring error is smaller. The same coefficient is obtained by taking the canonical temporal limit first.

## A summable higher-order family

All connected Gaussian diagrams built only from the universal matter two-point block are rings. This particular higher-order family can be summed, although the full non-Abelian expansion has additional vertices.

Write \(A_{R,S}=\Gamma C_2\) in the diagonal Fourier basis of (12). Its eigenvalues are nonnegative, bounded by \(N/\kappa\), and obey the uniform Hilbert–Schmidt estimate supplied by (14). Define

$$
\boxed{\qquad
\mathcal R_{R,S}(\gamma)
=-\frac12\operatorname{Tr}
\left[\log(I+\gamma A_{R,S})-\gamma A_{R,S}\right].
\qquad}
\tag{15}
$$

For every real \(\gamma\geq0\), (15) is finite. The inequality

$$
0\leq x-\log(1+x)\leq\frac{x^2}{2},\qquad x\geq0,
$$

dominates its summands by the same square-summable array. The logarithmic first trace has been removed in (15); its physical common scalar and finite thermal remainder are still treated by two-cutoff-current-scalar.md.

For \(|\gamma|<\kappa/N\), the absolutely convergent series is

$$
\mathcal R_{R,S}(\gamma)
=\sum_{r\geq2}\frac{(-1)^r\gamma^r}{2r}
\operatorname{Tr}(A_{R,S}^{,r}).
\tag{16}
$$

Its \(r=2\) term is exactly (13). The bound
\(\operatorname{Tr}|A|^r\leq\|A\|^{r-2}\|A\|_2^2\)
proves convergence uniformly in the cutoffs on smaller coupling disks. For real \(\gamma\geq0\), no small-coupling assumption is needed in (15).

With a hard spatial cutoff, positivity gives the explicit uniform tail

$$
0\leq\mathcal R_{\infty,S}(\gamma)-\mathcal R_{R,S}(\gamma)
\leq\frac{\gamma^2}{4}
\sum_{|n|>R,a,j}\lambda_{n,j}^2
=O_{N,\beta,L}(\gamma^2R^{-2}).
\tag{17}
$$

For Gaussian spatial multipliers the bound is \(O(\gamma^2(1+\log R)/R^2)\). Pointwise removal of a temporal approximate identity then converges by the same square-summable dominating array. Thus this complete ring family has a joint two-cutoff limit, uniformly on compact subsets of nonnegative coupling and on smaller holomorphic disks in (16).

This is a sum of one specified family of contributions to the actual current expansion. It does not replace the non-Abelian currents by Gaussian currents or identify (15) with the entire logarithm of (3).

## Remaining higher-current vertex

The next orders contain additional structures beyond (15): higher connected matter-current cumulants and products such as two connected three-current blocks joined by gauge covariances. The exact Ward recursion (6) can compute each finite-order coefficient, but it introduces many commutator trees and higher zero-mode Casimir moments when partial mode sums vanish. The four-current estimate does not bound the sum of those trees uniformly in their number.

In particular, the bounds above provide no \(r\)-independent constant \(A\) for a majorant \(|c_r(R,S)|\leq A^r\), nor a normal-family bound on a nonzero complex coupling disk. A factorial estimate from thermal moments alone would not suffice for an ordinary convergent power series. No such summable recursive bound has been established in this batch.

The calculation is also an untwisted matter reference at fixed free current geometry. It is not yet uniform over arbitrary holonomy-dependent gauge histories, and it has not inserted the physical Gauss projector into the Ward recursion. Center-twined amplitudes require their actual background and rotated boundary data; their Fourier combination cannot be replaced by the untwisted trace. The rotor and the common finite local scalar convention remain part of the full Euclidean matching problem.

The definite advance is that the first non-Abelian connected multitime term left open in the previous batch is now controlled, with its resonant source coefficient, all time-order classes, and the separate Gaussian polarization ring retained. The full interacting common-network limit and the quarter-turn theorem remain open.
