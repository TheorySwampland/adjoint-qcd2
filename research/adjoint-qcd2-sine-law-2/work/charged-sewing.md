# Uniform charged-target sewing bound

Date: 2026-10-29. Status: a continuum variational sewing estimate before source absorption. The two long electric cores, both genuine endpoint sources, the short environment, and the common local scalar subtraction are retained. This is the pre-absorption energy statement needed by the thermodynamic synthesis; the final physical output additionally uses the physical-local absorption energy and domain estimates.

## Statement

Fix $N\geq2$, $m,g>0$, a collar width $\ell>0$, and smooth profiles flat near their endpoints. Work in the coarse Wilson continuum description with its center label $k$, which is the revised label of the problem. Its fixed-circle sector differences agree with those of the original fine regulator by all-rank-ordering.md. All energies below use one common local scalar density convention.

For $L_1,L_2\geq L_0(N,m,g,\ell)$, take translation-averaged sector-$k$ ground-state densities $\rho_1,\rho_2$, each invariant under its fermion parity. Set

$$
T=L_1+L_2-2\ell.
\tag{1}
$$

The Haar bridge and two-collar CAR map of [two-anchor-sewing.md](two-anchor-sewing.md) produce a normalized state $\rho_{\mathrm{sew}}$ on a charged target of circumference $T$ and its environment. The target has center label $k$ and genuine commuting endpoint sources $J_A,J_B$. There is a constant independent of $L_1,L_2$ and $k$ such that

$$
\boxed{\quad
\operatorname{Tr}\bigl(H_T^{\mathrm{ch,loc}}\rho_{\mathrm{sew}}\bigr)
\leq E_k^{\mathrm{loc}}(L_1)+E_k^{\mathrm{loc}}(L_2)
+C_{N,m,g,\ell}.\quad}
\tag{2}
$$

The same state simultaneously satisfies

$$
\boxed{\quad
\left\langle C_2(R_A)+C_2(R_B)
+\mathfrak F_{I_A}+\mathfrak F_{I_B}
+(\overline E_{I_A})^2+(\overline E_{I_B})^2
\right\rangle_{\mathrm{sew}}
\leq C'_{N,m,g,\ell}.\quad}
\tag{3}
$$

The regional energies in (3) are unconditional target quantities. No source-conditioned translation hypothesis is used. The target is still charged in (2); only after the local absorption channel is applied does it become a trial state of the original uncharged physical target Hamiltonian.

## Norm, sector, and geometry

The auxiliary bridge $X$ starts in its normalized constant Haar state. The change

$$
A=UX,\qquad B=VX^{-1},\qquad Z=X
$$

is Haar unitary. The exact orthogonal CAR completion maps the two source circles into the target circle and a periodic complementary fermion circle of circumference $2\ell$. Both parities are included. Consequently the output trace is one, with no representation-matching projection.

Each target arc variable has center character $k$, while $Z$ is center neutral. The complement is built from adjoint fields. Thus both extracted source representations are center neutral and the target retains $k$. The charged Gauss generators are

$$
J_A=Q_\perp-L_Z,\qquad J_B=R_Z.
$$

The short-path lift of the color matrices preserves the electric derivatives on both long source cores exactly. This is the two-anchor construction, not the single-holonomy product that would replace the second core's electric representation by the first one. All electric differences below are confined to the fixed collars and the chosen short comparison environment.

For the electric comparison, enlarge each overlap collar by fixed margins in which the mixing profile is constant. Denote its comparison width by $b>\ell$; choose, for example, fixed margins proportional to $\ell$. The two enlarged collars remain disjoint after increasing $L_0$. Their endpoints lie strictly inside the unchanged electric cores. The overlap length remains $\ell$, so this enlargement changes neither $T=L_1+L_2-2\ell$ nor the complementary circumference $2\ell$. It only specifies a fixed region in which the actual Gauss solution and its interface sources are compared.

## An explicit short comparison Hamiltonian

Keep the complementary fermion circle until the energy estimate is completed. It is useful to put on it the auxiliary current Hamiltonian

$$
H_{\perp}^{\mathrm{aux,loc}}
=F_{m,2\ell}
+\frac{g^2(2\ell)}{4\pi^2}
\sum_{n>0}\frac{Q_{\perp,-n}\cdot Q_{\perp,n}-v_{m,2\ell}(n)}{n^2}
+c_{N,m,g,\ell}^{\mathrm{loc}}.
\tag{4}
$$

Here $F_{m,2\ell}$ is the nonnegative free excitation operator and the finite scalar converts its convenient massive-vacuum subtraction to the same local density convention as the target and inputs. This is a comparison operator on the full complementary CAR space, tensored with the identity on $L^2(Z)$. It introduces no new gauge rotor or Gauss projection and does not pretend that the environment is an extra physical gauge-theory circle.

The fixed-circle current-form construction gives

$$
H_{\perp}^{\mathrm{aux,loc}}\geq-C_{N,m,g,\ell}.
\tag{5}
$$

For clarity, this lower bound follows from positivity of finitely many retained Coulomb modes and an arbitrarily small relative high-mode tail, at fixed circumference $2\ell$. It holds for arbitrary color and fermion-parity states. It is stronger than the absolute form estimate with a possibly large relative constant, which alone would not imply stability.

Also,

$$
\left|\left\langle H_{\perp}^{\mathrm{aux,loc}}\right\rangle\right|
\leq C_{N,m,g,\ell}\bigl[1+\langle F_{m,2\ell}\rangle\bigr]
$$

on the sewn state. The unconditional short-circle free-energy bound in local-encoding-energy.md makes this finite and uniform. Equation (5), rather than raw electric positivity, is what permits the environment to be discarded after the comparison.

## Fermion and electric comparison

The finite-cutoff fermion identity in car-sewing.md and two-anchor-sewing.md gives a cost at most

$$
C_N(1+ma)\sum_{\text{two collars}}\int|\theta'|^2.
\tag{6}
$$

Its continuum bound is independent of the two circumferences. The local free scalar cancels exactly because

$$
T+2\ell=L_1+L_2.
$$

For each electric collar, complete its mean square before taking expectations:

$$
\int_I E(x)^2dx
=b\,(\overline E_I)^2
+\int_I dx\,dy\,G_D(x,y)\rho(x)\cdot\rho(y),
\qquad G_D(x,y)=\min(x,y)-xy/b.
\tag{7}
$$

The finite counterpart is the exact discrete identity in averaged-electric.md. It does not require the anchor field to commute with the charges. Every point source lying inside the enlarged collar is included in its charged density and Gauss law; their true generators are $J_A,J_B$, transported into the common frame. The pure source term is bounded by their Casimirs. The integrated source/current cross term uses $G_D(x_\nu,\cdot)$, a continuous piecewise-linear profile vanishing at the collar endpoints, and hence has finite raw current norm. These terms do not add an ultraviolet scalar.

After the local orthogonal field map, the centered target current is a finite sum of source diagonal and mixed vector currents with bounded smooth profile and color coefficients. The normal Wick forms have fixed collar support. The local-current-form.md estimate applies to their degree-two and degree-four kernels, including the creation leakage and the full contraction. Smooth bounded coefficient matrices preserve the kernel bounds used there. The source product has uniform local regional energy by the extensive density estimate; the same covariance estimate gives uniform unconditional local energy on the sewn target. Thus all state-dependent centered collar terms have a uniform finite expectation.

The auxiliary environment term (4) is also a fixed-short-circle current form. It may be kept as that complete form in the comparison; its expectation is controlled by its own unconditional free-energy bound. There is no need to identify it with an independent target electric variable or to assign it an artificial boundary representation.

## Scalar cancellation before discarding the environment

The leading electric scalar cannot be omitted in (7). In a common local physical frame, the target and complementary current matrices have the form

$$
A_i(x)=O(x)^T A_i^{(0)}O(x),\qquad i=T,\perp,
$$

with $O$ the smooth color/flavor rotation, identical on both chiral components. At coincident points,

$$
\sum_i\operatorname{tr}A_i(x)^2
=\sum_i\operatorname{tr}(A_i^{(0)})^2,
$$

and the first separation derivative of each conjugacy norm is zero. Hence

$$
\sum_i\operatorname{tr}[A_i(x)A_i(y)]
-\sum_i\operatorname{tr}[(A_i^{(0)})^2]
=O((x-y)^2).
\tag{8}
$$

This cancels the inverse-square universal current contraction in the difference. The equal-site Clifford scalar is unchanged as well. Massive off-diagonal spin contractions are integrable, and the regular image/holonomy remainder has no extra inverse-distance scalar by Majorana transpose symmetry. The explicit argument is recorded in the shared-subtraction section of absorption-electric.md.

Therefore the target plus auxiliary-environment comparison has exactly the same ultraviolet electric scalar per physical length as the inputs. Their total lengths are equal. After subtracting that common local density, the remaining vacuum comparison is a fixed-collar finite quantity, uniformly in the bridge and holonomies. Finite-rank mean corrections involve regular current smearings and contribute no new logarithm.

This is the point at which keeping (4) matters. Dropping the raw complementary electric term first would leave its length times the divergent electric scalar. Instead the renormalized comparison is

$$
\operatorname{Tr}\left[
\bigl(H_T^{\mathrm{ch,loc}}+H_\perp^{\mathrm{aux,loc}}\bigr)
\rho_{\mathrm{sew}}\right]
\leq E_k^{\mathrm{loc}}(L_1)+E_k^{\mathrm{loc}}(L_2)
+C_{N,m,g,\ell}.
\tag{9}
$$

Using (5) in (9) proves (2).

## The charged-target mean fields

A useful local identity makes the target mean estimate explicit. In a common axial color frame on one collar, write the target charge density as

$$
\rho_T=c^2\rho_1+s^2\rho_2+cs\,C,
\qquad c=\cos\theta,\quad s=\sin\theta,
$$

where $C$ is the mixed vector current. Put $f=s^2$. Let $x_\nu$ run over every target source anchor contained in the enlarged collar, and transport its genuine charge $J_\nu$ to the same frame. The actual target Gauss law is $\partial_xE_T=\rho_T+\sum_\nu J_\nu\delta(x-x_\nu)$. Its electric field is

$$
E_T(x)
=(1-f(x))E_1(x)+f(x)E_2(x)
+\int_0^x\left[cs\,C-f'(E_2-E_1)\right](y)dy
+\sum_\nu\mathbf1_{x\geq x_\nu}J_\nu.
\tag{10}
$$

Differentiation verifies the full charged Gauss law, including all point-source jumps. The left endpoint is strictly in an unchanged core and before any enclosed source, so the proved short-path canonical intertwining fixes $E_T(0)=E_1(0)$ there. Thus (10) has both the actual canonical boundary value and the actual Gauss derivative. Its difference from the canonical target electric field is covariantly constant and zero at that endpoint, which proves their equality; no bridge-dependent integration constant is assigned freely. Original source-cut jumps are multiplied by profile coefficients which vanish in the corresponding flat margins. Constant adjoint transports in the explicit collar matrices and in $J_\nu$ are inserted on the left; they have uniformly bounded norms. The other collar uses the exchanged source roles and reversed profile orientation.

Averaging (10) over the comparison width $b$ replaces its integral by $w(y)=1-y/b$ and adds the bounded source combination $\sum_\nu(1-x_\nu/b)J_\nu$. The electric terms become fixed smooth averages of $E_1,E_2$, with bounded total variation. The mixed-current coefficient $wcs$ vanishes at both endpoints. Therefore the averaged-electric estimate, the raw mixed-buffer-current estimate, and the genuine source-Casimir bound give

$$
\langle(\overline E_{I_A})^2+(\overline E_{I_B})^2\rangle_{\mathrm{sew}}
\leq C_{N,m,g,\ell}.
\tag{11}
$$

This derivation retains the source integration constant. It does not set a sharp boundary electric field to an independent fresh value. In unreduced coordinates it is the same short-path Gauss identity; the holonomy coefficients continue to multiply electric derivatives from the left.

## Other simultaneous moments

The exact pullbacks of the genuine sources in two-anchor-sewing.md are sums of smooth electric averages and endpoint-vanishing mixed currents. Their established bound is

$$
\langle J_A^2+J_B^2\rangle\leq C_{N,m,g,\ell}.
\tag{12}
$$

The incoming free excitation densities are uniformly bounded by extensive-stability.md. The unconditional covariance calculation in local-encoding-energy.md then gives

$$
\langle\mathfrak F_{I_A}+\mathfrak F_{I_B}\rangle_{\mathrm{sew}}
+\langle F_{m,2\ell}\rangle_\perp
\leq C_{N,m,g,\ell}.
\tag{13}
$$

These estimates are made before extracting source irreps. Bounded holonomy matrices are estimated fiberwise and then integrated; square-root terms use Cauchy–Schwarz or Jensen. No uniform conditional energy at each holonomy or in each source block is assumed. Equations (11)–(13) prove (3).

## Passage to the physical output

First use (9) and the renormalized environment lower bound. Then dephase the full genuine source isotypic labels in the charged-target tensor frame and trace only their singlet multiplicity, as in local-absorption-channel.md. Those operations preserve (2), the target sector, and the unconditional moments (3).

The physical-local two-collar absorption channel acts inside the existing target collars. It introduces no additional circle, interval, or sharp fermion boundary. Its electric cost is bounded by [absorption-electric.md](absorption-electric.md), and its free-energy/domain cost is supplied by [physical-occupied.md](physical-occupied.md). Applying these estimates to (2)–(3) gives the uncharged variational inequality

$$
E_k^{\mathrm{loc}}(L_1+L_2-2\ell)
\leq E_k^{\mathrm{loc}}(L_1)+E_k^{\mathrm{loc}}(L_2)
+C_{N,m,g,\ell}.
\tag{14}
$$

There is no added length for this final local channel. The only length change is the fixed overlap $2\ell$ already present in (1). A shifted real-length Fekete argument can use (14); its thermodynamic synthesis must also retain the established linear lower bound and local boundedness.

All constructions are in the fixed-circle continuum form. At each fixed pair $L_1,L_2$, finite source truncation, finite-energy approximation, and the established sector form core give variational recovery in the original cutoff sequence. A proper isometry on an entire finite Clifford module is not asserted. Uniformity needed in (2)–(14) concerns the final continuum constants as $L_1,L_2$ grow, not simultaneous arbitrary lattice-spacing and volume limits.
