# A local SU(4) cup and the obstruction to ordinary spin dilation

Date: 2026-10-30. Status: an explicit finite-index argument constructs the normalized fundamental UCP map on the full local SU(4) adjoint-fermion algebra, including its odd mass primary. The Q-system supplies a genuine bounded normalized local cup, and minimal Stinespring dilation supplies a locally normal matter representation on the punctured circle with exact compact-current intertwining. Its charged gauged source-circle realization remains open. Two exact representation obstructions show why the SU(3) ordinary-spin construction cannot simply be repeated; a general finite-ground positivity bound gives an additional diagnostic. The new local algebraic derivation and its imported net/current constructions await independent review. No infrared TQFT is assumed.

## Stabilizing a graded local map

Let $\mathcal F=\mathcal F_{15}$ be the chiral CAR net of fifteen real fermions. Add one spectator Majorana net $\mathcal S=\mathcal F_1$ and pass to the even local net

$$
\widehat{\mathcal A}
=(\mathcal F\mathbin{\widehat\otimes}\mathcal S)^{\mathrm{even}}
=\mathrm{Spin}(16)_1,
\qquad
\widehat{\mathcal B}
=\mathrm{SU}(4)_4\otimes\mathrm{Ising}.
\tag{1}
$$

The tensor product is graded. Here Ising is the even spectator net. Both sides have central charge eight, and this is a finite-index local inclusion. This stabilization permits use of the ordinary local-net UCP theorem without silently applying it to a graded-local extension.

There is a useful descent lemma valid at any rank. Fix an interval $I$ and an odd self-adjoint unitary $c\in\mathcal S(I)$, for example a normalized real smeared spectator Majorana. For $a=a_{\mathrm e}+a_{\mathrm o}\in\mathcal F(I)$, put

$$
\iota_c(a)=a_{\mathrm e}\otimes1+i\,a_{\mathrm o}\otimes c.
\tag{2}
$$

Graded commutation and $c^2=1$ make $\iota_c$ a unital $*$-embedding. Let $\widehat\phi$ be a UCP map on $\widehat{\mathcal A}(I)$ fixing $1\otimes\mathcal S(I)^{\mathrm{even}}$ pointwise. This spectator algebra lies in its multiplicative domain.

The even-subnet inclusion of the free spectator is irreducible. Consequently its relative commutant in the full graded tensor factor is $\mathcal F(I)\otimes1$. An even input in (2) commutes with the spectator-even algebra, so its image again lies in the even part of that relative commutant. An odd input in (2) intertwines the spectator automorphism $b\mapsto cbc$; bimodularity preserves that relation. Multiplying its image by $c$ reduces it to the same relative-commutant calculation. Therefore $\widehat\phi$ preserves $\iota_c(\mathcal F(I))$, and

$$
\phi=\iota_c^{-1}\widehat\phi\,\iota_c
\tag{3}
$$

is a grading-preserving UCP map on the full fermion algebra.

This descent is independent of the auxiliary $c$. If $d$ is another odd self-adjoint spectator unitary, then $\iota_d(a_{\mathrm o})=(1\otimes dc)\iota_c(a_{\mathrm o})$, and $dc$ is spectator even. Bimodularity gives the same descended map. Choosing one $c$ in a smaller interval proves compatibility under interval inclusion. The same independence gives covariance when the interval and $c$ are moved together. Thus a compatible current-and-spectator-fixing operation in (1) gives a genuine local fermionic operation, not only an even-field substitute.

## The eight-point SU(4) operation

Let $J$ be the level-four SU(4) simple current and let $\psi$ denote the spectator Ising fermion sector. Define

$$
g=(J,\psi),\qquad
\rho_{\mathrm m}=(\mathrm{adj},\psi),\qquad
d=3+2\sqrt2.
$$

The vacuum branching of (1) consists of the eight distinct multiplicity-one terms

$$
g^a=(J^a0,\psi^a),\qquad
g^a\rho_{\mathrm m}=(J^a\mathrm{adj},\psi^{a+1}),
\qquad a\in\mathbb Z_4.
\tag{4}
$$

The first four have quantum dimension one and the second four have dimension $d$. This follows from the vacuum/vector Spin(15) branching in [2008.07567, equation (F.9)](https://arxiv.org/html/2008.07567v2#A6.SS3), together with the even fermion extension in (1). In particular,

$$
[\widehat{\mathcal A}:\widehat{\mathcal B}]
=D=4(1+d)=16+8\sqrt2.
\tag{5}
$$

The canonical current-fixing hypergroup has eight points. The regular-representation and hyperdimension statements are [Bischoff–Del Vecchio–Giorgetti, Theorems 6.10–6.11](https://arxiv.org/html/2204.14105v2#S6). Its characters associated with (4) can be written

$$
z^a,\qquad z^a t,
\tag{6}
$$

where $z$ takes values in $\{1,i,-1,-i\}$ and $t$ is real. Here the intermediate extension by the four invertible branches gives the quotient $\mathbb Z_4$. Multiplication by its bounded simple-current charged unitaries, which lie in the multiplicative domain, gives the second family in (6). Self-conjugacy and multiplicity one of $\rho_{\mathrm m}$ make $t$ real.

There are exactly two points in each $z$ fiber. One way to see this is that the characters (6) span the eight-dimensional function algebra: restricted to a fiber, only $1,t$ remain. Each fiber is nonempty, so it has at most two points, and dimension eight forces two in all four fibers.

The kernel over $z=1$ is the two-point hypergroup with weights $(1,d)$. Character orthogonality gives zero conditional mean of $t$ and conditional second moment $1/d$ in every fiber. The genuine left-fermion parity automorphism of (1) is a hypergroup point with $(z,t)=(-1,-1)$. Multiplication by it sends $(z,t)\mapsto(-z,-t)$, while adjunction sends $(z,t)\mapsto(\bar z,t)$.

Their composition preserves the $z=i$ fiber and reverses $t$. Its two values are therefore opposite, have equal Haar weight, and must be

$$
t=\pm d^{-1/2}=\pm(\sqrt2-1).
$$

Choose the point $x$ with

$$
z(x)=i,\qquad t(x)=r:=\sqrt2-1.
\tag{7}
$$

Its character eigenvalues on (4) are $i^a$ and $ri^a$. These are precisely the normalized fundamental loop eigenvalues $S_{\mathrm f,\lambda}/(d_{\mathrm f}S_{0,\lambda})$: $d_{\mathrm f}=\csc(\pi/8)$ and the normalized adjoint value is $r$. The conjugate point gives the opposite orientation.

This identifies an actual extreme UCP operation $\widehat\phi_x$, rather than inferring positivity from the modular eigenvalues alone. Its hypergroup weight is $(1+d)/2=2+\sqrt2$. The operation fixes the spectator even net and therefore descends by (3) to a genuine local map $\phi_{\mathrm f}$ on $\mathcal F_{15}$.

For a bounded smeared physical fermion, its spectator encoding lies in the $\rho_{\mathrm m}$ field channel. Vacuum separation, together with (7), consequently gives

$$
\boxed{\qquad
\phi_{\mathrm f}(\psi_L^A(f))=r\,\psi_L^A(f),
\qquad
\phi_{\mathrm f}|_{\mathrm{SU}(4)_4}=\mathrm{id}.
\qquad}
\tag{8}
$$

It acts as the identity on the right algebra. Thus the local mass primary has the correct normalized eigenvalue $r$. The affine primary and its descendants are retained. Equation (8) is not obtained by treating a normal product of current fields as a multiplicative quotient.

The stabilization and descent argument itself works for any number $N^2-1$ of adjoint Majoranas, using $\mathrm{SU}(N)_N\otimes\mathrm{Ising}\subset\mathrm{Spin}(N^2)_1$. It reduces a proposed graded map to a finite-index local-net problem. It does not, by itself, prove that the prescribed normalized fundamental modular character belongs to the positive UCP simplex at every rank. The eight-point argument above verifies that identification at SU(4); an all-rank positive-character identification is not asserted.

## A bounded local cup is already available

The finite-index construction supplies more than positivity. For the interval inclusion $\iota:\widehat{\mathcal B}(I)\to\widehat{\mathcal A}(I)$, let $\gamma=\iota\bar\iota$ be the canonical endomorphism. Write $\beta_x\prec\gamma$ for the summand corresponding to (7), $v_x\in\operatorname{Hom}(\beta_x,\gamma)$ for its isometric inclusion, and $w$ for the standard Q-system unit. In the notation of [Bischoff, Lemmas 4.3–4.5](https://arxiv.org/html/1608.00253#S4.SS1),

$$
x_I=\sqrt{\frac{D}{d(\beta_x)}}\,v_x^\dagger\iota(w),
\qquad
x_I^\dagger x_I=I,\qquad
\widehat\phi_x(A)=x_I^\dagger\beta_x(A)x_I.
\tag{9}
$$

Here $d(\beta_x)=2+\sqrt2$, so the displayed normalization factor is $\sqrt8$. This is a bounded local Stinespring isometry. The spectator descent gives a corresponding local fermionic dilation.

Its exact intertwining property is

$$
x_I\in\operatorname{Hom}(\iota,\beta_x\iota).
\tag{10}
$$

In particular it intertwines current unitaries supported in $I$. Differentiation on their generator domains gives the corresponding local current Ward relation. This is an actual local gauge-covariance input: compactly supported SU(4) gauge transformations in the current subnet are intertwined. It does not yet define electric differentiation or a global gauge bundle.

The net theorem [2204.14105, Theorem 6.4](https://arxiv.org/html/2204.14105v2#S6) makes the UCP maps compatible on all intervals. It does not assert that the chosen local-factor endomorphisms $\beta_x$ and cups $x_I$ glue to ordinary circle representations or to a prescribed gauged source Hamiltonian. Bischoff's [Lemma 5.8 and its following interpretation](https://arxiv.org/html/1608.00253#S5.SS2) explicitly distinguish the nontrivial canonical solitonic sectors from globally local sectors.

Finite statistical dimension in (9) is not a bound on an endpoint SU(4) color Casimir. Such a color representation or a moment estimate must be identified in the physical source construction. Local normality of tangent states makes bounded local cups meaningful; it does not put their images in the gauge Hamiltonian form domain automatically.

## A genuine punctured-circle matter representation

The compatible maps do give a global construction on a directed local algebra. Remove one point $p$ from the circle and set

$$
\mathfrak F_p
=\overline{\bigcup_{I\Subset S^1\setminus\{p\}}\mathcal F(I)}^{\|\cdot\|}.
$$

Net compatibility defines a UCP map $\phi_{\mathrm f,p}$ on this algebra. Let $\pi_{\mathrm{in}}$ be an ordinary locally normal fermion representation, including the Ramond representation restricted away from $p$. The minimal Stinespring dilation of $\pi_{\mathrm{in}}\circ\phi_{\mathrm f,p}$ gives

$$
\pi_{\mathrm{src}}:\mathfrak F_p\longrightarrow B(\mathcal K),
\qquad
V^\dagger V=I,\qquad
V^\dagger\pi_{\mathrm{src}}(A)V
=\pi_{\mathrm{in}}(\phi_{\mathrm f,p}(A)).
\tag{10a}
$$

This is a bounded normalized matter cup, not an ordinary-spin ansatz.

The source representation is locally normal. For an interval $J$, the subspace $\overline{\pi_{\mathrm{src}}(\mathcal F(J))V\mathcal H_{\mathrm{in}}}$ is the normal local Stinespring space. For $I\Subset J$, it reduces $\pi_{\mathrm{src}}(\mathcal F(I))$. Exhausting the punctured circle by such $J$ gives a dense union of reducing subspaces on each of which the $I$ representation is normal. Monotone convergence on that union, followed by density, proves local normality on all of $\mathcal K$.

Since the current subnet is fixed pointwise, it belongs to the multiplicative domain. Thus

$$
\boxed{\qquad
\pi_{\mathrm{src}}(b)V=V\pi_{\mathrm{in}}(b),
\qquad b\in\mathfrak B_p,
\qquad}
\tag{10b}
$$

where $\mathfrak B_p$ is generated by compactly supported SU(4) current observables. This follows directly from the equality case of the CP Schwarz inequality. In particular it holds for the localized current and stress-tensor unitaries. Their spectral generators therefore intertwine on their domains. Grading covariance lifts to the Stinespring space by

$$
\Gamma_{\mathrm{src}}\pi_{\mathrm{src}}(A)V\xi
=\pi_{\mathrm{src}}(\gamma(A))V\Gamma_{\mathrm{in}}\xi.
$$

The inner product identity in (10a) makes this a well-defined unitary involution. Both parities remain present. The right algebra may be retained identically, with the graded tensor convention kept.

Tensoring with the unreduced gauge variables gives an exact Gauss intertwining relation for gauge transformations supported strictly inside the punctured core: their matter part lies in (10b), and their electric part acts on the unchanged gauge factor. This constructs the interior source representation and local gauge covariance. It does not specify the transition across $p$ or its electric domain.

There is no inference here that $\pi_{\mathrm{src}}$ extends normally to all bounded operators of an ordinary circle Hilbert space. Nor does (10b) by itself intertwine the whole-circle $L_0$: approximating its constant vector field by fields vanishing near $p$ can leave an unbounded seam contribution. The follow-up [current induction](current-cup-induction.md) supplies an additional argument: the expectation dilation has a finite current fusion decomposition, and the fundamental source is a reducing subrepresentation. It therefore extends as a positive-energy current representation and intertwines its current stress generator. Its full CAR still need not extend to an ordinary-spin circle, which is the distinction relevant to the obstructions below.

## Why ordinary spin sectors cannot provide the source

For $N=4$, the current Ramond exponent is $\rho=[1,1,1,1]$ in affine notation and has conformal weight

$$
h_\rho=\frac{15}{16}.
$$

The only ordinary Spin(15)$_1$ module containing it is the spinor, with branching $2V_\rho$. All NS conformal weights are integral or half-integral. Therefore a global SU(4)$_4$ current-and-$L_0$ intertwiner from a Ramond source into a direct sum of ordinary NS/R representations has zero NS component. The source remains an ordinary Ramond amplification. The finite-ground mass obstruction in charged-defect-map.md then requires $t_2=\sqrt2\,t_1$ for a charged zero-energy mass-Ward channel.

This weight obstruction holds for every even $N$: $(N^2-1)/16$ is congruent to $3/16$ or $15/16$ modulo integers, and hence cannot occur in NS. At SU(2) the anomalous chiral automorphism works within Ramond space; it does not provide an ordinary-spin escape at higher even rank.

The odd-site auxiliary used at SU(3) also fails at even rank for a direct reason. The onsite Clifford module has center character $s_N=N/2$. On a periodic odd-site chain, a constant center gauge transformation acts as $(-1)^M=-1$ on the full matter space, while its link actions cancel. The Gauss-invariant space is therefore zero. In particular an odd-site SU(4) circle is not the needed physical mixed-spin regulator.

Correspondingly, the PSU(4) center loop in the adjoint SO(15) representation has a nontrivial lift: its generator ends at $-1\in\mathrm{Spin}(15)$ rather than making a closed Spin(15) loop. The spinor's SU(4) center character is $-1$, as its restriction $2V_\rho$ also shows. Thus the closed Spin(8) loop argument used to calibrate the SU(3) cup cannot simply be copied. A proper source representation must retain this grading and the actual center lift.

## A sharper NS obstruction at SU(4)

Moving an ordinary-spin dilation to NS first does not solve the problem if exact global current intertwining and the charged local map are retained.

On the full chiral NS Fock space, the eight SU(4)$_4$ summands are multiplicity free. A normal UCP map on all bounded NS operators which fixes the global current algebra is a Schur multiplier between these summands:

$$
\Psi(A)=\sum_{\lambda,\mu}
c_{\lambda\mu}P_\lambda A P_\mu,
\qquad
(c_{\lambda\mu})\geq0,\qquad
c_{\lambda\lambda}=1.
\tag{11}
$$

Indeed, the current weak closure is $\bigoplus_\lambda B(V_\lambda)$. It lies in the map's multiplicative domain, and every Kraus operator commutes with it.

Let $C_L$ denote center spectral flow, which sends $V_\lambda$ to $V_{J\lambda}$. A charge-one extension would obey $\Psi(C_L)=iC_L$ and therefore

$$
c_{J\lambda,\lambda}=i.
\tag{12}
$$

Take $\lambda=\mathrm{adj}$. Then $J\lambda=(2,1,0)=\mathbf{45}$. The exact CAR two-particle space at conformal grade one is

$$
\wedge^2\mathbf{15}
=\mathbf{15}\oplus\mathbf{45}\oplus\overline{\mathbf{45}}.
$$

Thus for some colors $A,B$,

$$
P_{\mathbf{45}}\psi^A_{-1/2}
P_{\mathrm{adj}}\psi^B_{-1/2}\Omega\ne0.
\tag{13}
$$

A global extension of the local identity (8) would require $c_{\mathbf{45},\mathrm{adj}}=r$, whereas (12) requires $i$. Since $r=\sqrt2-1$ is real, these are incompatible.

This argument uses bounded CAR modes and an exact finite conformal-grade subspace, not a lattice spectrum calculation or a coincident normal-product approximation. It excludes the stated normal, globally current-bimodular, charged NS extension. It does not exclude (8) as a local map or a source representation with a genuine cut and nonzero seam energy.

The NS vacuum-GNS contraction of (8) does satisfy $TC_L=iC_LT$, with eigenvalue moduli $1$ and $r$ on the two simple-current orbits. Even its bounded invertibility does not repair (12)–(13): the polar unitary would keep phase $i$ on that block and would no longer implement the local fermion map (8). The vacuum-GNS operator is not the Stinespring cup (9).

## A finite-ground test at every rank

Let the exact Ramond mass matrix have positive weights $t_j$, put

$$
S=\sum_{j=1}^{N-1}t_j,\qquad
\mu_1=\min_{\sum_{j\in A}j=1\ {\rm mod}\ N}
\sum_{j\in A}t_j,
\qquad
r_N=2\cos(\pi/N)-1.
$$

The empty subset has mass $-S/2$, after subtracting the common scalar, and the sector-one minimum is $-S/2+\mu_1$. A positive charge-one map preserving the exact ground space and multiplying the mass by $r_N$ must satisfy

$$
\boxed{\qquad
\mu_1\leq\frac{1-r_N}{2}S.
\qquad}
\tag{14}
$$

This is simply the requirement that the image mean of the empty-subset state lie in the next sector's mass range.

For isotropic weights $t_j=1$, (14) becomes

$$
1\leq(N-1)\bigl(1-\cos(\pi/N)\bigr).
$$

For every $N\geq4$, its right side is at most $3\pi^2/32<1$, using $1-\cos x\leq x^2/2$ and monotonicity of $(N-1)/N^2$. Hence the isotropic regime is excluded at every such rank. The periodic small-circle expansion has this isotropic leading fermion mass matrix; see [2406.17079, §2](https://arxiv.org/html/2406.17079#S2). Equation (14) is exact, while no new rigorous remainder estimate for that published expansion is asserted here.

## The remaining finite-energy construction

The new SU(4) input is (8)–(10b): the correct full local UCP map, bounded normalized cup and locally normal punctured-circle matter representation already exist. The remaining physical object is its gauged cut-circle Hamiltonian and controlled reclosure, rather than a sum of ordinary spin circles with exact global current intertwining.

A sufficient next construction has four concrete parts.

* Extend the already constructed punctured matter representation to the physical Wilson-CAR algebra across the endpoint collars, retaining (10b). A finite-index defect may remain in the fixed short complement.
* Extend periodic SU(4) gauge transformations and the center-winding transition to that source, with the actual charge-one cocycle. The local relation (10b) fixes interior connected gauge covariance but not this global transition.
* Construct a semibounded source current/electric form and a fixed-size source-complement lower bound. The electric derivative of the cup and any endpoint color moments must be controlled; neither follows from the numerical index in (5).
* Establish endpoint-local strong continuity of the source cup's two-Hamiltonian orbit on the compact regional state families provided by local normality and reblocking.

Once these pieces are present, the smoothing-and-reset lemma in [charged-defect-map.md, equations (17)–(21)](charged-defect-map.md) gives exact affine channels with

$$
\operatorname{Tr}(h_{\mathrm{target}}\mathcal D_{\epsilon,L}(\rho))
\leq2\operatorname{Tr}(h_{\mathrm{in}}\rho)
+3\|f_\epsilon'\|_1.
\tag{15}
$$

Uniform endpoint continuity makes the reset probability tend to zero. Choosing $L\gg\|f_\epsilon'\|_1$ preserves the tangent class and recovers the local mass-loop action. This avoids demanding a false zero-energy finite-circle channel and avoids normalizing a primary insertion by its state-dependent expectation.

The compatible UCP maps, bounded isometry and locally normal punctured matter representation are proved inputs. The follow-up [center-cup.md](center-cup.md) now constructs a bounded collar winding normalizer and fixes the source character $q\mapsto i^q$, including the Spin(15) grading correction. The [current induction](current-cup-induction.md) constructs its finite positive-energy current extension, and [punctured extraction](punctured-extraction.md) gives a normal ordinary matter output with an explicit local stress criterion. The actual source holonomy/electric connection and controlled physical reclosure remain unresolved; no charged tangent map or all-rank sine profile is claimed from these data alone.
