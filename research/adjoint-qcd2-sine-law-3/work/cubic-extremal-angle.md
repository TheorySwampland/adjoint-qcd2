# Extremal cubic direction at every rank

Date: 2026-11-01. Status: a new all-grade representation-theoretic obstruction; awaiting independent review. The actual affine current module contains extremal joint grade/Cartan lines on which the commuting cubic coordinates are explicit. Periodic coroot spectral flow carries these lines through a full-rank affine lattice of cubic eigenvalues. At any fixed holonomy, their normalized directions are dense in the entire unit sphere, including on shells whose radius tends to infinity. Finite Lie-algebra lowering and an exact bounded-holonomy comparison give the same angular closure even after fixing the Cartan weight. Therefore the exact representation does not restrict the cubic directions to a fixed finite Weyl or Coxeter orbit. No claim is made about the weight of these vectors in an interacting current ground or tangent family.

## Input and convention

Use the exact Ramond factorization and the cubic identities from [primary-code-energy.md](primary-code-energy.md). Put $r=N-1$, $d=N^2-1$, and $\kappa=N/2$, with the current and Cartan metrics fixed there. Write $\mathcal M_{\rm ch}$ for a retained faithful representation of the chiral multiplicity Clifford algebra, with the inherited parity completion when needed. Its generators satisfy

$$
\{c_i,c_j\}=2\delta_{ij},\qquad
F_0^H=\sum_{i=1}^rF_{i,0}^H\otimes c_i,
\qquad
\mathcal G_h=\sum_{i=1}^rQ_i(h)\otimes c_i.
$$

The relevant exact identities are

$$
\{F_0^H,F_0^K\}=\delta_{HK},
\qquad
\{\mathcal G_0,F_0^H\}=\kappa^{-1/2}J_0^H,
\qquad
Q_i(h)=Q_i(0)-\sqrt\kappa\sum_Hh_HF_{i,0}^H,
\tag{1}
$$

and

$$
[Q_i(h),Q_j(h)]=0,
\qquad
\sum_iQ_i(h)^2
=L_0-h\cdot J_0+\frac\kappa2|h|^2-\frac d{48}.
\tag{2}
$$

Every coefficient in (1) preserves the finite joint grade/Cartan block. The current module is the integrable positive-energy affine module $V_\rho$ with all affine Dynkin labels equal to one. Its lowest affine-grade finite module has highest weight $\rho$ and a one-dimensional highest-weight line. Choose a unit vector $v_0$ on that line and write

$$
J_0^Hv_0=\mu_{0,H}v_0,
\qquad
L_0v_0=E_0v_0.
\tag{3}
$$

No conversion of $\mu_0$ to a differently normalized root metric will be needed.

## Scalar frame on a one-dimensional current block

On the line $\mathbb Cv_0$, define real scalars $M_{Hi}$ and $a_i$ by

$$
F_{i,0}^Hv_0=M_{Hi}v_0,
\qquad
Q_i(0)v_0=a_iv_0.
$$

The Cartan CAR in (1) gives

$$
MM^{\mathsf T}=\frac12I_r.
\tag{4}
$$

Since $M$ is square, it is invertible and also $M^{\mathsf T}M=I_r/2$. The anticommutator Ward identity in (1) gives

$$
2Ma=\frac{\mu_0}{\sqrt\kappa},
\qquad
a=\frac1{\sqrt\kappa}M^{\mathsf T}\mu_0.
\tag{5}
$$

Thus $O=\sqrt2M$ is a real orthogonal matrix, and the cubic joint eigenvalue on this line is exactly

$$
q_0(h)=\frac1{\sqrt\kappa}M^{\mathsf T}(\mu_0-\kappa h).
\tag{6}
$$

In particular, the centered cubic operator vanishes on this line tensored with the Clifford module:

$$
\left(\mathcal G_0-\frac{\mu_0\cdot F_0}{\sqrt\kappa}\right)
\bigl(v_0\otimes\mathcal M_{\rm ch}\bigr)=0.
\tag{7}
$$

The denominator in (7) is $\sqrt\kappa$, as follows from (1); equivalently it is $\mathcal G_{\mu_0/\kappa}$. Comparing (2) and (6) yields the exact equality

$$
E_0-\frac d{48}=\frac{|\mu_0|^2}{2\kappa}.
\tag{8}
$$

This argument uses one-dimensionality and the full Cartan CAR, rather than inferring a direction from the scalar radius.

## Periodic coroot translation

Let $\Lambda_{\rm cr}$ be the full-rank lattice of Cartan vectors $t$ such that $x\mapsto\exp(ix t)$ is a periodic $\mathrm{SU}(N)$ loop in the dimensionless circle convention. Thus $\alpha(t)\in\mathbb Z$ for each root. These are ordinary liftable gauge loops, not center-twisted loops.

The [inherited current factorization](../../adjoint-qcd2-sine-law-2/work/ramond-current-factor.md#gauss-law-and-the-closed-form) includes periodic coroot loops among the transformations implemented by currents alone. In the chiral representation their implementers $U_t$ can be projective, but their scalar projective phases disappear from conjugation. On the full Ramond factorization they act as $U_t\otimes I$ on the multiplicity Clifford algebra. Choose the sign of $t$ so that

$$
U_t^\dagger F_n^\alpha U_t=F_{n+\alpha(t)}^\alpha,
\qquad
U_t^\dagger F_n^H U_t=F_n^H.
\tag{9}
$$

The second equality is pointwise: a torus-valued loop fixes every Cartan fermion. In particular, no normal-ordering shift is possible for $F_0^H$ itself.

The standard affine spectral-flow formulas in this normalization are

$$
U_t^\dagger J_n^H U_t=J_n^H+\kappa t_H\delta_{n0},
\qquad
U_t^\dagger J_n^\alpha U_t=J_{n+\alpha(t)}^\alpha,
\tag{10}
$$

$$
U_t^\dagger L_0U_t=L_0+t\cdot J_0+\frac\kappa2|t|^2.
\tag{11}
$$

The central shift in (10) is fixed by preservation of the affine commutators. The linear term in (11) is fixed by the mode shift in (10), and its scalar is the usual Sugawara normal-ordering correction. These formulas retain the actual level $\kappa$ and do not use a conventional root-length formula for $\rho$. The loop-group covariance of affine Dirac families and their shifted energy is also given in [Freed–Hopkins–Teleman, *Loop groups and twisted K-theory III*, §12.2–12.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p05-p.pdf).

Set $v_t=U_tv_0$. Equations (10)–(11) give

$$
\mu_t=\mu_0+\kappa t,
\qquad
E_t=E_0+t\cdot\mu_0+\frac\kappa2|t|^2.
\tag{12}
$$

The full joint $(L_0,J_0)$ eigenspace at $(E_t,\mu_t)$ is one-dimensional: applying $U_t^\dagger$ maps that eigenspace bijectively to the one in (3). This is the affine extremal line, not merely a chosen vector in a possibly larger block.

Because $U_t$ acts only on the current factor and fixes each $F_0^H$, comparing the faithful Clifford coefficients in (9) gives

$$
U_t^\dagger F_{i,0}^HU_t=F_{i,0}^H.
\tag{13}
$$

Therefore the scalar Cartan frame on every $v_t$ is the same matrix $M$. Repeating (5) on the one-dimensional line $\mathbb Cv_t$ gives the exact joint cubic spectrum

$$
\boxed{\displaystyle
Q_i(h)v_t=q_{t,i}(h)v_t,
\qquad
q_t(h)=\frac1{\sqrt\kappa}M^{\mathsf T}
(\mu_0+\kappa t-\kappa h)
=\sqrt{\frac\kappa2}\,O^{\mathsf T}
\left(t+\frac{\mu_0}{\kappa}-h\right).}
\tag{14}
$$

In particular, $E_t-d/48=|\mu_t|^2/(2\kappa)$, consistently with (8) and (12). Deriving (14) does not require a separate assertion about how the normal-ordered cubic transforms under $U_t$: the invariant Cartan zero-mode frame and its anticommutator Ward identity already fix it.

## Full angular closure

At a fixed holonomy $h$, the vectors in (14) form a full-rank affine lattice in $\mathbb R^r$, with an invertible scalar-orthogonal linear part. Let $\omega\in S^{r-1}$ and $R\to\infty$. A full-rank lattice has finite covering radius, so choose $t_R\in\Lambda_{\rm cr}$ with

$$
\left|t_R-\sqrt{\frac2\kappa}\,R O\omega\right|\leq C_\Lambda.
$$

Equation (14) then implies

$$
q_{t_R}(h)=R\omega+O_{N,h}(1),
\qquad
|q_{t_R}(h)|=R+O_{N,h}(1),
\qquad
\frac{q_{t_R}(h)}{|q_{t_R}(h)|}\longrightarrow\omega.
\tag{15}
$$

Consequently

$$
\boxed{\displaystyle
\bigcap_{R_0>0}\overline{\left\{
\frac{q}{|q|}:q\in\operatorname{jointspec}Q(h),\ |q|\geq R_0
\right\}}=S^{N-2}.}
\tag{16}
$$

The rank-one sphere in (16) consists of its two signs; for every larger rank the closure is the full continuous sphere. More precisely, (15) places the approximating eigenvectors on shells of bounded absolute thickness around every radius $R$. At the occupied scale $R\asymp gL$, their affine grades are of order $(gL)^2$, exactly the radial scale appearing in the current-ground moment theorem.

Therefore no fixed finite union of Weyl or Coxeter orbits can contain the normalized joint spectrum at all grades when $N>2$. More generally, no fixed closed proper subset of the sphere can contain its high-radius closure. Finite Weyl or Coxeter covariance merely permutes these available directions; it does not restrict them to finitely many values.

## Fixed Cartan weight

The angular conclusion is not caused solely by allowing the Cartan weight to grow. At $h=0$, the zero-mode current Ward identity gives

$$
[J_0^A,Q_i(0)]=0
\quad\text{for every finite Lie-algebra generator }A.
\tag{17}
$$

Thus all $Q_i(0)$ act by the same scalars $q_{t,i}(0)$ on the finite-dimensional $\mathfrak{su}(N)$ module generated by $v_t$ at grade $E_t$. Choose an irreducible summand with a nonzero component of the weight-$\mu_t$ vector. Its dominant highest weight $\lambda_t$ belongs to the same finite root-lattice coset as $\mu_0$, and

$$
|\lambda_t|\geq|\mu_t|\longrightarrow\infty
\qquad (|t|\to\infty).
$$

For the norm inequality, a Weyl transform $w\mu_t$ is dominant and is still a weight of this summand. Then $\lambda_t-w\mu_t$ is a nonnegative combination of simple roots, so $(\lambda_t+w\mu_t,\lambda_t-w\mu_t)\geq0$.

Fix a dominant weight $\mu$ in the coset $\mu_0+Q_{\rm root}$; one may simply take $\mu=\mu_0$. Every entry of the inverse Cartan matrix of the connected finite root system $A_{N-1}$ is strictly positive. Consequently, for a dominant $\lambda_t$ with norm tending to infinity, every simple-root coefficient of $\lambda_t$ tends to infinity. For all sufficiently large $|t|$,

$$
\lambda_t-\mu\in Q_+.
\tag{18}
$$

The required weight-saturation fact has an elementary root-string proof. Suppose a weight $\nu=\mu+\beta$ has already been reached, with $\beta=\sum_i n_i\alpha_i\in Q_+$ nonzero. Since $\mu$ is dominant,

$$
(\nu,\beta)=(\mu,\beta)+|\beta|^2>0.
$$

There is therefore an $i$ with $n_i>0$ and $(\nu,\alpha_i)>0$. The $\alpha_i$-$\mathfrak{sl}_2$ string contains $\nu-\alpha_i$, and its difference from $\mu$ remains in $Q_+$. Starting at $\nu=\lambda_t$ and iterating the finite height proves that $\mu$ is a weight of the irreducible summand. By (17), it has a unit vector $w_t$ with

$$
L_0w_t=E_tw_t,\qquad J_0w_t=\mu w_t,
\qquad Q_i(0)w_t=q_{t,i}(0)w_t.
\tag{19}
$$

For a non-dominant fixed weight in this coset, first apply a finite Weyl transformation, obtain (19) for its dominant representative, and transform back; (17) preserves the cubic eigenvalue.

Finally fix an arbitrary holonomy $h$. Put $B_i(h)=\sum_Hh_HF_{i,0}^H$. Taking the scalar Clifford coefficient in $(h\cdot F_0)^2=|h|^2I/2$ gives

$$
\sum_i B_i(h)^2=\frac{|h|^2}{2}I.
$$

Equations (1) and (19) imply the exact residual identity

$$
\sum_i\|(Q_i(h)-q_{t,i}(0))w_t\|^2
=\frac\kappa2|h|^2.
\tag{20}
$$

The operators $Q_i(h)$ commute and preserve the finite $(E_t,\mu)$ block. Their joint spectral measure on $w_t$ therefore has mean squared distance $\kappa|h|^2/2$ from $q_t(0)$. At least one joint eigenvalue $q'_t(h)$ in that same fixed-weight block obeys

$$
|q'_t(h)-q_t(0)|\leq\sqrt{\frac\kappa2}\,|h|.
\tag{21}
$$

Combining (15), used at $h=0$, with (21) proves the stronger statement

$$
\boxed{\displaystyle
\bigcap_{R_0>0}\overline{\left\{
\frac q{|q|}:q\in\operatorname{jointspec}
\left(Q(h)\big|_{J_0=\mu}\right),\ |q|\geq R_0
\right\}}=S^{N-2},
\quad \mu\in\mu_0+Q_{\rm root}.}
\tag{22}
$$

The grade is allowed to grow in (22), while the holonomy and Cartan weight are fixed. The approximating points again have radius $R+O_{N,h}(1)$. Thus a fixed-Cartan restriction does not restore a finite angular support theorem.

## Relation to affine Dirac kernel theorem

The literature does supply Weyl-orbit statements, but their object is different. [Landweber, *Multiplets of representations and Kostant’s Dirac operator for equal rank loop groups*, §9–10 and Theorem 16](https://arxiv.org/pdf/math/0005057), and [Meinrenken, *The cubic Dirac operator for infinite-dimensional Lie algebras*, Theorem 6.5](https://www.math.toronto.edu/mein/research/kmoody.pdf), describe the kernel of a relative affine Dirac operator on a representation tensored with the relevant spin module. Their squared-operator formulas are Casimir differences; the Weyl multiplets occur when those differences vanish. They are not a theorem that all positive-energy joint cubic directions form a fixed finite orbit.

Similarly, [Alekseev–Moreau, *On the Kostant conjecture for Clifford algebras*, Theorem 3.1 and §4–5](https://arxiv.org/pdf/1111.2141), identifies the odd Harish-Chandra images of primitive Clifford invariants with the principal Cartan filtration. In particular the cubic invariant projects to the Weyl vector. This is a finite-dimensional projection/evaluation statement. It neither removes the coroot translations in (14) nor constrains the spectral support of an interacting affine current ground.

## Physical boundary

The extremal vectors above are actual vectors of the prescribed affine module, not artificial matrix pencils. They settle the proposed purely spectral shortcut: the full representation allows every asymptotic angular direction.

They are not asserted to be gauge-theory tangent states, nor to carry appreciable ground-state probability. Their existence does not show that a neutral angular merge loses its primary response. A useful positive-response theorem could still control the *occupied* joint measure or the primary transport between occupied directions. Such a theorem needs the electric dynamics or another state-specific input; the Cartan zero-mode Clifford relations, the holonomy-linear cubic family, and full affine representation alone do not supply a finite angular support theorem.
