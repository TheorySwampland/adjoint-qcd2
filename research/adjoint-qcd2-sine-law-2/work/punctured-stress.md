# A local stress bound in the punctured source

Date: 2026-10-30. Status: the locally normal matter source of [general-cup.md](general-cup.md) inherits a quantitative lower bound for every nonnegative stress smearing supported away from its puncture. The bound depends on the collar profile, not on a global source rotation generator or the length of the retained core. The normalized cup intertwines these local stress forms exactly. This removes a local kinetic-domain issue; it does not construct the renormalized source electric form or a physical charged reclosure.

## Local stress as an affiliated operator

Let $\mathcal F_d$ be the chiral net of $d=N^2-1$ real fermions, with central charge $c=d/2$. Normalize the cylinder stress density by

$$
H_{\mathrm{ch},L}=\int_0^L T_L(x)\,dx
=\frac{2\pi}{L}\left(L_0-\frac c{24}\right).
\tag{1}
$$

For a real smooth function $f$ supported in a proper interval $I$, the local diffeomorphism unitaries $e^{itT_L(f)}$ belong to the even local fermion algebra. Thus $T_L(f)$ is a self-adjoint operator affiliated with that algebra. In the conformal embedding used here it is also affiliated with the current subnet, by the exact Sugawara identity.

Let $\pi$ be any locally normal representation on the punctured circle and require $\overline I$ to avoid the puncture. Normality preserves the strong continuity of this bounded unitary group, so

$$
\pi(e^{itT_L(f)})=e^{itT_{\pi,L}(f)}
\tag{2}
$$

defines its source stress generator. No whole-circle $L_0$ in $\pi$ is assumed. Spectral projections and resolvents of (2) are the normal images of those of the original affiliated operator. In particular, a local spectral lower bound transfers to $T_{\pi,L}(f)$.

## The bound and its circumference dependence

For $f=\chi^2$ with real smooth $\chi$ compactly supported in $I$, the bound is

$$
\boxed{\qquad
T_{\pi,L}(\chi^2)
\geq-\frac{c}{12\pi}\int_0^L|\chi'(x)|^2\,dx\;I.
\qquad}
\tag{3}
$$

The line version is the operator quantum energy inequality of [Fewster and Hollands, Theorem 4.1 and equation (4.4)](https://arxiv.org/html/math-ph/0412028v2#S4.SS1). The following cylinder calculation displays why there is no unretained circumference-dependent vacuum term in (3).

First take a strictly positive periodic $f_\varepsilon=f+\varepsilon$. Put

$$
\kappa_\varepsilon
=\frac{L}{\int_0^L f_\varepsilon(x)^{-1}\,dx},
\qquad
\rho_\varepsilon'(x)=\frac{\kappa_\varepsilon}{f_\varepsilon(x)}.
\tag{4}
$$

This derivative defines an orientation-preserving circle diffeomorphism. The stress transformation law and a change of coordinate give

$$
U_{\rho_\varepsilon}T_L(f_\varepsilon)U_{\rho_\varepsilon}^{\dagger}
=\kappa_\varepsilon H_{\mathrm{ch},L}
-\frac{c}{48\pi}\int_0^L
\frac{|f'(x)|^2}{f(x)+\varepsilon}\,dx\;I.
\tag{5}
$$

Indeed, $\rho''/\rho'=-f'/f_\varepsilon$ and

$$
\int_0^L f_\varepsilon\{\rho_\varepsilon,x\}\,dx
=\frac12\int_0^L\frac{|f'|^2}{f_\varepsilon}\,dx,
\tag{6}
$$

since the integrated second derivative vanishes. In the vacuum representation, (1) has lower bound $-\pi c/(12L)$, so (5) gives

$$
T_L(f_\varepsilon)
\geq-\frac{\pi c}{12L}\kappa_\varepsilon I
-\frac{c}{48\pi}\int_0^L
\frac{|f'|^2}{f+\varepsilon}\,dx\;I.
\tag{7}
$$

Because $f$ vanishes on an open arc, $\kappa_\varepsilon\to0$. With $f=\chi^2$, dominated convergence gives

$$
\int_0^L\frac{|f'|^2}{f+\varepsilon}\,dx
\longrightarrow4\int_0^L|\chi'|^2\,dx.
\tag{8}
$$

Take this limit on the common finite-energy stress core and then close the form. It proves (3) in the vacuum representation. The spectral-order argument after (2) proves it in every locally normal punctured source, even when that source has no global positive-energy circle representation.

If $\chi=1$ on a long core and falls to zero in two collars of a fixed width $\ell$, then

$$
\int|\chi'|^2\leq C_\chi/\ell.
\tag{9}
$$

The lower bound is consequently $-cC_\chi/(12\pi\ell)$, independent of the core length. It is essential to keep smooth collars: a sharp spatial truncation has no corresponding finite bound.

For the two chiralities with the same cutoff, the central charges add. The local free kinetic form therefore obeys

$$
T_{L,\pi}(\chi^2)+T_{R,\pi}(\chi^2)
\geq-\frac{N^2-1}{12\pi}
\int|\chi'|^2\;I.
\tag{10}
$$

## Exact transfer through the cup

Let $V$ be the bounded isometry of the punctured Stinespring construction in general-cup.md. Since its local UCP operation fixes the current subnet, that subnet is in its multiplicative domain. For every stress smearing just considered,

$$
e^{itT_{\mathrm{src},L}(f)}V
=Ve^{itT_{\mathrm{in},L}(f)}.
\tag{11}
$$

This identity is stronger than equality of a formal stress expectation. The range of $V$ reduces this unitary group. Resolvent intertwining and spectral calculus consequently give

$$
V D(T_{\mathrm{in},L}(f))
\subseteq D(T_{\mathrm{src},L}(f)),
\qquad
T_{\mathrm{src},L}(f)V=VT_{\mathrm{in},L}(f).
\tag{12}
$$

After adding the constant from (3), the same statement holds for the square root of the positive operator. Thus finite input local kinetic form energy transfers exactly to the source. Mixed states follow by positive spectral truncation and monotone convergence. This applies to the actual cup output, with the input's exterior correlations retained; no local normalization or postselection is introduced.

The argument is independent of the numerical statistical dimension. Its inputs are local normality, the local stress identity, and the bounded normalized cup. At SU(4) these are already available from the spectator construction. The same implication applies at any rank once the corresponding local operation has been constructed.

## What remains outside this estimate

Equations (3) and (12) control stress smeared strictly away from the source puncture. They do not define the energy of an interval containing the puncture, and they do not justify a limit in which the collar width tends to zero. They also do not identify a sum of local stress forms with a nonexistent ordinary-spin source Hamiltonian.

The physical gauge Hamiltonian contains electric differentiation and its inherited scalar convention. A finite lower bound for a local fermion stress cannot replace the renormalized electric comparison, a source-Casimir moment estimate, or a lower bound for the complete discarded source complement. In particular, adding a formal positive bare electric square to (10) would ignore the scalar and domain issues of its continuum limit.

The useful new input for reclosure is narrower and concrete: a retained source core has a closed, bounded-below kinetic form with a cost set by two fixed collars, and the cup output has exactly the input's energy for every such localized form. This can be used in a CAR extraction argument without first extending the source to a global ordinary-spin circle.
