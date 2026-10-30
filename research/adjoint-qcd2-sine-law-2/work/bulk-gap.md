# Descendant color control and the remaining bulk gap

Date: 2026-10-29. Status: an explicit invariant-mass bound for every positive-grade color representation in the adjoint Ramond current module. It removes the finite-spectator-color restriction from the earlier chiral-current estimate. The full equal-time bulk gap remains unproved: current primaries, corrected null momentum, and the relation between the physical equal-time and null descriptions remain separate. A ground-state transform below gives a precise Poincaré target for the actual equal-time current factor.

## All-color current bound

Use the current normalization of [mass-response.md](mass-response.md): long roots have squared length two, the affine level is $k=N$, and

$$
[J_r^a,J_s^b]=if^{ab}{}_cJ_{r+s}^c+Nr\delta^{ab}\delta_{r+s,0},
\qquad f^{acd}f^{bcd}=2N\delta^{ab}.
$$

Let $V_\rho$ be the integrable affine module with all affine Dynkin labels equal to one. Put

$$
h_\rho=\frac{N^2-1}{16},\qquad K=L_0=h_\rho+n,
\qquad
\mathcal C=\sum_{r>0}\frac{J_{-r}^aJ_r^a}{r^2},
\qquad
n_*=\left\lceil\frac{2(N^2-1)}3\right\rceil.
$$

Then

$$
\boxed{\quad L_0\mathcal C\geq\frac1{n_*}I
\quad\text{on}\quad\bigoplus_{n\geq1}V_\rho[n].\quad}
\tag{1}
$$

There is no singlet condition or bound on the horizontal SU(N) representation in (1). Tensoring with an arbitrary spectator space and restricting the resulting form to a total-color singlet leaves the inequality valid. Only the grade-zero primary space is excluded. The constants depend on the fixed rank.

For the explicitly normalized current Hamiltonian $P^+=(2\pi/\ell)L_0$, $P^-=(\alpha\ell/2\pi^2)\mathcal C$ from mass-response.md, (1) gives

$$
\mathsf M^2=2P^+P^-\geq\frac{2\alpha}{\pi n_*}.
\tag{2}
$$

Here $\alpha$ is that current model's Coulomb coefficient; identifying it with the stipulated regulator's coupling still requires the physical null/equal-time bridge. The current form is the one used in [Delmastro–Gomis–Yu, arXiv:2108.02202v2, §4.1](https://arxiv.org/html/2108.02202v2#S4.SS1). Equation (1) is an additional representation estimate.

## Root-mode filling bounds color by grade

Write $r=N-1$ and $p=|\Delta_+|=N(N-1)/2$. In one chiral adjoint Ramond Fock space, each positive root gives one complex Ramond fermion. The Cartan components are neutral real fermions. Choose the root zero-mode vacuum with weight $-\rho$.

For one positive-root fermion, let its integral charge be $q_\alpha$. Its weight contribution is $(q_\alpha-1/2)\alpha$. The minimum affine grade at that charge is

$$
\frac{q_\alpha(q_\alpha-1)}2.
\tag{3}
$$

For $q_\alpha\geq1$, this fills the zero mode and modes $1,\ldots,q_\alpha-1$; for $q_\alpha\leq0$, it fills the opposite-charge modes $1,\ldots,-q_\alpha$. Additional neutral or particle-hole excitations can only increase the grade. Thus every horizontal weight $\mu$ occurring at grade $n$ obeys

$$
\mu=\sum_{\alpha>0}(q_\alpha-1/2)\alpha,
\qquad
n\geq\frac12\sum_{\alpha>0}(q_\alpha-1/2)^2-\frac p8.
\tag{4}
$$

The root identity $\sum_{\alpha>0}\alpha\otimes\alpha=NI$ implies $\|\mu\|^2\leq N\sum_{\alpha>0}(q_\alpha-1/2)^2$. Since $h_\rho-p/8=(N-1)/16$, this gives

$$
\boxed{\quad K\geq\frac{\|\mu\|^2}{2N}+\frac{N-1}{16}.\quad}
\tag{5}
$$

The Ramond branching into copies of $V_\rho$ preserves grade and horizontal weight, so (5) holds in each copy. No enumeration of color representations is needed.

## Sugawara residual and its integer lower bound

For a horizontal irreducible representation of highest weight $\tau$ occurring at grade $n$, distinguish the standard finite Casimir

$$
C_{\mathrm{std}}(\tau)=\tfrac12(\tau,\tau+2\rho)
$$

from the doubled Casimir $C_{\mathrm{aff}}=2C_{\mathrm{std}}$ associated with the current basis above. Sugawara gives

$$
\sum_{r>0}\|J_r^a\psi\|^2
=\bigl[2NK-C_{\mathrm{std}}(\tau)\bigr]\|\psi\|^2
=:R_{n,\tau}\|\psi\|^2.
\tag{6}
$$

For $n\geq1$, this residual is strictly positive. If it vanished, every positive current mode would kill the occurring horizontal block. A horizontal highest-weight vector would then be a new affine highest-weight vector at positive grade, generating a proper nonzero submodule of $V_\rho$. Irreducibility excludes this; null vectors have already been quotiented out.

Write $\tau=\rho+\beta$, with $\beta$ in the SU(N) root lattice. Its evenness and integrality give

$$
C_{\mathrm{std}}(\tau)-C_{\mathrm{std}}(\rho)
=2(\rho,\beta)+\tfrac12\|\beta\|^2\in\mathbb Z.
$$

Since $2Nh_\rho=C_{\mathrm{std}}(\rho)$, the residual is a positive integer:

$$
R_{n,\tau}=2Nn+C_{\mathrm{std}}(\rho)-C_{\mathrm{std}}(\tau)\geq1,
\qquad n\geq1.
\tag{7}
$$

On the other hand, (5) gives

$$
C_{\mathrm{std}}(\tau)
\leq NK+\|\rho\|\sqrt{2NK},
\qquad
\|\rho\|^2=\frac{N(N^2-1)}{12}.
$$

Hence

$$
R_{n,\tau}\geq NK-\|\rho\|\sqrt{2NK}
\geq\frac N2K
\quad\text{when}\quad K\geq\frac{2(N^2-1)}3.
\tag{8}
$$

Positive current modes with index greater than $n$ annihilate grade $n$, so

$$
K\langle\mathcal C\rangle\geq\frac{K}{n^2}R_{n,\tau}.
$$

For $n\geq n_*$, use (8) and $K\geq n$ to obtain $N/2$. For $1\leq n<n_*$, use (7) to obtain $K/n^2\geq1/n\geq1/n_*$. This proves (1) on each horizontal block. Direct summation over grades and colors, followed by form closure, retains the bound.

## Affine-Weyl version

A related mechanism applies to any integrable level-$k$ module. A weight with horizontal component $\mu$ at grade $n$ has, for every root-lattice translation $\beta$, another weight at grade

$$
n'=n+(\mu,\beta)+\frac k2\|\beta\|^2\geq0.
\tag{9}
$$

Weight-set invariance and this translation formula are stated in [Barshevsky–Fayers–Schaps, arXiv:1002.3457v6, §1.3](https://arxiv.org/html/1002.3457#S1.SS3). Choose a lattice point nearest to $-\mu/k$. Then $\|\mu\|^2\leq2kn+k^2R_Q^2$, where $R_Q$ is any covering-radius bound for the root lattice. The standard Casimir is therefore at most $kn+O(\sqrt n)+O(1)$, whereas the Sugawara coefficient is $(k+h^\vee)n$. The surplus $h^\vee n$ yields a uniform descendant bound after finitely many low grades are treated by irreducibility. Equation (5) makes this explicit and sharper in the relevant Ramond module.

## Finite multiplicity does not mean finite chiral color

The factor $\mathcal M\cong\mathbb C^{2^{N-1}}$ in [ramond-current-factor.md](ramond-current-factor.md) is a multiplicity for the full current algebra. It is not the opposite-chiral or holonomy color spectator in a null-surface quantization.

This is visible inside $V_\rho$. Let $\theta$ be the highest root and choose a zero-grade highest-weight vector of weight $\rho$. The distinct negative fermion modes

$$
\psi^\theta_{-1}\psi^\theta_{-2}\cdots\psi^\theta_{-q}
$$

produce a nonzero horizontal highest-weight vector of weight $\rho+q\theta$ and grade $q(q+1)/2$. Its standard Casimir is

$$
C_{\mathrm{std}}(\rho+q\theta)
=C_{\mathrm{std}}(\rho)+2(N-1)q+q^2.
\tag{10}
$$

The multiplicity is current neutral, so these unbounded color representations occur in the current factor itself. If its faithful ground field is $X_L(h)$, the opposite-chiral reduced density is $X_L(h)^2$. For every nonzero projection $P_q$ onto one of the representations in (10),

$$
\operatorname{Tr}\bigl(P_qX_L(h)^2\bigr)>0
\quad\text{for almost every }h.
\tag{11}
$$

Thus the exact finite-circle ground has unbounded chiral-color support. A null-plane constraint or dressing could reorganize that support, but the finite topological multiplicity cannot simply replace it. The improvement in (1) is that this support no longer obstructs the descendant estimate for the uncorrected product $L_0\mathcal C$.

## Corrected momentum has a coefficient boundary

Suppose a null formula has $K_{\mathrm{phys}}=K-\eta C_{\mathrm{std}}(\tau)$ on a grade/color block. Then

$$
K_{\mathrm{phys}}
\geq(1-\eta N)K-\eta\|\rho\|\sqrt{2NK}.
\tag{12}
$$

For $\eta<1/N$, this is a fixed positive fraction of $K$ at sufficiently high grade. In particular, $\eta\leq1/(2N)$ leaves at least $K/2-O(\sqrt K)$. If this momentum commutes with the Coulomb form, the large-grade argument also controls $K_{\mathrm{phys}}\mathcal C$; the finite remaining positive-momentum grades are separate. Bounded shifts in current denominators are harmless for the lower estimate: $|r+s|\leq(1+s_0)r$ for $r\geq1$, $|s|\leq s_0$.

A Cartan-square subtraction at its critical coefficient is different. Translating a highest weight $\lambda$ by $t\beta$ gives

$$
\mu_t=\lambda+kt\beta,\qquad
n_t=t(\lambda,\beta)+\tfrac k2t^2\|\beta\|^2,
$$

and hence

$$
h_\lambda+n_t-\frac{\|\mu_t\|^2}{2k}
=h_\lambda-\frac{\|\lambda\|^2}{2k},
\tag{13}
$$

while $n_t\to\infty$. No positive-fraction comparison with $L_0$ is possible at this coefficient on the unrestricted module.

The historical SU(2) model reaches this critical case after its weak zero-mode substitutions. [Pinsky, hep-th/9612073, equations (29)–(30), (99), and (103)](https://arxiv.org/html/hep-th/9612073) defines $Q_R=C_0^3$ as Cartan magnetic charge and gives

$$
P^+=\frac\pi L\left(K-\frac{Q_L^2}{2}\right),\qquad Q_R+Q_L=0.
\tag{14}
$$

Its Cartan central coefficient one corresponds to standard SU(2) level $k=2$, and $\|\mu\|^2=2Q_R^2$. Thus the subtraction is exactly $\|\mu\|^2/(2k)$, rather than the safe Casimir coefficient $1/(2N)$. Filling $q$ charged half-integer modes gives $K=q^2/2$ and $|Q_R|=q$, displaying unrestricted cancellation. For $q>1$ these vectors need not satisfy the source's additional positive-current constraints; this is not a physical massless-state counterexample.

Before the substitution, equation (70) has $K-Z_RQ_R+Z_R^2/2$, with $-1<Z_R<0$. Charge filling gives $Q_R^2\leq2K$, so that bracket is at least $K-\sqrt{2K}\geq K/2-1$. This algebraic bound does not establish a commuting physical momentum pair with equation (68).

There is a distinct conditional mechanism in equation (101): if annihilation by every positive left current is an invariant strong constraint, the left NS factor is reduced to its affine-primary singlet and triplet, hence $|Q_L|\leq1$. The primary list is explicit in [Dempsey et al., arXiv:2210.10895, §5.2, Table 4](https://arxiv.org/html/2210.10895#S5.SS2). This would provide a finite spectator through the constraint, not through $\mathcal M$. The invariant holonomy/flux-domain construction remains necessary; the source acknowledges omitted excited flux states after its equation (87).

## Poincaré target for the equal-time factor

Let $X_L$ be the normalized faithful current ground and $E_L$ its energy. On bounded Cartan-neutral operator fields define

$$
\Gamma_L(A)=X_L^{1/2}AX_L^{1/2},\qquad
\|A\|_{L,X}^2=\int J(h)\operatorname{Tr}(X_LA^\dagger X_LA)\,dh.
\tag{15}
$$

Faithfulness makes this norm nondegenerate. The range of $\Gamma_L$ is dense: restrict to finite spectral projections of $X_L$ with eigenvalues bounded below, then exhaust the spectral and holonomy supports. Its Hilbert completion is therefore unitarily identified with the current Hilbert space, and $A=I$ corresponds to its ground vector.

Set $\varphi_L(A)=\int J\operatorname{Tr}(X_L^2A)$. A uniform physical gap is exactly the existence of $c_N>0$, independent of large $L$, such that

$$
\boxed{\quad
\|A\|_{L,X}^2-|\varphi_L(A)|^2
\leq\frac1{c_Ng}
\left\langle\Gamma_L(A),(H_{\mathrm{cur}}-E_L)\Gamma_L(A)\right\rangle
\quad}
\tag{16}
$$

for every $A$ in the pullback of the closed current form domain. No claim that arbitrary bounded fields form a core is needed: define this domain by the unitary completion of (15). The form includes the rotor, both chiral currents, pairing terms and their subtraction. It does not replace the interacting ground by a free current vacuum.

The congruence and current-jump construction in current-cone.md is completely positive at each matrix amplification. It induces the unital ground-transformed semigroup

$$
\mathcal T_{L,t}(A)=
X_L^{-1/2}e^{-t(H_{\mathrm{cur}}-E_L)}
\bigl(X_L^{1/2}AX_L^{1/2}\bigr)X_L^{-1/2}.
\tag{17}
$$

For $0\leq A\leq I$, positivity and ground invariance bound the middle expression between zero and $X_L$, so (17) defines a bounded positive contraction despite the unbounded inverse. It preserves $\varphi_L$ and is symmetric for (15). Inequality (16) is equivalent to decay of its mean-zero $L^2$ part at rate at least $c_Ng$.

Finite-circle faithfulness and positive current words give ergodicity, not (16). Word lengths, heat-smearing costs and ground weights were not bounded uniformly in $L$. Equation (1) is a concrete improvement for a chiral invariant-mass description; a uniform Poincaré estimate such as (16), or a justified physical null description retaining its primary and momentum constraints, is still needed for the equal-time bulk gap.

