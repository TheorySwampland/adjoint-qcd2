# Oriented mass cap and folded connectivity

Date: 2026-11-01. Status: new all-rank categorical derivation; awaiting independent review. An exact spectral cap identity controls a fundamental mixed-induction coefficient together with its inverse-monodromy counterpart. A typed Yang–Baxter identity identifies the latter with the conjugate source, including its cup phase. Charge conjugation then gives a nonzero quantitative bound for every reflected pair of off-diagonal coefficients. Consequently the mass-leakage graph is complete after the exact identification $j\sim N-j$. Individual oriented coefficients are not evaluated. The physical mass Gram matrix and the condition that a physical cup state minimize its charged-sector response remain dynamical.

## Normalized Frobenius chart

Work in the unitary spherical category $\mathcal C=\operatorname{Rep}(\mathrm{SU}(N)_N)$, with $N\geq2$. Put

$$
X=\rho,\qquad V=f,\qquad W=\bar f,\qquad a=\mathrm{adj},
\qquad \theta=\frac{\pi}{2N},\qquad q=e^{i\theta}.
$$

The relevant dimensions are

$$
d=d_f=\csc\theta,\qquad
W\otimes V=1\oplus a,\qquad
d_a=d^2-1=\cot^2\theta.
\tag{1}
$$

Choose a standard conjugate solution

$$
r:1\longrightarrow W\otimes V,
\qquad
\bar r:1\longrightarrow V\otimes W,
\qquad r^\dagger r=\bar r^\dagger\bar r=d,
$$

with the two conjugate equations

$$
(1_W\otimes\bar r^\dagger)(r\otimes1_W)=1_W,
\qquad
(1_V\otimes r^\dagger)(\bar r\otimes1_V)=1_V.
\tag{2}
$$

Thus every bend below uses the actual spherical evaluation; no unrecorded ordinary-dimension factor or twist is inserted. Let $j:a\to W\otimes V$ be an isometry, so

$$
jj^\dagger=1_{WV}-\frac{rr^\dagger}{d}.
\tag{3}
$$

The [fundamental path calculation](fundamental-cap-kernel.md) gives

$$
\mathcal A=\operatorname{End}(X\otimes W)\cong\mathbb C^N,
\qquad
\operatorname{tr}_{\mathcal A}(A)
=\frac{\operatorname{tr}_{\mathcal C}(A)}{d_Xd}
=\frac1N\sum_{i\in\mathbb Z_N}A_i.
\tag{4}
$$

Here the conjugate-fundamental paths have the same equal dimension weights as the fundamental paths. For $D_h(i)=\zeta^{hi}$, $\zeta=e^{2\pi i/N}$, define the unitary Frobenius map

$$
\mathcal F(A)=\frac1{\sqrt d}
(A\otimes1_V)(1_X\otimes r)
\in\operatorname{Hom}(X,XWV).
\tag{5}
$$

Equations (2) and (4) give $\mathcal F(A)^\dagger\mathcal F(B)=\operatorname{tr}_{\mathcal A}(A^\dagger B)1_X$. The normalized cup is $e=\mathcal F(1)$. For $h\ne0$, $\mathcal F(D_h)$ is orthogonal to the unit summand and hence defines a unit categorical adjoint intertwiner $\widehat y_h$ by

$$
(1_X\otimes j)\widehat y_h=\mathcal F(D_h).
\tag{6}
$$

Use $s_\ell=\mathcal F(D_{-\ell})$ for the source Fourier basis. This convention makes the output line in the existing coefficient notation $\ell=b-h$. Reversing every cyclic label changes none of the results below.

For $T\in\operatorname{End}(V\otimes a)$ define its closed cup coefficient by

$$
\mathfrak F_{\ell;b,h}(T)1_X
=\widehat y_b^\dagger(s_\ell^\dagger\otimes1_a)
(1_X\otimes1_W\otimes T)
(e\otimes1_a)\widehat y_h.
\tag{7}
$$

All source and adjoint Hom vectors in (7) have norm one. In particular,

$$
\mathfrak F_{\ell;b,h}(1)
=\delta_{\ell,0}\delta_{b,h}.
\tag{8}
$$

## Mixed cup as monodromy

The actual mixed-alpha crossing is

$$
B^f_a=(1_W\otimes c_{a,V})(c_{W,a}^{-1}\otimes1_V)
:aWV\longrightarrow WVa.
\tag{9}
$$

The rigid cup slide is

$$
(c_{W,a}^{-1}\otimes1_V)(1_a\otimes r)
=(1_W\otimes c_{V,a})(r\otimes1_a).
$$

Consequently, with $M=c_{a,V}c_{V,a}\in\operatorname{End}(V\otimes a)$,

$$
B^f_a(1_a\otimes r)
=(1_W\otimes M)(r\otimes1_a).
\tag{10}
$$

Thus the categorical cup-column coefficient is exactly

$$
\widehat c_{bh}=\mathfrak F_{b-h;b,h}(M).
\tag{11}
$$

This identifies the orientation directly, before any Hecke expansion. In particular it neither replaces a mixed crossing by a parallel crossing nor discards a linear skein term.

## Spectral cap

The needed symmetric combination of the two orientations has a short exact evaluation. On $V\otimes a$, the copy of $V$ occurs once. Every other allowed summand has quadratic Casimir $C_2(V)+N+1$ or $C_2(V)+N-1$. For $N\geq3$ the two shapes are $(3,1^{N-2})$ and $(2,2,1^{N-3})$; the remaining shape $(2,1^{N-1})$ reduces to $V$ after removing a full column. This is minuscule fusion, and all three shapes lie in the level-$N$ alcove. At the boundary $N=2$, the nonexistent or affine-wall summands are absent; the same polynomial identity below still holds on every remaining summand.

The Casimir assertions follow directly from

$$
C_2(\lambda)=\frac12\left(
Nn+\sum_i\lambda_i(\lambda_i+1-2i)-\frac{n^2}{N}
\right).
$$

Since $C_2(a)=N$ and the ribbon twist is $\vartheta_\lambda=q^{2C_2(\lambda)}$, balancing gives monodromy eigenvalues

$$
M|_V=-1,\qquad M|_{\nu_\pm}=q^{\pm2}.
$$

Writing $P_V$ for the projection onto the unique copy of $V$ in $V\otimes a$, one therefore has the exact operator identity

$$
\boxed{\displaystyle
\frac{M+M^{-1}}2
=\cos(2\theta)1_{Va}-2\cos^2\theta\,P_V.}
\tag{12}
$$

This retains both orientations. It does not replace either one by its Hermitian part.

The projection $P_V$ is also explicit. Put

$$
J=(1_V\otimes j^\dagger)(\bar r\otimes1_V):V\longrightarrow V\otimes a.
$$

Using (2)–(3),

$$
J^\dagger J=\left(d-\frac1d\right)1_V
=\frac{d_a}{d}1_V.
$$

Hence, for $P_1^{VW}=\bar r\bar r^\dagger/d$,

$$
\boxed{\displaystyle
P_V=\frac{d^2}{d_a}
(1_V\otimes j^\dagger)
(P_1^{VW}\otimes1_V)
(1_V\otimes j).}
\tag{13}
$$

The singlet cap in (13) reconnects the three Frobenius coupons. Applying the two snake identities in (2) gives

$$
\mathfrak F_{\ell;b,h}\!\left(
(1_V\otimes j^\dagger)(P_1^{VW}\otimes1_V)(1_V\otimes j)
\right)
=\frac1{d^2}
\operatorname{tr}_{\mathcal A}
(D_b^\dagger D_{-\ell}^\dagger D_h).
\tag{14}
$$

The normalization in (14) can be tracked without a diagram convention: each Frobenius coupon contributes $d^{-1/2}$, the singlet projector contributes $d^{-1}$, the two snakes leave one $XW$ trace, and its conversion to (4) leaves $d^{-2}$. The order of the three coupons is the composition $D_b^\dagger D_{-\ell}^\dagger D_h$; these elements commute because $\mathcal A\cong\mathbb C^N$.

Combining (13)–(14),

$$
\mathfrak F_{\ell;b,h}(P_V)
=\frac1{d_a}\delta_{\ell,b-h}.
\tag{15}
$$

Define the inverse-orientation coefficient

$$
\widetilde c_{bh}=\mathfrak F_{b-h;b,h}(M^{-1}).
$$

Equations (8), (12), and (15), together with $2\cos^2\theta/d_a=2\sin^2\theta$, now give

$$
\boxed{\displaystyle
\frac{\widehat c_{bh}+\widetilde c_{bh}}2
=\cos(2\theta)\delta_{bh}-2\sin^2\theta.}
\tag{16}
$$

For $b=h$ this reproduces the known multiplier $r_f=1-4\sin^2\theta$. For $b\ne h$ it gives

$$
\widehat c_{bh}+\widetilde c_{bh}=-4\sin^2\theta.
\tag{17}
$$

Equation (17) is a sum of two oriented coefficients, not an evaluation of either coefficient separately. A different unitary Fourier gauge multiplies its right-hand side by the corresponding unit phase; its nonzero magnitude is unchanged.

## Inverse orientation and conjugate source

The inverse orientation in (16) is an actual mixed-alpha source. Define

$$
\widetilde B^f_a
=(1_W\otimes c_{V,a}^{-1})(c_{a,W}\otimes1_V)
:aWV\longrightarrow WVa.
\tag{18}
$$

The second cup slide gives

$$
\widetilde B^f_a(1_a\otimes r)
=(1_W\otimes M^{-1})(r\otimes1_a).
\tag{19}
$$

For the conjugate source let

$$
B^{\bar f}_a
=(1_V\otimes c_{a,W})(c_{V,a}^{-1}\otimes1_W)
:aVW\longrightarrow VWa,
\qquad
U=c_{V,W}^{-1}:WV\longrightarrow VW.
$$

The exact typed Yang–Baxter identity is

$$
\boxed{\displaystyle
(U\otimes1_a)\widetilde B^f_a
=B^{\bar f}_a(1_a\otimes U).}
\tag{20}
$$

Both sides map $aWV$ to $VWa$. In braid notation this is $\sigma_1^{-1}\sigma_2^{-1}\sigma_1=\sigma_2\sigma_1^{-1}\sigma_2^{-1}$. Thus (20) does not exchange an input cup with an output cap, as taking a dagger would do.

Retain the full pivotal cup phase

$$
Ur=\nu\bar r,
\qquad
\nu=\frac1d\bar r^\dagger Ur,
\qquad |\nu|=1.
\tag{21}
$$

Multiplicity one of the unit channel gives (21), and unitarity fixes its modulus. No assumption $\nu=1$, and no convention-dependent choice of a self-duality sign, is required. Transport the source basis by

$$
s'_\ell=\nu^{-1}(1_X\otimes U)s_\ell.
\tag{22}
$$

Then $s'_0$ is exactly the normalized conjugate-source cup. Inserting (20)–(22) into the coefficient definition makes the two factors $\nu$ cancel. The coefficients of $\widetilde B^f$ in the original basis equal the coefficients of $B^{\bar f}$ in the transported basis exactly. Moreover, $U$ carries the simple adjoint summand of $WV$ unitarily to that of $VW$, so it acts on all its Hom multiplicity lines only through unit phases after the corresponding basis identification. There is no missing positive normalization.

Finally the Dynkin-diagram automorphism is a unitary braided tensor autoequivalence of $\mathrm{SU}(N)_N$. It exchanges $f$ and $\bar f$, fixes $\rho$ and $a$, and conjugates affine-label rotation to its inverse. It therefore takes every one-dimensional normalized Cartan line $h$ to the line $-h$, and every source Fourier line $\ell$ to $-\ell$, up to unit phases. Applying this autoequivalence to the coefficient diagram gives, for $b\ne h$,

$$
\boxed{\displaystyle
|\widetilde c_{bh}|=|\widehat c_{-b,-h}|.}
\tag{23}
$$

This is the required orientation identification. Dagger symmetry by itself would only exchange a cup column with a cup row and would not prove (23).

## Nonzero reflected edge

The elementary inequality $|x|^2+|y|^2\geq|x+y|^2/2$ applied to (17), followed by (23), yields

$$
\boxed{\displaystyle
|\widehat c_{bh}|^2+|\widehat c_{-b,-h}|^2
\geq8\sin^4\theta,
\qquad b,h\ne0,\quad b\ne h.}
\tag{24}
$$

Thus both reflected coefficients cannot vanish. This does not assert that either selected coefficient is individually nonzero.

To pass to the Cartan normalization used by the physical current fields, retain the explicit premise from the [categorical mass metric](categorical-mass-metric.md): canonical reflected sewing and the algebraic Cardy calculation give

$$
y_h=\tau_h\widehat y_h,
\qquad |\tau_h|^2=\Lambda\,s_h,
\qquad s_h=\sin\frac{\pi h}{N},\quad\Lambda>0.
\tag{25}
$$

Accordingly $c_{bh}=(\tau_h/\tau_b)\widehat c_{bh}$. With the already established reciprocity

$$
d_{uv}=s_vc_{-v,u}=s_uc_{-u,v},
$$

equation (24) becomes

$$
\boxed{\displaystyle
|d_{uv}|^2+|d_{-u,-v}|^2
\geq8\sin^4\theta\,s_us_v,
\qquad u\ne v,\quad u+v\not\equiv0\pmod N.}
\tag{26}
$$

The two edges in (26) connect the same vertices after $u\sim-u$ and $v\sim-v$. For every two distinct conjugation classes, their representatives satisfy the restrictions in (26). Hence the graph after this identification is complete, and in particular connected whenever it has more than one vertex. The one-vertex case requires no edge for rigidity.

The categorical conclusion (24) does not need (25). The physical normalization and the quantitative sine-weighted expression (26) do use that reflected-sewing metric premise. Neither identifies the categorical metric with a physical current-state Gram matrix.

## Quantitative leakage coercivity

For real conjugation-compatible weights $t_j=t_{N-j}$, put $z_j=t_j/s_j$. The [center-resolved source calculation](center-resolved-mass.md) gives

$$
\mathcal L_\rho(t)
=\frac14\sum_{\substack{u<v\\u+v\ne N}}
|d_{uv}|^2(z_v-z_u)^2.
\tag{27}
$$

Reflection pairs distinct edges in this sum; an edge fixed by reflection would have $u+v=N$, where its difference already vanishes. Since $z_{-j}=z_j$, summing (26) over those pairs gives

$$
\mathcal L_\rho(t)
\geq\sin^4\theta\sum_{u<v}s_us_v(z_v-z_u)^2.
$$

Using $\sum_{j=1}^{N-1}s_j=\cot\theta$,

$$
\boxed{\displaystyle
\mathcal L_\rho(t)
\geq\sin^4\theta\left[
\cot\theta\sum_{j=1}^{N-1}\frac{t_j^2}{s_j}
-\left(\sum_{j=1}^{N-1}t_j\right)^2
\right].}
\tag{28}
$$

Equivalently, with $\eta=(\sum_jt_j)/\cot\theta$,

$$
\boxed{\displaystyle
\mathcal L_\rho(t)
\geq\sin^4\theta\cot\theta
\sum_{j=1}^{N-1}\frac{(t_j-\eta s_j)^2}{s_j}.}
\tag{29}
$$

All terms have the same mass normalization as the existing leakage formula. The bound is valid even for signed real weights; positivity is needed only for their physical scalar-Gram interpretation. Reciprocity supplies the reverse implication on the sine ray. Therefore

$$
\boxed{\displaystyle
\mathcal L_\rho(t)=0
\quad\Longleftrightarrow\quad
t_j=\eta\sin\frac{\pi j}{N}\quad(1\leq j<N),
\qquad t_j=t_{N-j}.}
\tag{30}
$$

## Scope

The unresolved dual-leg calculation is now sufficient for the requested nonzero connectivity: the exact evaluation is of a sum of orientations, and the orientation exchange is controlled by (20)–(23). No cancellation of linear Hecke terms is assumed. The individual complex coefficients $c_{bh}$ and their separate magnitudes remain undetermined.

Equation (30) is a scalar-source rigidity theorem. It says that a cup vector with zero leakage in its repeated-current charged-sector mass matrix has sine weights. The complete-positive global neutral bound from [source-mass-channel.md](source-mass-channel.md) does not force that leakage to vanish. Nor does the present calculation prove that an optimized physical neutral tangent state can be represented by a scalar current amplitude, that the charged cup is stationary or minimizing, or that the relevant physical mass amplitude is nonzero. Those dynamical questions remain as stated in the research status.
