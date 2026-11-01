# Angular observation and the primary response

Status: an all-rank upper bound on the probability-weighted primary Gram of Gaussian posterior branches on an occupied radial shell. The input need not commute with the cubic coordinates. A trace-norm comparison and the imported radial tails remove the shell restriction for the actual exact current ground: its recorded posterior Gram density vanishes in every fixed physical band when $u/K\to\infty$. Here $K\asymp gL$. This does not overlap the sufficient tangent regime $u=o(K)$ in the separate Gaussian energy construction. No primary lower bound or upper bound for the neutral merged response is obtained.

Here $u$ denotes the dimensionless strength of the auxiliary angular observation.

## Coordinate and radial shell

Use the actual commuting cubic components from [primary-code-energy.md](primary-code-energy.md). At fixed holonomy $h$, set

$$
r=N-1,\qquad
D=d_0+\sum_{i=1}^rQ_i^2,\qquad
R=\sqrt D,\qquad
S_i=Q_iR^{-1},
\tag{1}
$$

where $d_0>0$ is a fixed rank-dependent constant. The $Q_i$ strongly commute, so the bounded $S_i$ strongly commute and $\sum_iS_i^2\leq I$. Their joint spectrum is the current coordinate divided by $R=\sqrt D$, not by $|Q|$; the fixed constant is retained in (1).

Let $\rho=X^2$ be a positive trace-class current density, $\operatorname{Tr}\rho=1$, initially supported on the radial shell

$$
P_{a,b,K}=\mathbf1_{[aK,bK]}(R),
\qquad
\rho=P_{a,b,K}\rho P_{a,b,K},
\qquad 0<a<b<\infty.
\tag{2}
$$

No commutation of $\rho$ or $X$ with the individual $Q_i$ or $S_i$ is assumed. The constants $a,b$ are fixed before $K\to\infty$. The inherited comparison $D\asymp_N1+L_0$ implies a grade moment bounded by $C_{N,a,b}K^2$ on this shell.

Equation (2) is an explicit restriction on the input of this lemma. It is not asserted that projecting an actual physical ground or tangent family onto this shell preserves its energy density. One-point radial tightness alone does not justify that trial-state operation. The result below can be used only after retaining the radial complement or separately proving an admissible cutoff estimate.

## Gaussian posterior

For $z\in\mathbb R^r$, define

$$
K_z=\left(\frac{2u}{\pi}\right)^{r/4}
e^{-u|S-z|^2},\qquad
\rho_z=K_z\rho K_z,\qquad
Y_z=\sqrt{\rho_z}.
\tag{3}
$$

Thus $\int K_z^2\,dz=I$. The posterior weight and its angular risk are

$$
w_z=\operatorname{Tr}\rho_z,\qquad
v_z=\operatorname{Tr}\bigl(\rho_z|S-z|^2\bigr).
$$

Functional calculus gives the exact identities

$$
\int w_z\,dz=1,\qquad
\int v_z\,dz=\frac r{4u},
\qquad
\int|z|^2w_z\,dz
=\operatorname{Tr}(\rho|S|^2)+\frac r{4u}
\leq1+\frac r{4u}.
\tag{4}
$$

Since $K_z$ commutes with $R$, every $\rho_z$ and $Y_z$ has the shell support (2). They need not commute with $S$ or $Q$. In particular, $Y_z$ is generally different from $K_zX$ or $K_zXK_z$.

## Ward identity with a noncommuting posterior

Write a current label as $\nu$, with covariant frequency $p_\nu\ne0$, and use the normalization

$$
[J_\nu,Q_i]=\sqrt\kappa\,p_\nu F_{i,\nu},
\qquad [D,J_\nu]=-p_\nu J_\nu,
\qquad \kappa=N/2.
\tag{5}
$$

The bounded primary coefficients have $\sum_i\|F_{i,\nu}\|^2\leq C_N$, by their finite Clifford coefficient extraction from the normalized CAR field. Define

$$
\Gamma_\nu(Y_z)=\sum_i
\operatorname{Tr}(Y_zF_{i,\nu}Y_zF_{i,\nu}^\dagger)\geq0,
$$

$$
A_{\nu,z}=\operatorname{Tr}\bigl[\rho_z
(J_\nu^\dagger J_\nu+J_\nu J_\nu^\dagger)\bigr].
\tag{6}
$$

Put $B_{i,z}=Q_i-z_iR=R(S_i-z_i)$. On the support of $Y_z$,

$$
\sum_i\|B_{i,z}Y_z\|_2^2\leq b^2K^2v_z.
\tag{7}
$$

This uses an operator inequality between commuting functions of $Q$, followed by its expectation in $\rho_z$. It does not require $\rho_z$ to commute with those functions.

The first Ward identity gives

$$
\sqrt\kappa\,p_\nu F_{i,\nu}
=[J_\nu,B_{i,z}]+z_i[J_\nu,R].
\tag{8}
$$

For the first term, Hilbert–Schmidt Cauchy–Schwarz yields

$$
\begin{aligned}
&\left|\operatorname{Tr}
\bigl(Y_z[J_\nu,B_{i,z}]Y_zF_{i,\nu}^\dagger\bigr)\right|\\
&\quad\leq
\|F_{i,\nu}\|\,\|B_{i,z}Y_z\|_2
\bigl(\|J_\nu Y_z\|_2+\|J_\nu^\dagger Y_z\|_2\bigr).
\end{aligned}
\tag{9}
$$

For example, the two traces are paired as $\langle J_\nu^\dagger Y_z,B_{i,z}Y_zF_{i,\nu}^\dagger\rangle$ and $\langle B_{i,z}Y_z,J_\nu Y_zF_{i,\nu}^\dagger\rangle$. The operator on the right of the amplitude is bounded, so no mixed fourth current moment or inverse eigenvalue of $\rho_z$ appears.

For the radial commutator, the second identity in (5) implies that a nonzero spectral block of $J_\nu$ connects radii with $R'^2-R^2=p_\nu$. Hence

$$
|R'-R|=\frac{|p_\nu|}{R'+R}.
$$

On the input shell, the denominator is at least $aK$. Since $J_\nu J_\nu^\dagger$ commutes with $R$, spectral calculus on the current form core gives

$$
\|[J_\nu,R]^\dagger Y_z\|_2
\leq\frac{|p_\nu|}{aK}\|J_\nu^\dagger Y_z\|_2.
\tag{10}
$$

For frequencies of either sign, nonexistent shifted spectral blocks simply vanish. Taking $K$ sufficiently large at fixed $a$ and $|p_\nu|=O(K)$ also keeps the relevant shifted radii away from zero.

Combining (7)–(10), summing the finite Clifford index and taking absolute values of the Ward expansion proves

$$
\boxed{\quad
\Gamma_\nu(Y_z)
\leq C_{N,a,b}
\left[
\frac K{|p_\nu|}\sqrt{A_{\nu,z}v_z}
+\frac{|z|}{K}\sqrt{A_{\nu,z}w_z}
\right].
\quad}
\tag{11}
$$

This is the useful arbitrary-$X$ estimate. It bounds the positive primary Gram by the posterior angular risk and actual current second moments. It is not obtained by declaring a positive joint spectral transport measure for a noncommuting $X$.

## Sum over a physical frequency annulus

Let $\mathcal I_K$ contain a fixed physical momentum annulus:

$$
c_pK\leq|p_\nu|\leq C_pK,
\qquad |\mathcal I_K|\leq C_NK,
\qquad 0<c_p<C_p<\infty.
\tag{12}
$$

At fixed rank the bounded root-grid shifts do not change this counting. Set

$$
\Gamma_{\mathcal I_K}(Y_z)=\sum_{\nu\in\mathcal I_K}\Gamma_\nu(Y_z),
\qquad A_{\mathcal I_K,z}=\sum_{\nu\in\mathcal I_K}A_{\nu,z}.
$$

Sum (11) and apply Cauchy–Schwarz over $\nu$ and then $z$. One obtains the more general moment estimate

$$
\begin{aligned}
\int\Gamma_{\mathcal I_K}(Y_z)\,dz
\leq C_{N,a,b,c_p,C_p}\sqrt K
\left(\int A_{\mathcal I_K,z}\,dz\right)^{1/2}
\left[
\sqrt{\frac r{4u}}
+\frac1K\sqrt{1+\frac r{4u}}
\right].
\end{aligned}
\tag{13}
$$

Sugawara bounds the sum of the positive current moments by a fixed multiple of the affine grade. Reversing a current's order adds its central term; summing that term over (12) is $O_N(K^2)$. Therefore

$$
\int A_{\mathcal I_K,z}\,dz
\leq C_N\left[\operatorname{Tr}(\rho L_0)+K^2\right]
\leq C_{N,a,b}K^2.
\tag{14}
$$

Here the Gaussian channel preserves the $L_0$ moment because each $Q_i$, and hence each $K_z$, commutes with $L_0$. The final inequality also follows directly from the shell and $D\asymp_N1+L_0$. No current second moment is replaced by a finite-orbital compression.

For $u\geq1$, equations (13)–(14) give

$$
\boxed{\quad
\int\Gamma_{\mathcal I_K}(Y_z)\,dz
\leq C_{N,a,b,c_p,C_p}
\left(\frac{K^{3/2}}{\sqrt u}+K^{1/2}\right).
\quad}
\tag{15}
$$

The left side is exactly the probability-weighted posterior Gram:

$$
\int\Gamma_{\mathcal I_K}(Y_z)\,dz
=\int_{w_z>0}w_z
\Gamma_{\mathcal I_K}(Y_z/\sqrt{w_z})\,dz.
$$

All posterior branches, including their complete exterior correlations, remain in this expression.

## Resolution and neutral merge

At $K\asymp_NgL$, division by circumference turns (15) into

$$
\boxed{\quad
\frac1L\int\Gamma_{\mathcal I_K}(Y_z)\,dz
\leq C_{N,a,b,c_p,C_p}g
\left[\sqrt{\frac Ku}+K^{-1/2}\right].
\quad}
\tag{16}
$$

This upper bound tends to zero if $u/K\to\infty$. Its sufficient angular width is therefore $u^{-1/2}\ll K^{-1/2}$. The separately constructed small-cost Gaussian instrument uses $u\to\infty$ with $u/K\to0$. In that regime (16) gives no vanishing response; it is weaker than the elementary bounded-band estimate. This is a threshold of the proved estimate, not a theorem that the actual response cannot vanish at a coarser resolution.

There is a second distinction. Forgetting the observation record gives

$$
\rho_u=\int\rho_z\,dz,\qquad Z_u=\sqrt{\rho_u}.
$$

Joint concavity and homogeneity of the square-root pairing imply

$$
\boxed{\quad
\Gamma_{\mathcal I_K}(Z_u)
\geq\int\Gamma_{\mathcal I_K}(Y_z)\,dz.
\quad}
\tag{17}
$$

The direction is opposite to that needed to transfer (15) into an upper bound on the merged mass response. A center-covariant neutral merge can retain pairings absent from individual localized branches. No equality in (17), preservation of mass under angular observation, or upper bound on the neutral merge is inferred.

For clarity, if an input happens to commute with every $S_i$, then $\rho_u=\rho$ for every observation strength. Its merged Gram is unchanged. This exact channel identity does not assume that the actual ground has that commutation property; it shows why the effect on the classical record and the effect on the merged density must remain separate.

## Remove the shell restriction for the ground response

Take the actual normalized exact current ground density $\rho_L=X_L^2$. The [imported all-rank radial estimates](current-ground-moment.md) give, for every fixed $0<\beta<1$, $0<\eta<1$ and $B>1$,

$$
E_{\eta,B}=\mathbf1_{[\eta K^2,BK^2]}(D),\qquad
\varepsilon_L=\operatorname{Tr}\bigl(\rho_L(I-E_{\eta,B})\bigr)
\leq C_{N,\beta}\eta^\beta+\frac{C_N}{B}.
\tag{18}
$$

All traces here include holonomy. Set $\widetilde\rho_L=E_{\eta,B}\rho_LE_{\eta,B}$ without normalizing it. Positivity and the off-diagonal block Cauchy–Schwarz bound give

$$
\|\rho_L-\widetilde\rho_L\|_1
\leq2\sqrt{\varepsilon_L}+\varepsilon_L.
\tag{19}
$$

This comparison does not declare the projected state tangent. It is used only to approximate a bounded mass response.

Apply the same angular instrument to both densities, and write

$$
Y_z=\sqrt{K_z\rho_LK_z},\qquad
\widetilde Y_z=\sqrt{K_z\widetilde\rho_LK_z}.
$$

The instrument, including its classical record, is trace preserving. Trace-norm contractivity and the positive square-root inequality $\|\sqrt A-\sqrt B\|_2^2\leq\|A-B\|_1$ therefore imply

$$
\boxed{\quad
\int\|Y_z-\widetilde Y_z\|_2^2\,dz
\leq\|\rho_L-\widetilde\rho_L\|_1.
\quad}
\tag{20}
$$

The argument is fiberwise and integrates over holonomy as well. It requires no lower bound on a posterior probability or density eigenvalue.

For a fixed physical annulus, its bounded mass superoperator on Hilbert–Schmidt amplitudes is

$$
\mathcal M_{\mathcal I_K}(A)
=\sum_{\nu\in\mathcal I_K,i}F_{i,\nu}A F_{i,\nu}^\dagger,
\qquad
\|\mathcal M_{\mathcal I_K}\|_{2\to2}\leq C_{N,Q}L.
$$

Here $Q$ bounds the fixed physical momentum band; the estimate is just the CAR bound on each coefficient and the $O(QL)$ mode count. Since $\int\|Y_z\|_2^2dz=1$ and $\int\|\widetilde Y_z\|_2^2dz\leq1$, polarization and Cauchy–Schwarz give

$$
\begin{aligned}
\frac1L\left|\int
\left[\Gamma_{\mathcal I_K}(Y_z)
-\Gamma_{\mathcal I_K}(\widetilde Y_z)\right]dz\right|
&\leq2C_{N,Q}\|\rho_L-\widetilde\rho_L\|_1^{1/2}\\
&\leq C_{N,Q}'\varepsilon_L^{1/4}.
\end{aligned}
\tag{21}
$$

This estimate is uniform in the observation strength $u$. The shell bound (16) applies homogeneously to $\widetilde\rho_L$, whose trace is at most one, with $a=\sqrt\eta$ and $b=\sqrt B$. Consequently

$$
\begin{aligned}
\frac1L\int\Gamma_{\mathcal I_K}(Y_z)\,dz
\leq{}&C_{N,\eta,B,c_p,C_p}g
\left[\sqrt{\frac Ku}+K^{-1/2}\right]\\
&+C_{N,Q}'
\left(C_{N,\beta}\eta^\beta+\frac{C_N}{B}\right)^{1/4}.
\end{aligned}
\tag{22}
$$

Fix $\eta,B,\beta$ first, take $L\to\infty$ with $u(L)/K_L\to\infty$, and only afterward send $\eta\downarrow0$ and $B\to\infty$. Nonnegativity proves the actual-ground recorded-posterior conclusion

$$
\boxed{\quad
\lim_{\substack{L\to\infty\\u(L)/K_L\to\infty}}
\frac1L\int\Gamma_{\mathcal I_{K_L}}
\!\left(\sqrt{K_z\rho_LK_z}\right)dz=0
\quad}
\tag{23}
$$

for every fixed nonzero physical frequency annulus.

The same conclusion holds for an entire fixed physical band. Split off $|p_\nu|<\delta K$. Its $O_N(\delta K+1)$ modes contribute at most $C_N(\delta K+1)$ to the integrated Gram by the bounded CAR coefficients and $\int w_zdz=1$. The remaining modes form an annulus covered by (23). Divide by $L$, take the displayed limit, then send $\delta\downarrow0$. This also handles exact zero frequencies by their bounded mode count.

This extension uses radial tails only for trace-norm control of the response. It neither estimates the projected state's energy nor proves that strong-observation posterior branches are tangent or neutral. Equation (17) still has the opposite direction to an upper bound for the neutral merged response. The result therefore does not refute nonzero mass response and does not overlap the energy construction's sufficient regime $u=o(K)$.

## Domain and physical use

The Ward estimates are first identities on the finite joint grade/Cartan core. Shell support restricts the relevant grades at fixed circumference; the current image of each frequency in (12) lies in a controlled neighboring grade. Thus the Hilbert–Schmidt manipulations and their form limits are justified by the actual current second moments in (14). The constants are uniform over the compact holonomy domain once the inherited comparison of $D$ and grade is used. No division by a zero covariant frequency occurs.

The statement is fiberwise in the current coordinate and can be integrated over holonomy. The shell cutoff and angular posterior are not assumed to preserve every physical boundary condition or tangent energy on their own. The full covariant instrument, its neutral merge and their energy control belong to the separate construction; an individual record $z$ generally transforms under the inherited Coxeter action. Equation (15) must not be turned into a physical charged trial without that record's gauge and center treatment.

The resulting information is precise but limited: arbitrary posterior noncommutativity can be handled, and the occupied-shell Ward identity locates a critical angular scale. Neither this estimate nor approximate commutation of the merged amplitude with $S$ supplies the missing positive primary response.
