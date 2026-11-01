# Retaining a current-loop convexity gain

Status: an exact positive-density extraction of local current Dirichlet squares, a physical residual-form refresh estimate, and a directional Haar-averaging inequality. Combined with the unbounded square-root boundary theorem, these prove that every actual smooth current sends the canonical vector of a neutral tangent lift into its state-support subspace. This is a vector-domain statement, not strong reduction of the current unitaries or centrality of that support. The complete physical loop cost is proved in [current-loop-refresh.md](current-loop-refresh.md).

## A local electric projection at positive density

Choose disjoint intervals \(I_j\), with disjoint fixed enlargements, and translate one real smooth profile \(f\) of fixed width into each interval. Its support stays away from the endpoints; one may retain \(\int f=0\). Anchor every packet inside its own interval and parallel transport the color frame there. Write the full Hermitian current packets as \(S_j^a\), and put

$$
\mathcal E_j(P)=\sum_a\|[S_j^a,P]\|_2^2.
\tag{1}
$$

The physical Gauss relation gives, in this anchored frame,

$$
\int f_j(x)Q(x)\,dx
=-\int f_j'(x)E(x)\,dx,
\tag{2}
$$

with the fixed charge/electric normalization understood. All paths and both test functions stay in \(I_j\). There is no boundary source term because the profile vanishes near the endpoints and the anchor can be placed outside its support. On reflected amplitudes the left side is \([S_j,P]\).

Thus (1) is a finite-rank, local positive quadratic form in the electric derivatives. The normalized directions \(f_j'/\|f'\|_2\), with their anchored color transports, are orthonormal for distinct \(j\). The same fact in Coulomb Fourier variables is that the inverse-kernel Gram equals

$$
G_{ij}^{ab}=\frac{c_N}{g^2}
\langle D_A f_{i,a},D_A f_{j,b}\rangle
=\frac{c_N\|f'\|_2^2}{g^2}
\delta_{ij}\delta_{ab}.
\tag{3}
$$

Here \(c_N>0\) only records the fixed current/electric convention. Covariant differentiation cancels the parallel transport inside the packet. This is the many-packet version of the actual full-current extraction in [current-support-branch.md](current-support-branch.md).

Choose \(\kappa_f>0\), independent of the number of packets and circumference, with \(\kappa_f c_N\|f'\|_2^2/g^2\) below one half. Then the physical form has the decomposition

$$
\boxed{\qquad
q_0[P]=q_{\mathrm{rem}}[P]
+\kappa_f\sum_j\mathcal E_j(P).
\qquad}
\tag{4}
$$

The remainder retains a positive electric metric with a fixed fraction of the original one. Its change is confined to the disjoint packet intervals. Its free term, gauge transition, calibrated center convention and common scalar remain unchanged. In particular (4) is stronger than a coefficient comparison for a finite list of global Fourier modes: the removed directions are actual local electric smearings after the Gauss relation.

## The residual form has the same local refresh cost

Fix a unit Lie algebra element \(T\). Let \(S_j(g)\) be the packet in direction \(\operatorname{Ad}(g)T\), and set

$$
U_j(g)=e^{isS_j(g)},\qquad
\mathcal C_j(\rho)=\int_G U_j(g)\rho U_j(g)^*\,dg,
\qquad
\mathcal R_{j,t}=(1-t)\operatorname{id}+t\mathcal C_j.
\tag{5}
$$

Each packet has its own Haar integration and its own local anchor. A shared Haar variable across different intervals would be a different channel. For a positive physical amplitude \(P\), the actual variational output is \(\sqrt{\mathcal R_{j,t}(P^2)}\). Individual oriented amplitudes need not obey the residual Gauss constraint; only the twirled density and its square root are asserted physical.

The full local free/electric calculation in current-loop-refresh.md also bounds \(q_{\mathrm{rem}}\). Outside the refreshed interval, the channel intertwines every remaining electric variation and fixes its coefficient. The remainder metric is still positive there, so the square-root Hellinger contraction applies. In the refreshed interval, the upper local bound is inherited from the complete electric form. For the lower bound, the subtracted packet square satisfies

$$
\mathcal E_j(P)
\leq4\sum_a\varphi_P((S_j^a)^2),
\tag{6}
$$

and the accepted local current variance controls the right side by the same shifted local stress moment. Hence both signs of the local remainder are bounded by the same local stress and smooth electric-mean budget. The subtraction is a finite smooth packet square; it introduces no new ultraviolet scalar.

The remainder is convex under density mixing: its electric metric is positive, its radial Hellinger form remains positive, and its one-chiral terms are linear. Full-refresh cost followed by this convexity therefore gives, on the same uniform local-moment class as current-loop-refresh.md,

$$
q_{\mathrm{rem}}\!\left[
\sqrt{\mathcal R_{j,t}(P^2)}\right]
-q_{\mathrm{rem}}[P]
\leq C_{N,g,f,s}\,t.
\tag{7}
$$

Other packet channels fix the local stress in this interval and contract its electric-mean square. The disjoint iteration consequently yields

$$
\boxed{\qquad
q_{\mathrm{rem}}[P_{\boldsymbol t}]
-q_{\mathrm{rem}}[P]
\leq C_{N,g,f,s}\sum_jt_j,
\qquad
P_{\boldsymbol t}^2=\prod_j\mathcal R_{j,t_j}(P^2).
\qquad}
\tag{8}
$$

This is the energy estimate needed to retain, rather than spend, a selected current convexity gain. The scalar-current class is preserved because every current acts trivially on the Ramond Clifford multiplicity.

## Directional gain survives the physical Haar average

For a normal coefficient state \(\varphi\), write the canonical pairing as \(q_\varphi(A,A)\). For a Hermitian current with finite second moment, its Dirichlet form is

$$
\mathscr E_S(\varphi)
=2\bigl[\varphi(S^2)-q_\varphi(S,S)\bigr].
\tag{9}
$$

Use the admitted local normal/current form passage when the current is unbounded. Put \(S=S_j(g)\), \(\psi_g=\varphi\circ\operatorname{Ad}U_j(g)\), and \(\varphi_{t,g}=(1-t)\varphi+t\psi_g\). Since \(U_j(g)\) fixes its own current,

$$
\mathscr E_S(\psi_g)=\mathscr E_S(\varphi),
\qquad
D_g(t)=\mathscr E_S(\varphi)-\mathscr E_S(\varphi_{t,g})
=2\bigl[q_{\varphi_{t,g}}(S,S)-q_\varphi(S,S)\bigr]\geq0.
\tag{10}
$$

Let \(\mathscr E_{\mathrm{col}}=\sum_a\mathscr E_{S_j^a}\), and let \(\overline\varphi_t=\int\varphi_{t,g}\,dg\) be the physical twirled output state. The Wigner–Yanase convexity defect is a positive quadratic form in the current direction. A unit direction therefore has defect at most the sum over an orthonormal color basis. Convexity under the additional Haar mixture gives

$$
\begin{aligned}
\mathscr E_{\mathrm{col}}(\varphi)
-\mathscr E_{\mathrm{col}}(\overline\varphi_t)
&\geq\int_G D_g(t)\,dg\\
&\quad-t\int_G
\left[\mathscr E_{\mathrm{col}}(\psi_g)
-\mathscr E_{\mathrm{col}}(\varphi)\right]dg.
\end{aligned}
\tag{11}
$$

The last term is bounded in absolute value by \(C_{N,g,f,s}t\), using the same input/output local current second moments. Thus

$$
\boxed{\qquad
\mathscr E_{\mathrm{col}}(\varphi)
-\mathscr E_{\mathrm{col}}(\overline\varphi_t)
\geq\int_GD_g(t)\,dg-C_{N,g,f,s}t.
\qquad}
\tag{12}
$$

This avoids the false assertion that the Haar-averaged channel fixes a chosen color current. If \(\varphi\) is invariant under the common anchor group, covariance makes \(D_g(t)\) constant along the chosen adjoint orbit. No lower bound is lost by that averaging.

## Other packets preserve each selected decrease

For \(i\neq j\), the independently anchored channel \(\mathcal R_{i,t}\) fixes every \(S_j^a\) and \((S_j^a)^2\) and has these operators in its multiplicative domain. Canonical affinity increases under that channel while the corresponding second moment is unchanged. Hence it can only decrease \(\mathscr E_{S_j^a}\). The channels commute by disjoint even locality.

Consequently the final product output satisfies

$$
\mathcal E_j(P)-\mathcal E_j(P_{\boldsymbol t})
\geq\mathcal E_j(P)
-\mathcal E_j\!\left(
\sqrt{\mathcal R_{j,t_j}(P^2)}\right).
\tag{13}
$$

This comparison is channelwise. It does not replace the product refresh by a mixture of the original state with one globally rotated state, whose support behavior could differ.

Combining (4), (8) and (13) gives the exact useful form of the energy comparison:

$$
\boxed{\quad
q_0[P_{\boldsymbol t}]-q_0[P]
\leq C_{N,g,f,s}\sum_jt_j
-\kappa_f\sum_j
\left[\mathcal E_j(P)
-\mathcal E_j\!\left(
\sqrt{\mathcal R_{j,t_j}(P^2)}\right)\right].
\quad}
\tag{14}
$$

The required coefficient is now supplied by [square-root-support.md](square-root-support.md), equations (26)–(29). For a normal state \(\varphi\) with support \(p\), a self-adjoint affiliated packet \(S\), and \(\varphi(S^2)<\infty\), the condition \((1-p)S\xi_\varphi\neq0\) implies, for some fixed nonzero \(s\),

$$
D_g(t)\geq c_s\sqrt t
\qquad c_s>0,
\tag{15}
$$

for all sufficiently small positive \(t\), after decreasing \(c_s\). This follows from its strict positive liminf; the coefficient may initially be infinite, in which case any fixed positive lower coefficient can be used. The Haar correction in (12) and the physical residual cost in (14) are only of order \(t\).

The passage uses the actual canonical pairing on the retained core. For translated packets in a fixed bulk fraction of a large block, each packet has an exhausting translated protected neighborhood. The Petz squeeze therefore gives the same limiting current gain uniformly in those packet locations; the input state and local rotated states are translates of fixed states. The current second-moment approximation is the one in [canonical-primary-realization.md](canonical-primary-realization.md), rather than an assumed infinite trace-class amplitude.

## The physical current conclusion

Let \(\varphi\) be the anchored chiral coefficient lift of a translation-invariant neutral tangent state, and let \(p=s(\varphi)\). Its actual one-sided canonical block realization has vanishing excess energy density, the retained canonical pairings, and the local stress/electric moment budget needed in (7). Suppose one full smooth packet \(S\) had \((1-p)S\xi_\varphi\neq0\).

Choose \(s\) and then a fixed small \(t>0\) as in (15). Anchor invariance retains that gain through the independent color average. Put a positive density of translated packets in the protected bulk part of each block. Equations (12)–(14) imply

$$
\limsup_{R\to\infty}
\frac{q_0[P_{R,t}]-q_0[P_R]}R
\leq c_f\left(C_{N,g,f,s}t-\kappa_f c_s\sqrt t\right)<0
\tag{16}
$$

for sufficiently small fixed \(t\), where \(c_f>0\) is the packet density in that bulk fraction. Each output is an ordinary neutral physical positive amplitude in the original closed form domain. Since the input excess density tends to zero, (16) contradicts \(q_0[P_{R,t}]\geq E_*(R)\).

Consequently

$$
\boxed{\qquad
(1-p)S_f^a\xi_\varphi=0
\quad\text{for every admitted full smooth anchored current packet.}
\qquad}
\tag{17}
$$

No zero-mass-response assumption was used in this variational argument. If that response did vanish, (17) would coexist with the exact primary support code \(pUp=0\) established in canonical-primary-realization.md. The combined statements retain the actual gauge-linked chiral algebra.

For any bounded commutant element \(b'\), affiliation and (17) give

$$
(1-p)S_f^a b'\xi_\varphi=0.
\tag{18}
$$

This propagates the vector-domain statement to the commutant-cyclic dense subspace of \(p\mathcal H\). It does not prove that this subspace is an operator core for \(S_f^a\), or that the closure of its restriction equals the corresponding part of the already specified self-adjoint current. Thus neither \([p,e^{isS_f^a}]=0\) nor centrality in the current algebra is concluded. A core/domain upgrade, or a Ward argument using the form statement (17) directly, is the remaining step toward excluding the primary code.

A precise sufficient upgrade would be a dense domain \(\mathcal D_p\subset p\mathcal H\cap\operatorname{Dom}S\) that is invariant under \(S\) and consists of analytic vectors for \(S\). Nelson's analytic-vector criterion then makes the restricted operator essentially self-adjoint on \(p\mathcal H\); its resolvents agree with those of the already specified \(S\), so \(p\) reduces the unitary group. The available second moments and local normality do not construct this invariant domain. Even an exponential moment for \(\xi_\varphi\) alone would only make the commutant-cyclic vectors analytic for the ambient operator; it would not show that their iterates stay in \(p\mathcal H\). Such moment control could be an ingredient in a later domain argument, not a substitute for it.
