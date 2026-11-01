# Primary pairing on the ground support

Status: exact support and standard-form lemmas applied to the accepted Haar compression and current/source heat construction. The faithful physical state corner lies in the zero-energy subspace. Its canonical reflected form is strictly positive exactly on nonzero compressed operators. This does not establish that a physical primary has nonzero compression, or identify the actual thermodynamic chiral pairing with that canonical form. The source heat identity below locates the missing weight in a precise orthogonal ground projection. No positive bulk mass atom is proved.

## The faithful corner is already a ground corner

Use the physical inclusion and Haar expectation of [phase-module-index.md](phase-module-index.md). Let \(\Omega=\sigma E\) be a stationary ground state. The accepted complete lower bound implies equality of its state support in \(\mathfrak A^{**}\) with the support \(s\) of \(\sigma\) in \(\mathfrak B^{**}\). In the ground GNS representation write

\[
M=\pi_\Omega(\mathfrak A)'',\qquad r=\pi_\Omega(s),
\qquad U(t)=e^{itH},\qquad H\geq0,\quad H\Omega=0.
\tag{1}
\]

The support theorem supplies a faithful normal vector state on \(M_r=rMr\), together with the normal compressed Haar expectation. Stationarity makes \(U(t)\) commute with \(r\). Moreover \(\Omega\) is cyclic and separating for \(M_r\) on \(r\mathcal H\): cyclicity follows from \(rM\Omega=rMr\Omega\), while separation is precisely state faithfulness.

Let \(J_r\) be its modular conjugation. The state-preserving implementation on this standard form commutes with \(J_r\). Since \(J_r\) is antiunitary, its generator satisfies

\[
J_rH_rJ_r=-H_r,\qquad H_r=H|_{r\mathcal H}\geq0.
\]

Thus \(H_r=0\), and, with \(P_0=\mathbf1_{\{0\}}(H)\),

\[
\boxed{\qquad r\leq P_0,\qquad
\alpha_t(a)=a\quad(a\in M_r).\qquad}
\tag{2}
\]

This proves triviality of the compressed dynamics, not of the full physical dynamics. It does not identify \(r\) with all of \(P_0\), or identify the zero-energy and spatially invariant subspaces.

For any bounded physical test \(a\in M\), its compressed operator \(a_0=rar\) therefore obeys

\[
\boxed{\quad
\|P_0a\Omega\|^2
\geq\|ra\Omega\|^2
=\Omega(a_0^*a_0),
\qquad
\Omega(a_0^*a_0)>0\ \Longleftrightarrow\ a_0\neq0.
\quad}
\tag{3}
\]

A nonzero compressed mass test would consequently give a zero-energy mass atom. Establishing that nonzero compression remains the substantive condition. A joint zero-energy/zero-momentum atom requires the corresponding spatial projection as well.

## Canonical reflected strictness

Let \(\Delta_r\) be the modular operator of \((M_r,\Omega)\). For \(a\in M_r\), define its symmetric embedding and canonical reflected quadratic form by

\[
i_\Omega(a)=\Delta_r^{1/4}a\Omega,
\qquad
q_\Omega(a)=\|i_\Omega(a)\|^2.
\tag{4}
\]

The symmetric embedding is the usual one in standard-form theory; see [Cipriani–Zegarlinski, §2](https://arxiv.org/abs/2105.06000). Its strictness has a short direct proof. The Tomita relation puts \(a\Omega\) in \(\operatorname{Dom}\Delta_r^{1/2}\), hence in \(\operatorname{Dom}\Delta_r^{1/4}\). Faithfulness makes \(\Delta_r\) injective and \(\Omega\) separating. Consequently

\[
\boxed{\qquad
q_\Omega(a)=0\ \Longleftrightarrow\ a=0,
\qquad
q_\Omega(rbr)>0\ \Longleftrightarrow\ rbr\neq0.
\qquad}
\tag{5}
\]

In a type-I realization with density \(\rho=X^2\), (4) is

\[
q_\Omega(a)
=\|\rho^{1/4}a\rho^{1/4}\|_2^2
=\operatorname{Tr}(Xa^*Xa).
\tag{6}
\]

Thus it is exactly the structure of each finite-circle current Gram. A finite or positive summable family of bounded components has a strictly positive sum precisely when at least one of its compressed components is nonzero.

There are two physical identifications that (5) does not supply. First, the one-chiral anchored field components \(F_\mu\) in the scalar mass Gram are not individual gauge-invariant elements of \(M\). Writing \(rF_\mu r\) requires a specified common field or source linking algebra and its support representation. One must not silently substitute the bounded physical mass bilinear for \(F_\mu\): its canonical quadratic form is a different observable. Second, the finite-circle canonical left/right pairing must converge to the canonical pairing of the limiting chiral state. Faithfulness of the full physical corner does not identify its modular conjugation with the physical right-chiral action. The inherited spatial reflection-positive extension does not make that chiral identification either.

## The primary pair functional has a different support question

At a fixed circle and physical band, [doob-primary-pairing.md](doob-primary-pairing.md) writes

\[
B_\mu=X^{1/2}F_\mu X^{1/2},\qquad
\nu_Q(A\otimes C^{\mathrm{op}})
=\sum_\mu\operatorname{Tr}(A B_\mu C B_\mu^*),
\qquad
\nu_Q(1)=\sum_\mu\|B_\mu\|_2^2=\Gamma_Q(X).
\tag{7}
\]

Here holonomy is shared between the two legs before integration. Positivity of \(\nu_Q\) is positivity as a functional on the represented two-leg algebra. It must not be called joint faithfulness merely because \(X\) is faithful. On a finite common matrix fiber its representing density on Hilbert–Schmidt space is

\[
R_Q=\sum_\mu |B_\mu\rangle\langle B_\mu|.
\tag{8}
\]

Its support is the span of the vectors \(B_\mu\), and it is faithful on the full two-leg matrix algebra only if that span is the whole Hilbert–Schmidt space. The fixed packet or finite-band construction makes no such spanning assertion. In a general represented two-leg algebra the support is the support of this vector functional in that algebra; the matrix rank formula is not asserted for two independently varying holonomy coordinates.

The useful strictness in (5) is instead injectivity of the reflection-diagonal map \(F\mapsto X^{1/2}FX^{1/2}\). Joint faithfulness of \(\nu_Q\) is unnecessary for that statement, and would not follow from it. Conversely, after division by volume a sequence of positive pair functionals can have zero total limiting weight unless a mass-density lower bound is established.

## What the actual heat preserves

For the finite-circle current ground, the actual CP amplitude heat and its bounded Doob transform satisfy

\[
S_t=e^{-t(H_{\mathrm{cur}}-E_*)},\quad S_tX=X,
\qquad
X^{1/2}T_t(A)X^{1/2}=S_t(X^{1/2}AX^{1/2}).
\]

The order-interval construction makes \(T_t\) normal UCP without an unrestricted inverse-density domain. Hence

\[
\boxed{\qquad
\nu_{Q,t}=\nu_Q\circ(T_t\otimes T_t^{\mathrm{op}}),
\qquad \nu_{Q,t}(1)=\Gamma_Q(X).
\qquad}
\tag{9}
\]

Heat redistributes an existing primary pair functional. Its conserved total weight is the unknown ground Gram. Equation (9) supplies no positive lower bound for that weight before or after a thermodynamic normalization.

The physical cup maps also preserve the support obstruction. The accepted relation \(\Phi_\lambda^{**}(s)=s\) puts \(s\) in their multiplicative domain, so

\[
\Phi_\lambda^{**}(sas)=s\Phi_\lambda^{**}(a)s.
\tag{10}
\]

In particular, \(sas=0\) implies \(s\Phi_\lambda^{**}(a)s=0\). Applying these cup maps to a primary with zero compression cannot by itself produce a nonzero compressed primary.

There is an exact spectral version in the actual source Hilbert space. Let \(V:\mathcal H_{\mathrm i}\to\mathcal H_{\mathrm s}\) be the isometric parallel cup of [source-bundle.md](source-bundle.md), with \(H_{\mathrm s}V=VH_{\mathrm i}\) in the accepted closed-operator sense. At the same input ground energy \(E_*\), put

\[
P_{\mathrm i}=\mathbf1_{\{E_*\}}(H_{\mathrm i}),\quad
P_{\mathrm s}=\mathbf1_{\{E_*\}}(H_{\mathrm s}),\quad
Q=VV^*,\quad
C_a=(1-Q)a_{\mathrm s}V.
\]

Here \(P_{\mathrm s}\) denotes the source eigenspace at the input ground energy. No equality between \(E_*\) and the bottom of the entire source spectrum is inferred from the cup intertwiner. Functional calculus gives \(P_{\mathrm s}V=VP_{\mathrm i}\) and \([P_{\mathrm s},Q]=0\). In particular, for \(t,u\geq0\),

\[
\boxed{\quad
P_{\mathrm i}V^*e^{-t(H_{\mathrm s}-E_*)}
a_{\mathrm s}e^{-u(H_{\mathrm s}-E_*)}VP_{\mathrm i}
=P_{\mathrm i}(V^*a_{\mathrm s}V)P_{\mathrm i}.
\quad}
\tag{11}
\]

Source heat cannot create a vacuum-return matrix element absent from the compressed insertion. For an input ground vector \(\xi=P_{\mathrm i}\xi\), the two orthogonal source components more explicitly give

\[
\boxed{\quad
\|P_{\mathrm s}a_{\mathrm s}V\xi\|^2
=\|P_{\mathrm i}(V^*a_{\mathrm s}V)\xi\|^2
+\|P_{\mathrm s}C_a\xi\|^2.
\quad}
\tag{12}
\]

For a test with the established primary compression \(V^*a_{\mathrm s}V=r_\lambda a_{\mathrm i}\), the first term is \(|r_\lambda|^2\|P_{\mathrm i}a_{\mathrm i}\xi\|^2\). The second is the unresolved primary weight at that energy outside the cup image. The Stinespring identity controls its unprojected norm through

\[
C_a^*C_a
=V^*a_{\mathrm s}^*a_{\mathrm s}V
-(V^*a_{\mathrm s}V)^*(V^*a_{\mathrm s}V),
\tag{13}
\]

but does not bound \(\|P_{\mathrm s}C_a\xi\|\) below. For the anchored Majorana this unprojected norm is the exact \(1-r_\lambda^2\) fluctuation in [current-screening-affinity.md](current-screening-affinity.md). Individual color fields must remain in that common source field realization until the physical gauge-invariant combination is formed. Equation (12) neither promotes them to physical observables nor discards their source complement.

Thus the source heat intertwines the cup image and transports existing ground weight exactly. It does not make the primary insertion a heat intertwiner. A completion needs a nonzero projected complement in (12), with its physical vacuum identification, or a surviving chiral primary together with a proved canonical-joining identification. Faithful Haar compression and CP heat preservation alone do not supply either statement.
