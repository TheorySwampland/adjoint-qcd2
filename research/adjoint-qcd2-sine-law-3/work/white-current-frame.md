# White-time covariance of the current frame

Status: an exact fixed-cutoff frame lemma for the temporal source construction. A holonomy-dependent orthogonal change among fiber-current controls preserves the white-time Hamiltonian, its scalar, and finite bounded junction amplitudes. The two finite colored laws need not coincide. The calibrated covariant Fourier basis admits a curvature-aligned factorization within the same retained nonzero-mode range. Mixing rotor directions, changing that range, and identifying the full torus curvature law remain separate operations.

## Fiber-current frame change

On the enlarged current-section space of [current-control-bundle.md](current-control-bundle.md), let

$$
H_R=A+\frac12\sum_{j=1}^mL_j(h)^2-C_R I.
\tag{1}
$$

The $L_j$ are self-adjoint vector-current operators acting in the fiber. In particular they commute with every scalar multiplication function of the holonomy $h$. The backbone $A$ contains the actual rotor, its mechanical connection, and the retained free/soft terms as in the fixed-cutoff construction.

Let $O(h)$ be a real orthogonal $m\times m$ matrix, smooth on each regular gauge domain, and set

$$
\widetilde L_a(h)=\sum_jO_{aj}(h)L_j(h).
\tag{2}
$$

These are again actual smooth vector-current smearings. At fixed spatial cutoff their profiles have the same finite Fourier support. On a regular domain the coefficients and required gauge derivatives are bounded, so [fixed-current-time-limit.md](fixed-current-time-limit.md) applies to them with the same backbone.

No holonomy derivative acts in the following multiplication. On the common form domain,

$$
\sum_a\|\widetilde L_a\xi\|^2
=\sum_j\|L_j\xi\|^2.
\tag{3}
$$

Consequently their closed quadratic forms, and hence their canonical self-adjoint generators, agree exactly:

$$
\boxed{\qquad
A+\frac12\sum_a\widetilde L_a^2-C_R
=A+\frac12\sum_jL_j^2-C_R=H_R.
\qquad}
\tag{4}
$$

The statement also permits an isometric rectangular mixing with $O^TO=I$, adding redundant independent noise directions. Fixed finite dimension is understood.

For each frame separately, use smooth independent Gaussian controls converging to its canonical Stratonovich Brownian enhancement. The fixed-cutoff temporal theorem identifies its averaged limit with the heat operator of (4). Thus

$$
\boxed{\quad
\lim_{S\to\infty}e^{tC_{R,S}}\mathbb E W_{R,S}^{L}(t)
=e^{-tH_R}
=\lim_{S\to\infty}e^{t\widetilde C_{R,S}}\mathbb E W_{R,S}^{\widetilde L}(t)
\quad\text{in }\mathcal S_1.
\quad}
\tag{5}
$$

Both reference normalizations must have the same prescribed fixed-$R$ limit $C_R$. Formula (3) leaves the white quadratic contraction and its canonical subtraction unchanged. It creates no new scalar or Lie-bracket contact. The same conclusion holds with the finite bounded full-field junctions of the temporal theorem, since scalar $O(h)$ commutes with the fiber junction maps and preserves their current intertwining.

This proves equality of white-time limits, not equality of the finite colored processes. Along a varying holonomy path a colored covariance changes from $k_S(t-s)I$ to $k_S(t-s)O(h_t)O(h_s)^T$. There is no need to identify those finite laws in order to apply the temporal theorem to each frame and obtain (5).

The assertion is first made on the enlarged current-section space. If a chosen rotated finite-colored law is not manifestly gauge covariant, final Gauss compression still converges by (5) to the same physical heat operator. Finite-colored Gauss invariance is not inferred from white-time equality, and no repeated infinitesimal Gauss projection is inserted. The explicitly calibrated constant polar rephasing below preserves the original finite law and does not introduce this additional finite-regulator distinction.

## Why the rotor produces no extra term here

In a stochastic representation the current drivers act vertically and do not move $h$. The rotor driver is retained independently, with the original mechanical connection. Current/rotor cross quadratic variation is zero. Hence the holonomy dependence of $O$ produces no mixed Itô drift. The operator/form identity (3) is the coordinate-independent way to state this fact and does not require an anticipative stochastic interpretation.

The restriction to fiber-current controls is material. If $X_b$ includes derivatives of the base coordinate and all directions are mixed by $O(h)$, then

$$
\sum_a\left(\sum_bO_{ab}X_b\right)^2
=\sum_bX_b^2
+\sum_{a,b,c}O_{ab}(X_bO_{ac})X_c.
\tag{6}
$$

The last term need not vanish. Such a change of rotor/current frame requires its correct geometric drift and connection transformation. It is not covered by (4). Merely leaving the old rotor term unchanged after mixing it into the current controls would give a different generator.

## Curvature alignment on the calibrated mode range

In the constant-Cartan gauge let $D_h$ be the real skew-adjoint covariant spatial derivative on periodic adjoint loops. Let $P_R(h)$ be the retained real nonzero-mode projection of the canonical current cutoff. The calibrated covariant Fourier modes diagonalize $D_h$, so

$$
[P_R(h),D_h]=0.
\tag{7}
$$

Work first on a regular gauge domain, excluding exact stabilizer zero modes. On the retained range define

$$
|D_h|=(-D_h^2)^{1/2},
\qquad
J_h=D_h|D_h|^{-1}.
\tag{8}
$$

Then $J_h$ is real orthogonal on that range. In a real orthonormal retained basis $e_j(h)$, the positive-square-root Coulomb frame and a curvature-aligned frame are

$$
v_j^{+}=g|D_h|^{-1}e_j,
\qquad
v_j^{F}=gD_h^{-1}e_j
=g|D_h|^{-1}J_h^*e_j.
\tag{9}
$$

Their columns differ only by the orthogonal matrix of $J_h^*$; their electric prefactors may be included in $g$ according to the inherited convention. Thus their current controls are related by (2), and (4) applies. The second frame has the exact retained curvature identity

$$
D_hv_j^F=ge_j,
\qquad
D_h\left(g^2|D_h|^{-2}P_R\right)D_h^*
=g^2P_R.
\tag{10}
$$

This is an allowed curvature alignment at fixed $R$. It cancels the inverse Coulomb kernel before either cutoff is removed, on precisely the nonzero-mode range where that inverse exists.

More explicitly, in each calibrated real root/Fourier plane,

$$
D_h=p_{n,\alpha}(h)\,\mathsf J,
\qquad \mathsf J^2=-I,
\qquad
J_h=\operatorname{sgn}(p_{n,\alpha}(h))\mathsf J.
\tag{11}
$$

In the periodic complex root/Fourier basis, which is independent of $h$ in the constant-Cartan chart, the same formula reads

$$
D_he^{2\pi inx/L}E_\alpha
=i\frac{2\pi n+\alpha(h)}L e^{2\pi inx/L}E_\alpha,
\qquad
\frac{D_h^{-1}}{|D_h|^{-1}}
=-i\operatorname{sgn}(2\pi n+\alpha(h)).
\tag{11a}
$$

Each such sign is fixed on the open Weyl alcove: a zero lies on a wall, apart from the omitted constant-Cartan kernel. This includes every retained soft index on a regular interior domain, not only the hard band. With fixed root/Fourier labels, the polar rephasing from $v^+$ to $v^F$ is therefore a constant orthogonal matrix in the corresponding real planes. For this specific calibrated pair of frames, rotating the independent colored coordinates by that constant matrix preserves their full finite-$S$ law as well. Their finite-colored source amplitudes agree, provided the same range and scalar convention are retained.

A more general smooth retained basis gives a holonomy-dependent orthogonal matrix. In that case the white-time statement (5) remains available even though finite-colored-law equality need not hold. This separates the explicit constant polar rephasing from a genuinely holonomy-dependent gauge-frame change.

At a wall an additional covariant frequency can vanish. Equations (8)–(10) are not definitions of an inverse on that kernel. The retained soft square and stabilizer constraint are treated by the existing wall closure, or by the regular-domain/full-linearization exhaustion of fixed-current-time-limit.md. The Cartan zero mode remains part of the compact rotor/holonomy dynamics and is not generated by $D_h^{-1}$.

## The projection and global-law boundary

The alignment in (9) keeps the same $P_R(h)$. It does not replace that projection by an independently chosen ordinary Fourier cutoff in an axial or repaired gauge. A genuine gauge transition transports the retained range. Cutting again to a new fixed integer band can change the range rather than merely its orthonormal basis. Integer spectral-flow relabeling produces edge-mode differences; general spatial gauge multiplication can mix many Fourier coefficients. Neither operation is the fiber-index rotation in (2).

For a different range $\widetilde P_R(h)$, the covariance is $g^2\widetilde P_R(h)$ after (10). Equality with $g^2P_R(h)$ has not been proved by an orthogonal-frame identity, and its limiting comparison still requires an estimate. The compact rotor zero mode and global torus endpoint/holonomy law must also be identified in the same construction.

Thus the finite-colored-law difference is no longer an obstruction when the two proposed current frames differ only within the same retained fiber range: both converge to $H_R$. What remains for canonical/rough torus matching is the actual range, zero-mode, and gauge-law comparison, together with convergence of the critical quadratic functional. This note does not infer that last comparison from the white-time generator identity alone.

## Absolute trace and source ratio

The generator identity (4) preserves the canonical scalar exactly. In a later comparison with another geometric regulator, an absolute trace identity must also retain its specified finite scalar difference. For the normalized source ratio, a genuinely source-independent difference cancels instead: if at one fixed geometry

$$
\mathcal Z_a=e^{c}Z_a,\qquad \mathcal Z_1=e^{c}Z_1,
\qquad Z_1>0,
$$

then $\mathcal Z_a/\mathcal Z_1=Z_a/Z_1$. The common scalar can differ between the two transfer orientations and still cancel within each orientation. Thus matching that finite scalar absolutely is not a necessary additional obstacle for a normalized source/ordinary rotation identity or its positive fusion inequality.

The required premise is that the two constructions have been identified on the same field law and differ only by that common source-independent normalization, with the actual source and coupons retained. Common affine level and the inherited normal-ordering prescription fix the source independence of the bulk subtraction. They do not by themselves prove the still-separate field-law/range comparison or remove a source-dependent seam term. No ratio with a vanishing or signed denominator is inferred from this observation.
