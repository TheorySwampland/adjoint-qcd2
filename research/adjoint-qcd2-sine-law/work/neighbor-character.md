# Independence of the neighboring fundamental characters

Date: 2026-10-29. Status: a complete algebraic derivation, pending independent review. This is a possible uniqueness tool for the mass-operator matrix; it is not a proof that the physical mass operator has the assumed graph support.

## Motivation

The [infrared induction calculation](ir-all-rank.md) supplies one actual simple boundary condition in every center sector, induced from a fundamental representation. Their coefficients in the primary basis are proportional to fundamental characters. If the mass operator is supported on the Hasse graph of abelian ideals, these known eigenvectors can determine its edge coefficients. The following lemma supplies the local linear independence needed for that argument.

## Polynomial lemma

Fix $N\geq2$, put $q=e^{i\pi/N}$, and let $Z$ be an $N$-element subset of a rotated regular $2N$-gon containing exactly one point from each antipodal pair. Let $\mathcal E$ be any collection of unordered pairs $\{u,v\}\subset Z$ satisfying

$$
v=-qu\quad\text{or}\quad u=-qv.
$$

For $e=\{u,v\}$, replace these two points by their negatives to obtain $Z_e$. Define

$$
P(t)=\prod_{z\in Z}(t-z),\qquad P_e(t)=\prod_{z\in Z_e}(t-z).
$$

Then the polynomials $P_e$, $e\in\mathcal E$, are linearly independent. Equivalently, the vectors of elementary symmetric polynomials

$$
\bigl(e_0(Z_e),e_1(Z_e),\ldots,e_{N-1}(Z_e)\bigr)
$$

are linearly independent. The omitted component $e_N$ is the same nonzero constant for every $e$, and is therefore already accounted for by $e_0=1$.

**Proof.** The pair replacement gives

$$
P_e(t)-P(t)=2t(u+v)\frac{P(t)}{(t-u)(t-v)}.
$$

Suppose $\sum_e c_eP_e=0$. The leading coefficient implies $\sum_e c_e=0$. Subtracting that multiple of $P$, dividing by $2tP(t)$ as a rational-function identity, and taking residues gives

$$
\sum_e\frac{c_e(u+v)}{(t-u)(t-v)}=0.
$$

Consider the graph on $Z$ with the selected pairs as edges. Orient a pair from $u$ to $v=-qu$. Each vertex has at most one incoming and one outgoing edge. Every component is therefore a path or a cycle. The edge numerator is nonzero because $q\ne1$.

For a path, the residue at an endpoint forces the coefficient of its incident edge to vanish. Removing this edge and repeating forces every coefficient on the path to vanish.

The multiplier $-q$ has order $2N$ when $N$ is even and order $N$ when $N$ is odd. Since $Z$ has only $N$ elements, a cycle is impossible for even $N$. For odd $N$, any cycle must use all $N$ vertices. There can then be only one component. Along that cycle,

$$
\frac{u+v}{u-v}=\frac{1-q}{1+q}
$$

is independent of the edge. The residue equation at each vertex equates the coefficients of its incoming and outgoing edges. All $c_e$ are equal, and $\sum_e c_e=0$ then makes them zero. This proves independence in every case.

## Application to an abelian ideal

Represent an abelian ideal of the positive Borel of $\mathfrak{sl}_N$ by a partition $\lambda=(\lambda_1\geq\cdots\geq\lambda_\ell>0)$ with $\lambda_1+\ell\leq N$:

$$
I_\lambda=\{(i,j):1\leq i\leq\ell,\ N-\lambda_i+1\leq j\leq N\}.
$$

Let $r=\sum_{(i,j)\in I_\lambda}(e_i-e_j)$, $\rho_i=(N+1)/2-i$, and

$$
z_i=\exp[-\pi i(r_i+\rho_i)/N].
$$

The branching condition for the vacuum and vector modules in the conformal embedding says that these are distinct points with no antipodal pair. Since their ratios are powers of $q$, they select exactly one point of each antipodal pair in a rotated $2N$-gon. The relevant branching description is [Komargodski–Ohmori–Roumpedakis–Seifnashri, Appendix D](https://arxiv.org/html/2008.07567v2#A4).

An upward Hasse edge adds one root $\alpha=e_i-e_j$. Before addition, row $i$ contains $N-j$ boxes and column $j$ contains $i-1$ boxes. The abelian rectangle condition separates all row indices from all column indices. Hence

$$
r_i=N-j,\qquad r_j=-(i-1),\qquad (r+\rho)_i-(r+\rho)_j=N-1.
$$

Consequently $z_i=-qz_j$. Adding the root multiplies $z_i$ by $q^{-1}$ and $z_j$ by $q$, replacing their unordered pair by $\{-z_i,-z_j\}$. Downward edges reverse the same operation. Thus the polynomial lemma applies to all Hasse neighbors of every ideal.

Because $\chi_{\omega_p}(z)=e_p(z)$, the fundamental-character vectors evaluated at the neighboring branching weights are linearly independent for every $N$.

## Conditional matrix uniqueness

Suppose two matrices $M$ and $\widetilde M$ have zero diagonal and are supported on this Hasse graph. Suppose $x_\lambda\ne0$, and both have the same eigenvalue on each of the $N$ vectors

$$
v_p(\lambda)=x_\lambda\chi_{\omega_p}(z_\lambda),\qquad p=0,\ldots,N-1.
$$

For a fixed row $\lambda$, subtracting the eigenvalue equations gives

$$
\sum_{\mu\sim\lambda}(M_{\lambda\mu}-\widetilde M_{\lambda\mu})x_\mu\chi_{\omega_p}(z_\mu)=0
$$

for every $p$. The lemma forces every edge difference in that row to vanish. Therefore $M=\widetilde M$.

This removes a potential ambiguity from weighted Hasse graphs once support and all induced eigenpairs are proved. Positivity and the Perron eigenvector alone provide fewer constraints and cannot replace them. The next calculation establishes the needed eigenpairs of the unweighted graph.

## Weyl denominator and the unweighted graph

Now take all allowed antipodal-pair flips, and assume $\prod_{z\in Z}z=1$. In the conformal-embedding application all polygon vertices obey

$$
z^{2N}=K,\qquad K=(-1)^{N+1}.
$$

Indeed, $r_i$ is an integer, $\rho_i$ is an integer or half-integer according to $N$, and the displayed identity follows directly. The antipodal selection gives the useful factorization

$$
P(t)P(-t)=(-1)^N(t^{2N}-K).
$$

Let $\Delta(Z)=\prod_{i<j}(z_i-z_j)$, and define

$$
x_Z=\sqrt{\frac{|\Delta(Z)|}{|\Delta(Z_0)|}},
$$

where $Z_0$ is the vacuum selection. The Weyl denominator formula identifies $x_Z=\sqrt{d_Z}$, with $d_Z=S_{0Z}/S_{00}$ the quantum dimension of the branching representation.

For an edge oriented as $u\longrightarrow v=-qu$, set $\theta=\pi/(2N)$ and

$$
a_e=\frac{i(u-v)P(-v)}{2u(u+v)P'(u)}
=-\frac{P(qu)}{2u\tan\theta\,P'(u)}.
$$

Differentiating the factorization at a root shows

$$
uP'(u)P(-u)=vP'(v)P(-v)=(-1)^N2NK.
$$

It follows that the expression for $a_e$ computed at the other endpoint is identical. Multiplying these two endpoint expressions gives

$$
|a_e|^2=
\prod_{w\in Z\setminus\{u,v\}}
\left|\frac{(u+w)(v+w)}{(u-w)(v-w)}\right|
=\frac{|\Delta(Z_e)|}{|\Delta(Z)|}.
$$

There is no sign ambiguity. Write $u=e^{i\alpha}$ and $w=e^{i\beta_w}$. Directly simplifying the phases in the first formula for $a_e$ yields

$$
a_e=\prod_{w\ne u,v}
\frac{\sin[(\alpha-\beta_w+\pi/N)/2]}
     {\sin[(\alpha-\beta_w)/2]}.
$$

Choose each difference $\alpha-\beta_w$ in $(0,2\pi)$. These differences are multiples of $\pi/N$. Neither zero nor $2\pi-\pi/N$ occurs: the latter would mean $w=qu$, antipodal to $v\in Z$. Every sine ratio is strictly positive. Therefore

$$
a_e=x_{Z_e}/x_Z>0.
$$

The total outgoing coefficient has a short residue proof. The rational function $P(qt)/(tP(t))$ has residue $1$ at zero and leading term $-1/t$ at infinity. Thus

$$
\sum_{u\in Z}\frac{P(qu)}{uP'(u)}=-2.
$$

For each $u$, exactly one of $qu,-qu$ lies in $Z$. When $qu\in Z$ its summand vanishes; otherwise it corresponds to precisely one edge oriented from $u$. Consequently

$$
\sum_e a_e=\cot\theta.
$$

Finally, compare the poles of

$$
\frac{i[P(qt)-P(q^{-1}t)]}{P(t)}
\quad\text{and}\quad
\sum_e\frac{2a_et(u+v)}{(t-u)(t-v)}.
$$

The first term at a root $u$ comes from the outgoing edge when it exists, and the second term from the incoming edge. The definitions above give equal residues. Both rational functions vanish at infinity. Hence they are equal, proving the polynomial identity

$$
\boxed{\displaystyle
\sum_{Z_e\sim Z}\frac{x_{Z_e}}{x_Z}P_e(t)
=\cot\theta\,P(t)+i[P(qt)-P(q^{-1}t)].}
$$

The coefficient of $t^{N-p}$ gives the complete family of eigenpairs of the unweighted adjacency matrix $A$:

$$
A\bigl[x_Ze_p(Z)\bigr]
=\left[\cot\theta-2\sin(\pi p/N)\right]x_Ze_p(Z),
\qquad 0\leq p<N.
$$

## Identification of the flip graph

Every Hasse edge is a pair flip, as proved above. Conversely, a pair with ratio $-q$ changes two lifted exponents $r_i+\rho_i$ by $+1,-1$ or by $-1,+1$, according as their difference is $N-1$ or $N+1$. The new exponents cannot collide: a collision would mean the original selection already contained an antipodal pair. The same observation prevents crossing the affine-alcove boundary. Thus the result remains a dominant, integrable vacuum/vector branching weight.

The Casimir change is $\pm N$. Since the branching weight of an abelian ideal $I$ has $C_2(r_I)=N|I|$, the ideal size changes by one. In partition coordinates the positive entries of $r_I$ are its row lengths and the negative entries are its reversed column lengths. A root change with size difference one therefore adds or removes exactly one box. The flip graph is precisely the Hasse graph. The detailed fusion and partition argument is recorded in [the infrared note](ir-all-rank.md).

The graph result plus neighboring-character independence can now be used as follows. If the Cardy mass matrix has the Hasse support and its fundamental-induced eigenvectors and eigenvalues are those in the infrared note, its matrix equals $-A$ in the normalization where the positive-mass neutral candidate has condensate $-\cot\theta$. This remains a statement inside that infrared model. The regulator limit and matching of its mass operator are separate requirements.
