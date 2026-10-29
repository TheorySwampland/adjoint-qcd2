# Extensive stability at fixed positive mass

Date: 2026-10-29. Status: a physical-scale massive-current estimate and an extensive stability bound for the continuum form constructed in [continuum-limit.md](continuum-limit.md). The proof uses an auxiliary chiral current algebra in the massive quasiparticle CAR space. It never applies the physical massless free Hamiltonian to the massive vacuum. The derivation is new to this record and awaits later review. The remaining gauge-edge gluing problem is not solved here.

## Result and normalization

Fix $N$, $m>0$ and $g>0$. For $L\geq m^{-1}$, let $F_{m,L}(h)$ be the nonnegative massive free excitation operator in a constant-Cartan background $h$. A common local vacuum-energy subtraction can be chosen so that the continuum gauge Hamiltonian satisfies

$$
\boxed{\quad H^{\mathrm{loc}}_{N,L}(m,g)
\geq K^{\nabla}_{N,L}+\tfrac12F_{m,L}-C_{N,m,g}L.\quad}
\tag{1}
$$

Here $K^{\nabla}_{N,L}$ is the nonnegative massive-frame electric rotor. The scalar subtraction is independent of the flux sector. In every sector, regular-interior vacuum trial sections also give

$$
E^{\mathrm{loc}}_{N,k}(L;m,g)\leq C'_{N,m,g}L.
\tag{2}
$$

Thus every normalized sector ground state has

$$
\langle F_{m,L}\rangle+\langle K^{\nabla}_{N,L}\rangle
\leq C''_{N,m,g}L.
\tag{3}
$$

Constants need not remain bounded as $m\downarrow0$. Equation (3) is a global density bound. It does not by itself construct an edge gluing map or bound its anchor electric response.

Combining (1)–(2) with the [all-rank ordering](all-rank-ordering.md) gives the sector-relative consequence

$$
0\leq D_{N,k}(L;m,g)\leq C_{N,m,g}L,
\qquad L\geq m^{-1},\quad k=0,\ldots,N-1.
$$

The scalar convention cancels from this inequality. Thus the densities whose limits are required in the problem are bounded; boundedness does not establish their convergence or their strict positivity.

We use the continuum normalization from the old [Coulomb-form calculation](../../adjoint-qcd2-sine-law/work/coulomb-form.md): at trivial holonomy,

$$
H_C=\frac{g^2L}{4\pi^2}\sum_{n>0}\frac{Q_{-n}\cdot Q_n}{n^2}.
\tag{4}
$$

The convention incorporates the paired positive and negative Fourier modes. At general holonomy, $n$ is shifted by a bounded root phase in its corresponding color component. These shifts do not change the estimates below.

## The auxiliary chiral algebra

Use the massive quasiparticle annihilators $b_{n,a}$, with finitely many color/species indices $a$. Set

$$
\mathcal N=\sum_{n,a}b_{n,a}^{\dagger}b_{n,a},
\qquad
\mathcal E=\sum_{n,a}|n|b_{n,a}^{\dagger}b_{n,a}.
$$

The finite Ramond zero-mode factor can be included separately. Uniformly in a compact holonomy alcove,

$$
m\mathcal N\leq F_{m,L},
\qquad
\mathcal E\leq C_N L F_{m,L},
\qquad
\mathcal N^2\leq C_N(\mathcal E+1),
\quad L\geq m^{-1}.
\tag{5}
$$

The last inequality is one-dimensional Pauli filling. The middle inequality uses the bounded holonomy shift and $mL\geq1$.

The same abstract annihilators define auxiliary right and left massless chiral fields and their level-$N$ currents $J_n,K_n$. Their vacuum is the massive quasiparticle vacuum by definition; their oscillator energy is $\mathcal E$, up to a fixed Ramond constant. Sugawara gives

$$
\sum_{n>0,A}\bigl(\|J_n^A\psi\|^2+\|K_n^A\psi\|^2\bigr)
\leq C_N\langle\mathcal E+1\rangle_\psi.
\tag{6}
$$

These are auxiliary currents, not the physical massive vector density. In particular, (6) does not imply finite expectation of the physical massless kinetic energy in the massive vacuum; that expectation has a logarithmic ultraviolet divergence.

The physical current is

$$
Q_n=J_n+K_n^{\dagger}+\Delta_n,
\qquad n>0.
\tag{7}
$$

The one-particle rotation $U_m(p)$ relating the two field expansions obeys

$$
r(p):=U_m(p)-1,
\qquad
\|r\|_{\infty}\leq C_N,
\qquad
\sum_p\|r(p)\|_{\mathrm{HS}}^2\leq C_N(1+mL)=:C_N\mu.
\tag{8}
$$

Indeed, $\|r(p)\|\leq C\min(1,m/|p|)$ outside a fixed number of shifted zero modes. For $L\geq m^{-1}$, $\mu\leq2mL$. The finite holonomy shift changes at most a fixed number of reference Fermi-boundary modes and is absorbed in (8).

Writing a charge matrix as $A_n$, its correction is

$$
U_m^{\dagger}A_nU_m-A_n
=r^{\dagger}A_nU_m+A_nr.
\tag{9}
$$

After separating creation and annihilation blocks, (9) is a fixed finite sum of number-preserving, pair-annihilating and pair-creating bilinears. Each has one field factor with a square-summable momentum symbol as in (8), and one factor with a bounded momentum symbol. This structure, rather than a separate estimate for each Fourier mode, preserves the correct volume dependence.

## A weighted CAR lemma

All identities can first be made with finitely many momenta, then extended by the uniform bounds. Let

$$
\xi(x)=L^{-1/2}\sum_p e^{ipx}S(p)b_p,
\qquad
\eta(x)=L^{-1/2}\sum_p e^{ipx}R(p)b_p,
\tag{10}
$$

where $p=2\pi n/L$, finite matrix indices are suppressed, and

$$
\|S\|_{\infty},\|R\|_{\infty}\leq C,
\qquad \sum_p\|R(p)\|_{\mathrm{HS}}^2\leq C\mu.
$$

Then

$$
\|\eta(x)\|^2\leq C\mu/L,
\qquad
\int_0^L\|\xi(x)\psi\|^2dx\leq C\langle\mathcal N\rangle_\psi.
\tag{11}
$$

The first is the CAR operator norm of a smeared annihilation field. It is the pointwise smoothing bound used below.

Let $w_n\geq0$ and define the unnormalized periodic kernel

$$
\mathcal K_w(x)=\sum_n w_ne^{2\pi inx/L},
\quad W_1=\sum_nw_n,
\quad K_1=\|\mathcal K_w\|_{L^1(0,L)}.
$$

For the number-preserving bilinear and a pair annihilator,

$$
A_n=\int_0^L e^{-2\pi inx/L}\xi^{\dagger}(x)\eta(x)\,dx,
\qquad
B_n=\int_0^L e^{-2\pi inx/L}\xi(x)\eta(x)\,dx,
$$

the following estimates hold, with the finite matrix contractions absorbed in $C$:

$$
\sum_nw_n\|A_n\psi\|^2
\leq C\left[W_1+\frac{\mu}{L}K_1\right]\langle\mathcal N\rangle_\psi,
\qquad
\sum_nw_n\|B_n\psi\|^2
\leq C\frac{\mu}{L}K_1\langle\mathcal N\rangle_\psi.
\tag{12}
$$

Here is the quartic part of the proof explicitly. Reordering $A_n^{\dagger}A_n$ produces a one-body contraction and the negative of a fully normal-ordered quartic term. The contraction has one-particle norm bounded uniformly in $n$, hence is at most $CW_1\mathcal N$ after summing. The absolute expectation of the quartic term is bounded by

$$
\int_0^Ldx\,dy\,|\mathcal K_w(x-y)|
\|\xi(y)\eta(x)\psi\|\,\|\xi(x)\eta(y)\psi\|.
$$

The annihilation fields anticommute, so (11) bounds this by

$$
\frac{C\mu}{L}\int dx\,dy\,|\mathcal K_w(x-y)|
\|\xi(y)\psi\|\,\|\xi(x)\psi\|
\leq\frac{C\mu}{L}K_1\langle\mathcal N\rangle_\psi.
\tag{13}
$$

The last inequality is the $L^2$ convolution inequality. For $B_n$, its squared norm is already the relevant quartic expression and the same argument applies without the contraction. Thus a kernel Schur estimate is not being applied to an uncontrolled quartic operator; (11) removes one fermion from each pair first.

For a pair creator, CAR gives

$$
\|B_n^{\dagger}\psi\|^2
\leq\|B_n\psi\|^2+v_n\|\psi\|^2,
\qquad
v_n=\|B_n^{\dagger}\Omega\|^2\leq C\mu.
\tag{14}
$$

The omitted number term in the commutator is nonpositive. Equations (12)–(14) also cover adjoints and a fixed finite sum of such bilinears. In particular, the correction in (7) satisfies

$$
\boxed{\quad
\sum_nw_n\bigl(\|\Delta_n\psi\|^2+\|\Delta_n^{\dagger}\psi\|^2\bigr)
\leq C_N\left[
\left(W_1+\frac{\mu}{L}K_1\right)\langle\mathcal N\rangle_\psi
+\mu W_1\|\psi\|^2\right].\quad}
\tag{15}
$$

Bounded chiral projection multipliers can be included in $S$ or $R$. Twisted color Fourier phases multiply the position kernel by a unit phase and leave its $L^1$ estimate unchanged.

## Smooth high-frequency weight

Choose a smooth function $\chi$ that vanishes on $(-\infty,1]$, equals one on $[2,\infty)$, and lies between zero and one. For positive frequencies use

$$
w_R(n)=\frac{\chi(n/R)}{n^2}
=R^{-2}a(n/R),\qquad a(s)=\chi(s)/s^2.
\tag{16}
$$

The function $a$ and two of its derivatives are integrable, so its Fourier transform is integrable. Poisson summation gives

$$
\sum_nw_R(n)\leq C/R,
\qquad
\|\mathcal K_{w_R}\|_{L^1(0,L)}\leq CL/R^2,
\qquad
\sup_nw_R(n)\leq C/R^2.
\tag{17}
$$

For example, the kernel equals $R^{-1}\sum_{\ell}\widehat a(R(x/L+\ell))$ up to the Fourier-sign convention; integrating its absolute value proves the second bound. Bounded shifts $n\mapsto n+\nu$ satisfy the same estimates. A smooth cutoff avoids the unnecessary logarithm in the $L^1$ norm of a sharply truncated Fourier kernel.

For normalized $\psi$, write $e=\langle\mathcal E+1\rangle$ and $n_\psi=\langle\mathcal N\rangle$. Equations (15)–(17) yield

$$
\sum_{n>0}w_R(n)
\bigl(\|\Delta_n\psi\|^2+\|\Delta_n^{\dagger}\psi\|^2\bigr)
\leq C_N\left[\frac{n_\psi}{R}
+\frac{\mu n_\psi}{R^2}+\frac\mu R\right].
\tag{18}
$$

The auxiliary massless-current tail, by Sugawara and weighted Cauchy–Schwarz, satisfies

$$
|\langle V^{\mathrm{aux}}_{>R}\rangle|
\leq C_N\left[\frac e{R^2}+\frac{\sqrt e}{R}\right].
\tag{19}
$$

This is the physical-scale version of the sharper tail estimate in the old Coulomb-form note.

## Vacuum subtraction in the mixed term

The only delicate mixed term in expanding (7) is $K_n\Delta_n$. Move $K_n$ to the right:

$$
K_n\Delta_n=\Delta_nK_n+[K_n,\Delta_n].
\tag{20}
$$

The one-particle Nambu matrix for $K_n$ is a bounded partial shift, uniformly in $n$. The matrix for $\Delta_n$ has uniformly bounded operator norm and Hilbert–Schmidt norm at most $C_N\sqrt\mu$, by (9). Their commutator therefore has these same two bounds. The commutator of the corresponding quadratic CAR operators is a scalar plus the quadratic operator of that matrix commutator. Subtracting its vacuum scalar leaves a number coefficient of operator norm $O_N(1)$ and a pairing coefficient of Hilbert–Schmidt norm $O_N(\sqrt\mu)$. Consequently

$$
\left|\left\langle[K_n,\Delta_n]
-\langle\Omega,[K_n,\Delta_n]\Omega\rangle\right\rangle_\psi\right|
\leq C_N\left[n_\psi+\sqrt{\mu(n_\psi+1)}\right].
\tag{21}
$$

The pairing bound here is the elementary quadratic-CAR bound $\|B\psi\|\leq C\|B\|_{\mathrm{HS}}\langle\mathcal N+1\rangle^{1/2}$.

The scalar in (21) cancels exactly in the physical vacuum subtraction. Since $J_n\Omega=K_n\Omega=0$ for $n>0$,

$$
\langle Q_n^{\dagger}Q_n\rangle_\Omega
-\langle(J_n+K_n^{\dagger})^{\dagger}(J_n+K_n^{\dagger})\rangle_\Omega
=2\operatorname{Re}\langle[K_n,\Delta_n]\rangle_\Omega
+\|\Delta_n\Omega\|^2.
\tag{22}
$$

For a lower bound, the remaining positive $\Delta_n^{\dagger}\Delta_n$ may be dropped, paying only its vacuum scalar. The other mixed terms are bounded with (6), (18), and weighted Cauchy–Schwarz. Combining (18)–(22) gives

$$
\begin{aligned}
\langle V^{m,\mathrm{ren}}_{>R}\rangle\geq-C_N\bigg[&
\frac e{R^2}+\frac{\sqrt e}{R}
+\sqrt{\frac e{R^2}\left(\frac{n_\psi}{R}
+\frac{\mu n_\psi}{R^2}+\frac\mu R\right)}\\
&+\frac{n_\psi+\sqrt{\mu(n_\psi+1)}}R+\frac\mu R\bigg].
\end{aligned}
\tag{23}
$$

Finite Ramond constants are included in $e$. With color-dependent holonomy kernels, reordering a weighted current also produces a zero-current term whose coefficient is $O(n^{-3})$; its weighted sum is bounded by $C_N\mathcal N/R^2$ and is smaller than the displayed terms. The estimate is uniform over the closed alcove for the hard modes. Covariant soft modes have not been inverted here.

## Physical scale

Set $R=\Lambda L/(2\pi)$, with $\Lambda\geq C_Nm$ and $L\geq m^{-1}$. Use (5), $\mu\leq2mL$, and multiply (23) by the coefficient in (4). The finite zero-mode constants can be absorbed because $mL\geq1$. One obtains the useful simpler bound

$$
\boxed{\quad
\langle H^{m,\mathrm{ren}}_{C,>\Lambda}\rangle
\geq
-C_N\frac{g^2}{m\Lambda}\langle F_{m,L}\rangle
-C_N\frac{g^2}{\Lambda}\sqrt{L\langle F_{m,L}\rangle}
-C_N\frac{g^2m}{\Lambda}L.\quad}
\tag{24}
$$

For every $\varepsilon>0$, choosing $\Lambda\geq C_Ng^2/(m\varepsilon)$ and applying Young's inequality gives

$$
H^{m,\mathrm{ren}}_{C,>\Lambda}
\geq-\varepsilon F_{m,L}
-C_{N,\varepsilon}\left(\frac{g^4}{\Lambda^2}
+\frac{g^2m}{\Lambda}\right)L,
\tag{25}
$$

after a harmless enlargement of the cutoff and constants. The coefficient $g^2/(m\Lambda)$ is weaker than the massless $g^2/\Lambda^2$ coefficient, but it tends to zero at every fixed positive mass. This is enough for extensive stability.

## Low-frequency massive vacuum scalar

The positive low-frequency Coulomb form only costs its vacuum subtraction. Its scalar has a better infrared behavior than the massless contraction $\kappa dn$.

For a continuum Dirac block, write

$$
P_m(p)=\frac12\left(1-\frac{p\sigma_3+m\sigma_1}{\sqrt{p^2+m^2}}\right),
\qquad
\|P_m'(p)\|_{\mathrm{HS}}^2
=\frac{m^2}{2(p^2+m^2)^2}.
\tag{26}
$$

The vector-charge pair kernel is a matrix element between opposite energy subspaces, so its vacuum contraction is bounded by a constant times

$$
v_{m,L}(q)\leq C_N\sum_p
\|P_m(p+q)-P_m(p)\|_{\mathrm{HS}}^2.
$$

By the fundamental theorem of calculus and Cauchy–Schwarz,

$$
\|P_m(p+q)-P_m(p)\|_{\mathrm{HS}}^2
\leq |q|\int_0^{|q|}\|P_m'(p+t)\|_{\mathrm{HS}}^2dt.
$$

The shifted discrete sum of (26) is at most $C L/m$ uniformly in the shift when $mL\geq1$. Thus $v_{m,L}(q)\leq C_NLq^2/m$. For $|q|\geq m$, comparison with the massless step projector and (8) gives $v_{m,L}(q)\leq C_N(L|q|+mL)\leq C_NL|q|$. Therefore

$$
\boxed{\quad v_{m,L}(q)\leq C_NL\min(q^2/m,|q|).\quad}
\tag{27}
$$

Root-changing color operators compare shifted physical momenta with precisely the covariant momentum transfer $q$, so the same estimate applies to each root component. In particular it includes the cancellation at a Weyl-wall soft momentum $q\to0$.

Using the Coulomb coefficient proportional to $g^2/(Lq^2)$ and counting modes with spacing $2\pi/L$ gives

$$
\sum_{|q|\leq2\Lambda}
\frac{C g^2}{Lq^2}v_{m,L}(q)
\leq C_Ng^2L\left[1+\log_+(\Lambda/m)\right].
\tag{28}
$$

Finitely many shifted soft modes contribute $O_N(g^2/m)$, which is bounded by $O_N(g^2L)$ in the stated range. Exact covariant zero modes remain Gauss constraints. Equations (25) and (28), together with the positive rotor and free excitation energy, prove (1) once the common scalar convention is fixed.

## Local scalar convention

The fixed-circle construction allowed an arbitrary common scalar for each $L$. A circle-mode subtraction proportional to $L\log M$ contains an unwanted $L\log L$ when used without adjustment in a volume argument. Here one instead uses a physical momentum cutoff $P$ and subtracts its local divergence proportional to

$$
\frac{\kappa d\,g^2}{4\pi^2}L\log(P/m),
\qquad \kappa=N/2,\quad d=N^2-1,
\tag{29}
$$

in the normalization (4). This is one scalar density times $L$.

To see that this convention differs from massive-vacuum subtraction by a uniformly extensive finite amount, split at $R\asymp\Lambda L$. The low contribution is bounded by (28). In the high region, (8) and Cauchy–Schwarz against the auxiliary current vacuum give

$$
|v_m(n)-\kappa dn|\leq C_N(\sqrt{\mu n}+\mu).
$$

Its $n^{-2}$-weighted sum above $R$ is at most $C_N(\sqrt{\mu/R}+\mu/R)$, uniformly in the ultraviolet cutoff. The auxiliary harmonic sum between $R$ and $PL/(2\pi)$ is $\log(P/\Lambda)+O(R^{-1})$. Subtracting (29) leaves a bounded quantity per unit length, uniformly in $L\geq m^{-1}$ and in holonomy. The kernel-shift corrections are summable and satisfy the same conclusion.

The free vacuum uses its corresponding infinite-line scalar density. The [Bessel representation](free-holonomy-limit.md) bounds its remaining finite-circle potential uniformly for $mL\geq1$. Hence replacing the convenient holonomy-dependent massive normal ordering by the one common local scalar adds only a bounded potential of norm $C_{N,m,g}L$. This potential is retained in (1); no holonomy-dependent counterterm is added to the target operator.

For the upper bound (2), multiply the massive vacuum by a smooth bump supported in a regular interior alcove patch and project over its disjoint center orbit, as in the fixed-circle construction. Its free excitation energy vanishes. The scalar potential is $O(L)$. Its scalar bump derivative costs $O(g^2L)$, while the vacuum derivative has squared norm $O_N((mL)^{-1})$ and therefore rotor cost $O_N(g^2/m)$. The positive soft vacuum terms satisfy (27), and all remaining vacuum terms are covered by the common subtraction estimate above. This proves an extensive trial bound in every revised sector.

## Reusable local-kernel consequence

The weighted-CAR lemma also handles a fixed physical kernel, rather than only a high-frequency tail. Let $\kappa(p)$ satisfy

$$
|\kappa(p)|\leq\frac{A}{1+(p/\Lambda_0)^2}
\tag{30}
$$

with fixed $A,\Lambda_0>0$. The bilateral Lorentzian majorant $w_n=A/[1+(2\pi n/(L\Lambda_0))^2]$ has

$$
\sum_nw_n\leq C_{A,\Lambda_0,m}L,
\qquad
\|\mathcal K_w\|_1=AL,
\qquad L\geq m^{-1}.
$$

The kernel is a positive periodization of an exponential. Using a bilateral majorant is useful: restriction to a sharp positive-frequency half would introduce an unnecessary kernel issue at zero. The sum of nonnegative weighted norms over either half is bounded by the full sum in (15).

Equation (15) gives a correction bound $C_{N,m,A,\Lambda_0}L(\langle\mathcal N\rangle+L)$. Sugawara bounds the auxiliary annihilation norms by $C_A(\mathcal E+1)$. For a normalized state set $e_m=\langle F_{m,L}\rangle/L$ and repeat (20)–(22), now bounding the correction square in absolute value rather than dropping it.

For clarity, this use of a positive majorant does not presume monotonicity of vacuum-subtracted squares. The auxiliary diagonal terms are bounded by $\sup|\kappa|$ times the Sugawara sum; their pair cross term uses $\sum_{n>0}|\kappa(2\pi n/L)|^2n=O(L^2)$. The correction square obeys

$$
\left|\sum_n\kappa_n\bigl(\|\Delta_n\psi\|^2-\|\Delta_n\Omega\|^2\bigr)\right|
\leq\sum_nw_n\bigl(\|\Delta_n\psi\|^2+\|\Delta_n\Omega\|^2\bigr).
$$

Every mixed Cauchy–Schwarz estimate uses $|\kappa_n|\leq w_n$, and the remaining normal commutator uses $\sum|\kappa_n|\leq\sum w_n$. Its scalar has already canceled by (22). These separate estimates give

$$
\boxed{\quad
\frac1{L^2}\left|
\sum_{n>0}\kappa(2\pi n/L)
\left\langle Q_{-n}\cdot Q_n-v_{m,L}(n)\right\rangle
\right|
\leq C_{N,m,A,\Lambda_0}(1+e_m+\sqrt{e_m}).\quad}
\tag{31}
$$

The zero mode can be included separately: its charge satisfies $\|Q_0\psi\|^2\leq C_N\langle\mathcal N^2+\mu(\mathcal N+1)+1\rangle$, and (5) makes the same $L^{-2}$-normalized bound finite. Bounded holonomy shifts change only the constants.

Equation (31) applies to arbitrary states with finite massive excitation energy; translation invariance is only needed when converting a position-space kernel into its diagonal Fourier coefficient $\kappa$. It also applies to the quasifree state with the same covariance. That state has the same $F_{m,L}$ expectation. Subtracting the two estimates therefore controls the connected current remainder for kernels satisfying (30), without requiring a pointwise four-point bound.

The buffer kernel in [local-current.md](local-current.md) has the required decay, so this gives the massive extension of that local current estimate. It remains necessary to construct the appropriate physical edge map and control its anchor contribution; (31) alone does not prove the continuum-first thermodynamic limit.
