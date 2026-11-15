# Free exterior and the cap ratio

Date: 2026-11-15. Status: a quantitative consequence of the physical cap-channel selection and free-fermion sewing, with a fixed weak-noise cap, awaiting independent review. A smooth free exterior on a torus of fixed aspect ratio and increasing size suppresses the primitive-flux linear mass cap by a power $R^{-(N-2)}$ at even $N>2$. This excludes a positive comparison constant valid pointwise for every exterior and every volume. It does not exclude the needed comparison on a set of uniformly positive ordinary fermion-weighted probability. No boundedness assertion for the entire infinite-boundary cap Gram is needed.

## Fixed cap and scaled exterior

Fix a physical disk of radius $r$ and a nonzero radial nonnegative mass profile $w$ supported strictly inside it. Use primitive center flux $b=1$. Let $X_R$ be a rectangular flat torus of fixed aspect ratio whose lengths are proportional to $R$, with a fixed nontrivial spin structure. Set the gauge connection to zero on the complete exterior of the disk.

For a fixed small number $\sigma>0$, the circle of radius $\sigma R$ is embedded when $R$ is sufficiently large. The exterior splits into a free annulus

$$
r<|z|<\sigma R
\tag{1}
$$

and the dilation by $R$ of one fixed punctured torus. Put

$$
q=\frac{r}{\sigma R}.
\tag{2}
$$

The bounding spin on the circular cut is NS. Free-fermion sewing identifies propagation across (1), after removing its common vacuum Casimir scalar, with $q^{L_0}$. The outside punctured torus supplies one fixed Hilbert-space vector $e$, up to a scalar common to both cap amplitudes. Its norm is finite, and its vacuum coefficient is nonzero:

$$
\|e\|<\infty,\qquad \langle\Omega,e\rangle\ne0.
\tag{3}
$$

For finiteness one may retain any fixed positive collar in the outer punctured surface. The Hilbert-space/trace-class sewing of the free fermion gives its vector; see [Tener, Theorem A and §5.1](https://arxiv.org/abs/1608.02095). Nonvanishing of the vacuum coefficient follows by gluing the empty disk: this is the free torus amplitude with the chosen nontrivial spin, whose Dirac operator has no zero momentum mode. The spectator convention of the existing Majorana spin construction retains the same sewing and positivity.

The annular Casimir factor and the scalar from dilating the free outer surface are identical in numerator and denominator. They cancel from the cap ratio. The cap radius, its mass profile, its gauge coupling, and its relative center/Pfaffian normalization are held fixed while $R$ varies.

## The two boundary energy floors

The [sphere cap selection theorem](sphere-cap-selection.md) gives

$$
a_0(A)\in\mathcal V_0,\qquad
a_{1,z,a}(A)\in\mathcal V_\lambda,
\qquad
\lambda=J\star\mathrm{adj}.
\tag{4}
$$

The first vector is the ordinary cap. The second family has the one chiral field needed by the scalar mass cofactor, including its physical winding. Position and color are paired with their conjugate legs, giving the positive cofactor. The insertions and the cap gauge integration do not change the indicated current modules.

The affine conformal weight of $\lambda$ is

$$
\boxed{h_\lambda=\frac{N-2}{2}.}
\tag{5}
$$

One direct evaluation uses its finite Young diagram $(N-1,1)$ at level $N$. Its number of boxes is $N$, and the SU($N$) Casimir formula gives

$$
C_2(\lambda)
=\frac12\left[
N^2+(N-1)(N-2)-2-N
\right]
=N(N-2).
$$

Division by the Sugawara denominator $N+N$ proves (5). At $N=2$ the diagram is a determinant column and the result is the vacuum weight zero. For every even $N>2$, the inserted module has the strictly positive integer floor $h_\lambda$, while the ordinary module has a unique zero-energy vacuum.

## Finite reference-circle mean

The cap measures are the actual disk Yang–Mills bridges with boundary lifts $I$ and $\zeta I$, respectively. Their heat-kernel normalization differs by a fixed positive number depending on the cap area and coupling, not on $R$. Use a sufficiently small fixed value of $g^2r^2$ for the weak-area inserted-amplitude estimate.

The weak-area local estimates extend to these fixed-endpoint disk bridges. To see the relevant measure bound, take any proper vertical slab $E\subset D$. Under the complete axial law, its curvature noise is independent of the complementary slab before conditioning. Integrating the complement gives the conditional density

$$
\frac{
K_{g^2(|D|-|E|)}(C_E^{-1}H)
}{
K_{g^2|D|}(H)
},
\qquad H\in\{I,\zeta I\},
\tag{6}
$$

with the order of the factors adjusted to the boundary orientation. Compact-group heat-kernel positivity bounds this density above at every fixed positive complementary area. Overlapping proper slabs cover the disk, so the local rough-field, seam, and centered-quadratic moment and approximation estimates retain their bounds. Boundary parallel transport is reconstructed from these same pieces. No independent enhancement is introduced by conditioning.

The bare smooth-history cofactor has a uniform bound by [odd-cofactor-variation.md, equations (3)–(7)](odd-cofactor-variation.md#the-unnormalized-two-point-operator): its unnormalized two-point operator has real rank at most two, and the CAR heat bound controls its operator norm. The ordinary amplitude has the existing bare envelope. Combining these envelopes with (6) and the local weak-area variation argument gives finite cap-integrated squared chiral amplitudes on any one fixed reference torus and uniformly under a compact family of relative annular rotations. The constants may be very large when the flux-one bridge endpoint is unlikely; finiteness and independence of $R$ are all that will be used.

More explicitly, fix $0<q_0<1$. Let $B_0(q)$ denote the ordinary sewn chiral amplitude, regarded as a vector in the $L^2$ space of its cap gauge field. Let $B_1(q)$ denote the inserted chiral amplitudes, regarded as a vector in the $L^2$ space including the cap field and the position/color insertion measure. Then

$$
F_j(q)=\|B_j(q)\|^2,\qquad
M_j=\frac1{2\pi}\int_0^{2\pi}
\|B_j(q_0e^{i\theta})\|^2\,d\theta<\infty,
\quad j=0,1.
\tag{7}
$$

At smooth cutoff these are the ordinary cap weight and the local scalar cofactor. The inverse-free positive sewing and the weak-area $L^1$ convergence pass their squared norms to the actual cap law. The estimates below can all be applied before that limit, with uniform $M_j$, and then passed through these squared-norm limits; no separate $L^2$ convergence of a selected chiral phase is required. A complex argument of $q$ corresponds to a relative boundary rotation; both chiral legs have the conjugate arguments. Thus the norm in (7) is still the positive real amplitude of a real gauge field with its cap and seam data rotated together.

Equation (7) is weaker than a bounded full cap-Gram operator. It tests only the physical outer surface and its compact rotation family. There is no claim that an arbitrary boundary vector has the same bound.

## Hilbert-valued annular estimate

By (4)–(5), the sewn amplitudes have expansions

$$
B_0(q)=\sum_{n\geq0}b_{0,n}q^n,
\qquad
B_1(q)=\sum_{n\geq h_\lambda}b_{1,n}q^n.
\tag{8}
$$

The same expressions may first be taken on finite spectral and smooth gauge cutoffs. Equation (7) supplies their Hilbert-valued Hardy bound, so Parseval and completion give

$$
\sum_n\|b_{j,n}\|^2q_0^{2n}=M_j.
\tag{9}
$$

Cauchy–Schwarz therefore yields, for $0<q<q_0$,

$$
\boxed{
F_1(q)
\leq
M_1\,
\frac{(q/q_0)^{2h_\lambda}}
{1-(q/q_0)^2}.
}
\tag{10}
$$

No commutation of the cap Gram with $L_0$ is needed; all possible grade interference is retained in this estimate.

The ordinary constant coefficient is

$$
b_{0,0}(A)
=\langle e,\Omega\rangle\langle\Omega,a_0(A)\rangle.
\tag{11}
$$

It has strictly positive squared norm. One way to see this without a uniform cap lower bound is to glue the ordinary vacuum exterior to the cap. The resulting ordinary sphere has the allowed zero-kernel target $\mathcal O^{\oplus N}$ with spin line $\mathcal O(-1)$. The same Oka completion and boundary-preserving Gaussian-fiber argument as in [conditional-cap-positivity.md](conditional-cap-positivity.md) shows that its ordinary determinant is nonzero almost surely; the finite positive quadratic factor and the weak-area integrability above give a positive finite integral. Together with (3), this proves

$$
m_0:=\|b_{0,0}\|^2>0.
\tag{12}
$$

Alternatively, only a positive-probability zero-kernel cap neighborhood is needed for (12). No uniform value of $m_0$ is claimed.

Equations (8)–(9) also give

$$
\|B_0(q)-b_{0,0}\|
\leq
M_0^{1/2}\frac{q/q_0}{\sqrt{1-(q/q_0)^2}}.
\tag{13}
$$

Thus $F_0(q)\geq m_0/4$ for all sufficiently small $q$. Combining (2), (5), (10), and (13) gives the actual free-exterior cap-ratio bound

$$
\boxed{
\frac{F_1^D(\eta_R^{\rm free})}
{F_0(\eta_R^{\rm free})}
\leq
C_{N,g,r,w,\tau}
\left(\frac rR\right)^{N-2},
\qquad R\longrightarrow\infty,
}
\tag{14}
$$

for even $N>2$. The constant has the physical length dimension of the mass cofactor; for $r$ fixed proportional to $g^{-1}$, multiplying (14) by $g$ makes it dimensionless. The torus aspect ratio $\tau$ is fixed.

## Meaning at a smooth exterior

A smooth free exterior is a null datum for the rough gauge law. Its absolute globally Wick-renormalized conditional amplitudes need not be separately finite under an almost-everywhere convention. In (7) and (14), use the common-exterior-normalized amplitudes: equivalently, take the finite-cutoff cap ratio first, where the identical exterior scalar cancels exactly, and then apply the fixed-cap renormalization and weak-area limit. The remaining spin/center-dependent cap normalization is retained and does not depend on $R$.

This is the natural ratio obtained from physical chiral sewing at that smooth exterior. The construction does not assign positive probability to a smooth connection or discard a source-dependent finite factor.

For any proposed constant $c_N>0$, (14) eventually violates the pointwise all-exterior estimate

$$
F_1^D(\eta)\geq\frac{c_N}{g}F_0(\eta)
\tag{15}
$$

on this smooth exterior family. This quantitatively extends the vacuum-channel obstruction: the torus exterior approaches its vacuum channel along a long free annulus, while the one-mass flux cap occupies a channel with positive conformal weight.

The conclusion is pointwise in the natural extension to smooth data. To turn it into a statement about an essential infimum under the rough exterior measure would require continuity and support of the *relative* exterior boundary data, not merely the null smooth configuration itself. No such additional claim is made here. In particular, the free exterior family may become extremely improbable as $R$ grows. The surviving nonvanishing target is a lower ratio bound on a set of uniformly positive ordinary fermion-weighted probability, rather than a bound for every exterior.
