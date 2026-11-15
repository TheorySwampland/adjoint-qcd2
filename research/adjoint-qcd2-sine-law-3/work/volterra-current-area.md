# Volterra trace for the current-driven spatial area

Date: 2026-11-15.

Status: a direct equal-time trace estimate for the actual interval Volterra kernel. It permits the current-dependent predictable rotation and the nonsmooth interval indicator. The estimate has the interval-length and symmetric-difference factors needed for rough-additive-function second moments. The limiting antisymmetric area has no additional diagonal drift. The accompanying ordered Itô term obeys the usual geometric moment bounds without a conditional Gaussian assumption. The full rough-additive-function convergence and its local Coulomb application are assembled separately.

The completed current martingale and its vanishing finite-variation curvature remainder are those of [current-driven-curvature.md](current-driven-curvature.md). The deterministic smooth-symbol extension in [adapted-current-enhancement.md](adapted-current-enhancement.md) does not itself cover the interval indicator; the argument below handles it directly.

## The interval kernel

Use a unit spatial circle, and place every interval below in one coordinate chart, with length at most \(1/4\). Fixed rescalings cover the physical circumference. Let \(P_R\) project onto Fourier modes \(|n|\leq R\), and let \(D_R\) be its Dirichlet kernel. Let \(T\) be a fixed real skew color matrix. Its trace vanishes. The Lie-bracket components are particular choices of \(T\); no rank-specific property is used.

For an interval \(I\), define the self-adjoint spatial kernel

$$
V_I(x,y)=1_I(x)1_I(y)\operatorname{sgn}(y-x)T.
\tag{1}
$$

The two antisymmetries, spatial and color, make (1) self-adjoint. Its overall normalization can be included in \(T\). Given an orthogonal \(O\in C^\alpha(S^1;O(d))\), \(0<\alpha<1\), put

$$
\mathcal D_R(I;O)
=\operatorname{Tr}\bigl(P_R O^*V_I O P_R\bigr).
\tag{2}
$$

This is a finite spatial trace. The unrotated trace is zero for every \(R\), since \(\operatorname{tr}T=0\).

Set \(K=[O]_{C^\alpha}\). A direct kernel calculation gives

$$
\mathcal D_R(I;O)=\int D_R(h)F_I(h)\,dh,
\qquad
F_I(h)=\operatorname{sgn}(h)
\int_{I\cap(I-h)}
\operatorname{tr}\bigl[T O(x+h)O(x)^*\bigr]dx.
\tag{3}
$$

Extend \(F_I\) by zero outside \([-|I|,|I|]\), and set \(F_I(0)=0\). Orthogonality and the zero color trace imply

$$
\left|\operatorname{tr}\bigl[T O(x+h)O(x)^*\bigr]\right|
\leq C_TK|h|^\alpha.
\tag{4}
$$

This is the cancellation used at the spatial diagonal. No expectation or stochastic independence is involved.

## The moving-endpoint bound

Write \(\ell=|I|\). The exact bounds needed below are

$$
\|F_I\|_\infty\leq C_TK\ell^{1+\alpha},
\qquad [F_I]_{C^\alpha}\leq C_{T,\alpha}K\ell.
\tag{5}
$$

The first follows directly from (4). For the second, compare two shifts \(h,h'\) of the same sign. On their common overlap the integrand changes by at most \(C_TK|h-h'|^\alpha\), and the overlap has length at most \(\ell\). The changed endpoint strip has length at most \(\min(|h-h'|,\ell)\). Its integrand is bounded by \(C_TK\ell^\alpha\). The inequality

$$
\min(\delta,\ell)\ell^\alpha
\leq \ell\delta^\alpha
\tag{6}
$$

controls this boundary contribution. The same argument applies when a shifted overlap disappears at \(|h|=\ell\). For opposite signs, use (4) and \(|h|+|h'|=|h-h'|\). Thus the endpoint discontinuity of \(1_I\) causes no loss in (5).

Fourier partial sums of a \(C^\alpha\) function obey

$$
|(P_Rf)(0)-f(0)|
\leq C_\alpha R^{-\alpha}\log(2+R)\|f\|_{C^\alpha}.
\tag{7}
$$

For completeness, approximate \(f\) by a Fourier-supported approximate identity of bandwidth at most \(R\), with uniform error \(O(R^{-\alpha})\), and use the \(O(\log(2+R))\) operator norm of the Dirichlet partial sum on continuous functions. Combining (3), (5), and \(F_I(0)=0\) proves

$$
\boxed{\qquad
|\mathcal D_R(I;O)|
\leq C_{T,\alpha}K\ell R^{-\alpha}\log(2+R).
\qquad}
\tag{8}
$$

There is also a useful bound uniform in the cutoff:

$$
|\mathcal D_R(I;O)|\leq C_{T,\alpha}K\ell^{1+\alpha}.
\tag{9}
$$

Indeed, \(|D_R(h)|\leq C\min(R+1,|h|^{-1})\), and (4) in (3) reduces the integral to \(C K\ell\int_0^\ell\min(R+1,h^{-1})h^\alpha dh\). This is bounded by the right side of (9).

## Symmetric difference of intervals

Let \(I,J\) be intervals in the same protected chart. Set

$$
\ell_* =\max(|I|,|J|),
\qquad \mu=|I\mathbin\triangle J|.
$$

For each shift, the symmetric difference of their two overlaps has measure at most \(2\mu\). Hence

$$
\|F_I-F_J\|_\infty
\leq C_TK\mu\ell_*^\alpha,
\qquad
[F_I-F_J]_{C^\alpha}\leq C_{T,\alpha}K\ell_*.
\tag{10}
$$

Interpolation between these bounds at exponent \(\alpha/2\) gives

$$
\|F_I-F_J\|_{C^{\alpha/2}}
\leq C_{T,\alpha}K
\ell_*^{(1+\alpha)/2}\mu^{1/2}.
\tag{11}
$$

Both functions vanish at zero. Apply (7) with exponent \(\alpha/2\), and use \(\ell_*\leq1\), to obtain the geometric comparison

$$
\boxed{\qquad
|\mathcal D_R(I;O)-\mathcal D_R(J;O)|
\leq C_{T,\alpha}K
R^{-\alpha/2}\log(2+R)
\sqrt{\ell_*\mu}.
\qquad}
\tag{12}
$$

The stronger factor \(\ell_*^{(1+\alpha)/2}\mu^{1/2}\) remains available. A more general interpolation exponent \(0<\theta<1\) gives cutoff power \(R^{-\alpha\theta}\), symmetric-difference power \(\mu^{1-\theta}\), and interval factor \(\ell_*^{\alpha(1-\theta)+\theta}\). The symmetric choice in (12) is the one needed for the second-level geometric moment.

## Slicing an axial strip

Let a line in a protected rectangle be the graph of an affine height \(h:I\to[0,T_0]\), and let

$$
D_h=\{(s,x):x\in I,\ 0<s<h(x)\},
\qquad I_s=\{x\in I:s<h(x)\}.
\tag{13}
$$

Each \(I_s\) is an interval or empty. Let \(O_R(s,x)\) be the actual predictable orthogonal current frame. It may depend on the same noise. At each time, apply (8) or (12) samplewise. For the integrated diagonal area contribution

$$
d_R(h)=\frac12\int_0^{T_0}\mathcal D_R(I_s;O_R(s))\,ds,
\tag{14}
$$

equation (8) gives

$$
|d_R(h)|
\leq C K_R R^{-\alpha}\log(2+R)|D_h|,
\qquad K_R=\sup_{s\leq T_0}[O_R(s)]_{C_x^\alpha}.
\tag{15}
$$

For two such lines with the same spatial projection, let \(\mathrm{Area}=|D_h\mathbin\triangle D_{\tilde h}|\), and let \(\ell\) bound their projection length. Since \(\int|I_s\triangle J_s|ds=\mathrm{Area}\), Cauchy–Schwarz applied to (12) proves

$$
\boxed{\qquad
|d_R(h)-d_R(\tilde h)|
\leq C K_R R^{-\alpha/2}\log(2+R)
\sqrt{T_0\ell\,\mathrm{Area}}.
\qquad}
\tag{16}
$$

Every finite \(L^p\) version follows by taking the moment of \(K_R\). In particular, the polynomial inverse-wall moment bounds for the actual frame pass directly to (15)–(16). No exponential wall factor is introduced.

For horizontal lines at heights \(t,u\), the diagonal difference also has the stronger bound \(C K_R|t-u|\ell R^{-\alpha}\log(2+R)\), because only the time integration interval changes. Thus the diagonal is Lipschitz in that temporal parameter; no regularity of the sample path \(s\mapsto O_R(s)\) is needed for this bound.

## The area is an actual martingale quadratic

Write \(dM_R=O_RP_RdW\) for the completed curvature martingale, with all constant Cartan noise included. The color integral along the graph has first level

$$
X_R(h)=\int 1_{D_h}(s,x)\,dM_R(s,x).
\tag{17}
$$

At finite \(R\), its spatial primitive has an ordinary spatial area. A component of its antisymmetric part is the quadratic with deterministic spacetime kernel

$$
A_h(s,x;u,y)
=1_{D_h}(s,x)1_{D_h}(u,y)
\operatorname{sgn}(y-x)T.
\tag{18}
$$

The same Itô product argument as in adapted-current-enhancement.md gives exactly

$$
\mathcal A_R(h)=\mathcal J_{A_h}(M_R)+d_R(h).
\tag{19}
$$

The first term is the temporally ordered double Itô integral. Equation (14) is its actual quadratic-variation contribution. It is not obtained by conditioning on the current-driven frame, and it is not set to zero at finite cutoff.

The contraction \(\|O_RP_R\|\leq1\), BDG, and the Hilbert–Schmidt kernel bound give, for every finite \(p\),

$$
\|X_R(h)-X_R(\tilde h)\|_{L^p}
\leq C_p\mathrm{Area}^{1/2},
\tag{20}
$$

$$
\|\mathcal J_{A_h}(M_R)-\mathcal J_{A_{\tilde h}}(M_R)\|_{L^p}
\leq C_{p,T_0}\sqrt{\ell\,\mathrm{Area}}.
\tag{21}
$$

To check the second geometric factor directly, the support difference of the product indicators in (18) has measure at most

$$
2|D_h\triangle D_{\tilde h}|\,
|D_h\cup D_{\tilde h}|
\leq C T_0\ell\,\mathrm{Area}.
\tag{22}
$$

The matrix and sign factors are bounded. Thus the square of the Hilbert–Schmidt norm is bounded by (22), and the iterated Itô estimate gives (21). This proof is uniform in the cutoff and does not use Gaussianity of \(M_R\). For horizontal heights it gives the joint temporal increment \(C_{p,T_0}\ell|t-u|^{1/2}\) for the ordered area.

Together, (16) and (21) supply the required second-level symmetric-difference moment, with a diagonal error that has an explicit positive cutoff rate. The symmetric tensor part of the geometric second level is fixed by the square of the first increment; it introduces no independent area drift.

## The limiting diagonal

On each regular rotor domain, the current frame converges with positive spatial Hölder rates as proved in current-driven-curvature.md. For a fixed graph, its kernel (18) is Hilbert–Schmidt. It also has a positive fractional spatial derivative in either insertion for every exponent less than \(1/2\): at a fixed time slice its spatial coefficients are piecewise constant with finitely many jumps. Combining this with a multiplier exponent below the frame's \(\alpha\) gives the same weighted cutoff estimate for the ordered integral as in adapted-current-enhancement.md. In particular,

$$
\mathcal J_{A_h}(M_R)\longrightarrow\mathcal J_{A_h}(M)
\quad\text{in every finite }L^p
\tag{23}
$$

on such a domain, with a positive cutoff rate for each fixed protected graph. Here \(M\) is the completed white curvature, by adapted orthogonality and the finite-dimensional Lévy characterization.

Equations (15) and (19) show that the limiting antisymmetric area is exactly \(\mathcal J_{A_h}(M)\). For the white-curvature spatial primitive this is its ordinary Brownian spatial area, equivalently the Gaussian quadratic with the kernel (18). Its reference contraction is zero because \(\operatorname{tr}T=0\). There is no additional area drift. This identifies the lift using the same noise rather than merely matching the first-level law.

The bounded initial spatial connection contributes the usual finite-variation cross terms. The residual curvature drift \(b_R=O(R^{-1})\) contributes a spatial primitive of bounded variation with norm \(O(R^{-1})\) on a fixed rectangle. Its cross areas vanish by the pathwise Young/integration-by-parts estimate and the established first-level moments. Neither term changes the zero anomaly just proved.

The full weighted rough-additive-function topology still requires the common first/second-level parameter argument. Equations (16), (20), (21), and the same-driver pointwise convergence provide its actual trace and moment inputs. They do not, by themselves, assert that a transverse elliptic field already equals the nonlinear Coulomb representative.
