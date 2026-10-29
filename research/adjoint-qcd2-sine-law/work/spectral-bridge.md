# Spectral bridge to the small-mass law

Date: 2026-10-29. Status: elementary exact reduction and conditional variational theorem; the specified conjecture remains unresolved.

The [subsequent sector-convention analysis](sector-convention.md) changes the expected even-rank application: infrared category labels with a positive-heavy neutral origin must be shifted before subtracting the input's bare link-zero sector. The variational and ultraviolet estimates below are unaffected; the low-rank condensate illustration is only a minimization calculation in its supplied labeling.

## Scope

This note follows the exact Hamiltonian and order of limits in [the input proposition](../input/66-adjoint-qcd2-sine-law.md). It does not assume that a continuum theory defined by another regulator agrees with these spectral limits. The purpose is to separate the remaining continuum construction problem from the mass-response problem and to state precisely what condensate information would suffice.

The direct calculations below are original derivations for this record. The physical interpretation of vacuum condensates as first-order energy shifts is established background; see [Komargodski–Ohmori–Roumpedakis–Seifnashri, §6](https://arxiv.org/html/2008.07567v2#S6). No claim of novelty is made for the general variational facts.

## Exact scaling reduction

Let $x=m/g$ and $\ell=gL$. The Hilbert space, Gauss constraint and flux label at fixed even $M$ are independent of $m,g,L$. Since the lattice spacing at circumference $\ell$ is $a'=ga$, direct substitution gives the operator identity

$$
H_{N,M,L}(m,g)=gH_{N,M,gL}(m/g,1).
$$

Both sides have the same self-adjoint form domain. The electric coefficient on the right is $ga'/2=g^2a/2$, while its hopping coefficient is $g[(a')^{-1}+(-1)^jx]/2=[a^{-1}+(-1)^jm]/2$. Consequently, for every finite regulator,

$$
E_{N,p}(M,L;m,g)=gE_{N,p}(M,gL;x,1).
$$

Writing $\Delta_{N,p}(L;m,g)$ for the continuum energy difference, whenever that limit exists, gives

$$
\Delta_{N,p}(L;m,g)=g\Delta_{N,p}(gL;x,1).
$$

The same fixed-$M$ identity proves equivalence of existence of these two limits; no approximation or change of cutoff subsequence is involved. As $L$ runs to infinity through positive real values, $gL$ does too. Thus

$$
T_{N,p}(m,g)=g^2t_{N,p}(m/g),\qquad t_{N,p}(x):=T_{N,p}(x,1),
$$

again with equivalent existence. In particular,

$$
\frac{T_{N,p}(m,g)}{gm}=\frac{t_{N,p}(x)}x.
$$

It suffices to construct the required limits at $g=1$. This is exact scaling of the specified cutoff theory, stronger than dimensional analysis of a presumed continuum action.

There is a useful simplification of the positivity obligation. Suppose all required energy limits exist at $g=1$ for $0<x<\delta$, and suppose

$$
\lim_{x\downarrow0}\frac{t_{N,p}(x)}x=b_p>0
$$

for every nonzero sector. For each $p$, choose $\delta_p>0$ such that $t_{N,p}(x)/x>b_p/2$ on $0<x<\delta_p$. Since $N$ is fixed and there are only $N-1$ sectors, their minimum with $\delta$ is positive. The original strict-positivity clause then follows for every $g>0$ from scaling. Therefore an independent proof of positivity is unnecessary once existence on a common interval and the positive leading slopes are established. This does not remove the existence obligation.

## Finite-regulator response

At fixed $N,M,L,g$, write

$$
H(m)=H(0)+mV,\qquad V=-\frac i2\sum_j(-1)^j\chi_j^AU_j^{AB}\chi_{j+1}^B.
$$

The operator $V$ is bounded and preserves each flux sector. The sector ground energy is the infimum of affine functions of $m$, and is therefore concave and Lipschitz. If $P_p$ projects onto its ground eigenspace at $m=0$, bounded degenerate perturbation theory gives

$$
\partial_{m+}E_p(0)=\lambda_{\min}(P_pVP_p),\qquad
\partial_{m-}E_p(0)=\lambda_{\max}(P_pVP_p).
$$

The electric operator on the compact product gauge group has compact resolvent; restriction to a nonempty invariant sector and addition of a bounded term retain discreteness and finite ground multiplicity, which justify this statement. A vacuum expectation in an arbitrary vector in $\operatorname{ran}P_p$ is not necessarily the positive-mass derivative. The mass perturbation selects the smallest eigenvalue.

With the source normalization $\{\chi_j^A,\chi_k^B\}=\delta_{jk}\delta^{AB}$, put $D=N^2-1$. At a fixed gauge configuration, rotate the fermions at site $j+1$ by the orthogonal adjoint matrix $U_j$. Each $i\chi_j^A(U_j\chi_{j+1})^A$ has norm $1/2$, so the triangle inequality gives

$$
\|V\|\leq\frac{MD}{4},\qquad
\frac{|E_p(m)-E_p(m')|}{L}\leq\frac{D}{4a}|m-m'|.
$$

The bound remains valid after restricting to the Gauss-law subspace. Its divergence as $a\to0$ is decisive: elementary bounded perturbation theory provides no uniform control of the continuum mass response. Also, a difference of two concave sector energies need not be concave.

Even a uniformly Lipschitz, uniformly convergent family of concave energy densities can lose its derivative at the origin. For $\varepsilon>0$, define

$$
f_\varepsilon(m)=-\sqrt{m^2+\varepsilon^2}+\varepsilon.
$$

Then $f_\varepsilon'(0)=0$, $|f_\varepsilon'|\leq1$, and $f_\varepsilon\to-|m|$ uniformly on the real line, but

$$
\lim_{m\downarrow0}\frac{\lim_{\varepsilon\downarrow0}f_\varepsilon(m)}m=-1.
$$

Thus a limiting table of finite-volume derivatives does not by itself determine the derivative after the volume limit. This is an illustrative analytic family, not a counterexample to the QCD conjecture.

## Near-vacuum variational theorem

The following elementary theorem makes the necessary mass-selection condition explicit without postulating a spectral gap.

Let $\mathcal S$ be a nonempty set of admissible states, with finite real numbers $e(s),v(s)$, and let

$$
e_*:=\inf_{s\in\mathcal S}e(s)>-\infty,\qquad
f(m):=\inf_{s\in\mathcal S}\{e(s)+mv(s)\}.
$$

Assume that for constants $C,c\geq0$,

$$
v(s)\geq-C-c[e(s)-e_*]\quad\text{for all }s.
$$

This one-sided energy bound ensures that high-energy states cannot exploit arbitrarily negative mass expectation at fixed small positive $m$. Define

$$
q(\epsilon):=\inf\{v(s):e(s)-e_*\leq\epsilon\},\qquad
q_*:=\lim_{\epsilon\downarrow0}q(\epsilon).
$$

The limit exists by monotonicity; assume here that it is finite. Then

$$
\boxed{\displaystyle \lim_{m\downarrow0}\frac{f(m)-e_*}{m}=q_*.}
$$

**Proof.** Choose a state with $e(s)-e_*\leq m^2$ and $v(s)\leq q(m^2)+m$. It gives

$$
\frac{f(m)-e_*}{m}\leq q(m^2)+2m,
$$

so the upper limit is at most $q_*$. Fix $\epsilon>0$. For states with $e(s)-e_*\leq\epsilon$, the same quotient before taking the infimum is at least $q(\epsilon)$. For all other states and $m<1/c$ when $c>0$, it is at least

$$
\left(\frac1m-c\right)\epsilon-C.
$$

The infimum is bounded below by the smaller of these two numbers. Taking $m\downarrow0$ gives a lower limit at least $q(\epsilon)$, and then taking $\epsilon\downarrow0$ proves the result. If $c=0$, the restriction $m<1/c$ is omitted.

The slope is therefore the least mass expectation among states approaching the massless energy-density minimum. It need not equal the least expectation among exactly minimizing states unless a compactness or stability condition rules out escaping sequences.

For example, let one exact minimizer have $(e,v)=(0,0)$ and let a sequence of further states have $(e,v)=(1/n,-1)$. The only exact minimizer has $v=0$, while $f(m)=-m$ for every $m>0$ and $q_*=-1$. This example has a bounded perturbation density. It isolates the missing stability statement; it does not describe the QCD spectrum.

A sufficient compactness criterion is that near-minimizing states admit convergent subsequences, $e$ is lower semicontinuous, and $v$ is continuous along those subsequences. Then a sequence approaching $q_*$ has an exact minimizing limit with that value, so

$$
q_* = \min_{e(s)=e_*}v(s).
$$

At a fixed spatial cutoff, local bounded observables and compact state spaces often permit such a route. For the continuum bilinear density, the required continuity and energy bound are additional work, because the operator is unbounded and renormalized. A continuum mass gap by itself is not the statement of those bounds.

## Conditional application to the proposition

At $g=1$, a sufficient bridge consists of the following claims.

1. The exact finite-circle energy differences have continuum limits for every $L>0$ and $m$ in an interval $0<m<\delta$. Their infinite-circle energy densities exist in the specified order.
2. After a common sector-independent scalar vacuum subtraction, the resulting sector energy densities admit the variational description of the theorem, using the actual mass operator and admissible states of this regulator's continuum limit. Any additional common scalar depending on $m$ cancels in sector differences and need not be differentiated separately.
3. The massless minima have the same energy density $e_*$, and the near-vacuum envelopes are finite and satisfy

    $$
    q_{p,*}-q_{0,*}=c_N\sin(\pi p/N),\qquad c_N>0.
    $$

The theorem then gives $t_{N,p}(m)=m(q_{p,*}-q_{0,*})+o(m)$, and the exact scaling and positivity arguments prove the whole displayed sine-law conclusion. These are sufficient conditions, not claims already proved for this Hamiltonian. In particular, claim 1 cannot be inferred from a finite-dimensional TQFT calculation.

If a proposed IR model supplies finitely many condensates $\sigma_{p,\alpha}$, claim 3 can be split into two tasks: prove that all near-vacuum limits have condensates in the closed convex hull of the $\sigma_{p,\alpha}$, with the relevant minima realized; then compute $\min_\alpha\sigma_{p,\alpha}-\min_\alpha\sigma_{0,\alpha}$. Convex mixtures and dilute interfaces do not lower the least listed condensate. An unrecognized limiting phase could. This gives a concrete meaning to completeness of the massless vacuum list for the present question.

One should preserve normalization when using a source's $\langle\bar\psi\psi\rangle$: the quantity required here is the derivative of the displayed Hamiltonian with respect to its own $m$, per unit physical length. A common positive conversion factor can be absorbed into $c_N$; its sign cannot, because the reference sector and positive mass direction are fixed.

For illustration, [the SU(4) condensate pattern in equation (4.2) of the 2026 study](https://arxiv.org/html/2601.16262v1#S4.SS1), with a common positive factor $A$, has sector minima

$$
A(-1-\sqrt2,\,-1,\,1-\sqrt2,\,-1).
$$

Subtracting the $p=0$ minimum gives $A(0,\sqrt2,2,\sqrt2)$, the sine pattern with $c_4=2A$. This verifies the minimization algebra for those supplied numbers. It leaves the common factor's nonzero value, regulator identification, completeness and limiting argument outside the calculation.

## Literature boundary and next step

The [2026 infinite-lattice study, §5](https://arxiv.org/html/2601.16262v1#S5), explicitly leaves an analytic explanation of non-invertible symmetry restoration unresolved. Its vacuum analysis supports the physical picture but uses an infinite lattice followed by extrapolation in lattice spacing, whereas the input first removes the cutoff at fixed circumference. No equality of these orders follows from the envelope theorem.

A search on 2026-10-29 found a paper later than the input's 2026-10-09 audit: [Trittmann, *Remarks on the Parameter Dependence of QCD2A*, arXiv:2610.25567v1, submitted 2026-10-18](https://arxiv.org/html/2610.25567v1). Its subject is light-cone spectral dependence on color rank and large constituent mass. Its introduction explains that generic light-cone quantization based on the trivial Fock vacuum does not access the other theta sectors. It supplies no solution of the stated small-mass spectral-limit problem. This targeted search is evidence about the consulted literature, not a proof of global absence of a result.

The most useful further analytic target for this route is a sector-uniform bound on renormalized mass-density expectations in states of small excess massless energy density, together with an identification of all their limiting condensates. Such a result would directly address the envelope $q_{p,*}$; another evaluation of a finite-volume ground-state derivative would not.

## Ultraviolet obstruction to the direct envelope route

Further exploration shows that the affine variational hypothesis above is too strong to assume for a continuum fermion mass operator, even in a simple gapped free theory. This does not invalidate the abstract theorem; it changes the most practical route to its application. A common scalar vacuum subtraction cancels from sector differences, but does not automatically produce a continuum Hamiltonian family with a common affine quadratic form domain and a cutoff-uniform relative bound on its linear perturbation.

Here is an explicit calculation. Consider two free Majorana species with masses $+\mu$ and $-\mu$, where $\mu>0$, and perturb both masses by $m$. The unperturbed bulk theory is local, has a gap $\mu$, and has a unique bulk vacuum. The opposite signs are chosen so the expectation of the total mass perturbation at $m=0$ cancels exactly between species. Put a momentum cutoff $\Lambda$, and define

$$
F_\Lambda(q)=\int_0^\Lambda\sqrt{k^2+q^2}\,dk,\qquad A=\frac1{2\pi}.
$$

With the usual Majorana zero-point normalization, the ground energy per length is

$$
e_\Lambda(m)=-A[F_\Lambda(\mu+m)+F_\Lambda(\mu-m)].
$$

Let

$$
I_\Lambda:=F_\Lambda''(\mu)=\operatorname{arsinh}(\Lambda/\mu)-\frac\Lambda{\sqrt{\Lambda^2+\mu^2}}
=\log(2\Lambda/\mu)-1+o(1).
$$

For $|m|<\mu/2$, Taylor expansion gives, with a remainder bounded uniformly in sufficiently large $\Lambda$,

$$
e_\Lambda(m)-e_\Lambda(0)=-Am^2I_\Lambda+O(m^4/\mu^2),
$$

$$
v_\Lambda(m):=\langle V/L\rangle_{\Omega_m}
=e_\Lambda'(m)=-2AmI_\Lambda+O(m^3/\mu^2).
$$

Here $\Omega_m$ denotes the cutoff ground state of $H_0+mV$. Since $H_0=H(m)-mV$, its excess unperturbed energy density is

$$
\epsilon_\Lambda(m):=\langle H_0/L\rangle_{\Omega_m}-e_\Lambda(0)
=Am^2I_\Lambda+O(m^4/\mu^2).
$$

Choose $m=m_\Lambda=b/I_\Lambda$ with fixed $b>0$. Then

$$
\epsilon_\Lambda(m_\Lambda)\longrightarrow0,\qquad
v_\Lambda(m_\Lambda)\longrightarrow-2Ab.
$$

The sole unperturbed vacuum has $v=0$. Since $b$ can be arbitrarily large, cutoff states of vanishing excess energy density can have arbitrarily negative limiting mass density. Taking instead $m_\Lambda=I_\Lambda^{-\alpha}$ with $1/2<\alpha<1$ makes the excess energy density tend to zero while $v_\Lambda\to-\infty$.

These are ultraviolet tails in translation-invariant states, so averaging over positions does not remove the problem. At each fixed cutoff the compactness argument is harmless; its constants fail uniformly as the cutoff is removed. Normal ordering against the unperturbed vacuum does not help this example because its total $\langle V\rangle$ is already zero. A mass-dependent subtraction in the perturbed ground energy removes the common $m^2\log\Lambda$ term, but cannot restore a cutoff-uniform, state-independent inequality $V/L\geq-C-c(H_0/L-e_*)$ for the bare linear operator. The displayed sequence directly contradicts such an inequality.

This is a counterexample to a proposed general implication from gap, locality and finitely many vacua to ultraviolet-uniform condensate continuity. It is not a counterexample to the adjoint-QCD proposition. It also explains why the latter should be attacked through sector differences, where the common short-distance singularity can cancel, or through a bounded effective operator after high-energy modes have been integrated out.

## Concrete coarse-grained stability estimate

A useful sufficient estimate exists once one has a bounded effective mass density and stronger local energy control. The following derivation was developed collaboratively in this exploration; its assumptions are not proved for adjoint QCD.

Take a translation-invariant, frustration-free one-dimensional Hamiltonian $H=\sum_jh_j$ with $h_j\geq0$ and zero ground energy density. Let a block $I$ of length $R$ have Hamiltonian $H_I$ with

$$
H_I\geq\Delta_RQ_I,\qquad P_I=1-Q_I,
$$

where $P_I$ is its ground projection. Let $A$ be a bounded local effective mass observable in the interior. Suppose every normalized state supported in $P_I$ has $A$ expectation in

$$
[\sigma_{\min}-\eta_R,\ \sigma_{\max}+\eta_R],
$$

where $\sigma_{\min},\sigma_{\max}$ are the extrema of the listed bulk-vacuum expectations. This is a local compatibility hypothesis; a global gap does not imply it.

For a translation-invariant state of excess energy density $\epsilon$, positivity of the local terms gives $q:=\langle Q_I\rangle\leq R\epsilon/\Delta_R$. If $q<1$, normalize the projected reduced density matrix as $\rho_P=P_I\rho P_I/(1-q)$. Projecting a purification and using the overlap $\sqrt{1-q}$ gives

$$
\|\rho-\rho_P\|_1\leq2\sqrt q.
$$

Consequently,

$$
\operatorname{dist}\bigl(\langle A\rangle,[\sigma_{\min},\sigma_{\max}]\bigr)
\leq\eta_R+2\|A\|\sqrt{R\epsilon/\Delta_R}.
$$

When $q\geq1$, the same untruncated right-hand side is at least $2\|A\|$ and the bound is trivial. If $\Delta_R\geq\Delta>0$ and $\eta_R\leq C\exp(-R/\xi)$, one may choose $R$ of order $\xi\log(1/\epsilon)$, giving a modulus $O(\sqrt{\epsilon\log(1/\epsilon)})$.

More directly, let $C_A=2\|A\|$. Minimizing the bound

$$
\epsilon+m\langle A\rangle
\geq\epsilon+m\sigma_{\min}-m\eta_R-mC_A\sqrt{R\epsilon/\Delta}
$$

over $\epsilon\geq0$ yields

$$
e_*+m\sigma_{\min}-m\eta_R-\frac{m^2C_A^2R}{4\Delta}
\leq f(m)\leq e_*+m\sigma_{\min}.
$$

The upper bound uses a vacuum with expectation $\sigma_{\min}$. At fixed physical units, choosing $R\asymp\xi\log(m_*/m)$ proves a first-order formula with remainder $O(m^2\log(m_*/m))$, hence $o(m)$, for any fixed reference scale $m_*>0$.

This estimate exposes the additional assumptions needed by a domain-wall intuition. Cutting a generic Hamiltonian into blocks can leave a boundary energy $B$, producing only $q\lesssim(R\epsilon+B)/\Delta_R$. That error does not vanish in the above projection argument. Likewise, a positive mass for isolated kinks does not by itself prove a lower bound by kink number for arbitrary overlapping, interacting configurations. For adjoint QCD one would need a justified effective description with local coercivity and compatibility, or an alternate stability bound that controls these effects.

## Renormalized susceptibility route

A more direct continuum sufficient condition uses differences of susceptibilities. For a vacuum branch $\alpha$ realized as an isolated ground state in a justified phase-selecting construction, with differentiable energy density $e_\alpha(m)$, the formal finite-cutoff spectral formula is

$$
e_\alpha''(m)=-\frac2L\langle\Omega_\alpha|VQ_\alpha(H-E_\alpha)^{-1}Q_\alpha V|\Omega_\alpha\rangle.
$$

The corresponding infinite-volume Euclidean formula, when the limits and differentiation are justified, is

$$
e_\alpha''(m)=-\int_{\mathbb R^2}d^2x\,
C_\alpha(x;m),\qquad
C_\alpha(x;m)=\langle O(x)O(0)\rangle_{\alpha,m}^{\mathrm{connected}},
$$

where $O$ is the mass density with the Hamiltonian's normalization. Vacuum counterterms add common terms to $e_\alpha''$, which cancel in branch differences. In two spacetime dimensions a fermion bilinear has ultraviolet dimension one. Thus the identity term of its short-distance product behaves as $\kappa_N/|x|^2$ in the free ultraviolet limit and generates the logarithmic vacuum susceptibility. Power counting alone does not control the full correlator or the regulator limit.

A false vacuum at nonzero mass need not be a genuine infinite-volume eigenstate. Its susceptibility cannot simply be inserted into this spectral formula. A proof using all massless branches must justify a restricted-phase continuation, or establish that the selected minima can be tracked by an alternative variational construction. This is included in the branch-existence and completeness hypotheses below.

An explicit sufficient hypothesis is that, for every pair of relevant branches $\alpha,\beta$ and uniformly for small positive $m$, the cutoff correlator differences have continuum limits and satisfy

$$
|C_\alpha(x;m)-C_\beta(x;m)|\leq
\begin{cases}
B_U|x|^{-2+\eta},&0<|x|<r_0,\\
B_I\exp(-|x|/\xi),&|x|\geq r_0,
\end{cases}
\qquad \eta>0.
$$

The ultraviolet line expresses cancellation of the common identity singularity and integrability of all remaining branch-dependent terms. It is stronger and more useful than an individual bound on either susceptibility. The infrared line is clustering in separately chosen pure branches; it is generally false for arbitrary mixtures at coexistence. Both lines are assumptions to establish for the specified continuum limit.

Integrating in polar coordinates gives the concrete bound

$$
|e_\alpha''(m)-e_\beta''(m)|\leq B,
\qquad
B=\frac{2\pi B_Ur_0^\eta}{\eta}
+2\pi B_I\xi(r_0+\xi)e^{-r_0/\xi}.
$$

Assume also that the massless branch densities coincide and that their first derivative differences tend to the desired condensate differences $\sigma_\alpha-\sigma_\beta$. Integrating twice now yields

$$
e_\alpha(m)-e_\beta(m)
=m(\sigma_\alpha-\sigma_\beta)+R_{\alpha\beta}(m),\qquad
|R_{\alpha\beta}(m)|\leq\tfrac12Bm^2.
$$

A weaker bound $|e_\alpha''(t)-e_\beta''(t)|\leq C[1+\log(m_*/t)]$ is already sufficient: its twice-integrated remainder is bounded by

$$
C m^2\left[\frac54+\frac12\log(m_*/m)\right]=o(m).
$$

Indeed, $\int_0^m(m-t)\log(m_*/t)\,dt=m^2[\tfrac12\log(m_*/m)+\tfrac34]$. More generally the needed condition is $\int_0^m(m-t)B(t)\,dt=o(m)$.

Finally, suppose the relevant branch list is finite, remains exhaustive for sufficiently small positive mass, and the bounds are uniform across it. Fixing any reference branch makes all common ultraviolet terms disappear before minimization. For a universe $p$, minimize the remaining branch differences over $\alpha\in p$. The elementary inequality $|\min_i(a_i+r_i)-\min_i a_i|\leq\max_i|r_i|$ then proves

$$
T_p(m)=m\left(\min_{\alpha\in p}\sigma_\alpha-\min_{\beta\in0}\sigma_\beta\right)+o(m).
$$

This supplies a practical replacement for the overly strong bare affine-form hypothesis. It still requires the continuum and circumference limits in the original order, identification of their pure branches, stability/exhaustiveness under small mass, and the stated ultraviolet and infrared bounds. A massless gap, by itself, proves none of the cutoff-uniform ultraviolet bounds or the absence of a new branch.
