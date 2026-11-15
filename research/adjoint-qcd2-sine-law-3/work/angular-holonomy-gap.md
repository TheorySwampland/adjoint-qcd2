# Angular transport holonomy and a charged gap criterion

Date: 2026-11-15. Status: an exact geometric consequence of the physical angular mass kernel, followed by a conditional charged-gap theorem at every $N\geq3$. The chord-reflection transport has full tangent orthogonal holonomy; its parallel Clifford sections are exactly the scalar and radial-vector sections. Both are center neutral. A specified positive pair-measure minorization then gives a strictly positive gap in every charged **angular trial** sector. The required occupied pair-measure lower bound, positive scalar optimizer, and exhaustion of the full physical tangent minimum are not established. No physical tension lower bound or sine ratio is claimed.

## Physical kernel and explicit premise

Use the actual Gaussian-reduced tangent family and ordered-band limit of [angular-primary-kernel.md](angular-primary-kernel.md). Put $r=N-1\geq2$, and let $\mu$ be its probability measure on $S^{r-1}$. The response form is

$$
\langle A,M A\rangle
=-\int\pi(ds,ds')\,
\tau\bigl[A(s)^\dagger\mathcal T_{G(s,s')}(A(s'))\bigr],
\qquad
\mathcal T_G(B)=\sum_{i,j}G_{ij}c_i\alpha(B)c_j.
\tag{1}
$$

Here $\pi$ is the positive symmetric actual primary pair measure, $G$ is real positive with trace one, $\alpha(c_i)=-c_i$, and $\tau$ is the faithful normalized Clifford trace, retaining the full algebra in odd dimension. Away from the diagonal,

$$
G(s,s')=n(s,s')n(s,s')^{\mathsf T},
\qquad n(s,s')=\frac{s-s'}{|s-s'|}.
\tag{2}
$$

On the diagonal, $G(s,s)s=0$. Equation (1) is an established physical trial form; the hypotheses below concern its occupied measure rather than the unrestricted spectrum of the cubic coordinates.

Suppose its scalar response operator $L$, defined by

$$
\langle f,Lg\rangle_{L^2(\mu)}
=\int\pi(ds,ds')\,\overline{f(s)}g(s'),
\tag{3}
$$

has an eigenfunction $h>0$ $\mu$-almost everywhere, with

$$
Lh=a h,
\qquad a>0,
\qquad \int h^2\,d\mu=1,
\tag{4}
$$

and $h$ is invariant under the actual Coxeter center action. No existence or positivity assertion about this optimizer is made here. Define

$$
d\widehat\mu(s)=h(s)^2d\mu(s),
\qquad
d\eta(s,s')=a^{-1}h(s)h(s')d\pi(s,s').
\tag{5}
$$

The equation $Lh=ah$ says exactly that both marginals of the symmetric probability measure $\eta$ equal $\widehat\mu$. If the original row mass is the constant $a$, one can use $h=1$, as in the scalar-stationarity criterion of angular-primary-kernel.md.

The further analytic premises used for the charged gap are

$$
\boxed{\quad
\widehat\mu\text{ is nonatomic and has support }S^{r-1},
\qquad
\eta\geq\varepsilon\,\widehat\mu\otimes\widehat\mu
\quad\text{for some }\varepsilon>0.
\quad}
\tag{6}
$$

The inequality is an inequality of positive measures. Since both sides have total mass one, $0<\varepsilon\leq1$. The pair measure may also have a diagonal or singular remainder. A nonzero total primary Gram, full support of the available cubic spectrum, and one-point radial moments do not imply (6).

## Exact reflection transport

For a real unit vector $v$, put

$$
\mathcal R_v(B)=c(v)\alpha(B)c(v),
\qquad H_v=I-2vv^{\mathsf T}.
\tag{7}
$$

The map $\mathcal R_v$ is a trace-preserving involutive star automorphism, unitary on the Clifford Hilbert–Schmidt space. Its action on generators is

$$
\mathcal R_v(c(w))=c(H_vw).
\tag{8}
$$

Thus it is the exterior-algebra action of the actual hyperplane reflection $H_v$. In particular, the off-diagonal transport in (2) is

$$
\mathcal R_{s,s'}:=\mathcal R_{n(s,s')},
\qquad H_{s,s'}s'=s,
\qquad
\mathcal R_{s,s'}(c(s'))=c(s).
\tag{9}
$$

Every $G$ in (1) is a convex mixture of such real rank-one projections. Hence $\mathcal T_G$ is a convex mixture of the maps (7). One may choose this mixture measurably using the columns of $G^{1/2}$, dividing a nonzero column by its norm and using its squared norm as weight. No measurable eigenbasis choice is necessary.

## A positive transport Dirichlet form

Multiplication by $h$ is a unitary map

$$
U_h:L^2(\widehat\mu;\mathrm{Cl}_r)\longrightarrow L^2(\mu;\mathrm{Cl}_r),
\qquad U_hB=hB.
$$

In these coordinates put $K=-a^{-1}U_h^*MU_h$. Write

$$
G(s,s')=\sum_\ell\lambda_\ell(s,s')v_\ell(s,s')v_\ell(s,s')^{\mathsf T},
\qquad \sum_\ell\lambda_\ell=1.
$$

The symmetric marginals in (5), the norm preservation of (7), and exchange symmetry give the exact identity

$$
\boxed{\quad
\langle B,(I-K)B\rangle
=\frac12\int\eta(ds,ds')\sum_\ell\lambda_\ell(s,s')
\left\|B(s)-\mathcal R_{v_\ell(s,s')}(B(s'))\right\|_{2,\tau}^2.
\quad}
\tag{10}
$$

In particular $K$ is a self-adjoint contraction, $K1=1$, and $Kc(s)=c(s)$. The last equality uses (9) off the diagonal and $v_\ell\perp s$ on its diagonal part. Thus (4) is already a scalar global top eigenvalue in this angular trial model; no larger Clifford eigenvalue can occur. The neutral trial minimum is $-a$.

For the complete-pair chord operator define

$$
(K_0B)(s)=\int\mathcal R_{s,s'}(B(s'))d\widehat\mu(s').
\tag{11}
$$

Its value on the diagonal can be chosen arbitrarily, since $\widehat\mu$ is nonatomic. The actual kernel (2), the lower bound (6), and nonnegativity of every remaining term in (10) give

$$
\boxed{\qquad I-K\geq\varepsilon(I-K_0)\qquad}
\tag{12}
$$

as bounded quadratic forms. This comparison retains the Clifford transport. Replacing it by an ordinary scalar Markov kernel would lose the charged conclusion below.

## Full tangent holonomy

Fix $s_0\in S^{r-1}$ and a unit vector $v\perp s_0$. Choose $y\in\operatorname{span}\{s_0,v\}\cap S^{r-1}$, with $y\ne\pm s_0$. The three-edge loop has orthogonal transport

$$
\boxed{\qquad
H_{s_0,-s_0}H_{-s_0,y}H_{y,s_0}=H_v.
\qquad}
\tag{13}
$$

Indeed each factor is the identity on the orthogonal complement of the plane spanned by $s_0,v$. Their product fixes $s_0$, has determinant $-1$ on that plane, and must therefore fix its $s_0$ axis and reverse its $v$ axis. This proves (13) without a small-angle or continuum transport approximation.

As $v$ varies, (13) generates the full $O(r-1)$ stabilizer of $s_0$. Under its Clifford automorphism action, the invariant subspace is exactly

$$
\operatorname{span}_{\mathbb C}\{1,c(s_0)\}.
\tag{14}
$$

To verify (14), choose an orthonormal tangent basis at $s_0$. Reflection in each tangent basis vector reverses precisely those exterior monomials containing that vector. Invariance under all those reflections removes every monomial with a tangent factor. Only $1$ and $c(s_0)$ remain. This uses the full Clifford trace representation; an orientation volume form is excluded by the odd reflections actually present in (13).

Consequently the only parallel sections for all the chord transports are

$$
B(s)=b_0\,1+b_1\,c(s),\qquad b_0,b_1\in\mathbb C.
\tag{15}
$$

The same conclusion holds for almost-everywhere parallel $L^2(\widehat\mu)$ sections. A Fubini choice of $s_0$ gives $B(s)=\mathcal R_{s,s_0}(B(s_0))$ almost everywhere. This representative is continuous away from $s_0$. Full support then extends its almost-everywhere pair relation to every pair of distinct points away from $s_0$. Apply (13) at a different base point, choosing its triangle to avoid $s_0$; (14) and transport give (15) almost everywhere. No continuity of the original measurable section is assumed.

Equivalently,

$$
\boxed{\qquad
\ker(I-K_0)=\operatorname{span}\{1,c(s)\}.
\qquad}
\tag{16}
$$

The fixed-space assertion follows also directly from the nonnegative complete-pair version of (10).

## Every charged angular sector has a gap

Let $C$ be the actual rank-$r$ Coxeter orthogonal matrix, of order $N$, and $\Gamma_C$ its Clifford automorphism. The center action on sections is

$$
(\mathcal U_C B)(s)=\Gamma_C\bigl(B(C^{-1}s)\bigr).
\tag{17}
$$

The inherited angular measure and $h$ are invariant under this action, so $\widehat\mu$ is invariant. Equivariance of the chord reflection makes $K_0$ commute with $\mathcal U_C$. Both sections in (16) are center neutral:

$$
\mathcal U_C1=1,
\qquad \mathcal U_Cc(s)=c(s).
\tag{18}
$$

The integral kernel of $K_0$ is a bounded linear map on a finite-dimensional Clifford space. Since $\widehat\mu$ is a probability measure, $K_0$ is Hilbert–Schmidt and hence compact. It is self-adjoint because $\mathcal R_{s,s'}=\mathcal R_{s',s}$ is self-adjoint on that space. For the charge-$k$ subspace $\mathcal H_k=\ker(\mathcal U_C-e^{2\pi ik/N})$, define

$$
\delta_{\widehat\mu,k}
=1-\sup\operatorname{spec}(K_0|_{\mathcal H_k}),
\qquad 1\leq k<N.
\tag{19}
$$

These subspaces are nonzero: the Coxeter action has free orbits on a nonempty open set, and full support gives a positive-measure packet whose $N$ translates are disjoint. Its finite Fourier sums realize every charge. By compactness, a spectral supremum equal to one would be an actual eigenvalue one. Equations (16)–(18) exclude that in each charged subspace. Therefore

$$
\boxed{\qquad\delta_{\widehat\mu,k}>0\quad(1\leq k<N).\qquad}
\tag{20}
$$

For the actual angular sector minimum $\beta_k^{\mathrm{ang}}=\inf\operatorname{spec}(M|_{\mathcal H_k})$, with the center-invariant reweighting understood, equations (12) and (20) prove

$$
\boxed{\quad
\beta_0^{\mathrm{ang}}=-a,
\qquad
\beta_k^{\mathrm{ang}}-\beta_0^{\mathrm{ang}}
\geq a\varepsilon\delta_{\widehat\mu,k}>0,
\qquad 1\leq k<N.
\quad}
\tag{21}
$$

This is a gap of the mass-response operator on the admitted angular trial space, not a gap of the massless gauge Hamiltonian. Neither $\delta_{\widehat\mu,k}$ nor the actual charged eigenvalue has been evaluated. In particular (21) imposes no sine ratio.

## Remaining physical task

The useful new input is the explicit reflection-loop identity (13), which makes the only zero-cost transport sections center neutral. The physical Dirac symmetry already produced those two neutral sections; it did not establish that there are no others. Full occupied support plus complete-pair transport establishes that exclusion, and compactness turns it into a strict charged gap.

Applying the criterion to the specified theory requires a positive scalar angular optimizer as in (4) and an actual lower bound such as (6). The existing theorem that all cubic directions are available in the representation proves neither occupied full support nor transport minorization. The existing positive upper moments and primary refresh estimates likewise do not provide a density lower bound for this pair measure.

Even a proof of (4) and (6) would only establish (21) for this family. The physical minima satisfy $\beta_k\leq\beta_k^{\mathrm{ang}}$, because the angular family supplies trials. Thus (21) cannot be turned into a lower bound on $\beta_k-\beta_0$ without an additional exhaustion or comparison theorem. A sine-law proof also needs the specific charged eigenvalues, not only the absence of extra parallel sections. These three tasks—occupied transport, full tangent comparison, and spectral shape—remain separate.
