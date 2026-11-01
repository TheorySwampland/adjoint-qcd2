# Output endpoint descent and physical mass cups

Status: a general-rank construction of the output endpoint groups, their differentiated charge forms, and bounded-cost physical reclosure of the induced source. It uses the genuine output gauge action and retained-core center identity in [interval-gauge.md](interval-gauge.md), the closed auxiliary form in [source-bundle.md](source-bundle.md), and the local estimates in [source-reclosure.md](source-reclosure.md). It does not extend the exotic input to an independent interval endpoint representation. The construction and the inherited continuum sewing estimates await independent review. Nonvanishing of the mass response and saturation of the sine upper bound remain separate dynamical questions.

## The alternative to input endpoint induction

The path-section obstruction recorded in source-bundle.md is real: the based-loop representation does not simply descend through a quotient to an endpoint representation. The output construction avoids taking that quotient.

Each source circle already has a genuine constant-frame SU(N) action. With source holonomies $U,V$ and a bridge $X$ in its normalized constant Haar state, act by

$$
(U,V,X)\longmapsto
(g_AUg_A^{-1},g_BVg_B^{-1},g_AXg_B^{-1}).
\tag{1}
$$

Its matter maps are the actual global vector representations of the two circles. They have canceling chiral anomalies and trivial constant vector center. The change of variables

$$
A=UX,\qquad B=VX^{-1},\qquad Z=X
\tag{2}
$$

is Haar unitary and transforms (1) into

$$
(A,B,Z)\longmapsto
(g_AAg_B^{-1},g_BBg_A^{-1},g_AZg_B^{-1}).
\tag{3}
$$

Thus the two compact groups and their multiplication law are present before any electric derivative is taken. Sections are pulled back as sections of the actual source bundles; the operation does not replace their transition functions by a flat trivialization. Formula (3) requires global color actions on the *circle inputs*, which are known. It requires no previously constructed independent endpoint actions on the exotic input.

The ordinary target and its punctured complementary current circle are obtained by the exact smooth two-row CAR allocation. The source puncture lies in the short complementary arc. Choose the two gauge cuts and all mixing collars away from that puncture. Both source and auxiliary representations are ordinary locally normal CAR representations in neighborhoods of those cuts. These neighborhoods are where every nontrivial differentiated sewing identity below is evaluated.

## A factorization without an arbitrary phase

At fixed gauge coordinates the target CAR representation is normal in its ordinary periodic Fock representation $\mathcal F_{\mathrm t}$. Let $\mathcal H_x$ be the full source-plus-auxiliary fiber at the coordinate $x=(A,B,Z)$, and denote the target representation there by $\pi_x$. Define its multiplicity space canonically by

$$
\mathcal K_x=
\operatorname{Hom}_{B(\mathcal F_{\mathrm t})}
(\mathcal F_{\mathrm t},\mathcal H_x),
\qquad
T^*S=\langle T,S\rangle_{\mathcal K_x}I.
\tag{4}
$$

The evaluation map

$$
\mathcal F_{\mathrm t}\otimes\mathcal K_x\longrightarrow\mathcal H_x,
\qquad \xi\otimes T\longmapsto T\xi
\tag{5}
$$

is unitary after the usual Hilbert completion. The complementary algebra acts on $\mathcal K_x$. This is the normal type-I amplification theorem written as a concrete intertwiner space; no source-dependent phase or choice of an ordinary global source CAR polarization is made.

If $G_{\mathrm{in}}(u,x)$ is an actual gauge transport of the pulled-back input bundle and $G_{\mathrm t}(u,x)$ the canonical ordinary-target transport, the induced transport on (4) is

$$
T\longmapsto
G_{\mathrm{in}}(u,x)\,T\,G_{\mathrm t}(u,x)^{-1}.
\tag{6}
$$

The two transports have genuine multiplication laws. Their middle factors cancel in the product of two instances of (6). Consequently the complementary transport is a genuine representation transport as well. This is the operator-cocycle cancellation relevant to the output. It is different from assuming that mechanical parallel transport itself represents an endpoint SU(N).

For transformations supported in the target interior, the short-path CAR map intertwines the actual current generators, while the complementary row is unchanged. Equation (6) is then the identity on the complement. At the two anchors it gives the residual compact source action of (3). The finite ordinary-target gauge lift is fixed by its canonical gauge/CAR construction; replacing it by an unrelated split implementer would invalidate this conclusion.

The complementary gauge transports close to the identity. In the two-anchor notation of the inherited construction, put $D=UB^{-1}$; the two relevant identities are

$$
UU^{-1}=I,\qquad DVA^{-1}
=UB^{-1}BZ A^{-1}=I.
\tag{7}
$$

Thus the complement carries its current representation in the frame of anchor $A$, with no new gauge holonomy. Its full CAR can remain punctured. Its global vector color generator $Q_\perp$ exists by the whole-circle current construction. In the charged-target tensor frame the genuine environmental generators are

$$
J_A=Q_\perp-L_Z,\qquad J_B=R_Z.
\tag{8}
$$

Here the derivatives include the connection inherited through (2), the local CAR frame, and (6). Equation (8) names the generators of the actual output groups, not arbitrarily selected derivatives in a new flat source frame. In that tensor frame they integrate to the commuting actions on the retained bridge and the complementary current representation. Their pullbacks contain current connection terms, computed next.

One additional trivialization detail is needed here. Normality of the target CAR alone would only give a multiplicity *bundle* $\mathcal K_x$; it would not make its connection independent of the target coordinates. The short-path construction supplies the missing identification. Parallel transport along the complementary circle, starting at anchor $A$, has endpoint $I$ by the two SU(N) identities (7). It is therefore a genuine based periodic SU(N) transformation, not only a periodic adjoint transformation. The whole complementary current representation implements this transformation. Using that actual implementer to put the complementary connection to zero removes its target-coordinate dependence; the transformation is constructed from the retained short transports, not from a logarithm of $U$ or $V$.

On overlaps this operation is compatible with (6), because both use the same based gauge action. Any remaining multiplicity commuting with the full complementary field/current algebra is a spectator for connected gauge transformations, whose generators are those currents. The only surviving color frame is the constant frame at $A$, while $Z$ retains its ordinary left/right bridge action. This establishes the charged-target tensor frame used in (8). Dropping this based-current implementer instead of differentiating it would lose exactly the current connection terms in (11)–(16).

## Differentiation in proper local patches

Use the same explicit color matrices as ordinary two-anchor surgery:

$$
M_1=
\begin{pmatrix}
cI&s\,\operatorname{Ad}A\\
-sI&c\,\operatorname{Ad}A
\end{pmatrix},
\qquad
M_2=
\begin{pmatrix}
s\,\operatorname{Ad}B&cI\\
-c\,\operatorname{Ad}U&s\,\operatorname{Ad}D
\end{pmatrix},
\tag{9}
$$

where $c=\cos\theta$, $s=\sin\theta$, and the profiles are flat near the collar endpoints. They are functions of actual group variables, with no logarithm choice. Their local orthogonal CAR identities hold in an ordinary reference representation. Normality of the source in the proper cut neighborhoods transfers those bounded identities, including the exact compact group law.

The group-law point is essential. An interpolated diagonal current alone is not a compact color generator. The true local matter action uses the idempotent copy projector

$$
P=M^*\begin{pmatrix}1&0\\0&0\end{pmatrix}M,\qquad P^2=P,
\tag{10}
$$

and includes the mixed current. The exact transferred compact action and its derivative are constructed in [endpoint-moment.md](endpoint-moment.md). The gauge-coordinate part of (3) supplies its compensation. Thus differentiating the actual output action gives (8), rather than deriving a formal current expression first and declaring it to be a group generator.

On the common local finite-energy core, a left variation of $Z$ at fixed $A,B$ has the coordinate chain rule

$$
-L_Z(T)=R_1(T)-R_2(\operatorname{Ad}Z^{-1}T),
\tag{11}
$$

and a right variation has

$$
R_Z(T)=-R_1(\operatorname{Ad}Z\,T)+R_2(T).
\tag{12}
$$

These are covariant chain rules. Differentiating the local CAR frame in (9) supplies precisely its diagonal and mixed current terms; its vector scalar cocycle cancels between chiralities. Omitting the source bundle connection would make (11)–(12) false in a general trivialization.

For the first generator define

$$
A_0=\operatorname{Ad}(U^{-1})T+T.
$$

Its diagonal source-current profiles have endpoint values

$$
\begin{array}{c|cc}
&0&L_i\\ \hline
f_1^A&A_0&T\\
f_2^A&\operatorname{Ad}(A^{-1})T&\operatorname{Ad}B\,A_0 .
\end{array}
\tag{13}
$$

In collar coordinates these profiles are $c^2A_0,s^2T$ on the two source-1 collars and $c^2\operatorname{Ad}(A^{-1})T,s^2\operatorname{Ad}B\,A_0$ on the source-2 collars. They are constant where they meet the cut interfaces and vanish in the long cores.

For the second generator only the second mixing collar contributes:

$$
f_1^B=-c^2\operatorname{Ad}Z\,T,\qquad
f_2^B=-s^2\operatorname{Ad}V\,T,
\tag{14}
$$

with endpoint pairs $(-\operatorname{Ad}Z\,T,0)$ and $(0,-\operatorname{Ad}V\,T)$.

The covariant Gauss identity in a cut frame of holonomy $Y$ is

$$
Q(f)=R_Y\!\left(\operatorname{Ad}(Y^{-1})f(L)-f(0)\right)
-\int E(x)\,f'(x)\,dx.
\tag{15}
$$

Apply it *jointly* to the electric derivative and current expression. An intermediate profile with distinct endpoint values need not define a finite raw current norm by itself. It can be smoothed across the gauge cut in the proper ordinary local patch, with the compensating gauge-frame derivative retained. The bounded gauge/CAR intertwining identity holds at every smoothing. Its endpoint terms cancel before that smoothing is removed. The surviving profiles in (16) below are smooth electric averages and mixed-current tests supported away from the cuts and the exotic puncture.

The source-1 boundary coefficient from (13) is $-T$, and the source-2 coefficient is

$$
\operatorname{Ad}(V^{-1}B)A_0-\operatorname{Ad}(A^{-1})T
=\operatorname{Ad}(Z^{-1})T.
$$

They cancel (11). The endpoint coefficients of (14) cancel (12) in the same way. The actual compact generators consequently have the pullbacks

$$
\boxed{\quad
J_\nu(T)=
-\int E_1(x)\,(f_1^\nu)'(x)\,dx
-\int E_2(x)\,(f_2^\nu)'(x)\,dx
+J_{\mathrm{mix}}^\nu(T),\qquad \nu=A,B .
\quad}
\tag{16}
$$

Every mixed profile is proportional to $cs$ and vanishes smoothly at the collar endpoints. All group-valued color coefficients multiply the electric operator from the left. The calculation is local and representation independent: the source Gauss law follows from the associated bundle, and the bounded collar identities transfer by normality. The unbounded limit is justified by the finite moments below. No Fourier expansion of exotic whole-circle CAR is used.

## Genuine source Casimir

The input tangent family can be translation averaged and parity averaged without changing its energy or centered mass density. Its smooth reference energy and retained positive electric densities are bounded by the inherited stability theorem. The parallel source cup transfers the required current, rotor and smooth electric moments. The ordinary auxiliary has fixed length and a fixed finite-energy state.

Each electric term in (16) is a fixed-shape smooth average in a fixed physical collar, multiplied by bounded color matrices. The inherited averaged-electric estimate applies to those true covariant fields. The ordinary collar-workspace bound in source-reclosure.md controls the mixed current, including its pair-creation contribution. Cauchy–Schwarz therefore yields

$$
\boxed{\quad
\langle J_A^2+J_B^2\rangle
=\langle C_2(R_A)+C_2(R_B)\rangle
\leq C_N
\quad}
\tag{17}
$$

for fixed $g\ell$ and a fixed input density bound. The equality uses the genuine compact group representation (3), (6), and (8). It is not a Casimir assigned to a smoothed electric field. The representation spectrum can be infinite. The bound is unconditional and remains valid for source-correlated mixed states.

This also supplies the form domain used in the differentiated identity. Prove (16) first on the smooth local core and finite spectral truncations, use the right side's squared-norm bounds to close its graph, and compare with the closed generators of the strongly continuous compact action. The common bounded gauge identities determine the same generator on the core. Hence no separate extension of the generator is chosen when closing (16).

## Center-neutral source and charged target

The source cup of charge $k$ takes an input of revised label $q$ to auxiliary source-center label $q+k$. Choose the fixed ordinary auxiliary circle in this same label. Its finite-energy existence is supplied by the accepted fixed-circle construction.

The retained-core center theorem in [interval-gauge.md](interval-gauge.md) identifies each input circle's center with the actual electric-center operation on its retained target arc. Its proof uses the same nonliftable PSU(N) transformation on connections and matter, supported wholly in that core. The bounded local matter normalizer is preserved literally; it is not matched only up to a commutant unitary. The source-1 holonomy change $U\mapsto zU$ becomes $A\mapsto zA$, while the collar matrices in (9) are unchanged because they use adjoint transports. The auxiliary core gives the corresponding statement for arc $B$.

Thus both target arcs have the same actual electric N-ality, in the inherited coarse convention. The central elements of the genuine anchor groups then show that the bridge sources are neutral: the two arc characters cancel at each junction. Equivalently, multiplication of $Z$ by $z$ changes $U=AZ^{-1}$ and $V=BZ$ by opposite center factors, which cancel because the two *calibrated* input labels agree. The complementary vector-center action is trivial: the total input vector center and ordinary target vector center are both trivial, and (6) fixes the complementary action.

Consequently all irreducibles $R_A,R_B$ occurring in the sewn state have zero N-ality. The target sector is $q+k$. Its fine-link N-ality is $s_N+q+k$, using the same $s_N$ as the original problem. There is no additional source, spin, or complementary character. Adjoint-only collar mixing by itself would not establish this statement; the retained-core normalizer identity is the part that fixes it.

## Bounded physical reclosure

The geometric two-anchor map preserves the electric operator on each long core, before estimating any collar. On an enlarged collar complete the mean square with the actual source charges (8). Formula (16) and the local workspace bound control its source/current cross terms and mean-electric integration constant. The left boundary value is the unchanged core electric operator, so the Gauss solution has no freely chosen integration constant.

Retain the complete short complementary current Hamiltonian until after normal ordering. Its fixed-length lower bound follows from the source current-tail theorem and the complementary current-circle construction. The two output rows have the same total length as the inputs. Orthogonality of (9) cancels their leading local kinetic and current contractions, including the universal electric scalar; the remaining finite comparison is confined to the collars.

These are the hypotheses of the inherited charged-sewing and physical-local absorption estimates, now applied to the actual output endpoint groups. With $T=L+b-2\ell$, they give

$$
\langle H_{0,T}^{\mathrm{ch,loc}}\rangle
\leq
\langle H_{0,L}^{\mathrm{s,loc}}\rangle+C_{N,g,\ell,b},
\tag{18}
$$

together with the uniform source Casimir, unconditional target collar free-energy, and mean-electric bounds. The detailed local comparison is in source-reclosure.md, equations (13)–(15), and [charged-sewing.md](../../adjoint-qcd2-sine-law-2/work/charged-sewing.md). Its use here does not require a global ordinary-spin source CAR representation.

Dephase the full endpoint isotypic labels, retain each representation factor, and trace only its singlet multiplicity. The center-neutral source multiplets can be absorbed into the existing target collars by the established even physical-local CAR isometries. Their energy cost is linear in $1+C_2(R_A)+C_2(R_B)$ and in the unconditional collar moments, so (17) makes the total cost finite and uniform. No source-conditioned normalization occurs.

The resulting ordinary periodic physical channel $\mathcal R_{k,L}$ obeys

$$
\operatorname{Tr}\mathcal R_{k,L}(\rho_{\mathrm s,L})=1,
\qquad
\mathcal R_{k,L}(\rho_{\mathrm s,L})
\text{ is in sector }q+k,
\tag{19}
$$

$$
\boxed{\quad
\operatorname{Tr}
H_{0,T,q+k}^{\mathrm{loc}}\,
\mathcal R_{k,L}(\rho_{\mathrm s,L})
\leq
\operatorname{Tr}
H_{0,L}^{\mathrm{s,loc}}\rho_{\mathrm s,L}
+C_{N,g,\ell,b}.
\quad}
\tag{20}
$$

It preserves the joint physical algebra in the long retained core. The proof proceeds first with finite source isotypic truncations and smooth finite-energy states. The first Casimir moment and the positive shifted form then permit their removal. The ordinary target's continuum form core provides recovery by the stipulated finite regulator after this continuum construction.

## The full tangent class and the mass identity

Compose the normalized cup with (19):

$$
\mathcal D_{k,L}(\rho_L)
=\mathcal R_{k,L}(V_k\rho_LV_k^*).
\tag{21}
$$

For every translation-averaged tangent sequence in sector $q$, the source cup preserves its energy exactly and (20) adds only a fixed constant while changing the circumference by a fixed amount. The output excess energy density therefore tends to zero. This proves a map of the complete bulk tangent class, rather than only a map of exact finite-circle ground vectors.

Let $\Phi_{\omega_k}$ be the local mass cup. On any fixed local test lying in the retained core the output expectation agrees exactly with its source expectation. Average the seam position or the target translation. A fixed support of length $d$ meets a collar only on an $O((d+b)/L)$ fraction of positions. Consequently the limiting state map $F_k$ satisfies

$$
F_k(\mathcal T_q)\subseteq\mathcal T_{q+k},
\qquad
F_k(\omega)(A)=\omega(\Phi_{\omega_k}(A))
\tag{22}
$$

on the physical local test algebra. Compact-time filtering is compatible with the unchanged core and the inherited finite-propagation approximation; no global source CAR time evolution across the puncture is invoked.

For the centered physical mass-response functional $\mathfrak m$, first retain a fixed physical band $Q$ and truncate its two Schwartz-smeared legs to a fixed proper interval. The uniform CAR bound controls the truncation error. The source cup multiplies the left fermion by

$$
r_{N,k}=1-2\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}
\tag{23}
$$

and fixes the right algebra, so it multiplies this separately smeared bilinear by the same factor. Take the large-circle limit, then remove the interval truncation and the physical band using the inherited source-matching theorem on the complete tangent class. Since both input and output are now known to be tangent, its uniform error bound applies to both sides. Thus

$$
\boxed{\qquad
\mathfrak m(F_k\omega)=r_{N,k}\mathfrak m(\omega),
\qquad \omega\in\mathcal T_q .
\qquad}
\tag{24}
$$

The common scalar derivative of the Hamiltonian subtraction is excluded from $\mathfrak m$ and cancels in tension differences. For an uncentered source, the corresponding identity term must be retained.

All antisymmetric cups use the same level-$N$ current estimate, and their finite source envelopes have zero additional vector N-ality. The construction therefore applies to every $1\leq k<N$ at each fixed $N$. Constants may depend on $N$; no uniform large-rank assertion is made.

## The complete normalized fusion action

Nothing in the output construction requires an antisymmetric label. For any integrable SU(N)$_N$ label $\lambda$, the mixed-induction cup exists, its current source lies in the finite envelope $\pi_{\mathrm i}(\bar\lambda\star\lambda)$, and every summand of this envelope has zero additional N-ality. The source levels and local stress are unchanged. Its actual local winding normalizer has character $\zeta^{p(\lambda)}$. Repeating (19)–(24) gives

$$
F_\lambda(\mathcal T_q)\subseteq\mathcal T_{q+p(\lambda)},
\qquad
\mathfrak m(F_\lambda\omega)=r_\lambda\mathfrak m(\omega),
\qquad
r_\lambda=\frac{S_{\lambda,\mathrm{adj}}}
{d_\lambda S_{0,\mathrm{adj}}}.
\tag{24a}
$$

The adjoint field channel is self-adjoint, so its scalar $r_\lambda$ is real. Complete positivity also gives $|r_\lambda|\leq1$. At fixed rank there are finitely many integrable labels; the fixed-collar bounds may depend on the selected label without changing any limit order.

The limiting state map is fixed on the full physical local test algebra, not only on the mass expectation. On a proper interval, the cup acts on its CAR by $\Phi_\lambda$, while gauge-coordinate functions, local electric transports and current operators are intertwined by the associated parallel map. Gauge covariance makes this definition independent of the proper-interval frame. Compact-time filtering is compatible with the current Hamiltonian intertwiner; its range reduces the current/gauge form because it intertwines the corresponding unitary generators. The same construction fixes the central flux shift in (24a). These observables form the inherited separating tangent test algebra. Thus subsequential output limits agree on that algebra and define one affine map $F_\lambda$.

The local normalized fusion identity from sine-structure.md consequently survives on physical tangent states:

$$
\boxed{\quad
F_\lambda F_\mu
=\sum_\nu
\frac{N_{\lambda\mu}^{\nu}d_\nu}{d_\lambda d_\mu}\,F_\nu .
\quad}
\tag{24b}
$$

Indeed, on each fixed retained local test the two sides pull back to the corresponding exact identity for $\Phi_\lambda\Phi_\mu$. The coefficients are nonnegative and sum to one. Every appearing $\nu$ has $p(\nu)=p(\lambda)+p(\mu)$, so the equality also preserves the central flux component. Fixed seams disappear only after the large-circle limit; (24b) is not imposed on the finite-circle channels with their collars.

The antisymmetric calculation is therefore special only in providing the closed sine expression (23). The physical action, its normalization and its fusion law apply to the entire integrable fusion algebra. They supply physical kernels after the inherited unique ergodic disintegration, but they do not select which kernel orbit or which target phase minimizes the mass response.

## Consequence and remaining dynamics

Let $\beta_q=\min_{\mathcal T_q}\mathfrak m$ and $\alpha_{N,q}=(\beta_q-\beta_0)/g$. A neutral minimizing state and (24) give a physical trial state in sector $k$, hence

$$
\boxed{\quad
0\leq\alpha_{N,k}
\leq
-\frac{2\beta_0}{g}
\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}.
\quad}
\tag{25}
$$

The lower inequality is inherited sector ordering. This is an upper envelope, not sine equality. If $\beta_0=0$, it forces every first tension coefficient to vanish; proving $\beta_0<0$ remains a dynamical problem. Even when $\beta_0<0$, another tangent branch can have a lower target response than the cup image. Excluding that branch, or proving that the cup images minimize in their target sectors, is required for equality in (25).

The actual new mechanism is output descent: genuine anchor actions arise from the exact two-circle gauge pullback; their generators are differentiated with the same local CAR and connection frame; the retained-core normalizer fixes the physical center; and the source representations are absorbed only after their Casimir moments and the complementary scalar have been controlled. No false extension of a nontrivial based-loop representation to isolated exotic endpoints is used.
