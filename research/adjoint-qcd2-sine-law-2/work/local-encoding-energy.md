# Local free energy of source-correlated encoding

Date: 2026-10-29. Status: an operator localization estimate removes the conditional-translation assumption from the occupied-buffer free-energy bound. A separate covariance calculation bounds the required unconditional local energy in the smooth CAR-sewn state. These results concern the free massive excitation form. The full physical electric derivative and collar gauge-energy estimate remain separate.

## Result

Let $I$ have width $\ell$ in a circle of length $L\geq2\ell$. Use the scalar massive quasiparticle coordinate and the source-encoding isometry $\mathcal W$ of [occupied-buffer.md](occupied-buffer.md). The source is a genuine direct sum of center-neutral irreps $R$; its representation projectors can be correlated arbitrarily with the occupied fermions.

There is a positive regional energy $\mathfrak F_I$, defined below, such that the following inequality holds on the joint source and fermion form domain:

$$
\boxed{
\mathcal W^\dagger F_{m,L}\mathcal W-F_{m,L}
\leq C_N\left[
\mathfrak F_I+\frac{1+C_2(R)}\ell+m^2\ell
\right].
}
\tag{1}
$$

No translation invariance, Gaussian property, or source independence is assumed in (1). Only the unconditional expectation of $\mathfrak F_I$ is required. In particular, a collar-dependent source decomposition need not preserve translation invariance in each source block.

For the smooth CAR sewing of translation-averaged source ground states, the unconditional target covariance obeys

$$
\boxed{
\langle\mathfrak F_I\rangle_{\mathrm{sewn}}
\leq C_{N,m,\ell}(1+e_1+e_2),
\qquad e_i=\frac{\langle F_{m,L_i}\rangle}{L_i}.
}
\tag{2}
$$

The constants are uniform in the long circumferences. Equations (1)–(2), together with the genuine source Casimir moment in [two-anchor-sewing.md](two-anchor-sewing.md), control the occupied encoding's free-excitation cost. They do not estimate its gauge electric connection.

## A weighted one-particle defect

Write $\epsilon_m=\sqrt{D^2+m^2}$ and let $S_J$ be the unilateral Dirichlet-orbital shift on $I$, equal to the identity outside, with even $J\geq2$. Put

$$
D_J=S_J-1,
\qquad d(x)=\operatorname{dist}(x,\partial I),\quad x\in I,
\qquad
w_I(x)=\left(1+\frac{\operatorname{dist}(x,I)}\ell\right)^{-2}.
$$

Thus $w_I=1$ on $I$ and decays along either exterior direction. The endpoint estimate proved in occupied-buffer.md is

$$
\|d^{-1}D_J f\|_{L^2(I)}\leq C(J/\ell)\|f\|_{L^2(I)}.
\tag{3}
$$

The same proof there gives the interior form-defect norm $C(J/\ell+m)$. It compares the compressed circle $|D|$ operator with the spectral Dirichlet operator; the endpoint Hankel kernels are controlled by (3). The subtraction is made before interpreting either sharp interval restriction as a separate form vector.

In the decomposition $L^2(\text{circle})=L^2(I)\oplus L^2(I^c)$, the full defect has block form

$$
K_J:=S_J^\dagger\epsilon_m S_J-\epsilon_m
=\begin{pmatrix}
K_{II}&D_J^\dagger\epsilon_{I,I^c}\\
\epsilon_{I^c,I}D_J&0
\end{pmatrix}.
\tag{4}
$$

The off-diagonal massive kernel has absolute value bounded by the periodic massless kernel $C/\operatorname{dist}(x,y)^2$. Factor the lower-left block as

$$
w_I^{-1/2}\epsilon_{I^c,I}D_J
=\bigl[w_I^{-1/2}\epsilon_{I^c,I}d\bigr]\,[d^{-1}D_J].
\tag{5}
$$

The first factor has uniformly bounded norm. Near either endpoint, its kernel is bounded by $Ct/(z+t)^2$, with $t$ the inside distance and $z$ the outside distance. The weighted Schur test with weight $t^{-1/2}$ bounds this kernel on $L^2$. In the region $z\geq\ell$, multiplication by $w_I^{-1/2}\leq C(1+z/\ell)$ gives a kernel bounded by $Cd(y)/(\ell z)$. Its squared integral is bounded by

$$
\int_\ell^\infty\frac{dz}{z^2}
\int_I\frac{d(y)^2}{\ell^2}\,dy\leq C.
$$

The periodic image terms satisfy the same estimate uniformly for $L\geq2\ell$. Therefore (3)–(5) give

$$
\|w_I^{-1/2}\epsilon_{I^c,I}D_J\|\leq CJ/\ell.
$$

Combining this with the interior block yields the actual local form inequality

$$
\boxed{
-C(J/\ell+m)M_{w_I}
\leq S_J^\dagger\epsilon_m S_J-\epsilon_m
\leq C(J/\ell+m)M_{w_I}.
}
\tag{6}
$$

Here $M_{w_I}$ denotes multiplication by the weight. The mass contribution in the interior is bounded by $2m$ because $0\leq\epsilon_m-|D|\leq m$; the off-diagonal estimate already used the massive kernel. The outside-outside block is exactly zero. Thus (6) localizes the defect rather than bounding it by a multiple of the total particle number on a long circle.

## Regional Pauli estimate with a summable neighborhood

Let $I_r$ be concentric periodic neighborhoods of $I$, with lengths

$$
\ell_r=\min(2^{r+2}\ell,L),\qquad r=0,1,\ldots.
$$

Once $I_r$ is the whole circle, it may be retained in the remaining summable terms. Let $A_{I_r}$ be the nonnegative regional fractional operator from [local-pauli.md](local-pauli.md), with quadratic form

$$
q_{I_r}[f]=\frac1{2\pi}\int_{I_r}dx\int_{I_r}dy\,
\frac{|f(x)-f(y)|^2}{|x-y|^2},
$$

using representatives in that interval. Its extension to the full one-particle space is $A_{I_r}\oplus0$. Define

$$
\mathfrak F_I:=\sum_{r\geq0}2^{-2r}d\Gamma(A_{I_r}),
\qquad
\mathcal N_w=d\Gamma(M_{w_I}),\quad
\mathcal N_r=d\Gamma(\mathbf1_{I_r}).
\tag{7}
$$

This is a positive sum of closed forms. Each regional form is bounded above by the circle $|D|$ form, so $\mathfrak F_I\leq C d\Gamma(|D|)\leq C F_{m,L}$. Its expectation is therefore finite whenever the global massive excitation energy is finite, although its useful thermodynamic bound is local.

Pointwise, $w_I\leq C\sum_r2^{-2r}\mathbf1_{I_r}$. All corresponding number operators commute. Weighted Cauchy–Schwarz gives the stronger summation

$$
\mathcal N_w^2
\leq C\left(\sum_r2^{-r}\right)
\sum_r2^{-3r}\mathcal N_r^2.
\tag{8}
$$

The exponent $3$ matters: using only $2^{-2r}\mathcal N_r^2$ would create a logarithmic loss when averaging the regional energy over long circles.

The regional Pauli inequality can be written without a number term. From local-pauli.md,

$$
\mathcal N_r^2\leq2\pi d\ell_r d\Gamma(A_{I_r})+d\mathcal N_r,
\qquad d=N^2-1.
$$

Absorb $d\mathcal N_r\leq\tfrac12\mathcal N_r^2+\tfrac12d^2$ to obtain

$$
\mathcal N_r^2\leq4\pi d\ell_r d\Gamma(A_{I_r})+d^2.
$$

Equations (7)–(8) and $\ell_r\leq2^{r+2}\ell$ prove

$$
\boxed{\mathcal N_w^2\leq C_N[1+\ell\mathfrak F_I].}
\tag{9}
$$

No translation hypothesis enters this operator inequality. If the unconditional fermion state is translation invariant, the regional form average gives $\langle d\Gamma(A_{I_r})\rangle\leq\ell_r e_m$, and hence $\langle\mathfrak F_I\rangle\leq C\ell e_m$. Source-conditional invariance is unnecessary even in that special case.

## Arbitrary source correlation

The source encoding uses even $q_R\leq B_R+3$, shifts $J_R=q_R+2$, and leaves two empty marker orbitals. Its exact quadratic compression, including orthogonality between different source patterns, was proved in occupied-buffer.md:

$$
\mathcal W^\dagger F_{m,L}\mathcal W
=\bigoplus_R\left[E_{q_R}+d\Gamma(S_{J_R}^\dagger\epsilon_mS_{J_R})\right],
$$

with $J_R^2+q_R^2\leq C_N[1+C_2(R)]$ and

$$
E_{q_R}\leq mq_R+\frac{\pi q_R(q_R+1)}{2\ell}.
$$

Second-quantize (6). The source label commutes with $\mathcal N_w$ because it acts on the source tensor factor after the genuine representation decomposition. Young's inequality and (9) give

$$
\frac{J_R}{\ell}\mathcal N_w
\leq\frac{J_R^2}{2\ell}+\frac{\mathcal N_w^2}{2\ell}
\leq C_N\left[\frac{1+C_2(R)}\ell+\mathfrak F_I\right],
$$

and

$$
m\mathcal N_w\leq\frac{m^2\ell}{2}+\frac{\mathcal N_w^2}{2\ell}.
$$

Treat $mq_R$ similarly. This proves (1) directly as a joint source–fermion form inequality. It does not require the source projectors to commute with the original incoming fermion Hamiltonians, and does not condition the fermion density on $R$.

As a simple special case, if the entire workspace circle has length $O(\ell)$, the unweighted defect norm $C(J/\ell+m)$ and ordinary Pauli filling already give

$$
\mathcal W^\dagger F_{m,L_{\mathrm w}}\mathcal W
\leq C_NF_{m,L_{\mathrm w}}
+C_N\frac{1+C_2(R)}\ell+C_Nm^2\ell,
\qquad L_{\mathrm w}=O(\ell).
\tag{10}
$$

This fixed-workspace bound is also valid for arbitrary source correlation.

## Positive covariance bound for CAR sewing

It remains to bound the unconditional regional energy in the actual sewn target, rather than postulating translation invariance after extracting $R$. Write the annihilation part of the smooth CAR sewing relative to the incoming and outgoing massive free polarizations as

$$
b_{\mathrm{out}}=\mathsf A b_{\mathrm{in}}+\mathsf B b_{\mathrm{in}}^\dagger.
$$

For any incoming state, including one with anomalous covariance, the elementary squared-norm inequality gives a positive one-particle bound

$$
n_{\mathrm{out}}\leq2\mathsf A n_{\mathrm{in}}\mathsf A^\dagger
+2\mathsf B\mathsf B^\dagger.
\tag{11}
$$

The omitted occupation correction in the second term is nonnegative. Equation (11) therefore bounds a positive quadratic observable without assuming the state is quasifree.

For the vacuum term, $\mathfrak F_I\leq C F_{m,L}$ reduces the desired trace to the total outgoing free-vacuum excitation. Evaluate the exact finite-CAR sewing identity in [car-sewing.md](car-sewing.md), equation (8), on the product of the incoming free vacua. The common extensive vacuum scalar cancels because total lengths agree. The remaining finite-circle free vacuum energies are uniformly bounded for fixed $m,\ell$ and large source circumferences; the complementary circle has fixed length $2\ell$. Since both outgoing excitation energies are nonnegative,

$$
\operatorname{Tr}(\mathfrak a_I\mathsf B\mathsf B^\dagger)
\leq C_{N,m,\ell},
\tag{12}
$$

where $\mathfrak a_I=\sum_r2^{-2r}A_{I_r}$ is the one-particle form underlying $\mathfrak F_I$. This proves the pairing-vacuum term by the finite-cutoff kinetic identity, not by a formal unregularized trace.

## Incoming particle contribution

For the same translation-averaged source family used in two-anchor-sewing.md, the incoming occupation covariance is diagonal in the covariant momentum basis at each fixed constant-holonomy background. Physical translation acts in that frame by covariant translation with the holonomy held fixed. The averaging may be performed before sewing and before the source representation is extracted. No assertion about conditional covariance after that extraction is used.

Consider an incoming positive-energy plane wave of momentum $p$ on source circle $i$, normalized by $L_i^{-1/2}$. Before projection onto outgoing positive energy, its target image is a finite sum of terms

$$
L_i^{-1/2}\chi(x)\,u(p)e^{ipy(x)},
\tag{13}
$$

with bounded color transport matrices. The cutoff coefficient vanishes smoothly at the corresponding source cut. Its values, first derivatives, and second derivatives are bounded by $C$, $C/\ell$, and $C/\ell^2$. In the aligned tree or constant-holonomy frames of the two-anchor construction, the color matrices are unitary and their covariant spatial derivatives obey the same fixed-collar bounds.

In the scalar outgoing coordinate, the image is $T^\dagger$ applied to (13). The relevant Fourier multipliers in $T^\dagger$ are $1$, $D/\sqrt{D^2+m^2}$, and $m/\sqrt{D^2+m^2}$. The second has a principal-value kernel of order $1/x$ near zero and exponential decay at large distance; the third has an integrable $K_0$ kernel. For a cutoff-modulated plane wave, subtract its local cutoff value inside the principal-value convolution:

$$
\chi(x-z)-\chi(x).
$$

The resulting absolute integral is bounded by

$$
C\int |K_m(z)|\min(|z|/\ell,2)\,dz<\infty.
$$

This bound depends on $m\ell$ but not on $p$ or the circle lengths. Apply the same argument to $\chi'$ and commute the derivative through the multiplier. Periodization preserves the bounds: distant copies are exponentially suppressed, and only a bounded number of neighboring copies can meet a collar. Thus the scalar plane-wave image $v_p$ satisfies

$$
\|v_p\|_\infty\leq\frac{C_{N,m,\ell}}{\sqrt{L_i}},
\qquad
\|v_p'\|_\infty\leq\frac{C_{N,m,\ell}(|p|+\ell^{-1})}{\sqrt{L_i}}.
\tag{14}
$$

For an interval $J$ of length $\lambda$, a bounded Lipschitz function obeys

$$
q_J[v]\leq C\lambda\|v\|_\infty\|v'\|_\infty.
\tag{15}
$$

Indeed, insert $|v(x)-v(y)|\leq\min(2\|v\|_\infty,|x-y|\|v'\|_\infty)$ in the regional integral and split at the ratio of the two bounds. Equations (14)–(15), summed with $2^{-2r}$ and $\sum_r2^{-2r}\ell_r\leq C\ell$, imply

$$
\langle v_p,\mathfrak a_I v_p\rangle
\leq\frac{C_{N,m,\ell}}{L_i}\,[\ell\epsilon_m(p)+1].
\tag{16}
$$

Summing (16) against the incoming momentum occupation matrices gives

$$
\operatorname{Tr}(\mathfrak a_I\mathsf A n_{\mathrm{in}}\mathsf A^\dagger)
\leq C_{N,m,\ell}\sum_{i=1}^2
\left[\ell e_i+\frac{\langle\mathcal N_i\rangle}{L_i}\right]
\leq C_{N,m,\ell}(e_1+e_2),
\tag{17}
$$

where $m\mathcal N_i\leq F_{m,L_i}$ is used only in the last step. The constants in (14)–(17) are uniform over bounded holonomy phases and unitary bridge transports. Apply the estimate in each gauge fiber and integrate its positive energy and number expectations. Combining (11), (12), and (17) proves (2).

The representation decomposition of the environment is an operation on the environment tensor factor. It does not change the unconditional target covariance appearing in (2). This is why a collar-dependent source irrep does not invalidate the local energy estimate.

## Short-environment variant

The same calculation bounds the unconditional free energy of the complementary circle, if it is useful as a separately identified workspace. Its circumference is $2\ell$. An incoming plane-wave image has norm squared at most $C\ell/L_i$ and derivative norm squared at most $C(\ell p^2+\ell^{-1})/L_i$. Concavity of the square root gives energy at most $C[\ell\epsilon_m(p)+1]/L_i$. The pairing-vacuum contribution is again bounded by the total free sewing cost. Therefore

$$
\langle F_{m,2\ell}\rangle_{\perp}\leq C_{N,m,\ell}(1+e_1+e_2).
\tag{18}
$$

There is an algebraic qualification: the combined environment $L^2(Z)\otimes\mathcal F_\perp$ decomposes into source representations and multiplicities, and $\mathcal F_\perp$ need not remain an independent tensor workspace beside the extracted representation factors. Equation (18) supplies an energy bound, not that factorization. Any proposal to consume the complementary circle as the source workspace must specify its channel or factorization separately.

## Scope of the advance

The occupied free-energy cost is now controlled for the actual source-correlated sewing state using its unconditional local covariance. The earlier conditional-translation assumption is unnecessary. The argument is formulated in the continuum CAR energy domain; fixed-circle finite-cutoff recovery can be taken after finite source and energy approximation, consistent with the required order of limits.

The isometry still depends on the gauge connection through its polarization and parallel-transported orbitals. Its electric derivative, physical pairing-current defect, anchor correlation, and any change of the gauge form must be estimated separately. Equations (1)–(2) do not replace that last gauge-energy step or by themselves prove the thermodynamic limit.
