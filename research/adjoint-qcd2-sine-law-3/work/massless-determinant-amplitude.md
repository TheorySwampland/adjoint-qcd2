# Massless determinant amplitude on an NSNS torus

Status: an inverse-free massless amplitude construction for a specified elliptic rough-gauge representative. Regularized Fredholm continuity gives a limit in probability at arbitrary coupling, including determinant zeros. A canonical unnormalized two-fermion estimate gives a polynomial cofactor bound and, under an explicit weak-noise margin, uniform positive \(L^p\) bounds and a two-cutoff Cauchy estimate. The ordinary untwisted determinant is treated first. The companion [orientation theorem](massless-pfaffian-orientation.md) identifies its Majorana square root, and [rough gauge sewing](rough-gauge-sewing.md) supplies the subsequent continuum-torus construction. Actual source estimates are supplied separately in [local-source-amplitude.md](local-source-amplitude.md). Canonical axial/isotropic regulator matching is not inferred from this determinant argument.

## Free inverse and the amplitude

Work on a fixed flat torus with antiperiodic fermions in both directions. The free massless Dirac operator \(D_0\) has no kernel. Put

$$
D_0^{-1}=P^2U,
\qquad P=(-\Delta_{\rm NSNS})^{-1/4},
\qquad K(A)=PU\,i\gamma^\mu A_\mu P,
\tag{1}
$$

where \(U\) is unitary and commutes with \(P\). For a real smooth vector gauge field,

$$
U^*(I+K(A))=PD_AP.
\tag{2}
$$

The free NSNS gap is all that is used in (1). The interacting \(D_A\) may have zero modes; no uniform inverse for it is assumed.

Use the smooth vector-gauge determinant convention fixed by its quadratic polarization \(\mathcal Q_D\). The complex Dirac amplitude can be written

$$
\mathcal D_{\rm sm}(A)
=e^{-\mathcal Q_D(A)}\det{}_3(I+K(A)).
\tag{3}
$$

The linear color trace vanishes. The non-Abelian cubic is retained inside \(\det_3\): equivalently one may use

$$
\det{}_3(I+K)=\det{}_4(I+K)
\exp\!\left(\frac13\operatorname{Tr}K^3\right).
\tag{4}
$$

There is no Abelian Furry cancellation in this step. Equation (3) concerns the complete vectorlike Dirac determinant, with its phase fixed by the smooth convention. The ordinary adjoint-Majorana amplitude modulus is its square root; a statement about the canonical Pfaffian sign requires its specified orientation separately.

The inherited [rough Schatten estimate](../../adjoint-qcd2-sine-law-2/work/pfaffian-remainder.md) is independent of a positive interacting mass. Replacing its massive free multiplier by the invertible NSNS multiplier in (1) gives, for \(0<\kappa<1/6\),

$$
\|K(A)\|_3\leq C\|A\|_{C^{-\kappa}},
\qquad
\|(I-E_Q)K(A)\|_3
\leq C Q^{-\delta}\|A\|_{C^{-\kappa}}
\tag{5}
$$

for a fixed \(\delta>0\). Here \(E_Q\) is a free physical-frequency projection. The proof is the same two-sided Sobolev factorization of the multiplication form; it uses no property of \(D_A^{-1}\).

## Probability limit with zeros retained

Let \(A_\epsilon=\Psi_\epsilon+A_{{\rm reg},\epsilon}\) be the mollifications of the fixed-torus GFF-plus-regular representative supplied by the preceding unit. Its stated joint rough-norm moments and approximation rates are the input; independence of the two terms is unnecessary. Put

$$
c_{D,\epsilon}=\mathbb E\mathcal Q_D(\Psi_\epsilon),
\qquad
q_{D,\epsilon}=\mathcal Q_D(A_\epsilon)-c_{D,\epsilon}.
$$

The Gaussian Wick quadratic, its mixed regular-field pairing, and its regular quadratic term converge in every finite \(L^p\), exactly as in the inherited low-trace calculation. Equation (5) gives \(K(A_\epsilon)\to K(A)\) in probability in \(\mathcal S_3\). Since \(\det_3\) is continuous on that ideal,

$$
\boxed{\quad
e^{c_{D,\epsilon}}\mathcal D_{\rm sm}(A_\epsilon)
\longrightarrow
\det{}_3(I+K(A))e^{-q_D}
\quad\text{in probability}.\quad}
\tag{6}
$$

This statement holds at arbitrary fixed coupling under those representative assumptions. Its limit is finite but may be zero. It gives neither convergence of a logarithm nor uniform integrability by itself.

In Majorana notation \(\mathcal Q_D=2\mathcal Q_M\), \(c_D=2c_M\), the corresponding modulus is

$$
\boxed{\quad
e^{c_{M,\epsilon}}|W_{M,\rm sm}(A_\epsilon)|
\longrightarrow
|\det{}_3(I+K(A))|^{1/2}
e^{-(\mathcal Q_M-c_M)}
\quad\text{in probability}.\quad}
\tag{7}
$$

The expression \(\mathcal Q_M-c_M\) on the right denotes its renormalized quadratic limit. No division by a determinant and no positive-mass inverse lemma is used. The same argument applies to cofinal rectangular elliptic cutoffs when the two rough fields and their centered quadratic forms converge in the stated topologies.

## An unnormalized two-fermion bound

There is a useful improvement over the generic estimate \(|\det_3(I+K)|\leq\exp(C\|K\|_3^3)\). That generic estimate is not a Gaussian \(L^p\) majorant: a cubic exponential of a Gaussian rough norm need not be integrable.

For the canonical smooth-history normalization on the fixed torus, the preceding unit's absolute-envelope argument extends to zero mass in the NSNS reference:

$$
|\mathcal D_{\rm sm}(A)|\leq C_0.
\tag{8}
$$

Indeed, divide Euclidean time into slices. Temporal gauge transports are unitary. Schatten Hölder bounds the closed trace by the product of thermal traces of the instantaneous spatial fermion Hamiltonians. Each spatial connection is gauge-equivalent to one compact holonomy. At zero mass its vacuum-energy shift is uniformly bounded, and its thermal product is uniformly finite over that compact holonomy space. Possible spatial zero modes add only a finite fermionic factor. The free NSNS closed trace in the denominator is nonzero.

Insert two spatially smeared fermions in the same trace. Their CAR operator norms are bounded by the \(L^2\) norms of the smearings. The identical Hölder argument gives, uniformly in real smooth \(A\) and in the two insertion times,

$$
\left|\mathcal D_{\rm sm}(A)
\langle\psi(t,f)\bar\psi(s,h)\rangle_A\right|
\leq C_1\|f\|_2\|h\|_2.
\tag{9}
$$

At a zero of the closed determinant, the left side is defined as the unnormalized Grassmann insertion, rather than by multiplying an undefined normalized expectation. For smooth backgrounds the Gaussian fermion identity identifies its kernel with the cofactor

$$
T_A=\mathcal D_{\rm sm}(A)D_A^{-1},
\tag{10}
$$

continued through those zeros. Integrating (9) in both times and applying Cauchy–Schwarz proves

$$
\boxed{\qquad
\|T_A\|_{L^2(\mathbb T^2)\to L^2(\mathbb T^2)}
\leq C_1\beta.
\qquad}
\tag{11}
$$

The constants refer to the fixed canonical smooth-background convention. This is an upper bound for an **unnormalized insertion**. It is not a bound on the interacting propagator alone.

## Polynomial regularized cofactor bound

Define the operator-valued cofactor

$$
\mathcal C(A)=\mathcal D_{\rm sm}(A)(I+K(A))^{-1}.
$$

Equations (2) and (10) give

$$
\mathcal C(A)=P^{-1}T_AP^{-1}U^*.
\tag{12}
$$

Set \(Z=1+\|A\|_{C^{-\kappa}}\) and choose \(Q\leq C Z^{1/\delta}\) so that the high-output norm in (5) is at most \(1/2\). In the decomposition \(E_Q\oplus(I-E_Q)\), write

$$
I+K=\begin{pmatrix}A_0&B_0\\C_0&D_0\end{pmatrix},
\qquad \|D_0^{-1}\|\leq2.
$$

Only this high block is inverted. The low Schur complement may be singular. The low-low cofactor block is bounded by (11)–(12):

$$
\|\mathcal C_{ll}\|\leq C(1+Q).
\tag{13}
$$

Use both identities \((I+K)\mathcal C=\mathcal C(I+K)=\mathcal D_{\rm sm}I\). They imply

$$
\mathcal C_{hl}=-D_0^{-1}C_0\mathcal C_{ll},\qquad
\mathcal C_{lh}=-\mathcal C_{ll}B_0D_0^{-1},
$$

$$
\mathcal C_{hh}
=\mathcal D_{\rm sm}D_0^{-1}
+D_0^{-1}C_0\mathcal C_{ll}B_0D_0^{-1}.
\tag{14}
$$

Together with (5), (8), and (13), this gives a finite exponent \(M\), independent of the smooth cutoff, such that

$$
\boxed{\quad
\|\mathcal C(A)\|\leq C Z^M.
\quad}
\tag{15}
$$

For example \(M=2+1/\delta\) is sufficient after enlarging constants. The formulas extend to determinant zeros by continuity of the unnormalized insertion. This is the massless replacement for an inverse estimate; it does not imply that \((I+K)^{-1}\) itself has any finite moment.

## Exact amplitude variation

For a real smooth interpolation \(A_s\), the regularized determinant derivative gives

$$
\boxed{\quad
\frac d{ds}\mathcal D_{\rm sm}(A_s)
=\operatorname{Tr}\bigl[\mathcal C(A_s)K_s^2\dot K_s\bigr]
-\dot{\mathcal Q}_D(A_s)\mathcal D_{\rm sm}(A_s).
\quad}
\tag{16}
$$

One may first prove (16) away from zeros. Both sides are unnormalized analytic fermion amplitudes, so the identity continues through them. Schatten Hölder gives

$$
\left|\operatorname{Tr}[\mathcal C K^2\dot K]\right|
\leq C Z^M\|K\|_3^2\|\dot K\|_3.
\tag{17}
$$

The cubic contribution is present in \(K^2\dot K\). No background inverse or exponential \(\exp(CZ^3)\) is needed in (17).

Let \(c_s\) be the quadratic expectation of the Gaussian part of the interpolation, \(q_s=\mathcal Q_D(A_s)-c_s\), and \(W_s=e^{c_s}\mathcal D_{\rm sm}(A_s)\). Then

$$
\dot W_s
=e^{c_s}\operatorname{Tr}[\mathcal C(A_s)K_s^2\dot K_s]
-\dot q_s W_s.
\tag{18}
$$

The smooth upper envelope (8) bounds \(|W_s|\leq C_0e^{c_s}\). This is the precise point where the common logarithmic scalar remains in the amplitude estimate.

## Weak-noise two-cutoff theorem

For a concrete version, take a real zero-mean Lie-algebra-valued elliptic GFF \(\Psi\) and real rectangular smooth multipliers with scales \(R,S\). Put

$$
A_{R,S}=A_{\rm reg}+e\,P_R^xP_S^\tau\Psi,
\qquad
c_{R,S}=\mathbb E\mathcal Q_D(eP_R^xP_S^\tau\Psi),
\qquad
W_{R,S}=e^{c_{R,S}}\mathcal D_{\rm sm}(A_{R,S}).
\tag{19}
$$

Here \(A_{\rm reg}\) is any fixed smooth real background. Choose \(0<\kappa_0<\kappa<1/6\) and \(0<\eta<\kappa-\kappa_0\). Gaussian Besov estimates and (5) give, for a spatial dyadic increment and every finite \(p\),

$$
\|K_{2R,S}-K_{R,S}\|_{L^p(\mathcal S_3)}
\leq C_pR^{-\eta},
\tag{20}
$$

uniformly in \(S\). The analogous temporal increment has rate \(S^{-\eta}\), uniformly in \(R\). Uniform rough-norm moments are polynomial in \(1+\|A_{\rm reg}\|_{C^{-\kappa}}\).

The centered quadratic derivative along either increment has the same kind of bound. The pure Gaussian part is a second-chaos expression whose covariance tail is \(O(R^{-2})\) in the spatial case. For the mixed term,

$$
\mathbb E|\langle A_{\rm reg},\Pi_D\delta\Psi\rangle|^2
\leq C\sum_{|k|\gtrsim R}\frac{|\widehat A_{\rm reg}(k)|^2}{|k|^2}
\leq C R^{-2(1-\kappa)}
\|A_{\rm reg}\|_{C^{-\kappa}}^2.
\tag{21}
$$

Thus no positive Sobolev norm of an arbitrarily large smooth background is needed. The bounded polarization symbol and Gaussian hypercontractivity give all finite moments of these increment estimates.

The actual common quadratic scalar obeys, along the same interpolations,

$$
c_{R,S}\leq a\log\min(R,S)+C,
\tag{22}
$$

where \(a\) may be any fixed upper coefficient above its logarithmic asymptotic. It is proportional to \(e^2\) and is fixed by \(\Pi_D\), the torus, and the Gaussian covariance. The bound follows either by the Fourier sum or by dropping one of the two cutoff multipliers and integrating the other direction. Finite low-mode terms remain in \(C\). This is the same cutoff-dependent quadratic reference, not the one-direction scalar inserted prematurely.

If

$$
\boxed{\qquad a<\eta,\qquad}\tag{23}
$$

then (15), (17)–(22), and Hölder's inequality give

$$
\|W_{2R,S}-W_{R,S}\|_{L^p}
\leq C_p(1+\|A_{\rm reg}\|_{C^{-\kappa}})^{M'}R^{-(\eta-a)},
\tag{24}
$$

uniformly in \(S\), and the exchanged bound for a temporal dyadic increment. Summing those dyadic increments yields a joint cofinal cutoff limit and

$$
\boxed{\quad
\|W_{R,S}-W\|_{L^p}
\leq C_p(1+\|A_{\rm reg}\|_{C^{-\kappa}})^{M'}
\bigl(R^{-(\eta-a)}+S^{-(\eta-a)}\bigr).
\quad}
\tag{25}
$$

In particular \(\sup_{R,S}\mathbb E|W_{R,S}|^p<\infty\) for every finite \(p>0\). There is no restriction on the aspect ratio of the two cutoffs. Nearby nondyadic scales obey the same increment argument. Condition (23) is a weak-noise or small-box condition; no uniform large-volume estimate is claimed.

The limit in (25) agrees with (6). Taking absolute square roots gives the corresponding Majorana-modulus convergence and positive moments, with the convergence exponent divided by two. This route uses the Dirac scalar in (22); it does not claim the optimal Majorana weak-noise margin.

A regular random remainder can be included when its joint rough-norm moments and cutoff increments satisfy the inherited fixed-representative assumptions. The proof uses joint Hölder estimates, not independence. This does not identify a different gauge representative or an actual canonical gauge-history law with (19).

## Why the raw axial colored family is different

The preceding elliptic argument does not directly apply to a time-colored axial potential with covariance

$$
\mathbb E|\widehat A_0(j,n)|^2
\asymp \frac{e^2}{n^2}\chi_R(n)\chi_S(\omega_j),
\qquad n\ne0,
\tag{26}
$$

when \(S\to\infty\) removes the time color. There is a concrete failure of the naive \(\mathcal S_3\) premise. Fix one input free spinor mode \(e_\ell\) and one nonzero spatial noise mode \(n\). In the symmetric operator (1), the output at temporal frequency \(\omega_j+\ell_0\) has squared free multiplier of order \(|\omega_j|^{-1}\). The adjoint color Casimir is positive. Therefore

$$
\boxed{\quad
\mathbb E\|K(A_{R,S})e_\ell\|^2
\geq c_{N,\ell,n}e^2
\sum_{1\leq |j|\lesssim S}\frac1{|j|}
\asymp c_{N,\ell,n}e^2\log S,
\quad}
\tag{27}
$$

once that spatial mode is retained. For independent Gaussian temporal Fourier modes, the corresponding harmonic sum of squared modes diverges almost surely as well: its centered variance is summable while its mean diverges. Thus this raw axial family has no uniform bounded-column, hence no \(\mathcal S_3\), limit in the symmetric free representation used here.

Equation (27) is not nonexistence of an axial fermion amplitude. A stochastic gauge transform, a matched elliptic representative, or a different time-evolution construction may define it. It shows why one cannot apply (6) or (25) to (26) merely because both are Gaussian gauge fields.

## Canonical replica heat bound

Update, 2026-11-15: [canonical-primitive-cofactor.md](canonical-primitive-cofactor.md) now identifies the actual closed Ramond/NS history with its geometric probability limit and applies the replica bound below, including bounded mass insertions. This proves all-area integrability and a single common deterministic normalization for the ordinary amplitude and primitive-flux cofactor. It does not turn this ordinary replica argument into a theorem for arbitrary full-field source networks.

There is an all-coupling moment bound for the already constructed canonical, white-time regulator. Its scope should be kept separate from the elliptic or temporally colored family above.

Take \(r\) adjoint Majorana copies coupled to the same gauge field, and let

$$
J_{\rm tot}^A=\sum_{j=1}^rJ_j^A,
\qquad K_{\rm free}=\sum_{j=1}^r(L_{0,L,j}+L_{0,R,j}).
\tag{28}
$$

The diagonal currents have level \(rN\). Their Sugawara energy is bounded by \(K_{\rm free}\): the complementary coset energy is positive. Thus the source-bundle hard-tail argument applies with \(K_{\rm free}\) as its reference, without assuming that the replicated current inclusion is conformal. Its central vacuum term is exactly \(r\) times that of one copy. The same is true of the common scalar subtraction.

For each fixed \(r,N,L,g\), choose the retained current threshold sufficiently large. The replicated canonical Hamiltonians then obey a uniform coercive bound

$$
H_{r,R}^{\rm loc}+C_r
\geq c_r(K_{\rm free}+\Delta_{\rm rad}),
\qquad R\geq R_0(r,N,L,g),
\tag{29}
$$

with the inherited positive soft electric terms and gauge constraint. The free fermion heat product and the radial heat trace are finite. Min–max therefore gives

$$
\boxed{\qquad
\sup_{R\geq R_0}\operatorname{Tr}e^{-\beta H_{r,R}^{\rm loc}}<\infty
\qquad(\beta>0).
\qquad}
\tag{30}
$$

The free product is bounded by a finite constant times \(\prod_{n>0}(1+e^{-s\omega_n})^{r(N^2-1)}\), with the appropriate NS mode grid and both chiralities retained. Gauge projection only restricts the comparison space. Constants may grow with \(r\); each moment needs only one fixed replica number.

In the canonical Gaussian-history/heat-kernel representation, (r) fermion copies give the (r)th power of the closed one-copy factor. Since the subtraction in (29) is linear in (r), the corresponding renormalized moment equals the replicated partition function, divided by the same fixed nonzero pure-gauge and free-fermion normalizations. For even \(r=2p\), this also bounds the \(p\)th moment of the positive vectorlike Dirac amplitude and the \(2p\)th absolute moment of the Majorana amplitude, with its canonical orientation retained. This is a genuine all-coupling replica envelope for that canonical regulator.

Equation (30) does not bound the moments of (19) merely by naming the latter a gauge cutoff. Such a conclusion requires either equality with the replicated canonical history integral or a uniform comparison to it. A colored covariance is not yet the white-time transfer generator, and an elliptic representative requires its actual gauge-law and scalar matching. Probability convergence (6) plus such an independently established replica moment bound would give (L^1) convergence at arbitrary coupling; the current white-time result alone does not establish that additional premise.

## Remaining all-order identification

The arbitrary-coupling result here is probability convergence of the ordinary amplitude in a specified elliptic representative. Uniform integrability is proved by (25) only under (23). Splitting a Gaussian field into many weak independent copies does not automatically remove that condition: a valid iteration must retain renormalized fermionic minors, their background-uniform bounds, and the mixed quadratic terms after each partial integration. The crude factor \(e^{c_{R,S}}\) for the full noise cannot simply be replaced by the factor of one copy.

Likewise, replica heat traces bound the desired moments only after their colored or mollified gauge integrals have been identified with those canonical traces. Using the already white-time Hamiltonian bound to establish that very identification would be circular. No such identification is added here, and no statement with a general source insertion \(B\) follows from the ordinary closed-determinant envelope (8).
