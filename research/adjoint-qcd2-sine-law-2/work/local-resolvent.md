# Local resolvent Schatten bound with arbitrary exterior

Date: 2026-10-30. Status: a deterministic continuum theorem on a fixed auxiliary torus, including a weighted trace-class local/global inverse difference. Its constants depend on a local rough-gauge norm and fixed cutoff geometry; the exterior enters only through the positive-mass inverse bound. The canonical spatial Wilson regulator has the same theorem under an explicit uniform local multiplier hypothesis. A continuum gauge representative does not by itself verify that hypothesis for the canonical random histories or their exterior-conditioned law.

## Patch and operator

Fix a rectangular auxiliary torus $\mathbb T_0^2$ of side lengths $\ell_0,\ell_1$, spin-color dimension $r$, positive mass $m$, and a periodic or antiperiodic spin structure. A coordinate rectangle in its interior is identified with a rectangle of a larger spacetime. Every cutoff used below vanishes near the auxiliary seam. Thus no boundary condition for a first-order Dirac operator on an open rectangle is introduced.

In a fixed unitary trivialization, let $A_\mu$ be Hermitian matrix-valued distributions satisfying

$$
A_\mu\in C^{-\kappa}(\mathbb T_0^2)
=B^{-\kappa}_{\infty,\infty}(\mathbb T_0^2),
\qquad 0<\kappa<\frac12.
\tag{1}
$$

Write $M=\sum_\mu\|A_\mu\|_{C^{-\kappa}}$, and absorb the fixed representation and coupling into this norm or the constants. A field given only on the coordinate rectangle can be multiplied by a fixed smooth cutoff equal to one on the required matching region and then extended periodically by zero. Multiplication and extension across a region where that cutoff vanishes bound the resulting $M$ by a constant times the original local norm. The extension uses no exterior gauge information.

Let

$$
D_0=m+\gamma\cdot\partial,
\qquad D_0^{-1}=P^2U,
\qquad P=(m^2-\Delta)^{-1/4},
\qquad J=(1-\Delta)^{1/2},
\tag{2}
$$

where $U$ is unitary and commutes with $P$ and $J$. The fixed reference scale in $J$ is a choice of units; replacing $1$ by any positive physical reference scale only changes the constants.

## Rough multiplication and the symmetrized inverse

Choose

$$
\kappa<s<\frac12,\qquad t=\frac12-s>0.
$$

The elementary product estimate needed here is

$$
\|fg\|_{B^{\kappa}_{1,1}}
\leq C_{\kappa,s,\mathbb T_0}\|f\|_{H^s}\|g\|_{H^s}.
\tag{3}
$$

One proof uses a dyadic decomposition. For a low-high product, bound its $L^1$ norm by $\|S_{j-1}f\|_2\|\Delta_jg\|_2$ and sum $2^{\kappa j}\|\Delta_jg\|_2$ by Cauchy–Schwarz, using $s>\kappa$. For a high-high product, summing output frequencies below its input scale gives a factor $C2^{\kappa j}$, and $\sum_j2^{\kappa j}\|\Delta_jf\|_2\|\Delta_jg\|_2$ is bounded by the two $H^s$ norms. The finite low-frequency part is harmless. The same proof applies componentwise to spinors and matrix coefficients.

Duality with $C^{-\kappa}$ therefore defines the Hermitian multiplication form and gives

$$
\|M_A\|_{H^s\to H^{-s}}\leq C M.
\tag{4}
$$

Set

$$
K=PU\,i\gamma\cdot A\,P,
\qquad T=1+K.
$$

Since $PJ^t:L^2\to H^s$ is bounded, (4) gives the factorization

$$
K=J^{-t}B_AJ^{-t},
\qquad \|B_A\|\leq C_{m,\kappa,s,\mathbb T_0,r}M.
\tag{5}
$$

In particular $K$ is compact. For $E_Q=\mathbf1_{\{-\Delta\leq Q^2\}}$,

$$
\|(1-E_Q)K\|\leq CM(1+Q^2)^{-t/2}.
\tag{6}
$$

The Hermitian nature of $A$ and the free polar identity imply the bounded-form equality

$$
\operatorname{Re}(U^*T)=mP^2.
\tag{7}
$$

The [massive inverse lemma](determinant-inverse.md) applies. Choosing, for example, $Q=\max\{1,(2CM)^{1/t}\}$ in (6) gives

$$
\boxed{\quad
\|T^{-1}\|\leq\frac4m\sqrt{m^2+Q^2}
\leq C_{m,\kappa,s,\mathbb T_0,r}(1+M)^{1/t}.
\quad}
\tag{8}
$$

This argument needs compactness and the high-output tail; it does not require $K\in\mathcal S_4$. Consequently its roughness range is $\kappa<1/2$.

Define

$$
R_{\mathrm{loc}}=PT^{-1}UP,
\qquad D_{\mathrm{loc}}=R_{\mathrm{loc}}^{-1}.
\tag{9}
$$

The operator $R_{\mathrm{loc}}$ and its adjoint are injective, so its range is dense and its inverse is closed. Its domain has the explicit characterization

$$
D(D_{\mathrm{loc}})
=\{f\in H^{1/2}:D_0f+i\gamma\cdot Af\in L^2\},
\tag{10}
$$

with the displayed expression understood as a distribution using (4). To check (10), put $f=P\psi$; the equation $D_Af=g$ is precisely $T\psi=UPg$. Equation (7) then gives

$$
\operatorname{Re}\langle f,D_{\mathrm{loc}}f\rangle=m\|f\|^2,
\qquad \|R_{\mathrm{loc}}\|\leq\frac1m.
\tag{11}
$$

Smooth approximations give the same realization. Mollification need not converge in the original $B^{-\kappa}_{\infty,\infty}$ norm, but it converges in $C^{-\kappa'}$ for $\kappa<\kappa'<s$. Applying (3) with $\kappa'$ proves operator-norm convergence of $K$, and hence of (9).

## Local Schatten estimate

For every $p>2$, the exact free summability factor is

$$
Z_{p}(m,\mathbb T_0,r)
:=\|P\|_{\mathcal S_{2p}}^2
=\left[r\sum_{n\in\mathbb Z^2}
\left(m^2+\sum_{\mu=0}^1
\left(\frac{2\pi(n_\mu+\theta_\mu)}{\ell_\mu}\right)^2\right)^{-p/2}
\right]^{1/p}<\infty,
\tag{12}
$$

where $\theta_\mu=0$ or $1/2$ specifies the spin structure. Schatten Holder applied to (9) proves

$$
\boxed{\quad
\|R_{\mathrm{loc}}\|_{\mathcal S_p}
\leq Z_p\|T^{-1}\|
\leq C_{m,\kappa,s,p,\mathbb T_0,r}(1+M)^{1/t},
\qquad p>2.
\quad}
\tag{13}
$$

Equations (8) and (12) specify the mass, patch-size and rough-norm dependence. No exterior volume occurs.

## Localization with the full exterior

Let $D_{\mathrm{glob}}$ be a massive global operator agreeing with $D_{\mathrm{loc}}$ on a neighborhood of the support of a smooth real cutoff $\chi$. Let $R_{\mathrm{glob}}=D_{\mathrm{glob}}^{-1}$ and assume

$$
\|R_{\mathrm{glob}}\|\leq\frac1m.
\tag{14}
$$

The realizations must be compatible with multiplication by $\chi$. This includes smooth global connections and global $C^{-\kappa}$ connections with domain (10); their global rough norm may be arbitrarily large. It also includes weak or strong limits of smooth massive global approximants when their local coefficients converge as above. No bound on the gauge field in the exterior is used.

Interpret $\chi$ as a map from the global Hilbert space to the auxiliary torus by restriction and zero extension. On the natural domain,

$$
D_{\mathrm{loc}}\chi-\chi D_{\mathrm{glob}}
=B_\chi,\qquad B_\chi=\gamma\cdot\partial\chi.
$$

Multiplication by the two inverses gives the exact identity, with a plus sign,

$$
\boxed{\quad
\chi R_{\mathrm{glob}}
=R_{\mathrm{loc}}\chi+R_{\mathrm{loc}}B_\chi R_{\mathrm{glob}}.
\quad}
\tag{15}
$$

For rough natural realizations, (10) proves that $\chi R_{\mathrm{glob}}f$ lies in the local domain. Alternatively, establish (15) for the smooth approximants and pass to the limit; the bounds below pass by weak lower semicontinuity of Schatten norms. Therefore

$$
\boxed{\quad
\|\chi R_{\mathrm{glob}}\|_{\mathcal S_p}
\leq\|R_{\mathrm{loc}}\|_{\mathcal S_p}
\left(\|\chi\|_\infty+\frac{\|\gamma\cdot\partial\chi\|_\infty}{m}\right),
\qquad p>2.
\quad}
\tag{16}
$$

The adjoint construction gives the corresponding estimate for $R_{\mathrm{glob}}\chi$. For a transition over a fixed physical width $w$, the cutoff factor is at most $C(1+1/(mw))$. It contains no inverse lattice spacing and no exterior volume.

## Weighted local inverse

For a rough insertion, choose the stricter parameters

$$
0<\kappa<s<\frac16,
\qquad J_s=J^s=(1-\Delta)^{s/2}.
\tag{17}
$$

Then both $P\in\mathcal S_6$ and $J_sP\in\mathcal S_6$, since the latter has order $-1/2+s$ and $6(1/2-s)>2$ in two dimensions. Thus

$$
\|J_sR_{\mathrm{loc}}\|_{\mathcal S_3}
\leq\|J_sP\|_{\mathcal S_6}\|P\|_{\mathcal S_6}\|T^{-1}\|.
\tag{18}
$$

The same bound holds with the weight on the other side and for the adjoint inverse. Smooth cutoff multiplication is bounded on $H^s$, so inserting a cutoff immediately beside $J_s$ only changes the constant by its $H^s$ multiplier norm. Applying $J_s$ to (15) gives

$$
\boxed{\quad
J_s\chi R_{\mathrm{glob}}\in\mathcal S_3,
\qquad R_{\mathrm{glob}}\chi J_s\in\mathcal S_3,
\quad}
\tag{19}
$$

with bounds polynomial in $1+M$ and independent of the exterior. For example,

$$
\|J_s\chi R_{\mathrm{glob}}\|_3
\leq\|J_sR_{\mathrm{loc}}\|_3
\left(\|\chi\|_\infty+\|B_\chi\|/m\right).
\tag{20}
$$

## Trace-class local/global difference

Take smooth cutoffs $\chi_0,\chi_1,\chi_2$ in the matching patch with these nesting properties:

* $\chi_1=1$ on a neighborhood of $\operatorname{supp}\chi_0$.
* $\chi_2=1$ on a neighborhood of $\operatorname{supp}\chi_0$.
* $\operatorname{supp}\chi_2$ is contained in the region where $\chi_1=1$.

Put $B_i=[D,\chi_i]=\gamma\cdot\partial\chi_i$. In particular $\chi_2B_1=0$. The first application of (15), followed by the same commutator identity entirely on the auxiliary torus, gives

$$
\begin{aligned}
\Delta_0
&:=\chi_0(R_{\mathrm{glob}}-R_{\mathrm{loc}})\chi_0\\
&=\chi_0R_{\mathrm{loc}}B_1R_{\mathrm{glob}}\chi_0\\
&=\chi_0R_{\mathrm{loc}}B_2R_{\mathrm{loc}}B_1R_{\mathrm{glob}}\chi_0.
\end{aligned}
\tag{21}
$$

For the second equality on the last line, multiply $\chi_2R_{\mathrm{loc}}-R_{\mathrm{loc}}\chi_2=R_{\mathrm{loc}}B_2R_{\mathrm{loc}}$ on the left by $\chi_0$ and on the right by $B_1$. Both commutator signs in (21) are positive. The support condition $\chi_2B_1=0$ is essential; disjoint derivative supports alone would not be a sufficient formulation.

The three inverse factors in the last line of (21) now supply three Schatten-three factors. By (13) and (19),

$$
\boxed{\quad
J_s\Delta_0J_s\in\mathcal S_1,
\qquad
\|J_s\Delta_0J_s\|_1
\leq
\|J_s\chi_0R_{\mathrm{loc}}\|_3\,
\|B_2\|\,
\|R_{\mathrm{loc}}\|_3\,
\|B_1\|\,
\|R_{\mathrm{glob}}\chi_0J_s\|_3.
\quad}
\tag{22}
$$

Every factor on the right has a bound depending only on $m$, the fixed patch and cutoffs, and a polynomial in $1+M$. This is stronger than a localized compactness statement: the difference has enough smoothing at both ends to admit a rough local first variation.

Indeed, let $a\in C^{-\kappa}$ be Hermitian and supported in a region where $\chi_0=1$. The insertion $V_a=i\gamma\cdot a$ has the form

$$
V_a=J_s B_aJ_s,
\qquad \|B_a\|\leq C\|a\|_{C^{-\kappa}}.
$$

The relative first-variation functional is therefore well defined by

$$
\boxed{\quad
\mathcal L_a(R_{\mathrm{glob}}-R_{\mathrm{loc}})
:=\operatorname{Tr}(B_aJ_s\Delta_0J_s),
\qquad
|\mathcal L_a|\leq C\|a\|_{C^{-\kappa}}\|J_s\Delta_0J_s\|_1.
\quad}
\tag{23}
$$

For smooth fields and insertions, this is exactly the ordinary trace of the difference of the two first determinant variations. A canonically matched Majorana logarithm carries a factor $1/2$. Equation (23) controls the relative variation; identifying either individual renormalized determinant and its normalization remains necessary before integrating the score into a determinant comparison.

The restriction $s<1/6$ is only a convenient choice of equal Schatten exponents. In fact the weighted conclusion extends to the whole range $\kappa<s<1/2$. Choose $q_1>4/(1-2s)$ and $q_2>4$. Then $J_sP\in\mathcal S_{q_1}$ and $P\in\mathcal S_{q_2}$, so (9) gives

$$
J_sR_{\mathrm{loc}}\in\mathcal S_p
\quad\text{for every }p>\frac2{1-s},
$$

with the same polynomial rough-norm dependence. The localized global and adjoint versions follow from (15). Now choose $2/(1-s)<p<4$ and $q=p/(p-2)>2$. Since $2/p+1/q=1$, the last line of (21), with its weighted ends in $\mathcal S_p$ and its middle inverse in $\mathcal S_q$, is trace class. Thus (23), with the corresponding mixed-norm bound, is valid for every $0<\kappa<1/2$. This improvement does not require additional gauge regularity or any exterior estimate.

## Canonical spatial regulator

The [canonical history operator](determinant-seam.md) has $h=2a$, $v=1-ma$, and

$$
D_a=\gamma_0\partial_\tau+m+\frac vh
\left(1-P_-S-P_+S^\dagger\right),
\qquad P_\pm=\frac{1\pm\gamma_1}2.
\tag{24}
$$

Its temporal domain is the physical gauge-twisted domain. Cutoffs supported away from the temporal seam can be compared with an ordinary antiperiodic auxiliary torus. A cutoff wrapping that seam instead requires a compatible trivialization and retention of the transformed temporal connection.

On a fixed auxiliary torus the free singular-value symbol is

$$
\sigma_a(\omega,p)^2
=\omega^2+m^2+4b(m+b)\sin^2(hp/2),
\qquad b=v/h.
$$

For $ma\leq1/2$ and principal spatial momenta,

$$
\sigma_a(\omega,p)^2
\geq\omega^2+m^2+\frac3{\pi^2}p^2.
\tag{25}
$$

Thus $P_a=|D_{0,a}|^{-1/2}$ has a uniform $\mathcal S_{2p}$ norm for every $p>2$: the finite spatial Fourier sum is bounded by the full two-dimensional sum in (12), with the spatial momentum multiplied by $\sqrt3/\pi$. Likewise $J_{a,s}P_a\in\mathcal S_6$ uniformly for $s<1/6$. These are estimates for continuous Euclidean time and the actual canonical spatial regulator.

The remaining local coefficient hypothesis can be stated precisely. With $H_a^s$ the mixed time-continuum/spatial-discrete Fourier Sobolev space, assume

$$
\|D_{a,\mathrm{loc}}-D_{0,a}\|_{H_a^s\to H_a^{-s}}
\leq M_a,
\qquad \kappa<s<\frac12.
\tag{26}
$$

Uniform multiplier bounds for $(\operatorname{Ad}V_r-I)/h$ and $(\operatorname{Ad}V_{r-1}^\dagger-I)/h$, together with any temporal connection in the chosen trivialization, are sufficient: the remaining free shifts are bounded on $H_a^s$. Equations (25)–(26) imply the discrete version of (5), with constants independent of $a$. Wilson accretivity gives $\operatorname{Re}D_{a,\mathrm{loc}}\geq m$, so the inverse, local Schatten and weighted estimates follow with a polynomial dependence on $1+M_a$.

For arbitrary unitary link histories, the cutoff commutator already satisfies

$$
\|[D_a,\chi]\|
\leq\|\partial_\tau\chi\|_\infty
+v\operatorname{Lip}_h(\chi),
\qquad
\operatorname{Lip}_h(\chi)
=\sup_{\tau,r}\frac{|\chi(\tau,r+1)-\chi(\tau,r)|}{h}.
\tag{27}
$$

Hence (15)–(16) have no cutoff loss. For (21), choose the fixed collars wider than the hopping range and require $\chi_2=0$ at every site incident on an edge where $\chi_1$ changes. Then $\chi_2B_1=0$ remains exact, and the weighted trace-class theorem transfers under (26).

The hypothesis is nonempty. For uniformly bounded smooth local potentials, their exponentiated links have uniformly bounded coefficients in (26). More generally, if a specified scale-$h$ regularization satisfies $\|A_h\|_{C^{-\kappa}}\leq M$, $\|A_h\|_\infty\leq Ch^{-\kappa}M$, and a uniform discrete version of (4), then the unitary Taylor remainder gives

$$
\left\|\frac{e^{ihA_h}-I}{h}-iA_h\right\|_\infty
\leq Ch\|A_h\|_\infty^2
\leq Ch^{1-2\kappa}M^2.
\tag{28}
$$

For $\kappa<1/2$ this yields $M_a\leq C(M+M^2)$ on bounded ranges of $h$. Equation (28) concerns this specified link construction. It does not identify the canonical random histories with exponentials of a chosen continuum representative.

## Moment and conditioning scope

All deterministic constants above are polynomial in a norm of the field on one fixed patch. Consequently, all polynomial moments of that local norm imply all polynomial moments of the localized Schatten bounds, and of (22) after Holder. No independence between local and exterior fields is required for this implication.

For context, [Chevyrev–Shen, arXiv:2302.12160v3](https://arxiv.org/abs/2302.12160v3) construct a gauge-fixed continuum representative of the two-dimensional Yang–Mills law on a fixed torus and a decomposition into a Gaussian free field plus a more regular remainder. Applying the present deterministic theorem to such a representative is distinct from coupling it to the canonical spatial regulator.

An unconditional local moment estimate is also distinct from a moment estimate uniform after conditioning on arbitrary exterior data or multiplying by fractional Pfaffian weights. The present result removes the exterior volume from the deterministic resolvent constant once the local norm is supplied. It does not bound the conditional distribution of that norm, identify the canonical determinant limit, or by itself prove the center-block entropy or a composable confinement estimate.
