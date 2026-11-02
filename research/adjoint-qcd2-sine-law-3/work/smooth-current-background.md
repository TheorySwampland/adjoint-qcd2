# Summing a smooth current background

Status: an entire trace-class Dyson construction for a fixed smooth background in every finite canonical source representation. It turns a correctly matched distributional free-current sewing identity into an identity at arbitrary smooth background amplitude. It does not justify averaging that entire series over a rough Gaussian field, or replace the geometric identification of the full source and its spin/center corner.

## Current energy bound

Fix the spatial circumference and one of the finite source-module sums in [temporal-source-trace.md](temporal-source-trace.md). Let \(G=H_{\mathrm{free}}+C\geq1\), including the appropriate left and right current energy, on the fixed source Hilbert space. The affine Sugawara estimate gives

\[
\|J(f)G^{-1/2}\|\leq C_f,
\qquad
Z_G(t)=\operatorname{Tr}e^{-tG}<\infty
\quad(t>0).
\tag{1}
\]

For a finite collection of source representations the constants can be chosen uniformly over that collection. Their actual finite Clifford multiplicities are retained in the heat trace. The currents are even, so (1) applies in both parity blocks.

Let \(B_A(t)\) be the linear left/right current coupling to a fixed smooth vector connection. On a finite Euclidean time interval \([0,\beta]\),

\[
M_A:=\sup_{0\leq t\leq\beta}
\|B_A(t)G^{-1/2}\|<\infty.
\tag{2}
\]

This norm is controlled by a fixed spatial Sobolev seminorm of the smooth connection. It is not asserted finite uniformly for the axial white-noise histories. Temporal and spatial components may have their respective real or imaginary coefficients; the estimate uses their absolute values.

## An explicit Dyson majorant

For a complex parameter \(z\), expand the evolution with generator \(G+zB_A(t)\). In the \(n\)-th ordered coefficient write the heat gaps as \(r_0,\ldots,r_n\geq0\), with \(\sum r_j=\beta\). Assign to each of the \(n\) current factors half of its following heat gap. Equation (1) gives

\[
\|B_A(t)e^{-rG/2}\|
\leq M_A\sup_{x\geq1}\sqrt{x}e^{-rx/2}
\leq\frac{M_A}{\sqrt{er}}
\qquad(r>0).
\tag{3}
\]

The unused heat factors have total time at least \(\beta/2\). Schatten Hölder bounds their product, with the intervening bounded factors, by \(Z_G(\beta/2)\) times the product of (3). The simplex integral is

\[
\int_{\substack{r_j\geq0\\\sum r_j=\beta}}
\prod_{j=1}^n r_j^{-1/2}\,\mathrm d r_1\cdots\mathrm d r_n
=\frac{\pi^{n/2}\beta^{n/2}}{\Gamma(1+n/2)}.
\tag{4}
\]

Consequently the trace norm of the ordered coefficient \(U_A^{(n)}(\beta)\) obeys

\[
\boxed{\qquad
\|U_A^{(n)}(\beta)\|_1
\leq Z_G(\beta/2)
\frac{\bigl(M_A\sqrt{\pi\beta/e}\bigr)^n}
{\Gamma(1+n/2)}.
\qquad}
\tag{5}
\]

The same argument without the reserved trace ideal bounds the operator norm. Thus the Dyson series is entire in \(z\), in trace norm at every positive time, and locally uniform on bounded sets of the smooth-background seminorm in (2). The shift from \(G\) back to \(H_{\mathrm{free}}\) only contributes its fixed scalar exponential.

Finite-dimensional free-energy restrictions give the usual nonautonomous evolution. The bound (5) passes each ordered coefficient to the common current form core and sums uniformly. Its operator-norm version gives uniqueness of the resulting Volterra evolution. This identifies the series with the canonical time-dependent current evolution, rather than only defining an unrelated formal generating function.

## Full junction and seam

Insert finitely many bounded full field junctions at fixed times, with positive intervening heat lengths. Their actual source and target modules are included in a finite direct sum. On each heat segment apply (5), and multiply the resulting entire evolutions and the bounded junctions. One segment can retain its trace ideal while the others use their operator-norm bounds. The resulting closed network amplitude is entire in \(z\), with its original junction matrices and both q-type parity contributions.

No commutation with the reference free operator is required for a bounded insertion at a fixed cut. In particular an actual center implementer or spin gluing operator can remain at that cut. It is not replaced by its eigenvalue, a freely chosen phase, or the same electric-sector projector after rotation.

The canonical background also has its specified scalar contact term. Write it as \(c_A(t)\), including any common reference contribution. For the vector-current gauge completion its background-dependent part is quadratic in \(A\), so rescaling \(A\mapsto zA\) multiplies it by \(z^2\). Its scalar exponential is entire and may be included separately. The affine level fixes the same local singular contraction in the ordinary and source representations; the actual finite contact prescription must still be the one retained on both sides of the desired identity.

## Extending a geometric identity

Suppose a free spin-world-sheet construction has already identified the actual horizontal and temporal defect objects, their full junctions, and their spin/center corner data. Suppose its distributional current-insertion sewing identity holds in the same contact prescription as the canonical source evolution. Smearing the \(n\)-current identity with a smooth background then identifies the \(n\)-th Taylor coefficients of the two canonical amplitudes, with the background transformed as a one-form under the change of transfer orientation.

The locally uniform entire convergence in (5), including the scalar contact factor and the finite bounded insertions, gives

\[
\boxed{\quad
\text{matched free distributional current sewing}
\ \Longrightarrow\
\text{the corresponding identity for every smooth background}.
\quad}
\tag{6}
\]

Equality of characters at zero background is not the hypothesis of (6). Nor is equality only at separated insertion points sufficient if the collision distributions and local vector-gauge contact term have not been identified. The geometric source identification remains the separate step described in [current-network-rotation.md](current-network-rotation.md).

## Rough-field boundary

For a fixed smooth connection, \(M_A\) is finite and (5) is summable at every amplitude. Under the Gaussian gauge measure, moments of \(M_A^n\) can grow with \(n\), and the relevant smooth seminorm can diverge with the field cutoff. Therefore (5) alone is not a dominated-convergence argument for the rough gauge integral. The all-order Gevrey estimate in [current-cycle-majorant.md](current-cycle-majorant.md) and the amplitude estimates in [massless-determinant-amplitude.md](massless-determinant-amplitude.md) address different aspects of that remaining step.

Once a complete weak-area rough network matches the smooth construction and the canonical transfers, [weak-area-continuation.md](weak-area-continuation.md) extends its trace identity in the circumference variable. Neither continuation substitutes for that weak-area matching.
