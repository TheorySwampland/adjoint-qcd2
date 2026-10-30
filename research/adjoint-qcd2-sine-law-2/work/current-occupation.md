# A positive chiral occupation density from the electric budget

Date: 2026-10-29. Status: an elementary current-algebra inequality, applied to the retained positive low-frequency electric form of the established massless stability bound. Every normalized scalar positive current amplitude with bounded physical energy density has a strictly positive chiral free-energy density at sufficiently large circumference. The constants are not optimized. This controls current occupation and the norm of the covariant supercurrent; it is not a lower bound for the fermionic mass Gram form or a proof of a tension coefficient.

## The retained budget

Use the canonical massless current representation and put

$$
d=N^2-1,\qquad \kappa=N/2,\qquad c_0=\kappa d.
$$

Let $X(h)\geq0$ be a normalized scalar current amplitude, with the holonomy integral included in all norms and traces. Its full physical representative is $X\otimes I$ in the neutral Clifford convention of [mass-saturation.md](mass-saturation.md). The argument below also applies to normalized mixtures of such amplitudes.

Equation (15) of [bulk-mass-bound.md](bulk-mass-bound.md), at physical mass zero and fixed reference scale $g$, retains the actual low positive electric form:

$$
H_0^{\mathrm{loc}}\geq K_0+cF_g+V_{<,0}^{+}-C_Ng^2L.
\tag{1}
$$

Together with its extensive trial upper bound, this implies $\langle V_{<,0}^{+}\rangle\leq C_N'g^2L$ on any family whose excess energy is at most a fixed multiple of $g^2L$. In particular it holds uniformly on a tail of every tangent family.

Choose a physical splitting scale $\Lambda=B_Ng$ as in that estimate. For $2\leq n\leq K_L$, where $K_L\asymp_N gL$ is chosen inside the region on which the low-frequency cutoff equals one, every covariant root shift is bounded in magnitude by one. Hence the electric coefficient is bounded below by a positive rank-dependent constant times $g^2L/n^2$. All color components are retained. Returning from reference coordinates to the canonical current representation therefore gives

$$
\boxed{\quad
\sum_{n=2}^{K_L}\frac{q_n(X)}{n^2}\leq C_{\mathrm{soft}},
\qquad
q_n(X)=\sum_{a=1}^{d}\|[J_n^a,X]\|_2^2.
\quad}
\tag{2}
$$

The constant is independent of $L$ for the stated energy-density class. It can depend on the fixed upper bound for that density. This is a budget for a positive unrenormalized finite physical band, imported from (1); no estimate of an infinite raw Coulomb energy or subtraction of two divergent mode sums is used.

## The central term forces occupation

Define

$$
a_n=\int J(h)\,dh\sum_a
\operatorname{Tr}\bigl(X(h)^2J_{-n}^aJ_n^a\bigr),
\qquad
A_K=\sum_{n=2}^{K}a_n.
\tag{3}
$$

On the finite-current form core, the equal-color affine commutator gives

$$
\sum_a\|J_n^aX\|_2^2=a_n,\qquad
\sum_a\|XJ_n^a\|_2^2=a_n+c_0n.
$$

Normalization supplies the coefficient $c_0n$ after holonomy integration. The non-Abelian zero-current term vanishes for an equal color index; it is not discarded by a singlet assumption. The reverse triangle inequality in the direct sum over colors yields

$$
\begin{split}
q_n(X)
&\geq\left(\sqrt{a_n+c_0n}-\sqrt{a_n}\right)^2\\
&=\frac{c_0^2n^2}
{\left(\sqrt{a_n+c_0n}+\sqrt{a_n}\right)^2}
\geq\frac{c_0^2n^2}{4(a_n+c_0n)}.
\end{split}
\tag{4}
$$

In particular,

$$
\boxed{\quad
\frac{q_n(X)}{n^2}\geq\frac{c_0}{4n}-\frac{a_n}{4n^2}.
\quad}
\tag{5}
$$

The last step uses $(1+x)^{-1}\geq1-x$. The right side is allowed to be negative for individual modes; the summed lower bound below chooses its range using the total occupation. These inequalities extend by the current form closure. For a mixture, take a further direct sum over its positive-amplitude components before applying the same triangle inequality.

Let $K\geq2$, set $A=A_K$, and choose

$$
R=\max\{2,\lceil\sqrt{A/c_0}\rceil\}.
$$

When $R\leq K$, (5) and $A/R^2\leq c_0$ give

$$
\begin{split}
\sum_{n=2}^{K}\frac{q_n}{n^2}
&\geq\frac{c_0}{4}\sum_{n=R}^{K}\frac1n
-\frac{A}{4R^2}\\
&\geq\frac{c_0}{4}
\left[\log\frac{K+1}{R}-1\right].
\end{split}
\tag{6}
$$

Since $R\leq\sqrt{A/c_0}+2$, combining (2) and (6) proves

$$
\boxed{\quad
A_{K_L}\geq c_0
\left[(K_L+1)e^{-1-4C_{\mathrm{soft}}/c_0}-2\right]_+^2.
\quad}
\tag{7}
$$

Here $[x]_+=\max\{x,0\}$. If $R>K_L$, the same conclusion follows directly from $\sqrt{A/c_0}+2>K_L$ and $e^{-1-4C_{\mathrm{soft}}/c_0}\leq e^{-1}$; the finitely many small $K_L$ cases have zero right side when needed. Thus (7) does not assume in advance that the chosen summation interval is nonempty.

The mechanism is the unsuppressed harmonic sum $\sum n^{-1}$ from the central term. A bounded electric budget forces occupation in enough modes to remove that logarithmic growth. Occupying only a fixed number of very low modes cannot meet (2) as $K_L\to\infty$.

## Consequence for the free kinetic density

With the physical generator normalization, Sugawara reads

$$
L_0=\frac1{2N}
\left[J_0\cdot J_0+2\sum_{n>0}J_{-n}\cdot J_n\right].
$$

Therefore

$$
\int J(h)\,dh\,\operatorname{Tr}(X^2L_0)
\geq A_{K_L}/N.
\tag{8}
$$

Let $F_{0,L}^{\mathrm{cov}}$ denote physical massless free excitation energy above the covariant free vacuum at each holonomy. This is a positive auxiliary observable, with the free sea fixed by the canonical massless polarization. It contains no optional finite vacuum-density subtraction. On the compact alcove it differs from $(2\pi/L)(L_0+\overline L_0)$ by a holonomy-bounded linear Cartan current and a scalar of order $L^{-1}$. The zero-current Sugawara bound and $C\sqrt{x}\leq x+C^2/4$ absorb that linear term into half of the positive grade term. In the paired scalar representation this gives

$$
\langle F_{0,L}^{\mathrm{cov}}\rangle
\geq\frac{2\pi}{L}
\int J(h)\,dh\,\operatorname{Tr}(X^2L_0)
-\frac{C_N}{L}.
\tag{9}
$$

The bounded free holonomy-vacuum shift and CFT constant are retained in the last term. Combining (7)–(9) and $K_L\asymp_N gL$ proves that there is a strictly positive constant $\eta_N$, depending also on the chosen uniform physical energy-density bound, such that

$$
\boxed{\quad
\liminf_{gL\to\infty}
\frac{\langle F_{0,L}^{\mathrm{cov}}\rangle}{g^2L}
\geq\eta_N>0.
\quad}
\tag{10}
$$

Exact scaling removes dependence on the numerical value of $g$. The common tangent energy-density bound from (1) makes one such $\eta_N$ valid for the scalar positive tangent family used in the neutral mass minimization. This is a statement about the physical massless kinetic term; it does not apply that operator to a constant-mass vacuum outside its energy domain.

At SU(2), the covariant supercurrent satisfies

$$
Q_z^2=L_0-zJ_0^3+z^2/2-1/16.
$$

The same Cartan estimate, together with the existing upper coercive bound, consequently gives

$$
c(gL)^2\leq
\int J(z)\,dz\,\operatorname{Tr}(X^2Q_z^2)
\leq C(gL)^2
\tag{11}
$$

for sufficiently large $gL$ in this class. These are first-moment bounds for the insertion norm. They neither bound the spectrum of $Q_z^2$ away from zero on the whole state support nor establish energy-domain membership of $Q_zX$.

## Boundary of the conclusion

The same estimate makes the energy limitation of a fixed-grade code explicit. Suppose $\int\operatorname{Tr}(X^2L_0)$ stays bounded as $L$ grows, as it does for the same-bump grade-three section in center-support.md. Sugawara makes $A_{K_L}$ bounded. Summing (5) from $n=2$ gives

$$
\sum_{n=2}^{K_L}\frac{q_n}{n^2}
\geq\frac{c_0}{4}\log(K_L+1)-C.
$$

The lower electric coefficient used in (2), now combined directly with (1) and the extensive ground upper bound, consequently proves

$$
\boxed{\quad
\frac{q_{L,0}[X]-E_*(L)}{g^2L}
\geq c_N\log(gL)-C_N'
\quad}
\tag{12}
$$

for that bounded-grade family and sufficiently large $gL$. The constants in the last term can depend on its fixed grade bound. Thus the previously constructed center-neutral exact code has diverging excess energy density; its finite comparison with another fixed-grade trial never supplied a tangent state. Equation (12) is a consequence of the retained positive physical band and its local scalar convention, not a newly chosen vacuum subtraction.

Occupation is not the fermionic reflected Gram. A current can have large occupation and nonzero quartic correlations even when a support satisfies $EF_n^aE=0$. The support examples in [center-support.md](center-support.md) and the restricted constructions in [supercharge-support.md](supercharge-support.md) explain why no lower mass bound is inferred from (10).

The new usable input is a quantitative lower scale for the chiral kinetic density and the covariant-supercurrent norm on the actual scalar positive tangent class. To prove bulk nonvanishing one still needs a constraint connecting this occupation to the primary-fermion Gram, with the current, radial and center conditions retained. No gap, thermal approximation, or exchange of the prescribed limits enters (7)–(11).
