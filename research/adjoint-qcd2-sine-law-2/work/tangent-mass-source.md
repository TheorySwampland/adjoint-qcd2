# Physical mass source on the bulk tangent class

Date: 2026-10-29. Status: a two-scale ultraviolet estimate and a variational coordinate-stationarity bound extend the physical-band mass identification from exact finite-circle ground vectors to all states with vanishing excess energy density. The reference energy scale remains $g$ throughout; only the auxiliary mass-source cutoff tends to infinity. This removes the ultraviolet-coordinate obstruction in applying a local mass Ward identity to the tangent functionals. It does not identify their boundary representation, exclude extra bulk branches, or prove a nonzero response.

## State class and result

Use the common massless form and fixed rational mass coordinates of mass-tangent.md. Write

$$
h_L=q_{L,0}-E_*(L)\geq0,
\qquad
v_{g,L}=\left.\partial_mq_{L,m}^{(g)}\right|_{m=0}.
$$

Let $F_g$ be the smooth-reference free excitation form at scale $g$, and let $\mathcal P_g$ contain the rotor and the retained positive Coulomb modes through a fixed physical scale $\Lambda=B_Ng$. Put $\mathcal R_g=F_g+\mathcal P_g$. Uniform stability gives

$$
\mathcal R_g[\psi]\leq C_N\bigl[h_L[\psi]+g^2L\bigr]
\tag{1}
$$

for normalized states and sufficiently large $gL$. No reference scale is replaced by the mass-source cutoff below.

Choose a fixed smooth even $\chi$ which is zero for $|p|\leq1$ and one for $|p|\geq2$. For $Q\geq g$, let $V_{Q,L}^{\mathrm{phys}}$ be the integrated physical mass bilinear with covariant one-particle multiplier

$$
(1-\chi(p/Q))\sigma_1.
\tag{2}
$$

It includes its finite normal-ordering scalar in the fixed reference representation. Thus it is the physical band source, not merely its normal-ordered quadratic part. A common local subtraction derivative contributes a scalar $b(g)L$, identical in every sector; in a convention with zero first scalar derivative, $b(g)=0$.

For $0\leq\delta\leq c_Ng^2$, $Q\geq g$, and every normalized sector state with $h_L[\psi]\leq\delta L$, the result is

$$
\boxed{\quad
\frac{|v_{g,L}[\psi]-\langle V_{Q,L}^{\mathrm{phys}}\rangle_\psi-b(g)L|}{L}
\leq C_N\left[
\left(\frac gQ+\sqrt{\frac gQ}\right)
\left(g+\frac\delta g\right)
+\sqrt{\delta\left(1+\log\frac Qg\right)}
\right].\quad}
\tag{3}
$$

The constant depends on the fixed cutoff profile and $N$, but not on $L$, $Q$, the sector, or the state. The order represented by (3) is important: at fixed $Q$, let the excess density tend to zero; then let $Q\to\infty$.

In particular, for every sequence $L_j\to\infty$ and normalized states with $h_{L_j}[\psi_j]/L_j\to0$,

$$
\boxed{\quad
\lim_{Q\to\infty}\limsup_{j\to\infty}
\frac{|v_{g,L_j}[\psi_j]-\langle V_{Q,L_j}^{\mathrm{phys}}\rangle_{\psi_j}-b(g)L_j|}{L_j}=0.
\quad}
\tag{4}
$$

The states need not approach the exact finite-circle ground projection in norm and may have unbounded total excess energy.

## The high mass split with a fixed energy reference

Let $v_{Q,L}$ be the mass derivative obtained by changing only the high-mode mass rotation to

$$
K_Q(p)=-i\sigma_2 r_Q(p),
\qquad
r_Q(p)=\frac{\chi(p/Q)}{2p}.
\tag{5}
$$

The reference polarization, $F_g$, the positive low electric form, and the massless Hamiltonian are unchanged. The free one-particle cancellation is exact:

$$
\sigma_1+[p\sigma_3,K_Q(p)]
=(1-\chi(p/Q))\sigma_1.
$$

Consequently

$$
v_{Q,L}=V_{Q,L}^{\mathrm{phys}}+\mathcal C_{Q,L}+b(g)L,
\tag{6}
$$

where $\mathcal C_{Q,L}$ is the complete electric response of this high mass rotation, including its finite vacuum contraction. The combined identity is inherited from the finite CAR forms; its unregularized summands are not separated first.

The smooth reference has gap comparable to $g$ and differs from the chiral step by squared Hilbert–Schmidt norm $O_N(gL)$. Thus, on this same reference space,

$$
\mathcal N\leq C_NF_g/g,
\qquad
\mathcal E+1\leq C_N(LF_g+1).
\tag{7}
$$

The physical massless free form can also be compared with $F_g$ up to $C_Ng^2L$, because the reference mass profile $b_g(p)=g^3/(p^2+g^2)$ is trace class at high momentum. There is no use of a reference estimate $F_Q=O(Q^2L)$.

## Uniform divided difference for a compact cutoff

The rational resolvent estimates in electric-mass-response.md extend to the compact profile (5) with constants independent of $Q$. This can be seen without a per-mode mean-value estimate.

Put

$$
R_Q(p)=(p-iQ)^{-1},\qquad
u_Q(p)=(p-iQ)r_Q(p),
$$

and

$$
w_Q(p)=(p-iQ)^2r_Q(p)-p/2+iQ.
$$

Then $u_Q$ is uniformly bounded, and $w_Q(p)=Qw_1(p/Q)$. The fixed function $w_1$ is smooth and belongs to $H^2(\mathbb R)$; outside the transition region it is $-1/(2p)$. In particular,

$$
\int_{\mathbb R}|\xi\widehat w_Q(\xi)|d\xi
=\int_{\mathbb R}|\eta\widehat w_1(\eta)|d\eta<\infty.
\tag{8}
$$

The last integral follows by Cauchy–Schwarz from $w_1\in H^2$. Its scale invariance is what keeps the estimate uniform as $Q$ grows.

For $x\ne y$, direct algebra gives

$$
\frac{r_Q(x)-r_Q(y)}{x-y}
=R_Q(x)R_Q(y)
\left[-u_Q(x)-u_Q(y)+\frac12+
\frac{w_Q(x)-w_Q(y)}{x-y}\right].
\tag{9}
$$

The last divided difference has the projective integral

$$
\frac{w_Q(x)-w_Q(y)}{x-y}
=\int_0^1dt\int d\xi\,
 i\xi\widehat w_Q(\xi)
 e^{it\xi x}e^{i(1-t)\xi y}.
\tag{10}
$$

Equations (8)–(10) express it as an absolutely bounded sum/integral of products with one $R_Q$-smoothed leg on each side. The extra factors are bounded multipliers or unitary momentum phases. This is the same two-smoothed-field structure used in the rational electric response proof. It also extends continuously to $x=y$, including covariant soft momenta.

If $B_Q(x)$ is the first electric connection field and $\mathsf b_{Q,n}$ its quadratic Fourier kernel, the resulting uniform estimates are

$$
\|B_Q(x)\|\leq C_N/Q,
\qquad
\sum_n\bigl(\|B_{Q,n}\psi\|^2+\|B_{Q,n}^{\dagger}\psi\|^2\bigr)
\leq C_NL^2Q^{-2}\|\psi\|^2,
\tag{11}
$$

$$
\|\mathsf b_{Q,n}\|
\leq\frac{C_N}{Q(Q+|q_n|)},
\qquad
\|\mathsf b_{Q,n}\|_{\mathrm{HS}}^2
\leq\frac{C_NL}{Q(Q^2+q_n^2)}.
\tag{12}
$$

All holonomy-grid shifts are allowed. The low reference scale $g$ has not entered these connection estimates.

## Two-scale electric response

Split the electric field at $\Lambda=B_Ng$, held fixed while $Q\to\infty$. The low positive term, including the rotor, obeys

$$
|\mathcal C_{Q,L}^{<}[\psi]|
\leq C_N\frac gQ\sqrt{L\mathcal P_g[\psi]}.
\tag{13}
$$

For the high part, decompose the physical current in the fixed $g$-reference quasiparticle CAR as

$$
Q_n=J_n+K_n^{\dagger}+\Delta_{g,n}.
$$

Its auxiliary currents have Sugawara energy $O(LF_g+1)$, while the correction's smoothing norm is $O(gL)$. The weighted-CAR estimate now uses $\mu=gL$, not $QL$:

$$
\sum_{n>R}\frac{\|\Delta_{g,n}\psi\|^2+\|\Delta_{g,n}^{\dagger}\psi\|^2}{n^2}
\leq C_N\left[
\frac{\langle\mathcal N\rangle}{R}
+\frac{gL\langle\mathcal N\rangle}{R^2}
+\frac{gL}{R}\right],\quad R\asymp\Lambda L.
\tag{14}
$$

The high electric cross coefficient is $g^2/n$, not $g^2L/n$. Using (11), (14), and Sugawara bounds its annihilation and correction parts by

$$
C_N\frac{g^2}{\Lambda Q}\sqrt{LF_g+1}
+\frac{C_Ng^2L}{Q}
\left[\frac{F_g}{g\Lambda L}
+\frac{F_g}{\Lambda^2L}+\frac g\Lambda\right]^{1/2}.
\tag{15}
$$

The middle fraction comes from $\mu\mathcal N/R^2$ with $\mu=gL$.

For the creation current, move $K_n$ through $B_{Q,n}$ before estimating. Its normal quadratic commutator is controlled by the operator and Hilbert–Schmidt bounds (12). A deliberately coarse bound, valid also when $\Lambda\ll Q$, is

$$
C_Ng^2\left[
\frac{F_g}{gQ\Lambda}
+\frac{\sqrt{L(F_g/g+1)}}{\sqrt Q\,\Lambda}\right].
\tag{16}
$$

The scalar commutator is retained. Its pair contraction has a factor $O(\sqrt n)$ from the auxiliary current, and summing the bound from (12) gives

$$
|\text{high vacuum scalar response}|
\leq\frac{C_Ng^2L}{\sqrt{Q\Lambda}}.
\tag{17}
$$

It is absolutely summable. No mass-dependent scalar counterterm is being used to hide this term.

With $\Lambda=B_Ng$, equations (13)–(17) and Young's inequality prove the all-state form estimate

$$
\boxed{\quad
|\mathcal C_{Q,L}[\psi]|
\leq C_N\left(\frac gQ+\sqrt{\frac gQ}\right)
\left[\frac{\mathcal R_g[\psi]}g+gL\|\psi\|^2\right].\quad}
\tag{18}
$$

The two scales have remained separate. In particular, the error on $h_L\leq\delta L$ is bounded by the first term on the right of (3).

## The coordinate commutator is not zero on a tangent state

At zero mass the rational $g$-frame and compact $Q$-frame have the same underlying form $q_{L,0}$. Their derivative difference is a legitimate bounded-generator form commutator:

$$
v_{g,L}-v_{Q,L}=[H_0,G_{gQ}],
\tag{19}
$$

with consistent scalar conventions, where the anti-Hermitian quadratic generator has one-particle symbol

$$
-i\sigma_2 d_{gQ}(p),\qquad
 d_{gQ}(p)=\frac{p}{2(p^2+g^2)}-\frac{\chi(p/Q)}{2p}.
\tag{20}
$$

At fixed $L,Q$, this kernel is trace class: its high tail is $O(g^2/p^3)$, and its finite physical band causes no singularity. Its CAR lift is therefore bounded. The common-domain and sector-preservation argument is given in [density-stationarity.md](density-stationarity.md), using the divided soft-charge and rotor identities of mass-domain.md. Equation (19) is consequently a form identity, not a formal commutator with an undefined bare mass operator.

It is nevertheless not zero on a general state with $h_L=o(L)$. A density-level stationarity estimate is required.

## Uniform variational stationarity

The fixed-cutoff stationarity principle is established in [density-stationarity.md](density-stationarity.md). Here its constant can be tracked more explicitly because the high-$Q$ connection decomposition above has scale-independent coefficients. Consider the isospectral coordinate orbit

$$
q_t[\psi]=q_{L,0}[e^{tG_{gQ}}\psi],
\qquad |t|\leq c g.
$$

Its sector ground energy is exactly $E_*(L)$. For the free part, the second one-particle derivative is bounded in trace norm by a constant times

$$
\sum_p |p|\,|d_{gQ}(p)|^2
\leq C_NL\left(1+\log\frac Qg\right).
\tag{21}
$$

Indeed, below $g$ the integrand is integrable with a fixed bound, between $g$ and $2Q$ it is at most $C/|p|$, and above $2Q$ it decays as $Cg^4/|p|^5$. The same shifted mesh estimate is uniform for $gL\gtrsim1$.

The electric part of this pure coordinate orbit has the difference of the two connection kernels used above. Its pointwise first and second bounds are $C/g$ and $C/g^2$. Its smoothing norm relative to the fixed reference remains $O(gL)$ for $|t|\leq cg$, since $\sum|d_{gQ}|^2\leq C L/g$. Thus the electric-mass-response argument, now with the fixed generator (20), gives

$$
|q_t''[\psi]|
\leq C_N\left[
\frac{\mathcal R_g[\psi]}{g^2}
+L\left(1+\log\frac Qg\right)\right].
\tag{22}
$$

The low positive form along the orbit is controlled by its value at zero plus $Ct^2L$, by the bounded first connection. In particular, (22) is a bound on one fixed trial vector throughout the orbit, rather than an assumption about its minimizing state.

For a normalized $\psi$ with $h_L[\psi]\leq\delta L$, set $f(t)=q_t[\psi]-E_*(L)$. Then $f(t)\geq0$, $f(0)\leq\delta L$, and

$$
|f''(t)|\leq C_NL\left(1+\log(Q/g)+\delta/g^2\right).
$$

The elementary variational inequality

$$
0\leq f(\pm t)\leq\delta L\pm t f'(0)
+\tfrac12 C_NLt^2\left(1+\log(Q/g)+\delta/g^2\right)
$$

may be optimized over the sign and $0<t\leq cg$. For $\delta\leq c_Ng^2$ it yields

$$
\boxed{\quad
\frac{|[H_0,G_{gQ}][\psi]|}{L}
\leq C_N\sqrt{\delta\left(1+\log\frac Qg\right)}.\quad}
\tag{23}
$$

For a larger bounded excess-density range one can add $C_N\delta/g$ from the finite orbit radius. The tangent limit only needs the small-$\delta$ range. This is variational stationarity, not a spectral-gap or ground-projection estimate. It also holds for mixed states by purification or linearity with the same positive orbit argument.

Combining (6), (18), (19), and (23) proves (3).

## Tangent functional consequence

Define the physical-band tangent minimum

$$
s_k^{\mathrm{phys}}(Q)=
\lim_{\delta\downarrow0}\liminf_{L\to\infty}
\inf_{\substack{\psi\in\mathcal H_k,\ \|\psi\|=1\\h_L[\psi]\leq\delta L}}
\frac{\langle V_{Q,L}^{\mathrm{phys}}\rangle_\psi}{L}.
$$

The limit in $\delta$ exists by monotonicity of the admissible set. The uniform comparison above makes it finite. For every $Q\geq g$,

$$
|s_k^{\mathrm{tan}}-s_k^{\mathrm{phys}}(Q)-b(g)|
\leq C_Ng\left(\frac gQ+\sqrt{\frac gQ}\right).
\tag{24}
$$

Hence

$$
\boxed{\quad
s_k^{\mathrm{tan}}=b(g)+\lim_{Q\to\infty}s_k^{\mathrm{phys}}(Q),
\qquad
\alpha_{N,k}=\lim_{Q\to\infty}
\frac{s_k^{\mathrm{phys}}(Q)-s_0^{\mathrm{phys}}(Q)}g.\quad}
\tag{25}
$$

No uniformity in $Q$ is incorrectly imposed on the coordinate commutator before the excess density tends to zero. If a single diagonal choice is useful, (3) also permits, for example, $Q/g=1+g^2/\delta$ as $\delta\downarrow0$; its error is $O_N(\sqrt{\delta\,[1+\log(g^2/\delta)]})$. Here $Q$ is an auxiliary continuum mass-source cutoff, not the spatial lattice cutoff already removed at each fixed circumference.

Equation (25) closes the ultraviolet identification needed to formulate defect Ward constraints on the actual bulk tangent class. The remaining defect-response problem is representation theoretic and dynamical: determine the relevant boundary representation and mass eigenline on all minimizing tangent functionals, or supply an inequality excluding competing responses. This note supplies neither that identification nor a positive lower bound on the common mass coefficient.
