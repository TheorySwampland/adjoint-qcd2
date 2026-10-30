# Massive inverse control and nonlinear determinant entropy

Date: 2026-10-29. Status: a deterministic inverse and regularized-determinant lemma, followed by a nonlinear Gaussian fixed-box consequence. The determinant estimate controls its negative logarithm using a random high-frequency threshold. Together with the constructive QED$_2$ moment inputs specified below, it gives finite full logarithmic moments and a fractional-weight variance bound. It does not establish the corresponding estimate for non-Abelian heat-kernel bridges or a conditional exterior Schur complement.

## Inverse lemma

Let $T=1+K$ on a Hilbert space, where $K$ is compact. Suppose $U$ is unitary, $E$ is an orthogonal projection, and

$$
\operatorname{Re}(U^*T)\geq aE,
\qquad 0<a\leq1,
\qquad \|(1-E)K\|\leq\frac12.
\tag{1}
$$

The first inequality is an inequality of bounded quadratic forms. Then

$$
\boxed{\quad T\text{ is invertible},\qquad \|T^{-1}\|\leq\frac4a.\quad}
\tag{2}
$$

To prove this, normalize $\psi$ and put $\varepsilon=\|T\psi\|$. Since $\psi=T\psi-K\psi$,

$$
\|(1-E)\psi\|\leq\varepsilon+\frac12,
\qquad
a\|E\psi\|^2\leq\operatorname{Re}\langle\psi,U^*T\psi\rangle\leq\varepsilon.
\tag{3}
$$

If $\varepsilon<1/4$, the first inequality gives $\|E\psi\|^2>7/16$, and hence $\varepsilon>7a/16$. If $\varepsilon\geq1/4$, then $\varepsilon\geq a/4$. Thus $\|T\psi\|\geq a\|\psi\|/4$ in all cases. The range is closed and the kernel is zero. Since $1+K$ is Fredholm of index zero, its range is the full Hilbert space. The argument is independent of the rank of $E$ and of the matrix dimension.

For a massive Euclidean Dirac operator, write

$$
D_0^{-1}=P^2U,
\qquad P=(m^2-\Delta)^{-1/4},
\qquad K=PU\,i\gamma\cdot A\,P,
\qquad T=1+K.
\tag{4}
$$

Here $U$ and $P$ commute, the components of $A$ are Hermitian, and $m>0$. Initially for smooth fields,

$$
U^*T=PD_AP,
\qquad \operatorname{Re}(U^*T)=mP^2.
\tag{5}
$$

If $K$ is defined by an operator-norm limit of smooth-field approximants, (5) passes to that limit; no separate product of rough distributions is needed. Let $E_Q=\mathbf1_{\{-\Delta\leq Q^2\}}$. Then

$$
mP^2\geq\frac{m}{\sqrt{m^2+Q^2}}E_Q.
$$

Consequently

$$
\|(1-E_Q)K\|\leq\frac12
\quad\Longrightarrow\quad
\boxed{\ \|T^{-1}\|\leq4\frac{\sqrt{m^2+Q^2}}m.\ }
\tag{6}
$$

Only a logarithm of this bound will be used. The scale $Q$ may depend on the field.

The same reasoning applies to a Wilson lattice operator. The positive Wilson Laplacian gives $\operatorname{Re}D_{A,h}\geq m$. With the free polar factors $P_h,U_h$, one has $U_h^*(1+K_h)=P_hD_{A,h}P_h$. On free momenta of size at most $Q$, the elementary sine and cosine bounds give $P_h^2\geq c(m+Q)^{-1}E_{h,Q}$, uniformly in the lattice spacing. Thus the conclusion is $\|(1+K_h)^{-1}\|\leq C(1+Q/m)$ whenever the corresponding high-output tail is at most $1/2$. This statement does not itself prove a probabilistic estimate for that tail.

## Regularized determinant lemma

Let $K\in\mathcal S_4$ and $T=1+K$ be invertible. Set $R=\|T^{-1}\|$ and $\log^+R=\max(0,\log R)$. Then

$$
\boxed{\quad
(-\log|\det_4T|)_+
\leq\left(\frac{32}3+16\log^+R\right)\|K\|_4^4.
\quad}
\tag{7}
$$

An absolute-value version is

$$
\boxed{\quad
|\log|\det_4T||
\leq\left(\frac{56}3+16\log^+R\right)\|K\|_4^4.
\quad}
\tag{8}
$$

These estimates permit nonnormal $K$. Indeed, the canonical product over its eigenvalues, counted with algebraic multiplicity, gives

$$
\log|\det_4T|=\sum_j\left[
\log|1+\lambda_j|-\operatorname{Re}\lambda_j
+\frac12\operatorname{Re}\lambda_j^2-\frac13\operatorname{Re}\lambda_j^3
\right].
\tag{9}
$$

For $|\lambda|\leq1/2$, the absolute value of the summand is at most

$$
\sum_{r\geq4}\frac{|\lambda|^r}{r}\leq\frac12|\lambda|^4.
$$

For $|\lambda|>1/2$, invertibility gives $|1+\lambda|\geq R^{-1}$, while

$$
|\lambda|+\frac{|\lambda|^2}2+\frac{|\lambda|^3}3\leq\frac{32}3|\lambda|^4.
$$

There are at most $16\sum_j|\lambda_j|^4$ eigenvalues in this second group. Weyl's eigenvalue inequality gives $\sum_j|\lambda_j|^4\leq\|K\|_4^4$, proving (7). For the upper side, use $\log|1+\lambda|\leq|\lambda|$; the resulting polynomial is bounded by $(56/3)|\lambda|^4$ on the second group. This proves (8).

## Random threshold

Consider one operator or a family indexed by a regulator $h$. Assume the inverse lemma holds with $a_{h,Q}\geq c_m(1+Q/Q_0)^{-1}$, where $Q_0>0$ is fixed. Assume also

$$
\sup_h\mathbb E\|K_h\|_4^r<\infty
\quad\text{for every finite }r,
\qquad
\sup_h\mathbb E\|(1-E_{h,Q})K_h\|_4^4
\leq C(Q/Q_0)^{-\beta},\quad Q\geq Q_0,
\tag{10}
$$

with $\beta>0$. No Gaussian assumption is needed for this implication.

Put $Q_j=2^jQ_0$, and let $J_h$ be the first nonnegative integer such that $\|(1-E_{h,Q_j})K_h\|\leq1/2$. Monotonicity of the output-projection tail and Markov's inequality give

$$
\mathbb P(J_h>j)
\leq16C2^{-\beta j}.
\tag{11}
$$

In particular $J_h$ is almost surely finite and has every finite moment, uniformly in $h$. Equations (2) and (11) yield

$$
\sup_h\mathbb E\bigl(\log^+\|(1+K_h)^{-1}\|\bigr)^r<\infty
\quad\text{for every finite }r.
\tag{12}
$$

The logarithm grows at most linearly in $J_h$. Combining (8), (10), (12), and Holder's inequality proves

$$
\boxed{\quad
\sup_h\|\log|\det_4(1+K_h)|\|_{L^p}<\infty
\quad\text{for every finite }p.
\quad}
\tag{13}
$$

If $K_h\to K$ in $\mathcal S_4$ in probability and the limit satisfies the same accretivity and tail assumptions, the continuity of $\det_4$, invertibility of $1+K$, and uniform integrability improve (13) to convergence of the logarithms in each finite $L^p$.

## Gaussian fixed-box consequence

Fix a finite Euclidean box, positive fermion mass and positive Gaussian gauge-field mass, with periodic or antiperiodic free fermion boundary conditions. Take the real Gaussian vector potential and compactly supported interaction profile used in the constructive QED$_2$ model. The external analytical inputs are these specific results of [Ito, *Communications in Mathematical Physics* 83 (1982), 537–561](https://doi.org/10.1007/BF01208715): Lemma II-1 and Theorem II give polynomially decaying Schatten-four cutoff errors; their Gaussian polynomial domination gives all finite moments. Theorem III gives $L^p$ convergence of the centered first three trace terms. Theorem VII gives positivity and convergence of the renormalized determinant in every positive $L^p$. The high-frequency estimate is used quantitatively, not merely through almost-sure compactness.

For clarity, the cutoff-uniform step can be isolated algebraically. In common Fourier coordinates, let $E_n$ be the lattice band and suppose the cited comparison bounds are written as

$$
\mathbb E\|K-E_nKE_n\|_4^4\leq Cn^{-\beta},
\qquad
\mathbb E\|K_n-E_nKE_n\|_4^4\leq Cn^{-\beta},
\tag{14}
$$

after decreasing the positive exponent if necessary. Here $K_n=E_nK_nE_n$. If $n\geq q$, the triangle inequality gives

$$
\mathbb E\|(1-E_q)K_n\|_4^4
\leq8\mathbb E\|K_n-E_nKE_n\|_4^4
+8\mathbb E\|K-E_qKE_q\|_4^4
\leq16Cq^{-\beta}.
\tag{15}
$$

If $n<q$, the left side is zero. Thus these two quantitative comparison bounds imply precisely the uniform tail required in (10). A mere assertion that $K_n\to K$ almost surely would not suffice for (15). The estimates are unchanged up to constants when a radial frequency cutoff replaces the square lattice band. Gaussian finite-chaos moment comparison supplies the norm moments in (10) from the polynomial bounds.

Write the actual centered determinant as

$$
W_n=\det_4(1+K_n)e^{-\widehat t_n},
\qquad
\widehat t_n=t_n-\mathbb E t_n,
\qquad
t_n=\operatorname{Tr}\left(-K_n+\frac12K_n^2-\frac13K_n^3\right).
\tag{16}
$$

It is positive in this model. Equivalently $W_n=e^{\mathbb E t_n}\det(1+K_n)$, so every divergent scalar is explicit. Equations (13), (16), and the centered trace convergence give the additional conclusion

$$
\boxed{\quad
\log W_n\longrightarrow\log W
\quad\text{in }L^p(\nu)\text{ for every finite }p,
\qquad
\log\nu(W_n)-\nu(\log W_n)
\longrightarrow\log\nu(W)-\nu(\log W)<\infty.
\quad}
\tag{17}
$$

The second limit also uses the positive-moment convergence of $W_n$. This is a consequence of the source estimates plus the inverse and determinant lemmas above; it is not attributed to the source's positive-moment theorem alone. It concerns the full nonlinear determinant. Taking a positive power $W_n^\theta$, including $\theta=1/2$, gives the corresponding conclusion whenever that positive power is the fermion factor under consideration.

## Fractional-weight variance

There is a useful consequence of (17) that directly matches the variance formulation of the [Pfaffian entropy target](pfaffian-entropy.md). Let $Y_n=\log W_n$, and put

$$
C_1=\sup_n\mathbb E|Y_n|,
\qquad M_2=\sup_n\mathbb E W_n^2,
\qquad C_4=\sup_n\|Y_n\|_{L^4}.
$$

All three constants are finite in the fixed-box Gaussian setting. For $0\leq s\leq1$, Jensen and Holder give

$$
\mathbb E W_n^s\geq e^{s\mathbb EY_n}\geq e^{-C_1},
\qquad
\mathbb E(W_n^sY_n^2)
\leq(1+M_2)^{1/2}C_4^2.
$$

Therefore, under $d\nu_{n,s}=W_n^s d\nu/\nu(W_n^s)$,

$$
\boxed{\quad
\sup_{n,\,0\leq s\leq1}\operatorname{Var}_{\nu_{n,s}}(\log W_n)
\leq e^{C_1}(1+M_2)^{1/2}C_4^2.
\quad}
\tag{18}
$$

The usual twice-differentiated cumulant identity is justified by these integrable bounds. Thus the nonlinear Jensen gap equals $\int_0^1(1-s)\operatorname{Var}_{\nu_{n,s}}(Y_n)\,ds$ and is uniformly bounded by half the right side of (18). No negative moment of $W_n$ has been assumed or proved.

## Remaining scope

All constants may depend on the fixed box, the two masses, the coupling, the profile and the boundary condition. Neither (17) nor (18) is asserted to be uniform as the exterior volume grows or either mass tends to zero.

For the actual adjoint block problem, (10), the centered low-trace estimate and the positive-moment bound must hold under its gauge measure, including its discrete center conditioning and complete exterior Schur factor. Accretivity alone supplies only the first step. A Schur complement inherits accretivity, but its reference-polarized high-frequency tail and its centered determinant moment have not been estimated here. The Gaussian fixed-box theorem is consequently a nonlinear benchmark and an explicit sufficient mechanism, not a proof of the physical center-block contraction or positive string tension.
