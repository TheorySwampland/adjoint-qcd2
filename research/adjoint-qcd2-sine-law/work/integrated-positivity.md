# Integrated SU2 positivity in controlled regimes

Three analytic statements support the corrected SU(2) ordering but do not yet prove it along the required continuum sequence:

* For two spatial sites, the first nonzero hopping-expansion coefficient of $\widetilde W=Z_1-Z_0$ is strictly positive at every temperature and electric coupling. This coefficient is fully gauge integrated and untruncated.
* At fixed even site count, fixed lattice spacing, positive mass and positive inverse temperature, the weak-electric-coupling limit $g\to0$ of $\widetilde W$ is strictly positive. It is an equivariant heat-kernel fixed-point contribution, not a claim about each gauge history.
* At the dimer point $m=1/a$, the exact interacting ground state lies in raw sector one for every $g>0$, with an explicit lower bound on its gap to raw sector zero.

Here $Z_p=\operatorname{Tr}_{\mathcal H_p}e^{-\beta H}$, with $p$ the input's bare link-zero parity. Thus $\widetilde W=-\operatorname{Tr}(Z_0^{\rm center}e^{-\beta H})=Z_1-Z_0$. None of the arguments below is uniform in the simultaneous limits needed to infer $E_1\leq E_0$ at small physical $m/g$ in the continuum. In particular, positivity for bounded $\beta$ cannot be replaced by positivity as $\beta\to\infty$.

## Integrated hopping coefficient

For this subsection take $M=2$ and set

$$
t_e=a^{-1}+m,\qquad t_o=a^{-1}-m,\qquad c=\frac{g^2a}{4}>0.
$$

Introduce an auxiliary expansion parameter $\lambda$ by $H(\lambda)=H_E+\lambda(t_eB_0+t_oB_1)$. The parameter organizes the bounded hopping expansion; the input Hamiltonian is $\lambda=1$.

The exact gauge-invariant Hilbert space has a neutral qubit with eigenvalue $f=\pm1$ and a pair of link spins with $|\ell_0-\ell_1|=1/2$. The bond operators are

$$
B_0=f\mathcal O_0,\qquad B_1=-f\mathcal O_1,
$$

as follows from [Dempsey et al., equations (3.25)–(3.28)](https://arxiv.org/html/2311.09334v2#S3.SS4). The two qubit values imply that each sector trace is an even entire function of $\lambda$.

At fixed $\ell_1=j$, put $n=2j+1$. In the local basis $\ell_0=j+1/2,j-1/2$, the electric energies and even-bond matrix are

$$
E_+(n)=c(n^2+n-\tfrac12),\qquad
E_-(n)=c(n^2-n-\tfrac12),
$$

$$
\mathcal O_0(n)=
\begin{pmatrix}
-\dfrac{n+2}{4n}&\dfrac{\sqrt{n^2-1}}{2n}\\
\dfrac{\sqrt{n^2-1}}{2n}&-\dfrac{n-2}{4n}
\end{pmatrix}.
$$

The lower basis vector is absent at $n=1$. The matrix is the spin-$1/2$ recoupling result in the source's equation (D.3). Raw sector one uses odd $n$, and raw sector zero uses even $n$.

Since $E_+(k)=E_-(k+1)$, both sectors have one electric state at each

$$
E_k=c[k(k+1)-\tfrac12],\qquad k=1,2,\ldots,
$$

for each neutral-qubit value. Define

$$
D_k=\frac{(k+2)^2}{16k^2}-\frac{(k-1)^2}{16(k+1)^2},\qquad
a_k^2=\frac{k^2-1}{4k^2},\qquad \Delta_k=2ck.
$$

A diagonal insertion in the second Duhamel term contributes $\beta^2e^{-\beta E_k}/2$. An off-diagonal pair connecting $E_{k-1}$ and $E_k$ contributes

$$
\frac{\beta}{\Delta_k}\left(e^{-\beta E_{k-1}}-e^{-\beta E_k}\right).
$$

Combining the alternating blocks gives the exact coefficient difference

$$
F(\beta,c)=\sum_{k\geq1}(-1)^{k+1}e^{-\beta E_k}
\left[
\frac{\beta^2D_k}{2}
-\beta\left(\frac{a_k^2}{\Delta_k}+\frac{a_{k+1}^2}{\Delta_{k+1}}\right)
\right].
\tag{1}
$$

Translation exchanges the two sectors and the two bonds. The mixed second-order term is translation even and cancels in their difference. Summing the two qubit values therefore yields

$$
\boxed{
\widetilde W(\lambda)
=2\lambda^2(t_e^2-t_o^2)F(\beta,c)+O(\lambda^4).
}
\tag{2}
$$

The scalar series in (1) is proved strictly positive for every $\beta,c>0$ in [integrated-coefficient.md](integrated-coefficient.md). The proof rewrites it in terms of positive integral moments of

$$
1-K(s),\qquad
K(s)=\sum_{k\geq0}(-1)^k(2k+1)e^{-sk(k+1)}
=\prod_{n\geq1}(1-e^{-2ns})^3,
$$

using Jacobi's product identity. For $0<\beta c\leq1$, it gives the explicit estimate

$$
F(\beta,c)\geq\frac{\beta^2e^{\beta c/2}}{192}.
\tag{3}
$$

Because $t_e^2-t_o^2=4m/a>0$, the first nonzero integrated coefficient has the desired sign. This is stronger than a sign for an individual diagram, and uses no spatial Hamiltonian diagonalization. It does not establish that every higher-order coefficient has the same sign.

## A high temperature consequence at two sites

The coefficient estimate gives an actual, though restricted, positivity interval for the full two-site trace. Put $v=3(t_e+t_o)/4=3/(2a)$. The hopping perturbation obeys $\|t_eB_0+t_oB_1\|\leq v$. Schatten Hölder bounds on the Duhamel expansion give, for the remainder after second order in the difference of sector traces,

$$
|R_4|\leq\frac{Z_E}{12}(\beta v)^4\cosh(\beta v),
\qquad Z_E=2\sum_{k\geq1}e^{-\beta E_k}.
$$

The same electric trace occurs in both sectors. Its elementary Gaussian bound is

$$
Z_E\leq e^{\beta c/2}\sqrt{\frac{\pi}{\beta c}}.
$$

Combining with (2)–(3), a sufficient condition for $\widetilde W(1)>0$ is

$$
\beta c\leq1,
\qquad
8\sqrt\pi\,\beta^{3/2}v^4\cosh(\beta v)
<\sqrt c\,(t_e^2-t_o^2).
\tag{4}
$$

For every fixed $g,a>0$ and $0<m<1/a$, (4) holds at sufficiently small positive $\beta$. Thus the corrected two-site twisted trace is positive in a rigorously controlled high-temperature interval. The interval shrinks as $m\to0$ and provides no ground-energy ordering.

## Weak electric coupling at a fixed finite cutoff

There is another integrated mechanism that works for every even $M$, without a hopping expansion. Use the exact link-zero tree gauge, with $U_0=W$ and the other spatial links equal to the identity, as in [holonomy-gluing.md](holonomy-gluing.md). On the regular SU(2) Cartan chart write

$$
W(\theta)=\operatorname{diag}(e^{i\theta},e^{-i\theta}),\qquad 0<\theta<\pi.
$$

The physical fiber is the zero-total-Cartan-charge subspace of the finite fermion space. The center acts by $\theta\mapsto\pi-\theta$ together with the Weyl lift $G_w$, where $w=i\sigma_1$. Its unique fixed point is $\theta_*=\pi/2$.

At fixed $M,a,m,\beta$, the radial electric operator is multiplied by $g^2$, while $H_F(W)$ is a smooth bounded finite matrix. The equivariant small-diffusion heat trace localizes at the regular fixed point. Locally, if $x=\theta-\theta_*$ and the principal diffusion coefficient is $g^2\kappa>0$, the reflected kernel has leading Gaussian

$$
\frac1{\sqrt{4\pi\beta g^2\kappa}}
\exp\left[-\frac{(2x)^2}{4\beta g^2\kappa}\right]
e^{-\beta H_F(W_*)}.
$$

Its $x$ integral is $1/2$, independently of $\kappa$. The matrix potential freezes at the fixed point; the electric connection and angular terms have coefficients of order $g^2$ and are smooth there. Contributions away from that fixed point, including the exchanged Weyl walls, are suppressed by the off-diagonal Gaussian. This is the standard local fixed-point heat-kernel argument applied to the finite-cutoff radial operator, whose wall domain is inherited from the compact-group problem.

It yields

$$
\lim_{g\to0}\operatorname{Tr}_{\rm phys}left(Z_0^{\rm center}e^{-\beta H}\right)
=\frac12\operatorname{Tr}_{Q^3=0}left(G_we^{-\beta H_F(W_*)}\right).
\tag{5}
$$

No vacuum subtraction is needed for this fixed-cutoff limit. It is important that $M,a,m,\beta$ are all fixed here. Equation (5) is not the $a\to0$ limit in the research question.

### Evaluation of the fixed point fiber

At $W_*=i\sigma_3$, the adjoint spatial transport is $\operatorname{diag}(-1,-1,+1)$. Thus colors one and two are identical Majorana chains with a sign on link zero, and color three is the periodic chain without that sign. Denote their ordinary and parity traces by

$$
Z_{\rm A}=\operatorname{Tr}e^{-\beta h_{\rm A}}>0,
\qquad
S_{\rm A}=\operatorname{Tr}(P_{\rm A}e^{-\beta h_{\rm A}}),
\qquad
S_{\rm P}=\operatorname{Tr}(P_{\rm P}e^{-\beta h_{\rm P}}).
$$

The sign insertion is on the even link zero. For each color set

$$
P_A=i^{M/2}\gamma_0^A\gamma_1^A\cdots\gamma_{M-1}^A,
\qquad \gamma_j^A=\sqrt2\chi_j^A.
$$

A direct reordering of the on-site rotation factors gives $G_w=P_2P_3$. Consequently the unrestricted fiber trace factorizes as

$$
\operatorname{Tr}_{\mathcal H_F}(G_we^{-\beta H_F(W_*)})=Z_{\rm A}S_{\rm A}S_{\rm P}.
\tag{6}
$$

The Cartan projection does not change this trace. Indeed $G_wQ^3G_w^{-1}=-Q^3$ and $[H_F(W_*),Q^3]=0$, so $e^{i\phi Q^3}G_w$ is conjugate to $G_w$ by $e^{i\phi Q^3/2}$ and has the same thermal trace. Averaging over $\phi$ proves equality with the $Q^3=0$ trace.

For $m>0$, the static single-particle gap is nonzero for both chains. In the range $0<ma<1$, the even/odd block is $B=t_eU-t_oV$ with orthogonal $U,V$, hence $s_{\min}(B)\geq t_e-t_o=2m$. Removing the odd bonds while holding $t_e$ fixed preserves the gap. A finite quadratic-fermion parity trace is a signed product of nonzero factors $2\sinh(\beta\varepsilon_r/2)$, so its sign cannot change along this homotopy.

At the dimer endpoint every periodic-chain dimer has the parity selected by the negative bond energy. In the A chain exactly one surviving even bond has its sign reversed, so exactly one selected dimer parity is reversed. Therefore $S_{\rm A}S_{\rm P}<0$ for every $m>0$ in the stated range and every $\beta>0$. Equations (5)–(6) imply

$$
\boxed{
\lim_{g\to0}\widetilde W
=-\frac12 Z_{\rm A}S_{\rm A}S_{\rm P}>0.
}
\tag{7}
$$

For $M=2$, the A-chain gap is $1/a$ and the P-chain gap is $m$. The formula becomes

$$
\lim_{g\to0}\widetilde W
=2\sinh(\beta/a)\sinh(\beta m/2)>0.
\tag{8}
$$

Its small-hopping expansion agrees with $F(\beta,c)\to\beta^2/8$ as $c\to0$ in (1), providing a consistency check between the two analytic descriptions.

There is limited uniformity at the massless endpoint. At fixed $M,a,\beta$, the same local heat-kernel argument can be differentiated once in $m$: the finite matrix potential is affine in $m$, and its derivative is bounded. The resulting convergence is $C^1$ on a compact mass interval. Translation gives $\widetilde W_g(0)=0$ exactly. The limiting expression in (7) has a simple zero and positive derivative at $m=0$, because the periodic chain has exactly one complex zero mode there, while the A chain has none. Thus its ratio to $m$ extends to a positive continuous function on $0\leq m\leq m_0<1/a$. Uniform derivative convergence then permits a sufficiently small $g$ threshold that works for every $0<m\leq m_0$, at these fixed $M,a,\beta$.

The threshold has not been made uniform in $M$ or $\beta$. Thus this result cannot be used to take $\beta\to\infty$ at fixed $g$ or to take the research problem's continuum sequence.

## Exact interacting dimer ground state

At $m=1/a$, only even bonds survive. Let

$$
E_{\rm el}=\frac{3Mg^2a}{16},\qquad
C=\sum_{j\text{ even}}(B_j+\tfrac34).
$$

Every bond obeys $B_j\geq-3/4$, so $C\geq0$. Every physical SU(2) spin path has electric energy at least $E_{\rm el}$, with equality only on the two alternating minimal paths. Thus

$$
H-\left(E_{\rm el}-\frac{3M}{4a}\right)
=(H_E-E_{\rm el})+\frac2aC\geq0.
$$

The raw-sector-one state with even link spins $1/2$, odd link spins zero and every neutral qubit $\sigma_k^z=+1$ simultaneously annihilates both positive terms. Hence

$$
E_1(m=1/a)=\frac{3Mg^2a}{16}-\frac{3M}{4a}
$$

exactly for every $g,a>0$ and even $M$, rather than only to first electric order.

For a quantitative separation, let $P$ project onto the lowest electric space in raw sector zero, and $Q=1-P$. Then

$$
H_E-E_{\rm el}\geq g^2aQ,
\qquad PCP=\frac{3M}{8}P,
\qquad \|C\|\leq\frac{3M}{4}.
$$

Writing $c_*=3M/8$ and $K_*=3M/4$, for a normalized vector $\psi$ one has

$$
c_*\|P\psi\|^2
=\|C^{1/2}P\psi\|^2
\leq2\langle C\rangle+2K_*\|Q\psi\|^2.
$$

Therefore $1\leq(2/c_*)\langle C\rangle+5\langle Q\rangle$, giving

$$
\boxed{
E_0-E_1\geq\min\left\{\frac{3M}{8a},\frac{g^2a}{5}\right\}>0
\quad\text{at }m=1/a.
}
\tag{9}
$$

This is an exact interacting endpoint inequality. The lower bound shrinks with $a$, and the mass simultaneously diverges as $1/a$; it supplies no small-positive-mass continuum ordering.

## Remaining issue for a positive regrouping

The first integrated hopping coefficient and the fixed-point thermal limit have the correct sign, so the negative individual histories in [staggered-positivity.md](staggered-positivity.md) do not by themselves obstruct a successful regrouping. However, neither analysis has produced a positive representation for the complete hopping series at finite electric coupling.

The local SU(2) recoupling matrix is a genuine two-channel orthogonal matrix with mixed signs. Individual worldline or character-network terms are therefore not automatically squares. A useful next step would be a finite-block resummation that preserves a positive cone after the link integrations, or a bound on all higher hopping terms relative to the positive coefficient that remains uniform as $M\to\infty$ and $\beta\to\infty$. The current high-temperature and weak-electric estimates lack precisely that uniformity.

Status on 2026-10-29: the coefficient positivity, fixed-cutoff weak-electric thermal asymptotic, and exact dimer ground-state bound are explicit analytic results. The all-coupling integrated inequality and the small-mass continuum ordering remain open. The new derivations have not undergone independent review.
