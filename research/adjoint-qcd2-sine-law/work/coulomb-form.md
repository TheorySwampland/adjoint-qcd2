# Coulomb form on a circle

Date: 2026-10-29. Status: exact finite-lattice gauge reduction and a proved relative-form estimate for the continuum current comparison model. The massive dressing and hard holonomy-mode estimates below extend that comparison estimate. Identification with the full staggered cutoff remains unfinished; in particular, this note does not claim the inner limit in the input proposition has been proved. The conditional infrared result from [interpolation-category.md](interpolation-category.md) is not rechecked here.

## Exact reduction retaining link-zero flux

The finite Hamiltonian, charge $Q_j^A=-if^{ABC}\chi_j^B\chi_j^C/2$, and Gauss law are those of [Dempsey et al., (2.1)–(2.8)](https://arxiv.org/html/2409.19164v2#S2.SS1). A useful tree gauge leaves **link zero** unfixed. This choice avoids an unnecessary center phase in the fermion dressing.

Choose site $1$ as the base point and set

$$
g_1=1,\qquad g_j=U_1\cdots U_{j-1}\quad(2\leq j\leq M-1),
\qquad g_0=U_1\cdots U_{M-1}.
$$

The gauge-transformed links are $U_j'=1$ for $j=1,\ldots,M-1$ and

$$
W=U_0'=U_1\cdots U_{M-1}U_0.
$$

Write the dressed fermions as $\psi_j=\operatorname{Ad}(g_j)\chi_j$, with charges again denoted $Q_j$. The reduced Hilbert space consists of globally gauge-equivariant functions on $\mathrm{SU}(N)$ valued in the finite Clifford space. Let $L_W,R_W$ be the left and right electric generators for $W$. The remaining Gauss constraint is

$$
L_W^A-R_W^A=\sum_{j=0}^{M-1}Q_j^A.
\tag{1}
$$

Solving the other constraints successively along the tree gives

$$
E_j^A=R_W^A+S_j^A,
\qquad S_j^A=\sum_{k=1}^jQ_k^A,
\qquad 1\leq j\leq M-1.
$$

Since $L_W^2=R_W^2$, the **exact** reduced electric quadratic form is

$$
H_E=\frac{g^2a}{2}
\left[R_W^2+\sum_{j=1}^{M-1}(R_W+S_j)^2\right].
\tag{2}
$$

The fermion term becomes

$$
H_F=-\frac i2(a^{-1}+m)\psi_0^A\operatorname{Ad}(W)^{AB}\psi_1^B
-\frac i2\sum_{j=1}^{M-1}(a^{-1}+(-1)^jm)\psi_j^A\psi_{j+1}^A,
\qquad \psi_M=\psi_0.
\tag{3}
$$

The variables $R_W$ and $Q_j$ commute before imposing (1). With $S_0=0$ and $\bar S=M^{-1}\sum_{j=0}^{M-1}S_j$, (2) also reads

$$
H_E=\frac{g^2L}{2}(R_W+\bar S)^2
+\frac{g^2a}{2}\sum_{j=0}^{M-1}(S_j-\bar S)^2.
\tag{4}
$$

Both terms are positive quadratic forms. No inverse holonomy eigenvalue has been introduced. Because the dressing $g_j$ is independent of $U_0$, multiplying link zero by a central element acts only on $W$. The sector $p$ is therefore exactly the N-ality of the Peter–Weyl representation of $W$, with the input's convention. Moving the cut to another link without tracking the fermionic lift can obscure this identification at even rank.

Equation (4) should not be naively passed to a fixed continuum free-Fock representation. Its connection $\bar S$ has a sawtooth charge smearing, with Fourier coefficients proportional to $1/n$. The free-vacuum norm of that smeared current diverges logarithmically. The finite formula is exact, but a continuum connection requires a different trivialization or renormalized construction.

There is an exact finite-$M$ cancellation in a constant-Cartan trivialization. Write $W=e^{i\phi}$, $V=e^{i\phi/M}$, take $a_j=V^{-(j-1)}$ for $1\leq j\leq M-1$ and $a_0=V^{-(M-1)}$, and put

$$
b_j=\frac{j-1}{M}\ (j\geq1),\qquad b_0=\frac{M-1}{M},\qquad B=\sum_jb_jQ_j^{\mathrm{Cartan}}.
$$

Conjugation by the fermionic rotation $\mathcal U=e^{-i\phi\cdot B}$ makes all link matrices equal to $V$. With this convention it shifts the radial electric derivative by $R\mapsto R+B$. The Cartan component of the tree connection obeys

$$
\bar S+B=\frac{M-1}{M}\sum_jQ_j^{\mathrm{Cartan}}=0
$$

on the residual Cartan Gauss constraint. Thus the sawtooth term cancels **before** the cutoff is removed. The radial rotor is ordinary in this local gauge. Weyl, center, and large-gauge gluing still have to be included; their full treatment is recorded separately in [holonomy-gluing.md](holonomy-gluing.md).

## A continuum current theorem

First work at trivial holonomy on a fixed continuum free-Majorana Fock space. Let $d=N^2-1$ and $\kappa=N/2$. With the fundamental trace normalization of the input, the two commuting chiral current algebras obey

$$
[J_m^A,J_n^B]=if^{ABC}J_{m+n}^C+\kappa m\delta^{AB}\delta_{m+n,0},
$$

and the same relation for $K_n^A$. Put

$$
E=L_0+\bar L_0,
\qquad
L_0=\frac{J_0^2+2\sum_{n>0,A}J_{-n}^AJ_n^A}{2N},
\tag{5}
$$

with the analogous formula for $\bar L_0$. This is the free-adjoint Sugawara identity; the affine level is $N$, and its central charge is $d/2$, matching the chiral free Majoranas. Ramond zero modes only change finite lowest weights; using $E+1$ absorbs them.

Define the vector charge mode and its scalar-subtracted Coulomb form by

$$
Q_n=J_n+K_{-n},
\qquad
V_K=\sum_{n=1}^K\frac{\sum_AQ_{-n}^AQ_n^A-\kappa dn}{n^2}.
\tag{6}
$$

The subtracted term is the vacuum contraction, a scalar independent of the gauge flux label. Its sum is $\kappa d H_K$, where $H_K=\sum_{n=1}^K1/n$.

For $\psi$ in the free-energy form domain, write

$$
a_n=\sum_A\|J_n^A\psi\|^2,
\qquad b_n=\sum_A\|K_n^A\psi\|^2,
\qquad e=\langle\psi,E\psi\rangle.
$$

Sugawara gives $\sum a_n\leq N\langle L_0\rangle$ and $\sum b_n\leq N\langle\bar L_0\rangle$. For

$$
C_n=\sum_AJ_{-n}^AK_{-n}^A,
$$

the CAR-induced current commutator and Cauchy–Schwarz give

$$
|\langle C_n\rangle|
\leq\sqrt{a_n}\sqrt{b_n+\kappa dn\|\psi\|^2}.
\tag{7}
$$

After reordering the left current, the summand in (6) is $A_n+B_n+C_n+C_n^\dagger$, with $\langle A_n\rangle=a_n$ and $\langle B_n\rangle=b_n$. For $K>R\geq1$, weighted Cauchy–Schwarz therefore yields the explicit tail bound

$$
\boxed{
|\langle\psi,(V_K-V_R)\psi\rangle|
\leq\frac{2N}{(R+1)^2}e
+2\sqrt{N\kappa d\,S_3(R)e}\,\|\psi\|,
\quad S_3(R)=\sum_{n>R}n^{-3}.
}
\tag{8}
$$

For example, the cross term is bounded by

$$
\sum_{n>R}\frac{|\langle C_n\rangle|}{n^2}
\leq\frac{N}{2(R+1)^2}e
+\sqrt{N\kappa d\,S_3(R)e}\,\|\psi\|,
$$

and the two diagonal terms contribute at most $Ne/(R+1)^2$. Since $S_3(R)\leq1/(2R^2)$, the tail tends to zero in relative-form norm with respect to $E+1$.

This is stronger than power counting: it controls matrix elements in arbitrary finite-energy states, including the pair-creation terms.

## Lower bound and heat trace

The low modes retain their original positivity:

$$
V_R\geq-\kappa dH_R.
\tag{9}
$$

Set

$$
b_R=\frac{2N}{(R+1)^2}+\sqrt{N\kappa d\,S_3(R)}.
$$

By $2\sqrt e\|\psi\|\leq e+\|\psi\|^2$, (8) is bounded by $b_R\langle E+1\rangle$. For every fixed $\alpha>0$, choose $R$ with $\alpha b_R\leq1/2$. Then, uniformly in $K$,

$$
E+\alpha V_K\geq\frac12E-C_{\alpha,N},
\qquad C_{\alpha,N}=\alpha(\kappa dH_R+b_R).
\tag{10}
$$

The forms share domain $D(E^{1/2})$ and converge in its relative-form norm. Their upper bounds and (10) make their form norms equivalent to that of $E+1$. They therefore define a semibounded self-adjoint limit, with norm-resolvent convergence and compact resolvent. The min–max principle gives

$$
\operatorname{Tr}e^{-\beta(E+\alpha V_K)}
\leq e^{\beta C_{\alpha,N}}\operatorname{Tr}e^{-\beta E/2}<\infty
\tag{11}
$$

uniformly in $K$. A fixed finite-energy trial vector also bounds the ground energies from above, so the corresponding excitation heat traces are uniformly bounded.

With Fourier charge $Q_n=\int_0^Ldx\,e^{-2\pi inx/L}\rho(x)$, the physical coefficients are $H_F=(2\pi/L)E$ and $H_C=(g^2L/4\pi^2)V$ for the nonzero modes. Thus $\alpha=(gL)^2/(8\pi^3)$ in this convention. The estimate works for every finite $gL$ by increasing the finite splitting scale $R$; no small-volume assumption is used.

The full interaction need not be infinitesimally form bounded: low current oscillators can produce an energy-sized positive contribution. What is small is the high tail; positivity handles the finitely many remaining modes. This distinction is essential.

## Positive mass through its own free vacuum

A mass term must not be inserted by assuming a common affine form domain with the massless Hamiltonian; [spectral-bridge.md](spectral-bridge.md) records the ultraviolet failure of that approach. Instead use the massive quasiparticle Fock description from the start.

At fixed $m,L$, let $U$ be the one-particle Bogoliubov rotation from the massless polarization to the massive one. At large momentum its off-diagonal angle is $O(m/|k|)$, so $U-1$ is Hilbert–Schmidt after treating finitely many low modes separately. This bound is uniform over a compact holonomy alcove at fixed positive $m$; its constants need not be uniform as $m\downarrow0$.

Let $A_n^A$ be the bounded one-particle shift/color matrix defining the vector density mode. Then

$$
\Delta A_n^A=U^\dagger A_n^AU-A_n^A,
\qquad
\|\Delta A_n^A\|\leq2\|A_n^A\|,
\qquad
\|\Delta A_n^A\|_{\mathrm{HS}}
\leq2\|A_n^A\|\|U-1\|_{\mathrm{HS}}.
\tag{12}
$$

These bounds are uniform in $n$. The corresponding quadratic CAR operator $\Delta Q_n^A$ has the energy bound

$$
\|\Delta Q_n^A\psi\|\leq C_{N,mL}\|(E+1)^{1/2}\psi\|.
\tag{13}
$$

Here are the ingredients that make (13) stronger than a crude particle-number bound. For finitely many species on a one-dimensional circle, Pauli filling implies

$$
\mathcal N^2\leq C_N(E+1).
$$

The number-preserving quadratic part obeys $\|d\Gamma(B)\psi\|\leq\|B\|\|\mathcal N\psi\|$. For the pair part, put an antisymmetric Hilbert–Schmidt kernel into canonical blocks and write $\Delta^\dagger=\sum_jb_j a_{2j-1}^\dagger a_{2j}^\dagger$. Then

$$
\|\Delta\psi\|^2\leq\Big(\sum_j|b_j|^2\Big)\langle\mathcal N/2\rangle,
\qquad
\|\Delta^\dagger\psi\|^2\leq\Big(\sum_j|b_j|^2\Big)\langle\mathcal N/2+1\rangle.
\tag{14}
$$

The first follows from Cauchy–Schwarz and $\sum_jn_{2j-1}n_{2j}\leq\mathcal N/2$; the second follows by commuting $\Delta$ past $\Delta^\dagger$. Equations (12)–(14) prove (13). For nonzero Fourier mode the Bogoliubov transformation contributes no scalar one-point term, because it preserves momentum.

Now compare the Coulomb forms using $Q_n+\Delta Q_n$. The square of $\Delta Q_n$ contributes a tail bounded by $C R^{-1}\langle E+1\rangle$. For the cross term, use

$$
\|Q_n\psi\|\leq\sqrt{a_n}+\sqrt{b_n}+\sqrt{\kappa dn}\,\|\psi\|.
$$

The excitation pieces sum with $\sum_{n>R}n^{-4}=O(R^{-3})$, while the vacuum piece sums with $\sum_{n>R}n^{-3/2}=O(R^{-1/2})$. Consequently the massive correction obeys

$$
|\Delta V_{>R}[\psi]|\leq C_{N,mL}R^{-1/2}\langle\psi,(E+1)\psi\rangle.
\tag{15}
$$

The change in vacuum contraction before the $n^{-2}$ weight is at most $O(\sqrt n)$, by the same bound on $Q_n\Omega$ and $\Delta Q_n\Omega$. Its weighted sum converges. The leading Coulomb logarithm is therefore the same scalar as in (6). The separate free massive vacuum energy has its usual mass-dependent scalar subtraction; this argument never treats the bare mass operator as relatively form bounded.

The diagonal massive excitation energy is comparable to $E+1$ at fixed $m,L$, so the positivity/high-tail construction and heat-trace estimate extend to this massive current comparison model.

### Connection after massive dressing

The positive-mass rotation also permits a concrete comparison of the holonomy kinetic forms. For one shifted physical momentum $q$ in the principal branch, the staggered free dispersion and diagonalizing angle are

$$
\epsilon_a(q)=\sqrt{a^{-2}\sin^2(aq)+m^2\cos^2(aq)},
\qquad \tan(2\vartheta_a(q))=ma\cot(aq).
$$

Choose the angle continuously through $q=0$ for $m>0$, treating the finite low-mode polarization choice separately. Then

$$
\left|\partial_q\vartheta_a(q)\right|
=\frac{ma^2}{2[\sin^2(aq)+m^2a^2\cos^2(aq)]}
\leq C\frac{m}{q^2+m^2}
\tag{15a}
$$

uniformly for sufficiently small $a$ and $|aq|\leq\pi/2$. To see this, use $\sin(aq)\geq2|aq|/\pi$ and $\cos^2(aq)\geq1/2$ when $|aq|\leq\pi/4$, and use $\sin^2(aq)\geq1/2$ on the remaining branch. The angle itself is bounded by $C\min(1,m/|q|)$ relative to the fixed massless polarization away from its finitely many zero modes.

Dominated summation now gives convergence of both $U_a(h)$ and its first holonomy derivatives to their continuum values in Hilbert–Schmidt norm, uniformly over bounded shifts at fixed $m>0$. Locally choose compatible normal-ordered phases for the Fock implementers. Applying the quadratic CAR estimate to their logarithmic derivatives yields

$$
\|(\mathcal A_a-\mathcal A)\psi\|
\leq\varepsilon_a\|(E+1)^{1/2}\psi\|,
\qquad \varepsilon_a\to0,
$$

and $\|\mathcal A\psi\|\leq C\|(E+1)^{1/2}\psi\|$. Scalar Berry terms, if present in another local phase convention, must be transformed with the section and not discarded.

Therefore the massive dressed rotor forms converge relative to the combined form $\| (\partial_h+\mathcal A)\psi\|^2+\langle E+1\rangle$. They also retain coercivity: from

$$
\|\partial_h\psi\|^2
\leq2\|(\partial_h+\mathcal A)\psi\|^2+2C^2\langle E+1\rangle
$$

one obtains, for each $c>0$, constants $\delta,c',C'>0$ such that

$$
\|(\partial_h+\mathcal A)\psi\|^2+c\langle E\rangle
\geq\delta\|\partial_h\psi\|^2+c'\langle E\rangle-C'\|\psi\|^2.
\tag{15b}
$$

This gives a direct compactness route on each gauge chart, without requiring a heat-kernel construction for an infinite-rank connection. Patching the local domains requires the global gluing maps; the local calculation by itself does not establish their cutoff compatibility.

## Holonomy and the soft mode

For a constant Cartan gauge write $W=e^{2\pi ih}$, with $h$ in a compact Weyl alcove and root phases $\nu_\alpha=\alpha(h)\in[-1,1]$. The inverse covariant derivative gives hard-mode color kernels

$$
F_n(h)=(n+\operatorname{ad}h)^{-2},\qquad n\geq2.
\tag{16}
$$

Uniformly over the alcove,

$$
\|F_n(h)\|\leq4n^{-2},
\qquad
\|F_n(h)-n^{-2}\mathbf1\|\leq C_Nn^{-3}.
\tag{17}
$$

The weighted version of (7) gives the same vanishing hard tail, with enlarged constants. Reordering the left currents produces a scalar $\kappa n\operatorname{Tr}F_n(h)$ and a term linear in the zero current. Since $\operatorname{Tr}(\operatorname{ad}h)=0$,

$$
\kappa n\operatorname{Tr}F_n(h)-\frac{\kappa d}{n}=O_N(n^{-3}).
\tag{18}
$$

The zero-current coefficient is also $O_N(n^{-3})$, because the scalar part of $F_n$ contracts trivially with $f^{ABC}$. Sugawara controls its form by $C_Nn^{-3}\sqrt{\langle E\rangle}\|\psi\|$. Hence subtracting the **same** scalar logarithm $\kappa dH_K$ leaves a hard-mode tail small in relative-form norm uniformly in $h$. The massive dressing estimate (15) remains uniform in $h$ at fixed $m>0$.

The finitely many modes with $|n|\leq R$ must be kept as their original positive Coulomb forms. Their denominators can approach zero at Weyl walls. Subtracting their holonomy-dependent vacuum contractions would create artificial negative singularities and is unnecessary. At an exact covariant zero mode, Gauss law imposes the corresponding charge constraint instead of applying an inverse. These positive soft forms may have an $h$-dependent domain; the uniform ultraviolet lower bound does not require a uniform upper bound on them.

For reference, spreading the finite-lattice holonomy uniformly gives the covariant difference eigenvalue $1-\exp[-2\pi i(n+\nu_\alpha)/M]$. Its rescaled positive kernel is

$$
F_{M,n}(\nu)=\frac{(\pi/M)^2}{\sin^2(\pi(n+\nu)/M)}.
$$

On the principal range $|n+\nu|\leq M/2$,

$$
\frac1{(n+\nu)^2}\leq F_{M,n}(\nu)
\leq\frac{\pi^2}{4(n+\nu)^2}.
\tag{19}
$$

Thus the lattice kernel itself satisfies the needed hard-mode domination. What is not supplied by (19) is the matching current-algebra estimate for the finite staggered band, including its wrap terms and branch-mixing modes.

## Heat trace with a gauge coordinate

There is a useful consequence once the continuum holonomy bundle and positive rotor form are constructed. Suppose the ultraviolet estimate yields, at each finite current cutoff,

$$
\widehat H_K\geq K^\nabla+cH_{\mathrm{free}}(h)-C,
\qquad c>0,
\tag{20}
$$

where $K^\nabla$ is a nonnegative unitary-connection Laplacian on the compact gauge coordinate and the remaining soft forms are positive. Matrix heat-kernel domination and Golden–Thompson then give

$$
\operatorname{Tr}e^{-\beta\widehat H_K}
\leq e^{\beta C}\int dh\,K_\beta^{\mathrm{scalar}}(h,h)
\operatorname{Tr}_{\mathrm{fiber}}e^{-\beta cH_{\mathrm{free}}(h)}.
\tag{21}
$$

The free fermion trace on the right is uniformly finite over a compact alcove: outside finitely many modes, $|n+\nu|\geq|n|/2$, so it is bounded by a convergent product of $1+e^{-c'\beta|n|}$ with fixed species multiplicity. Flux line-bundle monodromy does not change the local domination bound. Smooth trial sections supported away from soft singularities then give the sector upper-energy bound needed to turn (21) into an excitation-trace bound, as in [continuum-construction.md](continuum-construction.md).

Equation (21) is a proved comparison argument under the displayed geometric hypotheses, not a completed construction of the non-Abelian continuum bundle. In particular, the divergent tree-gauge connection after (4) must not be silently substituted for $K^\nabla$ in (20). A constant-gauge formulation, with its Weyl-wall domain and large-gauge transition maps, still has to be specified and matched to the finite lattice.

## Remaining identification

This work establishes an actual high-frequency estimate rather than only a list of desired hypotheses. It shows that the continuum current Coulomb vacuum divergence is scalar and that the excitation-dependent remainder has a small hard tail, including at positive mass and uniformly in bounded holonomy shifts. Low modes are handled by positivity, not by a false small-coupling assumption.

For the input regulator, the remaining step is to embed its finite fermion bands into this quasiparticle representation and prove that their density modes, vacuum contractions, and holonomy rotor forms converge with the same uniform bounds. The finite staggered currents do not obey the full affine algebra exactly; the artificial band edge and the momentum-$\pi$ branch-mixing terms require explicit estimates. The kernel bound (19) is useful but does not remove those terms. No conclusion about the subsequent thermodynamic or small-mass limit follows from the finite-circle comparison model alone.
