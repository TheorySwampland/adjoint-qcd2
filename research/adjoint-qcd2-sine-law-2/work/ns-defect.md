# NS defect trace and the finite-circle boundary distinction

Date: 2026-10-29. Two results sharpen the NS route. Physical q-type defects introduce no sign obstruction in the NSNS thermal argument, but their unitary defect-sector realization must still be supplied. Separately, within the constructed continuum current Hamiltonian, the SU(3) small-circle decomposition gives a finite-circle example where NS mass slopes vanish while R slopes are positive. This derivation shares the fixed-circle form and current-cone proof dependencies and awaits later review. Neither ordinary reflection positivity nor energy-density equality identifies the required cluster-boundary representation.

## What the new reflection theorem covers

[ns-reflection.md](ns-reflection.md) and [ns-projection.md](ns-projection.md) prove even-algebra reflection positivity for the ordinary NS gauge/CAR Hamiltonian, including full Gauss law and each revised flux projector. They do not construct arbitrary temporal defect sectors. Extending the proof to a defect requires either a reflected-cone realization of its transfer/coupon data or a unitary temporal-defect Hilbert space with the same center action. An uninserted positive trace does not establish positivity after an arbitrary line insertion.

## Q-type normalization in the NS trace

For a physical simple super-defect $X$, rigidity identifies the identity-channel multiplicity of $X^\dagger X$ with $\operatorname{End}(X)$. This is $1|0$ for m-type and $1|1$ for q-type. In the latter case the identity channels are $I$ and its parity shift $\Pi$. The transparent parity-shift line acts as $+I$ on NS states and $-I$ on R states; see [Bhardwaj–Inamura–Tiwari, §II.2, equation (II.13)](https://arxiv.org/html/2405.09754v2#S2.SS2).

Consequently, in an ordinary NS trace the two q-type channels add. The intrinsic Majorana pairs even and odd defect states; it does not insert $(-1)^F$. Physical q-lines and their ordinary defect-Hilbert traces are discussed in [Chang–Chen–Xu, §2.1–2.2.6](https://arxiv.org/pdf/2208.02757v4). Removing their Majorana normalization by hand changes the operator normalization and must not be confused with constructing a new physical defect Hilbert space.

Suppose each neutral summand $Y$ of $X^\dagger X$ has such a unitary temporal realization. Neutrality permits the center point operator to pass the line unchanged; its unitary order-$N$ action then gives even orthogonal sector projectors there. Rotating an NSNS torus gives an ordinary trace:

$$
\operatorname{Tr}_{\mathcal H_{k,NS}(L)}(Y e^{-\beta H})
=\operatorname{Tr}_{\mathcal H_{Y,NS}(\beta)}
(P_k^{(Y)}e^{-L H_Y})\geq0.
$$

Keeping the physical fusion normalization therefore proves

$$
\operatorname{Tr}_{\mathcal H_{k,NS}}(X^\dagger X e^{-\beta H})
\geq r_X Z_{k,NS},\qquad
r_X=1\ (\mathrm{m\!\ type}),\quad r_X=2\ (\mathrm{q\!\ type}).
\tag{1}
$$

If the circle operator $X$ is bounded, has center charge one and spectrally commutes with $H$, the fixed-circle heat-trace convergence and isolated finite-rank ground spaces permit $\beta\to\infty$. Equation (1) then shows that $X$ does not annihilate the whole sector ground space. Hence $E_{k+1,NS}\leq E_{k,NS}$; cycling gives equality of every sector ground energy. This repairs the super-fusion version of the conditional thermal lemma in [massless-defect.md](massless-defect.md). No odd Majorana insertion or parity supertrace is used.

The remaining hypothesis in this route is a unitary realization of the relevant induced defects in the constructed gauge theory, compatible with its inherited domain and center projection. Bare NS reflection positivity alone does not supply it. Even when (1) applies, it gives ground-sector connectivity, not a primitive cluster-vacuum basis or its NIM-representation.

## SU(3) small-circle example

The exact NS chiral branching is

$$
\mathcal F_{NS}^{\mathrm{even}}=V_0\oplus V_{J0}\oplus V_{J^20},
\qquad
\mathcal F_{NS}^{\mathrm{odd}}=V_\rho,
\tag{2}
$$

where $J$ is center spectral flow and $\rho=(1,1)$. These are the vacuum and vector branchings in [2008.07567, equation (F.5)](https://arxiv.org/html/2008.07567v2#A6.SS2). The massless current Hamiltonian preserves each left-right affine module pair. Periodic SU(3) gauge transformations do not mix those pairs; physical center transport cycles the three paired modules $(J^a0,\overline{J^a0})$.

At fixed holonomy the free NS vacuum energy, in the canonical Majorana normalization, is

$$
E_F(h)=-\frac{\pi d}{12L}
+\frac\pi L\sum_{\lambda\in\mathrm{wt}(\mathrm{adj})}
\operatorname{dist}\!\left(\frac{\lambda(h)}{2\pi},\mathbb Z\right)^2.
\tag{3}
$$

It is minimized only at center holonomies. At each such corner the free ground is unique and belongs to one of the three paired modules above; the NS one-particle spectrum there has no zero mode. In small neighborhoods of those corners the excited free gap stays bounded below by a positive multiple of $L^{-1}$. On their compact complement the vacuum potential in (3) is separated from its minimum. Thus every other affine module pair has a uniform free lower gap $c/L$ above the common minimum, for some $c>0$.

This separation persists for sufficiently small $x=gL$. Choose the auxiliary subtraction scale $1/L$ and remove the common free minimum. Up to a scalar common to every block, write

$$
LH_0-F_{\min}=\mathcal F+x^2\mathcal C,
\qquad \mathcal F\geq0.
$$

Here $\mathcal C$ includes the positive rotor. Retain all singular soft electric forms as positive squares. The dimensionless version of [mass-domain.md, equation (13)](mass-domain.md), with a fixed current threshold, bounds the normal-ordered hard part below by $-C(\mathcal E+1)$, with $C$ independent of $x$. The covariant free Hamiltonian differs from the ordinary affine-grade Hamiltonian by bounded holonomy coefficients times Cartan zero modes and a bounded scalar. Sugawara bounds the square of each such zero mode by affine grade; absorption therefore gives $\mathcal E\leq C'(\mathcal F+1)$, uniformly on the compact alcove. Hence, on the full physical form domain,

$$
\mathcal C\geq-C_0(\mathcal F+1),\qquad
LH_0-F_{\min}\geq(1-C_0x^2)\mathcal F-C_0x^2.
\tag{4}
$$

On the complement of the three paired orbit blocks, $\mathcal F\geq c>0$, so (4) gives a positive lower separation as $x\to0$. Conversely, smooth interior bumps approaching a center corner, tensored with its free current vacuum, give Rayleigh quotients tending to zero in the appropriate paired block: first fix the bump, send $x\to0$, and then shrink its support toward that corner. The retained soft forms are finite for each fixed interior bump. This two-step upper estimate uses the inherited wall closure and never divides a cutoff error by the wall distance. No large-volume or semiclassical extrapolation is used.

The [current-cone uniqueness proof](current-cone.md) applies separately to each paired irreducible module, identified with $\mathrm{HS}(V_{J^a0})$: it uses affine irreducibility, the positive commutator form, and the same wall closure. Consequently, at sufficiently small $gL$, the NS ground space has three states, one from each paired orbit block. Center transport makes their energies exactly equal. Its three-cycle, with $\mathsf C^3=I$, gives the regular representation of $\mathbb Z_3$ on this space, hence one ground state in each center sector. This argument does not assume equality of the ground energies of inequivalent NS modules outside that orbit.

The adjoint fermion changes chiral parity. In (2) it maps the three even modules to $V_\rho$, and conversely. Therefore the mass bilinear maps the paired even-orbit ground space into the $(\rho,\bar\rho)$ block, which is separated at these small circumferences. Its nonscalar ground compression is zero. Equivalently, left chiral parity sends $m$ to $-m$ and preserves each center sector at odd rank. The finite-regulator version is the one-site translation, whose sector shift $s_3$ vanishes. The analytic mass-domain proof extends with the NS half-integer momentum grid and unchanged periodic current transfers; each isolated simple sector ground branch is therefore even in $m$. Thus

$$
\boxed{\partial_{m+}D_{3,k}^{NS}(L;0,g)=0
\quad\text{for sufficiently small }gL.}
\tag{5}
$$

This agrees with the quadratic small-mass behavior reported in the antiperiodic discussion of [2409.19164, §4.5](https://arxiv.org/html/2409.19164v2#S4.SS5).

The R fixed-circle slopes are strictly positive by mass-matrix.md, while spin-structure.md proves equality of the R and NS bulk densities at every positive mass. There is no contradiction: the finite-circle derivative is not the bulk-first derivative. This also provides a concrete reason not to identify the three small-circle NS ground states with the four cluster vacua of the proposed infrared theory.

## Remaining boundary task

The new [tangent mass-source estimate](tangent-mass-source.md) now identifies the physical local mass source on all zero-excess-density sequences. Thus the ultraviolet source caveat in defect-response.md has been removed. What remains is the actual cluster-boundary representation and exhaustion of its mass-response minima. Equation (1), even after its defect-realization hypothesis is closed, supplies neither. The required Ward argument remains a closed-loop-to-boundary statement, not an open-line crossing identity.
