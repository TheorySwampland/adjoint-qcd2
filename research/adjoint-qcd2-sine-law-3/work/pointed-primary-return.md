# Pointed primary return and the dimension-one boundary

Status: a primary-normality criterion combining the established infrared current implementation with a local sector intertwiner. It excludes the zero-response support code whenever the actual compact primary induces a localized current automorphism equivalent to an admitted center seam. The criterion applies to the dimension-one boundary $\mathrm{SU}(2)_2=\mathrm{SO}(3)_1$, where the current net is the full even fermion net, and gives $\beta_0<0$ there within the inherited continuum/tangent framework. This is a structural consequence of the general current theorem, not a fixed-rank Hamiltonian calculation. The new conclusion awaits independent review. No nonvanishing conclusion for $N>2$ or charged tension lower bound is claimed.

## The current-folium criterion

Let $\mathfrak F$ be the actual anchored chiral CAR algebra and $\mathfrak B$ its current subnet, including its locally normal local von Neumann algebras. Choose an admitted translation-invariant neutral tangent lift $\varphi$, and put

$$
\psi=\varphi|_{\mathfrak B},
\qquad
M_\psi=\pi_\psi(\mathfrak B)''.
\tag{1}
$$

This is the cyclic representation of the **current restriction**. It is not the full CAR representation with its Hilbert space left unchanged. The restricted current Wigner--Yanase form is no greater than the full chiral form, by monotonicity of canonical affinity. Therefore the finite inverse-square current measure and the normal asymptotic color-rotation implementation in [infrared-current-rotation.md](infrared-current-rotation.md) apply directly to $M_\psi$.

Suppose $U\in\mathfrak F(I)$ is an actual compact normalized real primary involution, and that its current action

$$
\rho_U(b)=UbU
\tag{2}
$$

is a localized automorphism of $\mathfrak B$. Suppose further that a smooth asymptotic color rotation $h$, with its current automorphism $\alpha_h$, and a unitary $w$ in a local current algebra satisfy

$$
\boxed{\qquad
\rho_U=\operatorname{Ad}w\circ\alpha_h
\quad\text{on }\mathfrak B.
\qquad}
\tag{3}
$$

The infrared theorem makes $\alpha_h$ a normal automorphism $\overline\alpha_h$ of $M_\psi$. Local normality represents $w$ as a unitary $\pi_\psi(w)$, even when $w$ is obtained in a local von Neumann algebra rather than as a norm-polynomial CAR element. Thus

$$
\overline\rho_U
=\operatorname{Ad}\pi_\psi(w)\circ\overline\alpha_h
\tag{4}
$$

is a normal automorphism of $M_\psi$. The actual primary-induced current functional is consequently normal in this cyclic folium:

$$
\boxed{\qquad
\mu_U(b)=\varphi(UbU)
=\overline\psi\!\left(\overline\rho_U(\pi_\psi(b))\right).
\qquad}
\tag{5}
$$

No invariance $\psi\rho_U=\psi$, bounded density ratio, or uniform local intertwiner-energy estimate is required. The statement concerns representation normality, not a claim that the localized primary excitation itself is stationary or tangent.

## Why normality contradicts zero response

Assume $\beta_0=0$. The established [universal support induction](tangent-support-induction.md), upgraded by [strong current reduction](current-jensen-support.md), supplies a projection $P$ in the represented current bidual with

$$
P\in Z(\mathfrak B^{**}),
\qquad
\psi(P)=1,
\qquad
PUP=0,
\qquad
\mu_U(P)=0.
\tag{6}
$$

Centrality is essential in passing to the cyclic current representation. For every $b\in\mathfrak B$,

$$
\psi\bigl(b^*(1-P)b\bigr)
\leq\|b\|^2\psi(1-P)=0.
$$

Cyclicity therefore gives

$$
\pi_\psi^{**}(P)=I.
\tag{7}
$$

Every normal state on $M_\psi$, viewed as a current functional through $\pi_\psi$, has bidual value one on $P$. Equation (5) hence implies $\mu_U(P)=1$, contradicting (6). This proves the criterion:

$$
\boxed{\quad
\text{One actual primary satisfying (2)--(3) excludes }\beta_0=0.
\quad}
\tag{8}
$$

The proof does not assume that $\psi$ is faithful. It uses its central representation support, through (7), rather than replacing the ordinary full-CAR state support by that central projection.

## The local dimension-one identification

At the dimension-one boundary of the adjoint primary,

$$
N=2,
\qquad
\mathfrak B=\mathrm{SU}(2)_2
=\mathrm{SO}(3)_1
=\mathfrak F^{\mathrm{even}}
\tag{9}
$$

as locally normal chiral nets. The adjoint color action is the defining orthogonal action on the three Majorana components, and its current Lie algebra is the full orthogonal current Lie algebra. Thus the even conformal extension has index one. This is the endpoint identity behind $d_{\rm adj}=1$ in the general formula $d_{\rm adj}=\cot^2(\pi/(2N))$.

For a real normalized compact packet $f$, set $U=\sqrt2\,\psi_L(f)$, with the established CAR normalization. Then $U$ is odd, $U=U^*$, and $U^2=1$. Conjugation by $U$ preserves $\mathfrak F^{\mathrm{even}}$ and acts identically on its exterior algebra. Its localized current automorphism is the vector sector $v$. This is the explicit CAR construction in [Böckenhauer, Definition 5.1 and Theorem 5.4](https://arxiv.org/html/hep-th/9507047v1#S5); the Majorana conjugation formula is also displayed in that paper's Section 3.

Choose $h$ constant $1$ to the left of a proper interval and constant $-1$ to its right. Its adjoint action is trivial on both exterior current algebras. The corresponding spectral-flow sector is the nontrivial simple current $J$ of $\mathrm{SU}(2)_2$, which is exactly $v$. The central-endpoint identification uses the same local affine current action as the cutoff rotations, as explained in infrared-current-rotation.md. It does not compare vacuum energies or replace the actual tangent state by a conformal vacuum.

Localize $\rho_U$ and $\alpha_h$ in one larger proper interval $I_0$. Their equality as DHR sectors supplies a unitary intertwiner $w$ in the conformal-vacuum representation. Both automorphisms are the identity outside $I_0$, so $w$ commutes with the exterior current algebra. Punctured-circle Haag duality places it in $\mathfrak B(I_0)$; see [Böckenhauer, Lemma 6.2 and the local-normal extension in Section 6](https://arxiv.org/html/hep-th/9507047v1#S6). Thus it is a local net identity

$$
\rho_U=\operatorname{Ad}w\circ\alpha_h,
\qquad w\in\mathfrak B(I_0),
\tag{10}
$$

which transfers to the actual locally normal anchored representation. Local normality is used only for this bounded local intertwiner and the net identity; the global normality of $\alpha_h$ is supplied separately by the electric infrared estimate.

The grading remains explicit. $U$ is not declared an even physical operator. Its conjugation on the even current net is insensitive to the scalar or Klein convention used for the odd field. A full-fermion implementation of the color loop may carry a global parity factor; that factor restricts to the identity on $\mathfrak B$. Common reanchoring conjugates $U$, $h$, and their local intertwiner together. No full-circle holonomy conditioning or change of physical electric sector enters (10). The functional in (5) is the same anchored primary functional that occurs in the support theorem.

Equations (8)--(10), together with the inherited nonpositive neutral minimum, yield

$$
\boxed{\qquad
\beta_0<0\quad\text{at }N=2.
\qquad}
\tag{11}
$$

Equation (11) concerns the neutral response, not the original tension coefficient even at this boundary. Write $f$ for centered mass response on the full neutral tangent class $\mathcal T_0$, and set

$$
A=-\beta_0>0,
\qquad B=\sup_{\omega\in\mathcal T_0}f(\omega).
$$

The two-sector sign relation gives $\beta_1=-B$, hence

$$
\alpha_{2,1}=\frac{A-B}{g},
\qquad B\leq A.
\tag{12}
$$

The inherited ordering gives the displayed non-strict inequality. The present return argument does not prove $B<A$, so it does not prove $\alpha_{2,1}>0$ or the original two-color tension proposition. That remains a minimizing-phase selection question.

Subsequent update, 2026-11-15: [pointed-polar-rigidity.md](pointed-polar-rigidity.md) and [polar-finite-transport.md](polar-finite-transport.md) now exclude \(B=A\) using the canonical matter equality case, the calibrated gauge transport, and the actual orbit sign law. This proves strict tension at the pointed boundary within the inherited framework. It is an additional argument, not a consequence of (11) alone, and awaits independent review.

For $N>2$, the even extension is nontrivial and the adjoint primary is noninvertible. The corresponding reduction to (3) is unavailable. The previously identified sector $\mu=J^{-b}\mathrm{adj}$ in the even extension remains an additional module whose normality must be established dynamically. All-rank neutral nonvanishing and the target-sector saturation required for the sine profile remain open.
