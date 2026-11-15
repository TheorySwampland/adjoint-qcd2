# Infrared tightness of the canonical ground electric metric

Quantitative update, 2026-11-15: [electric-infrared-rate.md](electric-infrared-rate.md) strengthens the compactness argument below to a finite-circle power-law bound for every fixed exponent \(0<\gamma<1\), retaining the excess-density term, rotor atom and signed kernel. No endpoint exponent or spectral gap is inferred.

Date: 2026-11-15. Status: a consequence of the sharpened proper-block comparison in [exterior-electric-metric.md](exterior-electric-metric.md), within the inherited continuum construction; awaiting independent review. The complete positive electric covariance of an ordinary neutral positive tangent family cannot accumulate an atom at zero physical momentum. The proof retains translation-averaged positive-amplitude ensembles and their original electric covariance. It uses an exterior electric tangent invisible to the target coefficient channel, then the accepted bulk ground-energy limit. The conclusion includes the rotor component and applies to the positive polar moduli. It does not establish a mass gap, a rate of clustering, or a primary-affinity lower bound.

## The positive electric covariance

Fix \(N\) and \(g>0\). Begin with the normalized positive scalar current ground \(X_L\), with its original gauge bundle and common local scalar. More generally, let \(\{p_{L,j},P_{L,j}\}\) be an ensemble of normalized ordinary neutral positive physical amplitudes, with

$$
e_L=\frac1L\sum_jp_{L,j}q_{0,L}^{\rm loc}[P_{L,j}]
\longrightarrow e_*.
\tag{0}
$$

Retain the classical label \(j\), including spatial translation, and write \(X_L\) for the positive square root of this classical–quantum density. Its derivative norm means \(\sum_jp_{L,j}\|DP_{L,j}\|_2^2\). For a continuous translation record this is the integrated classical–quantum trace, not a trace-class diagonal operator on an atomless auxiliary Hilbert space. The ensemble is spatially averaged before taking local limits. The exact ground is the special one-amplitude case with \(e_L=E_*(L)/L\).

The ensemble extension of exterior-electric-metric.md gives the coefficient-one comparison for precisely this class. Extensive stability and translation averaging bound the unconditional local stress, smooth electric mean and endpoint moments uniformly; no moment bound on each conditioned branch is imposed. All electric fields below are parallel transported to one retained anchor. Their real covariant derivatives \(D_E^a(x)\) use the same calibrated convention as that note.

For a smooth real spatial profile \(f\), define the positive mean-field quadratic form

$$
\mathcal Q_L^E(f)
=\sum_a\left\|D_E^a(f)X_L\right\|_2^2,
\qquad D_E^a(f)=\int f(x)D_E^a(x)\,dx.
\tag{1}
$$

The trace includes the holonomy integral. Translation invariance and the actual parallel-frame Fourier decomposition give a positive measure \(\tau_L\) on physical momentum such that

$$
\mathcal Q_L^E(f)=\int_{\mathbb R}|\widehat f(p)|^2\,d\tau_L(p).
\tag{2}
$$

One can read (2) directly in the constant-Cartan chart, with the spatial average retained, rather than postulating a scalar stationary random field. The nonzero covariant modes have momenta
\(p_{n,\alpha}(h)=(2\pi n+\alpha(h))/L\). Their weights are the positive squared norms of the current-commutator electric coefficients, proportional to
\(L^{-2}p_{n,\alpha}^{-2}\|[J_{n,\alpha},X_L(h)]\|_2^2\), now summed over the classical label with its weights and with the fixed real-color pair counting retained. The Cartan rotor derivatives give an additional positive atom at \(p=0\). The actual location-average identity of averaged-electric.md eliminates distinct Fourier modes; color orthogonality removes the root/Cartan cross terms. Integration over \(h\) retains positivity. Individual ensemble members need not commute with grade.

Thus \(\tau_L\) is the covariance of the complete physical electric derivative, not only of the chiral current commutator. On nonzero modes it is the current measure divided by \(p^2\), in the same convention. Exact covariantly constant Gauss modes are not inverted. The rotor atom is retained rather than set to zero by the current constraint.

The accepted retained-band estimate gives, for each fixed physical \(\Lambda>0\),

$$
\sup_{L\geq g^{-1}}\tau_L([-\Lambda,\Lambda])<\infty.
\tag{3}
$$

Here a larger fixed band is obtained from the original low band using the free-current moment. The positive rotor and every soft root square remain in (3).

There is also a uniform ultraviolet bound sufficient for the smoothed corrections below. With
\(w_g(p)=(1+(p/g)^2)^{-1}\), the measures \(w_g\tau_L\) have bounded total mass and uniformly vanishing tails at infinity. To see the tail explicitly, on positive current pairs use

$$
q_n\leq C_N(a_n+n),\qquad
\sum_{n>0}a_n\leq C_N\langle L_0+1\rangle
\leq C_N(1+g^2L^2).
\tag{4}
$$

These are the positive-current and Sugawara estimates already used in source-averaged-moment.md, applied with the ensemble trace. In the hard region one first enlarges the root weights to a scalar color envelope, so no zero-mode bracket remains in the creation sum. For \(P\) sufficiently large compared with \(g\), the occupation contribution to
\(\int_{|p|>P}w_g\,d\tau_L\) is bounded by \(C_N(g/P)^4\), and the affine central tail by \(C_N(g/P)^2\), uniformly for large \(L\). Bounded root shifts alter only the constants. No unsmeared raw electric density is declared finite: its logarithmic ultraviolet divergence is absent only after the original common scalar subtraction.

## A core and an invisible exterior mean

Let \(R\geq R_0\asymp g^{-1}\). Choose the proper-block channel with target circumference \(R\) and protected core \(J_R\) of length
\(r_R=R-O(g^{-1})\). Translate it so that its core lies near \([0,r_R]\). Choose a fixed nonnegative smooth function \(b\) supported in \((2,3)\), with integral one, and set

$$
b_R(x)=R^{-1}b(x/R),
\qquad
a_R(p)=\frac1{r_R}\int_{J_R}e^{ipx}\,dx,
\qquad
\widehat b_R(p)=\widehat b(Rp).
\tag{5}
$$

For large \(R\), the support of \(b_R\) lies outside the full retained input interval and its fixed collars. Take \(L\) sufficiently large compared with \(R\), so no interval meets the original cut. Both fields use the same anchor and the calibrated transported electric ordering.

The correction in exterior-electric-metric.md, equation (8), is exactly

$$
\mathcal S_{L,R}(b_R)
=r_R\int k_R(p)\,d\tau_L(p),
\qquad
k_R(p)=2\operatorname{Re}\!\left(a_R(p)\overline{\widehat b_R(p)}\right)
-|\widehat b_R(p)|^2.
\tag{6}
$$

Indeed the cross term in (1), polarized between \(\mathbf1_{J_R}\) and \(b_R\), gives the first term in (6); the exterior mean norm gives the second. This calculation is performed for the actual parallel electric covariance (2), including the rotor. It is not a subtraction of two bare ultraviolet-divergent energies.

The elementary kernel properties are

$$
k_R(0)=1,\qquad
k_R(p)\longrightarrow0\quad(p\ne0,\ R\to\infty),
\qquad
|k_R(p)|\leq C_b\,w_g(p)\quad(R\geq R_0).
\tag{7}
$$

The last bound follows from \(|a_R|\leq1\) and the Schwartz decay of \(\widehat b(Rp)\). The kernel can be negative away from zero. Its sign is not discarded, and no positivity of a separated electric correlation is assumed.

## Minimal energy excludes a zero-momentum atom

The sharpened physical comparison supplies an ordinary neutral trial \(Y_{L,R}\) with

$$
E_*(R)
\leq q_{0,R}^{\rm loc}[Y_{L,R}]
\leq R e_L+C_{N,g}
-\frac{g^2}{2}\,r_R\int k_R(p)\,d\tau_L(p).
\tag{8}
$$

The constant is independent of \(L\) and \(R\). The coefficient one on the input core electric form is essential. The factor-two comparison for an arbitrary noncanonical input would not prove the conclusion below. Equation (8) instead uses the positive classical–quantum input and the coefficient-channel square-root metric. Erasing the classical record only after applying metric contraction retains the original ensemble covariance in (6).

Take any sequence \(L_j\to\infty\). By (3)--(4), pass to a subsequence for which the finite weighted measures \(w_g\tau_{L_j}\) converge weakly, with no loss at infinity. Write their limit as \(w_g\tau\), where \(\tau\) is a positive locally finite measure, and let

$$
a=\tau(\{0\})\geq0.
\tag{9}
$$

For every fixed \(R\), the smooth kernel \(k_R/w_g\) is bounded and vanishes at infinity. Thus the integral in (8) converges along this subsequence. The tangent premise (0), or the inherited exact-ground limit in its special case, gives \(e_{L_j}\to e_*\), so

$$
\frac{E_*(R)}R
\leq e_*+\frac{C_{N,g}}R
-\frac{g^2}{2}\frac{r_R}{R}\int k_R(p)\,d\tau(p).
\tag{10}
$$

Now send \(R\to\infty\). Dominated convergence with the finite measure \(w_g\tau\) and (7) gives
\(\int k_R\,d\tau\to a\). The same accepted bulk limit makes the left side of (10) tend to \(e_*\), while \(r_R/R\to1\). Therefore

$$
0\leq-\frac{g^2}{2}a,
\qquad\text{and hence}\qquad a=0.
\tag{11}
$$

Every subsequential weighted limit has zero atom at the origin.

This proves the uniform tightness statement

$$
\boxed{\qquad
\lim_{\varepsilon\downarrow0}\,
\limsup_{L\to\infty}\tau_L([-\varepsilon,\varepsilon])=0.
\qquad}
\tag{12}
$$

For otherwise some \(L_j\to\infty\), \(\varepsilon_j\downarrow0\) and \(a_0>0\) would satisfy
\(\tau_{L_j}([-\varepsilon_j,\varepsilon_j])\geq a_0\). Extract the preceding weighted weak limit. For each fixed \(\delta>0\), the closed-interval Portmanteau bound then gives
\((w_g\tau)([-\delta,\delta])\geq a_0\) after letting \(j\to\infty\). Sending \(\delta\downarrow0\) contradicts (11).

The order of limits is fixed throughout: construct and close the physical channels at fixed circumferences; take \(L_j\to\infty\) with the output block \(R\) fixed; only then send \(R\to\infty\). No circumference-dependent local approximation is silently replaced by its infinite-volume limit.

## Consequence and scope

On nonzero covariant modes, (12) gives

$$
\lim_{\varepsilon\downarrow0}\limsup_{L\to\infty}
\int_{0<|p|<\varepsilon}\frac{d\nu_L(p)}{p^2}=0
\tag{13}
$$

in the same current normalization. It also forces the rotor contribution to \(\tau_L(\{0\})\) to vanish, equivalently its electric energy to be subextensive along this exact canonical ground family.

For any Schwartz function \(c\), (4), (12), and a split into small, intermediate and large momenta imply

$$
\lim_{R\to\infty}\limsup_{L\to\infty}
\int |c(Rp)|^2\,d\tau_L(p)=0.
\tag{14}
$$

Thus the positive metrics of broad electric means are uniformly small in the stated ordered limit. The nonzero-mode part supplies the stronger infrared control required in the broad-seam estimate of infrared-current-rotation.md for these positive families. Identifying a finite-circle charged winding with that standard current implementation still requires its actual electric-sector phase and gauge transport.

The physical polar modulus ensembles are included. The two-modulus theorem bounds each neutral modulus's averaged excess by twice the original tangent excess, since both excesses are nonnegative. Their translation-averaged local moments follow from the same extensive stability, so they satisfy (0). The exact positive radial polar remainder then also yields, for an original charged tangent amplitude ensemble \(Z_{L,j}\),

$$
\sum_jp_{L,j}q_{\rm rot}[Z_{L,j}]
=\frac12\sum_jp_{L,j}
\left(q_{\rm rot}[|Z_{L,j}|]+q_{\rm rot}[|Z_{L,j}^*|]\right)
+\mathcal D_{\rm rot,L}
=o(L).
\tag{15}
$$

Here \(0\leq\mathcal D_{\rm rot,L}\leq\mathcal D_{0,L}=o(L)\); the common ground subtraction enters the complete polar identity, not an individual raw rotor square. Thus the actual radial covariant gradient norm tends to zero after its coefficient proportional to \(g^2L\) is removed. This is a statement about the original physical connection. Comparing it with a particular finite holonomy or center transport still requires that transport's calibrated bundle action.

The argument does not cover arbitrary finite-energy states with positive excess density or unconstructed source representations. It gives no rate in (12). A uniform spectral gap, exponential decay, and primary-sector return are not consequences of this compactness argument.

The new dynamical content is that an extensive electric component invisible to all fixed local current packets cannot remain hidden at zero physical momentum in an admitted positive tangent family. The calibrated channel can remove its shared core/exterior metric at bounded collar cost, and the bulk variational principle forbids the resulting energy gain. This still does not determine a nonzero mass overlap or the sine profile.
