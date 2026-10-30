# A local form bound for the centered physical current

Date: 2026-10-29. Status: a CAR kernel proof of a local, translation-independent upper and lower form bound for the massive physical vector-current Coulomb term. The estimate retains pairing and creation leakage. It is designed for the occupied-buffer encoding and does not by itself bound the gauge derivative of that encoding. The derivation is new to this record and awaits later review.

## Result

Fix an interval $I=(0,\ell)$ in a circle of circumference $L\geq2\ell$, and fix $m>0$. Write

$$
G_D(x,y)=\min(x,y)-\frac{xy}{\ell},\qquad x,y\in I,
$$

extended by zero outside $I^2$. Let $\rho^A$ be the physical adjoint Majorana **vector** current and define, initially with a common finite mode cutoff,

$$
V_I^{\mathrm{ren}}
=\left[\int_{I^2}G_D(x,y)\rho^A(x)\rho^A(y)\,dx\,dy\right]_{\Omega_m\text{-sub}}.
\tag{1}
$$

Only the massive free-vacuum scalar is subtracted. Normal ordering the product also produces a quadratic term, which is retained below.

Use the scalar massive quasiparticle coordinate of [occupied-buffer.md](occupied-buffer.md). Let $I_0$ contain $I$ with a collar of width $\ell$ at each end, or be the whole circle if it is shorter than that enlarged interval. Let $I_r$ increase concentrically with radius of order $2^r\ell$, stopping at the whole circle. Denote the scalar quasiparticle number in $I_r$ by $\mathcal N_{I_r}$.

There are constants $C,c>0$, depending on $N,m,\ell$ but not on $L$, and nonnegative weights $a_r$ with

$$
a_0\leq C,
\qquad a_r\leq C\exp(-c m2^r\ell)\quad(r\geq1),
$$

such that the limiting form in (1) satisfies

$$
\boxed{\quad
|\langle V_I^{\mathrm{ren}}\rangle_\Psi|
\leq\sum_r a_r\langle(\mathcal N_{I_r}+1)^2\rangle_\Psi.
\quad}
\tag{2}
$$

No translation invariance, Gaussian condition, color-singlet condition, or source independence is assumed. Constants may deteriorate as $m\downarrow0$.

Let $A_{I_r}$ be the regional fractional operator from [local-pauli.md](local-pauli.md). The corresponding convenient local energy is

$$
\mathfrak E_{I,\mathrm{loc}}
=\sum_r4^{-r}\,d\Gamma(A_{I_r}).
\tag{3}
$$

The regional Pauli inequality and exponential decay of $a_r$ imply the genuine local form estimate

$$
\boxed{\quad
|V_I^{\mathrm{ren}}|
\leq C_{N,m,\ell}\bigl(\mathfrak E_{I,\mathrm{loc}}+1\bigr)
\quad\text{as quadratic forms}.\quad}
\tag{4}
$$

The notation $|V|\leq B$ means $-B\leq V\leq B$ on the indicated form domain. The right side is a positive local-energy form with a summable spatial tail, not the total energy of the large circle.

## Free current pair map

At trivial holonomy, the massive free projector has symbol

$$
P_m(p)=\frac12\left(1-\frac{p\alpha+m\beta}{\sqrt{p^2+m^2}}\right).
$$

The positive-energy scalar coordinate is implemented by a normalized spinor multiplier $T_m(p)$, as in the occupied-buffer construction. Every current is a sum of a number-preserving bilinear, a pair annihilator, and a pair creator in these scalar quasiparticles.

Let $\mathcal T^\dagger f$ denote the two-particle vector created by the pair-creating part of $\rho(f)$ from the vacuum. The vacuum contraction estimate in [extensive-stability.md](extensive-stability.md), equation (27), gives

$$
\mathcal T\mathcal T^\dagger\leq C_N(|D|+m+\ell^{-1})
\tag{5}
$$

as operators on the spatial smearing function. Indeed, distinct current Fourier modes create pairs with distinct total momentum. In normalized Fourier coordinates the eigenvalue of $\mathcal T\mathcal T^\dagger$ is $v_m(n)/L$, bounded by $C_N|2\pi n/L|$. The displayed harmless constant covers finite zero-mode conventions and bounded holonomy shifts uniformly for $L\geq2\ell$.

The number-preserving part of $\rho(f)$ has one-particle operator of the form $U^\dagger M_f T^A U$, or a fixed finite sum of such terms, where $U$ is a norm-one spinor multiplier. Its operator norm is at most $C_N\|f\|_\infty$.

These two facts are the needed physical-current inputs. They do not replace the current by the scalar quasiparticle density. In particular, the pair map in (5) remains present throughout the proof.

## Regularity of the centered kernel

The extended $G_D$ is Lipschitz, belongs to $H^1$ in both variables jointly, and vanishes on every edge of $I^2$. It obeys

$$
\|G_D\|_\infty\leq\ell/4,
\qquad
\|G_D\|_{H^1(I^2)}<\infty.
$$

Each section $G_D(x,\cdot)$ is a triangle-shaped continuous function, with a bounded jump in its first derivative and zero endpoint values. Consequently

$$
\sup_{x\in I}\|G_D(x,\cdot)\|_{H^{1/2}}<\infty,
\tag{6}
$$

uniformly in the ambient circumference. For example, its Fourier transform is bounded by $C\min(\ell^2,|p|^{-2})$. Also

$$
\bigl\|\epsilon^{1/2}G_D\epsilon^{1/2}\bigr\|_{\mathrm{HS}}<\infty,
\qquad \epsilon=|D|+m+\ell^{-1}.
\tag{7}
$$

One direct check of (7) uses the two-variable Fourier transform: $|pq|\leq(p^2+q^2)/2$ bounds the mixed half-derivative norm by the $H^1$ norm. The lower-order terms are controlled by the same compactly supported kernel. Discrete Fourier sums on any circle $L\geq2\ell$ have the same bounds by the zero-extension and periodic fractional-kernel representations.

The endpoint vanishing matters. A kernel with a jump upon extension can fail (7), which is why the uncentered sharp cumulative kernel is not substituted here.

## Quartic Wick kernel

Expanding (1) relative to the massive vacuum gives a normally ordered quartic operator, a normally ordered quadratic operator, and the subtracted scalar. The quartic term has components with $k$ annihilators and $l$ creators, $k+l=4$.

The four-creator kernel is Hilbert–Schmidt. Its squared norm is bounded by

$$
C_N\operatorname{Tr}\!\left[
(\mathcal T\mathcal T^\dagger)G_D
(\mathcal T\mathcal T^\dagger)G_D^\dagger\right]
\leq C_N\|\epsilon^{1/2}G_D\epsilon^{1/2}\|_{\mathrm{HS}}^2.
\tag{8}
$$

The pair-to-pair kernel is bounded by the same factorization. For a three-creator/one-annihilator component, temporarily distinguish the two created fermions belonging to the pair current from the spectator. Before antisymmetrization, its norm is bounded by

$$
C_N\sup_{x\in I}\|\mathcal T^\dagger G_D(x,\cdot)\|^2
\leq C_N\sup_x\langle G_D(x,\cdot),\epsilon G_D(x,\cdot)\rangle.
\tag{9}
$$

To see this, first map the input one-particle vector to its physical positive-energy spinor $Uu(x)$, multiply it by the pair vector $\mathcal T^\dagger G_D(x,\cdot)$, then project the spectator back to its quasiparticle space and antisymmetrize. Both projections are contractions. The adjoint one-creator/three-annihilator component has the same bound. Finally, the number-to-number two-particle kernel is a compression of multiplication by $G_D(x,y)$, so its norm is bounded by $C_N\|G_D\|_\infty$.

Thus every quartic Wick kernel is bounded in its appropriate map between antisymmetric $k$- and $l$-particle spaces; pure-creation kernels are vectors in the corresponding antisymmetric tensor space. On an $n$-particle Fock sector, the associated Wick operator has norm bounded by

$$
C_{k,l}\|B_{l,k}\|(n+1)^{(k+l)/2}.
\tag{10}
$$

This follows by choosing the $k$ particles to be annihilated and antisymmetrizing the $l$ outgoing particles; the usual falling-factorial factors are bounded by $C_{k,l}(n+1)^{k+l}$. Cauchy–Schwarz between the finitely separated particle sectors converts (10) into a form bound by $(\mathcal N+1)^2$. It includes the full output vector of a pair or creation operator, not only its compression to an encoding subspace.

## Quadratic Wick kernel

At trivial holonomy the physical-coordinate contraction kernel is a finite color factor times

$$
K(x,y)=G_D(x,y)P_m(x,y),
\tag{11}
$$

or the analogous expression with $1-P_m$. It is bounded on one-particle space. Indeed, $G_D$ is a positive kernel and has a factorization $G_D(x,y)=\langle v_x,v_y\rangle$ with $\|v_x\|^2=G_D(x,x)$. The Schur multiplier $A(x,y)\mapsto G_D(x,y)A(x,y)$ is therefore a completely positive map of operator norm at most $\sup_xG_D(x,x)$; apply it to the projection $P_m$.

The pairing block is Hilbert–Schmidt, which requires more than this operator bound. Put $d(x)=G_D(x,x)$, extended by zero. Then

$$
K=M_dP_m+R,
\qquad
R(x,y)=[G_D(x,y)-d(x)]P_m(x,y).
\tag{12}
$$

The delta part of the projector drops out of $R$. Its off-diagonal singularity is at most $C/|x-y|$ plus an integrable massive logarithm. The Lipschitz numerator in (12), including when $y$ crosses an endpoint of $I$, cancels the inverse-distance singularity. Away from the diagonal the massive projector has exponential decay. Thus $R$ is Hilbert–Schmidt, uniformly for $L\geq2\ell$. Since

$$
P_mK(1-P_m)=P_mR(1-P_m),
$$

the pairing block is Hilbert–Schmidt. The other block is its adjoint. The version using $1-P_m$ is identical after the local multiplication term is separated. Therefore the full quadratic Wick operator has a form bound by $C_{N,m,\ell}(\mathcal N+1)$.

At fixed holonomy, work in an axial frame on the buffer. Local color transports are unitary. The principal singularity is still the color-diagonal projector singularity just used; winding-image and bounded-holonomy corrections are locally Hilbert–Schmidt with uniform constants. Thus (11)–(12) give the same conclusion. This concerns the current form at a supplied gauge coordinate; no derivative with respect to that coordinate is taken here.

The quartic and quadratic estimates first prove the useful global statement

$$
|V_I^{\mathrm{ren}}|\leq C_{N,m,\ell}(\mathcal N+1)^2,
\tag{13}
$$

with a constant independent of the large circumference. The next step localizes the particle number.

## A separated projection leg

For the scalar positive-energy coordinate, write $T_m=\sqrt2P_{+,m}v$ as in the occupied-buffer note. If $x$ belongs to the support of $G_D$ and a scalar coordinate $z$ lies at distance at least $D>0$ from that support, the nonlocal part of $T_m(x,z)$ has the massive Bessel-kernel decay. In particular, for $D\geq\ell$,

$$
R_D:=1_I T_m1_{\{\operatorname{dist}(z,I)>D\}}
$$

satisfies

$$
\|R_D\|_{\mathrm{HS}}^2
+\sup_{x\in I}\int_{\operatorname{dist}(z,I)>D}|T_m(x,z)|^2dz
\leq C_{m,\ell}e^{-cmD}.
\tag{14}
$$

Periodizing the kernels and inserting unitary holonomy transports preserves this bound. Polynomial factors in $D$ can be absorbed by reducing $c$.

A current pair map with one such separated leg has a stronger, order-zero bound:

$$
\mathcal T_D\mathcal T_D^\dagger
\leq C_{N,m,\ell}e^{-cmD}\,1.
\tag{15}
$$

For completeness, its vacuum covariance is a product of the bounded projection covariance for the unrestricted leg and the positive covariance kernel of the separated leg. The latter has diagonal bounded by the second term in (14). The same positive Schur-multiplier estimate used in (11) proves (15). Antisymmetrizing the pair only changes a fixed factor.

Equations (14)–(15) make every Wick kernel with at least one separated quasiparticle leg small in the required norm:

* For four creators and pair-to-pair terms, repeat (8) with one factor $\epsilon$ replaced by the right side of (15); $G_D\epsilon^{1/2}$ is Hilbert–Schmidt.
* For three creators and one annihilator, a separated pair leg uses (15) in (9). A separated spectator leg instead contributes the small operator norm of $R_D$ before or after multiplication by the uniformly bounded pair vector in (9).
* For the number-to-number kernel, compressed multiplication by $G_D$ has one small factor $R_D$.
* For the quadratic kernel, a separated external leg is Hilbert–Schmidt by (14), while its physical-coordinate middle factor (11) is bounded. Both its number and pairing blocks therefore have the needed small norm.

Each of these bounds is at most $C_{N,m,\ell}e^{-c'mD}$ after square roots and finite sums are absorbed. This argument controls creation leakage directly. It does not infer a squared-charge bound by squaring a compressed charge.

## Dyadic localization

Multiply every quasiparticle leg of each normal Wick kernel by $1_{I_r}$ and call the resulting polynomial $V^{(r)}$. The first term $V^{(0)}$ is supported on the local Fock factor over $I_0$ and obeys (13) with $\mathcal N$ replaced by $\mathcal N_{I_0}$.

In $V^{(r)}-V^{(r-1)}$, every tensor-kernel summand has at least one leg outside $I_{r-1}$ and all legs inside $I_r$. Its physical current insertion point remains in $I$. Thus (14)–(15), with $D$ of order $2^{r-1}\ell$, give an exponentially small kernel norm. Applying the finite-particle-sector estimate (10) in the local Fock factor yields

$$
|\langle V^{(r)}-V^{(r-1)}\rangle_\Psi|
\leq C_{N,m,\ell}e^{-cm2^r\ell}
\langle(\mathcal N_{I_r}+1)^2\rangle_\Psi.
\tag{16}
$$

For a finite circle the sequence terminates at the whole circle. Summing (16) with the $r=0$ term proves (2). The finite-mode kernels converge on the finite-particle core in the same bounded-kernel and Hilbert–Schmidt norms used above, so this sum defines the vacuum-subtracted limiting form. The estimate extends to the right-hand form domain by closure.

The regional Pauli inequality gives

$$
\mathcal N_{I_r}^2\leq4\pi d\,|I_r|\,d\Gamma(A_{I_r})+d^2,
\qquad d=N^2-1.
\tag{17}
$$

This follows from equation (6) of local-pauli.md by absorbing its linear number term with $d\mathcal N\leq\mathcal N^2/2+d^2/2$. Since $|I_r|\leq C2^r\ell$ and exponential decay beats every dyadic power,

$$
a_r|I_r|\leq C_{N,m,\ell}4^{-r},
\qquad \sum_ra_r<\infty.
$$

Equations (2) and (17) prove (4).

## Occupied-buffer consequence

Let $S_J$ act within the original buffer $I$ and be the identity outside, as in occupied-buffer.md. Every enlarged region $I_r$ contains $I$. Therefore its second quantization commutes exactly with each $\mathcal N_{I_r}$.

If the source encoding inserts $q_R$ particles in the reserved modes, then on its range

$$
\mathcal W^\dagger\mathcal N_{I_r}\mathcal W
=\mathcal N_{I_r}+q_R.
$$

The same identity holds for the square, including source superpositions, because the distinct source-pattern ranges are orthogonal and preserved by the local number. Consequently

$$
\left|\langle\mathcal W^\dagger V_I^{\mathrm{ren}}\mathcal W\rangle\right|
\leq C_{N,m,\ell}\left[
\sum_ra_r'\langle(\mathcal N_{I_r}+1)^2\rangle
+\langle q_R^2\rangle\right],
\tag{18}
$$

with summable exponentially decaying weights $a_r'$. The representation construction has $q_R^2\leq C_N[1+C_2(R)]$. Thus an input bound on (3) and the source Casimir controls the full centered physical-current contribution after encoding. Arbitrary source/exterior entanglement is allowed.

For a translation-invariant input of excitation density $e_m$, the regional estimate gives $\langle d\Gamma(A_{I_r})\rangle\leq |I_r|e_m$, so $\langle\mathfrak E_{I,\mathrm{loc}}\rangle\leq C\ell e_m$. More generally one may use the actual inhomogeneous local energy supplied by the sewing construction. The theorem itself requires no translation average of the output state.

The remaining electric task is distinct: the gauge-dependent isometry has a covariant derivative and must preserve the long-core electric variables with the correct source action. The present result bounds its centered current part, including all physical pairing terms, once that geometric identification is supplied.
