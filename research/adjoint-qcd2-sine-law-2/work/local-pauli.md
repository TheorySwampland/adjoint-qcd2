# Local Pauli bound for a scalar quasiparticle buffer

Date: 2026-10-29. Status: an elementary regional-form proof of a volume-uniform local number-square estimate. It applies to the scalar positive-energy quasiparticle coordinate used by the occupied-buffer construction. It does not identify the physical gauge current with that scalar density.

## Result

Let the one-particle space be $L^2(\mathbb R/L\mathbb Z)\otimes\mathbb C^d$, and let

$$
F_{m,L}=d\Gamma(\sqrt{D^2+m^2}),
\qquad D=-i\partial_x,
\qquad m>0.
$$

For an interval $I$ of length $0<\ell\leq L/2$, define the scalar quasiparticle number

$$
\mathcal N_I=d\Gamma(\mathbf1_I\otimes1_d),
\qquad \mathcal N=d\Gamma(1).
$$

If a normalized state $\omega$ is translation invariant and has excitation density $e=\omega(F_{m,L})/L<\infty$, then

$$
\boxed{\quad
\omega(\mathcal N_I^2)
\leq 2\pi d\,\ell^2e+d\,\ell e/m.\quad}
\tag{1}
$$

In particular the requested weaker bound $C_d(\ell^2e+\ell e/m+1)$ holds. No Gaussian, fixed-number, or independence assumption is needed. For an arbitrary state, (1) holds after averaging the location of $I$ around the circle:

$$
\frac1L\int_0^Ldb\,\omega(\mathcal N_{I+b}^2)
\leq2\pi d\,\ell^2e+d\,\ell e/m.
\tag{2}
$$

The estimate is uniform in the circumference. It is also valid for arbitrary finite-mode states regarded as states of the full CAR space; it does not require a limit of lattice Hamiltonians.

## Regional fractional form

On $L^2(I)$ define

$$
q_I[f]=\frac1{2\pi}\int_I dx\int_I dy\,
\frac{|f(x)-f(y)|^2}{|x-y|^2}.
\tag{3}
$$

Its domain is the set on which the displayed nonnegative integral is finite. The form is closed: an $L^2$-convergent sequence that is Cauchy in the form norm converges in the weighted $L^2(I\times I)$ norm of its difference quotients, and an almost-everywhere convergent subsequence identifies that limit. Denote its nonnegative self-adjoint operator by $A_I$. Constants have zero energy. No Dirichlet condition is imposed at the interval endpoints.

The eigenvalue lower bound needed here has a short direct proof. Partition $I$ into $r$ equal cells of width $h=\ell/r$, and let $P_r$ be the $L^2$ projection onto functions constant on every cell. Within one cell, $|x-y|\leq h$, and

$$
\int_Cdx\int_Cdy\,|f(x)-f(y)|^2
=2h\int_C|f-f_C|^2dx,
$$

where $f_C$ is the cell average. Dropping cross-cell pairs from (3) therefore gives

$$
\boxed{\quad
q_I[f]\geq\frac{r}{\pi\ell}\|(1-P_r)f\|_2^2.\quad}
\tag{4}
$$

The piecewise-constant functions need not belong to the form domain; only their finite-rank $L^2$ projection is used in (4). This avoids imposing a false endpoint or interface regularity condition on them.

Equation (4) proves compactness of the form-domain embedding, since bounded form energy gives an $O(r^{-1})$ squared-norm error from the rank-$r$ range of $P_r$. The min–max principle also gives, indexing eigenvalues from zero,

$$
\lambda_j(A_I)\geq\frac{j}{\pi\ell},
\qquad j=0,1,2,\ldots.
\tag{5}
$$

Indeed, a subspace of dimension $r+1$ contains a nonzero vector orthogonal to the range of $P_r$, on which (4) supplies the lower bound $r/(\pi\ell)$.

## Pauli filling inside the interval

With $d$ species, each eigenvalue in (5) has multiplicity $d$. In the $n$-particle interval Fock sector, the sum of the lowest available one-particle energies is at least

$$
\frac1{\pi\ell}\sum_{j=0}^{n-1}\left\lfloor\frac jd\right\rfloor.
$$

Writing $n=qd+s$ with $0\leq s<d$ gives the exact sum

$$
\sum_{j=0}^{n-1}\left\lfloor\frac jd\right\rfloor
=\frac{dq(q-1)}2+qs
\geq\frac{n^2}{2d}-\frac n2.
$$

Hence the interval Fock-space form inequality is

$$
\boxed{\quad
\mathcal N_I^2
\leq2\pi d\ell\,d\Gamma(A_I)+d\mathcal N_I.\quad}
\tag{6}
$$

On the full circle Fock space, $A_I$ means $A_I\oplus0$ under $L^2(\text{circle})=L^2(I)\oplus L^2(I^c)$. The exterior Fock factor is untouched. Equation (6) therefore permits arbitrary entanglement between the buffer and its exterior.

## Translation average of the regional energy

The periodic $|D|$ form has the exact positive-kernel representation

$$
\langle f,|D|f\rangle
=\frac1{2\pi}\int_0^Ldx\int_0^Ldy\,
K_L(x-y)|f(x)-f(y)|^2,
$$

where

$$
K_L(t)=\sum_{k\in\mathbb Z}\frac1{(t+kL)^2}
=\frac{\pi^2}{L^2\sin^2(\pi t/L)}.
\tag{7}
$$

For a pair of points lying in $I+b$, choose the representatives in that interval. Their separation has absolute value at most $\ell$, and the corresponding summand of $K_L$ dominates the regional kernel in (3). As $b$ traverses the circle, the measure of locations whose interval contains both points is at most $\ell$. Positivity of the kernels therefore gives

$$
\int_0^L q_{I+b}[f]\,db\leq\ell\langle f,|D|f\rangle.
\tag{8}
$$

This is an inequality of one-particle forms. Second quantization and monotone approximation extend it to arbitrary positive states:

$$
\frac1L\int_0^Ldb\,\omega(d\Gamma(A_{I+b}))
\leq\ell\,\frac{\omega(d\Gamma(|D|))}{L}
\leq\ell e.
\tag{9}
$$

Also,

$$
\frac1L\int_0^Ldb\,\omega(\mathcal N_{I+b})
=\ell\frac{\omega(\mathcal N)}L
\leq\ell e/m,
\tag{10}
$$

because $m\mathcal N\leq F_{m,L}$. Averaging (6) and substituting (9)–(10) proves (2). Translation invariance makes the integrand in (2) independent of $b$, proving (1).

## Cumulative scalar-charge consequence

Let $S$ be any one-particle isometry that acts as the identity on $L^2(I^c)$, maps $L^2(I)$ into itself, and is color independent. The unilateral interval shift in [occupied-buffer.md](occupied-buffer.md) is an example. The estimate below is independent of the shift index.

For a fixed color matrix $T$ and an interval prefix $I_x=I\cap(-\infty,x]$, put

$$
A_x=\mathbf1_{I_x}\otimes T.
$$

Then $S^\dagger A_xS-A_x$ is supported in $I$ and has operator norm at most $2\|T\|$. Consequently

$$
\|d\Gamma(S^\dagger A_xS-A_x)\Psi\|
\leq2\|T\|\|\mathcal N_I\Psi\|.
\tag{11}
$$

There is also the corresponding full intertwining estimate, not merely a compression estimate:

$$
\|[d\Gamma(A_x)\Gamma(S)-\Gamma(S)d\Gamma(A_x)]\Psi\|
\leq2\|T\|\|\mathcal N_I\Psi\|.
\tag{12}
$$

On the $n$-particle interval sector, expand the difference into $n$ terms with one factor $A_xS-SA_x$ and the other factors $S$. Each factor $S$ is an isometry and $\|A_xS-SA_x\|\leq2\|T\|$, proving (12). Integrating either squared norm over the buffer and using (1) gives a bound of order

$$
C_{d,T}\bigl(\ell^3e+\ell^2e/m\bigr),
\tag{13}
$$

independent of $L$ and of the shift index. The averaged version follows from (2) without assuming translation invariance.

This is a result for the scalar quasiparticle number-preserving charge. The physical adjoint Majorana density contains a polarization-dependent pairing part; a gauge-covariant buffer insertion must control that part and the electric connection separately. Equations (11)–(13) do not, by themselves, prove a bound on the full physical electric-energy defect.
