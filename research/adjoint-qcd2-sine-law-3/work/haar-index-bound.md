# The physical Haar atom bound

Status: a new all-rank completely positive bound for the flux-extended Haar operation, 2026-11-01; awaiting independent review. Matrix untwisting transfers the local hypergroup's identity summand through the actual flux lift. Every atom of a physical Haar phase orbit consequently has weight at least the inverse stabilized conformal index. This improves the bound obtained from the identity summand of the larger normalized fusion algebra. It does not prove that any atom saturates its bound or that the mass channel is nonzero.

## The local completely positive summand

Write

$$
\mathcal D_N=\operatorname{Dim}\mathrm{SU}(N)_N
=\sum_\lambda d_\lambda^2,
\qquad
D_N=\sqrt{\mathcal D_N}.
\tag{1}
$$

The stabilized local inclusion used in [sine-structure.md](sine-structure.md) is

$$
\widehat B=\mathrm{SU}(N)_N\otimes\mathrm{Ising}
\subset
\widehat A=\mathrm{Spin}(N^2)_1.
$$

Its index is \(D_N\). Indeed, the quantum dimension of its vacuum branching object is the ratio of vacuum modular coefficients. Both Ising and \(\mathrm{Spin}(N^2)_1\) have global dimension four, so

$$
[\widehat A:\widehat B]
=\frac{S_{00}^{\widehat A}}{S_{00}^{\widehat B}}
=\frac{1/2}{S_{00}^{\mathrm{SU}(N)_N}/2}
=D_N.
\tag{2}
$$

The canonical finite hypergroup of this local inclusion has Haar total weight \(D_N\), and its identity point has weight one. Its Haar expectation therefore has the decomposition

$$
E=\frac1{D_N}\,\mathrm{id}
+\sum_{h\neq e}\mu_h\phi_h,
\qquad \mu_h\geq0.
\tag{3}
$$

This is the actual normalized UCP-map decomposition of the expectation; see [Bischoff, arXiv:1608.00253, equation (26) and Theorem 3.8](https://arxiv.org/html/1608.00253#S3). In particular,

$$
\boxed{\displaystyle
E-\frac1{D_N}\mathrm{id}\quad\text{is completely positive}.}
\tag{4}
$$

Equation (4) is stronger than merely applying a Pimsner–Popa positive-order inequality. Its complete positivity comes from (3). Spectator descent applies to each summand because each fixes the spectator-even subnet, so (4) survives on the full graded fermion algebra. The unchanged right algebra can be retained as well.

There is an equivalent direct canonical-cup proof that does not require enumerating the hypergroup. Write the minimal expectation as \(E(a)=v^\dagger\gamma(a)v\), with \(\gamma=\iota\bar\iota\). The normalized identity-subsector isometry \(t\in\operatorname{Hom}(\mathrm{id},\gamma)\) obeys \(t^\dagger v=D_N^{-1/2}I\) by the standard conjugate equation. The projection \(q=tt^\dagger\) commutes with \(\gamma(M)\), so
\[
E(a)
=D_N^{-1}a+
v^\dagger(1-q)\gamma(a)(1-q)v.
\tag{4a}
\]
The second summand is explicitly CP. This is the same canonical normalization retained in the preceding unit's [current-cup induction](../../adjoint-qcd2-sine-law-2/work/current-cup-induction.md), now used to keep its identity component.

The normalized SU(\(N\)) fusion Haar expression
\(E=\sum_\lambda d_\lambda^2\Phi_\lambda/\mathcal D_N\)
is the same current expectation, by modular orthogonality. Its displayed identity-label coefficient \(1/\mathcal D_N\) is therefore not the best available CP identity summand.

## Matrix untwisting

Use the actual even winding normalizer \(W\) before Gauss restriction, with

$$
\Phi_\lambda(W)=\chi_\lambda W,
\qquad
\chi_\lambda^N=1.
$$

Let \(S\) be the cyclic shift on an auxiliary \(N\)-dimensional matrix space, with
\((S^r)_{j,k}=1\) when \(k=j+r\pmod N\), and put

$$
U=\sum_{j=0}^{N-1}W^j\otimes|j\rangle\langle j|.
\tag{5}
$$

This is a unitary in a matrix amplification of the actual local algebra. It is used only as an algebraic cover; neither the matrix factor nor \(W\) is declared to be an independent physical flux degree of freedom.

Define

$$
\mathcal Q=\operatorname{Ad}U\circ
(E\otimes\mathrm{id}_{M_N})\circ
\operatorname{Ad}U^\dagger.
\tag{6}
$$

The \((j,k)\) coefficient of \(U^\dagger(a\otimes S^r)U\) is
\(W^{-j}aW^k\), with \(k-j=r\pmod N\). The multiplicative-domain winding identity gives

$$
E(W^{-j}aW^k)
=W^{-j}E_r(a)W^k,
\qquad
E_r=\sum_\lambda
\frac{d_\lambda^2}{\mathcal D_N}\chi_\lambda^r\Phi_\lambda.
$$

Consequently

$$
\boxed{\displaystyle
\mathcal Q(a\otimes S^r)=E_r(a)\otimes S^r.}
\tag{7}
$$

Wrapping \(j+r\) modulo \(N\) introduces no omitted phase because \(\chi_\lambda^N=1\). No assumption \(W^N=I\) is needed; its actual coroot relation remains intact.

Equation (4), amplification and unitary conjugation prove

$$
\mathcal Q-\frac1{D_N}\mathrm{id}\geq_{\mathrm{CP}}0.
\tag{8}
$$

The subalgebra spanned by \(a\otimes S^r\) is invariant by (7). Restricting (8) to it gives the same bound for the flux-twisted Haar formula.

## Descent to the actual physical core

The [physical adjoint construction](physical-defect-adjoint.md) supplies the proper-interval gauge coefficient algebra, its parallel current transports, Gauss restriction, and the actual central flux \(Z\). Its local gauge-kernel amplifications preserve (4), as do current-valued chart conjugations, the fixed local evolution used for compact time filters, and restriction to gauge-invariant tests.

Let \(\mathfrak A_{\mathrm{contr}}\) be this actual contractible physical test algebra. It commutes with \(Z\). The universal central cover generated by
\(\mathfrak A_{\mathrm{contr}}\otimes C^*(S)\)
therefore maps onto the algebra generated by the actual monomials \(Z^r a\). Surjectivity does not require that those monomials be independent. Embed the cover first into the unreduced local matrix algebra used in (5); \(W\) is allowed to be gauge covariant there. The resulting intrinsic maps \(E_r\) are gauge covariant and preserve the contractible physical coefficient algebra.

On this cover, (7) is precisely
\(a\otimes S^r\mapsto E_r(a)\otimes S^r\).
The existing calibrated physical maps already obey
\[
\widehat E(Z^r a)=Z^r E_r(a),
\]
so this map and the identity both preserve the kernel of the physical quotient. Complete positivity of their difference descends: a positive matrix over the quotient has a positive lift, and its image is independent of that lift. Normal local approximation and bounded completion give

$$
\boxed{\displaystyle
\widehat E-\frac1{D_N}\mathrm{id}
\geq_{\mathrm{CP}}0}
\tag{9}
$$

on the actual tangent test algebra. This uses the compatible gauge realization; it does not identify the physical algebra with a matter/flux tensor product.

## Physical phase atom and orbit size

On a finite Haar fusion orbit \(\mathcal O\), the phase-level Haar kernel has the constant row \(\nu_{\mathcal O}\). The inherited bounded phase-selector passage transfers the positive-order part of (9) to this kernel. For every phase \(x\in\mathcal O\),

$$
\boxed{\displaystyle
\nu_{\mathcal O}(x)\geq\frac1{D_N},
\qquad
|\mathcal O|\leq\lfloor D_N\rfloor.}
\tag{10}
$$

The fundamental kernel shifts flux by one, so each sector has orbit Haar probability \(1/N\). Its conditional atom weights therefore satisfy

$$
\boxed{\displaystyle
\nu_{\mathcal O}(x\mid X_k)
=N\nu_{\mathcal O}(x)\geq\frac{N}{D_N},
\qquad x\in X_k.}
\tag{11}
$$

In particular, each sector contains at most \(\lfloor D_N/N\rfloor\) orbit points, and
\[
|\mathcal O|\leq N\lfloor D_N/N\rfloor
\]
is the corresponding sector-refined bound. No equality of the sector point counts is asserted. There may be arbitrarily many distinct finite orbits.

If \(A>0\), choose an orbit containing a neutral minimizing phase of centered mass \(-A\). The moment theorem in [twisted-adjoint.md](twisted-adjoint.md) gives, for \(N\geq4\),

$$
B_{\mathcal O}^2
\geq A^2\frac{p}{1-p}
\geq A^2\frac{N}{D_N-N},
\qquad
p=N\nu_{\mathcal O}(x_0).
\tag{12}
$$

The same theorem consequently implies the explicit paired-amplitude constraint

$$
\boxed{\displaystyle
A_kA_{k+s_N}
\geq A^2\frac{N}{D_N-N},
\qquad N\geq4.}
\tag{13}
$$

The final bound (13) also holds trivially when \(A=0\); no ratio \(p/(1-p)\) is needed in that case. Equations (10)–(13) are lower bounds on phase weights and absolute mass amplitudes, not a positive lower bound on tension differences. Neither atom saturation, minimal orbit size, a simple mass-character space, nor the conjectured sine equality follows.
