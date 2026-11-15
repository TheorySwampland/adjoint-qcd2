# Full cap overlap of a conjugate cup return

Date: 2026-11-15. Status: an exact all-rank identity in the actual alpha-induced source, with its full-field duality cup and current-only mass cups distinguished; awaiting independent review. A charged cup followed by its inverse-oriented cup contains an ordinary identity-source branch of probability \(d_\lambda^{-2}\). Its orthogonal complementary branch is another genuine current/energy-intertwining neutral source isometry. The full mass insertion has no cross term between those two branches. Moreover, the second cup sends every vector orthogonal to the first cup image entirely into the full-cap complement. Thus the identity return does not convert charged cup leakage into a neutral first-order instability. No bulk minimizing-source selection is inferred.

## Typed conjugate and current cup

Work in the strict endomorphism convention of [sine-structure.md](sine-structure.md), suppressing the inclusion \(\iota\) only when its target is unambiguous. Fix a current label \(\lambda\), put \(d=d_\lambda\), and choose the standard conjugate solutions

$$
R:1\longrightarrow\bar\lambda\lambda,
\qquad
\bar R:1\longrightarrow\lambda\bar\lambda,
\qquad
R^*R=\bar R^*\bar R=dI,
\tag{1}
$$

with

$$
\bar R^*\lambda(R)=I_\lambda,
\qquad
R^*\bar\lambda(\bar R)=I_{\bar\lambda}.
\tag{2}
$$

Define

$$
\rho=\alpha^+_{\bar\lambda},\qquad
\sigma=\alpha^-_\lambda,\qquad
\beta=\rho\sigma,
\qquad
\bar\rho=\alpha^+_\lambda,\qquad
\bar\sigma=\alpha^-_{\bar\lambda},
\qquad
\bar\beta=\bar\sigma\bar\rho.
\tag{3}
$$

Thus the full categorical conjugate is
\(\bar\beta=\alpha^-_{\bar\lambda}\alpha^+_\lambda\).
It is not being replaced by the differently ordered
\(\beta_{\bar\lambda}=\alpha^+_\lambda\alpha^-_{\bar\lambda}\).
The two cup maps have the same inverse modular character, but that alone would not identify their full sources.

Both current restrictions equal

$$
\beta\iota=\bar\beta\iota=\iota\bar\lambda\lambda.
\tag{4}
$$

Consequently the same underlying element of the current algebra gives two typed current intertwiners:

$$
v=\frac{\iota(R)}{\sqrt d}:1\longrightarrow\beta,
\qquad
u=\frac{\iota(R)}{\sqrt d}:1\longrightarrow\bar\beta.
\tag{5}
$$

Neither arrow in (5) is asserted to intertwine the full fermion algebra. They intertwine the whole current representation and its actual gauged source energy, by the closed-form cup theorem.

Their local UCP maps are

$$
\Phi(A)=v^*\beta(A)v,
\qquad
\widetilde\Phi(A)=u^*\bar\beta(A)u.
\tag{6}
$$

Reversing both alpha signs reverses the unitary monodromy in the cup calculation. The normalized partial trace therefore conjugates its character:

$$
\Phi(\psi_a)=r_{\lambda a}\psi_a,
\qquad
\widetilde\Phi(\psi_a)=\overline{r_{\lambda a}}\psi_a,
\qquad
r_{\lambda a}=\frac{S_{\lambda a}}{dS_{0a}}.
\tag{7}
$$

This follows by taking the inverse monodromy inside the same standard evaluation, rather than exchanging a cup column with its adjoint row. In particular the calibrated winding characters are opposite. The right fermion algebra is retained identically, so a centered physical mass test uses \(a=\mathrm{adj}\) and the two multipliers \(r\), \(\bar r\).

## The full conjugate cap

Alpha induction is a unitary tensor functor on each sign separately. Its inherited conjugate solutions are

$$
R_\rho=\iota(\bar R),\quad
\bar R_\rho=\iota(R),\qquad
R_\sigma=\iota(R),\quad
\bar R_\sigma=\iota(\bar R).
\tag{8}
$$

For \(\beta=\rho\sigma\), the standard full solution into \(\beta\bar\beta\) is

$$
\bar R_\beta=\rho(\bar R_\sigma)\bar R_\rho
\in\operatorname{Hom}(1,\beta\bar\beta).
\tag{9}
$$

Its norm squared is \(d_\beta=d^2\). By the current restriction in (4),

$$
\bar R_\beta
=\iota\bigl(\bar\lambda(\bar R)R\bigr).
\tag{10}
$$

All coupons in (1), (8), and (9) are even current morphisms in the spectator-stabilized construction and descend unchanged to the full graded fermion algebra. Possible q-type summands retain their full parity multiplicities; they do not add a sign to these even conjugate equations.

Let

$$
\Gamma=\beta\bar\beta,\qquad
z=\frac{\bar R_\beta}{d}
=\frac{\iota(\bar\lambda(\bar R)R)}d.
\tag{11}
$$

Unlike (5), \(z\) is a **full-field** isometry:

$$
\Gamma(A)z=zA,\qquad z^*z=I.
\tag{12}
$$

The normalization uses the statistical dimension \(d_\beta=d^2\), so the denominator in (11) is \(d\), not \(\sqrt d\).

## Exact overlap with the returning current cup

The actual sequential cup state \(\omega\Phi\widetilde\Phi\) has the \(\Gamma\)-source isometry

$$
W=\beta(u)v,\qquad
\Phi\widetilde\Phi(A)=W^*\Gamma(A)W.
\tag{13}
$$

The first operation carries center charge \(p(\lambda)\) and the second its negative. Equation (4), applied to the current coupon \(R\), gives

$$
W=\frac{\iota\bigl(\bar\lambda\lambda(R)R\bigr)}d.
\tag{14}
$$

Both (11) and (14) are maps from the tensor unit to the same current word \(\bar\lambda\lambda\bar\lambda\lambda\), but only (11) is a full-field identity junction. Their inner product is

$$
\begin{aligned}
z^*W
&=\frac1{d^2}\,
\iota\!\left(
R^*\bar\lambda(\bar R^*)\bar\lambda\lambda(R)R
\right)\\
&=\frac1{d^2}\,
\iota\!\left(R^*\bar\lambda(\bar R^*\lambda(R))R\right)\\
&=\frac1d I.
\end{aligned}
\tag{15}
$$

Only the snake equation (2) is used. No braiding exchange occurs in (15), so no monodromy or unexplained cup phase multiplies its right side. Changing the initial standard conjugate solutions consistently changes (11) and (14) together and preserves this overlap.

Set \(Q=zz^*\). Then

$$
QW=d^{-1}z,\qquad W^*QW=d^{-2}I.
\tag{16}
$$

For \(d>1\), define

$$
W_\perp=
\frac{W-d^{-1}z}{\sqrt{1-d^{-2}}}.
\tag{17}
$$

Equations (15)–(16) prove

$$
W_\perp^*W_\perp=I,\qquad
z^*W_\perp=0.
\tag{18}
$$

Both terms in the numerator of (17) intertwine the complete current generators, the associated electric connection and the common massless source Hamiltonian. Thus \(W_\perp\) does too. Both have zero total calibrated center shift, so the complementary isometry is neutral as well.

These are actual source isometries at each finite circumference, before any source reclosure or infinite-volume representation is chosen. Their source near-ground families are admissible under [source-mesoscopic-reclosure.md](source-mesoscopic-reclosure.md). The constant success probability \(1-d^{-2}\) causes no limiting conditioning loss.

## One-step cap action on the charged source

The second inverse-oriented cup is the actual current isometry

$$
J=\beta(u):\mathcal H_\beta\longrightarrow\mathcal H_\Gamma,
\qquad \Gamma=\beta\bar\beta,
\qquad W=Jv,
\tag{18a}
$$

with represented bundle maps understood. It intertwines the current Hamiltonians and carries the inverse calibrated charge. The same snake used in (15) gives the stronger rectangular identity

$$
\begin{aligned}
z^*J
&=\frac1{d\sqrt d}\,
\iota\!\left(R^*\bar\lambda(\bar R^*)\bar\lambda\lambda(R)\right)\\
&=\frac1{d\sqrt d}\,
\iota\!\left(R^*\bar\lambda(\bar R^*\lambda(R))\right)
=\frac1d\,v^*.
\end{aligned}
\tag{18b}
$$

Consequently

$$
\boxed{\qquad
QJ=\frac1d\,zv^*,
\qquad
\|QJw\|^2=d^{-2}\|v^*w\|^2.
\qquad}
\tag{18c}
$$

In particular, every first-source vector \(w\) with \(v^*w=0\) returns entirely into \(1-Q\). The probability of the full identity-cap outcome on its normalized returned state is exactly zero. This statement concerns the one-step map from \(\beta\) into \(\beta\bar\beta\); no exchange with the differently ordered source \(\bar\beta\beta\) is made.

The result survives the actual source energy windows. If \(P_1,P_\beta,P_\Gamma\) are spectral projections onto one common absolute-energy window, then

$$
P_\beta v=vP_1,\qquad
P_\Gamma J=JP_\beta,\qquad
P_\Gamma z=zP_1,\qquad [P_\Gamma,Q]=0.
\tag{18d}
$$

For a bounded centered mass test with the established cup compression, write its window compressions as \(A_1\) and \(A_\beta\). Thus \(v^*A_\beta v=rA_1\). If \(P_1\xi=\xi\) and \(A_1\xi=b\xi\), its charged mass-leakage direction

$$
w=(A_\beta-rb)v\xi
\tag{18e}
$$

satisfies \(P_\beta w=w\) and \(v^*w=r(A_1-b)\xi=0\). Equations (18c)–(18d) therefore give \(QJw=0\) exactly, including after the low-energy projection. More generally,

$$
\boxed{\qquad
\|QJ(A_\beta-rb)v\xi\|^2
=\frac{|r|^2}{d^2}\|(A_1-b)\xi\|^2.
\qquad}
\tag{18f}
$$

This formula separates an input stationarity residual from actual charged leakage. In an admitted limiting mass-response space, neutral minimality gives \(A_1\xi=\beta_0\xi\), so (18e) with \(b=\beta_0\) has exactly zero cap success. At finite circumference one instead uses the actual compressed eigenvalue \(b\), or retains the explicit residual in (18f). No exact finite-circle ground derivative is identified with \(\beta_0\).

## Exact CP splitting and mass margin

The projection \(Q\) commutes with the entire represented full-field algebra by (12). Therefore the decomposition

$$
W=d^{-1}z+\sqrt{1-d^{-2}}\,W_\perp
\tag{19}
$$

has no cross term for any represented local observable. It gives the exact UCP identity

$$
\boxed{\quad
\Phi\widetilde\Phi
=d^{-2}\operatorname{id}
+(1-d^{-2})\Psi_\perp,
\qquad
\Psi_\perp(A)=W_\perp^*\Gamma(A)W_\perp.
\quad}
\tag{20}
$$

The operation \(\Psi_\perp\) fixes the currents and retains the actual neutral winding character. For the centered mass primary, equations (7) and (20) give its multiplier

$$
\boxed{\qquad
r_\perp=\frac{|r|^2-d^{-2}}{1-d^{-2}}.
\qquad}
\tag{21}
$$

This is an actual complementary-source compression. It does not identify the full complementary source object with a single mixed cup labelled by a fusion summand. The full-object fusion mismatch recorded in physical-junction-module.md remains relevant.

Suppose an admitted ordinary neutral near-ground family has limiting centered mass response \(\beta_0=-A\), \(A>0\), and realizes the neutral minimum. The returning source and its two orthogonal branches have means

$$
\mu_{\rm ret}=-|r|^2A,\qquad
\mu_{\rm id}=-A,\qquad
\mu_\perp=-r_\perp A.
\tag{22}
$$

The source theorem and mesoscopic reclosure transfer these separately smeared mass identities to the fixed-band averaged response and then to its established source limit. In particular,

$$
\boxed{\qquad
\mu_\perp-\beta_0
=\frac{A(1-|r|^2)}{1-d^{-2}}.
\qquad}
\tag{23}
$$

For \(|r|<1\) this margin is strictly positive. Neutral minimality therefore allows mass improvement within the complementary branch; it does not make that branch stationary at the original minimum. The identity branch is exactly minimal, but its full-field projection has identically zero off-diagonal mass coupling to the complement.

At \(d=1\), the overlap in (15) is one and \(W=z\), so no complementary branch exists. When \(|r|=1\), the cup sends a normalized primary unitary to a unitary; the multiplicative-domain identity already eliminates that primary's cup leakage. These exceptional zero-margin cases do not supply a new argument for the noninvertible mass channel.

## Spectral and return boundary

The full source junction theorem gives

$$
H_\Gamma z=zH_1,\qquad [Q,H_\Gamma]=0.
\tag{24}
$$

Thus for any common absolute-energy window \(\Delta\),

$$
P_\Gamma(\Delta)z=zP_1(\Delta),\qquad
(1-Q)P_\Gamma(\Delta)M_QP_\Gamma(\Delta)zP_1(\Delta)=0,
\tag{25}
$$

where \(M_Q\) is any bounded physical mass-band integral with its puncture-avoiding localization retained. Its gauge and current transports are intertwined by the same parallel full-field junction. No finite-circle mass derivative or exact-ground/bulk exchange is used.

The same reduction holds for the complete identity-isotypic block, including every retained parity copy, because the mass insertion is even. Full-field junctions and represented local observables preserve that block. Consequently replacing the standard cap by another full identity channel or a coherent combination of such channels cannot create the missing cross term.

A return that does not reduce the full mass insertion would have to use a genuinely different current-only or source-changing operation, with its actual energy, center, success probability and normalized neutral response controlled. The inverse-oriented mixed cup is one such operation, and equations (20)–(23) show its precise response margin. Establishing that some different admissible return attains the neutral minimum while retaining the charged leakage would be new dynamical information; full duality, source admissibility and neutral stationarity do not establish it.
