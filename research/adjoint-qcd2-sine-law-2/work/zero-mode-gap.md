# Holonomy charge control and the gap obstruction

Date: 2026-10-29. This note advances the current-module route in [mass-response.md](mass-response.md). It derives an exact electric-energy bound controlling unrestricted total fermion color in the stated finite regulator. The same bound holds for the retained zero-Fourier-mode term of the candidate continuum form. It does **not** close the mass gap of the full equal-time Hamiltonian: the controlled charge is the sum of both chiral charges, and the nonzero Coulomb modes mix their affine grades. The proposed positive-Casimir addition to a light-front invariant-mass formula is therefore not an identity for this operator.

## Exact electric color bound

Use the constant-Cartan gauge and the inherited form domain of the old unit's [exact holonomy reduction](../../adjoint-qcd2-sine-law/work/holonomy-gluing.md). Write the holonomy as $e^{ih}$, with $h$ in the SU(N) Weyl alcove. Every root phase satisfies

$$
|\alpha(h)|\leq2\pi.
$$

Let $Q_j$ be the charge after the exact gauge-coordinate change and

$$
\mathcal Q_n^A=\sum_{j=0}^{M-1}e^{-2\pi inj/M}Q_j^A,
\qquad
\mathcal Q_0^A=\sum_jQ_j^A.
\tag{1}
$$

The residual Cartan Gauss constraint is $\mathcal Q_0^H\psi=0$ for every Cartan generator $H$. The radial electric form is positive. For a root color, the remaining electric form is a sum of positive squared charge norms with coefficient

$$
c_{M,n,\alpha}(h)=
\frac{g^2L}{8M^2\sin^2[(2\pi n+\alpha(h))/(2M)]}.
\tag{2}
$$

Equation (2) is an exact finite-cutoff expression, not a continuum approximation. It follows by Fourier-solving $E_j-\operatorname{Ad}(e^{-ih/M})E_{j-1}=Q_j$ and applying Parseval's identity.

For the $n=0$ root component, $|\sin x|\leq|x|$ gives

$$
c_{M,0,\alpha}(h)
\geq\frac{g^2L}{2\alpha(h)^2}
\geq\frac{g^2L}{8\pi^2}.
\tag{3}
$$

At a vanishing root phase the covariant zero mode is a stabilizer constraint, not an inverse to be assigned a finite value. The proof first uses the regular interior of the alcove and then closes the forms. Complex root coordinates are taken orthonormal, so the sum of their squared norms is the squared norm of the real root subspace. Since the Cartan components annihilate physical sections, summing (3) yields

$$
\boxed{
q_{E,M}[\psi]\geq
\frac{g^2L}{8\pi^2}
\int_{\mathcal A}J(h)\,dh
\sum_A\|\mathcal Q_0^A\psi(h)\|^2.
}
\tag{4}
$$

The inequality holds for every even $M$, every rank, and every flux sector. Its coefficient is independent of $M$ and $N$ in the input's color norm. The right side is a gauge-chart observable; it need not commute with the Hamiltonian or with each chart transition for the form inequality to be valid.

In a finite fermion fiber, $\sum_A(\mathcal Q_0^A)^2$ is the quadratic Casimir of its total color representation. Equation (4) therefore controls arbitrarily large color representations as the fermion cutoff increases. In the candidate [continuum construction](continuum-limit.md), the $n=0$ root terms are retained as positive soft forms, with limiting coefficient $g^2L/[2\alpha(h)^2]$. The same inequality applies to that positive summand. The massive quasiparticle frame conjugates the charge and the form together, preserving (4).

This is stronger than using only the surviving tree link: the latter gives a lower bound proportional to $g^2a\mathcal Q_0^2$, which vanishes in the continuum limit. The factor of $L$ in (4) uses the full covariant Gauss solution.

## Which charge is controlled

In a massless continuum current frame at trivial holonomy, the input-normalized chiral algebras have central coefficient $\kappa=N/2$, and

$$
\mathcal Q_n=J_n+K_{-n},
\qquad
\mathcal Q_0=J_0+K_0.
\tag{5}
$$

Thus (4) controls the **total vector charge**. The negative Casimir term in the one-chiral-current Sugawara estimate of [mass-response.md](mass-response.md) is instead the Casimir of $J_0$ acting on that current factor.

There is no inequality bounding $J_0^2$ by a fixed multiple of $(J_0+K_0)^2$ plus a representation-independent constant. For any zero-mode representation $\tau$, its tensor product with $\tau^*$ contains a singlet satisfying

$$
(J_0+K_0)^2=0,
\qquad
J_0^2=K_0^2=C_2(\tau).
\tag{6}
$$

The free adjoint Fock space contains unbounded such color representations: occupy distinct momentum slots with adjoint highest-weight states to obtain arbitrarily high total highest weights, and pair the two chiral copies into a singlet. This uses Pauli-allowed distinct modes, not repeated occupation of one fermion mode.

Nor does the radial derivative by itself control the missing chiral Casimir. On a regular interior patch, multiply one of the normalized total-color singlets (6) by a fixed smooth scalar bump $f(h)$. In the exact constant-gauge frame the radial electric form differentiates $f$, and its value is independent of $C_2(\tau)$. The compact interior support is an allowed physical core section. The nonzero Coulomb modes and free energy can grow with the chosen representation; the construction only disproves the proposed estimate using the radial and vector-zero-mode terms alone.

## Affine-grade mixing in equal time

At zero holonomy, the scalar-subtracted positive-momentum Coulomb summand is

$$
\begin{aligned}
\sum_A\mathcal Q_{-n}^A\mathcal Q_n^A-\kappa(N^2-1)n
={}&\sum_AJ_{-n}^AJ_n^A+\sum_AK_{-n}^AK_n^A\\
&+\sum_AJ_{-n}^AK_{-n}^A+\sum_AK_n^AJ_n^A.
\end{aligned}
\tag{7}
$$

The last two terms simultaneously create or annihilate left and right current excitations. They change $L_0+\bar L_0$ while preserving $L_0-\bar L_0$. Consequently the equal-time Hamiltonian does not reduce to the fixed-total-grade blocks used for the light-front operator $L_0\sum_{n>0}n^{-2}J_{-n}J_n$. Holonomy-dependent kernels and the radial derivative add further noncommuting terms.

The cross term cannot be discarded in a lower bound. Let $\Omega$ be the product affine vacuum and

$$
B^\dagger=\sum_AJ_{-1}^AK_{-1}^A,
\qquad
v=B^\dagger\Omega,
\qquad
\|v\|^2=\kappa^2(N^2-1)>0.
$$

For

$$
\psi_\epsilon=
\frac{\Omega-\epsilon v/\|v\|}{\sqrt{1+\epsilon^2}},
\qquad \epsilon>0,
$$

the expectation of the $n=1$ right side of (7) is

$$
-2\epsilon\|v\|+O(\epsilon^2),
\tag{8}
$$

whereas the separate chiral number forms have expectations of order $\epsilon^2$. For this finite-grade state, every $n>1$ summand has zero expectation, so the same obstruction holds for the full inverse-square-weighted current sum. Both $\Omega$ and $v$ are total-color singlets, so adding any multiple of $\mathcal Q_0^2$ leaves (8) unchanged. This is an exact current-algebra calculation, not a numerical lattice example. It rules out a direct positive lower bound obtained by replacing the renormalized equal-time Coulomb form with the sum of the two chiral positive-current forms plus total-color Casimir. It does not rule out a gap produced by their joint interacting dynamics.

## Vacuum subtraction and invariant mass

Before vacuum subtraction, the electric form is positive and (4) holds without an additive constant. The continuum construction subtracts a common hard-mode scalar diverging logarithmically with the fermion cutoff. It cancels from sector energy differences, but changes absolute lower bounds. The meaningful retained statement is positivity and the charge bound for the finite soft term, together with relative bounds on the renormalized hard tail. One cannot infer

$$
H^{\mathrm{cont}}-E_0\geq
c\,\mathcal Q_0^2+c'\,\mathcal N_{\mathrm{current}}
$$

by subtracting the interacting ground energy from (4): the required relation to that ground energy has not been proved. Fixed-circle coercivity and compact resolvent provide neither a positive first excitation bound uniform in $L$ nor a classification of its vacuum multiplet.

The proposed toy addition would be useful in a genuine one-current invariant-mass formula. In the normalization of [mass-response.md](mass-response.md), suppose it were known that

$$
\mathsf M^2\ \text{is proportional to}\ K\,[\mathcal C+bC_2(\tau)].
$$

Then its grade-$n$ lower bound would contain

$$
\frac{(k+h^\vee)K^2}{n^2}
+K C_2(\tau)\left(b-\frac1{2n^2}\right),
$$

which is positive uniformly for $b\geq1/2$ and $n\geq1$. Grade-zero colored primaries would also be lifted when $K>0$. However, (4) is a term in the equal-time electric energy, not a derived term in $2P^+P^-$. Its charge is (5), and its radial part does not commute with the other holonomy-dependent terms. No identity converts it to the toy formula. A boost does not identify a compact spacelike circle with a compact null circle, and their limits cannot be equated for this purpose without proof.

## Source with explicit null zero modes

The historical light-front calculations confirm that retaining the holonomy changes more than the Coulomb kernel. In [Pinsky, hep-th/9612073, equations (68), (70), and (103)](https://arxiv.org/html/hep-th/9612073), the right-moving $P^-$ contains a rotor and kernels $(n\pm Z_R)^{-2}$. Its zero-root-mode term bounds a transverse Casimir, $\{C_0^+,C_0^-\}=C_0^2-(C_0^3)^2$. But $P^+$ also acquires $-Z_RQ_R+Z_R^2/2$, subsequently rewritten with a negative left-charge square using weak constraints. The required simple $K$ factor is therefore absent. The text following equation (87) also notes that the selected zero-mode subspace omits excited flux states and is not invariant under $P^-$. Their large-circle decoupling is presumed in that treatment.

[McCartor–Robertson–Pinsky, hep-th/9612083v2, equations (114), (124), and (140)](https://arxiv.org/html/hep-th/9612083) instead constrains the holonomy through a charge operator. The resulting momentum still contains a negative charge-square correction, and the root kernels become charge dependent. Its reduction to ordinary DLCQ matrix elements in equations (153)–(156) applies to gauge-invariant descendants of its constructed vacuum, rather than an arbitrary colored current factor with unrestricted spectator charge. These sources provide no full positive-Casimir invariant-mass decomposition of the required kind.

The spacelike [small-circle expansion, arXiv:2406.17079, §2](https://arxiv.org/html/2406.17079), obtains a leading oscillator gap $g\sqrt{N/(2\pi)}$ from radial dynamics together with the induced holonomy potential. This is a controlled expansion for $gL\ll1$ in the source convention. It cannot be extended to arbitrary circumference by retaining the rotor alone; the large-circle limit required here leaves its perturbative regime.

## Next analytic target

The exact new result (4) supplies total-color control uniform in the spatial cutoff. To turn it into a full bulk gap, one needs a ground-space-relative coercive bound for the equal-time left-right current form, including its pair terms, holonomy potential and radial derivative. Another possible route is a rigorously defined null-plane theory with its true zero-mode constraint and both corrected momentum operators, followed by a demonstrated relation to the spacelike spectral limit. Neither route is supplied by the positive current-module lemma alone.

The mass-response problem still needs more than a gap: after a suitable gap is established, the strict two-time correlation inequality in [mass-response.md](mass-response.md) remains the separate test for nonzero mass overlap.
