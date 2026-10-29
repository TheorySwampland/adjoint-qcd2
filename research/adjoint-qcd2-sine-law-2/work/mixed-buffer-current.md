# A mixed buffer current on unequal circles

Date: 2026-10-29. Status: a direct covariance estimate for a product of two parity-even massive CAR states. It supplies the raw mixed-current variance needed by the averaged-electric buffer calculation, including unequal source circumferences. It does not identify a physical gauge-edge reconnection map. The derivation is new to this record and awaits later review.

## Result

Fix $m>0$ and a buffer width $\ell>0$. Let $\omega_i$, $i=1,2$, be parity-even, translation-invariant states of the massive adjoint Majorana CAR theory on circles of lengths

$$
L_i\geq\max(2\ell,m^{-1}).
$$

Let $F_{m,L_i}$ be their massive free excitation operators and put

$$
e_i=\omega_i(F_{m,L_i})/L_i<\infty.
$$

Use the product state $\omega_1\otimes\omega_2$. For a real profile $f$ supported in $[0,\ell]$, assume $f(0)=f(\ell)=0$ and that the derivative of its extension by zero has bounded variation. Piecewise $C^2$ profiles with finite one-sided endpoint derivatives satisfy this assumption. Define the mixed **vector** current by

$$
C^A[f]=-i\int_0^\ell f(x)f^{ABC}
\left[\psi_{1,R}^B(x)\psi_{2,R}^C(x)
+\psi_{1,L}^B(x)\psi_{2,L}^C(x)\right]dx.
\tag{1}
$$

Set

$$
A_f=\|f\|_{L^1(\mathbb R)},\qquad
B_f=\operatorname{Var}_{\mathbb R}(f'),\qquad
K_f=\frac{(A_f+\ell^2B_f)^2}{\ell^2}.
$$

Then

$$
\boxed{\quad
\sum_A\omega_1\otimes\omega_2\bigl(C^A[f]^2\bigr)
\leq C_N\left[
K_f+m\|f\|_2^2
+\frac{\|f\|_2^2}{m}(e_1+e_2)
\right].\quad}
\tag{2}
$$

The constant is independent of $L_1,L_2$ and of a fermion-mode cutoff. The left side is a raw variance: its expectation is zero by separate fermion parity, and no vacuum subtraction is required. For a fixed-shape profile $f(x)=F(x/\ell)$, the bound has the simpler scale

$$
C_{N,F}\left[1+m\ell+\frac\ell m(e_1+e_2)\right].
\tag{3}
$$

Color parallel transports of the form $O_1(x)f^{ABC}O_2(x)^T$ may be inserted between the two fields. They act only on color and preserve the chirality condition in (1). If the $O_i$ and their first two derivatives have fixed bounds, the same result holds with the corresponding matrix-profile seminorms in $K_f$. In particular, constant-Cartan phases with $h_i$ in a compact alcove and $L_i\geq m^{-1}$ have uniform derivative bounds.

## Product-state covariance identity

First work with a finite real Majorana basis and the normalization $\{\gamma_a,\gamma_b\}=\delta_{ab}$. Let

$$
\mathcal C_i{}_{ab}=\omega_i(\gamma_{i,a}\gamma_{i,b}).
$$

These covariance operators obey

$$
0\leq\mathcal C_i\leq1,
\qquad \mathcal C_i^T=1-\mathcal C_i.
$$

For a real matrix $B$ mapping the second one-particle space to the first, put $X=i\gamma_1B\gamma_2$. Independence and CAR give the exact identity

$$
\omega_1\otimes\omega_2(X^2)
=\operatorname{Tr}\left[(1-\mathcal C_1)B\mathcal C_2B^{\dagger}\right].
\tag{4}
$$

Only the two-point covariances enter, even when either input state is not quasifree. One may therefore prove the bound directly at the covariance level. No independent four-point assumption is made.

Let $P_i$ be the massive vacuum covariance projection and $Q_i=1-P_i$. Define the hole and particle blocks

$$
D_i^-=P_i(1-\mathcal C_i)P_i,
\qquad
D_i^+=Q_i\mathcal C_iQ_i.
$$

Block positivity implies

$$
1-\mathcal C_1\leq2(Q_1+D_1^-),
\qquad
\mathcal C_2\leq2(P_2+D_2^+).
\tag{5}
$$

For example, for any positive block operator $A$, the inequality $A\leq2(PAP+QAQ)$ follows by Cauchy–Schwarz for its off-diagonal block. Also $P\mathcal C P\leq P$ and $Q(1-\mathcal C)Q\leq Q$.

Monotonicity of the trace against positive operators and $D_i^{\pm}\leq1$ now yield

$$
\omega(X^2)
\leq4\|Q_1BP_2\|_{\mathrm{HS}}^2
+8\operatorname{Tr}(D_1^-BB^{\dagger})
+4\operatorname{Tr}(D_2^+B^{\dagger}B).
\tag{6}
$$

This estimate absorbs all anomalous covariances into positive particle/hole blocks. No assumption of quasiparticle-number conservation is needed.

## Excitation contribution

For (1), $B$ is multiplication by a fixed color matrix times $f$, with restriction to the common buffer and extension by zero to the first circle. Its adjoint uses the inverse restriction. Thus

$$
BB^{\dagger}\leq C_N|f|^2,
\qquad
B^{\dagger}B\leq C_N|f|^2
$$

on the respective circles. The same inequalities hold with color-orthogonal parallel transports.

Translation invariance of $\omega_i$ and $P_i$ makes the diagonal density of $D_i^{\pm}$ constant. The excitation gap gives $m\operatorname{Tr}D_i^{\pm}\leq C\omega_i(F_{m,L_i})$, with a harmless convention factor from the self-dual Majorana description. Hence

$$
\operatorname{Tr}(D_1^-BB^{\dagger})
+\operatorname{Tr}(D_2^+B^{\dagger}B)
\leq\frac{C_N\|f\|_2^2}{m}(e_1+e_2).
\tag{7}
$$

This step uses each source circle's own translation invariance. The two periods never need to be equal or commensurate.

## Vacuum contribution

Choose one-particle unitaries $U_i$ relating the massive and massless polarizations, $P_i=U_iP_{0,i}U_i^{\dagger}$. Their differences $r_i=U_i-1$ are translation-invariant Fourier multipliers with

$$
\|r_i(p)\|\leq C\min(1,m/|p|),
\qquad
\frac1{L_i}\sum_p\|r_i(p)\|_{\mathrm{HS}}^2\leq C_Nm,
\quad mL_i\geq1.
\tag{8}
$$

Bounded boundary twists only shift the grid and a fixed number of zero-mode conventions, so the estimate remains uniform.

Insert $U_1^{\dagger}BU_2=B+r_1^{\dagger}BU_2+Br_2$. The local diagonal kernel bound in (8), together with $BB^{\dagger}\leq C_N|f|^2$, gives

$$
\|r_1^{\dagger}B\|_{\mathrm{HS}}^2
+\|Br_2\|_{\mathrm{HS}}^2
\leq C_Nm\|f\|_2^2.
$$

Consequently

$$
\|Q_1BP_2\|_{\mathrm{HS}}^2
\leq C_N\left[
\|Q_{0,1}BP_{0,2}\|_{\mathrm{HS}}^2
+m\|f\|_2^2\right].
\tag{9}
$$

This is a local Hilbert–Schmidt estimate. A crude global estimate for $r_i$ alone would contain $mL_i$ and lose the needed uniformity.

## Unequal Fourier grid

For the chirality-preserving matrix in (1), the massless projection factor $Q_{0,1}BP_{0,2}$ connects momenta of opposite signs within each chirality. Its Hilbert–Schmidt norm is therefore bounded by a finite color factor times

$$
\frac1{L_1L_2}\sum_{p\geq0,\ q\geq0}
|\widehat f(p+q)|^2,
\qquad
p\in\frac{2\pi}{L_1}\mathbb Z_{\geq0},\quad
q\in\frac{2\pi}{L_2}\mathbb Z_{\geq0}.
\tag{10}
$$

Terms involving a zero mode are included in this bound. The matrix-profile version replaces $|\widehat f|^2$ with the sum of squared Fourier transforms of its entries.

Integration by parts twice, interpreting the second derivative as a finite measure, gives

$$
|\widehat f(k)|\leq\min(A_f,B_f/k^2)
\leq\frac{C(A_f+\ell^2B_f)}{1+(k\ell)^2}.
\tag{11}
$$

The endpoint condition $f=0$ removes the first boundary term; jumps of $f'$ are included in $B_f$.

Let $h_i=2\pi/L_i\leq\pi/\ell$. For the decreasing function $G(t)=(1+(t\ell)^2)^{-2}$, comparison of each mesh sum with an integral gives

$$
h_1h_2\sum_{n,j\geq0}G(h_1n+h_2j)
\leq C\left[
\int_0^\infty tG(t)dt
+(h_1+h_2)\int_0^\infty G(t)dt+h_1h_2G(0)
\right]
\leq C\ell^{-2}.
\tag{12}
$$

The same bound holds for shifted nonnegative grids: their counting functions differ from the unshifted ones by at most one point in each mesh interval. Equations (10)–(12) prove

$$
\|Q_{0,1}BP_{0,2}\|_{\mathrm{HS}}^2\leq C_NK_f.
\tag{13}
$$

Combining (6), (7), (9), and (13) gives (2). The estimates hold uniformly with finite mode projections. The vacuum off-diagonal blocks converge in Hilbert–Schmidt norm, and the excitation traces converge by their trace-class bounds; thus the smeared operator has a finite quadratic expectation in the stated product state after the cutoff is removed.

## Scope of the spin condition

The chirality condition is essential. A spin-offdiagonal masslike bilinear can connect equal-sign high momenta, leaving $\widehat f(p-q)$ near $\widehat f(0)$ on an infinite diagonal. Its raw equal-time vacuum variance need not be finite even when $f$ is smooth. The present theorem is for a vector-current copy rotation, with the two continuum staggered components rotated in the same way. Color Wilson lines preserve this condition.

For the averaged-electric profile,

$$
f(x)=\left(1-\frac x\ell\right)\sin^2\theta(x),
\qquad
g(x)=\left(1-\frac x\ell\right)\sin\theta(x)\cos\theta(x),
$$

where $\theta(0)=0$ and $\theta(\ell)=\pi/2$, both extensions vanish at their endpoints and have the regularity required above for a smooth fixed-shape $\theta$. Their possible derivative jumps are harmless and enter $B_f,B_g$. The estimate therefore controls the mixed part of the transferred mean electric field for unequal source circles, provided the gauge-edge construction supplies the stated product buffer state and the vector-current identification.
