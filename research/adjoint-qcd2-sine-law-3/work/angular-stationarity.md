# Stationarity of Gaussian angular dephasing

Status: exact square-root evolution and finite-observation energy identities for the actual cubic-coordinate channel. The derivative formulas are first proved on faithful finite/core regularizations and require the stated form differentiability before use in the full theory. The finite-observation identity retains the positive current/radial convexity defect. Its actual-current expansion contains unsigned double-commutator terms. No uniform derivative bound, primary-affinity estimate or improved angular energy cost is established.

## Channel and square-root correction

Use the bounded commuting self-adjoint coordinates $S_i=Q_iD^{-1/2}$ of [cubic-angular-instrument.md](cubic-angular-instrument.md), $i=1,\ldots,r$, $r=N-1$. Define

$$
\mathcal L=-\frac12\sum_i\operatorname{ad}(S_i)^2,
\qquad \rho_u=e^{u\mathcal L}\rho_0,
\qquad X_u=\sqrt{\rho_u}.
\tag{1}
$$

The trace includes the holonomy variable before averaging. The covariance is isotropic here; the anisotropic version is given below. Normalization is preserved: $\operatorname{Tr}\rho_u=\|X_u\|_2^2=1$.

Start with finite-dimensional faithful densities, or with a core regularization on which the following Sylvester inverse and derivatives exist. The diffusion product rule is

$$
\mathcal L(X^2)=\{X,\mathcal LX\}+C_X,
\qquad
C_X=-\sum_i[S_i,X]^2
=\sum_i[S_i,X]^\dagger[S_i,X]\geq0.
\tag{2}
$$

Differentiating $X_u^2=\rho_u$ consequently gives

$$
\boxed{\quad
\dot X_u=\mathcal LX_u+\mathcal R_u,
\qquad
\mathcal R_u=(L_{X_u}+R_{X_u})^{-1}C_{X_u}
=\int_0^\infty e^{-sX_u}C_{X_u}e^{-sX_u}\,ds\geq0.
\quad}
\tag{3}
$$

Here $L_X$ and $R_X$ denote left and right multiplication; $R_X$ is not the radial operator $\sqrt D$. Equation (3) is the positive correction omitted if one evolves the amplitude linearly instead of taking the square root of the evolved density.

In a fiber eigenbasis $X_ue_a=x_ae_a$,

$$
(\mathcal R_u)_{ab}=
\frac{(C_{X_u})_{ab}}{x_a+x_b},
\qquad
(\dot X_u)_{ab}=
\frac{(\mathcal L\rho_u)_{ab}}{x_a+x_b}.
\tag{4}
$$

Faithfulness at each fixed circumference only makes these denominators nonzero. It does not bound the inverse uniformly or establish a Hilbert–Schmidt, still less energy-form, limit of (3). For example the diagonal source is

$$
(C_X)_{aa}=\sum_{i,b}|(S_i)_{ab}|^2(x_a-x_b)^2.
$$

Small angular skew information $\operatorname{Tr}C_X$ does not control its division by $2x_a$ in (4). The accepted inverse-grade moments concern $D$, not these density eigenvalues.

The normalization cancellation is exact wherever the traces exist:

$$
\langle X,\mathcal LX\rangle
=-\frac12\sum_i\|[S_i,X]\|_2^2,
\qquad
\langle X,\mathcal R_X\rangle
=\frac12\operatorname{Tr}C_X.
\tag{5}
$$

Thus $\langle X_u,\dot X_u\rangle=0$. Neither term in (5) may be removed separately.

## Energy derivative and exact ground

Let $H$ be the actual massless current operator, $E_*$ its ground energy, and $\mathfrak h=q-E_*\|\cdot\|^2$ its nonnegative closed excess form. If $u\mapsto X_u$ is differentiable in the form norm, then

$$
\boxed{\quad
\frac{d}{du}\mathfrak h[X_u]
=2\operatorname{Re}\mathfrak h(X_u,\mathcal LX_u+\mathcal R_u).
\quad}
\tag{6}
$$

When $X_u$ is in the operator domain, this is
$2\operatorname{Re}\langle(H-E_*)X_u,\mathcal LX_u+\mathcal R_u\rangle$.
Although $\mathcal R_u\geq0$, its pairing with the energy residual has no cone sign. Equation (6) is not a monotonicity formula.

If $X_0$ is the exact normalized ground and (3) converges in the excess form norm at $u=0$, write $Y_0=\mathcal LX_0+\mathcal R_0$. Ground stationarity gives

$$
\left.\frac d{du}\mathfrak h[X_u]\right|_{u=0}=0,
\qquad
\mathfrak h[X_u]=u^2\mathfrak h[Y_0]+o(u^2).
\tag{7}
$$

The second statement follows from $\mathfrak h[X_u]=\mathfrak h[X_u-X_0]$ and form differentiability. It is not a consequence of boundedness of $S_i$ or fixed-circle faithfulness alone. No uniform-in-$L$ form derivative or quadratic interval is asserted.

## Finite-observation energy and the retained defect

There is an identity that needs no square-root derivative. Put

$$
U_t=e^{it\cdot S},\quad
X^{(t)}=U_tX_0U_t^\dagger,\quad
\rho^{(t)}=(X^{(t)})^2,\quad
d\gamma_u(t)=(2\pi u)^{-r/2}e^{-|t|^2/(2u)}dt.
$$

Then $\rho_u=\int\rho^{(t)}d\gamma_u(t)$. The unitary Kraus representation has the same integrated current and radial Kraus-derivative norms as the measurement representation. Applying the completed instrument inequality to that representation therefore supplies the integrable orbit energies needed here. Define its density-convexity defect by

$$
\mathfrak D_u=
\int q[X^{(t)}]d\gamma_u(t)-q[X_u]\geq0.
$$

All input norms and the merged norm are one. Hence the common scalar and ground subtraction cancel, giving

$$
\boxed{\quad
\mathfrak h[X_u]
=\int\mathfrak h[X^{(t)}]d\gamma_u(t)-\mathfrak D_u.
\quad}
\tag{8}
$$

Individual orbit labels are not being assigned neutral center charge; the isotropic merged channel has the covariance established in the instrument construction. The form identity is read in that construction with all gauge transitions and the auxiliary label retained.

The defect in (8) is the actual positive sum of current and radial defects, not an unknown scalar subtraction. For a retained Hermitian current $J$, define

$$
C_\sigma(s)=L_\sigma+s^{-1}R_\sigma,
\qquad
v_{\sigma,J}(s)=C_\sigma(s)^{-1}s^{-1}R_\sigma J.
$$

The [exact convexity remainder](current-convexity-defect.md) gives

$$
\mathfrak D_{J,u}
=\frac2\pi\int_0^\infty s^{-1/2}
\int d\gamma_u(t)
\left\|C_{\rho^{(t)}}(s)^{1/2}
\bigl(v_{\rho_u,J}(s)-v_{\rho^{(t)},J}(s)\bigr)\right\|_2^2ds.
\tag{9}
$$

This extends the finite-mixture formula by its positive integral limit. The radial remainder has the same form with

$$
v_{\sigma,\nabla}(s)
=\frac1{1+s}C_\sigma(s)^{-1}\nabla\sigma,
\tag{10}
$$

using the actual covariant derivative of each orbit density. In particular $\nabla\rho^{(t)}$ includes derivatives of $U_t(h)$. The physical Coulomb and radial coefficients multiply (9)–(10). Every term affine in $\rho$ cancels from the mixture defect, whether or not it is constant along an individual orbit.

The source note supplies the faithful regularization and closed-form interpretation of these nonnegative remainders. Their full sums must retain paired currents, the normal-ordering convention and alcove closure. No separately divergent raw electric expectation is extracted from (8).

## Initial cancellation of orbit stiffness

Suppose in addition that the unitary orbit is twice differentiable in the form sense at the ground and $T_iX_0=i[S_i,X_0]$ lies in the form domain. Expanding the orbit against the centered Gaussian gives

$$
\left.\frac d{du}
\int\mathfrak h[X^{(t)}]d\gamma_u(t)\right|_{u=0}
=\sum_i\mathfrak h[i[S_i,X_0]].
\tag{11}
$$

Terms containing $T_i^2X_0$ pair to zero with the ground residual; the remaining terms are its squared form derivatives. If the square-root form derivative in (7) also exists, (8) therefore implies

$$
\boxed{\quad
\mathfrak D'_0=\sum_i\mathfrak h[i[S_i,X_0]].
\quad}
\tag{12}
$$

The convexity defect exactly cancels the orbit's initial linear stiffness. This cancellation is stronger than merely observing two upper bounds. It does not estimate the higher-order residual when $u$ grows with circumference.

## Actual current stiffness and its unsigned term

The elementary expansion of a current square identifies what a source-specific estimate would have to control. For one self-adjoint coordinate $S$ and Hermitian current $J$, define

$$
B=i[J,S],\qquad C=[S,[J,S]].
$$

Both are Hermitian on the common core, and

$$
e^{-itS}Je^{itS}=J+tB+\frac{t^2}{2}C+O(t^3).
$$

Thus the coefficient of the Gaussian variance in this current contribution is exactly

$$
\boxed{\quad
\|[B,X]\|_2^2
+\operatorname{Re}\langle[J,X],[C,X]\rangle.
\quad}
\tag{13}
$$

The second term has no fixed sign. Resolving adjoint current pairs into Hermitian quadratures, summing $i$, and restoring their actual coefficients gives the current part of the orbit stiffness. The aggregate at a ground is nonnegative by (11); neither individual summand of (13) is separately a stiffness lower bound.

For the radial form, covariant differentiation gives

$$
U_t^\dagger\nabla U_t
=it\nabla S+\frac{t^2}{2}[S,\nabla S]+O(t^3).
$$

Its corresponding contribution is

$$
\boxed{\quad
\|[i\nabla S,X]\|_2^2
+\operatorname{Re}\langle\nabla X,[[S,\nabla S],X]\rangle.
\quad}
\tag{14}
$$

The physical radial coefficient and metric are understood. The second term again retains the actual connection response and has no sign. In the commutator-square presentation, the free covariant coefficient, Cartan normal-ordering drift and scalar commute with the $S_i$, as in the completed angular instrument. If a different killing/jump presentation is used, its separate one-chiral terms must be restored before claiming this preservation; a quartic killing term cannot simply be deleted.

Equations (13)–(14) are exact at a finite paired-current interior regularization. Their use as a full differentiated physical sum requires convergence of the combined expression. The finite-$u$ energy and defect identity (8) remains available without proving that derivative passage. In particular, a positive term in (13) must not be separated from a potentially canceling ultraviolet contribution and declared finite by itself.

## Where the primary Gram enters

For an actual annihilating covariant current with $p>0$, the divided Ward identity is

$$
\frac{[J,S_i]}p
=\sqrt\kappa\,F_iD^{-1/2}-S_iJ h_p(D),
\qquad
h_p(b)=\frac1{\sqrt b(\sqrt{b-p}+\sqrt b)}.
\tag{15}
$$

Only actual blocks $b-p\geq1$ occur. Substitution into the first term of (13) produces a primary skew-information contribution, its mixed term with the radial correction $S_iJh_p(D)$, and the square of that correction. The separate double-$S$ term of (13) also remains.

For the exact grade/Cartan-diagonal current ground, $[X,D]=0$, so the primary piece contains

$$
\|[F_iD^{-1/2},X]\|_2^2
=\|[F_i,X]D^{-1/2}\|_2^2.
$$

Its exact expansion is

$$
\begin{aligned}
\|[F_i,X]D^{-1/2}\|_2^2
={}&\operatorname{Tr}(D^{-1}X^2F_i^\dagger F_i)
+\operatorname{Tr}(D^{-1}F_i^\dagger X^2F_i)\\
&-2\operatorname{Re}\operatorname{Tr}(D^{-1}XF_i^\dagger XF_i).
\end{aligned}
\tag{16}
$$

The final trace is a nonnegative weighted primary Gram, because $D^{-1}X$ and $F_i^\dagger XF_i$ are positive. Equation (16) displays one-point occupation minus twice a primary pairing. It does not convert (13) into an inequality involving that pairing alone: the mixed correction, double-$S$ current term and radial term are all still present.

An exact cancellation check is useful. If $[S,X]=0$, the whole conjugation orbit leaves $X$ unchanged, so its stiffness is zero. Nevertheless the first square in (13) need not vanish separately. The second term and the remaining physical contributions cancel as required. This rules out treating the positive first square as a general lower bound for angular stiffness.

## Anisotropic observation and iteration

For a real positive-semidefinite covariance matrix $A$, let

$$
\mathcal L_A=-\frac12\sum_{ij}A_{ij}
\operatorname{ad}(S_i)\operatorname{ad}(S_j).
$$

Diagonalize $A$ and apply (2)–(4) to the corresponding real linear combinations of $S_i$. In particular

$$
C_{A,X}=-\sum_{ij}A_{ij}[S_i,X][S_j,X]\geq0,
\qquad
\dot X=\mathcal L_AX+(L_X+R_X)^{-1}C_{A,X}.
\tag{17}
$$

At a differentiable exact ground, the initial orbit stiffness is the contraction of $A$ with the actual positive matrix

$$
\mathsf K_{ij}=\operatorname{Re}\mathfrak h(i[S_i,X_0],i[S_j,X_0]).
\tag{18}
$$

Its eigenvalues are additional dynamical data; no primary-only bound on them is supplied here.

Because all the $S_i$ commute, all these diffusion generators commute as well. Therefore

$$
\boxed{\quad
e^{\mathcal L_{A_1}}e^{\mathcal L_{A_2}}\cdots e^{\mathcal L_{A_n}}
=e^{\mathcal L_{A_1+\cdots+A_n}}.
\quad}
\tag{19}
$$

Iterating small Gaussian steps, including anisotropic steps, with the same coordinates is exactly one Gaussian channel with the summed covariance. It does not reset ground stationarity. After the first step the derivative is (6), with the generally nonzero energy residual and its unsigned square-root correction. Additional cooling, postselection or a change of coordinates would define a different operation and requires its own energy and primary-response estimate.

The exact mechanism is thus identified: density mixing subtracts a positive current/radial convexity defect from the orbit cost, and its first-order cancellation at a differentiable ground is complete. The missing quantitative estimate concerns the residual beyond that cancellation, with the conditional square-root inverse and the unsigned actual-current terms retained. None of these identities proves a nonzero primary mass response.
