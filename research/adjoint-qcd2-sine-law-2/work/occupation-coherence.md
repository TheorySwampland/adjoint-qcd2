# Occupation and coherence constraints on growing-grade support

Date: 2026-10-30. Status: new uniform consequences of the actual positive low-current budget. The scalar positive tangent class escapes every fixed affine-grade range; every fixed inverse-grade moment tends to zero. Exact affine-grade residue codes, including residues with a modulus or mean grade growing with circumference, have logarithmically divergent excess density. Approximate concentration on such a code is possible only if the Hilbert–Schmidt-small discarded component retains order $(gL)^2$ affine-grade energy. These are genuine energy tradeoffs relative to the actual ground. The companion sign-coherence construction now also starts from the actual ground and produces center-related sign branches at subextensive cost; their neutral response reduces to a cross-sign affinity with no positive lower bound yet. They do not yet connect the required current coherence to a strictly positive fermion mass Gram. General growing-grade center-compatible saturation remains open.

## Input and normalization

Use the scalar positive current class supplied by [mass-saturation.md](mass-saturation.md). The canonical mixture and spatial-translation reduction in [gram-rigidity.md](gram-rigidity.md) permits

$$
X(h)\geq0,\qquad \|X\|=1,
\qquad [X,L_0]=[X,J_0^H]=0,
\qquad \mathcal CX=X.
\tag{1}
$$

All traces and norms below include the holonomy integral. Set

$$
G=L_0-h_\rho I,\qquad h_\rho=(N^2-1)/16,
\qquad d=N^2-1,\qquad \kappa=N/2,\qquad c_0=\kappa d.
$$

The affine grade $G$ has nonnegative integer spectrum. For any uniformly bounded excess-energy-density family, the actual retained electric form gives

$$
\boxed{
\mathcal Q_K(X):=\sum_{n=2}^{K}\frac{q_n(X)}{n^2}\leq C_{\mathrm{soft}},
\qquad
q_n(X)=\sum_a\|[J_n^a,X]\|_2^2,
\qquad K=K_L\asymp_N gL.
}
\tag{2}
$$

This is equation (2) of [current-occupation.md](current-occupation.md), with the physical low-current cutoff and local scalar convention retained. The same stability estimate and extensive ground upper bound imply, for arbitrary normalized inputs in the form domain,

$$
h_L[X]\geq c_Ng^2L\,\mathcal Q_K(X)-C_N'g^2L,
\qquad h_L=H_{0,L}^{\mathrm{loc}}-E_*(L).
\tag{3}
$$

Only a finite physical band enters (2)–(3). No infinite raw electric energy is assigned a finite value.

Write

$$
\nu_q=\|\mathbf1_{G=q}X\|_2^2,
\qquad \sum_{q\geq0}\nu_q=1,
\qquad p_R=\sum_{0\leq q\leq R}\nu_q.
\tag{4}
$$

The preceding occupation theorem already gives $\operatorname{Tr}(X^2L_0)\asymp(gL)^2$ on the tangent class. The next estimate controls the low-grade probability, which does not follow from a first-moment lower bound alone.

## Escape from every fixed grade range

Let $E_R=\mathbf1_{G\leq R}$ for an integer $R\geq1$, and put $X_R=E_RX$. Grade diagonality makes $X_R$ a positive amplitude block. For $n>R$,

$$
E_R[J_n^a,X]=E_RJ_n^aX-X_RJ_n^a.
\tag{5}
$$

The equal-color central relation and $J_nE_R=0$ give

$$
\sum_a\|X_RJ_n^a\|_2^2=c_0np_R.
\tag{6}
$$

The first term on the right of (5) only sees input grades $n,\ldots,n+R$. Sugawara bounds $\sum_aJ_{-n}^aJ_n^a\leq NL_0$, so

$$
\sum_a\|E_RJ_n^aX\|_2^2
\leq C_N n\sum_{q=n}^{n+R}\nu_q,
\qquad n>R\geq1.
$$

Using $\|A-B\|^2\geq\tfrac12\|B\|^2-\|A\|^2$ therefore yields

$$
q_n(X)\geq\frac{c_0}2np_R-C_Nn\sum_{q=n}^{n+R}\nu_q.
\tag{7}
$$

Sum (7) divided by $n^2$ over $n=R+1,\ldots,K$. For each input grade $q$, at most $R+1$ values of $n$ occur in the window sum, and each satisfies $1/n\leq1/(R+1)$. Consequently

$$
\sum_{n=R+1}^K\frac1n\sum_{q=n}^{n+R}\nu_q\leq1.
$$

Together with (2) and the harmonic lower bound this proves

$$
\boxed{
p_R\leq
\frac{2(C_{\mathrm{soft}}+C_N)}
{c_0\log[(K+1)/(R+1)]},
\qquad 1\leq R<K.
}
\tag{8}
$$

The constants are uniform on the scalar positive tangent class. Holonomy integration is already included; the argument does not impose a frozen background or a zero-mode singlet condition on the chiral factor. Positive-amplitude mixtures obey the same estimate by a direct sum over their components.

For every fixed $\beta>0$, choosing $R=\lfloor\sqrt K\rfloor$ gives

$$
\boxed{
\operatorname{Tr}\bigl[X^2(1+L_0)^{-\beta}\bigr]
\leq\frac{C_{N,\beta}}{\log K}+O(K^{-\beta/2})
\longrightarrow0.
}
\tag{9}
$$

More generally $p_{K^\theta}\to0$ for every fixed $0<\theta<1$. This does not prove concentration near one grade of order $K^2$: the distribution may remain broad. At SU(2), the covariant-supercurrent square is comparable to $1+L_0$ after adding one, uniformly on the compact alcove. Hence (9) also controls every fixed regularized inverse moment of $Q_z^2$. It does not remove the unregularized zero crossing of its rank-one low-grade line.

## Harmonic current coherence is required

Define the positive current overlap

$$
\gamma_n(X)=\sum_a\operatorname{Tr}(XJ_n^aXJ_{-n}^a),
\qquad
a_n(X)=\sum_a\operatorname{Tr}(X^2J_{-n}^aJ_n^a).
$$

Expansion of the commutator norm gives the exact identity

$$
q_n=2a_n+c_0n-2\gamma_n.
\tag{10}
$$

Thus (2) requires

$$
\boxed{
\sum_{n=2}^{K}\frac{\gamma_n}{n^2}
\geq\sum_{n=2}^{K}\frac{a_n}{n^2}
+\frac{c_0}2\sum_{n=2}^{K}\frac1n
-\frac{C_{\mathrm{soft}}}2.
}
\tag{11}
$$

The current overlap must cancel a growing central harmonic contribution. Occupation without this reflected current coherence is insufficient. However $J_n$ is bilinear in the fermions; a support can return through its complement in two fermion steps while every single-fermion compression vanishes. Equation (11) is therefore not a mass-Gram lower bound.

## A difference-set obstruction for exact grade support

Let $S_L\subseteq\mathbb Z_{\geq0}$ be any fixed set of affine grades at circumference $L$, and suppose

$$
X=E_{S_L}XE_{S_L},\qquad E_{S_L}=\mathbf1_{G\in S_L}.
$$

Let $D(S_L)$ be the set of strictly positive differences between two members of $S_L$. If $n\notin D(S_L)$, the grade shift of $J_n$ implies $XJ_nX=0$. Equation (10) then gives

$$
q_n(X)=2a_n+c_0n\geq c_0n.
$$

The actual ground-relative bound (3) consequently gives

$$
\boxed{
\frac{h_L[X]}{g^2L}
\geq c_N\sum_{\substack{2\leq n\leq K\\n\notin D(S_L)}}\frac1n-C_N'.
}
\tag{12}
$$

This constrains the **differences** present in the support, independently of how far the whole support has been translated to high grade.

For a single affine-grade residue,

$$
S_L\subseteq\{q:q\equiv a_L\pmod{r_L}\},\qquad r_L\geq2,
$$

every $n$ not divisible by $r_L$ is absent from the difference set. In every two consecutive integers at least one is not divisible by $r_L$. Pairing consecutive terms of the harmonic sum gives

$$
\sum_{\substack{2\leq n\leq K\\r_L\nmid n}}\frac1n
\geq\frac12\log(K+1)-C.
$$

Therefore

$$
\boxed{
h_L[X]\geq c_Ng^2L\log(gL)-C_N'g^2L
}
\tag{13}
$$

uniformly in $r_L,a_L$ and in the support's mean grade. The modulus may itself grow with $L$. A single exact grade, even one chosen near $(gL)^2$, is a special case. Raising the grade of a fixed code therefore does not repair its tangent-energy failure.

Two further consequences illustrate the support scale. If $S_L$ lies in an interval of width $W_L$, then all $n>W_L$ are missing. A bounded energy density forces $W_L\geq c_NgL$ for large $L$. If $S_L$ has only $m_L$ elements, its positive difference set has at most $m_L(m_L-1)/2$ elements. Maximizing their harmonic weight by placing them at the smallest indices shows that bounded energy density requires

$$
\boxed{m_L\geq c_N\sqrt{gL}.}
\tag{14}
$$

These are necessary conditions on exact support, not lower bounds on the number of grades carrying a fixed fraction of the state norm. Approximate concentration requires the next estimate.

## A small discarded component must retain macroscopic grade energy

Let

$$
p=\mathbf1_{G\equiv a\ ({\rm mod}\ r)},\qquad
Z=pXp,\qquad W=X-Z,\qquad
\varepsilon=\|W\|_2^2,
\quad r\geq2.
\tag{15}
$$

Grade diagonality makes $Z,W$ positive and orthogonal, although the estimates below only need $W$ self-adjoint. They are auxiliary amplitude blocks; neither is assumed to preserve the original center-sector domain. All fixed current-mode forms exist from the finite free-energy form.

For $r\nmid n$, the exact support computation gives

$$
q_n(Z)\geq c_0n(1-\varepsilon).
$$

For the discarded component, the triangle inequality and equal-color central relation give

$$
q_n(W)\leq4a_n(W)+2c_0n\varepsilon,
\qquad
a_n(W)=\sum_b\operatorname{Tr}(W^2J_{-n}^bJ_n^b).
$$

Since $[J_n,X]=[J_n,Z]+[J_n,W]$,

$$
q_n(X)\geq\frac12q_n(Z)-q_n(W)
\geq\frac{c_0n}{4}-4a_n(W),
\qquad \varepsilon\leq1/18,quad r\nmid n.
\tag{16}
$$

Put $A_W=\sum_{n=2}^Ka_n(W)$ and choose

$$
R=\max\{2,\lceil\sqrt{A_W/c_0}\rceil\}.
$$

When $R\leq K$, sum (16) over $R\leq n\leq K$ not divisible by $r$. The discarded occupation costs at most $4A_W/R^2\leq4c_0$. The same consecutive-integer pairing gives a harmonic lower bound uniform in $r$. With deliberately loose constants,

$$
\boxed{
\mathcal Q_K(X)
\geq\frac{c_0}{8}\log_+\frac{K+1}{2+\sqrt{A_W/c_0}}
-\frac92c_0.
}
\tag{17}
$$

For $R>K$ the right side is nonpositive, so the same bound remains valid. Combining (2) and (17) yields

$$
\boxed{
A_W\geq c_0\left[
(K+1)e^{-36-8C_{\mathrm{soft}}/c_0}-2
\right]_+^2,
\qquad \varepsilon\leq1/18.
}
\tag{18}
$$

Sugawara gives $A_W\leq N\operatorname{Tr}(W^2L_0)$. Hence for sufficiently large $gL$ there is a constant $c>0$, uniform over every $r=r_L\geq2$ and residue $a=a_L$, such that

$$
\boxed{
\|X-pXp\|_2^2
+\frac{\operatorname{Tr}[(X-pXp)^2L_0]}{(gL)^2}
\geq c.
}
\tag{19}
$$

This is an actual scaled-free-energy distance from every grade-residue support. If the Hilbert–Schmidt distance tends to zero, its small complement must still carry a fixed fraction of the allowed affine-grade energy. It cannot simply be discarded because its probability is small.

No uniform residue-projection graph estimate was used. That is important in light of [residue-projection.md](residue-projection.md), which disproves the analogous broad graph estimate for oscillator-number residues $r\geq3$. The present argument uses only the input's actual finite-band current budget and the auxiliary discarded free form.

If a family additionally obeyed a uniform higher-grade moment bound

$$
\operatorname{Tr}\left[X^2\left(\frac{1+L_0}{(gL)^2}\right)^{1+\eta}\right]\leq C_\eta,
\qquad\eta>0,
\tag{20}
$$

Hölder would bound the second term in (19) by $C\varepsilon^{\eta/(1+\eta)}$. Equation (19) would then imply a uniform positive ordinary Hilbert–Schmidt distance from all grade residues. Such higher-moment or uniform-integrability control has not been established on the full tangent class and is not assumed here.

## Actual-ground refinement and a sign-coherence comparison

The [operator-equation refinement in sign-coherence.md](sign-coherence.md), equations (39)–(44), strengthens (8) at every fixed grade cutoff:

$$
p_R(X_{\mathrm{gs}})\leq\frac{C_{N,R}}{\log^2(gL)},
\qquad
p_R(X)\leq\frac{C_{N,R}}{\log^2(gL)}+C\delta
\quad\text{if }h_L[X]\leq\delta g^2L.
\tag{21}
$$

Its proof tests the actual ground equation on low-grade blocks in an alcove patch away from the affine wall. The remaining singular zero-Fourier currents preserve grade, and the low-to-high nonzero-current jump map has norm $O_{N,R}(g^2L)$. The positive low-band logarithm then controls the low-grade norm. Center rotations cover the missing alcove patches. Positive heat smoothing supplies the second inequality. The constants are not uniform in $R$; (9) remains the appropriate growing-cutoff inverse-moment estimate.

At SU(2), that companion note proves a further comparison using a smooth covariant-supercharge instrument. Starting with the actual positive current ground $X_L$, it constructs positive physical amplitudes $Y_+,Y_-$ with

$$
\mathcal CY_+=Y_-,\qquad
\|Y_+\|^2=\|Y_-\|^2=\frac12,
\qquad
h_L[Y_+]+h_L[Y_-]=o(g^2L).
\tag{22}
$$

The annihilator-only instrument estimate is essential: its divided current commutator cancels the soft Coulomb denominator, and the inverse-grade escape (9), Pauli filling and the normal-ordered hard tail make the total energy cost subextensive. The same radial estimate retains the actual holonomy domain. This is a comparison with $E_*(L)$, not with a thermal trial energy.

Each branch has zero limiting same-sign fermion Gram density at any fixed physical band,

$$
\Gamma_{Q,L}[Y_\pm]/L\longrightarrow0,
\qquad
\langle Y_+,Y_-\rangle\longrightarrow0.
\tag{23}
$$

Neither branch separately has neutral center character. Therefore (22)–(23) already rule out a universal statewise energy–Gram inequality that omits the center-sector condition: normalized positive physical branches can approach the actual ground density while their Gram density vanishes. They do not construct the required neutral saturation state.

The normalized positive sum

$$
W_+=\frac{Y_++Y_-}{\sqrt{1+2\langle Y_+,Y_-\rangle}}
$$

is neutral and tangent. If $\Phi_{Q,L}$ is the scalar completely positive mass map, put

$$
\mathcal B_{Q,L}=\langle Y_+,\Phi_{Q,L}(Y_-)\rangle\geq0.
$$

Its response satisfies

$$
\boxed{
\frac{\Gamma_{Q,L}[W_+]}L
=\frac{2\mathcal B_{Q,L}}L+o(1).
}
\tag{24}
$$

Thus this actual tangent construction concentrates the nonvanishing question in a specific cross-sign affinity between center-related branches. A positive lower bound at one fixed band would prove a negative neutral mass minimum by mass-saturation.md. Under the contrary hypothesis that the neutral minimum is zero, the established complete-saturation theorem instead forces $\mathcal B_{Q,L}/L\to0$ for every fixed band.

No estimate here selects between those possibilities. In particular the instrument was not proved to preserve an arbitrary input mass response, and center symmetry does not make the cross affinity equal to either same-sign affinity. This is an actual-ground reduction with a remaining dynamical matrix element, not a counterexample to neutral nonvanishing.

## Remaining coherence question

Equations (8)–(9) show that the actual scalar tangent family leaves every low-grade range. Equations (12)–(19) show that concentrating an amplitude on a single high grade, a sparse grade-difference set, or one residue cannot evade the electric budget merely by raising its average occupation. These results now exclude the bounded grade-three family in center-support.md and all of its single-grade translations, as well as exact high-grade residue analogues.

They leave supports spread across sufficiently many grades whose current bilinears preserve strong coherence while the primary-fermion reflected Gram remains small. The supercharge-sign examples demonstrate why the passage from current overlap (11) to fermion overlap requires additional information. Their physical center covariance is essential; the same-sign suppression of a noncenter branch cannot be substituted for the neutral mass response.

A successful completion still needs a positive lower bound for that neutral cross-branch fermion affinity, or another actual ground-relative inequality tying the primary-fermion Gram to current occupation and coherence. No estimate in this note proves that missing link, and none turns a bounded-density trial family into a tangent family without its required energy comparison.
