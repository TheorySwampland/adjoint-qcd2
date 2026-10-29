# All-rank nonnegative sector comparison

Date: 2026-10-29. Status: analytic extension of the previous fine/coarse comparison to every fixed rank. The new parts are the simultaneous wall estimate, the sector trial construction, and the subtraction argument below. The argument uses the finite-CAR bounds already derived in the old unit; it does not construct the separate continuum limits or establish strict confinement. The extension awaits independent review.

## Result

Use the revised input's sector convention and write $M=2K$. For every fixed $N\geq2$ and $L,m,g>0$, let $E^W_k(K)$ be the coarse Wilson comparison energy defined below. Then

$$
\boxed{
\bigl[\mathcal E_{N,k}(2K,L;m,g)-\mathcal E_{N,0}(2K,L;m,g)\bigr]
-\bigl[E^W_k(K)-E^W_0(K)\bigr]\longrightarrow0.
}
\tag{1}
$$

The Wilson comparison has $E^W_k(K)\geq E^W_0(K)$ for all sufficiently large $K$. Consequently

$$
\boxed{
\liminf_{\substack{M\to\infty\\M\ {m even}}}
\bigl[\mathcal E_{N,k}(M,L;m,g)-\mathcal E_{N,0}(M,L;m,g)\bigr]\geq0.
}
\tag{2}
$$

In particular, every existing fixed-circle limit $D_{N,k}$ is nonnegative, and every subsequently existing tension $T_{N,k}$ is nonnegative. The statement holds at every fixed positive mass, with constants allowed to depend on $N,L,m,g$. It makes no claim uniform in $m\downarrow0$, $L\to\infty$, or $N\to\infty$.

Equation (2) extends the sign constraint from rank two to all fixed ranks. It neither proves any required limit nor excludes a zero tension or a vanishing linear mass response.

## Exact common finite space

The [exact blocking calculation](../../adjoint-qcd2-sine-law/work/blocked-gauge.md) eliminates the even links and pairs the two fine Majoranas in each cell. Both theories act on the same coarse gauge-invariant Hilbert space, with cell charge $q_r=Q_{e,r}+Q_{o,r}$ and the same fermion operator. Their electric forms are

$$
H^f_E=\frac{g^2a}{2}\sum_{r=0}^{K-1}\bigl[(E_r-Q_{o,r})^2+E_r^2\bigr],
\qquad
H^W_E=g^2a\sum_{r=0}^{K-1}E_r^2,
\qquad a=\frac L{2K}.
\tag{3}
$$

At each finite $K$, boundedness of the fiber charge gives the same closed electric form domain. The common core is the smooth invariant subspace of $C^\infty(\mathrm{SU}(N)^K)\otimes\mathcal F$, projected to the chosen center character. In particular, the two models inherit the same domain at every Weyl face and every intersection of faces.

The coarse link character is $q=p-s_N$. Since the revised input has $p=s_N+k$, its sector is exactly the coarse sector $q=k$. No extra center phase is needed in (1).

The [canonical Wilson positivity argument](../../adjoint-qcd2-sine-law/work/continuum-positivity.md) is already valid for arbitrary fixed $N$. Its real temporal transport belongs to $\mathrm{SO}(K(N^2-1))$, and the Wilson mass matrix is at least $mI$ once $ma<1$. Its positive center-twisted thermal traces imply $E^W_k\geq E^W_0$. Thus only the all-rank form transfer in (1) needs extending.

## Rootwise comparison through an intersecting wall

Take constant Cartan gauge with holonomy $e^{ih}$ and $h$ in the closed Weyl alcove. For a root $\alpha$ and an integer mode $n$, set

$$
s_{\alpha n}(h)=2\pi n+\alpha(h),\qquad t=\frac{s_{\alpha n}(h)}K.
$$

Let $q_{e,n}^\alpha,q_{o,n}^\alpha$ be the cell Fourier charges. The exact alias identities are

$$
Q^\alpha_{f,n}=q^\alpha_{e,n}+e^{-it/2}q^\alpha_{o,n},\qquad
Q^\alpha_{f,n+K}=q^\alpha_{e,n}-e^{-it/2}q^\alpha_{o,n},\qquad
J^\alpha_n=q^\alpha_{e,n}+q^\alpha_{o,n}.
\tag{4}
$$

Suppressing their common positive physical coefficient, the two alias kernels and the coarse kernel are

$$
c_{f,n}=\frac1{4K^2\sin^2(t/4)},\quad
c_{f,n+K}=\frac1{4K^2\cos^2(t/4)},\quad
c_{W,n}=\frac1{K^2\sin^2(t/2)}.
\tag{5}
$$

They satisfy $c_{f,n}+c_{f,n+K}=c_{W,n}$ and

$$
Q^\alpha_{f,n}-J^\alpha_n=(e^{-is_{\alpha n}/(2K)}-1)q^\alpha_{o,n},
\qquad
\frac{c_{f,n}}{c_{W,n}}=\cos^2\frac{s_{\alpha n}}{4K}.
\tag{6}
$$

Choose a finite low-mode collection $\mathcal I_R$ containing every $|n|\leq R$ for each color, with $R$ larger than a fixed rank-dependent bound on the root shifts. It contains every possible covariant zero mode in the alcove. The finite-CAR estimate for a sublattice charge is

$$
\|q^\alpha_{o,n}\psi\|
\leq C_{N,mL,R}\left[
\sqrt{\log(K+1)}\,\|\mathcal E_K^{1/2}\psi\|
+\sqrt K\,\|\psi\|\right].
\tag{7}
$$

Here $\mathcal E_K$ is a common massive free-excitation comparison energy. The proof in the [rank-two transfer](../../adjoint-qcd2-sine-law/work/sector-form-limit.md) uses only the fixed color matrix norm, the bounded multiplicity of a pairing edge, and the one-dimensional filling bound. The [finite-CAR derivation](../../adjoint-qcd2-sine-law/work/lattice-current.md) establishes these ingredients for $N^2-1$ species, with constants depending on $N$. Bounded root shifts and a positive fixed mass change the polarization by a uniformly Hilbert–Schmidt matrix, so (7) is uniform throughout the closed alcove.

Since

$$
\frac{|e^{-is/(2K)}-1|}{|s|}\leq\frac1{2K},
$$

equations (6)–(7) give

$$
\left\|\frac{Q^\alpha_{f,n}-J^\alpha_n}{s_{\alpha n}}\psi\right\|
\leq\varepsilon_K(R)\| (\mathcal E_K+1)^{1/2}\psi\|,
\qquad
\varepsilon_K(R)\leq C_{N,mL,R}\left[K^{-1/2}+\frac{\sqrt{\log(K+1)}}K\right]\longrightarrow0.
\tag{8}
$$

The quotient extends continuously at $s_{\alpha n}=0$ as an estimate of the difference operator. An individual Coulomb inverse is not assigned a value at that point: the corresponding stabilizer charge obeys its inherited Gauss constraint.

At an intersection of walls, several $s_{\alpha n}$ vanish simultaneously. This introduces no new product of poles. The positive electric Coulomb form is a sum of squared charge norms with one inverse square per summand. Apply (8) separately to each root-mode pair, then sum over the finite set $\mathcal I_R$. The constants stay finite because $N$ is fixed. Cauchy–Schwarz therefore gives

$$
|B^f_{K,R}[\psi]-B^W_{K,R}[\psi]|
\leq\eta_K(R)\left(B^W_{K,R}[\psi]+\langle\psi,(\mathcal E_K+1)\psi\rangle\right),
\qquad\eta_K(R)\longrightarrow0,
\tag{9}
$$

where $B^X_{K,R}$ is the un-subtracted positive low Coulomb form. For the high alias of a fixed low mode, its coefficient is $O_R(K^{-2})$ and (7) bounds its contribution by $O_R(K^{-1}+K^{-2}\log K)(\mathcal E_K+1)$; alternatively it can be placed in the hard tail. Thus it does not alter (9).

This argument does not require commuting root charges, independently chosen face boundary conditions, or a partition of unity whose derivatives diverge near a corner. It compares inequalities on the common finite smooth core and then uses closure. No additional rank-two property enters the wall step.

## Rotor and hard tail

In an orthonormal Cartan basis, exact blocking changes the common coarse radial derivative by

$$
\mathcal A^a_{{\rm half},K}=-\frac{Q^a_{o,\mathrm{tot}}}{2K},\qquad 1\leq a\leq N-1.
$$

The $n=0$ instance of (7), summed over this fixed number of Cartan components, yields

$$
\sum_a\|\mathcal A^a_{{\rm half},K}\psi\|^2
\leq\frac{C_{N,mL}}K\langle\psi,(\mathcal E_K+1)\psi\rangle.
\tag{10}
$$

After a common massive change of frame, write the coarse covariant derivative as $D_K$. Expanding $\|(D_K+\mathcal A_{{\rm half},K})\psi\|^2$ and using Cauchy–Schwarz gives

$$
|K^f_K[\psi]-K^W_K[\psi]|
\leq C_{N,L,m,g}K^{-1/2}\left(K^W_K[\psi]+\langle\psi,(\mathcal E_K+1)\psi\rangle\right).
\tag{11}
$$

The Haar Jacobian merely weights this integrated inequality by a nonnegative function. Both rotor forms use the same inherited global domain.

The fine hard tail from the finite-CAR calculation obeys

$$
|V^{f,\mathrm{sub}}_{K,>R}[\psi]|\leq C_{N,L,m,g}R^{-1/2}\langle\psi,(\mathcal E_K+1)\psi\rangle.
\tag{12}
$$

For the coarse charge, solve (4) for $J_n$:

$$
J_n=\frac{1+e^{it/2}}2Q_{f,n}+\frac{1-e^{it/2}}2Q_{f,n+K}.
$$

On the principal coarse range the coefficient of the high alias is $O_N((|n|+1)/K)$. Its pair-annihilation cost is at most $C_N[1+\log(K/(|n|+1))]$, while its pair-creation vacuum norm squared is $O_N(K)$. Multiplication by the alias coefficient gives a bounded pair-annihilation cost and an $O_N(|n|+1)$ creation norm squared for $J_n$. Its one-particle shift matrix has uniformly bounded norm. The same CAR subtraction and summation therefore prove (12) for $X=W$ as well. Bounded root shifts do not change the decay power, and the sum has finitely many colors.

## Scalar subtraction without a wall potential

Fix one regular interior holonomy $h_*$ and a fixed soft collection $\mathcal I_{R_0}$ containing every possible zero denominator. Let $C^X_K$ be the common free vacuum energy at $h_*$ plus the vacuum contraction at $h_*$ of all Coulomb modes outside $\mathcal I_{R_0}$ in model $X$. It is one scalar for the entire Hilbert space, independent of $k$. Define $\widehat H^X_K=H^X_K-C^X_K$.

The common fermion Hamiltonian has exactly the same free vacuum energy function in the two models. Its difference from its value at $h_*$ is uniformly bounded, by the periodic quadrature estimate in the finite-CAR record. For a fixed $R\geq R_0$, write

$$
\widehat H^X_K
=F_{K,\mathrm{exc}}+V_{K,\mathrm{free}}(h)+K^X_K+B^X_{K,R}-b^X_{K,R}(h_*)+V^{X,\mathrm{sub}}_{K,>R},
\tag{13}
$$

where $b^X_{K,R}(h_*)$ includes only the finite reference contractions between $R_0$ and $R$. Those finite reference numbers are uniformly bounded in $K$. Moreover

$$
b^f_{K,R}(h_*)-b^W_{K,R}(h_*)\longrightarrow0
\tag{14}
$$

by (8) evaluated on the common free vacuum at the fixed regular point $h_*$. There is no need to subtract any soft vacuum expectation as a function of $h$, or to prove a separate uniform soft vacuum-potential formula at every wall. The positive terms $B^X_{K,R}$ remain un-subtracted everywhere. This removes a dispensable complication from the earlier rank-two subtraction argument.

The hard subtractions at $h_*$ obey (12): the difference between a hard contraction at $h$ and at $h_*$ is summable uniformly on the alcove, using the $O_N(n^{-3})$ kernel change and the $O_{N,mL}(1+\sqrt{|n|})$ vacuum-contraction change established in the old finite-CAR record.

## Uniform bound in every center sector

Choose $R$ large enough to absorb the relative coefficient in (12) into the positive free-excitation term. Positivity of $B^X_{K,R}$ and boundedness of the other scalar terms then give

$$
\widehat H^X_K\geq c\mathcal E_K+K^X_K-C,
\qquad c>0,
\tag{15}
$$

uniformly in $K$ and in the sector. Equation (11) permits either rotor on the right after changing constants.

For a sector upper bound, choose a regular conjugacy class whose orbit under multiplication by the center has length $N$. Such classes form an open dense set: a shorter orbit would impose an equality between a generic eigenvalue multiset and its multiplication by a nontrivial root of unity. Choose a small smooth conjugation-invariant bump supported near that class, with its $N$ center translates disjoint and away from every wall. Multiply it by a local positive-mass free vacuum section to obtain $\psi_K$.

The local section has uniformly bounded derivative energy. In the common constant-link frame its one-particle polarization derivative is bounded modewise by $C_{N,L}m/(m^2+q^2)$ plus an $O_N(K^{-1})$ frame term. Squaring and summing gives a cutoff-uniform Hilbert–Schmidt bound. A local phase choice then bounds the Fock-vacuum derivative. This only requires a section on the chosen bump, not a global cutoff-independent vacuum trivialization.

If $Z$ is the coarse center unitary, project

$$
\psi_{K,k}=\frac1{\sqrt N}\sum_{b=0}^{N-1}\zeta^{-kb}Z^b\psi_K,
\qquad\zeta=e^{2\pi i/N},
\tag{16}
$$

after normalizing $\psi_K$. The disjoint supports make the projected norm one and eliminate cross terms of the local reduced forms. The center commutes with both Hamiltonians, so all diagonal expectations agree with that of $\psi_K$. On its support every low denominator is bounded away from zero; the vacuum free energy, derivative energy and subtracted hard tail are uniformly bounded. Hence (16) gives a uniform trial upper bound for every $k$ in both models.

Combined with (15), this bounds the renormalized ground energies and the expectations of $\mathcal E_K$ and the rotor in every ground state. Equation (13) then bounds $B^X_{K,R}$ for each fixed $R$. Equation (9) transfers that low-form bound to the other model.

## Min–max transfer

Take a normalized ground state of either model in sector $k$. Evaluate the difference of (13) for the two models. The common free terms cancel. The two hard tails contribute at most $C_{N,L,m,g}R^{-1/2}$ by (12) and the uniform energy bounds. The low form, rotor and finite reference scalar differences tend to zero for fixed $R$, by (9), (11) and (14).

Using each ground state as a trial state for the other model therefore yields

$$
\limsup_{K\to\infty}
\left|[\mathcal E_{N,k}(2K)-C^f_K]-[E^W_k(K)-C^W_K]\right|
\leq C_{N,L,m,g}R^{-1/2}.
$$

Let $R\to\infty$, then subtract the sector-$0$ statement. This proves (1), with no assertion that the individual scalar-subtracted energies have limits. Every estimate applies to all sufficiently large integers $K$; there is no restriction to one parity of $K$.

The ingredients that might have created a higher-rank obstruction are now explicit. Corner singularities are controlled by the finite sum of rootwise estimates (8); global domains are common before diagonalization; center-sector upper bounds use (16). The argument requires no independent continuum Fock-bundle construction. Its remaining use of the older work is the already stated fixed-rank finite-CAR bound and the finite Wilson positivity theorem.
