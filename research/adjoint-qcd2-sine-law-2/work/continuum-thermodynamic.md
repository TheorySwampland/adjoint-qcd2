# Continuum-first thermodynamic limit

Date: 2026-10-29. Status: a new derivation of the positive-mass thermodynamic limit, assembled from the fixed-circle continuum construction, extensive stability, two-anchor charged sewing, and physical-local source absorption. These arguments and their imported finite-CAR estimates await independent review. No infrared identification, mass gap, nonzero condensate, or interchange of limits is assumed in this derivation.

## Result

For every fixed $N\geq2$ and $m,g>0$, the continuum sector differences constructed in [continuum-limit.md](continuum-limit.md) have finite limits

$$
\boxed{\quad
T_{N,k}(m,g)=\lim_{L\to\infty}\frac{D_{N,k}(L;m,g)}L,
\qquad 0\leq T_{N,k}(m,g)<\infty,
\quad k=0,\ldots,N-1.
\quad}
\tag{1}
$$

Here $L$ runs through positive real values. The continuum limit defining $D_{N,k}$ is taken first, at each fixed circumference. The argument uses the untruncated continuum sector form obtained from the stipulated regulator. The local scalar convention used in the variational proof cancels from $D_{N,k}$; it is not an added term in the problem's Hamiltonian.

Equation (1) proves existence and nonnegativity, not strict positivity. Its constants may diverge as $m\downarrow0$. In particular, it gives neither a finite nonzero coefficient of $gm$ nor the sine profile.

## Common scalar convention

Fix the common physical local subtraction used in [extensive-stability.md](extensive-stability.md), and write the resulting continuum ground energy as $E_k(L)$. Suppress the fixed $N,m,g$. The fixed-circle construction and the sector independence of the subtraction give

$$
D_{N,k}(L;m,g)=E_k(L)-E_0(L).
\tag{2}
$$

For sufficiently large $L$, the extensive estimates give constants independent of $k$ such that

$$
-c_1L\leq E_k(L)\leq c_2L.
\tag{3}
$$

Every ground-state density can be averaged over translations and fermion parity without changing its sector or energy. The same estimate bounds its massive free-excitation and covariant rotor energy by $c_3L$. These are the source-state hypotheses of the sewing theorem.

The local convention matters here: an arbitrary circumference-dependent common scalar leaves (2) unchanged but could destroy (3) or the joining estimate. The fixed physical density convention is retained throughout the comparison.

## Uniform joining inequality

Choose a fixed physical collar width $\ell>0$ and the smooth profiles used in [charged-sewing.md](charged-sewing.md). For all $L_1,L_2\geq L_0$, that construction gives a normalized charged-target state on

$$
T=L_1+L_2-2\ell
$$

with target label $k$ and genuine center-neutral endpoint representations $R_A,R_B$. Its charged-target energy is bounded by $E_k(L_1)+E_k(L_2)+C$. On the same state, the sum of the two source Casimirs, the two unconditional regional free energies, and the two covariant mean-electric squares has uniformly bounded expectation.

That comparison keeps the short complementary CAR circle until its auxiliary renormalized current Hamiltonian has been bounded below. Target and environment lengths add to the two input lengths, so the universal scalar density cancels before the environment is dropped. Raw unsubtracted electric positivity is not used at that step.

Apply the exact [source-absorption channel](local-absorption-channel.md): dephase the full source isotypic labels, trace the gauge-singlet multiplicity, and transfer each retained source factor through an even physical-local CAR implementing multiplet in its existing collar. Dephasing and the multiplicity trace preserve the charged-target energy and all the required unconditional moments. No representation-matching projection or sharp tensor insertion is involved.

The [physical shift](physical-shift.md) has a finite energy-weighted polarization defect. Its [occupied-state estimate](physical-occupied.md) bounds the free-energy cost on arbitrary source-correlated inputs by regional energy plus $C[1+C_2(R)]$. The [physical electric estimate](absorption-electric.md) bounds the remaining electric cost by the same moments and the inherited mean-electric square. It treats pairing, creation leakage, the shared vacuum subtraction, and the exact gauge-dependent derivative. Both long electric cores are preserved.

The two collar maps are even and have disjoint support. Their costs therefore add, with constants uniform in the long circumferences. Summing the positive outputs over source labels uses only the available first Casimir moment. Form closure gives a normalized physical target density of finite energy in sector $k$. The variational principle proves

$$
\boxed{\quad
E_k(L_1+L_2-2\ell)
\leq E_k(L_1)+E_k(L_2)+C,
\qquad L_1,L_2\geq L_0.
\quad}
\tag{4}
$$

There is no additional physical buffer length in (4): the final channel acts inside the existing target collars. The finite workspace used in the proof of the free-energy bound is only a comparison device.

All these operations occur after the fixed-circle continuum construction. If regulator trial vectors are desired, the established physical sector core supplies finite-cutoff recovery at the fixed output circumference. The continuum Cuntz channel need not be realized as a proper isometry of a finite Clifford algebra.

## Real-length subadditivity

Increase $L_0$ so that $a_0=L_0-2\ell>0$, and define

$$
F_k(t)=E_k(t+2\ell)+C,\qquad t\geq a_0.
$$

Equation (4) is exactly

$$
F_k(t+s)\leq F_k(t)+F_k(s),\qquad t,s\geq a_0.
\tag{5}
$$

The linear bounds (3) imply a finite linear lower bound and an upper bound on every compact interval in $[a_0,\infty)$. For completeness, fix any $t\geq a_0$. For all sufficiently large $x$, write $x=nt+r$ with $r\in[a_0,a_0+t)$. Repeated use of (5) gives

$$
F_k(x)\leq nF_k(t)+F_k(r).
$$

Consequently $\limsup_{x\to\infty}F_k(x)/x\leq F_k(t)/t$. Taking the infimum over $t\geq a_0$ and using the reverse lower bound from the definition of that infimum proves

$$
\lim_{x\to\infty}\frac{F_k(x)}x
=\inf_{t\geq a_0}\frac{F_k(t)}t\in\mathbb R.
\tag{6}
$$

The fixed shift and additive constant do not change the density limit. Thus $e_k=\lim_{L\to\infty}E_k(L)/L$ exists and is finite. Equation (2) gives $T_{N,k}=e_k-e_0$. The [all-rank ordering](all-rank-ordering.md) gives $D_{N,k}(L;m,g)\geq0$, and hence (1).

No lower joining inequality or quantitative rate of convergence is needed. This argument also does not identify the result with the fixed-spacing thermodynamic limit of thermodynamic-limit.md; the two orders have not been interchanged.

## Scaling and remaining question

The exact regulator scaling survives both limits:

$$
D_{N,k}(L;m,g)=gD_{N,k}(gL;m/g,1),
\qquad
T_{N,k}(m,g)=g^2T_{N,k}(m/g,1).
\tag{7}
$$

Thus it remains sufficient to establish a positive finite first mass coefficient at $g=1$ and its common sine profile. The estimates proving (4) were made at fixed positive mass and do not control their constants as that mass tends to zero. A fixed-circle derivative or an assumed infrared mass matrix cannot be substituted for the required bulk first response. Strict sector selection and the asserted small-mass law remain open.
