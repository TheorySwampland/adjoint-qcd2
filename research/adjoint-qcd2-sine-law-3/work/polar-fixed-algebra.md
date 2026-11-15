# Polar neutralization and the physical Haar restriction

Further update, 2026-11-15: the Jones argument in [current-fixed-algebra.md](current-fixed-algebra.md) proves the bounded current-word comparison with its correct orientation. The [bilateral physical Haar operation](bilateral-physical-cup.md) now gives both moduli a common joint Haar image and orients every joint orbit by a neutral minimum. At higher rank this is not a claim that both moduli have the same left-only Haar image. The quantitative pointed bound stated below is now unconditional within the inherited framework.

Update, 2026-11-15: [electric-infrared-tightness.md](electric-infrared-tightness.md) now excludes the radial-capacity degeneration for the admitted positive tangent ensembles, and [polar-finite-transport.md](polar-finite-transport.md) proves the physical Haar comparison when the bounded reflected CAR joining is canonical. The pointed zero-gap case meets that premise and now has a strict positive tension slope. The unrestricted per-orbit comparison and the stronger quantitative lower bound recorded below remain conditional.

Status: exact state comparisons, a physical-packet estimate, and two actual obstructions delimit the proposed orbit-selection argument. The neutral modulus preserves one full chiral marginal and agrees asymptotically on mixed tests with one linear current insertion. Equality on the entire physical Haar-fixed range has not been proved on the tangent class. The missing steps are bounded-current return control and finite gauge-transport control, not the already constructed physical defect lift. The obstructions below are realized in the actual affine and gauge form domains but are not asserted to be tangent counterexamples.

## The selection question

Let $\widehat{\mathscr E}$ be the actual physical Haar operation, with its detailed balance, finite phase orbits and index atom bound already established in this unit. Its fixed range includes the contractible current/right-field algebra and the admitted flux-twisted components

$$
Z_{\mathrm{flux}}^r W^{-r}b .
\tag{1}
$$

Here $b$ is in the appropriate fixed current/gauge coefficient algebra, $W$ is the calibrated vector winding normalizer before Gauss restriction, and the complete expression must be an actual physical test. The order and gauge covariance are retained. Equation (1) follows from the twisted Haar range formula; it is not an independent matter/flux tensor decomposition.

For a normalized physical operator amplitude $\Psi$ use its polar decomposition

$$
\Psi=UP,\qquad P=|\Psi|,\qquad R=|\Psi^*|.
\tag{2}
$$

The inherited [polar theorem](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md) applies to arbitrary current–Clifford entanglement. If $\Psi$ has revised flux $k$, both $P$ and $R$ have revised flux zero, and

$$
q_L[\Psi]=\frac{q_L[P]+q_L[R]}2+\mathcal D_{0,L}[\Psi],
\qquad \mathcal D_{0,L}\geq0.
\tag{3}
$$

A tangent family has $\mathcal D_{0,L}=o(L)$ and gives two neutral tangent families. At every fixed physical mass band,

$$
m_Q[\Psi]\geq\frac{m_Q[P]+m_Q[R]}2.
\tag{4}
$$

The useful prospective conclusion is

$$
\omega_\Psi\widehat{\mathscr E}
=\frac{\omega_P+\omega_R}{2}\widehat{\mathscr E}.
\tag{5}
$$

A one-sided version for both moduli would be stronger. Neither follows solely from (3).

## What is preserved exactly

In the full Hilbert–Schmidt current–Clifford realization, a right even operator acts by right multiplication. Therefore

$$
\boxed{\qquad
\omega_\Psi(R_b)=\omega_P(R_b),\qquad
\omega_\Psi(L_a)=\omega_R(L_a).
\qquad}
\tag{6}
$$

The first equality holds for the whole right even algebra, not just for its currents. Physical parity averaging makes odd one-point expectations vanish. Scalar gauge-coordinate multiplication is likewise unchanged, since $\operatorname{Tr}_\tau P(h)^2=\operatorname{Tr}_\tau R(h)^2$ pointwise.

For a left operator $a$ and a bounded right operator $b$, define

$$
D_P(a)=P^{1/2}(a-U^*aU)P^{1/2}.
\tag{7}
$$

Then

$$
\omega_\Psi(L_aR_b)-\omega_P(L_aR_b)
=-\operatorname{Tr}_\tau
\bigl[D_P(a)P^{1/2}bP^{1/2}\bigr],
\tag{8}
$$

and, after the holonomy integral,

$$
\boxed{\qquad
|\omega_\Psi(L_aR_b)-\omega_P(L_aR_b)|
\leq\|b\|\,\|D_P(a)\|_2.
\qquad}
\tag{9}
$$

The source note [polar-current-word.md](polar-current-word.md) gives the operator and domain details. Formula (8) is the relevant comparison for the contractible part of the Haar-fixed range. It is more informative than equality of a local current marginal, but still requires control for the particular left operator $a$.

## The actual packet consequence of tangent energy

For a current mode, the polar energy defect is exactly the positive square $\|D_P(J)\|_2^2$, with the physical covariant Coulomb coefficient. This is a positive quadratic form in the current direction. The translated-packet kernel extraction of [current-ground-restriction.md](current-ground-restriction.md) therefore applies without change.

Choose a real smooth, zero-integral physical profile $f$ and put

$$
B_f=\sup_p p^2|\widehat f(p)|^2.
$$

Let $S_x^A(h)$ be its covariant anchored current packet. For the translation-averaged state and its correspondingly translated polar-modulus ensemble, the exact estimate has the form

$$
\boxed{\quad
\int J(h)\,dh\sum_A
\|D_P(S_0^A(h))\|_2^2
\leq
\frac{B_f}{c_Eg^2L}\mathcal D_{0,L}[\Psi]
\leq
\frac{B_f}{c_Eg^2L}h_L[\Psi].
\quad}
\tag{10}
$$

Here $c_E>0$ is the fixed electric pair-counting convention used in that note. For mixed inputs, sum the unnormalized vector contributions before applying Cauchy–Schwarz; no probability denominator is introduced.

Thus every scalar-contracted mixed physical test with one left current packet and arbitrary bounded right coefficient agrees between the charged family and its right modulus in the tangent limit. The accepted cache local current-variance inequality supplies the packet form domain and finite local moments. The same statement with left and right exchanged holds for the other modulus.

This is the part of the full Haar-restriction claim that is actually obtained from the known polar energy estimate.

## The bounded-current return obstruction

The Haar-fixed range contains bounded current functions and products, not only its infinitesimal generators. Let $e=U^*U$ and $f=UU^*$ be the two support projections. For current operators $a,b$, the exact product identity is

$$
\begin{split}
eab e-U^*abU
={}&(eae-U^*aU)\,ebe
+U^*aU\,(ebe-U^*bU)\\
&+ea(1-e)be-U^*a(1-f)bU.
\end{split}
\tag{11}
$$

The second line is a support-exterior return. It is not controlled by agreement of the compressed linear current actions. Even with full support, a quantitative bound on (7) for $ab$ contains factors such as $P^{-1/2}bP^{1/2}$. The accepted inverse-grade moments are not bounds on these inverse-density factors.

This failure is realized in the actual affine module at every rank. A highest vector $v$ and its normalized Cartan-current descendant $u=(\kappa n)^{-1/2}J_{-n}^Hv$, with $\kappa=N/2$, have the same expectation of every linear current. For $\Psi=|u\rangle\langle v|$, all current polar squares vanish. Nevertheless a bounded spectral function of the color-contracted proper-interval current form $\sum_AJ^A(f)^2$ distinguishes the left state from its right modulus. The construction, including gauge and center completion on regular patches, is in polar-current-word.md.

Those vectors are not asserted to be tangent; the inherited current-coherence penalty must not be discarded. Their role is precise: zero polar squares, even in the actual form domain, do not by themselves extend (10) to the fixed current algebra. A tangent-specific return or support result would be needed.

There is also a distinction relevant to ground analyticity. For a Hermitian mismatch $\Delta$ on a common bounded/spectral core,

$$
\boxed{\quad
\|\Delta P\|_2^2
=\|P^{1/2}\Delta P^{1/2}\|_2^2
+\frac12\|[P,\Delta]\|_2^2.
\quad}
\tag{12}
$$

The controlled sandwich is only the first term. The one-sided null vector needed by a positive-energy analytic continuation argument additionally requires the Wigner–Yanase leakage in (12). Moreover $\Delta=U^*JU-J$ depends on the global polar isometry and is not automatically a fixed local test operator. Local ground analyticity cannot be applied after silently identifying these two norms.

The actual local-null propagation statement and its precise scope are in [ground-tube-propagation.md](ground-tube-propagation.md). That argument supplies no replacement for the missing leakage or locality conditions in this polar application.

## Finite gauge transport is a separate comparison

The gauge part of the Haar-fixed range is not reduced to (11). For an actual kernel transporting the holonomy from $h'$ to $h$, the polar comparison involves

$$
P(h)^{1/2}
\left[U(h)^*A(h,h')\,\Theta_{hh'}(U(h'))-A(h,h')\right]
\Theta_{hh'}(P(h'))^{1/2}.
\tag{13}
$$

The transport $\Theta_{hh'}$ is the real current-valued bundle transition; it is not replaced by the identity. Its pairing with the correspondingly transported right coefficient gives the exact state difference. [Polar-transport.md](polar-transport.md) derives this formula.

The rotor coefficient is proportional to $g^2L$, so tangency gives a vanishing *infinitesimal* weighted radial polar form. It does not immediately control (13) for a finite holonomy or coroot transport.

There is an actual finite-form obstruction. Start from the positive current ground $X_L(h)$, choose disjoint regular patches related by the center action, and form a smooth scalar multiplier $f_k(h)$ of center character $k$, with constant phase on each support component. Then

$$
\Psi_k=f_kX_L,\qquad P_k=R_k=|f_k|X_L
\tag{14}
$$

are physical sections after normalization. All current polar squares vanish because the polar phase is scalar. The radial polar defect also vanishes: the phase changes only across a region where the amplitude is zero.

This does not make (14) tangent. The exact scalar ground transform gives its complete excess:

$$
\boxed{\quad
\frac{h_L[f_kX_L]}{g^2L\,\|f_kX_L\|^2}
=c_{\mathrm{rot}}\,
\frac{\int J(h)\|X_L(h)\|_2^2|\nabla f_k(h)|^2\,dh}
{\int J(h)\|X_L(h)\|_2^2|f_k(h)|^2\,dh}.
\quad}
\tag{15}
$$

For an admitted fixed transport of the form (1), with fiberwise coefficient, its relation to this scalar multiplier is

$$
F_rM_{f_k}=\zeta^{rk}M_{f_k}F_r,
\qquad
\omega_{f_kX_L}(F_r)
=\zeta^{rk}\omega_{|f_k|X_L}(F_r).
\tag{16}
$$

The actual fixed witness in polar-transport.md is obtained by Wilson-dressing and anchor-averaging the calibrated cone-preserving winding normalizer. Its modulus overlap is positive at each fixed circumference. No uniform lower bound on that overlap is proved.

Thus an actual tangent obstruction would require both a vanishing weighted capacity quotient in (15) and surviving fixed-transport overlap in (16). Neither is established. Conversely, excluding it requires a genuine capacity or positive ground-return estimate. A one-sided lower bound on the conditional current potential can give a vector Kato subsolution for $\|X_L(h)\|_2$; that subsolution, or a total $H^1$ bound alone, is not a Harnack lower bound.

## What exact positive-ground support gives

There is a useful finite-ground mechanism that would remove the support returns in (11). On a regularized current form write

$$
H X=K_{\mathrm{rad}}X+\{D,X\}
-\sum_\nu c_\nu\bigl(J_\nu XJ_\nu^*+J_\nu^*XJ_\nu\bigr).
\tag{17}
$$

If $X\geq0$ is an actual ground amplitude satisfying $HX=EX$, compress by $Q=I-\operatorname{supp}X$ on both sides. The anticommutator and eigenvalue terms vanish. The current terms are negative sums of positive operators:

$$
-\sum_\nu c_\nu
\left[QJ_\nu XJ_\nu^*Q+QJ_\nu^*XJ_\nu Q\right].
\tag{18}
$$

The radial term cannot simply be discarded. At a smooth finite-dimensional constant-rank regularization its compression is also nonpositive: it is the negative square of the derivative of the support, weighted by $X$. Equivalently, the positive semigroup/jump expansion gives the support propagation without differentiating a varying support projection. Hence exact ground equality forces the support to reduce every retained current and to be invariant under the radial transport. Restoring the finite current words and the inherited closure is the support mechanism underlying the accepted fixed-circle cone faithfulness.

No corresponding global chiral equation has been obtained for an arbitrary tangent family. Its energy defect is $o(L)$, and its physical local limit is an algebraic ground functional; these facts do not assert $HX=EX$ for a limiting trace-class chiral amplitude in the fixed finite-circle representation. Compressing such an unproved equation would insert the desired support conclusion as a premise. A valid local or infinite-volume support propagation theorem remains a possible route, but is not supplied by (3) or by local nonextractability alone.

## Why the missing equality would matter

Suppose a charged ergodic phase $\omega$ has neutral modulus limits with average $\bar\eta$ satisfying (5). Its Haar image is the invariant measure of its finite fusion orbit $\mathcal O$. Disintegrate $\bar\eta$ into ergodic phases and apply the Haar map. Unique phase disintegration, together with the positive self-atom supplied by the physical index bound, forces every contributing phase to belong to the same orbit $\mathcal O$.

Then (4) would imply

$$
\min_{y\in\mathcal O,\;q(y)=0}\mathfrak m(y)
\leq \mathfrak m(\omega).
\tag{19}
$$

Repeating this for each charged phase would orient the *individual* orbit by its neutral minimum. This is stronger than the currently known global reference-sector ordering, and would remove one competing-orientation ambiguity in the selection problem.

At the dimension-one two-sector boundary, this conditional orientation already suffices for strict tension. The [exact orbit law](../../adjoint-qcd2-sine-law-2/work/defect-kernel.md) is \(f|_{\mathcal O\cap X_k}=(-1)^k c_{\mathcal O}\). Equation (19) therefore forces \(c_{\mathcal O}\leq-c_{\mathcal O}\), hence \(c_{\mathcal O}\leq0\), on every orbit. It follows that \(\beta_1=\inf_{\mathcal O}(-c_{\mathcal O})\geq0\). Combining this with the new [pointed primary-return result](pointed-primary-return.md), \(A=-\beta_0>0\), and the existing sine upper envelope would give

$$
\boxed{\qquad
\frac{A}{g}\leq\alpha_{2,1}\leq\frac{2A}{g}.
\qquad}
\tag{20}
$$

Thus full polar Haar-restriction equality would prove strictness there without a uniform lower bound on every orbit amplitude. Equation (20) remains conditional on that equality; primary-sector normality alone does not establish it.

The average of both moduli matters in this implication. Equality for only the right modulus does not combine with (4) to give (19), because the other neutral modulus can have a different mass response. Likewise equality only on local current observables is not equality of the full Haar images.

The established results are (6), the physical-packet consequence (10), the exact word and transport remainders, and the finite-ground support mechanism. The full restriction equality (5), and therefore the per-orbit conclusion (19), remain unproved on the actual tangent class.
