# Continuing a weak-area trace identity

Status: a conditional continuation theorem for the actual canonical source traces. Once a complete, correctly normalized rotation identity is established on a nonempty interval of sufficiently small Euclidean area, holomorphy extends that identity to every positive aspect ratio at the same fixed coupling. This does not construct the missing weak-area network, identify a rough-gauge regulator, or establish an all-coupling probability measure. The distinction permits a trace-identity route that does not first require all-coupling uniform integrability of a Euclidean determinant.

Update, 2026-11-15: [canonical-network-ratio.md](canonical-network-ratio.md) supplies the weak-area ordinary NSNS normalized identity and applies the normalized continuation below to its specified fixed networks. The theorem still does not construct an all-area Euclidean measure or establish center-twisted and Ramond matching.

## Fixing the circumference dependence

Fix the rank, coupling, spin structure, center twist and one of the finite neutral source words of [temporal-source-trace.md](temporal-source-trace.md). Rescale the spatial coordinate to a unit circle. Its current-module Hilbert space, compact holonomy alcove, residual constraint, wall closure and source-bundle transitions are then independent of the circumference \(\ell>0\).

The canonical massless form has the dependence

\[
q_{\chi,\ell}
=\ell^{-1}f_\chi+g^2\ell\,e_\chi
+s_\chi(\ell)\|\cdot\|^2.
\tag{1}
\]

Here \(f_\chi\) contains the dimensionless covariant free energy, and \(e_\chi\) contains the radial and complete renormalized Coulomb form. Both have the inherited common domain. The actual scalar convention is retained in \(s_\chi\). In particular, converting a dimensionless mode subtraction to a fixed physical reference can introduce a prescribed \(\ell\log\ell\) term. It is not dropped or changed independently between transfer orientations.

The scalar in (1) is taken with the holomorphic continuation of that same convention to \(\operatorname{Re}z>0\); the logarithm uses its branch on the right half-plane. The canonical mode subtraction and its physical-reference conversion consist of the corresponding powers and logarithms of the scale. If a prospective Euclidean normalization has not been matched to this scalar, the continuation theorem below does not match it on the author's behalf.

The source-form estimate supplies a useful decomposition. After retaining a fixed finite number of soft current modes, the remaining hard form satisfies

\[
|e_{\chi,>R}[u]|
\leq\varepsilon_R\langle u,(K+1)u\rangle
+C_R\|u\|^2,
\qquad \varepsilon_R\longrightarrow0.
\tag{2}
\]

The retained soft and radial forms are nonnegative. The free form controls \(K\) up to a fixed scalar. These are the actual holonomy-dependent forms from [source-bundle.md](source-bundle.md); no wall pole is included in the small hard remainder.

## Holomorphic source form

For \(\operatorname{Re}z>0\), define

\[
q_{\chi,z}=z^{-1}f_\chi+g^2z\,e_\chi
+s_\chi(z)\|\cdot\|^2.
\tag{3}
\]

On every compact subset \(\mathcal K\) of that half-plane, both \(\operatorname{Re}z\) and \(\operatorname{Re}(z^{-1})\) have positive lower bounds. Choose the fixed soft cutoff in (2) sufficiently large for this compact set. The hard part is then absorbed by half of the free coercivity, uniformly for \(z\in\mathcal K\). There are a real shift \(C_{\mathcal K}\), a constant \(c_{\mathcal K}>0\), and a positive reference \(G\) with finite heat trace such that

\[
\operatorname{Re}\bigl(q_{\chi,z}[u]
+C_{\mathcal K}\|u\|^2\bigr)
\geq c_{\mathcal K}\langle u,Gu\rangle,
\qquad
\operatorname{Tr}e^{-tG}<\infty\quad(t>0).
\tag{4}
\]

One may take \(G\) to contain the current grade and scalar radial Laplacian. The imaginary form is bounded by a constant times the real shifted form on the same compact set. Thus (3) is a holomorphic family of closed sectorial forms on a common domain. For real positive \(z\), its associated operator is the specified canonical source Hamiltonian at circumference \(z\).

## Trace-class holomorphy

The heat trace for complex parameters can be justified directly, rather than inferred from compact resolvent. Write \(A(z)=H_\chi(z)+C_{\mathcal K}\). First restrict the forms to nested finite-dimensional subspaces of a common form core. In finite dimension the product formula and Schatten Hölder inequality give

\[
\|e^{-tA(z)}\|_1
\leq \operatorname{Tr}e^{-t\operatorname{Re}A(z)}.
\tag{5}
\]

Indeed, write \(A=A_1+iA_2\) with \(A_1,A_2\) Hermitian and apply Hölder to
\((e^{-tA_1/n}e^{-itA_2/n})^n\). The unitary factors have norm one. The right side of (5), on the finite form restriction, is at most \(\operatorname{Tr}e^{-tc_{\mathcal K}G}\) by min–max comparison. Form convergence gives strong convergence of these Galerkin semigroups. Lower semicontinuity of the trace norm then yields

\[
\boxed{\qquad
\|e^{-tA(z)}\|_1
\leq Z_G(tc_{\mathcal K}),
\qquad Z_G(u)=\operatorname{Tr}e^{-uG}.
\qquad}
\tag{6}
\]

There is also a uniform finite-rank approximation. Sectorial analyticity bounds \(\|A(z)e^{-tA(z)}\|\) by \(C/t\). Evaluating the real form on \(e^{-tA(z)}u\), which lies in the operator domain for positive time, and using (4) gives

\[
\|G^{1/2}e^{-tA(z)}\|\leq C_{\mathcal K,t}.
\tag{7}
\]

The same estimate holds for the adjoint. For \(P_E=\mathbf1_{[0,E]}(G)\), split the heat operator into two equal-time factors. Equations (6)–(7) imply

\[
\|(1-P_E)e^{-tA(z)}\|_1
+\|e^{-tA(z)}(1-P_E)\|_1
\leq C_{\mathcal K,t}E^{-1/2}.
\tag{8}
\]

Each compressed heat operator has finite rank and holomorphic matrix entries. Its locally uniform trace-norm approximation in (8) proves that

\[
z\longmapsto e^{-tH_\chi(z)}
\quad\text{is holomorphic with values in }\mathcal S_1.
\tag{9}
\]

Consequently the trace after a fixed bounded insertion is holomorphic as well. The argument applies to a finite source network with positive heat-segment lengths and bounded junctions, using a finite direct sum of the source Hilbert spaces. The source, spin and center data must remain fixed under the unit-circle identification; varying these data is a different family.

## Extending a rotation identity

Fix real \(g,L>0\). Suppose a proposed rotation pairs an actual bounded horizontal insertion \(D\) with an actual temporal source \(\chi\), including its center twist and spin gluing. Define

\[
F(z)=\operatorname{Tr}\bigl(D e^{-zH_{\mathrm{in}}(L)}\bigr),
\qquad
G(z)=\operatorname{Tr}\bigl(B_\chi e^{-L H_\chi(z)}\bigr),
\tag{10}
\]

where \(B_\chi\) is the corresponding fixed bounded source insertion, if one is required. The first trace is holomorphic for \(\operatorname{Re}z>0\) by the ordinary canonical heat theorem. Equations (3)–(9) establish the same property for the second.

If the fully matched Euclidean construction proves

\[
F(\beta)=G(\beta)
\quad\text{on any nonempty open interval of }\beta>0,
\tag{11}
\]

the holomorphic identity theorem gives

\[
\boxed{\qquad F(\beta)=G(\beta)\quad\text{for every }\beta>0.\qquad}
\tag{12}
\]

In particular a theorem restricted to \(g^2\beta L<a_0\), with \(a_0>0\), would already provide the interval needed at each fixed \(g,L\). Continuation takes place in the positive-time/circumference variable. It does not pass through \(g=0\), where the untruncated gauge rotor trace diverges.

The statement is componentwise for the center-twined amplitudes. The finite electric-sector Fourier projection is applied after the appropriate rotation of each twist; it does not identify a rotated twist with the same sector projector by fiat. Finite network identities follow in the same way when their relative insertion positions are held fixed and every heat segment remains positive.

There is a useful normalized version. Let \(F_1(z)\) and \(G_1(z)\) be the corresponding ordinary canonical traces, which are positive at real \(z>0\). If only

\[
\frac{F(\beta)}{F_1(\beta)}
=\frac{G(\beta)}{G_1(\beta)}
\tag{12a}
\]

has been established on the weak-area interval, apply the identity theorem to the holomorphic function \(F(z)G_1(z)-G(z)F_1(z)\). It vanishes throughout the right half-plane. Positivity of the ordinary real-time denominators then proves (12a) for every real \(\beta>0\), without requiring that either denominator be zero-free at complex parameters. A source-independent finite scalar within each orientation cancels in this ratio; a different field law or source-dependent factor does not.

## What remains physical

The local determinant probability limit and the weak-noise moment estimate in [massless-determinant-amplitude.md](massless-determinant-amplitude.md) do not yet establish (11). They still require the full source/ordinary matching, the common finite scalar, the gauge and spin gluing, and the actual horizontal insertion. A localized Coulomb-chart amplitude is not a completed torus network.

Once those requirements are met on a weak-area interval, (12) extends the canonical trace identity without a separate all-area determinant-integrability theorem. It does not extend an unconstructed stochastic functional, supply a physical fusion action on bulk minimizing phases, or determine the vacuum mass projection. Those are separate statements.
