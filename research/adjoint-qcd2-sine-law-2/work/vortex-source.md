# What vortex inequalities actually require

Date: 2026-10-29. Status: a primary-source comparison and two explicit reductions for the fixed-positive-mass vortex route. A finite-size Cartan vortex has a controlled isolated determinant cost, but the known inequalities require conditional partition-function control or a boundary-transfer contraction. Neither a finite vortex action nor a uniform single-block conditional probability proves the desired area law when blocks remain coupled. No strict positive string tension is established here.

## A usable conditional criterion

Let a physical rectangle contain $n$ disjoint vortex containers of fixed area $A_0$. For a container $D$ and its boundary data $\eta$, suppose its possible center twists have positive partition functions $Z_D(z;\eta)$, $z\in Z_N$. Put

$$
p_D(z\mid\eta)
=\frac{Z_D(z;\eta)}{\sum_{z'}Z_D(z';\eta)},
\qquad
\widehat p_D(k\mid\eta)
=\sum_z p_D(z\mid\eta)z^k.
\tag{1}
$$

If the container integration really factorizes conditionally on the retained boundary data and the Wilson character receives one center factor from each container, then

$$
|\langle W_k(C)\rangle|
\leq\prod_{i=1}^n\sup_\eta
|\widehat p_{D_i}(k\mid\eta)|.
\tag{2}
$$

This is the structure of the exact Mack–Petkova inequality. Their [original paper, Annals of Physics 125 (1980), equations (2.15)–(2.19)](https://www-library.desy.de/preparch/desy/postpr/1978/desy78-069.pdf) defines the center distribution by conditional container partition functions and obtains a product of the suprema of its Fourier coefficients. The stated setting is a positive local gauge measure with the Markov factorization; the paper treats gauge theories without charged fields and formulates its detailed geometry in three and four dimensions. The formula is a useful template for two-dimensional point-vortex containers, not a ready-made theorem for the present integrated Majorana measure.

For example, a pairwise oscillation bound

$$
|\log Z_D(z;\eta)-\log Z_D(z';\eta)|\leq B
\tag{3}
$$

implies $p_D(z\mid\eta)\geq e^{-B}/N$. Splitting off that uniform center mass gives, for every $k\ne0$,

$$
|\widehat p_D(k\mid\eta)|\leq1-e^{-B}<1.
\tag{4}
$$

If $n\geq c\,\operatorname{Area}(C)/A_0-O(\operatorname{Perimeter}(C))$, equations (2)–(4) yield a strictly positive area-law coefficient. For $Z_2$, the sharper bound is $\tanh(B/2)$.

The important estimate is (3) for a resampled physical-size block with arbitrary retained boundary data, together with the factorization used in (2). A classical configuration of finite action does not establish either property.

## A local finite-energy condition is not enough

There is a simple obstruction to dropping the factorization condition. Let $z_1,\ldots,z_n\in\{\pm1\}$ have the positive joint law

$$
\mathbb P(z_1,\ldots,z_n)
=2^{-n}\left(1+\lambda\prod_{i=1}^n z_i\right),
\qquad 0<\lambda<1.
\tag{5}
$$

Every one-coordinate conditional probability satisfies

$$
\mathbb P(z_i=\pm1\mid z_{j\ne i})
\geq\frac{1-\lambda}{2},
$$

and its conditional center-character expectation has magnitude $\lambda<1$. Nevertheless,

$$
\mathbb E\prod_{i=1}^n z_i=\lambda
\tag{6}
$$

for every $n$. There is no exponential suppression with the number of blocks.

Thus a uniform lower probability for each vortex class, even conditional on all other classes, does not by itself justify multiplying contraction factors. Integrating one block can leave a boundary-dependent factor correlated with the center product of the remaining blocks. The Markov/product structure in (2), or a genuine center-equivariant transfer-operator contraction replacing it, is material.

A possible stronger replacement is a positive boundary transfer kernel with a uniform center-averaging minorization. On each nontrivial center-character subspace, the averaging part vanishes and the remaining kernel has norm strictly below one. Composition then gives an exponential bound. Constructing that positive boundary kernel for the determinant-coupled theory is a substantive new step.

## The Tomboulis–Yaffe alternative

[Kanazawa, arXiv:0808.3442v3, Theorem 2](https://arxiv.org/html/0808.3442v3#S2.SS2) proves, for a representation of nonzero N-ality,

$$
|\langle W_R(C)\rangle|
\leq
2\left[
1-\frac1N\sum_{z\in Z_N}\frac{Z_\Lambda^{(z)}}{Z_\Lambda}
\right]^{A_C/(L_\mu L_\nu)}.
\tag{7}
$$

The proof uses site-reflection positivity and the algebra of center twists. Its stated zero-N-ality matter extension requires a coupling that preserves reflection positivity; it does not state a theorem for a single Majorana Pfaffian merely because that Pfaffian is positive.

For (7) to yield an area law in the infinite torus, the bracket must decay exponentially in the transverse area. Bounded vortex free energy, or a positive finite ratio of twisted and untwisted partition functions, is weaker. The source's exactly solved two-dimensional pure-gauge example verifies the criterion using character coefficients, not just finite classical vortex action.

The existing finite-regulator reflection obstruction in this research unit also means that the relevant reflection hypothesis must be established for the precise continuum/comparison formulation before using (7).

## Why the integrated adjoint determinant changes the issue

At finite cutoff an adjoint fermion factor is unchanged by multiplying a fundamental link by a center element. This is useful for thin-center conditional calculations. It does not make the determinant local in the remaining adjoint gauge variables.

A thick physical-size vortex changes those adjoint variables in its core. Once the fermions have been integrated out, disjoint interiors need not be conditionally independent given only their ordinary gauge boundary links. The determinant can connect the blocks through its boundary Schur complement. Keeping Grassmann boundary variables retains locality but does not immediately supply a positive classical conditional measure of the kind used in (2).

The [determinant-seam](determinant-seam.md) and [boundary-trace](boundary-trace.md) results identify the appropriate analytic difficulty: positive mass gives a resolvent operator-norm bound and spatial decay, while the determinant comparison still needs trace/Schatten control with the local normalization retained. Positivity and center blindness do not remove that step.

## The thin-center bound loses its continuum scale

There is a precise finite-cutoff statement behind the center-blindness observation. Consider a fully discretized two-dimensional positive heat-kernel gauge measure on a simply connected lattice, and condition on all adjoint link variables. Choose fundamental lifts $\widetilde U$ of those variables. The remaining center plaquette variables are independent after a center tree gauge, with conditional weights

$$
p_t(z\mid\widetilde U_p)
=\frac{K_t(z\widetilde U_p)}{\sum_{z'}K_t(z'\widetilde U_p)}.
\tag{7a}
$$

The adjoint fermion factor cancels from this conditional distribution. At fixed $t>0$, compactness and strict positivity of the group heat kernel give

$$
\rho_k(t):=\sup_{U\in G}
\left|\frac{\sum_z z^k K_t(zU)}{\sum_zK_t(zU)}\right|<1,
\qquad k\ne0.
\tag{7b}
$$

For a contractible Wilson loop, the independent center plaquettes inside it supply a factor $\rho_k(t)$ per plaquette. This is a genuine finite-cutoff area bound. Global torus constraints require separate boundary bookkeeping; they are not needed for the simply connected statement.

It is not a continuum lower bound. At $U=1$, the small-time heat-kernel estimate suppresses every nontrivial center image by $\exp[-d(1,z)^2/(4t)]$, up to polynomial factors. Consequently $\rho_k(t)\to1$ with an exponentially small deficit as $t\downarrow0$. The area coefficient obtained from (7b), $-\log\rho_k(t)$ divided by the elementary plaquette area, tends to zero when $t$ is proportional to that area. The same degeneration occurs in an anisotropic Trotter limit with $t\propto g^2a\,\Delta\tau$.

Thus fine-link center blindness yields conditional independence exactly where the vortex core is microscopic, but the resulting bound loses its scale. A physical-size coarse block must resample adjoint variables as well. It is at that step that the nonlocal determinant and its boundary data return.

## An isolated smooth Cartan vortex does have finite cost

A useful quantitative source is [Fry, arXiv:hep-th/0111244, equations (3) and (11)–(18)](https://arxiv.org/html/hep-th/0111244v1#S3). For the two-dimensional Abelian Dirac determinant relative to the free determinant, square-integrable curvature $b$ obeys

$$
-\frac{\|b\|_2^2}{4\pi m^2}
\leq\log\det_{\mathrm{QED}_2}(b;m)\leq0.
\tag{8}
$$

The lower bound is Abelian. The source separately states a non-Abelian upper bound; it does not extend the lower bound to arbitrary non-Abelian backgrounds or to ratios around an arbitrary background.

For an isolated SU($N$) Cartan center vortex, choose

$$
H=\operatorname{diag}(1,\ldots,1,1-N)/N,
\qquad F=H\,b,
\qquad \int b=2\pi.
$$

Then $\exp(2\pi iH)=zI$. The adjoint representation has $N-1$ charged root pairs of charge one and neutral remaining components. An adjoint Majorana on each charged real pair is one charged Dirac field. In the positive Pfaffian orientation, (8) therefore gives

$$
\log\frac{\operatorname{Pf}_{\mathrm{adj}}(H b;m)}
{\operatorname{Pf}_{\mathrm{adj}}(0;m)}
\geq-\frac{N-1}{4\pi m^2}\|b\|_2^2.
\tag{9}
$$

For a smooth fixed-shape flux profile spread over area $A_0$, $\|b\|_2^2=C/A_0$. Its classical gauge action is also finite, of order $C_N/(g^2A_0)$. Thus a physical area of order $m^{-2}$ has a nonzero isolated weight at fixed $m>0$.

More explicitly, with $\operatorname{tr}H^2=(N-1)/N$ and $b=(2\pi/A_0)$ times a normalized fixed shape, the classical-plus-fermion cost is bounded above by

$$
\frac{C_{\mathrm{shape}}(N-1)}{A_0}
\left[\frac{4\pi^2}{Ng^2}+\frac{\pi}{m^2}\right].
\tag{9a}
$$

Taking $A_0=\xi m^{-2}$ makes this finite uniformly for $m/g$ in a fixed bounded interval, with constants depending on $N,\xi$ and the shape. This is the quantitative origin of the candidate $m^2$ vortex-density scale; no probability interpretation for the interacting conditional measure is being inferred.

This suggests an admissible scale for a possible coarse-block positivity proof: if a uniform conditional contraction could be established on such blocks, an $O(m^2)$ lower bound would already be compatible with the conjectured $O(gm)$ slope. Equation (9) does not prove that contraction.

## Why an absolute determinant bound is not a ratio bound

Applying (8) to a background plus a vortex bounds the result in terms of the norm of the whole background curvature. It does not cancel the unchanged exterior. In particular, it supplies no volume-independent estimate for

$$
\frac{\det(D_{A+\delta A}+m)}{\det(D_A+m)}
\tag{10}
$$

when $A$ is arbitrary. The operator inverse bound $1/m$ is also insufficient: differentiating a determinant traces the inverse against the perturbation and requires more than its largest singular value.

There is a direct strong-field warning even in the Abelian problem. In a quantized constant positive magnetic field $B$ on a flat torus of area $A$, the spinor heat trace per area is $B\coth(Bt)/(2\pi)$. Up to a $B$-independent finite-volume normalization, the proper-time determinant is

$$
\frac1A\log\det(B;m)-C_{m,\mathrm{torus}}
=-\frac1{4\pi}\int_0^\infty\frac{dt}{t^2}
e^{-m^2t}\bigl[Bt\coth(Bt)-1\bigr].
\tag{11}
$$

This follows by summing the zero Landau level and the paired levels $2Bn$. Differentiating (11) and scaling $u=Bt$ gives

$$
\frac1A\frac{\partial}{\partial B}\log\det(B;m)
=-\frac1{4\pi}\log(B/m^2)+O(1),
\qquad B\to\infty.
\tag{12}
$$

For a fixed positive flux-density increment $\delta B$,

$$
\log\frac{\det(B+\delta B;m)}{\det(B;m)}
=-\frac{A\delta B}{4\pi}\log(B/m^2)+O(1).
\tag{13}
$$

Along quantized flux values on the torus, the ratio therefore tends to zero. A fixed positive mass does not give a uniform lower ratio for adding a fixed same-oriented flux to every background. The Cartan adjoint decomposition inherits this warning.

This does not rule out a conditional partition-function estimate obtained by resampling the block, symmetrizing vortex orientations, or controlling the gauge-integrated ratio. It rules out replacing that estimate by a pointwise all-background consequence of the mass gap or the isolated bound (9).

## Next statement worth proving

The literature comparison leaves a specific target rather than a new positivity result. One needs a fixed-physical-area center-twist comparison which retains the fermion boundary data and yields either:

* the conditional product structure and uniformly contracted Fourier factors in (2), with all determinant boundary effects controlled; or
* a positive boundary-transfer contraction on every nontrivial center-character subspace.

The estimate must be uniform in the exterior volume and survive the continuum limit. The subsequent identification of its Wilson-loop area coefficient with the stipulated circular sector-energy density must also be supplied. No result located here establishes those requirements for the specified adjoint-Majorana regulator.

One exact transfer criterion makes the second option concrete. Let $P_D$ be a positive Markov operator on a retained boundary state space with a center action, preserving each center-character subspace. Suppose it admits

$$
P_D=\varepsilon Q_D\Pi_Z+(1-\varepsilon)R_D,
\qquad
\Pi_Z=\frac1N\sum_{z\in Z_N}U_z,
\qquad \varepsilon>0,
\tag{14}
$$

where $Q_D,R_D$ are Markov contractions and $Q_D$ preserves the character decomposition. Then on a nontrivial character, $\Pi_Z=0$ and $\|P_D\|\leq1-\varepsilon$. Successive such operators contract multiplicatively, unlike the one-coordinate conditional estimate in (5). The same algebra works for unital completely positive boundary maps with an operator-norm contraction and a genuine center-averaging component.

Equation (14) is a sufficient center-refresh estimate, not a construction of a boundary map for this gauge theory. In particular, a positive Pfaffian does not by itself provide a positive Markov or completely positive spatial boundary transfer, nor a circumference-independent $\varepsilon$. Establishing that structure on fixed physical blocks is the remaining positivity theorem.

