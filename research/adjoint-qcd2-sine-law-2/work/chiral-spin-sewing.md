# Massless sewing with independent chiral spin signs

Date: 2026-10-29. Status: a physical massless reclosure for SU(3) circles whose two chiral Majorana components have independent periodic/antiperiodic signs. The target can be chosen to have ordinary periodic spin in both components. The complementary short circle retains the compensating signs. The construction preserves the actual center sector and the joint physical algebra on the unchanged long core, with a circumference-independent energy cost on the stated unconditional moment family. It is performed in the already constructed continuum forms; no local fine-lattice implementation of independent chiral rotations is presumed. A global off-diagonal positive-mass reference is not introduced on a mixed-spin circle.

## Physical auxiliary circle

Write $s=+,-$ for the two chiralities, and let $\eta_s\in\{+1,-1\}$ be their spin holonomies. The massless kinetic form is diagonal in $s$. The vector current is periodic even when $\eta_+\ne\eta_-$, since each chiral current is bilinear in one spin bundle.

The [mixed-spin regulator construction](mixed-spin-regulator.md) supplies the relevant SU(3) auxiliary forms. At odd fine site number $M$, the uniform massless staggered hopping has integer momenta near one Fermi point and half-integer momenta near the other. Periodic fine hopping therefore gives $(R,NS)$ and antiperiodic hopping gives $(NS,R)$. There are $8M$ real Majoranas, an even number. The onsite Clifford spinor restricts to $8\oplus8$ under SU(3), so its center character is trivial. All link N-alities are the same bare label $k=s_3+k$.

The odd sequence is only an auxiliary massless regulator; it does not replace the even cutoff sequence in the proposition. No staggered nonzero mass or global scalar mass operator is assigned to the mixed-spin auxiliary circle. Its local physical fields, current forms, and local mass probes on proper intervals are well defined.

The same note fixes the center lift without using a positive-mass dimer: the adjoint PSU(3) loop lifts to a closed Spin(8) loop; the nonchiral vector level-one cocycles cancel, and the smooth vector loop action is fixed by its current generators. The finite odd regulator's constant Spin(8) central sign agrees with the mixed-spin Fock space. Hence no additional spin-dependent $\mathbb Z_3$ rephasing is available when matching its bare center to the common vector loop lift.

## Componentwise CAR completion

Use the two-circle cover of car-sewing.md, with source circumferences $L_1,L_2$, overlap width $\ell$, target circumference

$$
T=L_1+L_2-2\ell,
$$

and complementary circumference $2\ell$. The source signs are $\eta_{1,s},\eta_{2,s}$, and choose $\eta_{t,s}$ for the target. Use the **same** smooth angle $\theta$ for both chiralities, flat near the collar endpoints; put $c=\cos\theta$, $u=\sin\theta$.

On the first collar, for each $s$ set

$$
\psi_{t,s}=c\psi_{1,s}+u\psi_{2,s},
\qquad
\psi_{e,s}=-u\psi_{1,s}+c\psi_{2,s}.
\tag{1}
$$

On the second collar use

$$
\psi_{t,s}=\eta_{t,s}u\psi_{1,s}+c\psi_{2,s},
\qquad
\psi_{e,s}=-\eta_{1,s}c\psi_{1,s}
+\eta_{1,s}\eta_{t,s}u\psi_{2,s}.
\tag{2}
$$

Each two-row matrix is real orthogonal. The signs are constant changes of local bundle frames, not discontinuous functions interpolated inside a collar. Checking the source cuts separately in each chirality gives

$$
\boxed{\qquad
\eta_{e,s}=\eta_{1,s}\eta_{2,s}\eta_{t,s},
\qquad s=+,-.
\qquad}
\tag{3}
$$

Thus each chiral one-particle map is an exact isometry with an explicit orthogonal complement. Their direct sum is the full real CAR map. It never mixes opposite chiral kinetic principal symbols. The smooth endpoint matching removes the sharp-seam ultraviolet defect, and finite zero-mode choices only change a finite Clifford factor. Both parity sectors are retained.

For the reclosure needed here, choose an ordinary $(R,R)$ auxiliary source and an ordinary $(R,R)$ target. Then

$$
\eta_{2,s}=\eta_{t,s}=+1,
\qquad \eta_{e,s}=\eta_{1,s}.
\tag{4}
$$

In this case the target row in (2) is identical for both chiralities. Only the complementary row has the constant factor $\eta_{1,s}$. In particular all quadratic color matrices $O_s^T T_iO_s$ and bridge derivatives $O_s^T\partial O_s$ are the same as in the ordinary-spin construction: the extra output-row signs commute with the color generators and cancel in these products. This is stronger than merely saying their norms agree.

Choose the target spin frames to agree with the long source frames on its unchanged core. Every physical local field and every joint gauge-invariant observable on that core is then preserved, including local left-right mass probes. A mixed-spin mass probe is not integrated once around its source circle; only its proper-interval restriction is used.

## Free energy at zero physical mass

The continuum free implementation has finite energy. In each chirality the leading vacuum kernel is the usual Cauchy kernel, with spin-dependent regular image terms. Smooth row orthogonality gives

$$
\sum_i a_{i,s}(x)a_{i,s}(y)
=1-\frac12\sum_i\bigl(a_{i,s}(x)-a_{i,s}(y)\bigr)^2
=1+O((x-y)^2).
\tag{5}
$$

Point splitting of the kinetic form, equivalently the energy-weighted off-diagonal polarization estimate, therefore leaves a finite collar term bounded by

$$
C_N\sum_{s=\pm}\int_{\mathrm{collars}}|\theta'(x)|^2dx
+C_N/\ell.
\tag{6}
$$

The last constant includes the fixed short-circle Casimir energies and finite zero-mode choices. For large source circles the remaining finite-circle terms are uniformly bounded. The normal ordered one-derivative defect is a cross-copy current, because $O_s^T\partial_xO_s$ is antisymmetric in copy space and has zero diagonal. Its expectation vanishes in a product of source densities even under each source's total parity. Thus (6) controls the free comparison on the actual source family, not only on free vacua.

This argument is chiral and massless. Independent chiral row matrices need not be a local exact transformation of the fine staggered Wilson terms at nonzero spacing. The channel is constructed on the continuum CAR and closed forms, and the established physical sector core supplies finite-cutoff recovery for its ordinary target afterward. No ultraviolet cost of a noncommuting fine-lattice Wilson term is silently discarded.

## A local reference with no mixed-spin gap assumption

An off-diagonal constant mass is not a global operator from one spin bundle to the other when $\eta_+\ne\eta_-$. Accordingly the gapped reference $b_g(D)\sigma_1$ of soft-reference-occupied.md is **not** put on the whole mixed-spin source.

Instead use fixed-size ordinary $(R,R)$ CAR workspaces as comparison devices on each collar. A smooth free CAR localization map may be chosen to be exactly the identity on a fixed collar interval $I$ and its required enlargement. Its other row keeps all discarded modes and their spin transition. Equations (1)–(3) construct this map separately for both chiralities. The workspace is not a new physical output circle and imposes no independent Gauss constraint.

Here is the required unconditional energy bound. Let $F_{0,L}$ be the positive massless free excitation energy on the actual source spin grids, with its finite zero block kept, and write $e_0=\rho(F_{0,L})/L$. For a translation-invariant source density, the localized annihilation covariance is bounded by its input occupation covariance plus the Bogoliubov vacuum term. On a normalized input plane wave, a fixed smooth localization profile satisfies

$$
\left\langle\frac{\chi e^{ipx}}{\sqrt L},
|D_{\mathrm w}|\frac{\chi e^{ipx}}{\sqrt L}\right\rangle
\leq\frac{C}{L}(\ell|p|+1).
\tag{7}
$$

This follows from $|q|\leq|p|+|q-p|$ in the Fourier sum. Bounded half-integer and holonomy shifts only change the constant. The massless Pauli bound gives $\rho(\mathcal N)/L\leq C_N(\sqrt{e_0}+L^{-1})$. The vacuum term is bounded by (5)–(6). Hence the short workspace obeys

$$
\langle F_{0,\mathrm w}\rangle
\leq C_N\bigl(\ell e_0+\sqrt{e_0}+\ell^{-1}\bigr).
\tag{8}
$$

On this **ordinary fixed workspace** it is legitimate to use the smooth reference $b_g(p)=g^3/(p^2+g^2)$. Its difference from the physical massless free form is trace class, with total trace bounded by $C_N(g+g^2\ell)$. Therefore

$$
\boxed{\quad
\langle F_{g,\mathrm w}\rangle
\leq C_{N,g\ell}
\bigl(\ell e_0+\sqrt{e_0}+\ell^{-1}+g+g^2\ell\bigr).
\quad}
\tag{9}
$$

The same estimate applies to a finite sum of smooth collar profiles and to mixed-source covariances. It is made before extracting source representations. No source-conditioned translation invariance or global gapped polarization of the mixed circle is required.

The localized signed kinetic compression of a physical insertion, its centered current kernels, and its smooth mean-charge defects are all supported in a fixed enlarged collar. Their expectations may therefore be evaluated in these workspaces. The fixed-workspace Pauli and occupied-insertion estimates of physical-occupied.md and soft-reference-occupied.md give the same Casimir-linear costs. The exact exterior electric intertwining remains the physical statement of absorption-electric.md. This replaces the use of a global mixed-spin reference rather than approximating such a nonexistent operator.

For the Stinespring source under consideration, the free stress, rotor, and positive retained Coulomb forms intertwine separately. Their unconditional moments are inherited from the original ordinary source. More generally, the massless chiral current-tail estimate works on either integer or half-integer fermion grid and controls $F_0$ and positive low electric energy by the full massless form plus $C_Ng^2L$. The finite short mixed-spin comparison environment has a semibounded current form by the same fixed-circle tail estimate, without imposing a singlet restriction on that environment.

## Gauge source and ultraviolet scalar

The Haar bridge map and its short color transports are unchanged. They act in the adjoint and commute with the scalar spin-frame signs. In the reclosure (4), the actual input-frame derivative matrices are exactly the ordinary ones, so the original Gauss identities give the same genuine compact-group endpoint sources and the same mean-electric integration constants. No weighted chiral charge is substituted for a group generator.

At SU(3), the mixed-spin fermion representation has trivial SU(3) center character, as in the odd regulator construction. Sources with the same input link N-ality therefore give a center-neutral bridge environment. Source absorption by even local adjoint codes retains the target's actual bare label $k$. The group lift is the common vector Spin(8) lift described above, so changing the auxiliary spin does not introduce an additional center shift.

The leading electric contraction is checked separately in each chirality. Orthogonal conjugation preserves the coincident color quadratic trace, and its first separation derivative vanishes. Thus the coefficient difference in its $1/(x-y)^2$ singularity is $O((x-y)^2)$. Cross-chirality contractions in the fixed local workspace reference are regular at short distance, because its high-momentum off-diagonal mixing is $O(g^3/p^3)$. They add no leading logarithm. Consequently the same local electric subtraction applies, with

$$
T+2\ell=L_1+L_2
$$

in each chirality. The complementary mixed-spin current Hamiltonian is retained until this cancellation and its finite lower bound have been used. All local moment estimates then follow from (9), the inherited positive electric moments, and the actual source identities. The physical-local absorption channel removes only the genuine source factors, retaining normalization and the closed target form domain.

## Reclosure estimate and direct sums

Fix an ordinary auxiliary circumference $b$ large enough for the collar construction and a fixed physical auxiliary state in the same sector as the long input. For a translation- and parity-averaged massless SU(3) source of spin $(\eta_+,\eta_-)$ with bounded unconditional free and positive electric energy densities, the resulting ordinary periodic target has length

$$
T=L+b-2\ell
$$

and satisfies

$$
\boxed{\quad
\operatorname{Tr}\bigl(H^{\mathrm{loc}}_{(R,R),k}(T)\,\Phi_{\eta,k}(\rho_L)\bigr)
\leq\operatorname{Tr}\bigl(H^{\mathrm{loc}}_{\eta,k}(L)\rho_L\bigr)
+C_{g,\ell},
\qquad \operatorname{Tr}\Phi_{\eta,k}(\rho_L)=1.
\quad}
\tag{10}
$$

The constant depends on a fixed bound for the input densities; the corresponding form statement retains the unconditional collar moments. The channel preserves the joint local algebra of a source core of length $L-O(b)$. The circumference shift and cost are independent of the long length.

For a finite direct sum of source spin sectors, dephase the spin labels and apply the corresponding channel to each positive block. These labels reduce the massless current forms and the local CAR representation. The costs are summed using the original unnormalized block moments; no bound on inverse branch probabilities is needed. Linear moment bounds and Cauchy–Schwarz control the summed square-root term in (9).

In particular, if a current/stress-intertwining map first produces a mixed-spin source of center label $k+1$, (10) returns it to an ordinary periodic physical circle with that same label $k+1$ and a bounded energy cost. Its unchanged-core local observables are preserved. The nontrivial center shift, if present, belongs to that preceding intertwiner; the sewing itself contributes none. This closes the massless physical spin-reclosure step, without asserting a nonzero bulk mass coefficient or a sine law.
