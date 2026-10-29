# Averaged electric field in a smooth buffer

Date: 2026-10-29. Status: an exact gauge-covariant finite-cutoff variance identity and a finite continuum bound for the mean-electric response of the right-anchored smooth exchange. The shared anchor and its orientation are kept explicit. The estimate applies to the auxiliary anchored space containing the two source states; it does not supply the missing recoupling into the crossed physical edge channel. That geometric issue is recorded separately by the edge-map route.

## Finite buffer identity

Take a buffer with $J$ links of spacing $a$ and length $\ell=Ja$. Parallel-transport its electric fields and internal site charges to one anchor color frame. Equivalently, use the exact finite Haar-unitary tree gauge on the buffer. With link labels $r=0,\ldots,J-1$ and internal sites $j=1,\ldots,J-1$, Gauss law gives

$$
E_r=B+S_r,
\qquad S_r=\sum_{j=1}^rQ_j,
\qquad S_0=0.
\tag{1}
$$

Here $B=E_0$ is the left boundary electric operator in the chosen frame. No irreducible-representation cutoff is used. Define

$$
\overline E=\frac1J\sum_{r=0}^{J-1}E_r,
\qquad
\overline S=\frac1J\sum_{r=0}^{J-1}S_r
=\sum_{j=1}^{J-1}\frac{J-j}{J}Q_j.
\tag{2}
$$

Then the exact electric quadratic-form identity is

$$
\boxed{\quad
\sum_{r=0}^{J-1}\|E_r\Psi\|^2
=J\|\overline E\Psi\|^2
+\sum_{r=0}^{J-1}\|(S_r-\overline S)\Psi\|^2.\quad}
\tag{3}
$$

All color components are summed. The cross term vanishes because $\sum_r(S_r-\overline S)=0$ as an operator. Commutation of $B$, $S_r$, and $\overline S$ is neither assumed nor needed. In an ungauged coordinate representation, a transported electric field means multiplication by the adjoint transport followed by the electric derivative; (3) is an identity of squared norms on the smooth core and then of closed forms. It is not an assertion about a differently ordered product of derivative operators.

The continuum current kernel in the second term is

$$
G_\ell(x,y)
=\ell-\max(x,y)-\frac{(\ell-x)(\ell-y)}\ell
=\min(x,y)-\frac{xy}\ell.
\tag{4}
$$

Thus completing the mean square replaces the cumulative-charge kernel by the Dirichlet Green kernel on the buffer. It removes the anchor-current cross term before taking an expectation.

## The required anchor orientation

Use two buffers with a common right anchor. Let $P_i(*\leftarrow j)$ be the Wilson line from site $j$ to that right anchor in copy $i$. The gauge-invariant copy mixing is built from the two fermions transported into this frame, as in [smooth-gluing.md](smooth-gluing.md). Choose a profile increasing from $\theta(0)=0$ to $\theta(\ell)=\pi/2$; it may be taken constant near each endpoint and equal on the two fine sites of each blocked cell.

At each internal site the charge transferred into copy 1 is

$$
\delta Q_j=s_j^2(Q_{2,j}-Q_{1,j})+c_js_j C_j,
\qquad
C_j^A=-if^{ABC}\chi_{1,j}^B\chi_{2,j}^C,
\tag{5}
$$

with $s_j=\sin\theta_j$, $c_j=\cos\theta_j$. Copy 2 receives $-\delta Q_j$. The two-copy total charge is preserved exactly.

For this right-anchored dressing, the left boundary electric variable is not in any dressing path and remains fixed. Differentiation of a link on a path, or conjugation of (1) in the tree gauge, gives

$$
E'_{1,r}-E_{1,r}=\sum_{j\leq r}\delta Q_j,
\qquad
E'_{2,r}-E_{2,r}=-\sum_{j\leq r}\delta Q_j.
\tag{6}
$$

Consequently

$$
\delta\overline E_1=-\delta\overline E_2
=\sum_{j=1}^{J-1}\frac{J-j}{J}\delta Q_j.
\tag{7}
$$

The individual right edge charges do change by the total transferred charge. Their sum, which generates the common anchor gauge transformation, is unchanged. Equation (7) is therefore compatible with the diagonal anchor Gauss law but does not say that each original edge representation is preserved. Only N-ality is preserved by the adjoint dressing.

The orientation is material. A dressing anchored at the left instead fixes the right boundary electric field and gives

$$
\delta E_r=-\sum_{j>r}\delta Q_j,
\qquad
\delta B=-\sum_j\delta Q_j,
\qquad
\delta\overline E=-\sum_j\frac jJ\delta Q_j.
\tag{8}
$$

For the same $0\to\pi/2$ profile, the last coefficient multiplying $Q_2-Q_1$ does not vanish at the right endpoint. Dropping $\delta B$ would incorrectly turn (8) into (7). The right-anchor choice is what makes the mean response a regular current smearing. Reversing both the anchor and the profile gives the equivalent other orientation.

## Raw norm of the transferred mean

In the continuum, (7) is a sum of vector-current smearings with

$$
f(x)=\left(1-\frac x\ell\right)\sin^2\theta(x),
\qquad
u(x)=\left(1-\frac x\ell\right)\sin\theta(x)\cos\theta(x),
\quad 0\leq x\leq\ell.
\tag{9}
$$

Extend both functions by zero. Their values vanish at both endpoints. For a smooth fixed-shape $\theta$, the extensions are continuous and piecewise smooth, with first derivative of bounded variation; they need not have matching derivatives at the right endpoint. This regularity is sufficient. Integrating by parts twice gives

$$
|\widehat f(p)|+|\widehat u(p)|
\leq C_\theta\min\left(\ell,\frac1{\ell p^2}\right).
\tag{10}
$$

The finite weights in (7) are samples of these functions, with zero values at the virtual endpoints. Thus their discrete interpolants have the same uniform regularity.

For one source state, the raw squared norm of $Q[f]$ equals the vacuum-subtracted expression controlled by [local-current.md](local-current.md), plus its free vacuum contraction. The latter is finite because

$$
\int_{\mathbb R}|p|\,|\widehat f(p)|^2dp<\infty,
\tag{11}
$$

and the massive vacuum contraction is no larger than $C_NL\min(p^2/m,|p|)$ in the Fourier convention of [extensive-stability.md](extensive-stability.md). The kernel $f(x)f(y)$ has diagonal Fourier transform $|\widehat f(p)|^2$, which decays as $p^{-4}$. Hence, for a translation-invariant source state of massive excitation density $e_m$,

$$
\langle Q[f]^{\dagger}Q[f]\rangle
\leq C_{N,m,\ell,\theta}(1+e_m+\sqrt{e_m}).
\tag{12}
$$

Color-frame transports in constant-Cartan coordinates multiply the smearing by smooth matrix phases $\exp(\pm ih_i x/L_i)$. Their derivatives are uniformly bounded for $h_i$ in a compact alcove and $L_i\geq m^{-1}$, so they preserve this estimate.

The mixed vector current $C[u]$ is covered by [mixed-buffer-current.md](mixed-buffer-current.md). That estimate uses the product state and the two covariances directly, allowing unequal source circumferences; it does not identify their Fourier grids. Both source states must be even under their own fermion parity. The bilinear is vector type, preserving the continuum chirality, as follows from rotating both staggered components together. An arbitrary masslike mixed bilinear would not have the finite raw vacuum variance (11).

It follows that, for two parity-even translation-invariant source states with uniformly bounded massive excitation densities and $L_i\geq\max(2\ell,m^{-1})$,

$$
\boxed{\quad
\langle\|\delta\overline E_1\|^2+\|\delta\overline E_2\|^2\rangle
\leq C_{N,m,\ell,\theta,e_1,e_2},\quad}
\tag{13}
$$

uniformly in both circumferences. This is a raw positive norm bound, not a subtraction of two divergent anchor variances.

## The source mean field

The mean field itself also has a finite norm in the translation-averaged source ground states. This must be proved separately: the unsmeared electric density has a logarithmic ultraviolet vacuum contribution.

Retaining the positive low Coulomb form in the extensive-stability proof gives, for any fixed sufficiently large physical scale $\Lambda$,

$$
H^{\mathrm{loc}}\geq
K^\nabla+\tfrac12F_{m,L}+H^{\mathrm{positive}}_{C,<\Lambda}
-C_{N,m,g,\Lambda}L.
\tag{14}
$$

The low form may use the complementary smooth cutoff to the high-frequency cutoff there. Together with the extensive sector trial upper bound, (14) proves

$$
\langle K^\nabla+H^{\mathrm{positive}}_{C,<\Lambda}\rangle
\leq C_{N,m,g,\Lambda}L,
\qquad
\langle F_{m,L}\rangle/L\leq C_{N,m,g}.
\tag{15}
$$

Choose a translation-invariant ground-state density matrix by averaging inside the same sector. Equivalently, average the position $b$ of the prospective buffer. Parallel-transporting all electric fields in that buffer to its anchor gives the mean $\overline E_\ell(b)$. In a constant-Cartan chart its nonzero covariant Fourier modes carry the multiplier

$$
b_\ell(q)=\frac1\ell\int_0^\ell e^{iqx}dx
=e^{iq\ell/2}\frac{\sin(q\ell/2)}{q\ell/2}.
\tag{16}
$$

Translation averaging removes different integer Fourier labels. At the quadratic-form level, the mean-field norm is the Cartan zero-electric contribution plus

$$
\frac1{L^2}\sum_{\alpha,n}^{q_{n,\alpha}\ne0}
\frac{|b_\ell(q_{n,\alpha})|^2}{q_{n,\alpha}^2}
\langle Q_{n,\alpha}^{\dagger}Q_{n,\alpha}\rangle,
\qquad
q_{n,\alpha}=\frac{2\pi n+\alpha(h)}L.
\tag{17}
$$

The zero-electric contribution is controlled by $K^\nabla/(g^2L)$. The low part of (17) is at most a constant times $H^{\mathrm{positive}}_{C,<\Lambda}/(g^2L)$ because $|b_\ell|\leq1$. The finitely shifted Weyl-wall modes remain in this positive low form; an inverse at an exact covariant zero is never inserted.

For the high part, the physical momentum weight

$$
\kappa_{\ell,\Lambda}(q)
=\chi(q/\Lambda)\frac{|b_\ell(q)|^2}{q^2}
$$

is bounded and decays as $O(\ell^{-2}|q|^{-4})$. Its vacuum-subtracted expectation is controlled by the massive local-kernel bound. Its vacuum expectation is finite and uniform in $L$: (27) of extensive-stability.md reduces its ultraviolet tail to an integral of $|q|\kappa_{\ell,\Lambda}(q)=O(|q|^{-3})$. Equations (15)–(17) therefore prove

$$
\boxed{\quad
\frac1L\int_0^Ldb\,
\langle\|\overline E_\ell(b)\|^2\rangle
\leq C_{N,m,g,\ell},\quad L\geq\max(2\ell,m^{-1}).\quad}
\tag{18}
$$

The bound is uniform in the revised sector, since there are finitely many sectors and the extensive trial bounds cover all of them. A translation-invariant source state makes the integrand independent of $b$.

## Finite mean-energy response

The mean term in the two-copy electric energy is

$$
H_{E,\mathrm{mean}}
=\frac{g^2\ell}{2}\sum_{i=1}^2\|\overline E_i\|^2.
$$

For its expectation after the right-anchored exchange, Cauchy–Schwarz gives

$$
\begin{aligned}
|\Delta\langle H_{E,\mathrm{mean}}\rangle|
\leq{}&g^2\ell\sum_i
\langle\|\overline E_i\|^2\rangle^{1/2}
\langle\|\delta\overline E_i\|^2\rangle^{1/2}\\
&+\frac{g^2\ell}{2}\sum_i
\langle\|\delta\overline E_i\|^2\rangle.
\end{aligned}
\tag{19}
$$

Equations (13) and (18), with the source ground-state density bound, yield

$$
\boxed{\quad
|\Delta\langle H_{E,\mathrm{mean}}\rangle|
\leq C_{N,m,g,\ell,\theta},\quad}
\tag{20}
$$

independent of both source circumferences. This controls the correlation with the mean electric operator without assuming it is independent of the fermions. The operator cross term with the centered cumulative current has already vanished by (3).

The remaining centered-current response uses the kernel (4). Multiplication by the smooth profile functions preserves the same $p^{-2}$ diagonal Fourier decay as for the cumulative-charge kernel. It is therefore within the current-only bounds in local-current.md. Completing the square has not introduced an additional singular current kernel.

The finite-cutoff identities (3), (6), and (7) are exact. Bounds (13), (18), and (20) are established in the continuum form and hence for convergent smooth recovery trial states in the fixed-circle construction. Such trials can approximate a continuum ground energy before the cutoff is removed. A separate claim of uniformity over all finite spacings and all circumferences simultaneously is not needed for this ordered-limit use and is not made here.

## Remaining edge requirement

The estimate closes the mean-electric part of the auxiliary smooth rotation with the correct anchor orientation. It does not make the auxiliary output a state of the desired reconnected gauge graph. Diagonal anchor invariance preserves the sum of the two edge charges; it does not identify or exchange their individual irreducible representation labels.

In particular, projecting two source edge states onto equal cut representations can have arbitrarily small probability even when their N-alities agree. Conditioning on that projection can destroy the uniform source energy-density bounds used above. A physical gluing argument still needs an isometric screening or recoupling channel with controlled buffer cost. It must also use the right-anchor orientation in (6), or supply the additional anchor increment explicitly. No thermodynamic limit is inferred from (20) alone.
