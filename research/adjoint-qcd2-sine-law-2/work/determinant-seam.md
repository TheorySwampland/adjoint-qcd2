# Massive resolvent locality and the determinant seam

Date: 2026-10-29. Status: cutoff-uniform spatial resolvent bounds are derived below for the canonical coarse Wilson history operator, including arbitrary time-dependent gauge links. A determinant trace estimate and a center-resolved gluing estimate remain unproved. Neither the continuum nor the thermodynamic limit of the input is asserted on this basis.

## Main result

Fix $m>0$, inverse temperature $\beta>0$, and fine spacing $0<a<1/m$. For arbitrary spatial adjoint-link histories and physical temporal gauge twist, let $\mathscr D_a$ be the Euclidean Wilson operator defined below. If $A,B$ are sets of coarse spatial sites, with physical circle distance $d(A,B)$, then

$$
\boxed{\displaystyle
\|1_A\mathscr D_a^{-1}1_B\|
\le\frac2m\exp\!\left[-\frac m2d(A,B)\right].}
\tag{1}
$$

The norm acts on the full spin, color, spatial, and Euclidean-time Hilbert space. The bound is independent of $a$, circumference, $\beta$, and the link history. It also holds for spatial Dirichlet compressions. No smoothness or smallness of the gauge field is used in the spatial estimate; bounded measurable coefficients in time suffice for the operator argument.

The corresponding smooth continuum Dirac operator obeys the same bound with the same proof. This latter statement is a lemma for a supplied continuum background operator, not an identification of the specified regulator with a constructed continuum gauge measure.

## Canonical history operator

Use the exact fermion block from the old unit's [canonical positivity argument](../../adjoint-qcd2-sine-law/work/continuum-positivity.md). Set

$$
h=2a,\qquad v=1-ma>0,
$$

and let the covariant shift be

$$
(S(\tau)\psi)_r=\operatorname{Ad}(V_r(\tau))\psi_{r+1}.
$$

It is unitary for every $\tau$. Define

$$
\nabla=\frac{S-S^\dagger}{2h},\qquad
W=\frac{2-S-S^\dagger}{2h},
$$

and choose Hermitian Euclidean spin matrices $\gamma_0,\gamma_1$ with $\gamma_\mu^2=1$ and $\{\gamma_0,\gamma_1\}=0$. The operator is

$$
\mathscr D_a=\gamma_0\partial_\tau+v\gamma_1\nabla+m+vW.
\tag{2}
$$

The temporal domain satisfies the antiperiodic gauge-twisted condition

$$
\psi(\beta)=-R^{-1}\psi(0),\qquad
R=\bigoplus_r\operatorname{Ad}(g_r),
\tag{3}
$$

with $R$ acting identically on the two spin components. Its spatial locality matters below: a scalar spatial weight commutes with this physical twist. The more general site-mixing orthogonal twists allowed by the old positivity lemma would need a weight commuting with that twist; they are not needed for the gauge-history application.

The derivative term and $\gamma_1\nabla$ are skew-adjoint, while $W\ge0$. Hence

$$
\operatorname{Re}\langle\psi,\mathscr D_a\psi\rangle
\ge m\|\psi\|^2.
\tag{4}
$$

The adjoint obeys the same inequality. At finite spatial cutoff, the time derivative plus a bounded matrix-valued potential is closed on the twisted $H^1$ domain. Inequality (4) gives closed range; the adjoint bound gives dense range. Thus the range is the entire Hilbert space and

$$
\|\mathscr D_a^{-1}\|\le m^{-1}.
\tag{5}
$$

No assumption that the spatial matrices commute at different times enters this argument.

## Exponential weight

Let

$$
P_\pm=\frac{1\pm\gamma_1}{2},\qquad
T=P_-S+P_+S^\dagger.
$$

Since spin and spatial matrices commute, $T$ is unitary and

$$
\mathscr D_a=\gamma_0\partial_\tau+m+\frac vh(1-T).
\tag{6}
$$

For a real scalar spatial function $\phi$, write $F=e^\phi$. If adjacent sites satisfy $|\phi_{r+1}-\phi_r|\le\eta h$, then $F$ preserves the temporal domain and

$$
F\mathscr D_aF^{-1}=\mathscr D_a+B_\phi,
\qquad
\|B_\phi\|\le\frac vh(e^{\eta h}-1).
\tag{7}
$$

There is no extra factor of two: the forward and backward shifts lie in the orthogonal $P_-$ and $P_+$ spin blocks, so their combined norm is the maximum of the two bounds. Temporal variation of the links does not affect (7).

Choose $\eta=m/2$. With $x=ma\in(0,1)$,

$$
\frac vh(e^{\eta h}-1)
=\frac{1-x}{2a}(e^x-1)\le\frac m2,
\tag{8}
$$

because $(1-x)e^x\le1$. Equations (5)–(8) and a Neumann-series inversion give

$$
\|F\mathscr D_a^{-1}F^{-1}\|\le\frac2m.
\tag{9}
$$

Now take $\phi_r=(m/2)d(r,B)$, using shortest physical distance on the spatial circle. The distance function is one-Lipschitz, vanishes on $B$, and is at least $d(A,B)$ on $A$. Sandwiching (9) proves (1).

For an open spatial domain $\Omega$, compress (2) to $\Omega$, retaining the diagonal Wilson term at its boundary. Compression preserves (4) and cannot enlarge the weighted commutator bound. The same proof therefore applies. This is the Dirichlet compression of the Wilson hopping matrix, not an arbitrary continuum boundary condition imposed after a limit.

## Continuum background lemma

For a smooth unitary connection on a cylinder, consider

$$
\mathscr D=\gamma_0\nabla_\tau+\gamma_1\nabla_x+m
$$

on a closed spatial circle and the corresponding antiperiodic temporal bundle. The covariant Dirac part is skew-adjoint, so the two-sided coercive argument again gives $\|\mathscr D^{-1}\|\le1/m$. A real Lipschitz spatial weight satisfies

$$
e^\phi\mathscr De^{-\phi}=\mathscr D-\gamma_1\phi',
\qquad
\|\gamma_1\phi'\|\le\|\phi'\|_\infty.
\tag{10}
$$

Taking $\|\phi'\|_\infty\le m/2$ proves (1) for this continuum operator. The constant is independent of the connection because scalar multiplication commutes with it. The existence of such a smooth-background operator says nothing by itself about almost-sure domains or determinant integrability under a continuum Yang–Mills measure.

## Distant-background response

The usual resolvent identity involving a change of one lattice link contains a perturbation of norm $O(a^{-1})$. A smooth spatial cutoff avoids this factor for an operator-norm locality statement.

Suppose $\mathscr D_1$ and $\mathscr D_2$ share the temporal domain and agree on every edge meeting the support of a scalar cutoff $f$. Take $f=1$ on $A$ and set $R_i=\mathscr D_i^{-1}$. The geometric resolvent identity is

$$
fR_2-R_1f=R_1[\mathscr D_1,f]R_2.
\tag{11}
$$

Indeed, multiply $\mathscr D_1f-f\mathscr D_2=[\mathscr D_1,f]$ on the left and right by the two inverses. The commutator satisfies

$$
\|[\mathscr D_1,f]\|\le v\,\operatorname{Lip}_h(f),
\quad
\operatorname{Lip}_h(f)=\max_r\frac{|f_{r+1}-f_r|}{h}.
\tag{12}
$$

Let $C$ contain both endpoints of each edge on which $f$ changes, and assume $d(A,C)\ge d$. Sandwiching (11) with $1_A$, inserting $1_C$ around the commutator, and applying (1) twice gives

$$
\boxed{\displaystyle
\|1_A(R_2-R_1)1_A\|
\le\frac{4v\operatorname{Lip}_h(f)}{m^2}e^{-md}.}
\tag{13}
$$

A transition spread over physical width $w$ has $\operatorname{Lip}_h(f)\le C/w$ independent of the cutoff. Thus arbitrary changes in a sufficiently distant background have exponentially small influence on the local inverse in operator norm. The continuum version follows from $[\mathscr D,f]=\gamma_1f'$.

## Determinant algebra and its missing norm

At a finite matrix regularization, a spatial domain decomposition gives the exact Schur-complement identity

$$
\det\begin{pmatrix}D_A&B\\C&D_B\end{pmatrix}
=\det D_A\,\det D_B\,
\det(1-D_B^{-1}CD_A^{-1}B).
\tag{14}
$$

The Majorana logarithm has half the Dirac logarithm once its sign and normalization have been fixed canonically. The finite-matrix identity is stated here as algebra; a temporal regularization must still be related to the canonical continuous-time trace if it is used in a proof about the input.

Ordinary sharp-interface matrices $B,C$ scale as $1/a$. Overlapping-domain factorizations replace the single sharp interaction by propagation across a buffer. They are useful because (1) and (13) supply a physical decay scale even in arbitrary link histories. But an operator-norm estimate for the residual boundary matrix $w$ is insufficient to bound its determinant uniformly:

$$
\log\det(1-w)=-\sum_{n\ge1}\frac1n\operatorname{Tr}w^n.
\tag{15}
$$

For example, $w=\varepsilon I_d$ has norm $\varepsilon$, while $|\log\det(1-w)|=d|\log(1-\varepsilon)|$ grows without bound with the boundary-mode count. If $w$ is trace class with $\|w\|\le q<1$, the useful estimate is instead

$$
|\log\det(1-w)|\le\frac{\|w\|_1}{1-q}.
\tag{16}
$$

A target appropriate to a fixed physical buffer and thermal circumference $\beta$ would be a bound of the form $\|w\|_1\le C(m,w,N)\beta$, after the local seam factors have been isolated. The present derivation proves neither this trace-norm estimate nor its gauge-integrated replacement. In particular, off-diagonal decay of an inverse in operator norm does not by itself supply a bound on the number of ultraviolet modes contributing near a seam.

Mixed variations make the missing estimate explicit. For disjoint supported perturbations $V_A,V_B$ and an invertible interpolation $D_{s,t}=D+sV_A+tV_B$, finite-matrix calculus gives

$$
\partial_s\partial_t\log\det D_{s,t}
=-\operatorname{Tr}(D_{s,t}^{-1}V_A D_{s,t}^{-1}V_B).
\tag{17}
$$

Integrating this identity produces a determinant cross ratio in which purely local terms depending only on $A$ or only on $B$ cancel. A continuum bound on the trace in (17), uniform or integrable under the gauge measure, would control the nonlocal part of the seam. Equation (13) controls the corresponding operator before tracing; it does not justify this ultraviolet limit.

## Local boundary scalar

Even a trace-class estimate for the interaction between separated boundaries does not remove the self-energy of creating each boundary. The normalizations of a joined determinant and two cut determinants need not agree after a common **bulk** vacuum subtraction. Their logarithmic difference may contain a divergent local seam term proportional to $\beta$, with coefficients depending on the mass and boundary prescription.

For the relative sector problem, such a term is harmless only after proving that its divergent part is the same in every center sector and controlling the remaining finite part. Locality of counterterms suggests this cancellation, but the suggestion is not a bound. The necessary proof must retain the inherited boundary domain and center gluing and then justify gauge integration. The all-history inverse bound (1) is compatible with both a finite relative seam and an unbounded individual seam; it cannot distinguish them.

## Fourier-projection obstruction

There is an additional issue after integrating the gauge field. The canonical comparison has positive center-twisted amplitudes

$$
W_b=\operatorname{Tr}(Z^b e^{-\beta H})>0,
\qquad
Z_k=\frac1N\sum_{b=0}^{N-1}\zeta^{-kb}W_b.
\tag{18}
$$

Although $Z_k>0$ by its spectral meaning, its Fourier representation contains cancellations. Multiplicative gluing bounds for each positive $W_b$ do not automatically give multiplicative bounds for the fixed-sector $Z_k$.

At $N=2$, consider the exactly positive pairs

$$
(W_0,W_1)=(1+\varepsilon,1-\varepsilon),
\qquad
(\widetilde W_0,\widetilde W_1)=(1+\varepsilon^2,1-\varepsilon^2),
\quad0<\varepsilon<1.
\tag{19}
$$

Every individual twisted amplitude changes by only a relative $O(\varepsilon)$, but

$$
Z_1=\varepsilon,\qquad \widetilde Z_1=\varepsilon^2.
\tag{20}
$$

With $\varepsilon=e^{-\beta E}$, the projected ground energy changes from $E$ to $2E$. Both examples are realized by two positive sector partition functions, $Z_0=1$ and the displayed $Z_1$. Thus positivity, and even exponentially accurate componentwise estimates before projection, do not eliminate this obstruction. This is a logical example, not a gauge-theory counterexample.

A sufficient gluing result must therefore keep the center-resolved boundary transfer data, or establish bounds directly for projected partition functions with matching boundary representations. Schematically, one would need

$$
e^{-\beta C}Z_{k,\mathrm{cut}}
\le e^{\beta b_a}Z_{k,\mathrm{join}}
\le e^{\beta C}Z_{k,\mathrm{cut}},
\tag{21}
$$

where $b_a$ is the same local seam scalar for all $k$, $C$ remains finite as $a\to0$, and the cut trace is defined with the representation matching needed by Gauss law. Taking $\beta\to\infty$ and subtracting sector zero would then control the relative seam. Equation (21) is a desired estimate, not a consequence of (1) or (16).

## Primary-source assessment

[Cè–Giusti–Schaefer, arXiv:1609.02419v2, §2](https://arxiv.org/html/1609.02419v2#S2) gives an exact overlapping-domain factorization into local block determinants and a residual boundary determinant. Its §2.1 motivates exponential suppression from propagator behavior and numerical experience. It does not supply the all-history, cutoff-uniform trace bound or the center-resolved thermodynamic theorem needed here. The algebra is useful independently of that limitation.

[Speciel, arXiv:2504.12509v2, Theorem 1.1 and §2](https://arxiv.org/html/2504.12509v2) states the BFK determinant relation for admissible smooth elliptic boundary problems. It explicitly includes a local factor determined by the operator and boundary symbols. This supports separating the local boundary normalization from the nonlocal determinant factor. Its smooth elliptic hypotheses and regularized determinants do not identify the canonical lattice trace under the rough gauge histories being integrated here.

[Lee, arXiv:math/0304347v2](https://arxiv.org/abs/math/0304347) treats adiabatic decomposition of a Dirac Laplacian using BFK under stated geometric assumptions. It is another source for the boundary-determinant framework, not a constructive result for the specified dynamical non-Abelian measure.

The source search therefore supplies relevant determinant identities, not a ready-made construction that closes the problem. No exhaustive claim about the literature is made.

## Consequence for the research route

Positive mass does give a rigorous physical locality length of order $m^{-1}$ for the Wilson fermion inverse, uniformly in the spatial cutoff and arbitrary gauge histories. It also gives a smooth-cutoff response estimate without the sharp-cut $1/a$ prefactor. These are substantive inputs for a determinant approach.

The remaining obligations are separate: a trace/Schatten estimate for the nonlocal determinant factor; identification and cancellation of a common local seam scalar; control under the gauge measure; and center-resolved gluing that survives Fourier projection. A subsequent transfer from the canonical Wilson comparison to the input's full staggered Hamiltonian is also required wherever it has not already been established. Finally, the locality constants deteriorate as $m\downarrow0$, so this fixed-positive-mass route would not by itself prove the sine slope or a nonzero infrared matching coefficient.
