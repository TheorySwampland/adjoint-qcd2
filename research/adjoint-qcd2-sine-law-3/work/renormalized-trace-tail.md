# Renormalized current tail in trace norm

Status: a quantitative fixed-circle heat-trace theorem for the canonical hard-current cutoff, with bounded defect and center insertions. It also gives two controlled whole-Hamiltonian time approximations. An unregularized finite implicit-Euler power is not trace class for the ordinary input or the neutral composite sources retaining that input summand. None of these results identifies a time-colored Gaussian regulator or an isotropic Euclidean lattice with the canonical limit, and no rotation theorem is asserted.

## Fixed-circle form input

Fix \(N,L,g\), a finite induced source-module sum, and its common physical scalar convention. Let \(H_R\) denote the massless current/rotor Hamiltonian with all soft modes retained and the renormalized hard-current sum truncated at \(R\). The ultraviolet scalar has already been subtracted at that cutoff. The raw unsubtracted sequence is not the sequence considered below.

The [hard-current estimate](source-bundle.md) gives, for \(S\geq R\) above all soft indices,

$$
|q_S[\xi]-q_R[\xi]|
\leq C_Ng^2L\left[
R^{-2}\langle K\rangle_\xi
+R^{-1}\|\xi\|\sqrt{\langle K\rangle_\xi}
+R^{-1}\|\xi\|^2\right].
\tag{1}
$$

Choose a positive reference form \(G\geq I\) containing the current grade and scalar radial energy. The same reference as in [temporal-source-trace.md](temporal-source-trace.md) has

$$
Z_G(s):=\operatorname{Tr}e^{-sG}<\infty
\qquad(s>0).
\tag{2}
$$

At fixed \(N,L,g\), the mixed term in (1) can be bounded by \((\langle K\rangle+\|\xi\|^2)/2\). Thus there is \(\varepsilon_R=O_{N,L,g}(R^{-1})\) such that

$$
|q_S-q_R|\leq\varepsilon_R G.
\tag{3}
$$

The uniform coercivity following from the same tail estimate permits a single shift \(C\) and a constant \(c>0\), independent of \(R\geq R_0\), for which

$$
A_R:=H_R+C\geq cG\geq cI.
\tag{4}
$$

The limiting \(A=H+C\) satisfies the same bound. The fixed positive soft form, including the wall poles, is common to all cutoffs. The hard difference extends as a \(G\)-bounded form; no inverse wall factor enters (3). Constants may depend on the fixed circumference and source. Infinite source multiplicity is excluded from (2), even though the form estimates themselves allow such an amplification.

## Trace-norm Duhamel theorem

Let \(A,B\) be positive self-adjoint operators with common closed-form domain, satisfying \(A,B\geq cG\), and suppose their form difference obeys

$$
|a-b|\leq\varepsilon G.
$$

Then, for every \(t>0\),

$$
\boxed{\quad
\|e^{-tA}-e^{-tB}\|_1
\leq\frac{\pi}{e\sqrt2}\frac{\varepsilon}{c}
Z_G(ct/4).
\quad}
\tag{5}
$$

Here the bounded form operator \(V\) is defined by

$$
(a-b)(\xi,\eta)
=\langle G^{1/2}\xi,V G^{1/2}\eta\rangle,
\qquad V=V^*,\quad\|V\|\leq\varepsilon.
$$

The form-Duhamel identity is

$$
e^{-tA}-e^{-tB}
=-\int_0^t e^{-(t-s)A}G^{1/2}V G^{1/2}e^{-sB}\,ds.
\tag{6}
$$

It follows first in matrix elements by differentiating the product of the two semigroups at \(0<s<t\). The bounds below make the resulting integral convergent in operator norm and trace norm, so it extends to all vectors and yields (6) as a trace-class identity. Form approximants give the same identity if the perturbation is initially specified only on the common core.

Coercivity gives

$$
\|G^{1/2}e^{-sB}\|
\leq(2ecs)^{-1/2}.
\tag{7}
$$

For \(u>0\), split the other semigroup into two equal factors:

$$
\begin{aligned}
\|e^{-uA}G^{1/2}\|_1
&\leq\|e^{-uA/2}\|_1
\|e^{-uA/2}G^{1/2}\|\\
&\leq(ecu)^{-1/2}\operatorname{Tr}e^{-uA/2}.
\end{aligned}
\tag{8}
$$

For \(s\leq t/2\), take \(u=t-s\). Min–max eigenvalue comparison, rather than operator monotonicity of the exponential, gives

$$
\operatorname{Tr}e^{-uA/2}
\leq Z_G(ct/4).
$$

Equations (7)–(8) bound the integrand by

$$
\frac{\varepsilon}{ec\sqrt{2s(t-s)}}Z_G(ct/4).
$$

On the other half of the integral put the trace norm on the long \(B\) factor and the operator norm on the short \(A\) factor. Finally use

$$
\int_0^t\frac{ds}{\sqrt{s(t-s)}}=\pi.
$$

This proves (5). In particular there is no nonintegrable short-time heat-trace factor at either Duhamel endpoint. Bounding both factors in Hilbert–Schmidt norm would lose this feature and would not prove the stated theorem.

Applying (5) to (3)–(4), and then taking the form limit, gives

$$
\boxed{\quad
\|e^{-tH_R}-e^{-tH}\|_1
\leq e^{tC}\frac{\pi}{e\sqrt2}
\frac{\varepsilon_R}{c}Z_G(ct/4).
\quad}
\tag{9}
$$

Thus the canonical renormalized heat traces converge at an explicit \(O(R^{-1})\) rate at fixed positive time. The estimate is uniform for \(t\) in any compact subinterval of \((0,\infty)\), with the corresponding fixed-circle constants.

## Bounded insertion and finite network

For a fixed bounded operator \(B_0\), no commutation assumption is needed:

$$
\left|\operatorname{Tr}\bigl(B_0e^{-tH_R}\bigr)
-\operatorname{Tr}\bigl(B_0e^{-tH}\bigr)\right|
\leq\|B_0\|\,\|e^{-tH_R}-e^{-tH}\|_1.
\tag{10}
$$

This covers a bounded neutral \(D_\lambda^*D_\lambda\), a center unitary, their product, and a fixed center spectral projector. If an auxiliary mode cutoff does not exactly commute with the center, the projected finite-cutoff expression is still a valid trace insertion; it must not be relabeled as the spectrum of a sector-restricted cutoff Hamiltonian. The limiting center-invariant operator has the intended sector interpretation.

If an insertion also varies with \(R\), an additional norm estimate is required. For example, the error from replacing \(B_0\) by \(B_{0,R}\) is at most

$$
\|B_{0,R}-B_0\|\,\operatorname{Tr}e^{-tH_R}.
$$

The same trace-ideal argument applies to a fixed finite temporal network of bounded junctions and positive heat segments. Work in the finite direct sum of the source Hilbert spaces and telescope one heat factor at a time. If every segment length is at least \(\delta>0\), the result is bounded by a constant times \(\varepsilon_R\), the product of the junction norms, and the number of segments, with reference heat time \(c\delta/4\). This statement does not provide a uniform estimate when the number of insertions diverges and their gaps tend to zero.

Normalized traces additionally require a lower bound on their denominator. Such a bound is available for an ordinary fixed-circle partition function from any fixed trial energy, but it is not supplied for every signed center or graded defect amplitude by (10).

## Why bare implicit Euler is not a trace approximation

Strong convergence of

$$
(I+tA_R/n)^{-n}\longrightarrow e^{-tA_R}
$$

does not make its finite-\(n\) terms trace class. The following proof concerns the ordinary physical input and neutral composite sources whose current content retains its identity/input summand, including the mixed-induction \(\bar\lambda\star\lambda\) sources used for an unprojected \(D_\lambda^*D_\lambda\) test. It does not assert that every irreducible temporal source contains that summand.

Choose a smooth normalized holonomy bump supported strictly inside the regular alcove and a Cartan-neutral pair of grade-zero current vectors in the retained ordinary input summand. The NS vacuum pair and the Ramond pair of opposite compact weights supply such vectors in their respective input channels. Excite one left Cartan Heisenberg direction independently at frequencies \(1,\ldots,q\), with each occupation either zero or one. These \(2^q\) vectors are linearly independent and have grade at most \(q(q+1)/2\); their total Cartan charge is unchanged.

At fixed \(R\), all retained electric denominators are bounded on the bump support, and every retained current mode is bounded by a constant times \((K+1)^{1/2}\). The fixed radial bump has finite energy. The Rayleigh quotient on the span of these vectors is therefore bounded by \(C_R(q^2+1)\). Min–max gives

$$
\lambda_{2^q}(A_R)\leq C_R(q^2+1).
\tag{11}
$$

The block of eigenvalues with indices \(2^{q-1}<j\leq2^q\) then contributes at least

$$
2^{q-1}\bigl(1+(t/n)C_R(q^2+1)\bigr)^{-n}
$$

to the implicit-Euler trace. This grows without bound as \(q\to\infty\) for every finite \(n\). Consequently

$$
\boxed{\quad
\operatorname{Tr}(I+tA_R/n)^{-n}=\infty
\qquad(t>0,\ n<\infty).
\quad}
\tag{12}
$$

Equation (12) has the neutral-composite scope just specified. The argument uses arbitrary rank \(N\geq2\), one nonzero Cartan direction, and the untruncated grade space. It is not a finite-rank numerical calculation. A hard cutoff on the interaction modes leaves that grade space intact. The trace-norm theorem (5) and the regularized approximation bounds below do not require an identity/input summand and retain their stated general source scope.

## Energy-cutoff Euler estimate

Let \(P_{R,E}=\mathbf1_{[0,E]}(A_R)\) and define the finite-rank approximation

$$
F_{R,E,n}(t)=P_{R,E}(I+tA_R/n)^{-n}.
$$

For \(x\geq0\),

$$
0\leq x-n\log(1+x/n)\leq\frac{x^2}{2n}.
$$

Hence on \(0\leq x\leq tE\),

$$
0\leq(1+x/n)^{-n}-e^{-x}
\leq\left(e^{t^2E^2/(2n)}-1\right)e^{-x}.
$$

Together with the high-energy heat tail this proves

$$
\begin{aligned}
\|F_{R,E,n}(t)-e^{-tA}\|_1
\leq{}&\frac{\pi}{e\sqrt2}\frac{\varepsilon_R}{c}Z_G(ct/4)\\
&+e^{-tE/2}Z_G(ct/2)\\
&+\left(e^{t^2E^2/(2n)}-1\right)Z_G(ct).
\end{aligned}
\tag{13}
$$

Thus \(R\to\infty\), \(E\to\infty\), and \(E^2/n\to0\) give a joint trace-norm limit, with no additional relation between \(R\) and the two temporal approximation parameters. Multiplication by \(e^{tC}\) returns to the physical local scalar convention. The same estimate holds after any fixed bounded insertion by (10).

## Heat-regularized Euler estimate

A different whole-Hamiltonian approximation retains half of the heat evolution:

$$
\widetilde F_{R,n}(t)
=e^{-tA_R/2}(I+tA_R/(2n))^{-n}.
$$

It is trace class for every \(n\). The elementary scalar estimate

$$
0\leq e^{-x/2}(1+x/(2n))^{-n}-e^{-x}
\leq\frac{x^2}{8n}e^{-x/2}
\leq\frac{8}{e^2n}e^{-x/4}
$$

gives

$$
\boxed{\quad
\|\widetilde F_{R,n}(t)-e^{-tA}\|_1
\leq\left[
\frac{\pi}{e\sqrt2}\frac{\varepsilon_R}{c}
+\frac{8}{e^2n}
\right]Z_G(ct/4).
\quad}
\tag{14}
$$

Here \(R,n\to\infty\) may be independent. The retained exact heat factor is essential to this estimate; (14) must not be described as a trace-class theorem for the bare Euler factors in (12).

## Boundary of the result

Equations (9), (13), and (14) are quantitative two-parameter controls for functions of the same renormalized canonical Hamiltonian. A temporal colored-noise or Gaussian field cutoff changes the time kernel of the interaction, and may change its finite scalar subtraction. It is not obtained merely by applying one of these functions to \(H_R\).

To apply the result to that regulator, one must separately identify its transfer amplitude with the canonical one and bound the difference, including the full scalar and unbounded current insertions. Likewise, the theorem gives no isotropic Euclidean regulator, no corner matching, and no exchange of transfer directions. Its direct contribution is the trace-norm continuity and explicit insertion control of the already constructed canonical spatial limit.
