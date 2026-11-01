# Thermal four-current Ward formula

Status: an exact all-rank calculation in an untwisted affine-current thermal trace, including bounded positive current-commutant insertions and finite source-module mixtures. It retains the zero-mode Casimir, both mode resonances, and every cyclic time-order class. Positive temporal pair smoothing gives a uniform integrated bound. This is the connected **matter** four-current term; the polarization-ring term in the logarithm after Gaussian gauge integration is separate.

## Thermal state and normalization

Use the current convention

$$
[J_r^a,J_s^b]
=if^{abc}J_{r+s}^c+\ell r\delta^{ab}\delta_{r+s,0},
\qquad \ell=\frac N2,
\qquad f^{acd}f^{bcd}=C_A\delta^{ab},\quad C_A=N,
$$

and put \(d=N^2-1\). Let \(q=e^{-b}\), with \(b>0\) the dimensionless thermal circumference. On a finite sum of integrable current modules take

$$
\langle X\rangle
=\frac{\operatorname{Tr}(Bq^{L_0}X)}{\operatorname{Tr}(Bq^{L_0})},
\qquad 0\leq B\in\{J_r^a:r\in\mathbb Z\}',\quad B\ne0.
\tag{1}
$$

The insertion also commutes with the Sugawara energy. A bounded neutral \(D_\lambda^*D_\lambda\) in the current commutant is covered. Affine character convergence gives the required thermal moments. This is an untwisted current trace: a nontrivial holonomy insertion or a Gauss projector that does not commute with the currents cannot be inserted into (1) without changing the Ward recursion.

Set

$$
u_r=1-q^r,
\qquad a_r=\frac{\ell r}{1-q^r}\quad(r\ne0),
\qquad
a_0=v_0:=\frac1d\left\langle\sum_aJ_0^aJ_0^a\right\rangle.
\tag{2}
$$

Thus \(a_r-a_{-r}=\ell r\). The value \(a_0\) is a source-dependent Casimir expectation, not the limit \(\ell/b\) of the nonzero-mode expression. Color invariance gives \(\langle J_0^a\rangle=0\) and \(\langle J_0^aJ_0^b\rangle=v_0\delta^{ab}\).

For a finite positive source mixture, \(v_0\) is a convex combination of the corresponding module values. It is finite; the Sugawara bound \(J_0^2\leq2NL_0\) controls it by a thermal energy moment. No uniformity in a growing source list or a vanishing thermal circumference is asserted.

## Ward recursion

Since \([L_0,J_r]=-rJ_r\), cyclicity gives, for \(r\ne0\),

$$
(1-q^r)\langle J_r^aX\rangle
=\langle[J_r^a,X]\rangle.
\tag{3}
$$

In particular,

$$
\langle J_r^aJ_s^b\rangle
=\delta_{r+s,0}\delta^{ab}a_r,
\tag{4}
$$

including \(r=s=0\) with the convention (2). If \(r+s+t=0\) and \(r\ne0\), the complete three-current formula is

$$
\boxed{\quad
\langle J_r^aJ_s^bJ_t^c\rangle
=if^{abc}\frac{a_{r+s}-a_s}{u_r}.
\quad}
\tag{5}
$$

This formula remains valid when an intermediate mode vanishes. The current whose index appears in the denominator is chosen nonzero; a cyclic move can make this choice unless all external modes vanish.

In the formulas below, connected means the fourth cumulant: all three products of ordered two-point functions are subtracted. It does not mean only the covariance of two quadratic current sums.

## Exact contracted formula

For \(n\ne0\) define

$$
K_{n,m}=a_{n+m}+a_{m-n}-2a_m.
\tag{6}
$$

Applying (3) to the first current and then (5) gives the following table:

$$
\begin{aligned}
\mathcal A_{n,m}
&:=\sum_{a,b}\langle J_n^aJ_{-n}^aJ_m^bJ_{-m}^b\rangle_c
=C_Ad\,\frac{q^n}{u_n^2}K_{n,m},\\[2mm]
\mathcal X_{n,m}
&:=\sum_{a,b}\langle J_n^aJ_m^bJ_{-n}^aJ_{-m}^b\rangle_c\\
&=C_Ad\,\frac{q^na_{n+m}+a_{m-n}-(1+q^n)a_m}{u_n^2},\\[2mm]
\mathcal N_{n,m}
&:=\sum_{a,b}\langle J_n^aJ_m^bJ_{-m}^bJ_{-n}^a\rangle_c
=C_Ad\,\frac{K_{n,m}}{u_n^2}.
\end{aligned}
\tag{7}
$$

These formulas hold for either sign of \(m\), and also for \(m=0\). For example, the adjacent recursion before simplifying its denominator is

$$
\mathcal A_{n,m}
=C_Ad\,\frac{2a_m-a_{n+m}-a_{m-n}}{u_nu_{-n}}.
$$

The factor \(u_{-n}=-q^{-n}u_n\) gives the first line of (7). Exchanging the middle two operators changes it by

$$
-\frac{C_Ad}{u_n}(a_m-a_{m-n}),
$$

which gives \(\mathcal X\). Moving the first current cyclically through the trace gives \(\mathcal N=q^{-n}\mathcal A\). Central commutator contributions in these manipulations are precisely the changes of the disconnected pair products.

For clarity, when \(n,m\ne0\) the full contracted moments are (7) plus the following disconnected terms:

| Order | Disconnected contraction |
| --- | --- |
| \(n,-n,m,-m\) | \(d^2a_na_m+d a_na_{-n}(\delta_{n,m}+\delta_{n,-m})\) |
| \(n,m,-n,-m\) | \(d^2a_na_m+d a_n^2\delta_{n,m}+d a_na_{-n}\delta_{n,-m}\) |
| \(n,m,-m,-n\) | \(d^2a_na_m+d a_n^2(\delta_{n,m}+\delta_{n,-m})\) |

The only source dependence in (7), for nonzero external pairs, occurs at \(n=\pm m\), through \(a_0=v_0\). The resonant central Wick terms have not been mistaken for a connected contribution.

At the positive resonance \(n=m>0\), useful explicit forms are

$$
\begin{aligned}
\mathcal N_{n,n}
&=\frac{C_Ad}{u_n^2}
\left(v_0-\frac{2\ell n q^n}{1-q^{2n}}\right),\\
\mathcal A_{n,n}&=q^n\mathcal N_{n,n},\\
\mathcal X_{n,n}
&=\frac{C_Ad}{u_n^2}
\left(v_0-\ell n\coth(bn)\right).
\end{aligned}
\tag{8}
$$

In the zero-temperature limit, with a finite limiting \(v_0\), these become, for \(n,m>0\),

$$
\mathcal A_{n,m}\to0,\qquad
\mathcal X_{n,m}\to C_Ad\,[v_0\delta_{n,m}-\ell\min(n,m)],
$$

$$
\mathcal N_{n,m}\to C_Ad\,[v_0\delta_{n,m}+\ell(n-m)_+].
\tag{9}
$$

For the untwisted NS vacuum, the limiting Casimir is zero. Equation (9) explains why a pointwise bound by \(\min(n,m)\) cannot hold for every ordering: the nested order has an imbalance term.

## Zero external mode

One zero pair is already included by putting \(m=0\) in (6)–(7). For instance,

$$
K_{n,0}=a_n+a_{-n}-2v_0.
$$

If all four modes vanish, a fourth zero-mode moment is needed. Put \(C_2=\sum_aJ_0^aJ_0^a\). Then the adjacent and nested connected contractions are

$$
\langle C_2^2\rangle-(d^2+2d)v_0^2,
\tag{10}
$$

whereas the crossing contraction is (10) minus \(C_A\langle C_2\rangle/2\). The latter follows from \(\sum_aJ_0^aJ_0^bJ_0^a=(C_2-C_A/2)J_0^b\). This finite soft-mode datum is not replaced by \(v_0^2\).

## Thermal bound

For \(r\ne0\), write

$$
a_r=\ell r_++h_{|r|},
\qquad h_j=\frac{\ell j}{e^{bj}-1}\leq\frac{\ell}{b}.
$$

Thus, for \(n,m>0\),

$$
|K_{n,m}-\ell(n-m)_+|
\leq\frac{4\ell}{b}+v_0\delta_{n,m}.
\tag{11}
$$

Since \(u_n\geq1-e^{-b}\) and \(nq^n\) is bounded at fixed \(b\), equations (7) give constants depending only on \(b,N\) such that

$$
\begin{aligned}
|\mathcal A_{n,m}|&\leq C_{b,N}(1+v_0\delta_{n,m}),\\
|\mathcal X_{n,m}|&\leq C_{b,N}(\min(n,m)+1+v_0\delta_{n,m}),\\
|\mathcal N_{n,m}|&\leq C_{b,N}((n-m)_++1+v_0\delta_{n,m}).
\end{aligned}
\tag{12}
$$

For the crossing estimate one may use
\(\mathcal X=\mathcal A-C_Ad(a_m-a_{m-n})/u_n\). These bounds keep the actual thermal zero-mode coefficient rather than assuming vacuum dominance.

## Cyclic ordering and positive temporal smoothing

Let \(K_n,K_m\) be nonnegative, even, periodic kernels on the thermal circle, each of integral at most one. They may depend on an arbitrary temporal smoothing parameter. Currents are bosonic even in the NSNS fermion channel, so the following cyclic argument has no fermion sign.

On a chamber \(u_1>u_2>u_3>u_4\), the mode product receives the exact factor

$$
\exp\!\left(-\sum_{j=1}^4r_ju_j\right),\qquad
\sum_jr_j=0.
\tag{13}
$$

Moving the first current across the thermal cut replaces its time by \(u_1-b\). The exponential gains \(q^{-r_1}\), while cyclicity multiplies the ordered moment by \(q^{r_1}\). These factors cancel. Each disconnected contraction has the same KMS rule, so the cancellation holds for the connected cumulant. Periodicity leaves the pair kernels unchanged; their evenness identifies either orientation of each pair.

Fixing the first token to be \(+n\), the six cyclic words are

$$
n,-n,m,-m;\quad n,-n,-m,m;\quad
n,m,-n,-m;\quad n,m,-m,-n;\quad
n,-m,-n,m;\quad n,-m,m,-n.
\tag{14}
$$

The second rotates, starting at \(+m\), to a positive nested word with labels exchanged. The fifth similarly rotates to a positive crossing word. The sixth is an oppositely oriented nested word; it is retained separately below rather than silently identified by cyclicity with a positive word.

Its equal-time connected coefficient does equal \(\mathcal N_{n,m}\). Indeed, \(K_{n,-m}=K_{n,m}\), by \(a_r-a_{-r}=\ell r\). Equivalently, swapping the adjacent same-color inner pair changes the full moment by a central two-point term, canceled by the disconnected subtraction. Also,

$$
q^n\mathcal N_{n,m}=q^m\mathcal N_{m,n}.
\tag{15}
$$

One proof of (15) is that the adjacent quadratic sums have zero total mode and commute with the thermal density, so their contracted connected trace is symmetric under exchanging \(n,m\). Equation (7) then gives (15).

For a positive nested word, let \(r\) be the outer time span and \(s\leq r\) the inner span. After summing its cyclic placements, its scalar time integral is bounded by

$$
b\int_0^b dr\,K_n(r)e^{-nr}
\int_0^r ds\,(r-s)K_m(s)e^{-ms}
\leq\frac{b}{en}.
\tag{16}
$$

The factor \(r-s\) is the allowed placement length of the inner interval. Use \((r-s)\leq r\), \(re^{-nr}\leq1/(en)\), and the two kernel mass bounds. This ordering-volume factor is essential; dropping it and using only \(L^1\) contraction would retain the spurious large imbalance.

For an oppositely oriented nested word, first choose the larger positive frequency as the outer one, say \(n\geq m\). Cyclic rebasing and (15) perform this choice without a leftover KMS factor. The analogous integrand is

$$
(r-s)\exp[-n(r-s)-(n-m)s].
$$

It is at most \(1/(en)\). The same two kernel mass bounds therefore prove (16) for this orientation as well. If the initial outer mode was smaller, the factor \(q^{m-n}\) in (15) is exactly canceled by moving the time cut, as in (13).

The adjacent positive word has bounded coefficient in (12), and the positive crossing word has the stated \(\min(n,m)\) bound. Their exponential factors are at most one. The full pair-kernel integral before ordering is at most \(b^2\), so those two classes need no further time estimate. Equations (14)–(16) cover every permutation and sign orientation of two nonzero opposite-frequency noise pairs.

Consequently the absolute sum of the smoothed connected contributions is bounded uniformly in the positive smoothing kernels by

$$
\boxed{\quad
C_{b,N}\,[\min(n,m)+1+v_0\delta_{n,m}],
\qquad n,m>0.
\quad}
\tag{17}
$$

The two nested classes separately satisfy the stronger bound \(C_{b,N}(1+v_0\delta_{n,m})\). Restoring physical time, whose mode frequency is \(\omega_n=2\pi n/L\), replaces the scalar bound \(b/(en)\) in (16) by \(\beta/(e\omega_n)\).

With the spatial Coulomb pair weights \(n^{-2}m^{-2}\), (17) gives

$$
\sum_{\max(n,m)>R}
\frac{\text{absolute smoothed connected contribution}}{n^2m^2}
\leq C_{b,N}\left[\frac{1+\log R}{R}+\frac{v_0}{R^3}\right].
\tag{18}
$$

For the nested part the logarithm is absent. The estimate follows from \(\sum_{m\leq n}m/m^2=H_n\) and \(\sum_{n>R}H_n/n^2=O((1+\log R)/R)\). This is a uniform tail bound, not a definition of the coincident-time white-noise prescription.

## Opposite chirality and scope

For \(Q_n=J_{n,L}+\bar J_{-n,R}\), with a positive finite source-module mixture and a bounded insertion commuting with both chiral current algebras, the connected four-point with nonzero external pair modes is the sum of its pure-left and pure-right contributions. Terms with an odd number in a chirality vanish. In the mixed two-plus-two term, each nonzero-mode two-point function is the universal value (4), independently of the module label; hence even correlated left/right module weights leave no connected remainder. The right contribution uses the reversed mode signs and is covered by the same cyclic estimates. External zero-mode pairs require their joint Casimir data and are not included in this last reduction.

The result concerns the affine matter trace in (1). Gaussian averaging of the gauge source adds the polarization ring built from two current two-point functions to the order-four logarithm. Equations (7) and (17) do not include that ring. Nor do these formulas assert a holonomy-twisted Ward recursion, an interacting thermal identity, a regulator rotation, or a nonzero vacuum mass response.
