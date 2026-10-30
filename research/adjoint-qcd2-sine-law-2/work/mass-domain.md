# Analytic mass coordinates at fixed circumference

Date: 2026-10-29. Status: a fixed-circle form-domain construction extending the candidate continuum argument through $m=0$, with a finite renormalized one-sided response formula. The result uses the same finite-CAR convergence and hard-tail estimates as [continuum-limit.md](continuum-limit.md); that imported proof chain remains subject to later independent review. No estimate uniform in circumference, thermodynamic derivative, nonzero slope, or infrared matching is asserted.

## Fixed-circle result

Fix $N\ge2$, $L,g>0$. After a common scalar subtraction and a mass-dependent unitary choice of coordinates, the continuum Hamiltonians near $m=0$ admit a common closed form domain and form a self-adjoint analytic family of type (B). The center projectors are independent of $m$ in these coordinates. There is an interval $|m|<\varepsilon_{N,L,g}$ on which each sector has compact resolvent.

Let $e_k(m)$ denote its renormalized sector ground energy, and $P_k^{\mathrm{gs}}$ the finite-rank ground projection at $m=0$. The ground energy is locally the minimum of finitely many analytic eigenvalue branches. In particular, its two one-sided derivatives exist and are finite. If $\mathfrak v$ is the derivative form constructed below, then

$$
\partial_{m+}e_k(0)
=\lambda_{\min}\!\left(\mathfrak v\big|_{\operatorname{ran}P_k^{\mathrm{gs}}}\right),
\qquad
\partial_{m-}e_k(0)
=\lambda_{\max}\!\left(\mathfrak v\big|_{\operatorname{ran}P_k^{\mathrm{gs}}}\right).
\tag{1}
$$

The restrictions in (1) are ordinary finite Hermitian matrices obtained by evaluating the form on an orthonormal ground basis. Since the scalar subtraction is the same in every sector,

$$
\partial_{m+}D_{N,k}(L;0,g)
=\lambda_{\min}(\mathfrak v|_{P_k^{\mathrm{gs}}})
-\lambda_{\min}(\mathfrak v|_{P_0^{\mathrm{gs}}}).
\tag{2}
$$

Here $D(L;0,g)$ is the continuous massless extension obtained by the construction. For $m>0$ it agrees with the fixed-circle limit already considered in the input. Neither its massless value nor its derivative is claimed to vanish or to have a prescribed sign.

The essential point is the common domain **after high-mode conjugation**. The bare affine expression $H(0)+mV$ on the massless energy-form domain is not used.

## Why the bare domain fails

For physical momentum $q$, the free two-component symbol can be put in the form

$$
h(q,m)=q\sigma_3+m\sigma_1
\tag{3}
$$

by a fixed phase convention. Conjugate momentum/color blocks are paired with the Majorana reality structure; (3) does not introduce an extra Dirac species. The massive-to-massless mixing angle is $m/(2q)+O(q^{-3})$. Consequently its off-diagonal square is summable,

$$
\sum_q\frac{m^2}{q^2}<\infty,
$$

so the two Fock representations are unitarily equivalent at fixed $L$. But the excitation energy of one vacuum relative to the other contains

$$
\sum_q |q|\frac{m^2}{q^2},
$$

which diverges logarithmically. Hilbert-space implementability therefore does not make the bare mass operator a relatively bounded quadratic form on the massless energy domain. Nor does it imply that the implementing unitary preserves that domain.

## High-mode coordinate

Choose a physical momentum scale $Q>0$ and a smooth even function $\chi$ with

$$
\chi(q)=0\quad(|q|\le Q),\qquad
\chi(q)=1\quad(|q|\ge2Q).
$$

For $|m|<Q/2$, define

$$
\theta_m(q)=\frac{\chi(q)}2\arctan\frac mq,
\qquad
U_m(q)=\exp[-i\sigma_2\theta_m(q)],
\tag{4}
$$

with $\theta_m=0$ in the low region. At high momentum this diagonalizes (3); in the transition band it is merely a bounded finite-mode change of coordinates. All modes that can cross zero as the holonomy varies remain in a fixed finite-dimensional CAR space. They are not assigned their instantaneous positive-energy vacuum.

For a Cartan holonomy $h$, put $q=(2\pi n+\lambda(h))/L$. The compact alcove gives bounded shifts of the integer labels. Uniformly in that alcove and on every smaller complex disk $|m|\le r<Q/2$,

$$
U_m-1\in\mathcal S_2,
\qquad
\partial_h\log U_m\in\mathcal S_1,
\tag{5}
$$

and both maps are holomorphic in $m$ in the indicated norms. Indeed, their high-mode coefficients are respectively $O(m/q)$ and $O(m/(Lq^2))$. All mass derivatives satisfy the corresponding summable estimates by Cauchy's formula. The finitely many transition modes cause no singularity.

The finite staggered version uses the exact symbol

$$
h_a(q,m)=a^{-1}\sin(aq)\sigma_3+m\cos(aq)\sigma_1
$$

and the angle $\chi(q)\arctan[ma\cot(aq)]/2$ on the centered band, with its inherited Bloch transition. Since $|a\cot(aq)|\le1/|q|$ on the principal half-band, the same analytic disk and high-mode bounds work uniformly for sufficiently small $a$. At the band boundary the angle tends to zero; the covariant Bloch gluing is retained. This supplies the uniform version of (5) needed in the cutoff comparison.

The Fock implementer $\widehat U_m$ exists for real $m$ by the Hilbert–Schmidt condition. It need not be operator-norm analytic in $m$: its mass generator has coefficients $O(1/q)$ and is generally unbounded. Analyticity below concerns the conjugated forms and their coefficient operators, not an operator-norm power series for $\widehat U_m$.

## Fixed global transition

Choose a fixed reference polarization $P_*$ as follows. Outside a finite mode set it is the massless chiral polarization. In the finite low block choose any Majorana-compatible polarization in the real $\sigma_1$–$\sigma_3$ plane. A $\sigma_1$ choice is allowed for zero modes; forcing a chiral polarization there is unnecessary.

The mass-independent affine-Weyl and center transitions can be inherited once from the calibrated positive-mass construction by a Hilbert-space Bogoliubov change to $P_*$. No energy-domain equivalence is needed for this initial coordinate choice. In the resulting reference Fock bundle, these transitions shift or permute momentum and color and act identically on the spin index. The difference between the transported and original $P_*$ is finite rank, because their high-momentum chiral signs agree.

The generator in (4) lies in the $-i\sigma_2$ direction. Therefore the normal-ordering scalar in its conjugation by a transition $S$ is zero:

$$
\operatorname{Tr}\big[(SP_*S^{-1}-P_*)\log U_m\big]=0.
\tag{6}
$$

Every spin block of the first factor lies in the $\sigma_1$–$\sigma_3$ plane. This also controls the finite low-block contribution. Thus the Fock lift of (4) intertwines the inherited transitions without a new mass-dependent phase. Their calibrated center character and group relations remain fixed. The resulting sector is exactly the revised $k$, not a new label assigned to a massless vacuum.

The residual Cartan Gauss constraint is unchanged: the rotation preserves the vector Cartan charge. Hence the Hilbert space, center projectors and constraint subspace can all be held fixed while $m$ varies.

## Soft charge and common wall domain

Let $D_h$ denote the scalar covariant momentum operator, and let $A_s$ be the one-particle root charge shifting its momentum by $s(h)/L$, where $s(h)=2\pi n+\alpha(h)$. Then

$$
[D_h,A_s]=\frac{s(h)}L A_s.
\tag{7}
$$

Functional calculus gives

$$
U_m(D_h)^{-1}A_sU_m(D_h)-A_s
=A_s\big[U_m(D_h+s/L)^{-1}U_m(D_h)-1\big].
\tag{8}
$$

At a wall where $s(h)=0$, the bracket is exactly zero. More strongly, dividing it by $s(h)$ gives an integral of a momentum derivative of $U_m$, divided by $L$. The derivative coefficients are $O(m/q^2)$, so their absolute sum converges. For every fixed soft-mode set, (8) divided by $s(h)$ is a uniformly trace-class one-particle operator, analytic in $m$ throughout the same small disk.

The normal-ordered CAR lift of a trace-class quadratic kernel is a bounded operator on the full Fock space. A root charge carries nonzero Cartan weight, so its normal-ordering scalar is zero; the Cartan zero mode is unchanged exactly. Therefore

$$
B_s(m,h):=\frac{Q_s(m,h)-Q_s(0,h)}{s(h)}
\tag{9}
$$

extends to a bounded operator at the wall, uniformly in $h$, and is analytic in $m$ with $B_s(0,h)=0$. This assertion is stronger than a bound relative to free excitation energy. The same identity applies separately to every root hyperplane, including their intersections.

Consequently

$$
\frac{Q_s(m,h)}{s(h)}
=\frac{Q_s(0,h)}{s(h)}+B_s(m,h)
\tag{10}
$$

has exactly the same operator domain for all sufficiently small real $m$. The positive soft Coulomb forms have a common form domain. Their analytic continuation is obtained by polarizing the products in (10), with the real adjoint coefficients continued holomorphically; it is not obtained by inserting a complex parameter into an absolute square.

The mass-dependent rotor connection is similarly bounded. The generators in (4) commute blockwise, and their scalar central commutator vanishes. Thus its coefficient is the CAR lift of $U_m^{-1}\partial_hU_m=\partial_h\log U_m$, with no extra Berry scalar. By (5), this lift is a bounded analytic operator. Adding it to the fixed radial covariant derivative leaves its domain unchanged.

For $QL\gtrsim1$, the elementary sums in this section give first-mass-derivative bounds of order $Q^{-1}$ for both (9) and the rotor connection, with rank-dependent constants. These observations alone are not a uniform-in-$L$ bound on the full interacting response.

## Free scalar and excitation term

At $|q|\ge2Q$, conjugation gives the diagonal excitation energy $\sqrt{q^2+m^2}$, while the low and transition blocks remain finite matrices analytic in $m$. Its high-mode change is $O(m^2/|q|)$ and is relatively form bounded by the reference excitation energy with an analytic coefficient. Its first derivative at zero vanishes.

The high vacuum scalar has the expansion

$$
-\frac12\sum_{q,\lambda}\big[\sqrt{q^2+m^2}-|q|\big]
=-\frac{(N^2-1)Lm^2}{4\pi}\log\Lambda+\text{finite part},
\tag{11}
$$

for a symmetric physical momentum cutoff $\Lambda$, up to the choice of its fixed dimensionful reference scale. The normalization is the Majorana half-sum used in [free-holonomy-limit.md](free-holonomy-limit.md). Subtracting the high-mode scalar at one fixed holonomy supplies one scalar common to all center sectors. The remainder converges holomorphically in $m$: after the common $m^2/(2|q|)$ term is removed, the large-$q$ series is $O(m^4/q^3)$, and the difference between two bounded holonomy shifts in the quadratic term is absolutely summable.

For the finite staggered band one may subtract the exact analytic high-mode scalar at the reference holonomy, rather than only its logarithmic asymptotic. The bounds following (5) give the same locally uniform analytic convergence. The finite periodic band correction discussed in the free-holonomy note must still be included; its mass-independent part is unchanged by this construction. Low modes are retained as matrices, so no spurious $|m|$ or $\sqrt{q^2+m^2}$ cusp is introduced by prematurely selecting their vacua.

## Analytic hard current tail

Let $\mathcal E$ be the fixed fiber energy with weights comparable to $1+|n|$. For a charge-mode matrix $A_\ell$, the rotation correction has the form

$$
\Delta A_\ell(m)=U_m^{-1}A_\ell U_m-A_\ell.
$$

Its bounded and Hilbert–Schmidt norms, and those of every mass derivative on a smaller disk, are uniform in the current label $\ell$. This follows by inserting $U_m-1$ on one side of the bounded shift/color matrix. The quadratic CAR and Pauli-filling estimate therefore gives

$$
\|\partial_m^r\Delta Q_\ell(m)\psi\|
\le C_{r,Q,N,L}\|(\mathcal E+1)^{1/2}\psi\|.
\tag{12}
$$

The important improvement over full positive-mass diagonalization is that the constants here do not contain a low-momentum $1/m$ singularity. All such modes were left in the finite block.

Apply the old current-tail proof with (12). The square of $\Delta Q_\ell$ has summable $\ell^{-2}$ weights. Its cross term with the reference current uses the reference vacuum growth $\|Q_\ell\Omega\|=O(\sqrt{|\ell|})$ and the same weighted Cauchy–Schwarz estimate as before. Uniformly on compact complex mass disks, the hard tail and each smaller-disk mass derivative satisfy

$$
|V_{>R}^{\mathrm{ren}}(m)[\psi]|
\le\epsilon_R\langle\psi,(\mathcal E+1)\psi\rangle,
\qquad \epsilon_R\longrightarrow0.
\tag{13}
$$

The common leading Coulomb logarithm is unchanged. Differences of its vacuum contraction caused by the high rotation are summable and analytic; any chosen finite reference value is again one common scalar. Uniform convergence on complex disks makes the limiting hard form holomorphic as a bounded map from the reference energy-form space to its dual. This is where the imported finite-CAR estimates enter; no unproved relative boundedness of the bare mass source is substituted for them.

## Closed analytic form

At $m=0$, retain the positive soft charges, the radial form, and the high free energy; include the finite low CAR Hamiltonian as a bounded perturbation. The hard tail is treated by (13), with a sufficiently large fixed current threshold. This gives a semibounded closed form with domain

$$
\mathcal Q=
D(\nabla_h)\cap D(\mathcal E^{1/2})
\cap\bigcap_{s\ \mathrm{soft}}D(Q_s(0)/s).
\tag{14}
$$

The inherited Weyl and center gluing is understood. Equations (9)–(10), the bounded rotor connection, the analytic free term, and (13) show that all nearby conjugated forms have this same domain. Their difference from the massless form is analytic in the bounded form norm of $\mathcal Q$ and tends to zero with $m$. In a sufficiently small complex neighborhood they are closed sectorial forms; on the real axis they are symmetric and semibounded. They therefore form a holomorphic family of type (a), whose associated operators form a holomorphic family of type (B). The standard form-to-resolvent implication is stated and proved in [Vogt–Voigt, arXiv:1707.00923](https://arxiv.org/abs/1707.00923).

The coercive comparison with weighted radial $H^1$ plus $\mathcal E$ is retained. The compact embedding supplied by the [wall-capacity construction](wall-capacity.md) gives compact resolvent. The mass-independent center projectors reduce every form.

For each fixed positive $m$ in this interval, these coordinates differ from the fully massive coordinates of [continuum-limit.md](continuum-limit.md) only by a finite-mode polarization change and the chosen common scalar convention. Thus they describe the same positive-mass continuum sector energies. The finite-cutoff estimates above are uniform through $m=0$, so the same compactness and recovery argument also constructs the massless cutoff limit in these coordinates. No interchange with $L\to\infty$ is involved.

## Explicit derivative form

Let $\mathbb Q$ denote the normal-ordered quadratic CAR lift in the fixed reference polarization, with the Majorana normalization inherited from the Hamiltonian. Put

$$
K_Q(q)=\left.\partial_mU_m(q)\right|_{m=0}
=-\frac{i\sigma_2\chi(q)}{2q}.
\tag{15}
$$

The free one-particle derivative after conjugation is

$$
\sigma_1+[q\sigma_3,K_Q(q)]
=(1-\chi(q))\sigma_1.
\tag{16}
$$

Thus the free part of the response is the bounded finite-band quadratic operator $V_Q^{\mathrm{low}}=\mathbb Q((1-\chi)\sigma_1)$. No high-mode bare pairing sum remains.

Write $\nabla_0$ for the reference radial covariant derivative, $a_Q=\mathbb Q(\partial_hK_Q)$ for its mass derivative, and

$$
\dot Q_s=\mathbb Q([A_s,K_Q])
\tag{17}
$$

for the charge derivative, including any normal-ordering scalar in the same convention. Root scalars vanish. If $c_s(h)$ denotes the original positive Coulomb coefficient and $\kappa_R$ the rotor coefficient, the derivative form is

$$
\begin{split}
\mathfrak v_Q[\psi]
={}&\langle\psi,V_Q^{\mathrm{low}}\psi\rangle
+2\kappa_R\operatorname{Re}\langle\nabla_0\psi,a_Q\psi\rangle\\
&+2\operatorname{Re}\sum_s^{\mathrm{ren}}
\int J(h)c_s(h)
\langle Q_s(0,h)\psi(h),\dot Q_s(h)\psi(h)\rangle\,dh
+\langle\psi,\dot v_{\mathrm{vac},Q}\psi\rangle.
\end{split}
\tag{18}
$$

The notation $\sum^{\mathrm{ren}}$ means: retain every soft term, subtract the chosen common hard vacuum scalar, and take the hard-mode limit. The soft contribution is finite by (9); the hard contribution and its derivative converge by (13). The last term retains the derivative of the finite scalar potential in the chosen reference convention. It must not be dropped merely because the divergent free scalar (11) is even in $m$. Formula (18) is a continuous Hermitian form on $\mathcal Q$.

There is a useful equivalent finite-cutoff expression. Let $G_{M,Q}$ be the quadratic generator of the high rotation at $m=0$, let $V_M=\partial_mH_M$, and let $C_M(m)$ be the common subtraction. Then

$$
\mathfrak v_Q
=\lim_{M\to\infty}
\big[V_M+[H_M(0),G_{M,Q}]-C'_M(0)I\big]
\tag{19}
$$

as the combined form in the fixed coordinates. The sum is taken **before** the limit. Its two individual terms involving the free Hamiltonian need not exist as forms on $\mathcal Q$; their ultraviolet cancellation is exactly (16). Accordingly one cannot discard the commutator in (19) by applying a formal continuum ground-state identity to an operator whose domain action has not been justified.

Changing $Q$ or the transition profile changes the coordinates by a rotation supported in finitely many momentum modes at fixed $L$. Its generator is bounded and preserves the common form domain by the same soft-charge identity. The derivative forms differ by a valid form commutator with $H(0)$, plus a common scalar derivative if the subtraction convention changes. The commutator vanishes on each ground eigenspace. Hence the relative slopes (2) are independent of the auxiliary high/low split.

## Spectral response and limit order

Compact resolvent gives a positive gap between a finite-dimensional sector ground eigenspace and the next distinct eigenvalue at this fixed circumference. This is a spectral-isolation fact, not a volume-uniform dynamical mass gap. Analytic form perturbation reduces the isolated cluster to a finite analytic Hermitian matrix; its linear splitting is the restriction of (18). Taking its minimum gives (1), and common-scalar cancellation gives (2).

This argument first removes the spatial cutoff at fixed $L$ and only then differentiates the resulting fixed-circle family. It does not assert convergence of derivatives of the finite-cutoff **ground** energies: a cutoff-dependent splitting of a limiting degenerate ground cluster can invalidate that interchange. If cutoff derivatives are used, the entire isolated cluster and its response matrix must be tracked.

The construction also does not justify sending $L\to\infty$ in (2). Its low CAR dimension grows like $QL$, and the fixed-circle isolated-cluster gap can close. A common analytic form domain resolves the ultraviolet obstruction; it does not establish an extensive susceptibility bound, completeness of thermodynamic vacuum branches, or a nonzero projected mass operator.

## Possible extensive continuation

Taking $Q$ of order $g$ keeps the high-mode denominators physical as $L$ grows. The bounded low response obeys $\|V_Q^{\mathrm{low}}\|\le C_N(1+QL)$, and the bounded soft-charge and rotor first derivatives have the $O(Q^{-1})$ estimates noted above. These are useful ingredients for a possible $O(gL)$ ground-state response bound.

They do not yet control the sum of all nonsingular current responses. Estimating each current mode separately loses powers of $L$. The one-smoothed-field structure in the [weighted CAR estimate](extensive-stability.md) must be used with the derivative symbol $K_Q\sim1/q$, whose squared sum is $O(L/Q)$, and with the difference symbol appearing in (17). A volume-uniform stability bound in this hybrid frame must also be established. The previous positive-mass stability constants were allowed to diverge at $m=0$, so they cannot simply be reused as uniform constants here.

The historical [Langmann–Semenoff massless construction](https://www.esi.ac.at/preprints/esi110.pdf) discusses covariant normal ordering and common-domain issues, but it does not supply this massive extension or the required thermodynamic control. The fixed-circle theorem above rests on the explicit high-mode, soft-wall and current-tail estimates stated here.
