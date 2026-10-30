# Extensive electric response in rational mass coordinates

Date: 2026-10-29. Status: uniform-circumference first- and second-mass form estimates for the electric term in the rational hybrid frame. The proof retains the high-current vacuum commutator and combines it before estimating. Together with the companion hybrid stability and free-response bounds, it gives an $O(gL)$ first response and an $O(L)$ second response on the low-energy family, without a volume-uniform spectral gap. It does not prove a nonzero response or a sine profile.

## Frame and result

Fix a physical scale $Q>0$, take $LQ\geq1$, and restrict $|m|\leq cQ$ for a fixed sufficiently small $c$. Use the smooth reference polarization with one-particle mass profile

$$
b_Q(p)=\frac{Q^3}{p^2+Q^2},
\qquad
h_b(p)=p\sigma_3+b_Q(p)\sigma_1,
$$

and let $F_b$ be its nonnegative excitation energy. Its gap is comparable to $Q$. The reference profile differs from the chiral step by squared Hilbert–Schmidt norm $O_N(QL)$, and its momentum derivative has squared sum $O_N(L/Q)$. These are the smooth-reference hypotheses used in the companion bulk mass bound.

Use the rational mass rotation

$$
U_m(p)=\exp[-i\sigma_2\theta_m(p)],
\qquad
\theta_m(p)=\frac12\arctan\frac{mp}{p^2+Q^2}.
\tag{1}
$$

Its high-momentum angle is $m/(2p)+O(p^{-3})$, so it removes the same ultraviolet mass-domain obstruction as the compact high/low split in mass-domain.md. All low momenta remain in smooth fixed coordinates. A mass-independent reference change of frame may be included; it does not alter the mass-derivative estimates below.

Choose a smooth physical electric split at $\Lambda=B_NQ$, with $B_N$ fixed. Let $\mathcal P_m$ denote the retained positive electric form, including the rotor and all Coulomb modes with $|q|\lesssim\Lambda$. Let $H_E^{\mathrm{loc}}(m)$ be the complete renormalized electric form in the mass coordinates (1). When $Q$ is comparable to $g$, the result is

$$
\boxed{\quad
|\partial_m H_E^{\mathrm{loc}}(m)[\psi]|
\leq C_N\left[
\frac{\langle F_b\rangle_\psi+\mathcal P_m[\psi]}Q
+QL\|\psi\|^2\right],\quad}
\tag{2}
$$

$$
\boxed{\quad
|\partial_m^2 H_E^{\mathrm{loc}}(m)[\psi]|
\leq C_N\left[
\frac{\langle F_b\rangle_\psi+\mathcal P_m[\psi]}{Q^2}
+L\|\psi\|^2\right].\quad}
\tag{3}
$$

Constants depend on the fixed ratio $g/Q$, the fixed split profile, and $N$, but not on $L$, $m$ in the displayed interval, or the flux sector. In particular, hybrid stability and a sector trial upper bound giving $\langle F_b\rangle+\mathcal P_m=O_N(Q^2L)$ imply

$$
|\langle H_E'\rangle|\leq C_NQL,
\qquad
|\langle H_E''\rangle|\leq C_NL.
\tag{4}
$$

The statement is about combined renormalized forms. The raw electric-field variance is not assumed finite.

## Resolvent factorization of the divided difference

Write the mass generator as $K_m(p)=-i\sigma_2 k_m(p)$, where

$$
k_m(p)=\partial_m\theta_m(p)
=\frac12\frac{p(p^2+Q^2)}{(p^2+Q^2)^2+m^2p^2}.
\tag{5}
$$

It is a fixed finite sum of simple resolvents $(p-z)^{-1}$. The poles are purely imaginary, their distances from the real axis are between fixed positive multiples of $Q$, and the partial-fraction coefficients are uniformly bounded for $|m|\leq cQ$. For every such resolvent,

$$
\frac{(p+q-z)^{-1}-(p-z)^{-1}}q
=-\frac1{(p+q-z)(p-z)}.
\tag{6}
$$

Thus the first-mass derivative of a covariant electric mode, obtained by dividing the charge derivative by its covariant momentum $q$, is a finite sum of bilinears with one resolvent on each fermion leg. The identity also applies at $q=0$ by continuity. It is the quantitative form of the divided-difference cancellation at a Weyl wall.

Differentiating again gives either an extra resolvent on one leg, with a uniformly bounded coefficient of the appropriate dimension, or a commutator with $K_m$, whose norm is $O(Q^{-1})$. Consequently the second derivative has one extra inverse power of $Q$ in every estimate below. Unitary momentum multipliers from the surrounding mass frame do not change the one-particle operator or Hilbert–Schmidt bounds.

## Bounded electric connection fields

Denote the first and second mass derivatives of the transformed electric field by $B_1(x)$ and $B_2(x)$. At finite cutoff these are exact quadratic CAR operators obtained by differentiating the unitary change of variables; their continuum limits are supplied by (6).

For $\eta_z(x)=[(D-z)^{-1}\Psi](x)$, CAR gives

$$
\|\eta_z(x)\|^2
\leq\frac{C_N}{L}\sum_p\frac1{|p-z|^2}
\leq\frac{C_N}Q,
\qquad LQ\geq1.
\tag{7}
$$

The bound is uniform over bounded holonomy shifts of the momentum grid. A second resolvent gives an additional $Q^{-1}$ in field norm. Equation (6) therefore proves the pointwise bounded-operator estimates

$$
\|B_j(x)\|\leq C_NQ^{-j},
\qquad j=1,2,
\tag{8}
$$

including their finite normal-order scalars. In particular,

$$
\int_0^L\|B_1(x)\psi\|^2dx
\leq C_NLQ^{-2}\|\psi\|^2.
\tag{9}
$$

This estimate uses two smoothed fermion legs. A per-current-mode estimate with only a global Hilbert–Schmidt rotation would lose the relevant volume factor.

Let $B_{j,n}=\int_0^L e^{-2\pi inx/L}B_j(x)dx$. Parseval gives

$$
\sum_n\bigl(\|B_{j,n}\psi\|^2+\|B_{j,n}^{\dagger}\psi\|^2\bigr)
\leq C_NL^2Q^{-2j}\|\psi\|^2.
\tag{10}
$$

## Fourier kernel bounds

Let $\mathsf b_{j,n}$ be the one-particle quadratic kernel of $B_{j,n}$, and let $q=(2\pi n+\alpha(h))/L$ in a root component. Products of the resolvents in (6) obey

$$
\|\mathsf b_{j,n}\|
\leq\frac{C_N}{Q^j(Q+|q|)},
\qquad
\|\mathsf b_{j,n}\|_{\mathrm{HS}}^2
\leq\frac{C_NL}{Q^{2j-1}(Q^2+q^2)}.
\tag{11}
$$

For $j=1$, the Hilbert–Schmidt estimate is the shifted discrete version of the Lorentzian convolution

$$
\int_{\mathbb R}\frac{dp}{(p^2+Q^2)((p+q)^2+Q^2)}
\leq\frac{C}{Q(Q^2+q^2)}.
$$

When $LQ\geq1$, shifted mesh sums satisfy the same bound multiplied by $L$, with a fixed constant. The operator bound follows by maximizing the two resolvent factors. The extra factor for $j=2$ follows from the differentiated factorization described after (6). These estimates hold uniformly in the Cartan alcove.

## The low electric cross term

Keep the low electric modes as their original positive squares, including the rotor and every mode that can become a covariant zero mode. Their projection $E_{m,<}$ satisfies

$$
\int\|E_{m,<}(x)\psi\|^2dx
\leq C_Ng^{-2}\mathcal P_m[\psi].
$$

Cauchy–Schwarz with (8) gives

$$
\left|g^2\operatorname{Re}\int
\langle E_{m,<}(x)\psi,B_j(x)\psi\rangle dx\right|
\leq\frac{C_Ng}{Q^j}
\sqrt{L\mathcal P_m[\psi]}\,\|\psi\|.
\tag{12}
$$

No ultraviolet subtraction is needed inside this finite physical momentum band. The formula is also uniform at a Weyl wall because the divided difference (6) has already canceled its denominator. The Cartan zero electric mode is covered by the rotor term; its mass connection is the same zero-transfer limit.

## The high electric cross term

For normalized $\psi$, put $F=\langle F_b\rangle$ and $n_\psi=\langle\mathcal N\rangle$. The smooth reference gap and Pauli counting give

$$
n_\psi\leq C_NF/Q,
\qquad
\langle\mathcal E+1\rangle\leq C_N(LF+1).
\tag{13}
$$

In the reference quasiparticle CAR, decompose the physical current into auxiliary chiral currents and a correction,

$$
Q_n(m)=J_n+K_n^{\dagger}+\Delta_n(m),
\qquad n>0.
\tag{14}
$$

The auxiliary currents have the usual Sugawara bound

$$
\sum_{n>0}\bigl(\|J_n\psi\|^2+\|K_n\psi\|^2\bigr)
\leq C_N(LF+1).
$$

The correction has one momentum-smoothed leg of squared smoothing norm $\mu\leq C_NQL$. For a smooth high-frequency weight starting at $R\asymp\Lambda L$, the weighted-CAR lemma of extensive-stability.md gives

$$
\sum_{n>R}\frac{\|\Delta_n\psi\|^2+\|\Delta_n^\dagger\psi\|^2}{n^2}
\leq C_N\left[
\frac{n_\psi}{R}+\frac{QL\,n_\psi}{R^2}+\frac{QL}{R}\right].
\tag{15}
$$

A smooth profile is understood in (15); a sharp positive-frequency kernel is not used for its $L^1$ estimate.

Up to fixed normalization factors, the high electric cross term is

$$
g^2\sum_{n>R}\frac1n
\langle Q_n(m)\psi,B_{j,n}\psi\rangle.
\tag{16}
$$

The cancellation of $L$ in this coefficient is important: $E_n=Q_n/(iq_n)$ and Parseval contributes $1/L$, leaving $1/(2\pi n)$.

For the annihilation-current contributions, (10), (13), and Cauchy–Schwarz give

$$
\frac{C_Ng^2}{\Lambda Q^j}\sqrt{LF+1}.
\tag{17}
$$

For the correction, (10) and (15) give

$$
\frac{C_Ng^2L}{Q^j}
\left[\frac{F}{Q\Lambda L}
+\frac{F}{\Lambda^2L}+\frac Q\Lambda\right]^{1/2}.
\tag{18}
$$

These estimates are extensive on the hybrid low-energy family. They do not estimate each mode separately and then sum a volume-sized bound.

## Creation current and its scalar

For the remaining term, reorder the auxiliary creation current before estimating:

$$
K_nB_{j,n}=B_{j,n}K_n+[K_n,B_{j,n}].
\tag{19}
$$

The first term again has the bound (17), using the adjoint version of (10). The commutator is a quadratic CAR operator plus a scalar. Since the one-particle matrix of $K_n$ has bounded operator norm, (11) bounds its normal quadratic part by

$$
\frac{C_N n_\psi}{Q^j(Q+|q|)}
+\frac{C_N\sqrt{L(n_\psi+1)}}
 {Q^{j-1/2}\sqrt{Q^2+q^2}}.
\tag{20}
$$

The scalar cannot be discarded. The auxiliary current's pair kernel has Hilbert–Schmidt norm $O_N(\sqrt n)$, so its contraction with $B_{j,n}$ is bounded by

$$
C_N\sqrt n\,
\frac{\sqrt L}{Q^{j-1/2}\sqrt{Q^2+q^2}}.
\tag{21}
$$

Summing (20) against $g^2/n$, with $\Lambda\gtrsim Q$, gives

$$
C_Ng^2\left[
\frac{F}{Q^{j+1}\Lambda}
+\frac{\sqrt{L(F+Q)}}{Q^j\Lambda}
\right].
\tag{22}
$$

Summing the actual scalar bound (21) against $g^2/n$ is finite and yields

$$
\frac{C_Ng^2L}{Q^{j-1}\sqrt{Q\Lambda}}.
\tag{23}
$$

Indeed, its physical integral is proportional to $\int_\Lambda^\infty q^{-3/2}dq$. There is no hidden ultraviolet logarithm left in this cross term. Bounded root-grid shifts only change the constants; all soft shifts were already included in (12).

## First and second electric derivatives

At finite cutoff, differentiating the unitary electric frame gives exactly

$$
\partial_m H_E
=g^2\operatorname{Re}\int\langle E_m\psi,B_1\psi\rangle,
$$

and

$$
\partial_m^2 H_E
=g^2\int\|B_1\psi\|^2
+g^2\operatorname{Re}\int\langle E_m\psi,B_2\psi\rangle.
\tag{24}
$$

The same combined expressions define the continuum derivatives. The hard vacuum contraction in (19)–(23) is retained; it is part of the finite scalar response in these coordinates. The electric ultraviolet logarithm has a mass-independent coefficient, so one may use the fixed physical subtraction scale $Q$ for the whole family. No mass-dependent singular scalar is subtracted afterward.

Set $\Lambda=B_NQ$ in (12), (17), (18), (22), and (23). When $g/Q$ is fixed, Young's inequality reduces the $j=1$ bounds to (2) and the $j=2$ bounds to (3). The positive term in the second line of (24) is controlled by (9) and contributes $C_Ng^2L/Q^2$. Finite Ramond constants are absorbed using $LQ\geq1$.

The estimates extend by polarization and closure to the common hybrid form domain. They are locally uniform in the real mass interval. The rational coefficients are analytic on a fixed complex neighborhood, but no operator-norm analyticity of the full Fock implementing unitary is needed.

## Uniformity for variational mass comparison

The retained positive low electric form at a nearby mass is controlled on the same vector. From $E_{m+t}-E_m=\int_m^{m+t}B_1(s)ds$ and (8),

$$
\mathcal P_{m+t}[\psi]
\leq2\mathcal P_m[\psi]
+C_Ng^2L\,t^2Q^{-2}\|\psi\|^2.
\tag{25}
$$

Thus a ground-state trial vector at one mass has the same extensive positive-form control throughout a fixed smaller mass interval. Equations (2)–(3), combined with the companion free-response estimates, can consequently be used in the two-sided variational Taylor inequality. They do not presume that derivatives of cutoff ground states converge or that the ground-state gap is uniform in $L$.

The resulting Lipschitz and semiconcavity bounds concern the chosen common local scalar convention. Sector differences cancel that convention. Existence of finite one-sided bulk mass derivatives would still leave separate questions: the value of the massless tension, nonvanishing of its first response, and identification of its all-rank shape.
