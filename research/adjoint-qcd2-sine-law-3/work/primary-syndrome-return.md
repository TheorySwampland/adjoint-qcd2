# Primary error detection and current return

Status: an all-rank necessary condition on exact primary-detecting supports, derived from the actual affine central term and the retained positive electric form. A support which also corrects the band single-fermion errors must carry a logarithmically growing current Gram through its retained exterior modes. The result gives an energy penalty when that exterior contribution is controlled. It does not turn a small mass Gram into an approximate support code and does not establish a positive bulk mass coefficient.

The inherited current-form and energy estimates are used as baseline results, without a new review. The later read-only [source-electric attempt entry](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md) has also been read in full; its additional results are not needed for the argument below.

## Current and support

Fix $N\geq2$, let $d=N^2-1$, and work in a Ramond current frame. The fermions satisfy

$$
\{F_p^A,F_q^B\}=\delta^{AB}\delta_{p,-q},
\qquad (F_p^A)^\dagger=F_{-p}^A,
$$

and the actual current is

$$
J_n^A=-\frac i2f^{ABC}\sum_{p\in\mathbb Z}:F_p^BF_{n-p}^C:.
\tag{1}
$$

Use a normalized positive scalar-current amplitude $X(h)$. To write the full CAR, tensor it with the identity on the finite Clifford multiplicity and use the normalized trace on that multiplicity. This leaves its normalization, current energy and current Gram unchanged. In this notation write $P(h)=\operatorname{supp}X(h)$ for the corresponding support projection and $P^\perp=I-P$.

Assume $[L_0,X(h)]=0$, hence $[L_0,P(h)]=0$. This is the grade-diagonal scalar class supplied by the inherited reduction. Holonomy is integrated with the same Haar radial measure as in that construction. Statements about a support below are fiberwise almost everywhere; no physical symmetry is assigned to $P$.

Choose a finite primary band $\mathcal B_Q$ closed under $(p,A)\mapsto(-p,A)$. One may take $|p|\leq\lfloor QL/(2\pi)\rfloor$ in the displayed frame. A slightly larger covariant physical band contains it uniformly on the compact holonomy alcove. The finite band is an auxiliary polynomial cutoff used in a form identity, not a changed Hamiltonian or a replacement of the physical domain.

Split the full current exactly as

$$
J_n^A=J_n^{\leq Q,A}+J_n^{{\rm tail},A},
$$

$$
J_n^{\leq Q,A}
=-\frac i2f^{ABC}
\sum_{\substack{(p,B)\in\mathcal B_Q\\(n-p,C)\in\mathcal B_Q}}
:F_p^BF_{n-p}^C:.
\tag{2}
$$

Every omitted term, including every term with only one exterior leg, belongs to $J_n^{\rm tail}$. The low polynomial is bounded at fixed $Q,L$; the tail is the difference from the full current on its inherited form core.

## Detection gives a two-error return

Suppose the band is exactly detected:

$$
PF_p^AP=0,\qquad (p,A)\in\mathcal B_Q.
\tag{3}
$$

For $n\ne0$, normal ordering in (2) adds no scalar term because a contraction requires the two Fourier indices to sum to zero. Insert $P+P^\perp$ between the two fermions. Equation (3) then gives

$$
\boxed{\quad
PJ_n^{\leq Q,A}P
=-\frac i2f^{ABC}
\sum_{\substack{(p,B)\in\mathcal B_Q\\(n-p,C)\in\mathcal B_Q}}
PF_p^BP^\perp F_{n-p}^CP.
\quad}
\tag{4}
$$

Thus a nonzero compressed band current can be a coherent return after two individually detected primary errors. Detection supplies no estimate making this return small.

Equation (4) is asserted only for $J_n^{\leq Q}$. Replacing that operator by $J_n$ would require (3) for every contributing mode and justification of the full form limit. Band detection does not authorize insertion of $P^\perp$ into the untouched tail.

## Correction is a stronger condition

The single-fermion error family satisfies the Knill–Laflamme correction condition on $P$ if

$$
PF_p^BF_q^CP=c_{pB,qC}P,
\qquad (p,B),(q,C)\in\mathcal B_Q.
\tag{5}
$$

Because the band is closed under adjoints, (5) is the usual condition that all compressed products $PE_i^\dagger E_jP$ be scalar. It is an additional hypothesis when imposed on a support satisfying (3). Equation (5) by itself need not make a first-order compression zero, and (3) does not imply (5).

Equation (5) makes $PJ_n^{\leq Q,A}P$ scalar on $P$. But (2) has definite affine grade:

$$
[L_0,J_n^{\leq Q,A}]=-nJ_n^{\leq Q,A}.
$$

Since $P$ commutes with $L_0$, a scalar compression for $n\ne0$ must vanish. Hence

$$
\boxed{\quad PJ_n^{\leq Q,A}P=0,\qquad n\ne0.\quad}
\tag{6}
$$

This conclusion uses grade diagonalness and pair correction. First-order detection by itself does not imply (6).

## Retained electric budget

The [current-occupation theorem](../../adjoint-qcd2-sine-law-2/work/current-occupation.md) gives, on the scalar positive class of bounded physical excess energy density,

$$
\sum_{n=2}^{K_L}\frac{q_n(X)}{n^2}\leq C_{\rm soft},
\qquad K_L\asymp_N gL,
\tag{7}
$$

where

$$
q_n(X)=\sum_A\|[J_n^A,X]\|_2^2.
$$

All norms include holonomy integration. The constant in (7) is independent of circumference within the stated energy-density class. This is the actual positive low-frequency electric form, with its common scalar convention retained.

Define

$$
a_n=\int d\mu(h)\sum_A
\operatorname{Tr}(X(h)^2J_{-n}^AJ_n^A),
$$

$$
b_n=\int d\mu(h)\sum_A
\|X(h)^{1/2}J_n^AX(h)^{1/2}\|_2^2,
\qquad c_0=\frac{N(N^2-1)}2.
$$

The equal-color affine commutator gives the exact identity

$$
q_n=2a_n+c_0n-2b_n.
\tag{8}
$$

No singlet assumption removes a color term here: the equal-color non-Abelian commutator term is already zero. Positivity of $a_n$, followed by (7), yields

$$
\boxed{\quad
\sum_{n=2}^{K_L}\frac{b_n}{n^2}
\geq\frac{c_0}{2}\sum_{n=2}^{K_L}\frac1n
-\frac{C_{\rm soft}}2.
\quad}
\tag{9}
$$

This is a harmonic weighted coherence requirement on the real current operators. It grows as $\log(gL)$.

## Band and exterior return must meet that budget

Set

$$
r_n=\int d\mu(h)\sum_A
\|X^{1/2}PJ_n^{\leq Q,A}PX^{1/2}\|_2^2,
$$

$$
t_n=\int d\mu(h)\sum_A
\|X^{1/2}PJ_n^{{\rm tail},A}PX^{1/2}\|_2^2.
\tag{10}
$$

The inserted support projections are redundant but show which compression is measured. Triangle inequality in the direct sum of the color, holonomy and Hilbert–Schmidt spaces gives

$$
\sqrt{b_n}\leq\sqrt{r_n}+\sqrt{t_n}.
$$

Combining this with (9) proves the all-rank constraint

$$
\boxed{\quad
\sum_{n=2}^{K_L}\frac{(\sqrt{r_n}+\sqrt{t_n})^2}{n^2}
\geq\frac{c_0}{2}\sum_{n=2}^{K_L}\frac1n
-\frac{C_{\rm soft}}2.
\quad}
\tag{11}
$$

If the pair-correction condition (5) holds, (6) gives $r_n=0$ and therefore

$$
\boxed{\quad
\sum_{n=2}^{K_L}\frac{t_n}{n^2}
\geq\frac{c_0}{2}\sum_{n=2}^{K_L}\frac1n
-\frac{C_{\rm soft}}2.
\quad}
\tag{12}
$$

Consequently a band-correcting support of bounded energy density must return a logarithmically growing amount of current Gram through the exterior modes. It cannot be analyzed by deleting those modes. Conversely, a uniform bound on the left side of (12) would exclude that class as $L\to\infty$. No such uniform tail bound is established here.

For an imperfect pair-correction condition, (11) already records the appropriate quantitative defect through $r_n$. One may also use $(\sqrt r+\sqrt t)^2\leq(1+\varepsilon)r+(1+\varepsilon^{-1})t$. This is a bound on actual current compressions; it is not inferred from a small primary mass Gram.

## Energy version

The same argument can be stated before imposing bounded energy density. The inherited stability inequality retains constants $c_{E,N}>0$ and $C_N$ such that, after bounding the reference ground energy by its extensive trial estimate,

$$
\frac{q_0[X]-E_*}{g^2L}
\geq c_{E,N}\sum_{n=2}^{K_L}\frac{q_n(X)}{n^2}-C_N.
\tag{13}
$$

Here $q_0$ is the complete massless physical quadratic form, not the single-mode quantity $q_n$. Inserting (8) and (10) gives

$$
\boxed{\quad
\frac{q_0[X]-E_*}{g^2L}
\geq c_{E,N}c_0\sum_{n=2}^{K_L}\frac1n
-2c_{E,N}\sum_{n=2}^{K_L}
\frac{(\sqrt{r_n}+\sqrt{t_n})^2}{n^2}
-C_N.
\quad}
\tag{14}
$$

Thus complete pair correction together with a uniformly bounded weighted exterior return has excess density at least $c_Ng^2\log(gL)-C_N'g^2$. This is an actual Hamiltonian energy exclusion for that stronger code class, distinct from the oscillator-parity or grade-residue exclusions. Equation (14) makes explicit the additional hypothesis needed when only a finite primary band is corrected.

The form identities can first be checked on the finite-grade core and extended using the inherited current moment bounds. For a fixed $Q,L$, the band polynomial is bounded and the tail is defined by subtraction from the full current; every cross term is retained through triangle inequality. No termwise claim about an ultraviolet-divergent raw electric sum is needed.

## Boundary of the conclusion

Exact vanishing of a fixed positive primary Gram identifies an exact support condition on the corresponding bounded fields. Smallness of an extensive Gram density is weaker. Without additional control of the eigenvalues or conditional modular structure of $X$, it does not provide a projection $P$ satisfying an approximate version of (3) with a useful uniform norm. No such implication is assumed.

The displayed support and band operations are framewise tests on an already physical amplitude. They are not new physical projections or trial states. In particular, no argument here changes the Weyl-wall domain, center gluing or Gauss law. The full current energy in (13) remains the given physical form.

The result isolates the actual dynamical alternative: a primary-detecting family can retain its required current coherence as a nonscalar two-error return inside the band, while a band-correcting family must move that coherence into the retained exterior. Excluding all primary-detecting tangent supports still requires an estimate on those returns. The central harmonic budget alone does not supply it.
