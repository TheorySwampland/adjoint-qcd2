# Current dynamics and a parity information carrier

Status: a new general-rank dynamical exclusion within the inherited continuum current construction. A positive neutral amplitude with vanishing excess energy density cannot approach either fixed nonzero-oscillator-parity support. The estimate uses a bounded zero-mode/current bridge, the actual root-dependent Coulomb coefficients, the radial domain, and the physical center projection. The bridge inequality is proved below for every $N\geq2$. This still does not establish the strict binary entropy deficit in [primary-affinity.md](primary-affinity.md): saturation of a particular primary flip can store its information in a more general support or in the exterior correlations.

## Actual current bridge at arbitrary rank

Put $d=N^2-1$. In the fixed massless Ramond chart, use

$$
\{F_n^A,F_m^B\}=\delta^{AB}\delta_{n,-m},
\qquad (F_n^A)^\dagger=F_{-n}^A,
\qquad f^{ACD}f^{BCD}=N\delta^{AB}.
$$

Let $\Pi=(-1)^{\mathcal N_{\rm osc}}$ count all nonzero Ramond oscillators. The zero modes commute with $\Pi$, whereas $F_n$, $n\ne0$, anticommute with it. The part of an affine current odd under $\Pi$ is exactly

$$
B_n^A=-if^{ABC}F_0^BF_n^C,\qquad n\ne0,
\qquad (B_n^A)^\dagger=B_{-n}^A.
\tag{1}
$$

The remaining current terms contain either zero or two nonzero oscillators and are parity even. Equation (1) concerns the full current; no finite-orbital compression has been made.

Define the compact zero-mode and mode-$n$ color generators

$$
Q_0^A=-\frac i2 f^{ABC}F_0^BF_0^C,
\qquad
j_n^A=-if^{ABC}F_{-n}^BF_n^C.
$$

Direct CAR multiplication and the Jacobi identity give

$$
\boxed{\quad
\mathcal C_n:=\sum_A\bigl(B_{-n}^AB_n^A+B_n^AB_{-n}^A\bigr)
=\frac{Nd}{2}I-2Q_0\cdot j_n.
\quad}
\tag{2}
$$

Indeed the contraction of the nonzero oscillators gives $N\sum_B(F_0^B)^2=Nd/2$. The remaining coefficient is

$$
\sum_A\bigl(f^{ABC}f^{ADE}-f^{ABE}f^{ADC}\bigr)
=\sum_A f^{ABD}f^{ACE},
$$

which is $-2Q_0\cdot j_n$ after the definitions above.

## A uniform Casimir lower bound

Write $\varrho$ for the Weyl vector, with roots normalized to squared length two. The adjoint zero-mode spinor restricts to copies of the finite representation $V_{\varrho}$. This also follows directly from characters:

$$
\operatorname{ch}S(\mathfrak{su}(N))
=2^{\lfloor(N-1)/2\rfloor}
e^{\varrho}\prod_{\alpha>0}(1+e^{-\alpha})
=2^{\lfloor(N-1)/2\rfloor}\operatorname{ch}V_{\varrho}.
\tag{3}
$$

For odd Clifford rank this formula applies to either irreducible component; retaining both only duplicates the representation. The second equality is the Weyl character formula with highest weight $\varrho$.

The $n$th complex oscillator Fock space is $\Lambda^\bullet\mathfrak{su}(N)_{\mathbb C}$. If $V_\lambda$ occurs in it, its highest weight is a sum of distinct adjoint weights. Pairing with the dominant vector $\varrho$ shows

$$
(\varrho,\lambda)\leq\sum_{\alpha>0}(\varrho,\alpha)
=2(\varrho,\varrho)=\frac{Nd}{6}.
\tag{4}
$$

On any irreducible summand of $V_{\varrho}\otimes V_\lambda$, the eigenvalue of $2Q_0\cdot j_n$ is the total Casimir minus the two separate Casimirs. The largest possible total Casimir is that of the highest weight $\varrho+\lambda$. With $C_2(\mu)=(\mu,\mu+2\varrho)/2$, this gives

$$
2Q_0\cdot j_n
\leq C_2(\varrho+\lambda)-C_2(\varrho)-C_2(\lambda)
=(\varrho,\lambda)\leq\frac{Nd}{6}.
$$

Combining this with (2) proves the general-rank bridge inequality

$$
\boxed{\quad \mathcal C_n\geq\frac{N(N^2-1)}3 I.\quad}
\tag{5}
$$

No particular oscillator occupation or current ground vector was used. The constant is independent of $n$, $L$ and $g$.

## A completely positive bridge with no norm loss

For $n>0$, set

$$
\mathcal B_n(X)=\sum_A\bigl(B_n^AXB_{-n}^A+B_{-n}^AXB_n^A\bigr).
\tag{6}
$$

This is a bounded completely positive map, covariant under zero-mode $SU(N)$. It acts only on the zero modes and the $n$th oscillator packet. A finite Clifford completion of those $3d$ real generators has matrix dimension at most

$$
D_N=2^{\lceil3d/2\rceil}.
$$

A parity completion is only a representation device for this estimate; its normalized spectator trace leaves the physical map unchanged. For positive $X$, its partial trace over this finite factor obeys, by (5),

$$
\operatorname{Tr}_{D_N}\mathcal B_n(X)
\geq \frac{Nd}{3}\operatorname{Tr}_{D_N}X.
$$

Positive-operator pinching and Hilbert–Schmidt Cauchy give

$$
D_N^{-1/2}\|X\|_2
\leq\|\operatorname{Tr}_{D_N}X\|_2,
\qquad
\|\operatorname{Tr}_{D_N}Y\|_2\leq D_N^{1/2}\|Y\|_2.
$$

Hence

$$
\boxed{\quad
\|\mathcal B_n(X)\|_2\geq b_N\|X\|_2,
\qquad b_N=\frac{Nd}{3D_N}>0,
\quad X\geq0.
\quad}
\tag{7}
$$

All exterior degrees of freedom are retained in (7). In particular, the input need not factor across the selected packet and its complement.

## Gauge domain and a physical energy penalty

Use the inherited positive-amplitude realization

$$
X(h)\in\mathcal S_2(V_{\varrho})\otimes\mathrm{Cl}_{N-1},
\qquad X(h)\geq0,
$$

with its normalized Clifford trace, full Gauss domain and revised neutral center condition $\mathcal C X=X$. This includes scalar amplitudes $X_{\rm cur}\otimes I$. Let

$$
h_L=H_{0,L}^{\rm loc}-E_*(L)\geq0,
\qquad s=g^2L,
\qquad L\geq g^{-1}.
$$

The oscillator-parity operator is defined in the fixed Ramond chart, not as a global physical symmetry. It belongs to the chiral weak operator algebra; in the odd-Clifford case it preserves its central components. Thus $p_\pm=(I\pm\Pi)/2$ and $p_\pm Xp_\pm$ are meaningful positive amplitudes in this representation. They need not be center neutral.

Take $n=2$. On the whole $SU(N)$ alcove every root shift lies in $[-1,1]$, so the mode-two current jump coefficient matrix has an isotropic lower bound $a_NsI$, with $a_N>0$. The map $\mathcal B_2$ preserves residual Cartan neutrality. Its first current commutators are bounded uniformly in the current index, since

$$
[J_m^A,F_n^B]=if^{ABC}F_{m+n}^C.
$$

The general-rank weighted radial Hardy estimate in the inherited [wall theorem](../../adjoint-qcd2-sine-law-2/work/wall-capacity.md) controls every resulting divided soft-root remainder. The radial map is constant in this chart. Therefore the inherited reference form $\mathcal R_g$ satisfies

$$
\mathcal R_g[\mathcal B_2X]
\leq C_N\bigl(\mathcal R_g[X]+s\|X\|^2\bigr),
\qquad
\mathcal R_g[X]\leq C_N\bigl(h_L[X]+s\|X\|^2\bigr).
\tag{8}
$$

These are the same current-tail and radial estimates used in the preceding unit's [physical bridge construction](../../adjoint-qcd2-sine-law-2/work/current-saturation.md), with the new finite-rank bridge (5)–(7). Their constants may depend on $N$. Interior reconstruction and the inherited zero-capacity wall closure give the actual gauge form domain; an independent boundary condition has not been introduced.

Suppose $\|X\|=1$ and $X=p_\pm Xp_\pm$ almost everywhere. Then $T=\mathcal B_2X$ is positive and supported in the opposite parity block, so $\langle X,T\rangle=0$. Every one-chiral anticommutator has zero cross form between these orthogonal positive supports. The radial cross form also vanishes because the support projectors are constant. Every negative current jump has a nonpositive cross pairing. Keeping the mode-two odd part alone gives

$$
q_{L,0}(X,T)\leq-a_Ns\|T\|^2.
\tag{9}
$$

The calculation keeps the common scalar subtraction until the orthogonality makes it cancel. Root-dependent coefficients are handled by the positive isotropic lower bound, not replaced by a frozen-holonomy value.

Project the output onto the actual neutral sector,

$$
\mathcal P_0=\frac1N\sum_{j=0}^{N-1}\mathcal C^j.
$$

The center acts by positive-algebra automorphisms, including its Clifford action and holonomy pullback. Therefore

$$
\|\mathcal P_0T\|^2
=\frac1N\sum_j\langle T,\mathcal C^jT\rangle
\geq\frac{\|T\|^2}{N}\geq\frac{b_N^2}{N}.
\tag{10}
$$

Set $Y=\mathcal P_0T/\|\mathcal P_0T\|$. Since the input is neutral and the center commutes with the form,

$$
\langle X,Y\rangle=0,
\qquad h_L(X,Y)\leq-a_Nb_Ns.
$$

For $h_L[X]\leq s$, (8) and (10) give $h_L[Y]\leq C_Ns$. Positivity of $h_L$ on $(X+tY)/\sqrt{1+t^2}$ then gives

$$
0\leq h_L[X]+C_Nt^2s-2a_Nb_Nts.
$$

One fixed $t>0$ proves

$$
\boxed{\quad
h_L[X]\geq\varepsilon_N g^2L,
\qquad
X\geq0,\quad \mathcal CX=X,\quad\|X\|=1,
\quad X=p_\pm Xp_\pm,
\quad \varepsilon_N>0.
\quad}
\tag{11}
$$

Inputs with $h_L[X]>s$ obey the same result after decreasing $\varepsilon_N$. This is an extensive comparison with the actual ground energy, rather than a lower bound on one raw positive term.

## Stability against a small support error

The same construction has a quantitative version. The needed first and second current commutators of the parity projector are bounded uniformly in mode number. Directly from (1),

$$
[J_m^A,\Pi]=2B_m^A\Pi,\qquad m\ne0,
$$

and a second same-mode commutator is again a bounded finite sum of CAR products, by the affine Ward relation. Also $[L_0,\Pi]=[J_0^A,\Pi]=0$. These facts avoid treating $\Pi$ as a global symmetry or requiring an unjustified thermal comparison.

For an interior nonnegative cutoff $\chi(h)$ define

$$
\mathcal A_\chi(X)=\chi\,\mathcal B_2(p_\pm Xp_\pm).
$$

The inherited current-energy bound and the summable inverse-square coefficients give the operator-form commutator estimate

$$
\|[H_{0,L}^{\rm loc},\mathcal A_\chi]X\|
\leq C_{N,\chi}\bigl[s^{1/2}\mathcal R_g[X]^{1/2}+s\|X\|\bigr].
\tag{12}
$$

The interior cutoff controls the soft denominators. Current and radial domain preservation then identifies this form commutator with an operator commutator on $D(H_0)$, exactly as in the inherited rank-two construction; the new CAR bounds above supply the previously rank-specific input.

For $h_L[X]\leq\delta s$, normalize $X_t=e^{-h_L/s}X/\|e^{-h_L/s}X\|$. Spectral calculus gives

$$
\|X_t-X\|\leq C\sqrt\delta,
\qquad h_L[X_t]\leq C\delta s,
\qquad\|h_LX_t\|\leq C\sqrt\delta\,s,
\qquad\mathcal R_g[X_t]\leq C_Ns.
$$

The wall Hardy estimate permits one fixed interior cutoff retaining at least three quarters of its squared norm. Set $Z=p_\pm X_tp_\pm$, $W=X_t-Z$, and $T=\chi\mathcal B_2Z$. If $\|W\|$ is small, (7) and the retained norm give $h_L(Z,T)\leq-c_Ns$. Equation (12) gives $\|h_LT\|\leq C_Ns$. Center projection, applied only to the output, consequently yields

$$
h_L(X_t,\mathcal P_0T)
\leq-c_Ns+C_N\|W\|s.
$$

On the other hand, positivity of $h_L$ bounds the absolute value by $C_N\sqrt\delta\,s$. Returning from $X_t$ to $X$ proves constants $c_N,\delta_N>0$ such that

$$
\boxed{\quad
\|X-p_\pm Xp_\pm\|_2+\sqrt\delta\geq c_N,
\qquad h_L[X]\leq\delta g^2L,
\qquad 0\leq\delta\leq\delta_N.
\quad}
\tag{13}
$$

The norm includes the holonomy integration and normalized Clifford trace. Thus a positive neutral tangent family cannot asymptotically encode its entire support in one fixed oscillator-parity sector, at any rank.

## Why this does not yet give the primary deficit

The primary-affinity theorem requires incomplete distinguishability of $\rho=X^2$ and $U\rho U$ for a physical packet $U$. Equations (11)–(13) exclude one specific mechanism for perfect distinguishability: putting the whole amplitude in one fixed oscillator-parity support when $U$ is oscillator odd. They do not classify every support satisfying $PUP=0$, and they do not control the correlations of two parity components with the retained exterior. Nonzero weights in both components alone leave those correlations undetermined.

The complementary [local-current information estimate](local-current-information.md) makes the scale distinction quantitative at general rank. A finite family of actual smooth local current directions, at fixed physical width and fixed physical time, transfers only $O_N((gL)^{-1})$ oscillator-parity probability from a parity-supported input. Its binary entropy deficit can therefore remain of order $\log(gL)/(gL)$. This concerns those extracted directions with their exterior retained, not the full normal-ordered ground evolution, and the test inputs are not asserted to be tangent. The order-$g^2L$ long-wavelength bridge in (9) is absent from that isolated local refresh.

The new estimates use the Hamiltonian to rule out a general-rank information carrier. They do not supply the requested uniform strict deficit on an actual scalar-current tangent family. The unresolved step is to control the more general primary/exterior support information, or to show that near-maximal primary information forces a support pattern subject to an analogous extensive energy penalty. No mass coefficient or sine equality is claimed from this batch.
