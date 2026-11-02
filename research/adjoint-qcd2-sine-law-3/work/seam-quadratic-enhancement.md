# Quadratic enhancement across an axial seam

Status: a local quadratic-enhancement construction for the coupled seam approximants in [torus-axial-atlas.md](torus-axial-atlas.md). It retains independent white-noise pieces before smoothing and treats the edge gauge through the same Brownian rough path. A stochastic commutator gains positive regularity. The critical polarization then has only the diagonal Gaussian counterterms; cross terms are centered Gaussian products multiplied by continuous random color rotations. This supplies the seam input needed by finite-atlas quadratic sewing. It does not compare the law of these approximants with the canonical finite-cutoff law, or provide global uniform integrability. The derivation awaits independent review.

## The same noise on the two sides

On a horizontal seam chart, the two sides of the fundamental rectangle correspond to disjoint vertical noise bands. Let

$$
\xi_r=1_{E_r}\xi,
\qquad r=1,\ldots,m,
\tag{1}
$$

where the fixed bands \(E_r\) are disjoint. The two-strip case has \(m=2\); corner charts require only finitely many pieces. The components in (1) are independent under the original white-noise reference law. This remains the reference for Wick products even when the eventual torus law reweights it and the edge holonomies depend on the full noise.

The decomposition is made **before** mollifying. Smooth the horizontal coordinate first, construct the edge holonomy from that same smoothed driver, and smooth the vertical coordinate after gluing the strips. Since an edge rotation \(O_{r,\varepsilon}(x)\) depends only on the horizontal coordinate, it commutes with the second smoothing. Thus the seam curvature approximation has the exact form

$$
\eta_\varepsilon
=\sum_r O_{r,\varepsilon}(x)
\bigl(\rho^y_\varepsilon\rho^x_\varepsilon\xi_r\bigr),
\tag{2}
$$

with the prescribed constant seam rotations included among the \(O_r\). These are smooth orthogonal adjoint matrices at each positive cutoff. Formula (2) is a concrete product-mollifier scheme, not an assertion that the cited square theorem states this particular scheme verbatim. The Gaussian rough-path estimates extend to it because its covariance and mixed second-level kernels have the same finite-moment bounds and converge with a positive power rate. Equivalently, the estimates are obtained by applying the one-coordinate mollifier estimates successively.

Using \(1_{E_r}\rho_\varepsilon\xi\) instead would generally mix the independent pieces near their artificial boundaries. That is not the convention in (1)–(2). The global smooth connection construction and any subsequent secondary smoothing retain (2) up to an error chosen to vanish in the local rough-additive and finite-cutoff quadratic norms.

## Positive regularity of the seam commutator

Let \(L\) be the order \(-1\) transverse reconstruction operator used in the local Coulomb chart. Its kernel has the usual two-dimensional bound \(|K(z-w)|\lesssim |z-w|^{-1}\), with smooth cutoff terms retained. The [Brownian rotation commutator](brownian-rotation-commutator.md) proves, for every \(r_0<1/2\),

$$
L\bigl(O_{r,\varepsilon}\rho_\varepsilon\xi_r\bigr)
=O_{r,\varepsilon}L(\rho_\varepsilon\xi_r)
+R_{r,\varepsilon},
\tag{3}
$$

where \(R_{r,\varepsilon}\) converges in \(C^{r_0}\), with a positive cutoff rate after a slight loss of exponent. The estimate allows a fixed half-strip indicator in the noise kernel. It uses the actual joint Brownian edge and strip driver and therefore does not assume independence of \(O_r\) and \(\xi_r\).

The mechanism is useful to state explicitly. The commutator kernel contains

$$
K(z-w)\bigl(O_r(w_x)-O_r(z_x)\bigr).
\tag{4}
$$

Brownian rotation increments contribute a half power in \(|w_x-z_x|\). The anticipating factor \(O_r(z_x)\) is handled by the divergence/Malliavin identity, not by an invalid deterministic multiplication of \(C^\alpha\) and white noise. The resulting drift has an integrable kernel. Compact-group insertion formulas bound its Malliavin derivatives, and the unrepaired Brownian rotation's diagonal Stratonovich correction vanishes through \(\sum_a[T_a,T_a]=0\). The smooth right factor introduced by endpoint repair can have a nonzero finite correction; it is explicitly retained as a smoother remainder and tends to zero with the repair parameter. The same estimates apply to the smooth Wong–Zakai approximants in (2).

Put

$$
\zeta_{r,\varepsilon}=L(\rho_\varepsilon\xi_r).
$$

Each \(\zeta_{r,\varepsilon}\) is a linear Gaussian field, with the different \(r\) independent. Equation (3) gives

$$
L\eta_\varepsilon
=\sum_r O_{r,\varepsilon}\zeta_{r,\varepsilon}
+R_\varepsilon,
\qquad R_\varepsilon\longrightarrow R\in C^{r_0}.
\tag{5}
$$

The local Coulomb formula then multiplies (5) by its own adjoint gauge rotation and adds its \(C^{3\alpha-1}\) remainder. Products of adjoint rotations remain orthogonal. Therefore the actual local Coulomb representative on a seam chart has the form

$$
B_\varepsilon
=\sum_{r=1}^m \mathcal O_{r,\varepsilon}\zeta_{r,\varepsilon}
+\mathcal R_\varepsilon,
\tag{6}
$$

with coupled convergence in

$$
\mathcal O_r\in C^\alpha,
\qquad \zeta_r\in C^{-\kappa},
\qquad \mathcal R\in C^s,
\qquad \alpha>2\kappa,\quad s>\kappa.
\tag{7}
$$

The bounds are uniform on bounded rough-path strata. The explicit endpoint repair in the atlas construction adds only a vanishing positive-regularity curvature remainder and a smooth finite-dimensional factor in the rotations; the uniform parameter version of the Brownian commutator estimate covers that factor. No inverse commutator differential enters.

## The finite-rotation quadratic formula

Fix a protected cutoff \(\chi\), and let \(\Pi\) be the same self-adjoint polarization operator as in [rough-gauge-quadratic.md](rough-gauge-quadratic.md). It has order-zero color-scalar principal part and lower-order finite-geometry terms. Write

$$
Z_r=\chi\zeta_r,
\qquad R_\chi=\chi\mathcal R,
\qquad
Q(a)=\frac12\langle a,\Pi a\rangle.
$$

For smooth approximants, expanding the quadratic form and commuting the rotation at the second insertion gives

$$
\begin{aligned}
Q(\chi B)
={}&\sum_r Q(Z_r)
+\frac12\sum_{r\ne s}
\langle Z_r,\mathcal O_r^T\mathcal O_s\Pi Z_s\rangle\\
&+\frac12\sum_{r,s}
\langle Z_r,\mathcal O_r^T[\Pi,\mathcal O_s]Z_s\rangle\\
&+\left\langle\sum_r\mathcal O_rZ_r,\Pi R_\chi\right\rangle
+Q(R_\chi).
\end{aligned}
\tag{8}
$$

Orthogonality is used in the first line when \(r=s\). The commutator terms and the terms containing \(R_\chi\) are continuous by the same estimates as in the one-rotation proof: \([\Pi,\mathcal O_s]Z_s\in C^{\alpha-\kappa}\), and \(\alpha>2\kappa\), \(s>\kappa\) permit the remaining products.

The off-diagonal term in the first line requires a different argument. For \(r\ne s\), the matrix-valued Gaussian product

$$
\mathcal W_{rs}^{ab}
=\sum_\mu Z_{r,\mu}^{a}(\Pi Z_s)_{\mu}^{b}
\tag{9}
$$

has zero contraction because the two white-noise pieces are independent. Its smooth approximants converge as a centered second-chaos distribution in every finite \(L^p(C^{-\delta})\), for every \(\delta>0\), with a positive cutoff rate after a small regularity loss. The covariance kernels of \(Z_r\) and \(\Pi Z_r\) have at most logarithmic diagonal growth; their products therefore have the standard logarithmic-square bound. Equivalently, testing (9) against a smooth function gives a Hilbert–Schmidt quadratic kernel of order \(-2\). Half-strip restrictions preserve these bounds. The cutoff rates follow from the same kernel estimate with a small fractional Sobolev gain; multiplication by a half-strip indicator is bounded at orders strictly below \(1/2\).

The coefficient \(\mathcal O_r^T\mathcal O_s\) is \(C^\alpha\), so it can multiply the limiting \(\mathcal W_{rs}\) after choosing \(\delta<\alpha\). This remains valid when that coefficient depends on all the noises. Independence was used to construct the Gaussian product in (9), not to factor its expectation after multiplication by the random coefficient.

Define the deterministic local subtraction

$$
c_{\chi,\varepsilon}
=\sum_r\mathbb E Q(Z_{r,\varepsilon}).
\tag{10}
$$

The diagonal terms are the Gaussian Wick quadratics already controlled in the one-rotation argument. Equations (8)–(10) prove

$$
\boxed{\qquad
Q(\chi B_\varepsilon)-c_{\chi,\varepsilon}
\longrightarrow\widehat Q_\chi^{\rm seam}
\qquad}
\tag{11}
$$

in probability, and with positive finite-\(L^p\) cutoff rates on the bounded strata just specified. There is no additional divergent cross counterterm. Formula (10) includes the actual Gaussian covariance and all finite local kernel terms. A comparison with a different smoothing convention must retain its finite covariance-trace difference, as in equation (15) of rough-gauge-quadratic.md.

## What this supplies to global sewing

The local Coulomb charts across the seams now carry the same type of critical quadratic enhancement as the interior charts. The fields, rotations, and Gaussian products come from the joint connection construction, not from separately coupled copies of a disk law. The finite piece decomposition also handles corner charts, since the exact edge cocycle fixes the constant rotations relating their finitely many noise bands.

The finite-atlas gauge changes and quadratic localization identity can therefore be applied to (11) without introducing a new divergent seam subtraction. Together with the Schatten-three convergence of the regular representatives, this supplies the probability-level ordinary determinant-amplitude input on that coupled global approximation. The Majorana orientation and any nonordinary source insertion retain their separate requirements.

The scope of the probability construction remains material. Its continuum torus weight is the one in torus-axial-atlas.md, and its boundary correction and secondary smoothing are part of the chosen approximation. Neither (11) nor equality of limiting gauge classes proves equality with the specified canonical finite-cutoff integral. The separate [polynomial cutoff-stratum theorem](rough-gauge-sewing.md#polynomial-cutoff-stratum) supplies global finite-\(L^p\) convergence under a weak-area margin by controlling these constants quantitatively. Canonical law and scalar matching, and removal of that margin, remain physical comparisons; the seam's critical quadratic product is no longer being inferred from rough field convergence alone.
