# Electric cost of a prepared screening multiplet

Date: 2026-10-29. Status: a fixed-size prepared-multiplet estimate including the full vacuum-subtracted electric form, a local exclusion bound useful for an occupied buffer, and an explicit obstruction to a fresh product reset at a sharp electric boundary. These results do not yet give a source-absorption channel on the actual sewn state with a proved total energy cost. In particular, the desired joining inequality is not asserted.

## The distinction needed for insertion

The [screening-buffer construction](screening-buffer.md) embeds any center-neutral $R$ isometrically in $q_R$ distinct adjoint orbitals, with

$$
q_R^2\leq C_N[1+C_2(R)],\qquad
\iota_R^\dagger F_m\iota_R\leq C_{N,m,b}[1+C_2(R)]I_R
\tag{1}
$$

on a fresh buffer of fixed size $b$. This is a preparation from the free vacuum. Applying its creating polynomial to an occupied state is not an isometry. The occupied-buffer isometry instead reserves modes with a unilateral shift, but its free-energy compression alone does not bound the physical electric energy.

There are consequently two different questions.

* Does the prepared multiplet itself have a finite full electric energy with the required Casimir dependence? The answer below is affirmative for the centered interval form and for a fixed-circle trial with the corresponding external static source.
* Can it replace the genuine source in the sewn target while preserving the long-core state and keeping the interface electric cost finite? The present record does not complete that state-map estimate.

The second question must retain correlations at the physical boundaries. A fresh independent vacuum factor does not provide them automatically.

## Direct finite-particle electric estimate

There is a short prepared-state proof that works even for sharp prefix indicators and keeps the complete vacuum leakage. It is preferable to inferring an electric bound from a free-energy compression.

Let $\psi$ have exactly $q$ massive quasiparticles, all in a one-particle subspace $\mathfrak k$ of dimension at most $dq$, where $d=N^2-1$. Every state in the multiplet preparation (1) has this property. For a real bounded spatial smearing $f$ and one Hermitian color charge, write its normal-ordered quadratic CAR expression as

$$
Q(f)=d\Gamma(A_f)+B_f+B_f^\dagger.
\tag{1a}
$$

The scalar is zero in the color-invariant reference vacuum. The underlying physical one-particle charge is multiplication by $f$ times a fixed color matrix. Consequently its number and pairing block operator norms are at most $C_N\|f\|_\infty$, independently of the mode cutoff. These statements can first be made in the exact finite CAR system.

The three terms in (1a) land in mutually orthogonal particle-number sectors $q$, $q-2$, and $q+2$. There are therefore no mixed terms in $\|Q(f)\psi\|^2$. The number term is at most $C_Nq^2\|f\|_\infty^2$. In the pair annihilator, only the compression of its kernel to $\mathfrak k$ contributes. This compressed kernel has squared Hilbert–Schmidt norm at most $C_Ndq\|f\|_\infty^2$. The quadratic-CAR pair bound then gives

$$
\|B_f\psi\|^2\leq C_Nq^2\|f\|_\infty^2.
$$

For the full pair creator, one must retain all modes outside $\mathfrak k$. Its CAR commutator gives

$$
\|B_f^\dagger\psi\|^2-\|B_f^\dagger\Omega_m\|^2
=\|B_f\psi\|^2-\langle d\Gamma(D_f)\rangle_\psi,
\qquad \|D_f\|\leq C_N\|f\|_\infty^2.
$$

Thus the possibly divergent full vacuum contraction cancels exactly before estimating anything, and

$$
\boxed{\quad
\left|\langle Q(f)^2\rangle_\psi
-\langle Q(f)^2\rangle_{\Omega_m}\right|
\leq C_N(q^2+q)\|f\|_\infty^2.\quad}
\tag{1b}
$$

No regularity of $f$ beyond boundedness is used. The assertion is a uniform estimate on the subtracted expression, not finiteness of either raw norm for a sharp indicator.

The centered cumulative current is $Q(f_s)$ with

$$
f_s(x)=\mathbf1_{[0,s]}(x)-\frac{b-x}{b},\qquad 0\leq s\leq b,
$$

so $\|f_s\|_\infty\leq1$ and its integrated square is precisely the $G_D$ form below. Integrating (1b) over $s$ proves its electric preparation bound directly:

$$
\left|\left\langle
\left[\frac{g^2}{2}\int_0^b Q(f_s)^2ds\right]_{\Omega_m\text{-sub}}
\right\rangle_\psi\right|
\leq C_Ng^2b(q^2+q).
\tag{1c}
$$

Since $q_R^2\leq C_N[1+C_2(R)]$, this is Casimir linear. It uses the full $Q(f_s)^2$, including every component leaving the encoding range.

If an independent source electric operator $B$ has $B^2=C_2(R)$, its cross term with $Q(f)$ is also controlled: the pairing terms change the fixed fermion number and have zero expectation, even when source color is entangled with the multiplet. The number-preserving term has norm at most $C_Nq\|f\|_\infty$, giving a cross expectation at most $C_Nq\sqrt{C_2(R)}\|f\|_\infty$. This remains Casimir linear. It does not bound a raw target point field whose variance is not controlled by $C_2(R)$.

## A fixed-circle current-form upper bound

Fix $b,m>0$ and use the color-invariant massive free vacuum on a circle of circumference $b$. Let $F_m$ be its excitation energy and $Q_n^A$ the physical vector-charge modes. The fixed-circle current construction in the old [Coulomb-form record](../../adjoint-qcd2-sine-law/work/coulomb-form.md), with its finite-CAR implementation, gives

$$
\left|\left\langle
\sum_{n>0}\frac{Q_{-n}\cdot Q_n-v_m(n)}{n^2}
\right\rangle_\psi\right|
\leq C_{N,m,b}\langle F_m+1\rangle_\psi.
\tag{2}
$$

This is a bound on the complete vacuum-subtracted form. It includes the pair-creation contractions and does not replace $\iota_R^\dagger Q_n^\dagger Q_n\iota_R$ with the square of a compressed charge.

For completeness, its proof at fixed $b$ uses a large but fixed mode split. The finitely many low charge modes are bounded from $D((F_m+1)^{1/2})$ into Fock space. The high form has arbitrarily small relative bound after the common vacuum subtraction. Their sum gives (2). Equivalently, the auxiliary chiral currents in the massive quasiparticle CAR space give

$$
\|Q_n^A\psi\|\leq C_{N,m,b}\left[
\|(F_m+1)^{1/2}\psi\|+\sqrt{1+|n|}\,\|\psi\|\right].
\tag{3}
$$

Equation (3) is useful for individual smeared currents; its squared bound must not be summed against $n^{-2}$ before subtracting the vacuum. Equation (2) uses the actual cancellation first.

No translation invariance of $\psi$ is required in (2) or (3). The circumference is fixed here, so these are not the thermodynamic local-current bounds applied to an inhomogeneous state.

## Exact centered interval form

Cut the same circle at zero and identify its coordinate with $[0,b]$. Define

$$
G_D(x,y)=\min(x,y)-\frac{xy}{b},
$$

and the zero-mean periodic inverse-Laplacian kernel

$$
G_P(x,y)=\frac b{12}-\frac{|x-y|}{2}
+\frac{(x-y)^2}{2b},\qquad 0\leq x,y\leq b.
$$

They have the exact difference

$$
G_D(x,y)=G_P(x,y)+f_b(x)+f_b(y)-\frac b{12},
\qquad f_b(x)=\frac{x(b-x)}{2b}.
\tag{4}
$$

For $Q[f_b]=\int_0^b f_b(x)\rho(x)dx$ and $Q_0=\int_0^b\rho(x)dx$, it follows on every finite-current core that

$$
\begin{aligned}
\int dx\,dy\,G_D(x,y)\rho(x)\cdot\rho(y)
={}&\int dx\,dy\,G_P(x,y)\rho(x)\cdot\rho(y)\\
&+\sum_A\{Q_0^A,Q^A[f_b]\}-\frac b{12}Q_0^2.
\end{aligned}
\tag{5}
$$

The massive vacuum is a total-color singlet. Therefore the last two terms have zero vacuum expectation, and the two kernels in (5) have the same scalar ultraviolet subtraction. The centered interval form has no additional boundary logarithm.

The profile $f_b$ vanishes at both endpoints and has Fourier coefficients of order $b^2/n^2$. Equation (3) therefore proves the genuine operator-to-form-domain estimate

$$
\|Q^A[f_b]\psi\|\leq C_{N,m,b}\|(F_m+1)^{1/2}\psi\|.
\tag{6}
$$

Let $\psi$ lie in the color multiplet $R$, so $Q_0^2\psi=C_2(R)\psi$. Cauchy–Schwarz, (2), and (5)–(6) yield

$$
\left|\left\langle
\left[\int G_D\rho\rho\right]_{\Omega_m\text{-sub}}
\right\rangle_\psi\right|
\leq C_{N,m,b}\left[
\langle F_m+1\rangle_\psi+C_2(R)
\right].
\tag{7}
$$

This estimate keeps the full charge norm, including its components outside the chosen multiplet preparation subspace. Inserting (1) gives

$$
\boxed{\quad
\iota_R^\dagger
\left[\frac{g^2}{2}\int G_D\rho\rho\right]_{\Omega_m\text{-sub}}
\iota_R
\leq C_{N,m,g,b}[1+C_2(R)]I_R.
\quad}
\tag{8}
$$

Color invariance makes this compression scalar by Schur's lemma. The inequality also follows directly by applying (7) to every unit vector in $V_R$.

The mean-electric term is separate. If a proposed interface supplies an exterior operator $\overline B$ with finite squared norm and identifies the buffer mean with $\overline B$ plus a bounded linear combination of the source generators, then

$$
\frac{g^2b}{2}\langle\overline E^2\rangle
\leq C_{N,g,b}\left[
\langle\overline B^2\rangle+C_2(R)
\right].
\tag{9}
$$

Together, (1), (8), and (9) give the desired Casimir-linear energy bound for that supplied mean-electric interface. Equation (9) is an explicit hypothesis about the interface; matching a raw point electric field is not equivalent to supplying it.

## Fixed-circle trial with an external static source

There is also a full gauge-theory preparation consequence. Attach an external $R^*$ source at one point of a fixed circle of circumference $b$, with $p(R)=0$. The Gauss charge is the fermion charge plus that point source. The nonzero-mode Coulomb charge is schematically $Q_n+J_R$, with the corresponding bounded root shifts at nontrivial holonomy. Its extra terms relative to (2) are

$$
\sum_{n\ne0}\frac{J_R^2+Q_{-n}\cdot J_R+J_R\cdot Q_n}{n^2},
\tag{10}
$$

up to the fixed physical factor and finitely many shifted soft terms. The pure source sum is finite and proportional to $C_2(R)$. Equation (3) bounds its cross term by

$$
C_{N,m,b}\sqrt{C_2(R)}\,
\langle F_m+1\rangle^{1/2}
\leq C'_{N,m,b}\left[C_2(R)+\langle F_m+1\rangle\right].
\tag{11}
$$

The convergence is actual: $\sum n^{-2}\sqrt n<\infty$. There is no added source-dependent ultraviolet counterterm in (10).

For a physical trial section, take a smooth holonomy bump supported strictly inside a regular alcove patch. Prepare the multiplet by the covariant half-projection orbitals used in screening-buffer.md and contract its color with $R^*$. Extend gauge-equivariantly and, if needed, project over a disjoint center orbit to select a prescribed flux sector. This is a norm-preserving finite-dimensional color contraction, not a projection onto rare edge representations.

On the support of the bump all soft denominators have a fixed positive lower bound. Their full charge norms are bounded by $C(F_m+1+C_2(R))$. The free orbital energy is uniformly $O(q_R^2+mq_R)$ on this fixed patch. The first holonomy derivative of its one-particle frame has bounded operator norm at fixed $m,b$; differentiating a $q_R$-particle wedge costs at most $Cq_R$ in norm. Its squared rotor contribution is consequently $O(1+q_R^2)$, including the fixed vacuum derivative and bump derivative. If the chosen constant-gauge frame transports the external source as well, its logarithmic derivative is a bounded linear combination of the $R^*$ generators and adds at most $C C_2(R)$ to this estimate; that connection is retained. Since $q_R^2\leq C_N[1+C_2(R)]$, the complete renormalized trial energy satisfies

$$
\boxed{\quad
E_{\mathrm{trial},R}^{\mathrm{static}}(b;m,g)
\leq C_{N,m,g,b}[1+C_2(R)].\quad}
\tag{12}
$$

This is a prepared-state upper bound, not a uniform operator bound on every state with source $R$. It includes the fermion, rotor, soft Coulomb, hard Coulomb, and source cross terms. A common local scalar density is used; changing from the convenient fixed-circle vacuum subtraction changes (12) by a finite constant depending on $N,m,g,b$, which is harmless because $b$ is fixed.

The result shows that a genuine center-neutral source can be screened at finite full gauge energy in an independently prepared fixed-size system. It does not identify that system with a segment of the sewn target without paying for its interfaces.

## Why a sharp fresh reset fails

Suppose one appends an independent buffer while holding the original boundary value $B=E(0)$ fixed, and uses

$$
E(x)=B+\int_0^x\rho(y)dy.
\tag{13}
$$

The current kernel in its integral electric energy is

$$
G_B(x,y)=b-\max(x,y)
=G_D(x,y)+b\,w(x)w(y),\qquad w(x)=1-x/b.
\tag{14}
$$

Unlike $f_b$, the extension of $w$ by zero has a jump at the left endpoint. Its Fourier coefficient is $O(1/n)$ with nonzero leading coefficient. Hence even the free vacuum has

$$
\|Q[w]\Omega_m\|^2
\sim c_N\log(\text{ultraviolet cutoff}),\qquad c_N>0.
\tag{15}
$$

Equation (14) exhibits the extra anchor logarithm directly. The centered kernel $G_D$ has the ordinary local vacuum divergence; the last term adds another positive logarithm. If the fresh factor is independent and color neutral, its cross expectation with an exterior $B$ vanishes, so it cannot cancel (15). If the original point field $B$ itself has its usual divergent vacuum variance, copying it unchanged over a new positive length creates a further uncontrolled contribution.

This is why a product reset at a sharp cut is not a finite-cost implementation of (8). In a legitimate sewn state, the point field and the current vacuum are correlated, and completing the mean square preserves that cancellation. The [averaged-electric estimate](averaged-electric.md) controls a mean inherited from a smooth collar; it does not authorize replacing that mean by an unrelated sharp endpoint value.

## A new local exclusion estimate for the occupied route

The separate [local Pauli calculation](local-pauli.md) proves, for a translation-invariant scalar-quasiparticle state with $e=\langle F_m\rangle/L$ and an interval $I$ of width $b\leq L/2$,

$$
\boxed{\quad
\langle\mathcal N_I^2\rangle
\leq2\pi d\,b^2e+d\,b e/m,
\qquad d=N^2-1.\quad}
\tag{16}
$$

It also has an averaged-location version without translation invariance. The proof uses the positive regional fractional kinetic form on $I$, an elementary partition estimate for its eigenvalues, and Pauli filling; it does not assume Gaussian statistics or a pointwise density bound.

If $S_J$ is the occupied-buffer one-particle isometry and $A_x=1_{I\cap(-\infty,x)}T$ is a scalar-quasiparticle cumulative color charge, then the full intertwining defect satisfies

$$
\|[d\Gamma(A_x)\Gamma(S_J)
-\Gamma(S_J)d\Gamma(A_x)]\psi\|
\leq2\|T\|\,\|\mathcal N_I\psi\|.
\tag{17}
$$

This is a bound on the full vector defect, not merely the compression of $d\Gamma(A_x)$. It includes the component leaving the range of $\Gamma(S_J)$. Integrating its square across the buffer and using (16) yields a finite, shift-index-independent bound on this number-preserving quasiparticle contribution.

The physical Majorana current also has polarization-dependent pairing terms. Moreover, the gauge-covariant $S_J$ and its source embedding depend on the gauge connection. Equations (16)–(17) do not bound the associated electric derivative or the full physical charge defect. Those terms must not be suppressed by replacing $W^\dagger Q^2W$ with $(W^\dagger QW)^2$.

## Exact remaining absorption estimate

The two-anchor sewing construction supplies a norm-one family with controlled source-Casimir moments, smooth mean-electric norms, and local massive excitation estimates. To finish the upper joining argument, one still needs a gauge-equivariant source-absorption isometry or channel whose output obeys

$$
\langle H^{\mathrm{loc}}_{\mathrm{out}}\rangle
\leq\langle H^{\mathrm{loc}}_{\mathrm{sewn}}\rangle
+C_{N,m,g,b}\left[1+\langle C_2(R_A)+C_2(R_B)\rangle\right]
+C'\,\mathcal E_{\mathrm{collar}},
\tag{18}
$$

where $\mathcal E_{\mathrm{collar}}$ is one of the already controlled collar quantities, and the map preserves the long-core electric observables exactly or with a proved integrable error. The gauge-singlet multiplicity may be traced only after its genuine color representation is transferred. A fixed added length $b$ is allowed.

The prepared estimate (12) does not prove (18): it does not preserve arbitrary correlations of the occupied target with the source, or implement the required ultraviolet-compatible interface. The occupied isometry preserves those correlations algebraically, but its full electric defect remains to be bounded. This is the remaining state-energy theorem, rather than a failure of the representation embedding or of the standalone screening energy.
