# Noncompact gauge measure and the Majorana coefficient

Date: 2026-10-30. Status: the local continuum coefficient is fixed: the gauge-orbit Jacobian contributes $2N S(H)$ and one massless adjoint Majorana Pfaffian contributes $N S(H)$. Their product has coefficient $3N$. In the convention below $S(H)$ is real and nonpositive. These are local determinant identities, with the stated normalization and domain qualifications; they do not identify the complete finite-cylinder measure or prove a physical gap.

## Convention and primary source

Take anti-Hermitian gauge potentials $A_i=-it^aA_i^a$, with $\operatorname{tr}_f(t^at^b)=\delta^{ab}/2$, and use

$$
z=x_1-ix_2,\qquad \partial=\tfrac12(\partial_1+i\partial_2),\qquad
A=\tfrac12(A_1+iA_2)=-\partial M M^{-1},\qquad
\bar A=M^{\dagger-1}\bar\partial M^\dagger.
$$

Here $M\in SL(N,\mathbb C)$ and $H=M^\dagger M\in SL(N,\mathbb C)/SU(N)$. The action convention is

$$
S(H)=\frac1{2\pi}\int\operatorname{tr}_f(\partial H\,\bar\partial H^{-1})
+\frac{i}{12\pi}\int_B\operatorname{tr}_f(H^{-1}dH)^3.
\tag{1}
$$

Karabali and Nair give this parametrization in Eq. (2.4), the gauge-orbit Jacobian in Eqs. (3.6)–(3.7), and the resulting measure in Eq. (3.11) of [*A gauge-invariant Hamiltonian analysis for non-Abelian gauge theories in (2+1) dimensions*](https://arxiv.org/pdf/hep-th/9510157). The Jacobian calculation concerns a two-dimensional space of gauge potentials, so its change-of-variables identity applies equally when those two coordinates are Euclidean spacetime. It does not import that paper's three-dimensional Hamiltonian or spectral conclusions.

In a plane chart with asymptotic conditions fixing the antiholomorphic ambiguity, and with gauge-invariant relative-determinant normalization,

$$
\frac{DA}{\operatorname{vol}\mathcal G}
=C_{\mathrm{orb}}\,d\mu(H)\,
\exp\{2c_A S(H)\},\qquad c_A=N.
\tag{2}
$$

The determinant behind (2) acts in the adjoint representation. The source retains an $H$-independent determinant/area factor when removing the free constant mode. Such factors can be suppressed in a normalized fixed-geometry local calculation; this does not authorize suppressing holonomy dependence or variable zero-mode Gram matrices on a compact surface.

## The actual two-dimensional fermion determinant

A direct primary-source check of the fermionic sign is Eq. (41) of Karabali, Kim and Nair, [*Gauge invariant variables and the Yang-Mills-Chern-Simons theory*](https://arxiv.org/pdf/hep-th/9907078): the authors identify $\exp S(H)$ with the functional integral of one **two-dimensional fundamental Dirac fermion**. Their Eq. (9) uses (1). This is an explicit two-dimensional determinant identity inside that paper, independently of the approximation used elsewhere to obtain its three-dimensional vacuum wavefunction.

The representation dependence follows from the invariant trace in the anomaly. Define $T(R)$ by $\operatorname{tr}_R(t^at^b)=T(R)\delta^{ab}$. Since $T(f)=1/2$,

$$
\frac{\det\mathscr D_R[A]}{\det\mathscr D_R[0]}
=\exp\{2T(R)S(H)\}.
\tag{3}
$$

Equation (3) is the normalized massless vector determinant on the same local, zero-mode-free plane branch. The determinant phase is fixed continuously from the free operator. No independent sign choice is made for its two chiral factors.

There is also an operator check. In a trivial spin frame the massless Dirac operator has off-diagonal blocks proportional to $D$ and $\bar D$, with $D^\dagger=-\bar D$. Its paired nonzero spectrum gives

$$
|\det\mathscr D_R|=\det(4D_R^\dagger D_R)
\tag{4}
$$

up to an $A$-independent normalization. Thus for adjoint Dirac fermions the same chiral product as in the orbit Jacobian appears, with the same local anomaly coefficient. On a compact surface the spinor and scalar domains need not coincide, which is one reason (4) cannot erase global factors.

For a real representation the Majorana integral is $\operatorname{Pf}(C\mathscr D_R)$, and its square is the Dirac determinant up to the fixed determinant of $C$. On a connected zero-free patch with Pfaffian orientation fixed at the reference operator,

$$
\frac{\operatorname{Pf}(C\mathscr D_{\mathrm{adj}}[A])}
{\operatorname{Pf}(C\mathscr D_{\mathrm{adj}}[0])}
=\exp\{c_A S(H)\}.
\tag{5}
$$

Consequently the local massless gauge-field weight for one adjoint Majorana is

$$
\boxed{\quad
d\nu_{\mathrm{loc}}(H)
\propto d\mu(H)\,
\exp\{-S_{\mathrm{YM}}[A(H)]+3N S(H)\}.
\quad}
\tag{6}
$$

The number $3N$ is the coefficient of this noncompact WZW functional in the local measure. It is not a new physical compact current-algebra level and is not a quantum shift to be added once more to a bosonized level.

## Cartan sign check

Let $T$ be a fixed Hermitian Cartan generator with $\operatorname{tr}_fT^2=1/2$, and take $M=e^{\phi T}$ with real smooth compactly supported $\phi$. Then

$$
H=e^{2\phi T},\qquad
A_1=-iT\,\partial_2\phi,\qquad
A_2=iT\,\partial_1\phi,
\qquad
S(H)=-\frac1{4\pi}\int|\nabla\phi|^2.
\tag{7}
$$

The representation decomposes into Abelian charges, whose squared sum is $\operatorname{tr}_RT^2=T(R)$. The massless Abelian determinant therefore gives

$$
\log\frac{\det\mathscr D_R[A]}{\det\mathscr D_R[0]}
=-\frac{T(R)}{2\pi}\int|\nabla\phi|^2
=2T(R)S(H).
\tag{8}
$$

The Abelian local determinant and its separation from harmonic and zero-mode factors are derived in Sachs and Wipf, [*Finite Temperature Schwinger Model*](https://arxiv.org/pdf/1005.1822), Eq. (2.7) and the zero-flux expression following Eq. (3.8). Their $\int\phi\Delta\phi$ is negative after integration by parts. For the adjoint, $T(\mathrm{adj})=N$, and taking the Majorana square root gives $-N\int|\nabla\phi|^2/(4\pi)=NS(H)$. The opposite sign would enhance this transverse Abelian field and fails this check.

## The full WZW action is nonpositive

The following all-rank calculation establishes more than the quadratic sign. For smooth positive Hermitian $H$, use its global Cholesky decomposition

$$
H=LdL^\dagger,\qquad
d=\operatorname{diag}(e^{\varphi_1},\ldots,e^{\varphi_N}),\qquad
\sum_i\varphi_i=0,
$$

where $L$ is lower unitriangular. With $\ell=L^{-1}\partial L$, the Polyakov–Wiegmann identity in the convention (1) is

$$
S(gh)=S(g)+S(h)-\frac1\pi\int
\operatorname{tr}_f(g^{-1}\partial g\,\bar\partial h\,h^{-1}).
\tag{9}
$$

It is Eq. (10) of the [Karabali–Kim–Nair paper](https://arxiv.org/pdf/hep-th/9907078). Strict triangularity makes $S(L)=S(L^\dagger)=0$ and removes the diagonal–triangular cross terms. Applying (9) twice yields

$$
\boxed{\quad
S(H)=-\frac1{2\pi}\int\sum_i\partial\varphi_i\,\bar\partial\varphi_i
-\frac1\pi\int\sum_{i>j}e^{\varphi_j-\varphi_i}|\ell_{ij}|^2
\leq0.
\quad}
\tag{10}
$$

Indeed, $\bar\partial L^\dagger(L^\dagger)^{-1}=\ell^\dagger$, and the second integrand is $\operatorname{tr}(d^{-1}\ell d\ell^\dagger)$. Equation (10) assumes a single smooth chart and boundary conditions for which the PW identity has no additional boundary contribution. The positive Hermitian target is contractible, so the extension can be chosen continuously from $H=I$. In this convention the noncompact Euclidean action is $-kS(H)\geq0$, and the weight is $e^{kS(H)}$. Nonnegativity of an action is not a Hessian lower bound or a Poincaré inequality for its complete measure.

## Why the three-dimensional fermion Jacobian does not change the answer

Agarwal and Nair, [*Supersymmetry and mass gap in 2+1 dimensions: A gauge invariant Hamiltonian analysis*](https://link.aps.org/accepted/10.1103/PhysRevD.85.085011), Eqs. (45)–(51), obtain $\exp[\pm c_AS(H)]$ for two possible choices of gauge-invariant **Hamiltonian fermion variables**. These are changes of fermion coordinates in a three-dimensional state-space measure. The transformed Hamiltonian and coherent-state factors change with that choice. The authors explicitly distinguish the intrinsically two-dimensional anomaly argument from the additional three-dimensional quantization issue immediately after Eq. (51).

Those two coordinate Jacobians are not two possible values of the fixed two-dimensional Pfaffian. For the latter, (3)–(5) and the Abelian check select the plus sign multiplying the convention (1).

## Global factor and the missing step

The coefficient in (6) does not remove the following data.

* **Holonomy and spin structure.** On a torus a flat commuting connection is locally pure gauge and admits unitary $M$, hence local $H=I$. Its fermion determinant still depends on both holonomies. For a weight $w$ and spin shifts $s_i\in\{0,1/2\}$, the squared Dirac eigenvalues are

    $$
    \lambda_{w,n}^2=
    \sum_{i=1}^2\left[\frac{2\pi(n_i+s_i)}{L_i}+w(a_i)\right]^2.
    \tag{11}
    $$

    Thus the local factor $e^{NS(I)}=1$ cannot be the complete determinant. The scalar orbit Jacobian has periodic scalar boundary conditions, while the Pfaffian uses the selected spin structure. Equation (11) is the elementary Fourier calculation in this background; Sachs–Wipf Eqs. (3.4)–(3.6) give the corresponding Abelian harmonic determinant explicitly.

* **Zero mode.** If the massless Dirac operator has a zero mode, its uninserted Pfaffian vanishes. Replacing it by a reduced Pfaffian changes the functional integral unless the missing Grassmann integrations are supplied by insertions. Under a nonunitary field transformation, reduced determinants can acquire the Gram determinant of transformed zero modes. The explicit Abelian factor $\det N/\det\widetilde N$ in Sachs–Wipf Eq. (2.7) demonstrates that such a factor can couple local fluctuations to global data; it is not necessarily a function of holonomy alone.

* **Pfaffian orientation and bundle.** Squaring determines the local magnitude and differential of the Pfaffian, not its global orientation or its continuation across zeros. Center-twisted bundle sectors and their relative phases must be retained when constructing a fixed electric-center projection. A local $H$ chart carries none of that projection information by itself. No new sign problem is asserted here; the point is that the local anomaly calculation does not determine these discrete factors.

* **Regulator.** Equations (2)–(6) use continuum gauge-invariant determinants with compatible normalizations. They are not identities at an arbitrary finite canonical spatial cutoff. Identifying their full global measure and inserted observables with the problem's specified canonical limit remains an additional construction.

For a compact surface, an adequate formula must retain patch or reference-connection data, the corresponding gauged WZW variation, harmonic determinants, zero-mode factors, and the prescribed Pfaffian orientation. It cannot simply replace every sector by a common $d\mu(H)e^{-S_{\mathrm{YM}}+3NS(H)}$. The local sign and coefficient are settled; the remaining dynamical step is a uniform coercive or correlation estimate for the completed measure and the physical observable, followed by the required canonical-limit identification. The local coefficient and (10) alone establish neither that estimate nor a nonzero small-mass string-tension coefficient.
