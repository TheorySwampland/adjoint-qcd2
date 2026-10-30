# Current gluing and the mass overlap

Date: 2026-10-29. This route supplies exact current and mass expectations in regularized boundary states, a finite-correlation-scale variational calculation for the massless current Hamiltonian, and an SU(2) positive-operator formulation of the mass channel. It does not prove that those trial states approximate the interacting vacuum closely enough, or that the true mass overlap stays nonzero per unit length. In particular it does not establish $\kappa_N\ne0$ for the specified ordered limits.

## What the available energy estimate enforces

The positive low-frequency Coulomb form can be retained in the proof of [extensive-stability.md](extensive-stability.md), rather than dropped. At each fixed $m,g>0$, its hard-tail estimate and extensive trial upper bound imply, for the continuum circle ground states,

$$
\langle H_{C,\leq\Lambda}^{\mathrm{positive}}\rangle\leq C_{N,m,g,\Lambda}L
$$

at a sufficiently large fixed physical split scale $\Lambda$. Constants are not known to be uniform as $m\downarrow0$. In the compact Cartan alcove the root phases are bounded by $2\pi$, so the covariant electric coefficient for Fourier index $n\geq2$ is bounded below by a constant times $g^2L/n^2$. Consequently

$$
\boxed{
\sum_{2\leq n\leq c\Lambda L}\frac1{n^2}
\int_{\mathcal A}J(h)\,dh\,
\sum_A\|Q_n^A\Psi_L(h)\|^2
\leq C_{N,m,g,\Lambda}.
}
\tag{1}
$$

Here $c>0$ is a fixed Fourier-convention constant. The statement uses the actual physical vector charges in the massive frame, conjugated with that frame; no replacement by auxiliary chiral currents is made.

Equation (1) is a useful screening estimate, but it does not imply $\|Q_n\Psi_L\|\to0$ for a fixed nonzero $n$. Its individual-mode consequence is only $\|Q_n\Psi_L\|^2\leq Cn^2$. The tempting argument that the Coulomb coefficient grows like $g^2L$ overlooks that the available total energy budget also grows like $L$. Summing (1) over logarithmic momentum bands gives average suppression across many bands, not a specified $L^{-1}$ rate in every low band.

Even perfect gluing of finitely many fermion modes would not by itself produce a bulk bilinear. For the spatially averaged mass operator restricted to $R$ positive modes per chirality, the CAR give

$$
\|O_R\|\leq\frac{(N^2-1)(R+1/2)}L.
\tag{2}
$$

Each paired nonzero-mode bilinear has norm one, while a Ramond zero-mode bilinear has norm $1/2$. Thus any $R=o(L)$ contribution vanishes as a density. A lower bound of order $g$ needs a band containing order $gL$ modes, or an equivalent local statement at physical distances of order $g^{-1}$.

## Exact regularized Ishibashi identity

Work next in the massless paired current theory at trivial holonomy. This is the current-algebra component of the gauge Hamiltonian; the following calculation does not identify its states with physical gauge-theory ground states. Use

$$
[J_n^A,J_{-n}^B]=if^{ABC}J_0^C+\kappa n\delta^{AB},
\qquad \kappa=N/2,\qquad d=N^2-1,
$$

and a commuting right current algebra $K_n$. For a paired integrable module $V_\lambda\otimes V_\lambda^*$, the formal affine Ishibashi vector obeys

$$
(J_n^A+K_{-n}^A)|I_\lambda\rangle\rangle=0.
$$

Let

$$
H_f=\frac{2\pi}{L}(L_0+\bar L_0-c/12),
\qquad
|I_\lambda(\tau)\rangle
=\mathcal Z_\lambda(\tau)^{-1/2}e^{-\tau H_f}|I_\lambda\rangle\rangle,
\quad \tau>0.
\tag{3}
$$

The regularized vector is normalizable and has finite free energy. Such regularization is standard in the boundary-state variational construction; [Cardy, arXiv:1706.01568v4, §1–2](https://arxiv.org/html/1706.01568) explicitly treats it as a trial state, not an exact interacting vacuum.

For $p_n=2\pi n/L$, commuting a current through the exponential gives

$$
J_n^A|I_\lambda(\tau)\rangle
=-e^{-2\tau p_n}K_{-n}^A|I_\lambda(\tau)\rangle.
\tag{4}
$$

The reduced density operator on the left module is proportional to $e^{-(8\pi\tau/L)L_0}$. Thermal cyclicity and the equal-color central commutator give

$$
a_n:=\sum_A\langle J_{-n}^AJ_n^A\rangle
=\frac{\kappa dn}{e^{4\tau p_n}-1}.
$$

The same holds for the right annihilation norm. Equation (4) then yields the exact identity

$$
\boxed{
\sum_A\langle Q_{-n}^AQ_n^A\rangle_{I_\lambda(\tau)}
=\kappa dn\tanh(\tau p_n),
\qquad Q_n=J_n+K_{-n},\quad n>0.
}
\tag{5}
$$

It is independent of the primary label $\lambda$. At fixed physical $\tau$ and fixed $n$, the right side is $2\pi\kappa d\tau n^2/L+O(L^{-3})$. Thus the desired strong gluing does occur in this family, with an explicit rate stronger than (1). The same parameter suppresses correlations above a physical momentum of order $\tau^{-1}$; it is not a regulator-scale smearing.

Exact unsmeared gluing cannot be imposed on a normalized finite-energy vector: the formal Ishibashi state has infinite norm and energy. In the regularized family, sending $\tau\to0$ improves gluing at every fixed physical momentum but sends the free energy density to infinity. A finite physical smearing scale is dynamically necessary.

## Bilinear in an explicit fermion-gluing state

The free-fermion boundary states of [Fukusumi–Tachikawa–Zheng, arXiv:2103.00746v2, equation (3.31)](https://arxiv.org/html/2103.00746) allow the mass expectation to be calculated directly, without importing a general fusion-rule formula. Let $\eta=\pm1$ label the two fermion-gluing signs. For each color and positive momentum, the normalized regularized pair state is

$$
\frac{|0\rangle-i\eta e^{-2\tau p}a^\dagger b^\dagger|0\rangle}
{\sqrt{1+e^{-4\tau p}}}.
\tag{6}
$$

Direct CAR evaluation gives

$$
\langle i(ab+a^\dagger b^\dagger)\rangle
=-\eta\,\operatorname{sech}(2\tau p).
$$

For $O=i\sum_A\psi_L^A\psi_R^A$, using fields normalized by $L^{-1/2}$, the Neveu–Schwarz and Ramond spatial cases are respectively

$$
\langle O\rangle_{\mathrm{NS}}
=-\eta\frac dL\sum_{r>0,\ r\in\mathbb Z+1/2}
\operatorname{sech}\frac{4\pi\tau r}{L},
$$

$$
\langle O\rangle_{\mathrm R}
=-\eta\frac dL\left[\frac12+
\sum_{n\geq1}\operatorname{sech}\frac{4\pi\tau n}{L}\right].
\tag{7}
$$

The Ramond zero-mode states satisfy $(\psi_{L,0}^A+i\eta\psi_{R,0}^A)|\eta\rangle_0=0$. They are the empty or filled states of the complex adjoint zero modes and are gauge singlets. Both parities, when different, are allowed by the input. Since $\int_0^\infty\operatorname{sech}x\,dx=\pi/2$, both versions give

$$
\boxed{\lim_{L\to\infty}\langle O\rangle=-\eta\frac d{8\tau}.}
\tag{8}
$$

These fermion-gluing states satisfy the current gluing condition because the currents are bilinear and independent of $\eta$. Hence two states with opposite nonzero bilinear have identical current expectations (5). Periodic spatial fermions do not remove this explicit variational mechanism.

For SU(2), one can also project the NS state onto its affine $j=0$ and $j=1$ components. Each diagonal mass expectation vanishes by left chiral parity. The normalized off-diagonal magnitude is

$$
\frac{(3/L)\sum_{r>0}\operatorname{sech}(4\pi\tau r/L)}
{\sqrt{1-(W/Z)^2}},
\quad
Z=\prod_{r>0}(1+e^{-4\tau p_r})^3,
\quad
W=\prod_{r>0}(1-e^{-4\tau p_r})^3.
\tag{9}
$$

The ratio $W/Z$ vanishes exponentially as $L/\tau\to\infty$, so (9) tends to $3/(8\tau)$. This exhibits the nonzero mass matrix within a regularized affine boundary-state family. Cardy's fusion-coefficient identity in §3.3 of the cited paper is a long-strip result derived for diagonal Virasoro minimal models; it should not be promoted to an exact finite-circle formula for this non-diagonal conformal embedding.

## Variational physical scale in the current Hamiltonian

For the explicit fermion-gluing state, the free excitation energy density is

$$
\frac{\langle H_f\rangle}{L}
=\frac{2d}{L}\sum_{r>0}\frac{p_r}{e^{4\tau p_r}+1}+O(L^{-2})
\longrightarrow\frac{\pi d}{192\tau^2}.
\tag{10}
$$

Use the current Coulomb normalization of the old [form calculation](../../adjoint-qcd2-sine-law/work/coulomb-form.md),

$$
H_C=\frac{g^2L}{4\pi^2}\sum_{n>0}\frac{Q_{-n}\cdot Q_n}{n^2}.
$$

Rather than assigning an absolute divergent scalar, compare two positive smearings. Equation (5) gives a convergent difference at every $L$, and its bulk limit is

$$
\begin{aligned}
e_C(\tau)-e_C(\tau_0)
&=\frac{g^2\kappa d}{4\pi^2}
\int_0^\infty\frac{\tanh(\tau p)-\tanh(\tau_0p)}p\,dp\\
&=\frac{g^2\kappa d}{4\pi^2}\log\frac{\tau}{\tau_0}.
\end{aligned}
\tag{11}
$$

For the last identity, differentiate with respect to $\tau$, use $\int_0^\infty\operatorname{sech}^2(\tau p)\,dp=1/\tau$, and fix the zero at $\tau=\tau_0$. The difference is integrable at both endpoints, so no interchange involving an unremoved ultraviolet divergence occurs.

The bulk trial-energy difference for this frozen-holonomy current model is consequently

$$
e_{\mathrm{trial}}(\tau)-e_{\mathrm{trial}}(\tau_0)
=\frac{\pi d}{192}(\tau^{-2}-\tau_0^{-2})
+\frac{g^2\kappa d}{4\pi^2}\log\frac\tau{\tau_0}.
\tag{12}
$$

It has its unique minimum at

$$
\tau_*^2=\frac{\pi^3}{12Ng^2}
\tag{13}
$$

in the stated current normalization. Equations (8) and (13) give a nonzero bilinear of order $g$ within this trial family. This is a controlled calculation of the proposed mechanism, not a calculation of the true condensate or of $c_N$.

There are two substantial barriers to using (12) as a proof. First, no matching lower bound makes the boundary-state trial density approach the true ground density: an $O(g^2)$ density error remains compatible with the variational principle and is larger than an arbitrarily small $gm$ response. Second, a frozen-holonomy current vector is not automatically a global physical section with the required center gluing and controlled radial energy. A scalar bump in the alcove supplies an admissible local trial section but can cost $O(g^2L)$, the same bulk scale as (12). That extra cost cannot be omitted when discussing the actual regulator.

## Exact Ramond module structure

There is a more structural way to pursue the same question. [Delmastro–Gomis, arXiv:2211.09036, equation (4.7)](https://arxiv.org/html/2211.09036#S4) gives the chiral Ramond branching identity

$$
Z_{\mathrm R-\mathrm{NS}}=2^{(N-1)/2}\chi_{\widehat\rho},
\qquad \widehat\rho=[1,1,\ldots,1].
$$

After pairing the two chiralities, including the odd-Clifford grading factor when necessary, this is the exact current-representation decomposition

$$
\mathcal F_{\mathrm R,L}\widehat\otimes\mathcal F_{\mathrm R,R}
\cong
(V_\rho\otimes V_\rho^*)\otimes\mathbb C^{2^{N-1}}.
\tag{14}
$$

All current modes act trivially on the final finite multiplicity. This is ultraviolet representation theory, not an assumed infrared vacuum count. The local massless free Hamiltonian, gauge charge terms and electric couplings expressed in currents consequently do not act on that multiplicity. Connected gauge transformations share this property.

Global center transport is still material. The center's affine spectral flow fixes the weight $\widehat\rho$, whose affine labels are all one, but its implementer can have a nontrivial finite matrix on the multiplicity space. The character does not fix that matrix or its scalar phase. The regulator's actual gluing is needed to identify which copies lie in each stipulated sector. Nor does (14) alone identify the interacting mass operator's reduced matrix elements.

## Hilbert–Schmidt cone and the SU(2) mass map

Identify $V_\rho\otimes V_\rho^*$ with Hilbert–Schmidt operators $X$ on $V_\rho$. With the contragredient right action,

$$
Q_nX=J_nX-XJ_n,
\qquad
H_fX=\frac{2\pi}{L}(L_0X+XL_0)+\text{scalar}.
\tag{15}
$$

The current Coulomb term is a sum of squared commutators. Resolving a complex Fourier current into Hermitian real and imaginary parts, its symmetric pair has the form $\sum_a w_a[Y_a,[Y_a,X]]$, $w_a\geq0$.

For bounded operators first, the semigroup generated by

$$
\mathcal H(X)=hX+Xh+\sum_aw_a[Y_a,[Y_a,X]]
\tag{16}
$$

preserves the cone $X\geq0$. Indeed, the first term evolves $X$ to $e^{-th}Xe^{-th}$; for one self-adjoint $Y$, the second evolves it by a Gaussian average of $e^{isY}Xe^{-isY}$. Trotter products preserve positivity. This gives a genuine positivity mechanism for paired current dynamics, different from spatial reflection positivity of the periodic ring.

In finite dimension a ground eigenoperator can therefore be chosen positive. If the $Y_a$ act irreducibly, it is faithful. To see the latter directly, let $X\geq0$ satisfy $\mathcal H(X)=E_0X$ and let $v\in\ker X$. Taking its matrix element gives

$$
0=-2\sum_aw_a\langle Y_av,XY_av\rangle.
$$

Thus $\ker X$ is invariant under all relevant $Y_a$; irreducibility forces it to be zero. Extending this argument to the unbounded affine currents and the dynamical holonomy requires form convergence and global cone preservation. Those extensions have not been established here. A projection onto finitely many affine energy levels must also preserve the symmetric commutator structure; blindly truncating one ordering of $J_{-n}J_n$ can spoil it.

At SU(2), the twofold Ramond multiplicity makes the mass-channel identity particularly concrete. Choose one ungraded chiral Ramond Clifford representation $F_n^A$ on $V_\rho$, with

$$
\{F_n^A,F_m^B\}=\delta^{AB}\delta_{n,-m},
\qquad F_n^{A\dagger}=F_{-n}^A.
$$

Two anticommuting Klein matrices $\gamma_L,\gamma_R$ on $\mathbb C^2$, each squaring to one, implement the two chiralities' mutual anticommutation. Choose the right contragredient so that (15) holds. For the symmetric mode cutoff of the spatially averaged bilinear, the exact CAR identity is

$$
O_RX=S\Phi_R(X),
\qquad S=i\gamma_L\gamma_R,
\qquad
\Phi_R(X)=\frac1L\sum_{|n|\leq R,A}F_n^AXF_n^{A\dagger}.
\tag{17}
$$

The matrix $S$ has eigenvalues $\pm1$. An overall convention for the physical mass source may exchange these signs, but cannot change the completely positive structure of $\Phi_R$. For any positive Hilbert–Schmidt operator $X$,

$$
\boxed{
\langle X,\Phi_R(X)\rangle_{\mathrm{HS}}
=\frac1L\sum_{|n|\leq R,A}
\|X^{1/2}F_n^AX^{1/2}\|_{\mathrm{HS}}^2\geq0.
}
\tag{18}
$$

It is strictly positive for faithful nonzero $X$, already using a nonzero Ramond zero-mode matrix. Every additional mode contributes nonnegatively. This is a useful target-specific sign and support mechanism: if the physical massless ground field can be placed in this cone, the reduced mass overlap becomes a sum of squares.

Equation (18) does not yet prove a bulk lower bound. Faithfulness gives no dimension- or circumference-uniform smallest eigenvalue, and a zero-mode contribution alone is of order $L^{-1}$. A sufficient new quantitative target is

$$
\frac1L\sum_{|n|\leq\epsilon gL,A}
\|X_L^{1/2}F_n^AX_L^{1/2}\|_{\mathrm{HS}}^2
\geq b g,
\qquad b,\epsilon>0,
\tag{19}
$$

with the actual normalized ground operator, its holonomy integration, its sector matching, and a bound uniform at large $L$. The remaining ultraviolet modes cannot cancel this lower bound once (18) is applicable. Finiteness of the full mass response and its relation to the continuum-first small-positive-mass derivative still require separate control.

The single reduced channel in (17) is special to SU(2). The diagonal adjoint fusion coefficient equals the number of nonzero affine Dynkin labels minus one, as proved by [Urichuk–Walton, arXiv:1606.03842](https://arxiv.org/abs/1606.03842). Since every affine label of $\widehat\rho$ is one,

$$
N_{\mathrm{adj},\rho}^{\rho}=N-1.
$$

Thus the higher-rank fermion field has multiple adjoint intertwiner channels. The current multiplicity factorization (14) does not by itself make their dynamical overlaps a single scalar multiplying the already derived infrared mass matrix.

## An actual current-family test of the available bounds

The weakness of an extensive bound and qualitative positivity can be demonstrated within the same SU(2) Ramond current module, without replacing the gauge dynamics by a generic finite-dimensional example.

Let $\Pi=(-1)^{\mathcal N_{\mathrm{osc}}}$ be the parity of the nonzero Ramond oscillator modes, excluding the zero modes, and set $P=(1+\Pi)/2$. It commutes with the chiral free Hamiltonian $h_{\mathrm{ch}}$ and with the zero-mode fermions, but every nonzero $F_n^A$ changes its sign. For fixed $\tau>0$, define positive Hilbert–Schmidt operators

$$
Y=e^{-2\tau h_{\mathrm{ch}}},\qquad
X_\epsilon=[P+\epsilon(1-P)]Y,
\qquad 0\leq\epsilon\leq1.
\tag{20}
$$

They are normalized by their Hilbert–Schmidt norm when used as paired states. For every $\epsilon>0$, $X_\epsilon$ is faithful. For $n\ne0$, $F_nP=(1-P)F_n$, so cyclicity and $[P,Y]=0$ give the exact numerator identity

$$
\operatorname{Tr}(X_\epsilon F_n^A X_\epsilon F_n^{A\dagger})
=\epsilon\operatorname{Tr}(YF_n^AYF_n^{A\dagger}).
\tag{21}
$$

Writing $Z=\operatorname{Tr}Y^2$ and $W=\operatorname{Tr}(\Pi Y^2)$,

$$
\|X_\epsilon\|_{\mathrm{HS}}^2
=\frac{1+\epsilon^2}{2}Z+\frac{1-\epsilon^2}{2}W,
\qquad
\frac WZ=\prod_{n>0}\tanh(2\tau p_n)^3.
$$

The ratio $W/Z$ tends to zero exponentially as $L/\tau\to\infty$. Thus the bulk mass overlap in (18) is the unfiltered value multiplied by

$$
\frac{2\epsilon}{1+\epsilon^2}.
\tag{22}
$$

At $\epsilon=0$ every nonzero-mode contribution vanishes exactly. The remaining zero-mode contribution is exactly $3/(2L)$, since the zero modes commute with both $P$ and $Y$ and each has square $1/2$. For positive $\epsilon$ the bulk overlap is positive but can be arbitrarily small.

These states retain uniform extensive energy bounds. Their free-energy expectation is at most twice the unfiltered thermal value because $\|X_\epsilon\|_{\mathrm{HS}}^2\geq Z/2$. For the vector currents, all terms in $J_n$ containing two nonzero oscillators preserve $\Pi$. Only the finitely many terms involving one zero mode and one nonzero mode fail to commute with $P$:

$$
J_{n,\mathrm{odd}}^A=-if^{ABC}F_0^BF_n^C,
\qquad n\ne0.
\tag{23}
$$

Their operator norm, and hence $\|[J_n^A,P]\|$, is bounded independently of $n$ and $L$. Expanding $[J_n,X_\epsilon]$ and using (5) therefore proves

$$
\frac{\|[J_n,X_\epsilon]\|_{\mathrm{HS}}^2}
{\|X_\epsilon\|_{\mathrm{HS}}^2}
\leq C\,[\kappa dn\tanh(\tau p_n)+1],
\tag{24}
$$

uniformly in $\epsilon$. Summing (24) with $n^{-2}$ through a fixed physical momentum cutoff gives a bounded quantity independent of $L$. Above that cutoff, the old massless current tail estimate applies using the uniform free-energy density bound. With one common local Coulomb scalar subtraction, the renormalized current energy is consequently $O(L)$ uniformly in this family.

Thus the current-theory versions of the available extensive bounds, and even faithfulness of the Hilbert–Schmidt representative, allow arbitrarily small bulk mass overlap. This family is not asserted to minimize the interacting energy, or to satisfy the regulator's full holonomy and center gluing. Its role is precise: those bounds alone cannot prove (19). Ground-state optimality, a stronger gluing estimate, or a quantitative positivity-improvement bound must enter the argument.

### Exact energy penalty inside the family

The same construction admits a stronger calculation: suppressing the overlap in this way has a positive Coulomb density cost, even though it respects the extensive bound.

Set

$$
b=\frac{8\pi\tau}{L},\qquad x=\frac{bn}{2}=2\tau p_n,
\qquad w=\frac WZ=\prod_{r\geq1}\tanh(br/2)^3,
$$

$$
A_\epsilon=\frac{1+\epsilon^2}{2},\qquad
B_\epsilon=\frac{1-\epsilon^2}{2},\qquad
D_\epsilon=A_\epsilon+B_\epsilon w.
$$

Let $q_n(X)=\sum_A\|[J_n^A,X]\|_{\mathrm{HS}}^2/\|X\|_{\mathrm{HS}}^2$. Splitting the current into its even and odd parts under $\Pi$, evaluating the zero-mode contraction in (23), and applying ordinary or parity-twisted thermal cyclicity gives

$$
\boxed{
q_n(X_\epsilon)-q_n(Y)
=\frac{3\operatorname{sech}x}{D_\epsilon}
\left[
A_\epsilon-\epsilon+
B_\epsilon w\frac{\cosh x}{\cosh x+1}
\right].
}
\tag{25}
$$

Here are the thermal contractions needed to reproduce (25). With $r=e^{-bn}$ and $C=\kappa d=3$, the unfiltered and parity-weighted annihilation norms of the odd current are $Cr/(1+r)$ and $-Cwr/(1-r)$. The parity-weighted norm of the even current is

$$
\frac{Cwr}{1-r}\left[n-\frac{1+r}{1-r}\right].
$$

The even-current commutator norm in $X_\epsilon$ is $(e^x-1)^2$ times its $A_\epsilon,B_\epsilon$ weighted annihilation norm, divided by $D_\epsilon$. The odd-current norm is $C[1-(\epsilon/D_\epsilon)\operatorname{sech}x]$. Subtracting $q_n(Y)=Cn\tanh(x/2)$ gives (25).

Since $A_\epsilon-\epsilon=(1-\epsilon)^2/2\geq0$, equation (25) is nonnegative, and its bracket is at most $D_\epsilon$. Therefore

$$
0\leq q_n(X_\epsilon)-q_n(Y)\leq3
$$

uniformly in $L,n,\epsilon$. For each fixed $n$, its large-$L$ limit is $3[1-2\epsilon/(1+\epsilon^2)]$. Dominated convergence with $\sum_{n\geq1}n^{-2}=\pi^2/6$ now proves, with the common Coulomb subtraction canceled,

$$
\boxed{
\lim_{L\to\infty}
\frac{\langle H_C\rangle_{X_\epsilon}-\langle H_C\rangle_Y}{L}
=\frac{g^2}{8}\left(1-\frac{2\epsilon}{1+\epsilon^2}\right).
}
\tag{26}
$$

The free-energy density difference tends to zero. Explicitly it is controlled by the derivative of $\log D_\epsilon$; one has

$$
w'(b)=3w\sum_{r\geq1}\frac r{\sinh(br)}=O(b)
\quad(b\downarrow0),
$$

using $w\leq\tanh(b/2)^3$ and the $O(b^{-2})$ bound on the sum. Converting conformal energy to physical density adds the factor $4\pi/L^2$. Thus (26) is also the total bulk variational-energy penalty in this fixed-holonomy current model.

Within this actual current family, reducing the mass overlap raises the energy, and eliminating its bulk value costs $g^2/8$. This is evidence for the dynamical mechanism being sought, not a universal inequality for all current states. It does not prove that the unfiltered family attains the true ground density, or prohibit a different family with both lower energy and vanishing overlap.

## Result boundary

The current-gluing picture now has explicit quantitative content: the residual (5), the nonzero periodic-spin ansatz response (7)–(8), the current-energy optimum (12)–(13), and the SU(2) positive reduced mass map (17)–(18). None is an inference from anomaly or a generic gap assumption.

The main missing estimate has also become sharper. The presently proved extensive energy bound does not force the required physical-band coherence, as the Ramond current family (20) demonstrates directly. A successful next step would either control the true ground state's error relative to a boundary-state family, or establish the global Hilbert–Schmidt cone construction and a quantitative lower bound such as (19). Setting currents to zero formally, or evaluating a finite number of strongly coupled Fourier modes, supplies neither statement.
