# A center-invariant saturated CAR support at SU(2)

Date: 2026-10-29. Status: an explicit finite-grade support satisfies every fermion compression equation, Cartan neutrality, and the actual current-center spectral-flow condition. A symmetric interior holonomy section turns it into a positive scalar-current physical form-core vector with exactly zero mass Gram at every band. This rules out a purely algebraic or center-index obstruction to saturation. A complementary exact inequality shows that an exact code with bounded radial form must have definite covariant-supercurrent leakage. The construction has finite energy at each circumference but is not shown to have vanishing excess energy density; the bulk nonvanishing problem remains quantitative.

## Ramond and center convention

Use the SU(2) current module $V_\rho$ and the normalized real Ramond modes of [mass-saturation.md](mass-saturation.md),

$$
\{F_n^a,F_m^b\}=\delta^{ab}\delta_{n,-m},
\qquad (F_n^a)^\dagger=F_{-n}^a.
\tag{1}
$$

Let $\Omega$ be the grade-zero spin-up vector. In the convention of [root-coercivity.md](root-coercivity.md),

$$
L_0\Omega=\frac3{16}\Omega,
\qquad J_0^3\Omega=\frac12\Omega,
\qquad F_0^3\Omega=\frac1{\sqrt2}\Omega,
\qquad F_n^a\Omega=0\quad(n>0).
\tag{2}
$$

The current-center implementer $S$ combines the charged spectral flow with Weyl reflection and has

$$
SF_n^3S^\dagger=F_n^3,
\qquad SJ_0^3S^\dagger=1-J_0^3,
\qquad SL_0S^\dagger=L_0-J_0^3+\frac12.
\tag{3}
$$

The unique free current ground at the center-fixed holonomy is $\Omega$, so its phase may be calibrated as $S\Omega=\Omega$. The projection construction below is independent of that phase. These are the inherited center conventions of [ramond-current-factor.md](ramond-current-factor.md), not an additional internal $\mathbb Z_2$ symmetry.

## A grade-three code

Define two neutral-oscillator states

$$
u=F_{-3}^3\Omega,
\qquad v=F_{-1}^3F_{-2}^3\Omega.
\tag{4}
$$

The CAR make them normalized and orthogonal. They have the same affine grade and Cartan charge,

$$
L_0u=(3+3/16)u,
\qquad L_0v=(3+3/16)v,
\qquad J_0^3u=\frac12u,
\qquad J_0^3v=\frac12v.
\tag{5}
$$

Equation (3) also gives $Su=u$ and $Sv=v$. The real zero mode anticommutes with each nonzero fermion mode. Therefore

$$
F_0^3u=-\frac1{\sqrt2}u,
\qquad F_0^3v=\frac1{\sqrt2}v.
\tag{6}
$$

Set

$$
\psi=\frac{u+v}{\sqrt2},
\qquad E=|\psi\rangle\langle\psi|.
\tag{7}
$$

For every nonzero $n$, the relation $[L_0,F_n^a]=-nF_n^a$ and the definite grade of $\psi$ give $\langle\psi,F_n^a\psi\rangle=0$. The root zero modes change Cartan charge and therefore have zero expectation as well. Equation (6) cancels the remaining neutral zero mode. Thus

$$
\boxed{\quad
EF_n^aE=0\quad\text{for all }n\in\mathbb Z,\ a=1,2,3.
\quad}
\tag{8}
$$

At the same time,

$$
\boxed{\quad
[E,L_0]=[E,J_0^3]=0,
\qquad SES^\dagger=E.
\quad}
\tag{9}
$$

The grade equality in (5) is useful: the example is already invariant under the chiral free evolution, in addition to its Cartan and center covariance. It does not use the center-odd sign of $Q_z=G_0-zF_0^3$ or identify its two spectral supports.

This is precisely a compression code. The excursions through $I-E$ remain nonzero. For example, (6) gives

$$
F_0^3\psi=\frac{-u+v}{2},
\qquad \|F_0^3\psi\|^2=\frac12,
\qquad EF_0^3\psi=0.
\tag{10}
$$

The CAR are therefore satisfied without making any fermion annihilate the code vector.

## A physical neutral scalar-current section

Use the holonomy coordinate $z\in(0,1)$, with center pullback $z\mapsto1-z$ and Haar density $J(z)=\sin^2(\pi z)$ up to the fixed measure normalization. Choose a real nonnegative function

$$
f\in C_c^\infty(0,1),
\qquad f(1-z)=f(z),
\qquad \int_0^1J(z)f(z)^2\,dz=1.
\tag{11}
$$

Define the scalar-current amplitude

$$
X(z)=f(z)E.
\tag{12}
$$

It is positive and has Hilbert–Schmidt norm one. Equation (9) gives residual Cartan neutrality and the genuine neutral current-center condition,

$$
[J_0^3,X(z)]=0,
\qquad SX(1-z)S^\dagger=X(z).
\tag{13}
$$

Its finite affine grade and compact regular-interior support place it in the physical form core described in current-cone.md and ramond-current-factor.md. The inherited Weyl and periodic-gauge extensions are made from that interior section; it vanishes in a neighborhood of each wall, so no new boundary condition is imposed. Tensoring (12) with the Clifford identity gives the scalar neutral amplitude selected by the exact SU(2) reduction in mass-saturation.md.

For any nonnegative covariant physical-band weights $\eta_{Q,n,a}(z)$, define its current Gram by

$$
\mathcal G_Q(X)=\int_0^1J(z)\,dz
\sum_{n,a}\eta_{Q,n,a}(z)
\left\|X(z)^{1/2}F_n^aX(z)^{1/2}\right\|_2^2.
\tag{14}
$$

Since $X^{1/2}=\sqrt f E$, equation (8) implies

$$
\boxed{\quad \mathcal G_Q(X)=0\quad\text{for every physical band }Q.\quad}
\tag{15}
$$

In the scalar-free source convention, the mass expectation is a fixed negative multiple of this Gram and is therefore zero. A common scalar response convention is separate and cancels in sector differences.

There is no discrete support obstruction hidden at the cancellation point. The center-invariant family

$$
\psi_\theta=\cos\theta\,u+\sin\theta\,v,
\qquad X_\theta=f|\psi_\theta\rangle\langle\psi_\theta|
$$

stays in the same physical core. Its only nonzero single-fermion expectation is

$$
\langle\psi_\theta,F_0^3\psi_\theta\rangle
=-\frac{\cos(2\theta)}{\sqrt2}.
$$

For a band whose Cartan zero-mode weight is one, this gives

$$
\mathcal G_Q(X_\theta)=\frac12\cos^2(2\theta).
\tag{16}
$$

The Gram reaches zero continuously at $\theta=\pi/4$ while the grade, Cartan charge, center character and radial support remain fixed.

## An energy comparison that keeps the scalar convention

Let $E_\Omega=|\Omega\rangle\langle\Omega|$ and compare (12) with the same-bump trial $X_\Omega=fE_\Omega$. This comparison is finite and independent of the common scalar subtraction.

For a rank-one projector $E_\chi$ and a current mode $J$, the paired current form obeys

$$
\frac12\left(\|[J,E_\chi]\|_2^2+
\|[J^\dagger,E_\chi]\|_2^2\right)
=\langle\chi,(J^\dagger J+JJ^\dagger)\chi\rangle
-2|\langle\chi,J\chi\rangle|^2.
\tag{17}
$$

For Fourier index $n>3$, $J_n^a$ annihilates both $\psi$ and $\Omega$. Their expectations of $J_n^a$ vanish. The right side of (17) is then the current commutator expectation, determined by the common affine level and their identical zero-current expectations. Hence every current pair with $|n|>3$ contributes exactly the same amount in the two states, including its actual holonomy-dependent coefficient. These tails cancel before any ultraviolet subtraction is performed.

The rotor contributions are identical because both projectors are constant in $z$ and have Hilbert–Schmidt norm one. The holonomy coupling, which depends on the Cartan charge, agrees as well. The free anticommutator form adds exactly $2(2\pi/L)\cdot3=12\pi/L$. Only finitely many current pairs, with $|n|\leq3$ including root zero modes, remain. Their covariant inverse-square coefficients are bounded on the support of $f$. Consequently

$$
\boxed{\quad
q_{L,0}[X]-q_{L,0}[X_\Omega]
=\frac{12\pi}{L}+c_f g^2L,
\qquad |c_f|<\infty.
\quad}
\tag{18}
$$

The constant is the finite weighted current-form difference; no sign is asserted. All common scalar terms cancel from (18).

Equation (18) is not a bound on $q_{L,0}[X]-E_*(L)$. In particular, the fixed-grade reference $X_\Omega$ need not have bounded energy density in the physical local subtraction: an $L\log(gL)$ vacuum term may survive relative to an extensive reference. Finite form energy at each $L$, or the finite comparison (18), therefore supplies no tangent sequence.

The subsequent [current-occupation estimate](current-occupation.md), equation (12), sharpens this limitation: every bounded-grade family of this kind has $(q_{L,0}[X]-E_*(L))/(g^2L)\geq c\log(gL)-C$. The explicit code above therefore has diverging excess density. Its role is to refute a purely support-theoretic obstruction, not to approximate a bulk ground state.

## Covariant-supercurrent leakage

There is nevertheless a precise obstruction to an exact code whose support also reduces the covariant supercurrent. Use the identities of [covariant-supercurrent.md](covariant-supercurrent.md),

$$
Q_z=G_0-zF_0^3,
\qquad \{Q_z,F_0^3\}=J_0^3-z,
\qquad (F_0^3)^2=\frac12 I.
\tag{19}
$$

Let $X\geq0$ commute with $J_0^3$ and write $X_m$ for its charge-$m$ block. The allowed charges lie in $\frac12+\mathbb Z$. Assume the one-chiral $Q_z^2$ form is finite, so $Q_zX$ and $XQ_z$ are Hilbert–Schmidt. In one charge block, put

$$
n_m=\operatorname{Tr}X_m^2,
\quad g_{F,m}=\operatorname{Tr}(X_mF_0^3X_mF_0^3),
\quad g_{Q,m}=\operatorname{Tr}(X_mQ_zX_mQ_z),
\quad d_{Q,m}=\|[Q_z,X_m]\|_2^2.
\tag{20}
$$

All quantities are nonnegative, and $0\leq g_{F,m}\leq n_m/2$. Direct expansion gives

$$
\operatorname{Tr}X_m^2\{Q_z,F_0^3\}
=2\operatorname{Tr}(X_mQ_zX_mF_0^3)
+\operatorname{Tr}[X_m,Q_z][F_0^3,X_m].
$$

Cauchy–Schwarz and $\|[F_0^3,X_m]\|_2^2=n_m-2g_{F,m}$ therefore imply the approximate Gram/leakage inequality

$$
\boxed{\quad
|m-z|n_m
\leq2\sqrt{g_{Q,m}g_{F,m}}
+\sqrt{d_{Q,m}(n_m-2g_{F,m})}.
\quad}
\tag{21}
$$

This is first an identity and inequality on a finite core. The stated one-chiral form condition permits Hilbert–Schmidt closure; in particular $g_{Q,m}\leq\operatorname{Tr}(X_m^2Q_z^2)$. No assumption that the support projection preserves the operator domain of $Q_z$ is needed.

For an exact support code, $EF_0^3E=0$ implies $g_{F,m}=0$. Equation (21) then gives $d_{Q,m}\geq(m-z)^2n_m$. Summing over charge blocks and using $z\in[0,1]$ yields

$$
\boxed{\quad
\|[Q_z,X]\|_2^2
\geq\operatorname{Tr}\bigl[X^2(J_0^3-z)^2\bigr]
\geq(z-\tfrac12)^2\|X\|_2^2.
\quad}
\tag{22}
$$

The leakage may also be read directly from the support decomposition. If $X=EXE$ and $EF_0^3E=0$, then $F_0^3X$ lies in $E^\perp$ and has norm $\|X\|_2/\sqrt2$. Taking the trace of (19) against $X_m^2$ forces
$\|(I-E)Q_zX_m\|_2^2\geq(m-z)^2\|X_m\|_2^2/2$; the two off-diagonal commutator blocks give (22). Thus an exact code cannot avoid the anticommutator identity by silently discarding its complementary support.

There is an integrated tradeoff with the radial form. Normalize $\int_0^1\sin^2(\pi z)\|X(z)\|_2^2dz=1$ and set

$$
\mathcal R=\int_0^1\sin^2(\pi z)\|X'(z)\|_2^2dz,
\qquad
\mathcal K^2=\int_0^1\sin^2(\pi z)\|[Q_z,X(z)]\|_2^2dz.
$$

The inherited radial domain gives $U(z)=\sin(\pi z)X(z)\in H_0^1(0,1;\mathrm{HS})$ and
$\int\|U'\|_2^2=\mathcal R+\pi^2$. Integration by parts yields

$$
1=-2\operatorname{Re}\int_0^1
(z-\tfrac12)\langle U,U'\rangle\,dz
\leq2\left[\int_0^1(z-\tfrac12)^2\|U\|_2^2dz\right]^{1/2}
(\mathcal R+\pi^2)^{1/2}.
$$

Combining this with (22) proves

$$
\boxed{\quad (\mathcal R+\pi^2)\mathcal K^2\geq\frac14.\quad}
\tag{23}
$$

In particular, no nonzero normalized inherited-domain exact code can commute with $Q_z$ almost everywhere. Localizing near the center-fixed holonomy suppresses the pointwise lower bound in (22) only by increasing the radial form. The grade-three code is compatible with (23) because it allows supercurrent leakage.

Equation (23) is not an interacting excess-energy estimate. No established bound makes $\mathcal K^2$ small on the tangent class. Furthermore, vanishing *band-Gram density* does not imply the exact zero-mode premise of (22): the norm of $F_0^3$ is bounded, so its Gram divided by $L$ vanishes even when that Gram is nonzero. Equation (21) retains the required error term, whose $g_{Q,m}$ factor needs additional energy control. These distinctions prevent a support-level uncertainty relation from being mistaken for bulk nonvanishing.

## Consequence for the proposed support route

Center spectral flow does not prohibit a positive scalar-current support with exact vanishing of every fermion compression. This remains false even after imposing Cartan neutrality, a fixed affine grade, free-evolution invariance, symmetric regular holonomy support and the inherited physical domain. The fact that the particular sign-of-supercurrent code has its two supports exchanged by the center is a property of that code, not an obstruction for all saturated supports.

Any successful nonvanishing argument must use the full energy-density constraint quantitatively. The remaining target may be expressed, for at least one fixed physical band, as exclusion of normalized positive center-neutral sequences obeying both

$$
\frac{q_{L,0}[X_L]-E_*(L)}L\longrightarrow0,
\qquad
\frac{\mathcal G_Q(X_L)}L\longrightarrow0.
\tag{24}
$$

A lower bound involving the complete root-current and radial cost relative to the actual ground could achieve this. A support-index argument based on center covariance alone, or a volume-independent consequence of finite-circle faithfulness, cannot. The construction above neither proves that (19) occurs nor provides a counterexample to the proposed bulk sine law.
