# Center projection with retained fermion boundary data

Date: 2026-10-29. Status: an exact finite-regulator representation constraint, a boundary-positivity obstruction, and a heat-kernel bridge example. These identify what a physical-block center argument must retain. They do not establish a continuum center-refresh minorization or a positive string tension.

## Full-representation block identity

Let $D$ be a finite simply connected two-dimensional lattice disk with connected dual graph. Give each plaquette the normalized SU($N$) heat-kernel weight

$$
K_{t_p}(U_p)=\sum_{r\in\widehat G}d_r e^{-t_p C_2(r)}\chi_r(U_p),\qquad t_p>0.
\tag{1}
$$

All irreducible representations are retained. Let $\mathsf F_D(U;\eta)$ be the fermion block tensor with its boundary fermion indices and exterior data $\eta$ left uncontracted. At finite fermion cutoff, each component is bounded and is invariant under multiplying any interior fundamental link by a center element. This follows directly from adjoint link dependence. Equivalently, its linkwise Peter–Weyl support contains only N-ality-zero representations.

The retained boundary module here must be the center-neutral adjoint Grassmann tensor space or the canonical paired Fock space $\Lambda(\mathrm{Adj}_{\mathbb C})$. No untracked spin-lift phase is appended to it. If a separately charged boundary source is introduced, its N-ality must instead be included explicitly in the following conservation rule.

Twist one plaquette $p_*$ by $z^b$, with $z=e^{2\pi i/N}I$, and define the block tensor

$$
\mathsf B_D^{(b)}(U_\partial;\eta)
=\int dU_{\mathrm{int}}\,
K_{t_{p_*}}(z^bU_{p_*})
\prod_{p\ne p_*}K_{t_p}(U_p)\,
\mathsf F_D(U;\eta).
$$

Its center Fourier component is exactly

$$
\mathsf B_{D,k}
=\frac1N\sum_{b=0}^{N-1}e^{-2\pi ibk/N}\mathsf B_D^{(b)}.
\tag{2}
$$

The projection first replaces the chosen plaquette kernel by

$$
K_{t}^{[k]}(U)
:=\frac1N\sum_b e^{-2\pi ibk/N}K_t(z^bU)
=\sum_{r:\,p(r)=k}d_r e^{-tC_2(r)}\chi_r(U).
\tag{3}
$$

Now expand all other heat kernels. For an interior edge separating plaquettes $p,q$, invariance of Haar measure under $U_e\mapsto zU_e$, together with the center neutrality of $\mathsf F_D$, forces

$$
p(r_p)-p(r_q)=0\pmod N
\tag{4}
$$

whenever that character-network term survives the edge integral. Connectedness of the dual graph propagates (4) to every plaquette. Hence

$$
\boxed{\quad
\mathsf B_{D,k}
=\sum_{\substack{\{r_p\}\,:
\ p(r_p)=k\ \mathrm{for\ every}\ p}}
\left(\prod_p d_{r_p}e^{-t_pC_2(r_p)}\right)
\mathsf A_D(\{r_p\};U_\partial,\eta).
\quad}
\tag{5}
$$

The tensor $\mathsf A_D$ is the full Haar-contracted gauge/fermion network. The argument is componentwise in the retained boundary fermion space and therefore does not trace away its state. Absolute convergence of the heat-kernel series at each $t_p>0$ and boundedness of the finite fermion tensor justify the expansion and integration.

Equation (5) is the useful exact statement: a center projection chooses one N-ality throughout a connected block. It does **not** force the plaquette representations themselves to coincide. Adjoint insertions can couple $r_q$ to representations occurring in $r_p\otimes\mathrm{Adj}^{\otimes s}$, preserving N-ality while changing the Casimir and multiplicity. Fermionic contractions can also give signed or complex boundary matrix elements.

In pure Yang–Mills theory, ordinary character orthogonality forces the same representation through the disk. This stronger fact collapses (5) to the single heat kernel $K_T(U_\partial)$, with $T=\sum_pt_p$. With fermions, N-ality conservation alone does not yield that semigroup collapse or a positive scalar transfer kernel.

## Positive closed trace is weaker than boundary positivity

A small finite Gaussian example isolates the distinction. Take the retained fermion Fock space

$$
\mathcal F=\Lambda(\mathbb C^3)
$$

carrying the complexified SU(2) adjoint representation. For $0<x<1$, let

$$
\mathsf B(g)=\Gamma(\operatorname{Ad}g)\,x^{\mathcal N}.
\tag{6}
$$

This is an ordinary finite Gaussian boundary operator; $x=e^{-\beta m}$ after a choice of particle/hole and vacuum-energy convention. Its closed trace is

$$
\operatorname{Tr}_{\mathcal F}\mathsf B(g)
=\det(1+x\operatorname{Ad}g)>0.
\tag{7}
$$

Indeed, the adjoint rotation has eigenvalues $1,e^{i\theta},e^{-i\theta}$, so (7) is $(1+x)(1+2x\cos\theta+x^2)$.

Choose $g=\operatorname{diag}(i,-i)$, whose adjoint action is a rotation by $\pi$. Then

$$
\operatorname{Tr}\mathsf B(g)=(1+x)(1-x)^2>0,
$$

but two one-particle states have boundary amplitude $-x$. Thus $\mathsf B(g)$ is not a positive operator. For a generic rotation angle it is not even self-adjoint. A positive boundary density matrix supported on one of those negative one-particle states has $\operatorname{Tr}(\rho\mathsf B(g))<0$.

This is a counterexample to the inference from a positive closed Gaussian trace to a positive operator-valued conditional weight after fermion boundary states are retained. It is not claimed to be an exact isolated physical Gauss block of the target one-Majorana regulator. A gauge projection can remove some offending states in a particular example; proving the relevant positivity after the actual boundary projection is precisely an additional task. Retained boundary color states are generally not independent local singlets, so tracing or projecting them away cannot be assumed to preserve the desired block composition.

The same caution applies to a positive full Pfaffian. Positivity of the fully contracted scalar does not establish entrywise positivity, positivity on arbitrary fermion boundary states, or a completely positive spatial transfer map.

## A center-blind bridge factor need not have a center-blind average

There is also an explicit obstruction to dropping the fermion bridge expectation after the pure-gauge heat kernel has been factored out.

Use SU(2), with $C_j=j(j+1)$ and $d_j=2j+1$. Consider a heat-kernel Brownian bridge from $1$ to $z\in\{1,-1\}$ in total heat time $T$, and let $g$ be its midpoint. Define

$$
M_z(T)=\mathbb E_{1\to z}^{T}\bigl[\chi_1(g)\bigr],
$$

where $\chi_1$ is the adjoint character. The exact bridge disintegration gives

$$
M_z(T)=
\frac{\displaystyle\int_GK_{T/2}(g)K_{T/2}(g^{-1}z)\chi_1(g)\,dg}
{K_T(z)}.
\tag{8}
$$

The character is center blind, $\chi_1(-g)=\chi_1(g)$. Nevertheless, expanding the numerator yields

$$
\int_GK_{T/2}(g)K_{T/2}(g^{-1}z)\chi_1(g)dg
=\sum_{j,l}d_jd_l
 e^{-T[C_j+C_l]/2}z^{2l}N_{j,1}^{\,l}.
\tag{9}
$$

The full SU(2) fusion rule is used here, without a representation cutoff. Its lowest terms are $j=l=1/2$, and $(j,l)=(0,1),(1,0)$. Consequently, as $T\to\infty$,

$$
M_{\pm1}(T)
=\pm4e^{-3T/4}+6e^{-T}+O(e^{-3T/2}).
\tag{10}
$$

In particular the two averages are unequal for all sufficiently large $T$.

This example can use a strictly positive Gaussian adjoint trace instead of a signed character. The function from (7) is

$$
W_x(g)=\det(1+x\operatorname{Ad}g)
=(1+x)\bigl(1-x+x^2+x\chi_1(g)\bigr)>0.
\tag{11}
$$

It is center blind, but its two bridge averages differ by $x(1+x)[M_1(T)-M_{-1}(T)]$. Thus even a positive, center-blind adjoint Gaussian trace does not have the same conditional average in different center bridge classes. This is again an explicit logical example, not an identification of $W_x$ with the full determinant of the target lattice model.

The distinction is geometric. Projecting the endpoint to $G/Z_N$ identifies $1$ and $z$, but bridges to the different lifts belong to different winding classes in the quotient. A center-blind path functional can distinguish those classes through its interior adjoint variables.

## A finite-cutoff conditional bound and its scale

There is a weak finite-cutoff estimate that retains the closed Pfaffian and resamples all interior gauge variables. It explains why compactness at fixed cutoff is insufficient for the physical-block goal.

Suppose the chosen finite Euclidean fermion matrices satisfy the two-sided accretivity estimate $\|D_U^{-1}\|\leq m^{-1}$ for every gauge field being compared, with the same positive Pfaffian orientation. If two interior configurations change the matrix by $V$, with $\operatorname{rank}V\leq r$ and $\|V\|\leq v$, then

$$
\left|\log\frac{\operatorname{Pf}(CD_{U'})}{\operatorname{Pf}(CD_U)}\right|
\leq\frac r2\log(1+v/m).
\tag{12}
$$

For the upper bound, apply the determinant lemma to $D_{U'}D_U^{-1}=1+VD_U^{-1}$; only $r$ eigenvalues differ from one, each having modulus at most $1+v/m$. Reverse the two backgrounds for the lower bound. The Majorana square root gives the factor $1/2$.

The estimate is conditional on the indicated finite-matrix accretivity and its relation to the canonical regulator; it is not an assertion that every temporal discretization has those properties. In the Wilson comparison where it applies, $r$ grows with the number of sites in the resampled block and $v$ is of order the inverse mesh spacing.

Let $F(U;\eta)>0$ denote the complete closed fermion factor with exterior gauge data fixed. If its oscillation over the block is bounded by $B_a$ as in (12), pure-gauge disk integration gives

$$
F_{\min}K_T(zU_\partial)
\leq Z_D(z;\eta)
\leq F_{\max}K_T(zU_\partial),
\qquad F_{\max}/F_{\min}\leq e^{B_a}.
$$

Hence

$$
p_D(z\mid\eta)
\geq e^{-B_a}
\frac{K_T(zU_\partial)}{\sum_{z'}K_T(z'U_\partial)}.
\tag{13}
$$

At fixed positive physical heat time $T$, the pure-gauge factor has a positive compactness minimum. However the direct bound (12) has $B_a$ diverging with the block's ultraviolet degree count, so the resulting minorization can vanish in the continuum limit. This does not establish a positive physical-scale refresh probability.

Moreover (13) is a one-block conditional statement with the full fermion trace already taken. It does not establish conditional independence between several resampled blocks. The correlation obstruction in [vortex-source.md](vortex-source.md), equations (5)–(6), still applies.

## Consequence

The exact surviving structure is (5), together with the heat-kernel bridge disintegration illustrated by (8). Boundary fermion states or the exterior Schur complement must remain in the bridge factor. The positive closed Pfaffian does not make that factor a positive boundary transfer kernel, and adjoint center blindness does not make its bridge averages independent of the endpoint lift.

A continuum result therefore needs an additional estimate on those bridge factors—such as suitable annealed positive and inverse moments—or a genuinely constructed positive/completely-positive boundary transfer with a uniform center-refresh component. None of the finite identities above supplies that estimate or proves strict confinement.
