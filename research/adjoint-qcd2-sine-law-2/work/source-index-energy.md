# Statistical index and physical endpoint energy

Date: 2026-10-30. Status: exact distinctions and compact-group counterexamples relevant to the SU(4) source reclosure in [general-cup.md](general-cup.md). Finite statistical dimension supplies a finite-index bimodule and bounded normalized cups. It does not bound the ordinary dimension, compact-group Casimir, or energy moment of a physical endpoint space. The examples below do not refute the particular canonical cup; they show which conclusions cannot be extracted from its numerical index alone.

## What a split inclusion supplies

For a split inclusion $\mathcal A(I_1)\subset\mathcal A(I_2)$, with a nonzero collar between the intervals, one has an intermediate type-I factor. In a spatial realization it gives

$$
\mathcal H\simeq\mathcal H_{\mathrm{core}}\otimes\mathcal H_{\mathrm{comp}},
\qquad
\mathcal A(I_1)\subset B(\mathcal H_{\mathrm{core}})\otimes I,
\qquad
\mathcal A(I_2)'\subset I\otimes B(\mathcal H_{\mathrm{comp}}).
\tag{1}
$$

Neither factor is asserted finite dimensional. A canonical intermediate factor can be selected when a standard split inclusion and its cyclic separating reference vector have been specified; its construction depends on that standard data. See [Longo, *Lectures on Conformal Nets*, §7.1, especially Lemma 7.1.2 and Theorem 7.1.12](https://www.mat.uniroma2.it/~longo/Lecture-Notes_files/LN-Part2.pdf). The conclusion is a spatial tensor decomposition, not a finite-dimensional defect complement.

Even finite statistical dimension does not change this distinction. For ordinary irreducible finite-statistics representations of a split conformal net, [Carpi–Conti–Hillier–Weiner, Theorem 2.11](https://arxiv.org/abs/1202.2543) identifies the represented universal algebra with $B(\mathcal H_\pi)$; the relevant factors are type $I_\infty$. This theorem is an illustration for its stated ordinary representations, not an asserted extension of a punctured soliton to an ordinary circle representation.

There is a conditional compact-group factorization lemma. Suppose an actual strongly continuous action of $G=\mathrm{SU}(4)\times\mathrm{SU}(4)$ has already been constructed and preserves the type-I factor in (1). Its restriction to that factor has projective unitary implementers on $\mathcal H_{\mathrm{core}}$. Since $G$ is simply connected and semisimple, their projective phase can be removed; the residual implementer lies in the commutant. Thus one can write

$$
U(g)=U_{\mathrm{core}}(g)\otimes U_{\mathrm{comp}}(g).
\tag{2}
$$

Equation (2) does not bound the compact representations occurring in $\mathcal H_{\mathrm{comp}}$. Moreover, ordinary splitting does not by itself construct the independent endpoint group action or an invariant type-I factor for it. Those are additional equivariance data. A finite-dimensional relative commutant or space of Q-system intertwiners is not automatically this physical endpoint representation.

## An exact compact-equivariant index-one transport

Take $G=\mathrm{SU}(4)$ and an actual irreducible representation $R$. On

$$
\mathcal H_R=L^2(G,dU)\otimes V_R
$$

define the Wilson multiplication unitary

$$
(W_R\Psi)(U)=D_R(U)\Psi(U).
\tag{3}
$$

Let

$$
(T(g_A,g_B)\Psi)(U)=\Psi(g_A^{-1}Ug_B).
$$

The following are genuine compact endpoint actions:

$$
U_{\mathrm{in}}(g_A,g_B)=D_R(g_B)T(g_A,g_B),
\qquad
U_{\mathrm{out}}(g_A,g_B)=D_R(g_A)T(g_A,g_B).
$$

Direct matrix multiplication gives

$$
\boxed{\quad W_RU_{\mathrm{in}}(g_A,g_B)
=U_{\mathrm{out}}(g_A,g_B)W_R.\quad}
\tag{4}
$$

Thus (3) transports a genuine color representation between the two endpoints. It can be attached to conjugate external core factors and then intertwines the full Gauss-invariant subspaces as well. This is an open-link gauge construction, not an arbitrary matrix with a declared color label.

Conjugation by $W_R$ is an inner automorphism and has statistical dimension and Jones index one. Tensoring a matter factor on which it is the identity does not change that fact, and it leaves every matter current in the protected core unchanged. Yet for the normalized constant-link input $\Psi_0(U)=v$, with $\|v\|=1$,

$$
\sum_A\|L^AW_R\Psi_0\|^2=C_2(R),
\qquad
\sum_A\|L^A\Psi_0\|^2=0.
$$

If the link represents a fixed physical interval of length $\ell$, the exact electric energy increase is

$$
\boxed{\quad \Delta E_E=\frac{g^2\ell}{2}C_2(R).\quad}
\tag{5}
$$

Choose $R_q$ with highest weight $q\theta=(q,0,q)$, where $\theta$ is the highest root. All these representations have N-ality zero, while

$$
C_2(R_q)=q(q+3)\longrightarrow\infty.
\tag{6}
$$

Hence compact equivariance, center neutrality, fixed localization length, and index one still give no index-only endpoint energy bound.

There is also an infinite-moment version on untruncated gauge spaces. Replace $D_R$ by the regular representation on an additional $L^2(G)$ variable. Equation (3) becomes an exact Haar coordinate-change unitary on $L^2(G\times G)$ and still induces an inner automorphism. Let $\phi_q$ be orthonormal Peter–Weyl vectors belonging to $R_q$, and take

$$
\eta=Z^{-1/2}\sum_{q\geq1}q^{-3/2}\phi_q,
\qquad Z=\sum_{q\geq1}q^{-3}.
$$

This is a normal, normalized, center-neutral source vector, but

$$
\langle\eta,C_2\eta\rangle
=Z^{-1}\sum_{q\geq1}\frac{q(q+3)}{q^3}=\infty.
\tag{7}
$$

The unitary image of the constant-link state then fails the electric form-domain condition. Equations (3)–(7) concern possible physical endpoint extensions or amplifications. They do not claim that the minimal matter Stinespring dilation of the particular SU(4) map contains this freely appended factor. Their point is that minimality and index of a matter cup cannot replace a construction of its gauged endpoint representation and its state-dependent Casimir moment.

## A finite affine label does not cut off color

The issue already occurs without adding an arbitrary gauge amplification. The vacuum representation of the SU(4)$_4$ current net has statistical dimension one. Nevertheless its compact zero-mode SU(4) representation contains irreducibles of arbitrarily large Casimir.

Indeed, the affine-Weyl translated vacuum extremal weight has finite weight and affine grade

$$
\mu_q=4q\theta,\qquad n_q=4q^2.
\tag{8}
$$

The finite weight is dominant, so its extremal vector is a highest-weight vector for the compact zero-mode algebra. The resulting irreducible has

$$
C_2(\mu_q)=16q^2+12q\longrightarrow\infty.
\tag{9}
$$

These are ordinary integrable-module descendants, not new affine primary labels. The same phenomenon can be seen in the Ramond module used in this unit: distinct highest-root fermion creators at modes $1,\ldots,q$ give compact highest weight $\rho+q\theta$ at grade $q(q+1)/2$, with Casimir $15/2+6q+q^2$; see [bulk-gap.md](bulk-gap.md).

Thus a finite list of integrable current modules, even a single vacuum module, does not bound the compact source Casimir on the whole retained tube Hilbert space. A primary label is not a restriction to the primary's grade-zero space.

## Two sufficient additional estimates

If a physical endpoint space is actually proved to lie in a direct sum of **grade-zero** SU(4)$_4$ primary spaces, there is a simple bound. Their finite Dynkin labels satisfy $a_1+a_2+a_3\leq4$. Convexity of

$$
C_2(\lambda)=\frac12(\lambda,\lambda+2\rho)
$$

on that alcove puts its maximum at a vertex. The values at $4\omega_1,4\omega_2,4\omega_3$ are $12,16,12$. Therefore

$$
C_2\leq16I
\tag{10}
$$

on the stated primary-only endpoint space. A tensor product of two such factors has total diagonal Casimir at most $64I$ by $(Q_1+Q_2)^2\leq2Q_1^2+2Q_2^2$. This is a useful bound only after the primary-only constraint has been established and shown invariant under the source dynamics.

More generally, Sugawara positivity in the input normalization $\operatorname{tr}(T^AT^B)=\tfrac12\delta^{AB}$ gives

$$
C_2(J_0)\leq(k+h^\vee)L_0=8L_0
\tag{11}
$$

on any unitary SU(4)$_4$ module. Thus an actual identification of the endpoint generator with this $J_0$, together with a uniform conformal-energy moment on the short source complement, would supply the required Casimir moment even when descendants are retained. Finite statistical dimension gives neither of these two additional inputs.

The SU(4) reclosure can therefore use a controlled finite representation, a controlled first Casimir moment, or a suitable local conformal-energy estimate after identifying its true endpoint action. Split factorization and the numerical index alone provide none of those bounds. They also do not establish the physical cup's two-Hamiltonian orbit regularity. These remain concrete properties to prove for the particular source constructed in general-cup.md.
