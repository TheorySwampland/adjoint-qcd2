# An all-order bound for a connected fermion cycle

Status: an all-order cutoff estimate for the single-fermion-loop family in an elliptic Gaussian gauge representative on a fixed NSNS torus. It includes every color ordering and Gaussian pairing within that cycle. The bound is Gevrey, not a convergent power-series bound: its local Borel transform has a uniform cutoff limit. It neither sums networks with several connected current vertices nor matches the raw axial noise to this elliptic representative. The complementary [massless amplitude calculation](massless-determinant-amplitude.md) treats the full ordinary determinant nonperturbatively under its stated hypotheses.

## Fixed reference and cutoff

Let \(D_0\) be the free massless Dirac operator on the NSNS torus of lengths \((\beta,L)\). It has no zero mode. Write

$$
D_0^{-1}=P^2U,\qquad P=|D_0|^{-1/2},
\qquad K(A)=PU\,i\gamma^\mu A_\mu P,
\tag{1}
$$

with the adjoint color matrices and the same smooth-background normalization as the determinant route. The Majorana half will be included in the coefficients below.

Take a centered elliptic Gaussian Lie-algebra-valued vector potential \(\Psi\) on this fixed torus. Its covariance has order \(-2\), with the finite zero mode fixed separately. This is the elliptic Gaussian reference, not the axial covariance \(n^{-2}\delta(t-s)\). Let \(\Psi_{R,S}\) be smooth product-heat mollifications in the two directions.

For \(0<\epsilon_0<\epsilon<1/6\), one may choose a random variable \(Z\) such that

$$
\sup_{R,S}\|\Psi_{R,S}\|_{C^{-\epsilon}}\leq CZ,
\qquad
\|\Psi_{R,S}-\Psi_{R',S'}\|_{C^{-\epsilon}}
\leq C\delta_{R_0,S_0}Z,
\tag{2}
$$

whenever \(R,R'\geq R_0\), \(S,S'\geq S_0\), where

$$
\delta_{R_0,S_0}=R_0^{-\eta}+S_0^{-\eta},
\qquad 0<\eta<\epsilon-\epsilon_0.
$$

Moreover \(Z\) has a Gaussian tail, so

$$
\bigl(\mathbb E Z^p\bigr)^{1/p}\leq C\sqrt p,
\qquad p\geq2.
\tag{3}
$$

For completeness, a dyadic GFF block has point variance bounded uniformly in its frequency scale. Sampling the band-limited block on a grid of \(O(2^{2j})\) points and using the Gaussian tail bounds its supremum. Multiplication by \(2^{-\epsilon_0j}\) makes the sum of these tail bounds Gaussian in the final threshold. This proves (3) for \(\|\Psi\|_{C^{-\epsilon_0}}\). Heat mollification is uniformly bounded on these Besov norms and gives (2). The finite number of color and vector components only changes constants.

The deterministic Schatten estimate in the inherited [Pfaffian remainder](../../adjoint-qcd2-sine-law-2/work/pfaffian-remainder.md), equations (4)–(8), applies with the free NSNS gap in place of a positive free mass:

$$
\|K(A)\|_3\leq C\|A\|_{C^{-\epsilon}},
\qquad
\|K(A)-K(B)\|_3\leq C\|A-B\|_{C^{-\epsilon}}.
\tag{4}
$$

Thus, writing \(K_{R,S}=K(\Psi_{R,S})\), equations (2)–(4) imply

$$
\bigl(\mathbb E\|K_{R,S}\|_3^p\bigr)^{1/p}\leq C\sqrt p,
$$

$$
\bigl(\mathbb E\|K_{R,S}-K_{R',S'}\|_3^p\bigr)^{1/p}
\leq C\delta_{R_0,S_0}\sqrt p.
\tag{5}
$$

No inverse of \(1+K\) appears in these estimates.

## Connected cycle and full color coefficient

For an ordinary free-fermion trace, the connected current functional in a fixed smooth background is the logarithm of the determinant. Once its linear and quadratic normalization is separated, its connected (k)-current cycle, \(k\geq3\), has coefficient

$$
\frac{(-1)^{k+1}}{2k}\operatorname{Re}\operatorname{Tr}K(A)^k
\tag{6}
$$

for an adjoint Majorana fermion. The operator trace in (6) includes spin, color, all mode sums and cyclic ordering. It is therefore not a bound on one selected color contraction. Taking a Gaussian expectation includes all internal gauge Wick pairings of that cycle.

For centered Gaussian \(\Psi\), odd cycle averages vanish by \(\Psi\mapsto-\Psi\). This does not set the non-Abelian cubic functional itself to zero. In particular, diagrams with two cubic vertices are not eliminated by this observation.

Use \(\gamma\) for the square of the background coupling and define the single-cycle coefficients

$$
c_r(R,S)
=-\frac1{4r}\operatorname{Re}\mathbb E
\operatorname{Tr}K_{R,S}^{,2r},
\qquad r\geq2.
\tag{7}
$$

They are the specified one-fermion-loop subfamily, not the complete coefficient of \(\log\mathbb E W\).

Schatten Hölder and (5) give

$$
|\operatorname{Tr}K^{2r}|
\leq\|K\|_{2r}^{2r}\leq\|K\|_3^{2r},
$$

and the telescoping identity for two powers gives

$$
|\operatorname{Tr}(K^{2r}-L^{2r})|
\leq2r\max(\|K\|_3,\|L\|_3)^{2r-1}\|K-L\|_3.
\tag{8}
$$

Applying ordinary probabilistic Hölder with exponent \(2r\), then absorbing the elementary Stirling factor \((2r)^r\) into \(C^r r!\), proves

$$
\boxed{\begin{aligned}
|c_r(R,S)|&\leq C^r r!,\\
|c_r(R,S)-c_r(R',S')|
&\leq\delta_{R_0,S_0}C^r r!.
\end{aligned}}
\tag{9}
$$

The constant is independent of the order and of the cutoffs, at fixed \(N,\beta,L\) and Gaussian covariance normalization. This is an all-order bound, with an all-order cutoff error, beyond the previously controlled fourth coefficient.

## What can actually be summed

Define the local Borel transform of this family by

$$
\widehat F_{R,S}(z)
=\sum_{r\geq2}\frac{c_r(R,S)}{r!}z^r.
\tag{10}
$$

For every \(z_0<1/C\), equations (9) imply absolute convergence on \(|z|\leq z_0\) and

$$
\sup_{|z|\leq z_0}
|\widehat F_{R,S}(z)-\widehat F_{R',S'}(z)|
\leq\delta_{R_0,S_0}
\frac{(Cz_0)^2}{1-Cz_0}.
\tag{11}
$$

Hence the full single-cycle Borel transform has a joint cutoff limit on a nonzero disk. This is the summation justified by the estimate. It is not an ordinary convergent power series in \(\gamma\), and it is not a Borel-summability theorem along the positive real axis: analytic continuation and growth control of (10) outside the disk would be additional requirements.

Nor does (11) sum the full connected gauge network. Gaussian averaging of products of distinct matter cycles produces further connected graphs. Those graphs can cancel large terms from a single-cycle family; bounding one family absolutely does not settle their sum. The polarization rings already summed in [four-current-cutoff.md](four-current-cutoff.md) are a different, explicitly controlled family.

## Representative and source boundary

The Gaussian moment growth in (3) is essential for the factorial order in (9). A random regular remainder with only unspecified finite moments gives each fixed-order cutoff limit, but not the same all-order constant. More generally, a rough-field moment bound \(\|Z\|_{L^p}\leq C p^\sigma\) leads by the same proof to growth of order \(C^r(r!)^{2\sigma}\); it must not be called the Gaussian estimate when \(\sigma>1/2\).

The raw axial colored gauge family does not satisfy the uniform Schatten hypothesis (4) as its temporal cutoff is removed. The [massless amplitude note](massless-determinant-amplitude.md) records the explicit one-mode logarithmic divergence. A controlled change to an elliptic representative and matching of the common quadratic scalar are therefore still necessary before using (9) for the actual current-Hamiltonian noise.

Finally, a bounded affine-isotypic insertion such as \(D_\lambda^\dagger D_\lambda\) need not preserve Gaussian fermion Wick factorization. The source thermal Casimirs appearing in four-current-ward.md are not automatically reproduced by replacing its weighted trace by the ordinary determinant (6). Extending this all-order cycle estimate to that source functional requires an actual representation or insertion construction. Center-twined traces and nontrivial spin/bundle backgrounds retain the same separate matching requirement.

The new usable conclusion is (9)–(11): uniform Gevrey cutoff control and a convergent local Borel transform for all ordinary adjoint-fermion cycles in the stated elliptic Gaussian representative. No common interacting Euclidean network or quarter-turn identity follows without the remaining source, representative and summation steps.
