# Uniform mass-form bound at a physical scale

Date: 2026-10-29. Status: a uniform-in-circumference hybrid-frame estimate for the constructed continuum forms, using the weighted CAR estimate of [extensive-stability.md](extensive-stability.md) and the companion [electric-response estimate](electric-mass-response.md). It supplies the uniform hypotheses in [bulk-response.md](bulk-response.md), within the same imported continuum-construction chain. The resulting bulk slope may still be zero and is not identified with the sine profile.

## Result

Fix $N$. There are constants $\eta_N,C_N,b_N>0$ such that the following holds for $g>0$, $L\ge g^{-1}$, and $|m|<\eta_Ng$. Use one local scalar subtraction with fixed physical reference scale $Q=g$. There is a common positive form $\mathcal R_L$, independent of $m$ and the center sector, for which

$$
H_{N,L}^{\mathrm{loc}}(m,g)+C_Ng^2L\ge b_N\mathcal R_L,
\qquad
|E_{N,k}^{\mathrm{loc}}(L;m,g)|\le C_Ng^2L,
\tag{1}
$$

and the conjugated forms obey

$$
\boxed{\quad
|\partial_m q_m[\psi]|
\le\frac{C_N}{g}\big(\mathcal R_L[\psi]+g^2L\|\psi\|^2\big),
\qquad
|\partial_m^2q_m[\psi]|
\le\frac{C_N}{g^2}\big(\mathcal R_L[\psi]+g^2L\|\psi\|^2\big).
\quad}
\tag{2}
$$

The second estimate is absolute, hence stronger than the upper second-form bound needed for semiconcavity. These are form bounds on a common domain. No lower bound on a many-body excitation gap is used.

The variational implication in [bulk-response.md](bulk-response.md), together with positive-mass thermodynamic limits and the exact massless equality in [ramond-current-factor.md](ramond-current-factor.md), then gives

$$
0\le D_{N,k}(L;m,g)\le C_NgmL,
\qquad
0\le T_{N,k}(m,g)\le C_Ngm,
\tag{3}
$$

and a finite nonnegative limit of $T_{N,k}(m,g)/(gm)$ as $m/g\downarrow0$. Those consequences use the separately supplied thermodynamic argument; they do not follow from the ultraviolet estimates alone.

## Smooth reference vacuum

It is useful to replace the compact high-mode cutoff in [mass-domain.md](mass-domain.md) by a rational coordinate. First choose an auxiliary momentum-dependent mass profile

$$
b_Q(p)=\frac{Q^3}{p^2+Q^2},
\qquad
h_b(p)=p\sigma_3+b_Q(p)\sigma_1.
\tag{4}
$$

Its positive energy $\varepsilon_b(p)$ is comparable to $\sqrt{p^2+Q^2}$ and is bounded below by $cQ$. Let $P_b(p)$ be its negative-energy polarization and let $F_b$ count its quasiparticle excitations. This is a comparison operator and coordinate choice; no nonlocal mass profile is added to the Hamiltonian in the problem.

For $QL\ge1$, uniformly in bounded holonomy shifts,

$$
Q\mathcal N\le C_NF_b,
\qquad
\mathcal E\le C_NLF_b,
\qquad
\sum_p|b_Q(p)|\le C_NQ^2L.
\tag{5}
$$

Here $\mathcal N$ is quasiparticle number and $\mathcal E$ is the auxiliary chiral grade. The last estimate makes the quadratic difference between the physical massless free Hamiltonian and the reference free Hamiltonian bounded, with norm $O(Q^2L)$. In contrast to a constant reference mass, $b_Q(p)$ decays as $p^{-2}$, so its vacuum is in the massless free-energy form domain. Its low-momentum smoothing still occurs at the physical scale $Q$.

## Rational mass coordinate

Set

$$
f_Q(p)=\frac p{p^2+Q^2},\qquad
\theta_m(p)=\frac12\arctan[m f_Q(p)],
\qquad U_m(p)=e^{-i\sigma_2\theta_m(p)}.
\tag{6}
$$

We restrict, for definiteness, to $|m|\le Q/4$. Since $\|f_Q\|_\infty=1/(2Q)$, all coefficient functions are holomorphic on a larger fixed complex mass disk. At high momentum, (6) has the same leading angle $m/(2p)$ as the exact massive diagonalization. Its failure to diagonalize is trace class rather than ultraviolet divergent.

Indeed, direct multiplication gives

$$
U_m^{-1}(p)(p\sigma_3+m\sigma_1)U_m(p)
=a_m(p)\sigma_3+c_m(p)\sigma_1,
\tag{7}
$$

where

$$
a_m(p)=\frac{p+m^2f_Q(p)}{\sqrt{1+m^2f_Q(p)^2}},
\qquad
c_m(p)=\frac{mQ^2}{(p^2+Q^2)\sqrt{1+m^2f_Q(p)^2}}.
\tag{8}
$$

For real $m$, $a_m(p)$ has the sign of $p$ and $|a_m(p)|\ge|p|$. The residual pairing coefficient $c_m$ is absolutely summable, with $\sum_p|c_m(p)|\le C|m|QL$. Its first two mass derivatives have sums bounded by $CQL$ and $CL$ respectively.

More explicitly, put $s_m(p)=a_m(p)/p$, using its continuous value at $p=0$. Then $s_m\ge1$ and

$$
a_m\sigma_3+c_m\sigma_1
=s_m h_b+(c_m-s_m b_Q)\sigma_1.
\tag{8a}
$$

The first term is diagonal in the reference quasiparticles, with excitation energy at least $F_b$. The second is trace class and has quadratic CAR norm $O(Q^2L)$. This identity proves the free lower bound used below without assuming that a signed low-momentum energy is positive.

The actual physical Fock frame is the reference $P_b$ frame followed by $U_m$. Its polarization, denoted $P_m^{\mathrm{hyb}}$, obeys

$$
\sum_p\|P_m^{\mathrm{hyb}}(p)-P_{\mathrm{chiral}}(p)\|_{\mathrm{HS}}^2
\le C_NQL,
\qquad
\sum_p\|\partial_pP_m^{\mathrm{hyb}}(p)\|_{\mathrm{HS}}^2
\le C_NL/Q.
\tag{9}
$$

The first follows from the $p^{-3}$ reference angle and the $m/p$ high angle. The second follows from smoothing on scale $Q$ and $\partial_p\theta_m=O(m/p^2)$ at high momentum. Both are uniform for $|m|\le Q/4$ and on the closed holonomy alcove.

The common-domain and center-lift argument in [mass-domain.md](mass-domain.md) applies to (6): its high asymptotic is unchanged, its momentum derivatives are summable, and its finite free residual is now a bounded quadratic operator. Its generator remains in the $-i\sigma_2$ direction, so no mass-dependent center phase is introduced. The reference profile (4) is positive at every finite momentum and has the same calibrated vacuum-line center character as a positive constant mass.

## Uniform stability

The weighted CAR proof of [extensive-stability.md](extensive-stability.md) uses a gapped comparison excitation energy, a bounded polarization change whose Hilbert–Schmidt square is extensive, and a smooth bound on the vacuum contraction. It does not require the comparison gap to equal the physical mass parameter.

Here (5) and (9) supply those inputs with $Q$ in place of that gap and $\mu=C_NQL$. If

$$
Q_n(m)=J_n+K_n^\dagger+\Delta_n(m),
$$

then, for a smooth high-frequency weight $w_R(n)=\chi(n/R)/n^2$,

$$
\sum_nw_R(n)\big(\|\Delta_n\psi\|^2+\|\Delta_n^\dagger\psi\|^2\big)
\le C_N\left[
\frac{\langle\mathcal N\rangle}{R}
+\frac{QL\langle\mathcal N\rangle}{R^2}
+\frac{QL}{R}\|\psi\|^2\right].
\tag{10}
$$

The polarization derivative in (9) also gives the vacuum contraction estimate

$$
v_{m,L}^{\mathrm{hyb}}(q)
\le C_NL\min\{q^2/Q,|q|\}.
\tag{11}
$$

It is the difference of polarizations at momenta separated by the **covariant** charge momentum $q$. Thus its $q^2$ cancellation remains valid at a soft root momentum and a Weyl wall.

Choose a physical current splitting scale $\Lambda=B_NQ$ and put $R=\Lambda L/(2\pi)$, with $B_N$ sufficiently large. Repeating the high-tail reordering estimate with (5), (9), and (10) gives

$$
H_{C,>\Lambda}^{\mathrm{ren}}
\ge-\epsilon F_b-C_{N,\epsilon,g/Q}Q^2L,
\tag{12}
$$

provided $\Lambda\ge C_Ng^2/(Q\epsilon)$. The low positive Coulomb form is retained. Its vacuum scalar costs at most

$$
C_Ng^2L[1+\log_+(\Lambda/Q)]
\tag{13}
$$

by (11). These are the same physical-scale estimates as before, with constants now uniform at $m=0$.

The free form from (7)–(8), expressed in the $P_b$ quasiparticle coordinates, satisfies

$$
H_F^{\mathrm{loc}}(m)\ge cF_b-C_NQ^2L.
\tag{14}
$$

At high momentum its diagonal part dominates the massless energy. The bounded reference mass profile and the residual pairing in (8) cost $O(Q^2L)$. Low momenta occupy only $O(QL)$ modes with energies $O(Q)$ and can be absorbed in the same scalar bound.

Combining (12)–(14), and retaining the rotor $K_m$ and the low positive electric form $V_{<,m}^+$, gives

$$
H^{\mathrm{loc}}(m,g)
\ge K_m+c'F_b+V_{<,m}^+-C_Ng^2L,
\qquad Q=g.
\tag{15}
$$

For a sector upper bound, multiply the hybrid vacuum by a fixed regular-interior holonomy bump and project over its disjoint center orbit. Its free expectation is $O(Q^2L)$. Equation (11) controls the low electric expectation; the high subtracted scalar is extensive by (9). The vacuum holonomy derivative has squared norm $O((QL)^{-1})$, while the bump derivative costs $O(g^2L)$. This gives the upper bound in (1), uniformly in $k$ and $|m|\le Q/4$.

## Local scalar convention

Use a physical ultraviolet momentum cutoff $P$ and a fixed reference scale $Q$. The Coulomb subtraction is proportional to $g^2L\log(P/Q)$, with the coefficient already fixed in the current construction; it is independent of $m$. The free mass subtraction is

$$
-\frac{(N^2-1)Lm^2}{4\pi}\log(P/Q).
\tag{16}
$$

Mass-independent vacuum terms are subtracted in the same local convention. These are auxiliary scalar subtractions common to every sector; they do not modify the spectral differences in the problem.

After (16), the remaining free scalar and its first two derivatives have bounds $C_NQ^{2-r}L$, $r=0,1,2$. This follows by scaling $p=Qt$ in the convergent remainder after its $1/|p|$ quadratic term is removed. The shifted grid error is $O(Q^{1-r})$, absorbed when $QL\ge1$. The low reference terms are finite smooth matrices with the same scaling.

The Coulomb vacuum remainder is bounded on a fixed complex disk $|m|<cQ$ by $C_Ng^2L$: (11) controls its low part, while (9) and the current-vacuum comparison control its high part. Cauchy's estimate therefore bounds its first two derivatives by $C_Ng^2L/Q^r$. A subtraction involving $\log(P/|m|)$ would obscure this analytic convention and is not used.

## Free derivative

Differentiating (8) gives, uniformly in the stated mass interval,

$$
|\partial_ma_m(p)|\le C\frac{|m||p|}{p^2+Q^2},
\qquad
|\partial_m^2a_m(p)|\le C\frac{|p|}{p^2+Q^2}.
\tag{17}
$$

Equivalently, differentiate (8a). The coefficients of its diagonal term satisfy $|s_m'|\le C|m|/Q^2$ and $|s_m''|\le C/Q^2$. The trace-class residual has first- and second-derivative trace norms at most $CQL$ and $CL$, because the extra derivatives of $s_m b_Q$ are bounded by (5). Combining these with the scalar estimate above gives

$$
|\partial_m^r q_{F,m}[\psi]|
\le C_NQ^{-r}\big(\langle F_b\rangle_\psi+Q^2L\|\psi\|^2\big),
\qquad r=1,2.
\tag{18}
$$

This estimate is for the complete free form, not just the derivative of a positive excitation dispersion.

## Rational electric primitive

The mass generator is $-i\sigma_2k_m(p)$, where

$$
k_m(p)=\partial_m\theta_m(p)
=\frac12\frac{f_Q(p)}{1+m^2f_Q(p)^2}
=\frac14\left[
\frac p{p^2+Q^2+imp}+\frac p{p^2+Q^2-imp}
\right].
\tag{19}
$$

For $|m|\le Q/4$, this is a finite sum of simple resolvents $R_z(p)=(p-z)^{-1}$ with bounded coefficients and $|\operatorname{Im}z|\asymp Q$. Its first further mass derivative has one additional resolvent, with the corresponding inverse power of $Q$.

The electric connection uses a divided difference of (19), because a charge mode of momentum $q$ shifts $p$ to $p+q$. The exact identity

$$
\frac{R_z(p+q)-R_z(p)}q
=-R_z(p+q)R_z(p)
\tag{20}
$$

is the useful feature of this coordinate. It converts the mass derivative of the inverse-derivative charge into a bilinear with **two smoothed field factors**, without an $n$-dependent smoothing symbol.

Let $B_1(x)$ and $B_2(x)$ denote the first and second mass derivatives of the nonzero-mode electric field in these coordinates. The CAR bound

$$
\frac1L\sum_p|R_z(p)|^2\le C/Q
$$

and (20) imply bounded physical-space operators

$$
\|B_j(x)\|\le C_NQ^{-j},\qquad j=1,2,
\tag{21}
$$

uniformly in $L$, the holonomy, and the state. Their Fourier coefficients $B_{j,n}=\int_0^Le^{-iq_nx}B_j(x)dx$ therefore obey

$$
\sum_n\|B_{j,n}\psi\|^2
\le C_NL^2Q^{-2j}\|\psi\|^2.
\tag{22}
$$

The underlying one-particle Fourier kernels $b_{j,n}$ also have the sharper estimates

$$
\|b_{j,n}\|\le\frac{C_N}{Q^j(Q+|q_n|)},
\qquad
\|b_{j,n}\|_{\mathrm{HS}}^2
\le\frac{C_NL}{Q^{2j-1}(Q^2+q_n^2)}.
\tag{23}
$$

For $j=1$ these are the supremum and discrete convolution bounds for $R_z(p+q)R_z(p)$; $j=2$ supplies another inverse power of $Q$. Unitary frame factors preserve them. Covariant color transfers use the same physical $q_n$, so (20) is regular at a Weyl wall.

## Electric cross term

The first electric derivative is the symmetrized cross term $g^2\int E_mB_1$. The second is $g^2\int(B_1^2+E_mB_2)$ with the same symmetric interpretation. The $B_1^2$ term is bounded by $C_Ng^2L/Q^2$ from (21).

For the retained low positive electric modes, Cauchy–Schwarz and (21) give

$$
|g^2\langle E_{<},B_j\rangle|
\le C_NQ^{-j}\big(V_{<,m}^+[\psi]+g^2L\|\psi\|^2\big),
\qquad Q\asymp g.
\tag{24}
$$

The ultraviolet electric field cannot be inserted into this raw Cauchy–Schwarz estimate. Instead write its charge as $J_n+K_n^\dagger+\Delta_n$ and use the explicit Wick decomposition.

The annihilating current parts are bounded by Sugawara, (22), and $n>R$:

$$
\left|g^2\sum_{n>R}\frac{\langle J_n\psi,B_{j,n}\psi\rangle}{2\pi n}\right|
\le\frac{C_Ng^2}{\Lambda Q^j}
\sqrt{L\langle F_b\rangle+1}\,\|\psi\|.
\tag{25}
$$

The same estimate applies after moving the annihilating $K_n$ to the right. The correction $\Delta_n$ is controlled by (10) and (22), giving

$$
C_N\frac{g^2L}{Q^j}
\left[
\frac{\langle\mathcal N\rangle}{R}
+\frac{QL\langle\mathcal N\rangle}{R^2}
+\frac{QL}{R}\|\psi\|^2
\right]^{1/2}\|\psi\|.
\tag{26}
$$

It remains to retain the commutator created by moving $K_n$. Its quadratic part has the operator and Hilbert–Schmidt bounds in (23). Therefore its number and pair expectations, summed with $n^{-1}$, are bounded by

$$
\frac{C_Ng^2}{\Lambda}
\left[
\frac{\langle\mathcal N\rangle}{Q^j}
+\frac{\sqrt{L(\langle\mathcal N\rangle+\|\psi\|^2)}}{Q^{j-1/2}}\|\psi\|
\right].
\tag{27}
$$

Its scalar is also retained. The auxiliary current pairing kernel has Hilbert–Schmidt norm $O(\sqrt n)$, while (23) controls the second kernel. The resulting $n^{-3/2}$ series is summable and costs at most

$$
\frac{C_Ng^2L}{Q^{j-1}\sqrt{Q\Lambda}}\|\psi\|^2.
\tag{28}
$$

Equations (25)–(28) control the complete high cross term, including its vacuum contribution; no divergent pointwise electric variance has been discarded. With $R=\Lambda L/(2\pi)$, $\Lambda=B_NQ$, and $\mathcal N\le CF_b/Q$, they imply

$$
|g^2\langle E_{>},B_j\rangle^{\mathrm{ren}}|
\le C_NQ^{-j}\big(\langle F_b\rangle+Q^2L\|\psi\|^2\big),
\qquad Q=g.
\tag{29}
$$

The sums and their derivatives converge before the ultraviolet cutoff is removed. The common Coulomb subtraction is mass independent, so it contributes no derivative; alternative finite vacuum conventions are covered by the scalar bounds above.

## Rotor and fixed reference form

The radial connection is the CAR lift of a holonomy derivative of (6). The corresponding momentum derivatives are absolutely summable, giving

$$
\|\partial_m\mathcal A_m\|\le C_N/Q,
\qquad
\|\partial_m^2\mathcal A_m\|\le C_N/Q^2.
\tag{30}
$$

Expanding the squared radial derivative, whose physical coefficient is proportional to $g^2L$, proves

$$
|\partial_m^r K_m[\psi]|
\le C_NQ^{-r}\big(K_m[\psi]+g^2L\|\psi\|^2\big),
\qquad r=1,2,\quad Q=g.
\tag{31}
$$

Integrating (21) and (30) in mass also compares the positive reference forms at different masses. For $|m|\le Q/4$,

$$
F_b+K_m+V_{<,m}^+
\le2(F_b+K_0+V_{<,0}^+)+C_Ng^2L,
\tag{32}
$$

and conversely with $m$ and $0$ exchanged. The low-frequency projection is a contraction in the squared electric norm, so (22) controls its change without a per-mode factor. The wall domain is unchanged because the divided difference (20) removes the soft pole exactly.

Set

$$
\mathcal R_L=F_b+K_0+V_{<,0}^+.
$$

Equations (15), (32), and the sector trial bound give (1). Equations (18), (24), (29), (31), and the scalar bounds give (2) with this fixed reference form. All estimates apply first on the finite-mode regular-interior core and extend by the uniform bounds and the common-domain closure. The finite number of root types and center sectors is absorbed in $C_N$.

## Consequence and remaining task

The first derivative bound gives a uniform ground-energy Lipschitz constant $C_NgL$. The second gives uniform semiconcavity after division by $L$. The precise variational passage, including existence of a common massless bulk density and finite right derivatives of the individual sector densities, is supplied in [bulk-response.md](bulk-response.md). It never interchanges the thermodynamic limit with the fixed-circle derivatives.

Combining that passage with the already established nonnegative sector ordering gives (3) and finite nonnegative leading coefficients. It does not show that any coefficient is strictly positive, that all nonzero sectors have positive tension on a common interval, or that the coefficients have sine ratios. These remain the dynamical mass-overlap and vacuum-selection problem.
