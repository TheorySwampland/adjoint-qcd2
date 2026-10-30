# Smooth CAR sewing with a short environment

Date: 2026-10-29. Status: an explicit norm-preserving fermion construction. It replaces a sharp concatenation of two circle fields by a local CAR embedding with smooth overlap collars and an explicit short-circle complement. Its finite-cutoff kinetic estimate is exact for aligned common color backgrounds. It does not by itself impose the two reconnected non-Abelian Gauss constraints or determine the relative-holonomy transport.

## Circle cover

Take source circumferences $L_1,L_2>2\ell$ and target circumference

$$
T=L_1+L_2-2\ell.
$$

Cover the target circle by the two oriented arcs

$$
A_1=(-\ell,L_1-\ell)\pmod T,
\qquad
A_2=(L_1-2\ell,T).
\tag{1}
$$

Their lengths are $L_1,L_2$. The two overlap collars are $(L_1-2\ell,L_1-\ell)$ and $(T-\ell,T)$, each of length $\ell$. Each arc is identified with its source circle cut at one point; the endpoints of that cut are kept separate until a coefficient vanishing there is applied.

Choose smooth real $\chi_1,\chi_2$ with

$$
\chi_1^2+\chi_2^2=1,
\qquad \operatorname{supp}\chi_i\subset A_i.
\tag{2}
$$

On the first collar use $(\chi_1,\chi_2)=(\cos\theta,\sin\theta)$, with $\theta$ increasing from $0$ to $\pi/2$ and constant near the endpoints. On the second use $(\sin\theta,\cos\theta)$. In the two cores only the corresponding source coefficient is one. In particular, each source coefficient vanishes smoothly at its own cut.

## Exact one-particle isometry

Let $\mathfrak h_T$ and $\mathfrak h_i$ be the real one-particle field spaces on the target and source circles, including all spin and color components. Define

$$
j:\mathfrak h_T\longrightarrow\mathfrak h_1\oplus\mathfrak h_2,
\qquad
(jf)_i(y)=\chi_i(x_i(y))f(x_i(y)),
\tag{3}
$$

where $x_1(y)=y-\ell\pmod T$ and $x_2(y)=y+L_1-2\ell$. Equation (2) gives $j^*j=I$ exactly. Thus

$$
\Psi_T(f)\longmapsto\Psi_1((jf)_1)+\Psi_2((jf)_2)
\tag{4}
$$

is a unital CAR homomorphism. Pulling a normalized source state back by (4) produces a normalized target state without a projection probability or a Gaussian-state assumption.

The orthogonal complement is explicit. In an overlap, its field is the other real combination

$$
\Psi_\perp=-\chi_2\Psi_1+\chi_1\Psi_2.
\tag{5}
$$

There is no complementary fiber in either core. The two overlap intervals join into one environment circle of circumference $2\ell$. At the right end of the first collar and the left end of the second, (5) equals $-\Psi_1$; these are the two sides of the original source-1 cut. At the right end of the second collar and the left end of the first, it equals $\Psi_2$, matching the source-2 cut. Therefore the environment is periodic when both sources and the target are periodic. No antiperiodic seam is silently inserted.

Consequently (3) and (5) form an orthogonal map

$$
\mathfrak h_T\oplus\mathfrak h_{2\ell}
\longrightarrow\mathfrak h_{L_1}\oplus\mathfrak h_{L_2}.
\tag{6}
$$

At a finite staggered cutoff this is an ordinary real orthogonal matrix and has a Pin implementation on the full Clifford module. Choose all circle cuts on odd links, let each collar contain an even number of fine sites, and keep the profile identical on paired components. The relabeling preserves the staggered bond parities. The total number of fermion generators is unchanged. Both fermion parities are included, as in the input.

## Why this removes the sharp fermion seam

A raw interval concatenation leaves zero source covariance between fields on different source circles, while the joined-circle vacuum has its usual short-distance singularity across the new seam. The squared off-diagonal kernel then contains the divergent integral $\int_0^\ell du\int_0^\ell dv\,(u+v)^{-2}$.

The embedding (4) has a different local covariance. For a product of two source states with the common ultraviolet singularity, its singular coefficient is

$$
\chi_1(x)\chi_1(y)+\chi_2(x)\chi_2(y)
=1-\tfrac12\sum_i[\chi_i(x)-\chi_i(y)]^2
=1+O((x-y)^2).
\tag{7}
$$

The leading singularity is therefore the correct one across each overlap. The complementary field has the same property at its two inherited source cuts. This calculation is local and is not a claim that raw interval concatenation becomes implementable after a color rotation. The smooth CAR channel itself changes the construction.

## Uniform kinetic cost

First take identity links, or aligned common color links on the two overlap legs. Let $H^F_L$ denote the exact staggered quadratic fermion operator on a circle of circumference $L$, at the same spacing and mass in all four circles. Let $\mathcal U$ implement (6). Outside the collars the source and target-plus-environment bond terms match by relabeling. On a collar their copy-space identity is replaced by $O(\theta_j)^TO(\theta_{j+1})$.

For a product source state even under each copy's fermion parity, the off-diagonal copy bilinears have zero expectation. The proof of the [smooth-rotation estimate](smooth-gluing.md) therefore applies directly and gives

$$
\left|\left\langle
\mathcal U(H^F_T+H^F_{2\ell})\mathcal U^{-1}
-(H^F_{L_1}+H^F_{L_2})
\right\rangle\right|
\leq\frac{N^2-1}{4}(1+|m|a)
\sum_{\text{two collars}}\int |\theta'(x)|^2dx.
\tag{8}
$$

The right side is $O_N(\ell^{-1})$ for fixed-shape profiles. No condition on the source excitation number, no Fourier-grid identification, and no operator norm for a sharp cut are used. The bound follows from the finite CAR and is uniform as $a\to0$ at fixed positive physical lengths.

A common free scalar density subtraction cancels exactly from (8), because $T+2\ell=L_1+L_2$. In the free theory, the fixed-length environment has a finite subtracted ground energy. Its lower bound can be used before tracing it out, giving a target-energy upper bound with a finite collar cost. This is the expected fermionic joining estimate; the interacting gauge problem needs additional structure.

## Gauge boundary

For independent gauge backgrounds, (3) must include parallel transports aligning the two local color frames. In one spatial dimension those transports can align the links within each tree collar, so (8) remains the local kinetic primitive. Their derivatives change the electric energy and their endpoint products determine the new holonomies. Those operations cannot be inferred from the scalar partition of unity alone.

More fundamentally, tracing out a color-carrying environment does not automatically leave a vector or density supported in the target Gauss-law kernel. In the relative-holonomy construction the environment includes both its holonomy coordinate and the CAR complement (5). The representation to transfer is the genuine combined environment color action, not just the holonomy action or a separately smoothed charge. The [holonomy-sewing investigation](holonomy-sewing.md) specifies this remaining step.

This construction therefore supplies an ultraviolet-compatible, norm-one fermion channel with an exact kinetic bound. A physical gauge-theory joining proof still needs the global color cocycle, control of the genuine combined source Casimir, its screening/transfer, and the resulting electric form. None of those is replaced by (7) or (8).

## Fixed buffer length is sufficient

There is no need to demand exact addition of circumferences in a future variational theorem. Suppose a fixed buffer length $b>0$ and constant $C$ give

$$
E_k(L_1+L_2+b)\leq E_k(L_1)+E_k(L_2)+C
\tag{9}
$$

for all sufficiently large lengths in one common local scalar convention. Put $F_k(t)=E_k(t-b)+C$. Then (9) is ordinary subadditivity of $F_k$ for sufficiently large arguments. Local boundedness, a linear lower bound, and the real-length Fekete argument imply existence of $\lim_{L\to\infty}E_k(L)/L$. Taking the difference with sector zero gives the required thermodynamic limit.

Thus one may append a fresh physical buffer to prepare a screening multiplet instead of forcing its insertion into the original occupied region. The overlap sewing above can then be applied with a further fixed adjustment of lengths. Equation (9) remains a target for the full gauge Hamiltonian, not an established consequence of the free CAR construction.
