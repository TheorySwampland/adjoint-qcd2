# Polar current control and bounded words

Status: an exact operator comparison and an all-rank affine obstruction to extending linear current polar control automatically to bounded current words. The obstruction is realized by finite-energy vectors of the actual Ramond current module, but those vectors are not asserted to be tangent. Thus it does not refute equality of fixed-algebra restrictions on the tangent class; it isolates the additional support and modular information that such a theorem would need.

## The state comparison

Use the physical operator-amplitude realization from [tangent-cone.md](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md), including the normalized Clifford trace. Write

$$
Z=UP,\qquad P=|Z|,\qquad R=|Z^*|.
$$

For a left operator $a$ and a right multiplication operator $b$, at a fixed holonomy,

$$
\omega_Z(L_aR_b)=\operatorname{Tr}_\tau(PU^*aUPb),
\qquad
\omega_P(L_aR_b)=\operatorname{Tr}_\tau(PaPb).
\tag{1}
$$

Consequently, with

$$
D_P(a)=P^{1/2}(a-U^*aU)P^{1/2},
\tag{2}
$$

one has

$$
\omega_Z(L_aR_b)-\omega_P(L_aR_b)
=-\operatorname{Tr}_\tau
\left[D_P(a)P^{1/2}bP^{1/2}\right].
\tag{3}
$$

For bounded $b$ and normalized $P$,

$$
\boxed{\quad
|\omega_Z(L_aR_b)-\omega_P(L_aR_b)|
\leq\|b\|\,\|D_P(a)\|_2.
\quad}
\tag{4}
$$

This uses the Schatten estimate
$\|P^{1/2}bP^{1/2}\|_2\leq\|b\|\|P\|_2$.
The same formula integrates over holonomy by Cauchy–Schwarz, and permits a bounded holonomy-dependent $b$ with a uniform norm bound.

The exact one-sided marginal equality is worth retaining:

$$
\omega_Z(R_b)=\omega_P(R_b),\qquad
\omega_Z(L_a)=\omega_R(L_a).
\tag{5}
$$

It does not give $\omega_Z(L_a)=\omega_P(L_a)$. On the parity-even physical algebra, even right-fermion products have the right-multiplication form used in (5); the right-odd one-point functions vanish in parity-even states.

The polar energy identity controls $\|D_P(J)\|_2^2$ for the actual linear current generators, with their covariant Coulomb weights. The translated-packet coefficient argument in [current-ground-restriction.md](current-ground-restriction.md) applies to this positive quadratic form in $J$ as well. Thus a translation-invariant tangent family controls (4) when $a$ is one fixed current packet. The question is extension to bounded products and spectral functions of those generators.

## The exact two-word remainder

Let $e=U^*U$ be the support of $P$, and let $f=UU^*$ be the support of $R$. On $e\mathcal H$ set

$$
a_e=eae,\qquad a'=U^*aU,
$$

and use the same notation for $b$. Direct multiplication gives

$$
\begin{split}
eab e-U^*abU
={}&(a_e-a')b_e+a'(b_e-b')\\
&+ea(1-e)be-U^*a(1-f)bU.
\end{split}
\tag{6}
$$

The last line is an exterior-return difference. It remains even if the two compressed linear actions agree exactly. Therefore equality of all compressed current generators does not make the compression a representation of their algebra unless the support subspaces reduce those generators, or the exterior-return terms have been separately identified.

For a quantitative formula, on spectral subspaces where the indicated inverse is defined,

$$
\begin{split}
D_P(ab)
={}&D_P(a)\,P^{-1/2}b_eP^{1/2}\\
&+P^{1/2}a'P^{-1/2}\,D_P(b)\\
&+P^{1/2}\!\left[ea(1-e)be-U^*a(1-f)bU\right]P^{1/2}.
\end{split}
\tag{7}
$$

If $P$ is faithful and $U$ unitary, the last line vanishes, but the first two terms still contain the modular multipliers $P^{-1/2}bP^{1/2}$ and $P^{1/2}U^*aUP^{-1/2}$. The known finite-circle faithfulness does not bound these operators uniformly in circumference.

On a spectral window $P\geq\epsilon I$, ordinary bounded-operator estimates turn (7) into a product bound with constants proportional to $\epsilon^{-1/2}$. Removing that window requires control of its state-dependent tail. The accepted inverse affine-grade moment is not a bound on inverse eigenvalues of $P$, and does not supply this step.

The same issue appears when exponentiating a Hermitian current. Even in the full-support unitary case, Duhamel's formula inserts state-dependent modular conjugations on both sides of $D_P(J)$. Small $\|D_P(J)\|_2$ alone gives no bound for $D_P(e^{itJ})$ unless those conjugations or the corresponding support-return terms are controlled.

## An affine obstruction at every rank

The support term in (6) is not merely a possibility in arbitrary matrix models. It occurs in the actual integrable Ramond module $V_\rho$ at every $N\geq2$.

Choose a normalized affine highest vector $v$ of finite highest weight $\rho$, a unit Cartan direction $H$, and an integer $n>0$. With

$$
[J_n^H,J_{-n}^H]=\kappa nI,\qquad \kappa=N/2,
$$

put

$$
u=(\kappa n)^{-1/2}J_{-n}^H v .
\tag{8}
$$

The vectors $u,v$ are orthonormal, have the same Cartan weight, and have different affine grades. Every nonzero current mode changes the grade. A zero Cartan mode has the same eigenvalue on the two vectors, and a zero root mode changes their weight. Hence

$$
\langle u,J_m^A u\rangle
=\langle v,J_m^A v\rangle
\qquad\text{for every }m,A.
\tag{9}
$$

For the rank-one amplitude

$$
Z=|u\rangle\langle v|,
\qquad
P=|v\rangle\langle v|,
\qquad
R=|u\rangle\langle u|,
\tag{10}
$$

equation (9) gives

$$
D_P(J_m^A)=0
\quad\text{for every linear current generator}.
\tag{11}
$$

Nevertheless a bounded smooth current observable distinguishes the two left marginals. Let $f$ be a real smooth profile supported in a proper interval, with zero mean and Fourier coefficient $f_n\neq0$. Define the positive local current form

$$
B_f=\sum_A J^A(f)^2.
\tag{12}
$$

The cache's accepted local current-variance theorem places (12) on a genuine local stress form domain. For any affine-grade eigenvector $\xi$, the paired Fourier expansion gives

$$
\langle \xi,B_f\xi\rangle
=\sum_{m>0}|f_m|^2
\left[2\sum_A\|J_m^A\xi\|^2
+\kappa m(N^2-1)\|\xi\|^2\right].
\tag{13}
$$

There is no zero-mode term because $f_0=0$. Every positive current annihilates $v$. At mode $n$, the $H$ component of $J_nu$ is $\sqrt{\kappa n}\,v$. Thus

$$
\boxed{\quad
\langle u,B_fu\rangle-\langle v,B_fv\rangle
=2\sum_{m>0}|f_m|^2\sum_A\|J_m^Au\|^2
\geq2\kappa n|f_n|^2>0.
\quad}
\tag{14}
$$

The bounded functions

$$
B_{f,M}=M B_f(M+B_f)^{-1}
\tag{15}
$$

increase to $B_f$. Since both expectations in (14) are finite, (15) still distinguishes $u$ and $v$ for sufficiently large finite $M$. It belongs to the local current algebra and is fixed by every matter cup.

A related exact formula is available for one Cartan Weyl operator. In the Heisenberg factor of $V_\rho$,

$$
\langle u,e^{isJ^H(f)}u\rangle
=\left(1-s^2\kappa n|f_n|^2\right)
\langle v,e^{isJ^H(f)}v\rangle.
\tag{16}
$$

The vacuum factor is a nonzero Gaussian characteristic function. Hence vanishing of (11) does not even imply equality on bounded exponentials of a single smooth current.

Equations (8)–(16) are one uniform affine construction, not a fixed-small-rank calculation. The color-contracted version (12) can be Wilson-anchored. On a regular holonomy patch its covariant form varies continuously, so the strict distinction persists on a sufficiently small patch. Multiplying (10) by a nonnegative smooth scalar supported there preserves Cartan neutrality, because the two vectors have equal weight. Gauge and center images of disjoint patches give the usual physical section extension; the polar phase is constant on each patch and the radial polar defect is zero. This realizes the same obstruction in finite-energy physical current sections.

No tangent claim is made for these sections. In particular, pure one-grade current supports are subject to the inherited current-occupation and current-coherence penalties. Their role is to disprove the proposed *automatic inference* from vanishing linear polar defects to equality on the fixed current algebra; they do not refute a result that would use the full tangent dynamics to rule out such supports.

## What local ground stationarity adds

A bounded local physical current operation can be applied to a tangent family at an $O(1)$ total energy cost. That fact alone does not promote (11) to a word theorem. The energy-density argument controls the spatial average of the polar defect of the modified family. A modification placed at one fixed packet can retain an $O(1)$ defect there while its contribution divided by the circumference vanishes.

Applying the modification at a positive density of packets would address the local word, but the presently available local energy estimate then has an extensive cost. Its output is not automatically tangent. Ground stationarity forbids local energy extraction; it does not make every local current operation energy preserving.

Therefore no iteration of the known local-operation bound has removed the exterior returns in (6), or bounded the modular multipliers in (7), on the full tangent class. An actual uniform estimate of that kind would be new dynamical input.

## Consequence for the Haar-fixed restriction

The physical Haar range contains more than linear current observables. It includes bounded current functions and their products with the unchanged right algebra, and its flux-twisted part also contains the actual gauge/current transports. Equations (3)–(4) reduce the left-current part of the desired state equality to weighted polar control of those bounded elements.

The available energy identity proves that control only for the linear current directions, with their physical packet weights. Equations (6)–(16) show the precise missing step for current words. The holonomy-transport part is separate and is treated in [polar-transport.md](polar-transport.md).

Thus the equality $\omega_Z\widehat{\mathscr E}=\omega_P\widehat{\mathscr E}$ has not been established from the polar energy density alone. The exact right-marginal equality in (5) and the packet-level mixed estimate (4) should be retained. Extending them to the entire physical Haar-fixed algebra requires a tangent-specific support-return or modular estimate, rather than a replacement of approximate weighted current compression by an exact algebra intertwiner.
