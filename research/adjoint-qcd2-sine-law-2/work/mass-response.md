# Mass response and a finite-time nonvanishing test

Date: 2026-10-29. This exploration does **not** establish a nonzero bilinear condensate for the specified regulator. It proves an affine-grade-uniform invariant-mass bound in the conformally embedded current model, gives a positive-spectral-measure test for nonvanishing using two finite Euclidean times, and establishes an obstruction to importing the historical light-front condensate calculations into the required circumference limit. These findings leave a specific dynamical estimate to prove rather than replacing it by anomaly matching.

## Fixed mass source

The source whose response is required is

$$
V_{M,L}=\partial_m H_{N,M,L}
=-\frac i2\sum_j(-1)^j\chi_j^AU_j^{AB}\chi_{j+1}^B.
$$

Its bulk density is $V_{M,L}/L$. The revised sector label is $k=p(r_0)-s_N$. The old unit's [mass-matching analysis](../../adjoint-qcd2-sine-law/work/mass-matching.md) distinguishes ultraviolet matching to the continuum bilinear from its nonzero infrared vacuum projection. That distinction still applies after correcting the sector origin.

The proposed continuum operator map identifies a current-primary bilinear with a nontrivial dimension-zero mass channel; see [Delmastro–Gomis, equations (1.7)–(1.9) and §2.4](https://arxiv.org/html/2211.09036). Its assertion of nontriviality is stronger than a symmetry assignment. Accepting that assertion already supplies a nonzero overlap in the proposed continuum description. Establishing it for the present regulator, with its ordered spectral limits, is the missing bridge. The source also distinguishes the classification of propagating massless modes from the completeness of the infrared vacuum sector and conditions the full coset description on identifying the deep infrared with strict strong coupling. Repeating the primary criterion without this bridge does not add a lower bound for the regulated observable.

## Conditional mass channel

Write the proposed vacuum mass response as

$$
\sigma(S)=g\kappa_Nu(S)+b,
\qquad S\subseteq\{1,\ldots,N-1\},
\tag{1}
$$

where $u(S)$ is the established conditional subset spectrum and $b$ is common to all vacua. The identification of its grading with the revised regulator sector, the existence and exhaustiveness of the branches, and the validity of minimizing their first responses remain hypotheses.

The [infrared matching note](infrared-matching.md) derives the sign reduction: odd rank gives the positive sine profile for either nonzero sign of $\kappa_N$, while at even rank sector nonnegativity rules out the negative sign. Thus the dynamical target here is $|\kappa_N|>0$; a separate sign assumption is unnecessary once the stated ordering input is available.

## Current-module invariant-mass bound

The positive current Hamiltonian in [Delmastro–Gomis–Yu, arXiv:2108.02202v2, equations (4.8), (4.18)–(4.19)](https://arxiv.org/pdf/2108.02202) admits a useful quantitative bound. Its derivation uses conformal embedding, rather than only excluding exactly zero eigenvectors. This is a result about the specified affine-current model; the identification with the regulator and its zero-mode sector remains open.

To keep normalization explicit, choose an orthonormal Lie-algebra basis with $f^{acd}f^{bcd}=2h^\vee\delta^{ab}$ and unitary affine modes obeying

$$
[J_r^a,J_s^b]=if^{ab}{}_cJ_{r+s}^c+kr\delta^{ab}\delta_{r+s,0},
\qquad (J_r^a)^\dagger=J_{-r}^a.
$$

The Sugawara zero mode in this normalization is

$$
L_0=\frac{C_0+2\sum_{r\geq1}J_{-r}^aJ_r^a}{2(k+h^\vee)},
\qquad C_0=\sum_aJ_0^aJ_0^a.
\tag{A1}
$$

This formula defines the current normalization used below. In particular, its coefficient applies to the halved fermion bilinear $J^a=\tfrac12:\psi t^a\psi:$; the coefficient multiplying the square of the unhalved bilinear is smaller by four, as in the source's Appendix A.1. Numerical coupling coefficients cannot be transferred between these conventions without also rescaling the current and invariant metric.

Let $V_\lambda$ be any positive-energy integrable affine module. Its highest-weight space has conformal weight

$$
h_\lambda=\frac{C_2(\lambda)}{2(k+h^\vee)}\geq0.
$$

At affine grade $n\in\mathbb Z_{\geq0}$, the total conformal weight is $K=h_\lambda+n$. A positive current mode lowers the grade by its integer index, so

$$
J_r^a\psi=0\quad(r>n),\qquad \psi\in V_\lambda[n].
\tag{A2}
$$

For $n\geq1$ define the positive current form

$$
\mathcal C=\sum_{r\geq1}\frac{J_{-r}^aJ_r^a}{r^2}.
$$

If the grade-$n$ vector transforms in a finite-dimensional zero-mode representation $\tau$, equations (A1)–(A2) give

$$
\begin{aligned}
\langle\psi,\mathcal C\psi\rangle
&=\sum_{r=1}^{n}\frac{\|J_r^a\psi\|^2}{r^2}\\
&\geq\frac1{n^2}\sum_{r=1}^{n}\|J_r^a\psi\|^2\\
&=\frac{(k+h^\vee)(h_\lambda+n)-C_2(\tau)/2}{n^2}\,\|\psi\|^2.
\end{aligned}
\tag{A3}
$$

All Casimirs in these equations use the same invariant metric. In particular, $C_2(\tau)$ is the representation of the **descendant vector**, not the primary Casimir $C_2(\lambda)$.

For a color singlet, $C_2(\tau)=0$. Multiplying (A3) by the total weight $K$ yields

$$
\boxed{
\langle\psi,L_0\mathcal C\psi\rangle
\geq(k+h^\vee)\left(\frac{h_\lambda+n}{n}\right)^2\|\psi\|^2
\geq(k+h^\vee)\|\psi\|^2.
}
\tag{A4}
$$

The two operators commute because $\mathcal C$ preserves $L_0$. A direct sum over grades and over the allowed primary modules retains the same lower bound. Null vectors have already been quotiented out in the unitary module, so they cause no exception. Nontrivial primary weights strengthen (A4); there is no assumption that the state belongs to the affine vacuum module.

The $n=0$ case is separate. All positive modes then vanish, and (A1) reduces to $(k+h^\vee)h_\lambda=C_2(\lambda)/2$. A singlet in a simple primary space requires $\lambda=0$ and $h_\lambda=0$. Such a vector is a vacuum of this current problem and is excluded from the propagating bound. At SU(N) adjoint level, $k=h^\vee=N$, so the dimensionless right side in (A4) is $2N$.

Here is the exact conversion for an explicitly normalized circle current Hamiltonian. On a null circle of length $\ell$, set

$$
\rho^a(x)=\frac1\ell\sum_{r\in\mathbb Z}J_r^ae^{2\pi irx/\ell},
\qquad
P^+=\frac{2\pi}{\ell}L_0,
\qquad
P^-=\alpha\int_0^\ell dx:\rho^a(-\partial_x^2)^{-1}\rho^a:,
\quad\alpha>0.
\tag{A5}
$$

The inverse derivative omits the zero mode, which is set to zero by the singlet constraint. Normal ordering both signs of the Fourier index gives

$$
P^-=\frac{\alpha\ell}{2\pi^2}\mathcal C,
\qquad
\mathsf M^2=2P^+P^-=\frac{2\alpha}{\pi}L_0\mathcal C.
$$

Therefore the nonvacuum singlet invariant-mass operator of (A5) satisfies

$$
\boxed{\mathsf M^2\geq\frac{2\alpha}{\pi}(k+h^\vee)I.}
\tag{A6}
$$

Here $\alpha$ is defined by (A5), rather than silently equated with the $g^2$ of the staggered input. The source's positive Coulomb kernel supplies the form of this operator. Matching its current density, gauge kinetic normalization and light-front Hilbert space to the regulated problem is still necessary before assigning (A6) a numerical coefficient in that problem's $g$ units.

The bound is independent of the affine grade or a grade cutoff. Thus the positive singlet invariant masses cannot accumulate at zero through higher grades within this current model. Any self-adjoint strong-resolvent limit on an identified nonvacuum singlet Hilbert space retains the lower bound. This does not assert such a limit or Hilbert-space identification for the original lattice model. Also, it bounds $2P^+P^-$; $P^-$ alone can tend to zero when $P^+$ tends to infinity. In a justified Lorentz-invariant representation, $P^0=(P^++P^-)/\sqrt2\geq\sqrt{2P^+P^-}$ transfers the mass bound to physical energy above its chosen vacuum.

Conformal embedding is needed when identifying $L_0$ in (A5) with the full free-fermion momentum generator. In a nonconformal embedding, an additional positive coset weight can carry momentum while the current module stays in its grade-zero singlet vacuum; $\mathcal C=0$ then correctly permits massless propagation. For adjoint SU(N), equality of the free-fermion and SU(N)$_N$ Sugawara tensors removes that propagating coset factor. It does not remove possible topological multiplicity or gauge zero modes.

### Momentum offset

If the light-front prescription uses $P^+=2\pi(L_0-h_*)/\ell$, set $K_{\mathrm{phys}}=h_\lambda+n-h_*$. The exact grade-$n$ estimate becomes

$$
\mathsf M^2\geq
\frac{2\alpha}{\pi}\frac{K_{\mathrm{phys}}}{n^2}
\left[(k+h^\vee)(h_\lambda+n)-\frac{C_2(\tau)}2\right],
\qquad K_{\mathrm{phys}}>0.
\tag{A7}
$$

For singlets with a module-specific subtraction $h_*=h_\lambda$, this is at least $2\alpha(k+h^\vee)/\pi$, since $K_{\mathrm{phys}}=n$. For any fixed nonnegative offset and a finite set of primary modules, a positive bound also survives on the positive-momentum singlets: when $n\geq2h_*$, the factor $K_{\mathrm{phys}}(h_\lambda+n)/n^2$ is at least $1/2$; the remaining positive-momentum grades form a finite set with positive minimum. The cases $K_{\mathrm{phys}}=0$ are excluded and require a separate zero-mode treatment. Thus changing a fixed vacuum momentum convention does not by itself invalidate the grade-uniform singlet estimate, but the actual convention must be specified.

### Zero-mode boundary

If an additional holonomy or fermion zero-mode space carries color, the full Gauss singlet need not satisfy $J_0^a\psi=0$ on the nonzero-mode current factor. Its color can instead be canceled by the additional factor. Then (A3) and (A7), with the **nonzero** descendant Casimir $C_2(\tau)$ retained, are the applicable estimates; (A4) cannot be used. At grade zero a colored primary has $\mathcal C=0$ exactly. Pairing it with a conjugate spectator can make a total singlet without producing a positive current energy.

Those zero-current-energy states may be part of the vacuum structure, but identifying them and their coupling to the holonomy Hamiltonian is additional work. They cannot simply be declared absent or massive. Likewise the mass bilinear couples left and right chiral sectors and may have zero matrix element between all current-model vacua even when (A6) holds. The lemma therefore supplies a quantitative propagating-gap ingredient, not a proof of a nonzero mass condensate or of the two-time inequality below.

There is a useful intermediate extension when the spectator color space is finite-dimensional. Let $\lambda$ range over a finite set of irreducible integrable modules and $\tau$ over a fixed finite list of allowed spectator-dual color representations. Set $a_0=k+h^\vee$ and $d_{\lambda\tau}=[C_2(\lambda)-C_2(\tau)]/2$. On grade $n\geq1$, the numerator in (A3) is

$$
s_{\lambda\tau}(n)=a_0n+d_{\lambda\tau}.
\tag{A8}
$$

On every nonzero occurring block this number is strictly positive. If it vanished, every positive current mode would annihilate that block; choosing a zero-mode highest-weight vector in it would produce another affine highest-weight vector at positive grade. That would generate a proper nonzero submodule, contradicting irreducibility. The null-vector quotient is essential to this argument.

Let $d_{\max}=\max_{\lambda,\tau}|d_{\lambda\tau}|$. For $n\geq\max\{1,2d_{\max}/a_0\}$, one has $s_{\lambda\tau}(n)\geq a_0n/2$, and therefore

$$
(h_\lambda+n)\langle\mathcal C\rangle\geq\frac{a_0}{2}
$$

on unit vectors in those blocks. Only finitely many positive grades remain. Their bounds $(h_\lambda+n)s_{\lambda\tau}(n)/n^2$ have a strictly positive minimum over the nonzero occurring blocks. Thus a grade-uniform positive invariant-mass bound exists also with any **fixed finite spectator color space**, after all grade-zero primary spaces have been excluded. The constant depends on that finite representation list. A fixed momentum offset is handled by the same large-grade estimate and finite remainder, restricting to $K_{\mathrm{phys}}>0$.

This extends the analytic estimate beyond current-factor singlets without overlooking the primary spaces. It does not cover an unrestricted holonomy representation space, a spectator representation list that grows with the cutoff, or interactions that mix the current-model primary space with its descendants. For the regulated theory, those possibilities need explicit treatment rather than an automatic application of the lemma.

## Positive spectral test at two finite times

There is a way to certify a nonzero vacuum projection without estimating a correlator all the way to infinite separation. The input needed is a gap and a quantitative inequality at two finite Euclidean times.

Let $H-E_0\geq0$, let $P$ be a ground projection of finite dimension $d$, and assume

$$
\operatorname{spec}(H-E_0)\subset\{0\}\cup[\Delta,\infty),\qquad \Delta>0.
$$

For a Hermitian observable $A$, suppose the positive-time correlation

$$
C(t)=\frac1d\operatorname{Tr}\bigl(PA e^{-t(H-E_0)}AP\bigr)
\tag{2}
$$

is finite for $t>0$. This permits an unbounded local field, suitably smeared in space, without assuming $C(0)<\infty$. The spectral theorem gives

$$
C(t)=C_\infty+\int_{[\Delta,\infty)}e^{-tE}\,d\mu(E),\qquad
C_\infty=\frac1d\operatorname{Tr}[(PAP)^2],\qquad d\mu\geq0.
\tag{3}
$$

For $0<t_1<t_2$, put $r=e^{-\Delta(t_2-t_1)}$. Since $e^{-(t_2-t_1)E}\leq r$ on the positive-energy support,

$$
C(t_2)\leq rC(t_1)+(1-r)C_\infty.
$$

Hence

$$
\boxed{
C_\infty\geq
\max\left\{0,\frac{C(t_2)-rC(t_1)}{1-r}\right\}.
}
\tag{4}
$$

The same proof applies in a bulk GNS representation with a chosen stationary vacuum mixture: use the positive spectral measure of $A$ and the Hamiltonian in that representation. A gap alone does not ensure that the numerator in (4) is positive. That strict inequality is exactly the additional dynamical information required.

For application, choose $A$ as a spatially smeared continuum limit of the actual mass density, with smearing integral one. Use the full correlation in the chirally symmetric vacuum mixture; subtracting the connected part separately in each pure vacuum would remove the condensate contribution being sought. If (1) holds and the mixture is uniform over the $2^{N-1}$ subset vacua, then the common identity part may be removed and

$$
C_\infty=\frac N2g^2\kappa_N^2.
\tag{5}
$$

Indeed the independent signs $2\mathbf1_{j\in S}-1$ have zero pair correlations and $\sum_j\sin^2(\pi j/N)=N/2$.

A lower bound $[C(t_2)-rC(t_1)]/(1-r)\geq bg^2$ with $b>0$ would therefore imply

$$
|\kappa_N|\geq\sqrt{\frac{2b}{N}}.
\tag{6}
$$

All times can be chosen of order $g^{-1}$. Positive time separation avoids the equal-time ultraviolet norm that obstructed the earlier bounded-perturbation approach. To apply (4) after the prescribed limits, one must still construct the correlators, control the gap in the limiting representation, identify its vacuum mixture, and prove the strict finite-time inequality. No such inequality is established here. Equation (4) provides a concrete target for analytic current-algebra or functional-integral bounds; it is not a lattice-numerical proposal.

## Twisted mass insertion and derivative order

At SU(2), the one-site translation exchanges the two revised sectors and sends $m$ to $-m$. At every finite cutoff it follows that their thermal partition functions satisfy $Z_0(\beta,m)=Z_1(\beta,-m)$. Define

$$
W_0=Z_0+Z_1,\qquad W_1=Z_0-Z_1,
\qquad
\mathfrak D_\beta(m)=-\beta^{-1}\log\frac{Z_1}{Z_0}.
$$

Since $W_1(0)=0$ and $W_0'(0)=0$, the exact identities are

$$
\mathfrak D_\beta(m)=\frac2\beta\operatorname{artanh}\frac{W_1(m)}{W_0(m)},
\qquad
\mathfrak D_\beta'(0)=\frac2\beta\frac{W_1'(0)}{W_0(0)}.
\tag{7}
$$

The right side is a single mass insertion in the center-twisted trace. A lower bound on $W_1'(0)/[\beta L W_0(0)]$ would directly address an extensive first response, subject to the derivative-order qualification below. Merely proving that the numerator is positive at every finite volume is insufficient: it may grow subextensively or be supported only by excited states.

There is also a finite-volume issue before any ultraviolet limit. If a sector's massless ground space is degenerate, then

$$
\lim_{\beta\to\infty}\partial_m[-\beta^{-1}\log Z_k(\beta,m)]_{m=0}
=\frac{\operatorname{Tr}(P_kV)}{\operatorname{Tr}P_k},
$$

whereas

$$
\partial_{m+}E_k(0)=\lambda_{\min}(P_kVP_k).
\tag{8}
$$

Thus a thermal mass-insertion calculation computes an average unless nondegeneracy, scalar action on the ground space, or an appropriate phase selection is proved. This is particularly relevant at odd rank: one-site translation preserves each sector and makes every finite-temperature $Z_k(m)$ even, while the zero-temperature ground energy may still have a cusp through degenerate vacuum selection. Vanishing first derivatives of finite-temperature traces do not disprove the proposed one-sided bulk slope.

## Historical light-front formula

Some early SU(2) papers appear to provide an analytic value of the missing condensate. Their explicit expressions do not survive the required bulk limit as written.

[Pinsky–Mohr, hep-th/9610007, equation (43)](https://arxiv.org/html/hep-th/9610007), and [Pinsky, hep-th/9612073, equation (115)](https://arxiv.org/html/hep-th/9612073), express their null-circle condensate in terms of normalized holonomy wavefunctions as

$$
\Sigma_L=-\frac{\sin\theta}{2\sqrt2\,L}
\int_{-1}^{0}\zeta_L(Z)\zeta_L(-Z-1)\,dZ.
\tag{9}
$$

Reflection $Z\mapsto-Z-1$ preserves the interval and its measure. Cauchy–Schwarz therefore gives, independently of how the wavefunction depends on $L$,

$$
\left|\int_{-1}^{0}\zeta_L(Z)\zeta_L(-Z-1)\,dZ\right|\leq1,
\qquad
|\Sigma_L|\leq\frac1{2\sqrt2\,L}.
\tag{10}
$$

Changing the normalized wavefunction's shape cannot cancel the explicit $L^{-1}$. A finite bulk result requires a contribution or normalization outside (9). The first source discusses possible small-$p^+$ singularities without deriving the needed correction; the second distinguishes null periodicity from a spacelike circumference and limits its calculation to an initial-surface intersection.

The later [McCartor–Robertson–Pinsky, hep-th/9612083v2, equation (160) and §IX–X](https://arxiv.org/html/hep-th/9612083) obtains $\Sigma_L=\pm1/(\sqrt2 L)$ in a related treatment. It explicitly associates the vanishing limit with null-plane infrared regulation and discusses why the Schwinger-model remedy is unavailable for its non-Abelian calculation. These results are useful diagnostics of light-front zero-mode sensitivity; they are not counterexamples to the spacelike Hamiltonian in the present input.

[Smilga, hep-th/9402066v2, §4](https://arxiv.org/html/hep-th/9402066), formulates the low-temperature condensate through a derivative of a topologically nontrivial partition function divided by volume and the trivial-sector partition function. Its estimate of order $g$ at low temperature uses dimensional and bosonization arguments; the high-temperature semiclassical expansion is not controlled there. The bosonization normalization used to obtain the bilinear value presupposes a nonzero normalized matrix expectation. Neither that formula nor the existence of fermion zero modes supplies the missing volume-uniform lower bound in (7).

## Result boundary

The current-module estimate (A4) is uniform across every primary module and every positive affine grade in its color-singlet subspace. Its finite-spectator extension retains a positive bound after excluding the grade-zero primary space; unrestricted holonomy charge remains outside that result. No identification of this auxiliary light-front spectrum with the specified staggered spectral limits has been proved.

The sign ambiguity is now unnecessary at odd rank and is conditionally resolved by sector nonnegativity at even rank. The substantive dynamical question remains nonzero overlap of the actual staggered source with the proposed vacuum mass channel. Equation (4) reduces that question to a strict inequality between two finite-time correlators once a suitable continuum gap is available. Equation (7) gives a complementary SU(2) defect-insertion target but requires phase-selection and limit control. The old positivity/anomaly countermodel remains applicable, so none of these reductions alone proves the conjecture.
