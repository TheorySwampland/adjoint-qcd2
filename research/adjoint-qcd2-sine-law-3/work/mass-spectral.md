# Microscopic Dirac spectrum and sector cancellation

Status: exact finite-Hamiltonian Fourier identities and a conditional continuum spectral criterion, at every fixed $N\geq2$. The criterion isolates a positive near-zero-mode estimate sufficient for a nonzero neutral mass response. Neither that estimate nor strict separation of the electric sectors is established. The canonical staggered mass insertion is a hopping perturbation; it is not identified here with an additive continuum Dirac mass without a matching hypothesis.

## Exact canonical identity

Let $P_k$ project onto the revised sector $p(r_0)=s_N+k$, and define the calibrated center unitary

$$
\mathsf C=\sum_{k=0}^{N-1}\zeta^kP_k,
\qquad \zeta=e^{2\pi i/N}.
$$

The Hamiltonian preserves these sectors. At fixed $M,L,m,g$ and $\beta>0$, its heat operator is trace class: the compact-group electric heat operator is trace class and the fermion-link perturbation is bounded. Including both fermion parities, put

$$
Z_k=\operatorname{Tr}(P_ke^{-\beta H}),\qquad
W_b=\operatorname{Tr}(\mathsf C^be^{-\beta H}).
$$

These are ordinary traces, not supertraces. Finite Fourier inversion gives

$$
W_b=\sum_k\zeta^{kb}Z_k,
\qquad
Z_k=\frac1N\sum_b\zeta^{-kb}W_b.
\tag{1}
$$

In particular, $W_0=\sum_kZ_k>0$. Equation (1) does not imply $W_b\geq0$ for $b\ne0$. The calibrated center differs from the bare link center by $\zeta^{-s_N}$; that phase must be retained in any Euclidean background interpretation.

The bounded mass derivative is exactly

$$
V=\partial_mH=-\frac i2\sum_j(-1)^j\chi_j^AU_j^{AB}\chi_{j+1}^B.
$$

Duhamel differentiation, cyclicity of the trace and commutation with $P_k$ imply

$$
\partial_m\log Z_k=-\beta\frac{\operatorname{Tr}(P_kVe^{-\beta H})}{Z_k}.
\tag{2}
$$

Equivalently, without requiring any $W_b$ to be nonzero,

$$
\partial_m\log Z_k
=\frac{\sum_b\zeta^{-kb}\partial_mW_b}
{\sum_b\zeta^{-kb}W_b}.
\tag{3}
$$

The finite-temperature relative free-energy density is

$$
\mathcal T_k(\beta,L)=-\frac1{\beta L}\log\frac{Z_k}{Z_0}.
\tag{4}
$$

At fixed regulator, $\beta\to\infty$ gives $(\mathcal E_k-\mathcal E_0)/L$. The inherited fixed-circle spectral construction supplies the continuum ground energies. A Euclidean spectral argument must additionally establish its compatibility with the relevant continuum heat traces and the prescribed order of limits; (1)–(4) alone do not interchange these operations.

## Conditional continuum spectral representation

Assume a continuum Euclidean representation compatible with the canonical mass normalization and common scalar convention has been constructed. In the untwisted background, write its fermion factor as the positively oriented Majorana Pfaffian of an additive-mass operator $K_A(m)=C(D_A+m)$, where $D_A$ is anti-Hermitian. This assumption is separate from (1)–(4).

For adjoint fermions in two dimensions, nonzero Dirac eigenvalues occur in quartets: two copies of $+i\lambda$ and two of $-i\lambda$, with $\lambda>0$. Zero modes occur in opposite-chirality doublets. These statements follow from the explicit chiral and antiunitary symmetries in [Smilga, arXiv:2104.06266v2, §3](https://arxiv.org/html/2104.06266v2#S3). Choose a spectral cutoff retaining complete quartets and the whole kernel. Count one $\lambda_\ell$ per quartet, including additional quartet multiplicities, and let $n_0$ be half the complex kernel dimension. Since the Pfaffian squares to the Dirac determinant, its positive-mass orientation gives

$$
\operatorname{Pf}K_A(m)
=c_A\,m^{n_0(A)}\prod_\ell(\lambda_\ell(A)^2+m^2),
\qquad c_A>0,
\tag{5}
$$

where $c_A$ is independent of $m$. This convention fixes the factor of two below. An alternative convention counting every positive eigenvalue would absorb that factor into its counting measure.

Let $\mathcal A=\beta L$, and let $\mathbb E_m$ be the normalized untwisted gauge expectation including the Pfaffian at the same positive mass $m$. Define

$$
\nu_{m,\mathcal A}(B)
=\frac1{\mathcal A}\mathbb E_m\#\{\ell:\lambda_\ell\in B\}.
$$

Differentiating (5) under a finite regularized gauge integral gives the positive identity

$$
\frac1{\mathcal A}\partial_m\log W_0
=\frac{\mathbb E_mn_0}{\mathcal A m}
+2m\int_{(0,\infty)}\frac{d\nu_{m,\mathcal A}(\lambda)}{\lambda^2+m^2}.
\tag{6}
$$

The expectation on the right depends on the sea mass. Replacing it by a massless expectation or a separate valence-mass limit would require another argument. Equation (6) concerns $W_0=\sum_kZ_k$, rather than an individual $Z_k$.

In two dimensions, the ultraviolet part of (6) requires the same common scalar subtraction as the pressure. Positivity of the unrenormalized right side does not automatically survive an arbitrary subtraction. For the criterion below, retain a fixed spectral scale $\mu$ and require that the renormalized remainder from $\lambda\geq\mu$, including the scalar derivative, tends to zero as $m\downarrow0$ after the physical limits. This is an explicit ultraviolet matching requirement. The present note does not infer it merely from fixed-background factorization.

## Shrinking-interval criterion

At every finite spectral cutoff, for every fixed $R>0$,

$$
2m\int\frac{d\nu_{m,\mathcal A}(\lambda)}{\lambda^2+m^2}
\geq\frac{2}{1+R^2}\frac{\nu_{m,\mathcal A}((0,Rm])}{m}.
\tag{7}
$$

Indeed, $m/(\lambda^2+m^2)\geq1/[m(1+R^2)]$ on this interval; all omitted contributions are nonnegative. Exact zero modes contribute the separate nonnegative first term of (6). No hypothesis about their generic number is needed.

After continuum matching, let the spectral expectation in (7) be evaluated in the stipulated physical order: zero-temperature fixed-circle theory, followed by $L\to\infty$, at each fixed positive $m$. A sufficient microscopic condition is

$$
\liminf_{m/g\downarrow0}\ \liminf_{L\to\infty}\ \liminf_{\beta\to\infty}
\frac{\nu_{m,\beta L}((0,Rm])}{gm}>0.
\tag{8}
$$

The continuum limit precedes these limits and is understood in (8). Together with the ultraviolet remainder condition, (8) gives a strictly positive lower limit for the renormalized derivative of the total pressure divided by $g$. This criterion does not assume that a limiting spectral density is continuous at zero. It also permits the eigenvalue distribution to depend nontrivially on $m$.

To avoid interchanging a derivative with a thermodynamic limit, one can use integrated secants. At finite regulator and finite area,

$$
p(m)-p(\varepsilon)=\int_\varepsilon^m p'(s)\,ds,
\qquad p=\mathcal A^{-1}\log W_0.
\tag{9}
$$

Apply (7) inside (9), include the common scalar derivative, and first pass the prescribed limits on a fixed interval $[\varepsilon,m]$. An integrable lower bound for the renormalized remainder permits Fatou's lemma. Then take $\varepsilon\downarrow0$. Thus a lower bound of the form (8), valid for every sufficiently small sea mass, yields a positive pressure secant at the endpoint without requiring derivative convergence. Pointwise differentiability or an unjustified derivative-volume interchange is not substituted for this domination requirement.

By the inherited sector ordering, the bulk total pressure is the negative of the sector-zero energy density, up to the common scalar. A nonzero pressure slope therefore proves a nonzero neutral response. It does not prove that the response differs from that of every charged sector. In particular, (8) alone is insufficient for any specific $\alpha_{N,k}>0$.

## Fourier precision required for a tension

The loss of sector information can be quantified directly from (1). Set

$$
q_k=\frac{Z_k}{Z_0},\qquad w_b=\frac{W_b}{Z_0},\qquad q_0=1.
$$

Then

$$
w_b=1+\sum_{j\ne0}\zeta^{jb}q_j,
\qquad
q_k=\frac1N\sum_b\zeta^{-kb}(w_b-1),\quad k\ne0.
\tag{10}
$$

If $w_b$ are approximated with absolute errors at most $\epsilon$, their Fourier reconstruction has an absolute error at most $\epsilon$. In a regime with

$$
q_k=\exp[-\beta L\,\mathcal T_k(\beta,L)],
$$

and a positive limiting tension, a fixed relative error control on $q_k$ therefore requires exponentially accurate control of the $w_b$, at the rate of the relevant sector ratio. Polynomially small errors in the separate twisted amplitudes do not give such control. An exact structural relation can replace direct numerical accuracy, but a leading exponential estimate of each $W_b$ cannot.

If sector zero uniquely minimizes the finite-circle energy, $w_b\to1$ as $\beta\to\infty$; the common leading term cancels identically in (10). This statement is conditional on strict finite-circle ordering and is used only to illustrate the loss. More generally, Fourier inversion cancels the contributions of every sector other than the chosen $k$, whether or not the lowest sector is unique.

Even if individual background amplitudes admit positive spectral measures, (3) involves complex Fourier weights. Their sector combinations need not be positive measures. Applying a positive-density Banks–Casher bound directly to $Z_k$ would therefore omit the central cancellation. The inherited [determinant-seam analysis](../../adjoint-qcd2-sine-law-2/work/determinant-seam.md) already identifies the corresponding problem for partition-function approximations; (3), (7) and (10) specify its mass-response version.

## Topological scope

For periodic spatial and antiperiodic temporal fermions on a torus, the mod-two index of the adjoint Dirac operator is

$$
n_0\equiv
\begin{cases}
0,&N\text{ odd},\\
b,&N\text{ even}
\end{cases}
\pmod2.
\tag{11}
$$

Here $b$ labels the center background, not the electric sector $k$. This follows from [Cherman–Jacobson–Tanizaki–Ünsal, arXiv:1908.09858v3, §4.3, Theorem 2](https://arxiv.org/html/1908.09858v3#S4.SS3), because the free mod-two index vanishes when either torus cycle is antiperiodic. Thus topology constrains the parity of $n_0$, not the extensive near-zero quartet count required by (8). In the untwisted background used in (6), it does not force a zero-mode pair at any rank. The trivial connection with antiperiodic temporal spin has lowest Dirac singular value $\pi/\beta$, so zero-free smooth backgrounds are allowed. No claim of almost-sure zero-mode absence under the interacting measure is needed or made.

The often-used count $b(N-b)$ for special Cartan backgrounds is not a robust integer index. [Smilga, arXiv:2104.06266v2, §5](https://arxiv.org/html/2104.06266v2#S5) shows how generic deformations remove pairs beyond the protected parity. A special-background zero-mode count consequently cannot supply (8), nor does it justify setting the first bulk response to zero when the count exceeds one.

The usable target is the shrinking-interval estimate (8), with canonical Euclidean and ultraviolet matching. The separate all-sector target is a controlled Fourier ratio or an equivalent dynamical relation between sector responses. Neither estimate has been proved here.
