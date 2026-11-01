# The vacuum atom and positive null momentum

Status: exact spectral statements identifying what a physical light-front comparison would have to retain. On the actual cup's cyclic mass channel, the inherited stationary ergodic ground decomposition already makes its spatially averaged mass vector a zero-energy vector. A stronger whole-representation identity follows under positive-energy Poincaré covariance. A nonzero-momentum current bound does not establish that covariance, does not exclude the opposite massless null ray by itself, and does not determine the vacuum mass-channel weight. No physical gap or positive condensate is claimed.

The purpose is narrower than constructing null quantization. The [mass-branch selection criterion](mass-branch-selection.md) measures coupling to additional *spatially invariant* source vectors. The general lemma below identifies that projection under a spacetime-symmetry hypothesis, while the subsequent cyclic-channel argument obtains the needed zero-energy statement directly from the inherited ground-state disintegration. The later estimates show precisely which part is invisible to positive-null-momentum calculations.

## Spatial invariance and the vacuum subspace

Let \(H,P\) be strongly commuting self-adjoint translation generators with joint spectrum in \(h\geq|p|\), and let \(U(\eta)\) be strongly continuous boosts satisfying their joint spectral covariance. Write

$$
\Pi_{\rm sp}=\mathbf1_{\{0\}}(P),
\qquad
\Pi_0=\mathbf1_{\{(0,0)\}}(H,P).
$$

Then

$$
\boxed{\qquad \Pi_{\rm sp}=\Pi_0.\qquad}
\tag{1}
$$

To prove this, take \(\psi\in\operatorname{Ran}\Pi_{\rm sp}\) and put \(\varphi=\mathbf1_{(0,\infty)}(H)\psi\). It still has spatial momentum zero. For every \(\eta\neq0\), the joint spectral support of \(U(\eta)\varphi\) has spatial momentum \(\pm\sinh\eta\,h\), where \(h>0\). It therefore has no spectral atom at spatial momentum zero. Consequently

$$
\langle\varphi,U(\eta)\varphi\rangle=0
\qquad(\eta\neq0).
$$

Strong continuity at \(\eta=0\) forces \(\varphi=0\). The reverse inclusion is immediate, and the forward-cone condition also gives \(\ker H\subseteq\ker P\). The proof uses spectral projections, not a common domain for the boost generator and the unbounded translations.

This excludes a normalizable, nonzero-energy vector with exactly zero spatial momentum in such a representation. It does not exclude the usual massive continuum at momentum near zero. It also does not force a one-dimensional vacuum subspace: degenerate vacuum vectors and direct sums of vacuum phases are retained.

For a Poincaré-covariant Stinespring source of a neutral minimizing phase, equation (1) would replace the spatial invariant projection in mass-branch-selection.md by \(\Pi_0\). The cup-image projection must still be removed there. Thus the desired vanishing would be a statement about the mass channel into *additional vacuum vectors*, not a consequence of positivity of the excitation spectrum.

## The actual mass channel needs no boost hypothesis

There is a narrower conclusion using data already available for the physical tangent maps. Let \(\eta=x_0\circ\Phi_\lambda\) be the translation-invariant cup output. The inherited [ground disintegration](../../adjoint-qcd2-sine-law-2/work/tangent-ground.md), with its reblocking refinement recorded in the preceding unit's status, resolves \(\eta\) into spatially ergodic **stationary ground states** \(y\). Let \(\tau_t\) and \(\sigma_x\) be commuting time and space translations. Use their covariant implementation in the cyclic source representation of \(\eta\), and write \(\Omega_\eta=V\Omega_{x_0}\).

For a bounded mass-band test \(B_Q\), put \(C_t=\tau_t(B_Q)-B_Q\). Every component has \(y(C_t)=0\). The same spatial mean-ergodic formula used in the branch-variance theorem gives

$$
\left\|\Pi_{\rm sp}\pi_{\rm s}(C_t)\Omega_\eta\right\|^2
=\int |y(C_t)|^2\,d\mu_\eta(y)=0.
\tag{1a}
$$

Norm-local approximants can be used before this equality for the energy-smoothed physical test. Since time and space translations commute, (1a) implies

$$
e^{itH_{\rm s}}\Pi_{\rm sp}\pi_{\rm s}(B_Q)\Omega_\eta
=\Pi_{\rm sp}\pi_{\rm s}(B_Q)\Omega_\eta
\qquad(t\in\mathbb R).
\tag{1b}
$$

Thus the spatially averaged source mass vector has zero energy. The cup-image projection \(P_V=VV^\dagger\) reduces time translations by covariance, so its additional component also has zero energy:

$$
\boxed{\quad
(I-P_V)\Pi_{\rm sp}\pi_{\rm s}(B_Q)V\Omega_{x_0}
\in\ker H_{\rm s}\cap\ker P_{\rm s}.
\quad}
\tag{1c}
$$

The limiting squared norm in the branch-variance criterion is therefore already a coupling to additional **ground vectors** on this cyclic mass channel. Neither Lorentz covariance nor a uniform excitation gap is needed for that conclusion. This uses stationary ground components, not only positivity of the Hamiltonian or an arbitrary spatially invariant state. It does not assert a whole-representation identity between \(\ker P\) and \(\ker H\), nor exclude zero-energy vectors with nonzero spatial momentum elsewhere in the representation.

## The separate zero-null-momentum issue

Use the convention

$$
P^\pm=\frac{H\pm P}{\sqrt2},
\qquad
M^2=2P^+P^-.
\tag{2}
$$

A bound for \(M^2\) on \(\{P^+>0\}\) leaves \(\ker P^+\) uncontrolled. This kernel can contain the left-moving massless ray \(P^+=0,P^->0\), in addition to \(\Pi_0\). Proper boosts preserve that ray. Neither equation (1) nor a positive-current estimate restricted to \(P^+>0\) removes it.

Accordingly, applying a positive-null-momentum current bound to the full physical mass channel requires two identifications: completeness on the positive \(P^+\) part, and control of the remaining zero-null-momentum subspace. An opposite-chirality bound, together with its own physical identification, is one possible way to address the latter. Declaring \(\ker P^+\) to be a finite vacuum multiplicity would assume the missing statement.

## A quantitative low-momentum extraction estimate

Suppose, additionally, that a *physical* invariant-mass gap holds on the entire nonvacuum subspace:

$$
2P^+P^-\geq\Delta^2(I-\Pi_0),
\qquad \Delta>0.
\tag{3}
$$

The assertion includes exclusion of both nonzero null rays. For any \(s>0\) and any vector in the indicated moment domain, joint spectral calculus gives

$$
\boxed{\quad
0\leq
\|\mathbf1_{[0,\varepsilon]}(P^+)\psi\|^2
-\|\Pi_0\psi\|^2
\leq
\left(\frac{2\varepsilon}{\Delta^2}\right)^s
\langle\psi,(P^-)^s\psi\rangle.
\quad}
\tag{4}
$$

Indeed, on the relevant nonvacuum spectral set, \(P^-\geq\Delta^2/(2\varepsilon)\). The usual spectral Markov bound proves (4). A fixed upper energy cutoff gives the stronger exact separation

$$
\mathbf1_{[0,\varepsilon]}(P^+)
\mathbf1_{[0,E]}(H)
=\Pi_0
\qquad
\text{if }2\sqrt2\,\varepsilon E<\Delta^2,
\tag{5}
$$

since \(P^-\leq\sqrt2 H\). Equality in (5) is understood on the same representation, whose vacuum energy has been subtracted.

For a bounded mass-band test \(B_Q\), an invariant vector \(\Omega\), and \(t>0\), take \(\psi=e^{-tH}B_Q\Omega\). The vacuum component is unchanged by this energy smoothing. With \(s=1\),

$$
\langle\psi,P^-\psi\rangle
\leq\frac{\sqrt2}{2et}\,\|B_Q\Omega\|^2,
$$

so the right side of (4) is bounded by \(\sqrt2\varepsilon\|B_Q\Omega\|^2/(et\Delta^2)\). This is a controlled way to isolate an already-defined vacuum projection from low null momentum, if (3) and the physical operator identification are available. It is not a positive lower bound on that projection. The mass-band removal must retain its own uniform estimates; the norm of an unbounded point field cannot be inserted into this formula.

For the cup criterion, let \(P_V=VV^\dagger\) reduce the source translation generators and use \(\psi=(I-P_V)e^{-tH_{\rm s}}B_QV\Omega\). Equation (1) identifies \(\|\Pi_0\psi\|^2\) with the fixed-band source variance in mass-branch-selection.md. Equation (4) then estimates its extraction error by the same low-null-momentum window. The energy smoothing does not change that variance, but the gap estimate still leaves its actual value undetermined.

## What the null two-point restriction discards

The information loss can be seen directly from a scalar mass-channel spectral measure. Assume for this paragraph a Poincaré-invariant vector and a Hermitian scalar field with a positive two-point spectral representation. Write its vacuum coefficient as

$$
a_0=\|\Pi_0\mathcal M(0)\Omega\|^2,
$$

interpreted with a fixed spacetime smearing whenever the point field is distributional. In an ergodic vacuum it is the squared one-point value; in a nonergodic cup output it can also contain vacuum variance. The positive invariant-mass contribution has the form

$$
W(x^+,x^-)
=a_0+
\int_0^\infty\rho(ds)
\int_0^\infty\frac{dp^+}{4\pi p^+}
\exp\left[-i\left(p^+x^-+\frac{s}{2p^+}x^+\right)\right].
\tag{6}
$$

For a precise null-limit calculation first restrict \(s\) to a compact interval \([s_0,s_1]\subset(0,\infty)\), where the positive spectral measure is finite. This is a spectral diagnostic, not an identification of a local truncated theory. Smear \(x^-\) with a Schwartz function \(f\), and smear \(x^+\) with \(\delta^{-1}g(x^+/\delta)\), where \(\widehat g(0)=1\). Its positive norm form is

$$
a_0|\widehat f(0)|^2+
\int_{s_0}^{s_1}\rho(ds)
\int_0^\infty\frac{dp^+}{4\pi p^+}
|\widehat f(p^+)|^2
\left|\widehat g\!\left(\frac{\delta s}{2p^+}\right)\right|^2.
\tag{7}
$$

For \(\widehat f(0)=0\), the integrand has an integrable bound at both endpoints of the \(p^+\) integral. Dominated convergence then gives

$$
\boxed{\quad
\lim_{\delta\downarrow0}(7)
=\rho([s_0,s_1])
\int_0^\infty\frac{dp^+}{4\pi p^+}|\widehat f(p^+)|^2.
\quad}
\tag{8}
$$

The entire vacuum atom has disappeared. Even the distribution of positive invariant masses inside the band has disappeared: only its total weight remains. Test functions supported away from \(p^+=0\) have the same property. A positive lower bound on the masses in that band therefore supplies no missing vacuum mass coefficient.

This mechanism is the two-dimensional scalar specialization of the distinction between the local algebra and the Schlieder–Seiler light-front algebra discussed by [Herrmann–Polyzou, arXiv:1502.01230](https://arxiv.org/abs/1502.01230), and in [Polyzou–Herrmann, arXiv:1601.01945, §§3–4](https://arxiv.org/html/1601.01945v1#S3). Those sources place dynamical information in the map embedding local fields into the null algebra. They do not provide that map for the present gauge theory.

Removing the invariant-mass band in (8) is not automatic. For a composite mass density the full positive measure can have infinite total weight, and the formal null restriction then has an ultraviolet divergence even when \(\widehat f\) vanishes near zero. Moreover, for \(\widehat f(0)\neq0\), the positive \(p^+\) integral itself has the null infrared singularity. A renormalized local mass source must therefore be matched before its null expression is used; discarding or subtracting this divergence does not reconstruct \(a_0\).

## Consequence for the current route

The positive-current inequality sought in [continuum-mass-channel.md](continuum-mass-channel.md) can control excitations only after a physical null representation and its completeness have been established. The present statements sharpen the remaining work:

* The inherited stationary ground disintegration already puts the spatially averaged cup mass vector in the joint zero-energy/momentum space. Strong physical source Poincaré covariance would establish the broader projection identity (1).
* A physical mass gap and an energy-filtered local-source embedding would make that projection accessible through the quantitative window bound (4), while retaining the \(P^+=0\) sector explicitly.
* Neither the gap nor the restricted null two-point functional forces its weight to be nonzero or to lie solely in the cup image. The vacuum atom is exactly annihilated by the null test class in (8).

Thus the remaining mass-channel datum is a local-to-null embedding that controls the zero-null-momentum extension of the centered mass operator, together with its vacuum matrix element. The positive-momentum current Hamiltonian alone cannot determine that datum. These are analytic limitations of the proposed route, not a counterexample to the specified sine-law proposition.
