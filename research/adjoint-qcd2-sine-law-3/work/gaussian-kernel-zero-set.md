# Gaussian kernel zero set

Date: 2026-11-15. Status: probability criteria for the primitive-flux cap route. Finite-dimensional analytic continuation along all Gaussian coordinate directions turns a positive-probability minimal-kernel event into an almost-sure statement. A second, stronger criterion needs only countably many Cameron–Martin subspaces: if every admitted configuration has a proper analytic fiber in one of them, the bad event is null directly. The latter works conditionally with unrelated exterior or holonomy variables fixed. Neither criterion by itself establishes the required analytic continuation or proper-fiber coverage for the physical Yang–Mills law.

## Finite-section criterion

Let $\gamma=\bigotimes_{j\geq1}\gamma_j$ be a countable product of nondegenerate real Gaussian measures, and let $B$ be measurable in its completed product sigma algebra. Suppose that for every $n$, for almost every tail $y=(x_{n+1},x_{n+2},\ldots)$, the section

$$
B_y=\{x\in\mathbb R^n:(x,y)\in B\}
\tag{1}
$$

is either Lebesgue null or has Lebesgue-null complement. Then

$$
\boxed{\gamma(B)\in\{0,1\}.}
\tag{2}
$$

Indeed, write $\mathcal T_n=\sigma(x_{n+1},x_{n+2},\ldots)$ and $q_n=\mathbb E[1_B\mid\mathcal T_n]$. The section assumption and the strictly positive Gaussian density give $q_n\in\{0,1\}$ almost surely. Conditional variance then gives

$$
\mathbb E[(1_B-q_n)^2]=\mathbb E[q_n(1-q_n)]=0.
$$

Thus $B$ is tail-measurable modulo null sets for every $n$, and is independent of the first $n$ coordinates. The finite-coordinate cylinder events generate the whole product sigma algebra, so $B$ is independent of itself. Hence $\gamma(B)=\gamma(B)^2$.

This argument applies to a separable Gaussian distribution space by choosing Gaussian coordinates which generate its completed sigma algebra. It does not require the enhanced random field itself to be a linear Gaussian variable. The enhancement may be a measurable function of the Gaussian coordinates, provided its translated versions satisfy the section hypothesis.

A published stronger sufficient condition is global analytic dependence on a Hilbert space with a nondegenerate decomposable measure: [Agrachev–Kuksin–Sarychev–Shirikyan, §1.3, Theorem 1.6](https://www.numdam.org/item/AIHPB_2007__43_4_399_0.pdf). Their proof also uses finite-section zero-one behavior. The formulation (1) isolates the weaker property actually needed here.

## Analytic rank locus

For each fixed admissible tail, suppose the family of bounded Fredholm operators $T_y(x)$ is real analytic locally at every $x\in\mathbb R^n$. The local realizations may use different analytic operator charts, provided their transitions preserve the kernel and the bad-kernel event agrees on overlaps. No radius of analyticity uniform in $x$ or in $y$ is needed.

For an integer $r$, consider

$$
B_y=\{x:\dim\ker T_y(x)\geq r\}.
\tag{3}
$$

Near any point, split the domain and target into the finite kernel/cokernel parts and complements on which the relevant operator block is invertible. Its analytic Schur complement is a finite matrix $M(x)$ and

$$
\dim\ker T_y(x)=\dim\ker M(x).
\tag{4}
$$

The rank condition in (3) is therefore the simultaneous vanishing of finitely many analytic minors. A sum of their squared real and imaginary parts gives one local real-analytic defining function. The bad set is closed and locally real analytic.

Such a set in the connected space $\mathbb R^n$ is either the whole space or Lebesgue null. To see the only point requiring continuation, suppose it has positive measure. A countable chart cover and the [finite-dimensional analytic zero theorem](https://arxiv.org/abs/1512.07276) imply that it contains an open subset. Its interior is also closed: at a boundary point, all local defining functions vanish on an open part of a connected chart, and hence throughout that chart. Connectedness then makes the bad set the whole space.

Equations (3)–(4) therefore imply the section hypothesis (1), even without a global scalar determinant. For a Dirac family one can use the compact-perturbation Fredholm realization $J+C$ from [rough-dirac-domain.md](rough-dirac-domain.md), as long as its finite-coordinate analytic dependence and the physical bundle identification have actually been established.

If every configuration has at least the protected kernel dimension $r_0$, and

$$
\gamma\{\dim\ker T=r_0\}>0,
\tag{5}
$$

then (2), applied to $r=r_0+1$, proves that the kernel is minimal almost surely. The allowed parity increments can be retained without changing this argument.

## Required orbit scope

The analyticity assumption must cover the entire connected finite-coordinate fiber, including its rank-changing points. Analyticity in a neighborhood of almost every basepoint is insufficient. For example,

$$
f(x)=
\begin{cases}
0,&x_1\leq0,\\
e^{-1/x_1^2},&x_1>0
\end{cases}
\tag{6}
$$

is smooth and is real analytic near Gaussian-almost-every point, but its zero set has Gaussian probability $1/2$. The exceptional hyperplane separates the two analytic pieces.

One convenient sufficient formulation is a measurable full-probability set invariant under every finite Gaussian-coordinate shift, on which the enhanced translation action is defined and the operator rank locus has analytic charts at every translated point. Fubini then gives the required complete fibers for almost every tail. Merely intersecting good events over rational shifts does not by itself prove analytic continuation at all real shifts; a compatible continuity or extension argument is still required.

## Extra variable and bridge

If a law also contains an independent parameter $Y$, but only the Gaussian coordinates are known to be analytic directions, the conclusion is only

$$
\mathbb P(B\mid Y)\in\{0,1\}
\quad\text{almost surely}.
\tag{7}
$$

A single positive-probability minimal-kernel event does not exclude whole bad $Y$ fibers. To obtain unconditional zero-one behavior, one may include $Y$ in every finite section when it ranges over a connected finite-dimensional analytic manifold, has a positive smooth density, and the joint rank locus is analytic throughout that manifold. Otherwise a separate nontriviality statement is needed for almost every $Y$.

A bridge obtained by conditioning on a nonlinear endpoint is not automatically another Gaussian product law. Nor does an absolutely continuous restriction to times before the endpoint establish the complete-fiber hypothesis for the terminal observable. A proved null event under the actual unconditioned joint law does disintegrate to a null event for endpoint-almost-every value. It need not do so for every individually prescribed endpoint.

These distinctions matter for the torus's coupled Gaussian curvature, holonomy, and commutator variables. A zero-one theorem for the raw Gaussian noise alone cannot silently replace the actual joint law.

## Conditional positive cap

Once a nonnegative cofactor is known to satisfy $C>0$ almost surely under the actual primitive-flux joint law, conditioning on the entire rough exterior is immediate. For its exterior sigma algebra $\mathcal E$,

$$
\boxed{\mathbb E[C\mid\mathcal E]>0\quad\text{almost surely}.}
\tag{8}
$$

Indeed, on the $\mathcal E$-measurable set where this expectation is zero, the integral of $C$ is zero, contradicting $C>0$ almost surely unless the set is null. Integrability, or a separately established finite conditional integral, is required to strengthen (8) to a finite positive quantity.

If this conditional statement is to be used with the ordinary fermion-weighted exterior measure, the ordinary exterior marginal must also be absolutely continuous with respect to the primitive-flux exterior marginal. That comparison is separate from Gaussian analyticity. After it is supplied, multiplying the ordinary marginal by a finite nonnegative fermion weight cannot revive an exceptional set of zero measure.

The criterion supplies no lower bound on the conditional expectation, on the ratio to the ordinary cap amplitude, or on the measure of exteriors where that ratio exceeds a fixed constant. Those remain the quantitative requirements for an extensive bulk mass response.

## Countable proper-fiber criterion

There is a useful alternative to global zero-one behavior. Let $\gamma$ be a Gaussian measure on a separable space, let $B$ be the measurable bad event, and let $\{H_j\}_{j\geq1}$ be a countable collection of finite-dimensional subspaces of its Cameron–Martin space. For each $j$, assume that for almost every conditional Gaussian fiber parallel to $H_j$, the bad set is a closed real-analytic subset of the whole connected fiber. The subspaces need not be nested or span all Gaussian directions.

Choose a basis $h_{j,1},\ldots,h_{j,d_j}$ and put $h_j(t)=\sum_i t_i h_{j,i}$. Define the measurable set

$$
E_j=
\bigcup_{q\in\mathbb Q^{d_j}}
\{x:x+h_j(q)\notin B\}.
\tag{9}
$$

On every regular analytic fiber, its good set is open. Therefore a real good point exists on that fiber if and only if a rational parameter in (9) detects one. On such fibers, $E_j$ is precisely the union of fibers which are not wholly contained in $B$, and is invariant under all $H_j$ translations. Exceptional fibers can be discarded; invariance modulo a null set is enough.

The Gaussian measure splits along $H_j$ into an independent nondegenerate finite Gaussian factor and a Gaussian remainder. More explicitly, for an orthonormal Cameron–Martin basis of $H_j$, its Gaussian coordinates $\xi_i$ satisfy

$$
X=Y_j+\sum_{i=1}^{d_j}\xi_i h_{j,i},
\qquad Y_j\text{ independent of }(\xi_1,\ldots,\xi_{d_j}).
$$

On a fiber in $E_j$, the analytic bad locus is proper and hence has finite-dimensional Lebesgue measure zero. Gaussian absolute continuity and Fubini consequently give

$$
\gamma(B\cap E_j)=0
\quad\text{for every }j.
\tag{10}
$$

It follows that

$$
\boxed{
\gamma\!\left(\bigcup_{j\geq1}E_j\right)=1
\quad\Longrightarrow\quad
\gamma(B)=0.
}
\tag{11}
$$

Thus it is enough that almost every admissible configuration have a good translate in at least one of the countably many $H_j$ fibers. The choice of $j$ and of the witnessing translate may depend on the configuration. The measurable rational description (9) removes any need to choose those witnesses measurably. No global zero-one law, global analytic scalar function, or analytic mixing of additional holonomy variables enters this argument.

A complex witness may establish that a real fiber is proper. Precisely, suppose its bad-rank locus is the real restriction of a holomorphic Fredholm rank locus on a connected complex continuation domain containing a real open neighborhood and the complex witness. If the entire real fiber were bad, its local defining minors would vanish on that real neighborhood; holomorphic uniqueness and connected continuation would make the complex witness bad as well. A complex point outside the same continuation domain supplies no such conclusion. This qualification retains the same requirement to pass through rank-changing points as in the real argument above.

The criterion applies separately under a conditional factorization

$$
\nu(d\eta)\,\gamma_\eta(d\xi).
\tag{12}
$$

If, for $\nu$-almost every fixed $\eta$, the conditional Gaussian law has the analytic-fiber property and the coverage in (11), then the conditional bad probability is zero for almost every $\eta$. The spaces and their bases may depend measurably on $\eta$; no analyticity in $\eta$ is required. Conditioning on data carried by an orthogonal Gaussian factor is one way to retain such a Gaussian complement. Identifying that factorization in an actual bridge construction is a separate obligation.

Finally, any joint law absolutely continuous with respect to (12) inherits the null event. This permits a proved Gaussian-complement result to survive an additional finite nonnegative density, without asserting that an arbitrary bridge law or fermion-weighted law already has the needed absolute continuity.
