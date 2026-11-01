# Cocycle cancellation and the electric center

Status: exact algebraic cancellation of the endpoint path cocycle after stabilization, together with an exact center-blindness statement for adjoint bridge surgery. The stabilized center retains the cup's winding character. Identification with the canonical two-cut electric algebra, and the energy-controlled physical realization of the stabilized coordinate, are not proved here.

Follow-up: [interval-gauge.md](interval-gauge.md) and [endpoint-descent.md](endpoint-descent.md) complete the separate output-group route described near the end of this note. Their canonical center identity uses the actual retained-core normalizer and connection transformation, while the source moment uses the genuine output group. They do not identify the abstract stabilized coordinate in this note with a physical bridge, and the center-blindness limitation of adjoint-only mixing remains unchanged.

## The endpoint cocycle

Write $G=\mathrm{SU}(N)$. The based-path extension in [source-bundle.md](source-bundle.md) gives a cocycle action after choosing local path sections $s(g)$:

$$
\alpha_g\alpha_h=\operatorname{Ad}u(g,h)\,\alpha_{gh},
\qquad
\alpha_g(u(h,k))u(g,hk)=u(g,h)u(gh,k).
\tag{1}
$$

Here $\alpha_g$ is the pointwise adjoint gauge automorphism on the punctured matter algebra, and $u(g,h)$ is the bounded vector-current implementation of

$$
c(g,h)=s(g)s(h)s(gh)^{-1}\in\Omega G.
\tag{2}
$$

The loop in (2) is supported in the chosen interpolation collar if the path sections are constant near their endpoints. The vector current levels cancel, so the implementers obey the exact group relations rather than an additional affine central extension. Formula (1) can be read in a gauge-unitary algebra containing these local current implementers. For measurable path sections it is a measurable cocycle action; no globally smooth path section of $PG\to G$ is assumed.

For two independent endpoints one may replace $G$ throughout by $G_-\times G_+$. The diagonal subgroup has the actual constant gauge action already available. The relative endpoint variable gives the form displayed below.

## One-coordinate algebraic cancellation

Let $\lambda_g$ be left translation on $L^2(G)$,

$$
(\lambda_g f)(t)=f(g^{-1}t).
$$

Stabilize the matter algebra by the compact operators on this group-coordinate space. Define the unitary multiplication operator

$$
v_g(t)=u(g,g^{-1}t)^*,
\tag{3}
$$

and the automorphism

$$
\beta_g
=\operatorname{Ad}v_g\circ
(\alpha_g\otimes\operatorname{Ad}\lambda_g).
\tag{4}
$$

The operator-valued cocycle cancels exactly. Indeed, with $k=h^{-1}g^{-1}t$, equation (1) gives

$$
\begin{split}
&v_g(t)\alpha_g(v_h(g^{-1}t))u(g,h)v_{gh}(t)^*\\
&\quad=
u(g,hk)^*\alpha_g(u(h,k)^*)u(g,h)u(gh,k)
=I.
\end{split}
\tag{5}
$$

Consequently

$$
\boxed{\qquad \beta_g\beta_h=\beta_{gh}. \qquad}
\tag{6}
$$

This is the explicit stabilization underlying the Packer–Raeburn trick. For the general measurable formulation see [Exel, *Continuous Fell bundles associated to measurable twisted actions*, §2](https://www.mtm.ufsc.br/~exel/papers/Continuous-Fell-bundles-associated-to-measurable-twisted-actions.pdf); the corresponding strictification for continuous weak actions is [Buss–Meyer–Zhu, Proposition 5.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2E09FDAC714DF82C882457FADABB7F8E/S0013091512000259a.pdf/higher_category_approach_to_twisted_actions_on_c_algebras.pdf). Equation (5) is the algebraic proof used here. Applying an abstract continuity theorem still requires the chosen source algebra and its topology to satisfy that theorem's hypotheses.

The additional coordinate is essential in (3): the argument $g^{-1}t$ changes under the next group action and supplies precisely the missing cocycle factor. Merely multiplying a putative endpoint implementer by a constant source unitary would not perform this cancellation.

## The stabilized center and the cup

For $z\in Z(G)$ the path $s(z)$ closes as a PSU(N) loop. The calibrated local winding normalizer $W_z$ implements its action:

$$
\alpha_z=\operatorname{Ad}W_z.
\tag{7}
$$

Choose the same calibration as the actual input winding construction. Since the vector action has no affine anomaly, path multiplication gives

$$
W_zW_w=u(z,w)W_{zw}.
\tag{8}
$$

In the stabilized algebra define

$$
D_z=v_z(W_z\otimes\lambda_z).
\tag{9}
$$

Equations (5) and (8) imply

$$
\boxed{\qquad
\beta_z=\operatorname{Ad}D_z,
\qquad D_zD_w=D_{zw}.
\qquad}
\tag{10}
$$

In particular the generator satisfies $D_z^N=I$. This is a genuine center representation, although its identification with ordinary electric translation remains a separate issue.

Let $V$ be one of the source cups, with winding charge $q$. The input and source based-loop representations obey

$$
u_{\mathrm s}(g,h)V=Vu_{\mathrm i}(g,h),
\qquad
W_{\mathrm s,z}V=\zeta^qVW_{\mathrm i,z},
\qquad \zeta=e^{2\pi i/N}.
\tag{11}
$$

The first relation holds because the cup intertwines the complete vector current representation. Applying (3), (9), and (11) yields

$$
\boxed{\qquad
D_{\mathrm s,z}(V\otimes I)
=\zeta^q(V\otimes I)D_{\mathrm i,z}.
\qquad}
\tag{12}
$$

Thus algebraic cocycle cancellation need not erase the known winding charge. The same statement holds for the relative center of the two-endpoint group, while the diagonal constant vector center remains trivial.

## Why this is not yet an electric endpoint theorem

Equation (6) is an action on a stabilized algebra. A genuine compact-group unitary representation implementing that action on a chosen source Hilbert space is additional representation data. A regular covariant representation always supplies group unitaries after enlargement, but their central restriction need not equal the specifically calibrated $D_z$.

More precisely, if $(\pi,U)$ is a covariant representation of the honest action $\beta$, then

$$
C_z=\pi(D_z)^*U_z
\tag{13}
$$

commutes with $\pi$ of the stabilized algebra. The covariance equation determines the central action only up to this commutant unitary. Proving $C_z=I$ on the physical source subspace, or identifying the corresponding nontrivial boundary representation, is part of electric calibration. It cannot be inferred from $\operatorname{Ad}U_z=\operatorname{Ad}\pi(D_z)$.

There is also a geometric issue. In the formula above, $t$ is an abstract stabilization coordinate. To use it as an existing gauge bridge one must identify its multiplication algebra, Haar measure, left/right electric generators, and the gauge-coordinate action on the retained source fields with those of the canonical two-cut construction. The scalar center in (12) must then agree with the stipulated Peter–Weyl N-ality, including $s_N$. No such identification is claimed from Morita equivalence or stabilization alone.

Finally, a merely measurable path section need not have finite electric derivative. The exact cancellation (5) does not supply a Casimir moment or a form-domain bound for a candidate cup wavefunction. Smooth local charts and their transition factors must be retained in an energy argument.

## The actual adjoint bridge is center blind

The smooth doubled-CAR surgery considered in [source-reclosure.md](source-reclosure.md) uses the matrix

$$
O_Z(x)=
\begin{pmatrix}
c(x)I&s(x)\operatorname{Ad}Z\\
-s(x)\operatorname{Ad}Z^{-1}&c(x)I
\end{pmatrix},
\qquad c^2+s^2=1.
\tag{14}
$$

For every $z\in Z(G)$,

$$
O_{zZ}(x)=O_Z(x).
\tag{15}
$$

This is not only a one-particle statement. Let $W_I$ implement the reference rotation and let $U_{\mathrm s}(Z)$ be the available constant vector SU(N) action on the first copy. Its central action is trivial. The canonical relative implementation can be chosen as

$$
W_Z=U_{\mathrm s}(Z)W_IU_{\mathrm s}(Z)^*,
\tag{16}
$$

which has one-particle action (14). Therefore $W_{zZ}=W_Z$ exactly. On $L^2(G_Z)\otimes\mathcal H_{\mathrm{matter}}$, multiplication by $W_Z$ commutes with regular center translation in $Z$.

Conjugating the bridge's left and right electric representations by this unitary gives genuine endpoint group representations and the useful mixed-current generator terms. Their central characters, however, are unchanged:

$$
\mathcal W\,\lambda_z\,\mathcal W^*=\lambda_z,
\qquad
(\mathcal W\Psi)(Z)=W_Z\Psi(Z).
\tag{17}
$$

The same conclusion holds for the center-neutral compact matter action constructed in [endpoint-moment.md](endpoint-moment.md). Consequently this actual smooth adjoint surgery can preserve an already established electric-sector label, but cannot by itself identify the cup's winding charge with that label. This is an all-rank limitation of the proposed bridge, rather than a counterexample to the research proposition.

There is a concrete way to supply the missing information without asking adjoint mixing to carry charge. Suppose a two-anchor pullback has coordinates

$$
A=UX,\qquad B=VX^{-1},\qquad Z=X.
\tag{17a}
$$

The genuine endpoint action obtained from the source circles' constant gauge actions is

$$
U\mapsto g_AUg_A^{-1},\quad
V\mapsto g_BVg_B^{-1},\quad
X\mapsto g_AXg_B^{-1}.
\tag{17b}
$$

It induces $A\mapsto g_AAg_B^{-1}$ and $B\mapsto g_BBg_A^{-1}$ exactly. Thus the two-endpoint multiplication law need not be obtained by descending a path-group representation.

For center calibration, however, (17b) must be supplemented by the full one-form operation. A sufficient exact test is to place a calibrated winding normalizer in a long core retained by the matter map, use the same local algebra element for source and target, and prove that the retained gauge-connection map intertwines the corresponding PSU(N) transformation. In compatible local charts the test reads

$$
C_{\mathrm s}=M_{\mathrm s}\,T_z^U,\qquad
C_{\mathrm t}=M_{\mathrm t}\,T_z^A,
\qquad
S(zU,V,X)M_{\mathrm s}
=M_{\mathrm t}S(U,V,X).
\tag{17c}
$$

Here $S$ is the actual surgery map, including its source and target transition frames. The base identity follows from (17a). If the exact full local normalizer is preserved and the remaining coefficients are center blind, the last identity proves $C_{\mathrm t}S=SC_{\mathrm s}$, with its scalar fixed. Equality of the adjoint actions on local fields is weaker: it permits an extra commutant character. Likewise, dropping holonomy-dependent transition factors when writing $M_{\mathrm s}$ or $M_{\mathrm t}$ would make (17c) an assumption. An intrinsic construction preserving the source connection and CAR throughout the normalizer's retained support is a suitable way to prove it.

## A center-sensitive carrier and its required source

A finite representation $\lambda$ of N-ality $q$ supplies a center-sensitive Wilson multiplier

$$
(\mathcal W_\lambda\Psi)(Z)=D_\lambda(Z)\Psi(Z),
\qquad
D_\lambda(zZ)=\zeta^qD_\lambda(Z).
\tag{18}
$$

It transports a genuine endpoint color representation. With the action

$$
(T(g_-,g_+)\Psi)(Z)=\Psi(g_-^{-1}Zg_+),
$$

define

$$
U_{\mathrm{in}}(g_-,g_+)=D_\lambda(g_+)T(g_-,g_+),
\qquad
U_{\mathrm{out}}(g_-,g_+)=D_\lambda(g_-)T(g_-,g_+).
$$

Then direct matrix multiplication gives

$$
\mathcal W_\lambda U_{\mathrm{in}}
=U_{\mathrm{out}}\mathcal W_\lambda.
\tag{19}
$$

This is the finite-representation version of the exact transport in the preceding unit's [source-index-energy.md](../../adjoint-qcd2-sine-law-2/work/source-index-energy.md). Its derivative cost contains the actual Casimir $C_2(\lambda)$, not the statistical dimension of a cup.

Equation (18) cannot simply be inserted and its color factor discarded. It changes which endpoint carries $\lambda$; adjoint local matter cannot absorb a nonzero N-ality representation at an isolated endpoint. A valid closed physical construction must pair these sources with the actual charged endpoint structure of the induced source, or exhibit the complete gauge-invariant contraction and its normalization. Otherwise a center-sensitive auxiliary carrier merely relocates the missing physical datum.

The algebraic advance is therefore (5), (10), and (12): an explicit operator-cocycle cancellation retaining the winding charge. The remaining construction is to realize this cancellation on the canonical two-cut gauge coordinates with the correctly charged endpoint representation and controlled electric moment. The center-blindness identity (17) specifies why neutral adjoint surgery alone cannot complete that task.
