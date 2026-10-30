# Bulk mass slope from semiconcavity

Date: 2026-10-29. Status: a new derivation of a finite nonnegative bulk first mass coefficient at every fixed rank, using the uniform form bounds proved in [bulk-mass-bound.md](bulk-mass-bound.md). The argument does not require a volume-uniform spectral gap and does not interchange the finite-circle derivative with the thermodynamic limit. Nonvanishing and the sine profile remain open. The combined continuum and response proof chain awaits independent review.

## Result

For every fixed $N\geq2$, there are finite constants $\alpha_{N,k}\geq0$, independent of $g>0$, such that

$$
\boxed{\quad
\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}
=\alpha_{N,k},\qquad k=0,\ldots,N-1.
\quad}
\tag{R}
$$

In particular $\alpha_{N,0}=0$. This result allows every other coefficient to vanish. The conjecture additionally requires $\alpha_{N,k}=c_N\sin(\pi k/N)$ with one strictly positive $c_N$; that identification is not proved here.

## Uniform form hypothesis

Use one local scalar convention throughout, and let $q_{k,L,m}$ be the sector forms in mass-dependent coordinates with a common domain for $|m|<m_*$. Let $E_k(L,m)$ be their ground energies. Suppose that for all sufficiently large $L$:

* The forms have a common positive reference form $Q_L$ and uniform bounds

    $$
    q_{k,L,m}+B g^2L\|\cdot\|^2\geq bQ_L,
    \qquad |E_k(L,m)|\leq B'g^2L,
    \qquad b>0.
    \tag{1}
    $$

* For every vector in that form domain,

    $$
    |\partial_m q_{k,L,m}[\psi]|
    \leq \frac A g\bigl(Q_L[\psi]+g^2L\|\psi\|^2\bigr),
    \tag{2}
    $$

    and

    $$
    \partial_m^2q_{k,L,m}[\psi]
    \leq \frac {A'}{g^2}\bigl(Q_L[\psi]+g^2L\|\psi\|^2\bigr).
    \tag{3}
    $$

The second estimate is one-sided. An absolute second-derivative bound would suffice but is stronger than needed. All constants may depend on the fixed rank and the chosen ratio $m_*/g$, and must be independent of $L$ and the sector. The finite number of sectors permits taking their common maximum.

The reference form may include the covariant rotor, positive soft charges, and a free energy with fixed physical scale of order $g$. Equations (2)–(3) concern the complete conjugated forms, including the electric connection and the scalar convention. They cannot be checked by differentiating only the free excitation dispersion. The [uniform mass-form theorem](bulk-mass-bound.md), using [electric-mass-response.md](electric-mass-response.md), proves all these hypotheses for a rank-dependent interval $|m|<c_Ng$ and $L\geq g^{-1}$.

## Ground-energy inequality

For a normalized ground vector at any mass in this interval, (1) implies $Q_L[\psi]\leq Cg^2L$. Evaluating the same vector at a nearby mass and integrating (2), in both directions, gives

$$
|E_k(L,m)-E_k(L,n)|\leq CgL|m-n|.
\tag{4}
$$

No derivative of the ground vector or lower bound on its spectral gap is used.

Let $m_\theta=\theta m+(1-\theta)n$, and choose a normalized ground vector $\psi_\theta$ at $m_\theta$. The same $Q_L$ bound holds for this fixed vector. Its scalar energy function $f(t)=q_{k,L,t}[\psi_\theta]$ has $f''(t)\leq CL$ throughout the interval by (3). Thus $f(t)-CLt^2/2$ is concave. Since $E_k(L,m)\leq f(m)$ and $E_k(L,n)\leq f(n)$,

$$
\boxed{\quad
E_k(L,m_\theta)
\geq\theta E_k(L,m)+(1-\theta)E_k(L,n)
-\frac{CL}{2}\theta(1-\theta)(m-n)^2.
\quad}
\tag{5}
$$

This is uniform semiconcavity. Taking an infimum over eigenbranches causes no problem because the trial vector was chosen at the middle mass. The spectral isolation scale may tend to zero with $L$.

## Passage to the bulk

Assume the positive-mass density limits already obtained in [continuum-thermodynamic.md](continuum-thermodynamic.md), and the massless equality of all fixed-circle sector energies obtained in [ramond-current-factor.md](ramond-current-factor.md). For $m>0$, write

$$
e_k(m)=\lim_{L\to\infty}\frac{E_k(L,m)}L.
$$

Equation (4) makes these functions uniformly Lipschitz. It also proves existence of the massless density without needing a separate massless sewing theorem. Indeed, with $a_L=E_0(L,0)/L$, for every fixed $m>0$,

$$
\limsup_{L\to\infty}a_L\leq e_0(m)+Cg m,
\qquad
\liminf_{L\to\infty}a_L\geq e_0(m)-Cg m.
$$

Their difference is at most $2Cg m$ and therefore vanishes as $m\downarrow0$. Let $e_*$ be the resulting limit. Every sector has this same value at $m=0$, and $e_k(m)\to e_*$.

Dividing (5) by $L$ and taking the already established density limits proves semiconcavity of $e_k$ on $[0,m_*)$. Hence $e_k(m)-Cm^2/2$ is concave there. A concave function has a right derivative at an endpoint; the Lipschitz bound makes that derivative finite. Consequently

$$
e_k(m)=e_*+s_k(g)m+o(m),\qquad |s_k(g)|\leq Cg.
\tag{6}
$$

The reference-relative tension therefore has the expansion

$$
\boxed{\quad
T_{N,k}(m,g)=a_{N,k}(g)m+o(m),
\qquad a_{N,k}(g)=s_k(g)-s_0(g)\in[0,\infty).
\quad}
\tag{7}
$$

Nonnegativity follows from the established sector ordering at positive mass. Exact scaling gives $a_{N,k}(g)=g a_{N,k}(1)$, so the limit $T_{N,k}/(gm)$ exists and is finite under (1)–(3). The argument allows this limit to be zero and places no sine-profile constraint on its rank-dependent values.

## Scope

The finite-circle analytic mass construction in [mass-domain.md](mass-domain.md) supplies a common domain at each fixed circumference. The additional uniform estimates are supplied by the rational physical-scale coordinates and electric divided differences in the companion bounds. Together they establish (R) with the ordered limits specified in the question.

This route avoids identifying the bulk slope with the limit of finite-circle slopes. Such an identification is stronger and still requires control of the order of limits. It also does not infer strict positivity from strictly positive finite-circle matrix elements: those elements could have vanishing density as the circumference grows.
