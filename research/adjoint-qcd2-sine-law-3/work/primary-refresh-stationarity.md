# Ground stationarity under primary refresh

Status: exact ground stationarity bounds the *entire exterior electric-information loss* caused by one physical primary refresh by a fixed local cost. It also gives a uniform refresh-curvature budget, while a finite-difference calculation identifies the singular small-refresh scale that this budget permits. A separate normalized cooling construction now removes the refreshed state's excess energy density without a gap assumption. Retention of its created primary Gram under that cooling remains unproved. No positive tangent mass coefficient is inferred.

The physical packet and complete energy estimate are those of [primary-refresh-energy.md](primary-refresh-energy.md). The current Hamiltonian, gauge mean, common scalar and arbitrary exterior correlations are retained. The two supporting new calculations are [refresh-linear-response.md](refresh-linear-response.md) and [refresh-cooling.md](refresh-cooling.md).

## The actual ground comparison

Let $P_L=X_L\otimes I_{\mathrm{Cl}}$ be the normalized positive scalar-current ground, including its physical gauge dependence. Put

$$
h_L=H_{0,L}^{\mathrm{loc}}-E_*(L)\geq0,
\qquad h_LP_L=0.
\tag{1}
$$

For a fixed physical packet interval $I$ with $\ell\asymp g^{-1}$, use the anchored color channel

$$
\rho_t=(1-t)P_L^2+t\mathcal C_I(P_L^2),
\qquad P_{L,t}=\sqrt{\rho_t}.
\tag{2}
$$

It preserves normalization, neutrality and the physical reflection/gauge domain. The established estimate is

$$
0\leq f_L(t):=\langle P_{L,t},h_LP_{L,t}\rangle
\leq K_Ngt,\qquad 0\leq t\leq1,
\tag{3}
$$

with $K_N$ independent of circumference. Its input moments are the actual translation-invariant ground's local stress and covariant averaged-electric moments.

There is an exact identity, requiring no derivative in $t$:

$$
\boxed{\quad
f_L(t)
=\left\|h_L^{1/2}(P_{L,t}-P_L)\right\|^2 .
\quad}
\tag{4}
$$

It follows from the ground equation and the closed quadratic form. The identity retains the entire $2^{N-1}$ ground multiplicity; subtracting the scalar ground energy does not impose a false uniqueness condition on the full fermion Hilbert space.

## Exterior information loss has a uniform local budget

Take an enlarged interval $I^+$ containing every packet Wilson path, with fixed physical width. In the actual unreduced frame the channel commutes with each exterior electric transport. Square-root affinity contraction therefore makes the exterior electric derivative form nonincreasing.

Define its loss by

$$
\mathscr L_{L,I}(t)=
q_{E,(I^+)^c}^{\mathrm{loc}}[P_L]
-q_{E,(I^+)^c}^{\mathrm{loc}}[P_{L,t}]
\geq0.
\tag{5}
$$

This is a difference of the matching regularized forms before the common scalar is removed. Equivalently it is the increasing limit of their square-root metric-contraction deficits over finitely many smooth exterior electric tests. The scalar cancels because the packet channel preserves pointwise trace. Thus (5) contains no unsubtracted raw vacuum electric norm.

Let

$$
\mathscr A_{L,I}(t)=
\left(q_{\mathrm{free}}[P_{L,t}]-q_{\mathrm{free}}[P_L]\right)
+\left(q_{E,I^+}^{\mathrm{loc}}[P_{L,t}]
-q_{E,I^+}^{\mathrm{loc}}[P_L]\right).
\tag{6}
$$

The first difference is local even though the free operator is written globally: its dual channel difference is the bounded packet kinetic commutator. The second contains the actual mean square and complete centered Dirichlet-current form. The single-packet proof gives
$\mathscr A_{L,I}(t)\leq K_Ngt$.
Since

$$
f_L(t)=\mathscr A_{L,I}(t)-\mathscr L_{L,I}(t),
$$

the exact ground inequality $f_L(t)\geq0$ proves

$$
\boxed{\qquad
0\leq\mathscr L_{L,I}(t)
\leq\mathscr A_{L,I}(t)
\leq K_Ngt .
\qquad}
\tag{7}
$$

This bounds an exterior quantity extending around the entire circle by a packet-scale constant. It does not discard the exterior or replace it by a marginal state. All correlations responsible for the metric-contraction deficit remain in (5).

The bound is stronger than simply saying that the refreshed state has finite energy. A refresh that removed a larger amount of exterior electric-information energy than (7) would lower the actual ground energy, because its complete local replacement cost has already been controlled.

## A finite exterior susceptibility

The function $q_{E,(I^+)^c}^{\mathrm{loc}}[\sqrt{\rho_t}]$ is convex in the affine density path. Therefore $\mathscr L_{L,I}$ is concave, with $\mathscr L_{L,I}(0)=0$. Its right derivative at zero exists as an extended nonnegative number. Equation (7) makes it finite:

$$
\boxed{\quad
\mathscr I_{L,I}^{\mathrm{ext}}
:=\lim_{t\downarrow0}\frac{\mathscr L_{L,I}(t)}t
\in[0,K_Ng].
\quad}
\tag{8}
$$

Thus the actual ground has a circumference-uniform exterior electric metric susceptibility to this primary-bit refresh. This statement is about the precise affine density channel (2), not an arbitrary entropy functional or an averaged global gauge field.

It does not prove a strict binary entropy deficit. The binary Holevo quantity in primary-affinity.md measures distinguishability of two entire chiral densities. Equation (8) instead controls how much of a particular exterior electric Dirichlet form is lost under their color-averaged mixing. No established model inequality identifies these two quantities, and the current algebra need not resolve every primary extension bit by finitely many local current directions.

## The global Jensen deficit is also local in size

Convexity of the positive-amplitude energy gives the nonnegative quantity

$$
\mathscr J_L(t)=
(1-t)q_0[P_L]+tq_0[P_{L,1}]-q_0[P_{L,t}]
=t f_L(1)-f_L(t).
\tag{9}
$$

The linear one-chiral and scalar parts cancel from this deficit. It is entirely the sum of current Wigner–Yanase and gauge Hellinger convexity deficits. Equations (3) and (9) give

$$
0\leq \mathscr J_L(t)\leq K_Ngt.
\tag{10}
$$

The energy $f_L$ is convex, $f_L(0)=0$, and $0\leq f_L(t)\leq K_Ngt$. In particular its second derivative, interpreted as a nonnegative measure when necessary, has the finite budget

$$
\boxed{\quad
\int_{(0,a]}d f_L'(t)
\leq\frac{K_Ng}{1-a},
\qquad 0<a<1.
\quad}
\tag{11}
$$

To see this, the right derivative at zero is nonnegative, while convexity bounds the right derivative at $a$ by
$(f_L(1)-f_L(a))/(1-a)\leq K_Ng/(1-a)$.
This is an integrated curvature bound. It is not a pointwise bound on a Hessian at $t=0$.

## Why ordinary stationarity is not uniform

In a finite faithful approximation the square-root derivative solves

$$
P_LY+YP_L=\mathcal C_I(P_L^2)-P_L^2,
\qquad
Y_{ij}=
\frac{(\mathcal C_I(P_L^2)-P_L^2)_{ij}}{p_i+p_j}
\tag{12}
$$

in an eigenbasis $P_Le_i=p_ie_i$. If this derivative converges in the physical $h_L$ form norm, (4) gives $f_L'(0+)=0$. Faithfulness alone does not prove that convergence. In the continuum there can be arbitrarily small conditional eigenvalues $p_i$ even at a fixed circumference.

The finite-difference theorem in [refresh-linear-response.md](refresh-linear-response.md) avoids this assumption. Define the original packet affinities

$$
\gamma_L=\sum_{a=1}^{N^2-1}
\operatorname{Tr}(P_LU_aP_LU_a).
$$

For $\gamma_L\leq1$, put $\varepsilon_L=\sqrt{\gamma_L}$. With $\Delta_L>0$ the actual fixed-circle gap above the entire ground multiplet and a fixed-rank constant $c_N$, that theorem proves

$$
\boxed{\quad
f_L(t)\geq
\Delta_L\left[
\frac{t^2(1-\varepsilon_L)^2}
{\left(\sqrt{\varepsilon_L+t}+\sqrt{\varepsilon_L}\right)^2}
-c_N^2t^2
\right].
\quad}
\tag{13}
$$

The term subtracted on the right controls the projection of $P_{L,t}-P_L$ onto the *full* exact Clifford ground space. That projection is $O_N(t)$, so it cannot absorb the order-$\sqrt t$ displacement caused by almost disjoint primary-flipped density supports.

When $\varepsilon_L\ll t\ll1$, (13) is of order $\Delta_L t$; when $t\ll\varepsilon_L$, it is of order $\Delta_Lt^2/\varepsilon_L$. Thus a vanishing original affinity can be accommodated by an increasingly narrow quadratic-response interval. The total curvature spent in such a layer is finite, so (11) does not exclude it. The upper bound $K_Ngt$ is compatible with this behavior.

If the derivative in (12) exists in Hilbert–Schmidt norm, the same argument gives

$$
\|Y\|_2^2\geq
\frac{1-\sqrt{\gamma_L}}{4\sqrt{\gamma_L}}
\qquad(\gamma_L\leq1/4),
\tag{14}
$$

whereas its exact-ground component stays bounded at fixed rank. This explains precisely where an informal first-variation proof would fail: the primary-specific conditional inverse in (12) is not controlled by the known local stress, electric mean, or source-Casimir bound.

## Cooling removes excess density without retaining a known Gram

There is now an actual energetic continuation beyond the off-tangent tradeoff. Let $P_{L,\boldsymbol t}$ be the scalarized, translation-averaged output of $M_L$ disjoint refreshes. Its empty channel word gives the operator inequality

$$
P_{L,\boldsymbol t}\geq a_LX_L,
\qquad
a_L=\prod_j\sqrt{1-t_j}.
\tag{15}
$$

For normalized imaginary-time evolution

$$
\widehat P_{L,s}
=\frac{e^{-s(H_{\mathrm{cur},L}-E_*)}
P_{L,\boldsymbol t}}
{\|e^{-s(H_{\mathrm{cur},L}-E_*)}
P_{L,\boldsymbol t}\|},
\tag{16}
$$

[refresh-cooling.md](refresh-cooling.md) proves

$$
\boxed{\quad
\langle h_L\rangle_{\widehat P_{L,s}}
\leq
\min\left\{
C_Ng\sum_jt_j,\;
\frac1{2s}\sum_j[-\log(1-t_j)]
\right\}.
\quad}
\tag{17}
$$

For a fixed nonzero refresh strength and $M_L\asymp gL$, any sequence with $gs_L\to\infty$ therefore gives genuine neutral scalar-current tangent amplitudes. No uniform gap and no reverse order of the stipulated physical limits is used.

The missing part is now specifically the primary channel during that actual cooling. At fixed physical band $Q$, its exact normalized evolution is

$$
\frac d{ds}\Gamma_Q(\widehat P_{L,s})
=-2\operatorname{Re}
\langle h_L\widehat P_{L,s},
\mathcal M_{Q,L}\widehat P_{L,s}\rangle
+2\langle h_L\rangle_{\widehat P_{L,s}}
\Gamma_Q(\widehat P_{L,s}).
\tag{18}
$$

There is no established sign for (18). The available cone lower bound retains only the original ground's unknown Gram, not the newly created packet contribution. At each fixed $L$, long cooling returns that same current ground. Thus the energy result (17) cannot be silently paired with the uncooled Gram lower bound.

## Use of the additional cache input

The newly authorized read-only [source-electric-response attempt](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md) is accepted at its pinned local revision $e2eebb6$. Its [local current-variance theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/local-current-variance.md) directly strengthens the fixed-width moment input in (3) and (7): current second moments are controlled by the local shifted stress, with representation multiplicity and exterior correlations retained.

Its fractional inverse-grade estimate concerns a different inverse. In its stated SU(2) ground/sign setting it controls powers of $D_h^{-1}$ with $D_h\asymp1+L_0$. Equation (12) contains inverse sums of eigenvalues of the *chiral density square root*. No relation identifying these spectral variables is supplied by the current Hamiltonian or the cache result. Those inverse-grade moments therefore cannot be substituted for a bound on (12). The present argument uses no fixed-small-rank calculation and does not generalize that cached theorem beyond its recorded scope.

The new quantitative output is (7)–(11), together with the actual finite-difference and cooling constructions. A nonzero tangent witness still needs a primary-specific recovery/retention estimate or another lower bound that survives removal of excess density. The local energy cost, stationarity budget, and normalized cooling alone do not supply it.
