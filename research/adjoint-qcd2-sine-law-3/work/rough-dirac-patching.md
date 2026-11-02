# Patching regular Dirac charts on a fixed bundle

Status: a deterministic finite-cover construction. Convergent regular connection charts with convergent positive-regularity transition cocycles can be identified with one fixed smooth principal bundle. The resulting global connection has the same negative Hölder regularity as the local connections and therefore has a continuous Schatten-three Dirac realization. The higher regularized determinant requires no additional patch counterterm. This theorem requires actual interior overlap charts on the closed surface; a single cut square with uncontrolled edge sewing does not provide its hypotheses. The critical quadratic normalization and Pfaffian orientation remain explicit.

## Finite-cover datum

Let \(\Sigma\) be the fixed closed two-dimensional surface, with fixed spin structure. Use a finite cover \(\{U_i\}\) and smooth real functions \(\chi_i\) supported in \(U_i\), with

\[
\sum_i\chi_i^2=1.
\tag{1}
\]

Suppose the same smooth approximating connection \(A_\varepsilon\) has local gauges \(g_{i,\varepsilon}\), with

\[
B_{i,\varepsilon}=A_\varepsilon^{g_{i,\varepsilon}},
\qquad
h_{ij,\varepsilon}=g_{i,\varepsilon}g_{j,\varepsilon}^{-1}.
\tag{2}
\]

More generally, (2) can be written with the transition functions of one fixed possibly nontrivial original principal bundle inserted. What matters is that the \(h_{ij,\varepsilon}\) are actual transition cocycles, rather than pairwise gauges chosen without the triple-overlap identity.

Assume, on slightly larger neighborhoods of the relevant supports,

\[
B_{i,\varepsilon}\longrightarrow B_i\quad\text{in }C^{-\kappa},
\qquad
h_{ij,\varepsilon}\longrightarrow h_{ij}\quad\text{in }C^r,
\tag{3}
\]

where

\[
0<\kappa<1/3,
\qquad r\geq1-\kappa,
\qquad r>\kappa.
\tag{4}
\]

A slightly weaker negative exponent can be chosen if the convergence is only stated below the displayed regularity. Smooth approximants satisfy the exact connection relation

\[
B_{i,\varepsilon}
=h_{ij,\varepsilon}B_{j,\varepsilon}h_{ij,\varepsilon}^{-1}
-(\mathrm dh_{ij,\varepsilon})h_{ij,\varepsilon}^{-1}.
\tag{5}
\]

The products in (5) pass to distributions by (3)–(4). This makes the limiting charts a connection on the limiting \(C^r\) principal bundle.

The argument is pathwise on a finite cover. If the rough-gauge theorem supplies a random finite cover only after restricting to a bounded stratum, it can be applied on that stratum with its actual cover and constants. No deterministic uniform patch count or global moment bound is inferred.

## A principal-group identification with a smooth bundle

Fix one sufficiently advanced smooth cutoff \(\varepsilon_*\), and write \(h^*_{ij}=h_{ij,\varepsilon_*}\). Uniform convergence in (3) makes the ratios

\[
c_{ij,\varepsilon}=h_{ij,\varepsilon}(h^*_{ij})^{-1}
\tag{6}
\]

uniformly close to the identity for every smaller cutoff and every relevant overlap. The group is compact and carries a bi-invariant metric. On \(U_i\), let \(k_{i,\varepsilon}\) be the unique small-ball Riemannian mean of the points \(c_{ij,\varepsilon}\), with weights \(\chi_j^2\).

The construction can be defined directly by the equation

\[
\sum_j\chi_j(x)^2
\log\!\bigl(k_{i,\varepsilon}(x)^{-1}
c_{ij,\varepsilon}(x)\bigr)=0.
\tag{7}
\]

At coincident identity points its derivative with respect to the group coordinate of \(k\) is minus the identity. The finite-dimensional implicit-function theorem gives a unique smooth function of the points and weights in a fixed small neighborhood. Choosing the neighborhood below the convexity and injectivity radii gives the usual unique small-ball mean. Terms of zero weight have no effect, so the construction is defined using only overlaps meeting \(\operatorname{supp}\chi_j\).

Left and right group translations are isometries. The cocycle identities imply that changing from chart \(i\) to chart \(\ell\) transforms every point in the mean by

\[
c_{\ell j,\varepsilon}
=h_{\ell i,\varepsilon}
c_{ij,\varepsilon}h^*_{i\ell}.
\]

Uniqueness of the mean therefore gives the exact identity

\[
\boxed{\qquad
k_{i,\varepsilon}h^*_{ij}
=h_{ij,\varepsilon}k_{j,\varepsilon}.
\qquad}
\tag{8}
\]

Consequently \(k_{i,\varepsilon}\) are a principal-group bundle isomorphism from the fixed smooth cocycle \(h^*\) to \(h_\varepsilon\). This construction stays in SU(\(N\)), or in the specified compact structure group. It does not enlarge the physical gauge group to an arbitrary unitary color group.

Smooth dependence in (7), the finite cover and the usual Hölder composition estimates show

\[
k_{i,\varepsilon}\longrightarrow k_i\quad\text{in }C^r.
\tag{9}
\]

The same argument works for a fixed topological bundle class. If transition lifts have a fixed central cocycle, the near-identity isomorphisms have unique near-identity lifts and leave that central cocycle unchanged. A new center lift is not selected during this construction.

## Global regular connection and actual smooth gauge

Pull each \(B_{i,\varepsilon}\) back to the fixed smooth bundle:

\[
\widetilde B_{i,\varepsilon}
=k_{i,\varepsilon}^{-1}B_{i,\varepsilon}k_{i,\varepsilon}
+k_{i,\varepsilon}^{-1}\mathrm dk_{i,\varepsilon}.
\tag{10}
\]

Equation (8) makes these forms patch by the fixed smooth transitions \(h^*\). The derivative term lies in \(C^{r-1}\subseteq C^{-\kappa}\), and multiplication by \(C^r\) coefficients is continuous on \(C^{-\kappa}\) because \(r>\kappa\). Thus

\[
\boxed{\qquad
\widetilde B_\varepsilon\longrightarrow
\widetilde B\quad\text{in }C^{-\kappa}
\text{ on one fixed smooth bundle}.
\qquad}
\tag{11}
\]

For the original trivial bundle, let \(g_i^*=g_{i,\varepsilon_*}\). In its fixed smooth global frame, the map

\[
G_\varepsilon=(g_i^*)^{-1}k_{i,\varepsilon}^{-1}g_{i,\varepsilon}
\tag{12}
\]

is independent of \(i\), by (8). It is an actual global smooth gauge transformation at every smooth cutoff. If the local \(g_{i,\varepsilon}\) converge uniformly, then so does \(G_\varepsilon\). Hence the same smooth axial approximants are gauge-related to the globally regular connection (11), with no change to the original spin structure or to a retained bundle transition class.

The role of the fixed smooth reference is only to compare domains and regularized operators. It does not replace the physical coupling or add an independent field counterterm.

## Global determinant without a product of local determinants

On the ordinary flat spin torus with the original trivial color bundle, choose the fixed free invertible NSNS Dirac operator \(D_0\). Equations (11) and the deterministic estimate in [rough-dirac-domain.md](rough-dirac-domain.md) give

\[
K(\widetilde B_\varepsilon)
\longrightarrow K(\widetilde B)
\quad\text{in }\mathcal S_3.
\tag{13}
\]

That note also gives the global closed Dirac operator, norm-resolvent convergence, and its transport by the globally single-valued gauges (12). The same conclusion on a different smooth bundle requires the corresponding fixed elliptic reference realization and its Schatten estimate; it is not obtained by assigning free NSNS Fourier modes to an untrivialized bundle.

In particular,

\[
\det{}_3(1+K(\widetilde B_\varepsilon))
\longrightarrow
\det{}_3(1+K(\widetilde B)),
\tag{14}
\]

including at zeros. Finite unnormalized complex-fermion minors converge by the finite-rank identity in rough-dirac-domain.md. The construction evaluates the one global Fredholm operator. It does **not** replace its determinant by a product of cutoff local determinants.

There is no further ultraviolet subtraction in this higher Fredholm factor. To see the relevant finite-cover fact directly, split the assembled potential into finitely many supported pieces. Each resulting \(K_i\) belongs to \(\mathcal S_3\). Every product of three such pieces is trace class by Schatten Hölder, and every longer product is trace class as well. Mixed-patch connected cycles of order at least three therefore have finite traces. This is a statement about each fixed cycle and the continuous entire \(\det_3\), not an assertion that its logarithmic power series converges at arbitrary coupling.

The omitted linear and quadratic response remains the part needing renormalization. The local enhancement and gauge-correction calculation in [rough-gauge-quadratic.md](rough-gauge-quadratic.md), together with the actual partition-of-unity quadratic identity, must identify that response for \(\widetilde B_\varepsilon\). If it does, (14) supplies the entire remaining modulus factor. Smooth gauge equivalence of the complete amplitude then transfers this same-approximation limit to \(A_\varepsilon\). Pfaffian-line orientation and uniform integrability still require their separate arguments.

## Why one cut square is insufficient

The hypotheses above concern open interior overlaps on the closed surface. They are stronger than a regular connection \(B_\varepsilon\) on one cut rectangle together with boundary values of a uniformly convergent rough gauge.

For example, after identifying the opposite edges of a rectangle, the new color transition is built from the gauge values on those edges and the original transition. Uniform or \(C^\alpha\) convergence of the gauge gives only the corresponding boundary regularity. A two-dimensional \(C^{-\kappa}\) connection has no classical trace on an edge. Thus the equation

\[
\mathrm dh=hB_j-B_i h
\]

cannot be applied to edge restrictions to infer the \(C^{1-\kappa}\) interior-overlap hypothesis in (3). That argument requires actual overlapping two-dimensional charts on both sides of the seam, with the connection identity already defined there.

Likewise, prescribing a color-independent local bag boundary condition on a square would produce a different closed Dirac problem. Its determinant is not the desired torus trace. Gluing such boundary problems would require convergence of the corresponding Calderón or boundary response operators and their determinant normalization; this note does not assume that additional theorem.

The useful alternative to a boundary determinant formula is therefore precise: obtain a finite set of actual regular charts crossing every seam, with their convergent transition cocycle, and apply (6)–(14). If the unit-square rough-gauge construction is the only available stochastic input, existence and convergence of that seam-crossing cover on the same torus axial approximants remain to be proved. The deterministic construction here identifies exactly what such a probabilistic extension would need to supply.
