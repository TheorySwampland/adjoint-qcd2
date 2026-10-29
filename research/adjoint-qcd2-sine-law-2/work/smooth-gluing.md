# Smooth fermion exchange and the gauge seam

Date: 2026-10-29. Status: three exact finite-cutoff calculations advance the smooth-seam route. A common-background fermion exchange has a cutoff-uniform kinetic cost; an anchored Wilson-line dressing makes the exchange gauge invariant and preserves N-ality; the free-vacuum electric response has an explicit cancellation of its ultraviolet singularity. These do not yet give a gluing map between arbitrary interacting ground states with a uniform surface cost. The continuum-first thermodynamic limit remains open.

The connected-current term isolated below is now bounded for translation-invariant massive CAR states with bounded excitation density in [local-current.md](local-current.md), using [extensive-stability.md](extensive-stability.md). The remaining issue is to connect that estimate to the physical edge map and its anchor contribution.

## Why a smooth exchange is useful

The [fixed-spacing thermodynamic argument](thermodynamic-limit.md) pays $O(a^{-1})$ for removing or restoring one odd-link hopping term. A rotation spread over a physical buffer of width $\ell$ can instead cost $O(\ell^{-1})$ in the fermion kinetic energy. The important issue is whether the same rotation can be made compatible with the gauge constraint and whether its electric cost stays finite after the cutoff is removed.

Let $d=N^2-1$. Introduce two Majorana copies with mutually anticommuting generators $\chi_{i,j}^A$, $i=1,2$. Align their fine-site staggering, use buffers containing whole two-site cells, and put external cuts on odd links as in the thermodynamic construction. For the moment they see the same adjoint links $U_j$. Let

$$
G_j=i\sum_A\chi_{1,j}^A\chi_{2,j}^A,
\qquad
\mathcal U_\theta=\exp\left(-i\sum_j\theta_jG_j\right).
\tag{1}
$$

Generators at distinct sites commute. Conjugation by (1) is an ordinary real rotation of the two-copy vector at each site. The sign of the angle depends on whether one conjugates by $\mathcal U_\theta$ or its inverse and is immaterial for the estimates below.

## Exact kinetic estimate

Set $t_j=a^{-1}+(-1)^jm$. The sum of the two common-background hopping operators transforms by replacing the copy-space identity on bond $j$ with

$$
O(\theta_j)^TO(\theta_{j+1})=O(\theta_{j+1}-\theta_j).
$$

Suppose the initial density matrix is invariant under the parity of each copy separately. Every cross-copy bilinear then has zero expectation. The diagonal hopping expectation is multiplied by $\cos(\theta_{j+1}-\theta_j)$. Since the norm of the sum of the two color-contracted bond bilinears is at most $d$, one obtains the exact finite-CAR bound

$$
\begin{aligned}
\left|\left\langle\mathcal U_\theta H_F\mathcal U_\theta^{-1}-H_F\right\rangle\right|
&\leq\frac d2\sum_j|t_j|\bigl[1-\cos(\theta_{j+1}-\theta_j)\bigr]\\
&\leq\frac d4(a^{-1}+|m|)\sum_j(\theta_{j+1}-\theta_j)^2.
\end{aligned}
\tag{2}
$$

If $\theta_j=\theta(ja)$ for an absolutely continuous profile, Cauchy–Schwarz on each cell gives

$$
\boxed{
\left|\left\langle\mathcal U_\theta H_F\mathcal U_\theta^{-1}-H_F\right\rangle\right|
\leq\frac d4(1+|m|a)\int |\theta'(x)|^2\,dx.
}
\tag{3}
$$

A profile exchanging the copies by an angle $\pi/2$ across a buffer of width $\ell$ has a bound of order $d/\ell$. Equation (3) needs neither a continuum current-algebra anomaly formula nor a Gaussian initial state. It is an expectation bound under the stated parity condition, not an operator-norm bound: the cross-copy term is first order in $\theta_{j+1}-\theta_j$ and generally has a divergent summed norm.

With a single shared gauge field, (1) commutes with the diagonal charge $Q_{1,j}+Q_{2,j}$ and with the electric operator. Thus (3) applies directly to a two-flavor theory gauged by the diagonal group. That theory is not the tensor product of two independent copies of the problem.

## Independent gauge fields and an anchored dressing

For two independent copies, the plain mixing generator fails to commute with either Gauss constraint separately. For example,

$$
[Q_{1,j}^A,G_j]=-f^{ABC}\chi_{1,j}^C\chi_{2,j}^B\ne0,
\qquad [Q_{1,j}^A+Q_{2,j}^A,G_j]=0.
\tag{4}
$$

There is also a kinetic obstruction before gauge fixing: a constant intermediate copy rotation does not commute with $\operatorname{diag}(\operatorname{Ad}U_{1,j},\operatorname{Ad}U_{2,j})$ when the links differ. A free two-copy calculation cannot therefore be inserted directly into the physical tensor product of two circles.

Open-interval gluing offers a legitimate way to identify frames. Choose a common anchor after contracting the matching boundary color factors. Let $P_i(j\leftarrow *)$ be the Wilson line from that anchor to site $j$ in copy $i$, and define

$$
B_j=P_1(j\leftarrow *)P_2(*\leftarrow j),\qquad
\widetilde G_j=i\chi_{1,j}^A\operatorname{Ad}(B_j)^{AB}\chi_{2,j}^B.
\tag{5}
$$

Under independent gauge transformations in the two interiors and a common transformation at the anchor,

$$
B_j\longmapsto g_{1,j}B_jg_{2,j}^{-1}.
$$

Consequently $\widetilde G_j$ is gauge invariant. Its exponential is an exact unitary on the anchored, gauge-invariant finite-cutoff space and maps the smooth core into itself. Since it depends on every link only through adjoint Wilson lines, it commutes with multiplication of any existing link by a center element. It therefore preserves link N-alities. The anchored construction is compatible with the fixed flux label $k$; it need not preserve an individual boundary irreducible representation within that N-ality.

The anchor is substantive. For two closed copies without an identified boundary color space, there are two independent anchor transformations, and (5) is not invariant. Conversely, once matching open edge factors are contracted, only the diagonal transformation remains there. This is precisely the distinction used by the edge-index gluing construction in the thermodynamic record.

In tree gauge on the two buffers, both sets of internal links become identities and (5) reduces to (1). The kinetic estimate (3) is then available locally. The price is that the electric fields change under the gauge-dependent unitary.

## Exact electric connection

Write the rotated charge at one site, in a common color frame, as

$$
Q'_{1,j}=c_j^2Q_{1,j}+s_j^2Q_{2,j}+c_js_jC_j,
\qquad
Q'_{2,j}=s_j^2Q_{1,j}+c_j^2Q_{2,j}-c_js_jC_j,
\tag{6}
$$

where $c_j=\cos\theta_j$, $s_j=\sin\theta_j$, and

$$
C_j^A=-if^{ABC}\chi_{1,j}^B\chi_{2,j}^C.
$$

The orientation of the copy rotation can reverse both cross-term signs; the identity $Q'_1+Q'_2=Q_1+Q_2$ is exact in either convention. Thus the charge transferred into copy 1 is

$$
\delta Q_j=s_j^2(Q_{2,j}-Q_{1,j})+c_js_jC_j.
\tag{7}
$$

Differentiating the Wilson lines in (5) gives the electric connection. For a link $e$ in one anchored tree, it is a sum of $\delta Q_j$ over sites whose anchor path contains $e$, transported back to the color frame of $e$. This follows directly by writing the local mixing as a conjugate of the undressed mixing by a one-copy color rotation: the logarithmic derivative is the difference between the rotated and original color generator. The overall sign depends on the link orientation and the left/right derivative convention.

Equivalently, solve Gauss law in the common axial frame. With $S_i(x)$ the cumulative charge from the chosen boundary to $x$,

$$
E_i(x)=E_{i,*}+S_i(x),\qquad
S'_1(x)=S_1(x)+\sum_{j\leq x}\delta Q_j,
\qquad
S'_2(x)=S_2(x)-\sum_{j\leq x}\delta Q_j.
\tag{8}
$$

Any anchor color operator must be transformed along with this formula. Equation (8) identifies the operator requiring a bound: a cumulative cross-copy current, not only the local fermion energy in (3).

A separate norm bound on the square of that current is too crude. The current has the usual short-distance singularity, and its sharp cumulative smearing has logarithmically divergent variance. The electric cross term and the current square must be combined before subtracting the common vacuum contribution. The next calculation demonstrates the cancellation explicitly.

## Free-vacuum cancellation

Take two identical color-invariant quasifree Majorana vacua in a common axial frame, with covariance

$$
\langle\chi_{i,j}^A\chi_{i,l}^B\rangle=\delta^{AB}C_{jl}.
$$

For $j\ne l$, $C_{jl}$ is purely imaginary. Wick's rule and $f^{ABC}f^{ABC}=Nd$ give

$$
\sum_A\langle Q_{i,j}^AQ_{i,l}^A\rangle=\frac{Nd}{2}C_{jl}^{\,2}.
\tag{9}
$$

The same formula at $j=l$, where $C_{jj}=1/2$, gives the exact onsite Casimir $Nd/8$. After a local copy rotation, the same-copy covariance is multiplied by $\cos(\theta_j-\theta_l)$. Therefore

$$
\sum_{i,A}\left\langle Q_{i,j}^{\prime A}Q_{i,l}^{\prime A}-Q_{i,j}^AQ_{i,l}^A\right\rangle
=-Nd\sin^2(\theta_j-\theta_l)C_{jl}^{\,2}.
\tag{10}
$$

The diagonal term is exactly zero. The factor $\sin^2(\theta_j-\theta_l)$ cancels the inverse-square short-distance singularity for a smooth profile. Thus the electric response has no uncanceled ultraviolet logarithm in this free comparison.

For an explicit bound, suppose the buffer has $J$ sites, $\ell=Ja$, and

$$
|C_{jl}|\leq\frac{C_0}{|j-l|},\qquad j\ne l
\tag{11}
$$

within the buffer. The free staggered covariance satisfies such a bound uniformly in the cutoff on a buffer no longer than half the circle: summation by parts bounds the Fourier coefficient by the total variation of its bounded one-particle polarization symbol divided by $M|\sin(\pi(j-l)/M)|$. That total variation stays bounded for a fixed positive mass, and the same statement holds at zero mass after separating its finite zero-mode factor.

For the two cumulative-charge electric terms in (8), with fixed boundary fields uncorrelated with the color-singlet free vacuum, equations (10)–(11) imply

$$
\begin{aligned}
0\leq\Delta\langle H_E\rangle
&=\frac{g^2aNd}{2}\sum_{s=1}^J\sum_{j,l\leq s}
\sin^2(\theta_j-\theta_l)|C_{jl}|^2\\
&\leq C_NC_0^2g^2\ell^3\|\theta'\|_\infty^2.
\end{aligned}
\tag{12}
$$

For a fixed-shape profile changing by an angle of order one over width $\ell$, this is $O_N(g^2\ell)$. Together with (3), the free comparison has the expected finite cost $O_N(\ell^{-1}+g^2\ell)$. The calculation concerns a free reference state and a bounded anchored buffer. It does not bound the electric cost of interacting gauge ground states or the endpoint color rearrangement needed to turn two circles into one.

## Exact interacting remainder

The missing dynamical term can also be isolated. Take a product of two identical parity-even, color-invariant states. Let

$$
X_{jl}=\sum_A\langle Q_j^AQ_l^A\rangle,
\qquad
X^{\mathrm{Wick}}_{jl}=\frac{Nd}{2}C_{jl}^{\,2},
\qquad X^{\mathrm{conn}}_{jl}=X_{jl}-X^{\mathrm{Wick}}_{jl}.
$$

The two-copy expectation of $C_j\cdot C_l$ factorizes between copies and equals $NdC_{jl}^{\,2}$. Terms odd in one copy vanish. Expanding (6), without assuming Wick's rule inside either copy, gives the exact identity

$$
\begin{aligned}
\sum_i\langle Q'_{i,j}\cdot Q'_{i,l}-Q_{i,j}\cdot Q_{i,l}\rangle
={}&-2\sin^2(\theta_j-\theta_l)X^{\mathrm{Wick}}_{jl}\\
&-2(c_j^2s_l^2+s_j^2c_l^2)X^{\mathrm{conn}}_{jl}.
\end{aligned}
\tag{13}
$$

The first term has the cancellation already controlled in (12). The connected four-point term is present even for a constant intermediate rotation. This is the electric manifestation of the fact that two independent gauge theories have no continuous copy-flavor symmetry. It cannot be removed by quoting the free current anomaly.

A cutoff-uniform integrable bound on the continuum-scaled $a^{-2}X^{\mathrm{conn}}_{jl}$ in a fixed buffer would be sufficient, together with control of its correlations with the anchor electric field. Such pointwise control is stronger than necessary. The [local current estimate](local-current.md) instead uses the diagonal Fourier transform of the Brownian kernel and bounds the smeared connected remainder by a constant depending on the massive excitation density. This bound applies to supplied translation-invariant massive CAR states and retains the unresolved physical edge and anchor identification. For different input states, the analogous formula has the sum of their current correlators and the product of their two-point functions; the corresponding common-background state must still be constructed.

## Remaining gluing requirement

The calculations originally reduced the smooth-seam question to the two obligations below. The subsequent [averaged-electric estimate](averaged-electric.md) controls the mean-electric response in the auxiliary right-anchored space, including mixed currents on unequal source circles. The [exact edge analysis](edge-reconnection.md) identifies the remaining physical projection and normalization problem; that problem is not removed by the auxiliary bound.

* Construct the map between the contracted open-edge Hilbert spaces for two circles and the joined circle, including the anchor electric operator. A full copy swap outside the buffer must relabel the gauge variables as well as the fermions; otherwise a cumulative electric tail can extend far beyond the nominal seam. The map must preserve the specified link N-ality throughout.
* Identify the resulting buffer state with one to which the massive bound in [local-current.md](local-current.md) applies, and bound its correlation with the anchor electric operator. The free bound (12) and the massive connected-current bound now handle the current-only part under their stated hypotheses. They do not bound the transformed anchor field or establish those hypotheses for a joined gauge state.

Neither obligation follows from the fixed-spacing cut inequality. The undressed-copy argument fails, while the anchored construction has a controlled current contribution once the required state identification is supplied. Completing the edge map and its anchor estimate would convert the smooth kinetic primitive into the continuum-first surface estimate sought in the thermodynamic record.
