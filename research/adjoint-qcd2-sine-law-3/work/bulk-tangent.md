# A source-specific bridge from the finite circle to the bulk

Status: a new sufficient criterion, with a quantitative proof, for identifying the bulk-first mass slope with the density of the exact finite-circle ground response. The criterion separates a reduced mass susceptibility from a diagonal competing-branch bound. It does not assume a uniform excitation gap, but neither of its uniform bounds has been proved for the specified Hamiltonian. The sine law and nonvanishing therefore remain unresolved.

This note takes the previous unit's ordered limits, common mass-domain bounds and exact Clifford mass matrix as inputs. It does not repeat their verification. The useful point is to specify precisely which additional mass-channel estimate would promote that matrix to the requested bulk coefficient; an extensive susceptibility alone is insufficient.

## Dimensionless form

Fix the rank and coupling, put

$$
x=gL,\qquad \mu=m/g,
\qquad K_L=\frac{H_{0,L}^{\mathrm{loc}}-E_*(L)}g\geq0,
\qquad W_L=\left.\partial_m q_{L,m}\right|_{m=0}.
\tag{1}
$$

All forms use the same physical local scalar convention and the rational mass coordinates at reference scale $g$. The scalar $E_*(L)$ is the common massless sector ground energy. The complete derivative $W_L$ includes the coordinate connection; it is not an unregularized local bilinear.

The [uniform mass-form bound](../../adjoint-qcd2-sine-law-2/work/bulk-mass-bound.md) and massless coercivity give, uniformly for large $x$ and small $|\mu|$,

$$
\frac{q_{L,g\mu}-E_*(L)}g
=K_L+\mu W_L+R_{L,\mu},
\qquad
|R_{L,\mu}[\psi]|
\leq C_N\mu^2\left(K_L[\psi]+x\|\psi\|^2\right).
\tag{2}
$$

In particular $|W_L[\psi]|\leq C_N(K_L[\psi]+x\|\psi\|^2)$. These are quadratic-form statements on the common domain.

Restrict to one revised sector $k$. Let $P=P_{k,L}$ project onto its exact massless ground space and let $Q=I-P$. Define

$$
\beta_{k,L}=\frac1x\lambda_{\min}(PW_LP),
\qquad \widehat W=W_L-x\beta_{k,L}I.
\tag{3}
$$

Then $P\widehat WP\geq0$, and $|\beta_{k,L}|\leq C_N$. The coefficient in (3) is an absolute response in a fixed scalar convention. Only its differences enter the tension.

## Two independent bounds

The following two inequalities, with constants uniform in circumference, suffice:

$$
Q\widehat WQ\geq-A_N K_L\quad\text{on }Q D(K_L^{1/2}),
\tag{4}
$$

$$
\left\|K_{L,Q}^{-1/2}QW_LP\right\|^2\leq B_N x.
\tag{5}
$$

The inverse in (5) is reduced to $Q$. If $W_LP$ is initially only a form-dual vector, (5) means exactly

$$
|W_L(\eta,p)|
\leq \sqrt{B_Nx}\,\|p\|\,K_L[\eta]^{1/2},
\qquad p\in\operatorname{Ran}P,\quad \eta\in QD(K_L^{1/2}).
\tag{6}
$$

This definition avoids asserting that a derivative form maps a ground vector into the Hamiltonian operator domain. At each fixed circumference, compact resolvent and the form bound make the corresponding constants finite. The substantive requirement is uniformity as $L\to\infty$.

Equation (5) is an extensive reduced susceptibility. Equation (4) is different: it bounds how much a state orthogonal to the exact ground space can improve the mass response per unit massless excitation energy. It excludes an excited branch with subextensive energy but a lower extensive first response.

## Quantitative theorem

Assume (4)–(5) for a sector. Let $d(\mu)=1-A_N\mu-C_N\mu^2$, and restrict to positive $\mu$ with $d(\mu)>0$. Then

$$
\boxed{
\mu\beta_{k,L}-C_N\mu^2-\frac{B_N\mu^2}{d(\mu)}
\leq
\frac{E_k(L,g\mu)-E_*(L)}{g^2L}
\leq
\mu\beta_{k,L}+C_N\mu^2.
}
\tag{7}
$$

The constants are independent of circumference. Thus the whole finite-circle response, rather than only each eigenbranch at a fixed circle, has an extensive second-order remainder.

To prove (7), write a normalized form-domain vector as $\psi=p+\eta$, with $p=P\psi$, $\eta=Q\psi$, and put $u=K_L[\psi]=K_L[\eta]$. Equations (3)–(6) imply

$$
W_L[\psi]
\geq x\beta_{k,L}-A_Nu-2\sqrt{B_Nxu}.
\tag{8}
$$

Insert this in the lower Taylor estimate (2):

$$
\frac{q_{L,g\mu}[\psi]-E_*(L)}g
\geq \mu x\beta_{k,L}-C_N\mu^2x
+d(\mu)u-2\mu\sqrt{B_Nxu}.
\tag{9}
$$

Completing the square in $\sqrt u$ gives

$$
d(\mu)u-2\mu\sqrt{B_Nxu}
\geq-\frac{B_N\mu^2x}{d(\mu)}.
$$

The variational principle proves the lower bound. For the upper bound, choose a normalized eigenvector of $PW_LP$ at its least eigenvalue; it has $K_L=0$. Applying (2) proves the other side of (7). No lower bound on the many-body gap appears.

## Automatic convergence and the prescribed order

The inherited [bulk response theorem](../../adjoint-qcd2-sine-law-2/work/bulk-response.md) supplies the limits of the middle expression in (7) for each fixed positive $\mu$, including the common massless density. Write that limit as

$$
f_k(\mu)=\frac{e_k(g\mu)-e_*}{g^2}.
$$

On a smaller mass interval where $d(\mu)\geq1/2$, (7) gives

$$
\left|\beta_{k,L}-\frac{E_k(L,g\mu)-E_*(L)}{\mu g^2L}\right|
\leq C'_N\mu.
\tag{10}
$$

Take upper and lower limits as $L\to\infty$. Their difference for $\beta_{k,L}$ is at most $2C'_N\mu$. Since this holds for every sufficiently small positive $\mu$, that difference is zero. Hence the finite-circle response density converges automatically:

$$
\boxed{
\lim_{L\to\infty}\beta_{k,L}
=\lim_{\mu\downarrow0}\frac{f_k(\mu)}\mu
=\frac{e_k'(0+)}g.
}
\tag{11}
$$

Convergence of the Gram eigenvalues is not an extra assumption in this conclusion. If (4)–(5) hold in every sector, their finite number allows common constants, and

$$
\boxed{
\alpha_{N,k}
=\lim_{L\to\infty}
\frac{\partial_{m+}D_{N,k}(L;0,g)}{gL}.
}
\tag{12}
$$

The argument proves a valid interchange as a consequence of (7); it does not substitute the finite-circle derivative into the ordered limits at the outset.

## Consequence for the Clifford matrix

The inherited [exact mass matrix](../../adjoint-qcd2-sine-law-2/work/mass-matrix.md) gives positive weights $t_j(L,g)=t_{N-j}(L,g)$ and

$$
\frac{\partial_{m+}D_{N,k}(L;0,g)}{gL}
=\min_{\substack{S\subseteq\{1,\ldots,N-1\}\\ \sum_{j\in S}j=k\pmod N}}
\sum_{j\in S}\frac{t_j(L,g)}{gL}.
\tag{13}
$$

Thus (4)–(5), together with

$$
\liminf_{L\to\infty}\min_j\frac{t_j(L,g)}{gL}>0,
\tag{14}
$$

would establish every nonreference coefficient as positive. Equation (14) is an independent extensive Gram lower bound; finite-circle faithfulness does not prove it.

If, more strongly,

$$
\frac{t_j(L,g)}{gL}\longrightarrow c_N\sin(\pi j/N),\qquad c_N>0,
\tag{15}
$$

then (12)–(13) give the sine law. The minimum in (13) equals $c_N\sin(\pi k/N)$: write $\zeta=e^{2\pi i/N}$ and use the telescoping product inequality

$$
|1-\zeta^{\sum_{j\in S}j}|
\leq\sum_{j\in S}|1-\zeta^j|,
$$

with equality available from the singleton $S=\{k\}$. This is an all-rank algebraic step. The unresolved content is (4), (5), (14), and the dynamical ratio in (15), or an alternative estimate of the minima in (13).

## Why the diagonal condition cannot be omitted

The reduced susceptibility (5) only sees matrix elements from $P$ to $Q$. It says nothing about $QW_LQ$. This distinction has a direct quantitative diagnostic in the actual model.

Suppose normalized vectors $\eta_L\in\operatorname{Ran}Q$ have

$$
K_L[\eta_L]=o(x),\qquad
W_L[\eta_L]\leq x(\beta_{k,L}-\varepsilon)
\tag{16}
$$

for some fixed $\varepsilon>0$. Any permissible constant in (4) must then obey

$$
A_{k,L}\geq
\frac{\varepsilon x}{K_L[\eta_L]}\longrightarrow\infty.
\tag{17}
$$

This is precisely an improving tangent branch invisible to the finite-ground matrix. It can invalidate the bridge even if the off-diagonal susceptibility stays controlled. Conversely, if (4) is uniform, the only remaining obstruction in this criterion is growth of the source-weighted ground-to-excited coupling in (5), not necessarily closure of the spectral gap itself.

The previous unit's [tangent characterization](../../adjoint-qcd2-sine-law-2/work/mass-tangent.md) remains the unconditional description. The present criterion provides a narrower, explicit route for recovering the finite-ground formula. It should be pursued only if current-algebra or positive-cone identities control both blocks of the mass source; bounding a ground-state two-point susceptibility by itself does not complete the problem.
