# Defect Ward identity and the bulk mass profile

Date: 2026-10-29. This note isolates the additional representation-theoretic statement needed to extract the sine **shape** from exact ultraviolet defects. The present construction gives finite nonnegative bulk coefficients $\alpha_{N,k}$, but does not yet identify their ratios. Equality of periodic and antiperiodic bulk energies removes the spin-structure dependence of those coefficients; it does not identify the disk boundary representation needed by the Ward argument. A concrete two-copy example below shows why the remaining condition is substantive.

## What is already available

The [bulk-response theorem](bulk-response.md) supplies

$$
\alpha_{N,k}=\lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}\in[0,\infty).
$$

The [spin-structure comparison](spin-structure.md) proves the same coefficient in the R and NS spatial theories, because their bulk sector densities agree at every fixed positive mass. No uniform small-mass bound on its sewing constant is needed for that equality.

The precise variational state class is supplied by [mass-tangent.md](mass-tangent.md). In its common rational coordinates, let $h_L=q_{L,0}-E_*(L)$ and $v_L=\partial_mq_{L,m}|_0$. Then

$$
s_k=e_k'(0+)=
\lim_{\delta\downarrow0}\liminf_{L\to\infty}
\inf_{\substack{\psi\in\mathcal H_k,\ \|\psi\|=1\\h_L[\psi]\leq\delta L}}
\frac{v_L[\psi]}L,
\qquad
\alpha_{N,k}=\frac{s_k-s_0}{g}.
\tag{1}
$$

An argument using defects must therefore control these limiting tangent functionals. The exact $2^{N-1}$ Ramond ground states and their positive Gram matrix concern the smaller class $h_L=0$. They do not exhaust (1) merely by having the expected finite-circle count.

## Encircling is not conjugation

For an induced defect $\alpha_\mu^+$, the ultraviolet mass-primary identity is

$$
\alpha_\mu^+\mathbin{\cdot}O_{\mathrm m}
=\lambda_\mu O_{\mathrm m},
\qquad
\lambda_\mu=\frac{S_{\mu,\mathrm{adj}}}{S_{0,\mathrm{adj}}}.
\tag{2}
$$

The dot denotes a **closed loop encircling the local insertion**. [Komargodski–Ohmori–Roumpedakis–Seifnashri, equations (5.7), (5.21)–(5.22)](https://arxiv.org/html/2008.07567v2#S5.SS2) distinguish it from passing an open line through the insertion: the latter produces additional defect-local channels. The extra terms disappear only after the appropriate loop is closed. Consequently (2) is not the operator relation $X^\dagger V X=\lambda V$, nor a double-commutator relation on the Ramond ground space.

There is a concrete diagnostic. The ordinary fundamental character at the Ramond affine exponent $\rho=[1,\ldots,1]$ vanishes:

$$
\frac{S_{\mathrm{fund},\rho}}{S_{0,\rho}}
=\chi_{\mathrm{fund}}\!\left(e^{-2\pi i\rho/N}\right)
=e^{-\pi i(N+1)/N}\sum_{j=1}^N e^{2\pi ij/N}=0.
\tag{3}
$$

Thus the ordinary induced-loop character datum on that exponent cannot reproduce the nonzero fundamental fusion matrix used in the Cardy-vacuum derivation. Fermionic decorations and defect Hilbert spaces can carry additional information; (3) is not a claim that every decorated fermionic defect vanishes. It does show why the Ramond Clifford basis cannot simply be substituted for the disk boundary basis.

## The boundary identity that would suffice

Suppose a finite collection of actual cluster phases relevant to (1) admits primitive local idempotents $\varepsilon_a$, with positive disk weights $\theta_a$, and is closed under the needed defect action. Set

$$
|v_a\rangle=\frac{|\varepsilon_a\rangle}{\sqrt{\theta_a}},
\qquad w_a=\sqrt{\theta_a}>0,
\qquad |1\rangle=\sum_aw_a|v_a\rangle.
$$

Let $n_{\mu,ab}$ be defined by $L_\mu|v_b\rangle=\sum_an_{\mu,ab}|v_a\rangle$. Assume the boundary gluing gives the usual nonnegative-integer representation and allows a closed defect loop to be moved from the insertion to this boundary. If $\sigma_a$ is the phase mass response and $b$ is a common identity contribution, the mass state is $\sum_aw_a(\sigma_a-b)|v_a\rangle$. Moving the loop gives

$$
\boxed{
n_\mu w=d_\mu w,
\qquad
n_\mu\big[w\odot(\sigma-b)\big]
=\lambda_\mu\big[w\odot(\sigma-b)\big],
}
\tag{4}
$$

where $d_\mu$ is the loop quantum dimension and $\odot$ is componentwise multiplication. This is the precise boundary version of the closed-loop Ward identity. The normalization agrees with [the source's equations (6.12)–(6.17)](https://arxiv.org/html/2008.07567v2#S6); reversing the convention for the input boundary transposes the $n_\mu$ and reverses the line orientation.

If the joint mass eigenspace in (4) is one-dimensional, the ratios of the $\sigma_a-b$ are fixed up to one real scalar. Identifying this actual boundary representation and positive basis with the conformal-embedding representation used in the [all-rank category result](../../adjoint-qcd2-sine-law/work/interpolation-category.md) then gives its subset mass vector. If, in addition, these phases attain and exhaust the sector minima in (1), the previous minimization and sign reduction imply

$$
\alpha_{N,k}=c_N\sin\frac{\pi k}{N},\qquad c_N\geq0.
\tag{5}
$$

This sufficient condition is weaker than identifying the entire infrared QFT. It needs the relevant **boundary representation, mass eigenline, and exhaustion of the tangent minima**, not the full massive spectrum or every infrared OPE. It still has not been proved for the constructed bulk state class.

The disk cap and local-operator state in (4) belong to the bounding NS spin structure. The R/NS energy equality supplies neither the weights $w$ nor the matrices $n_\mu$, nor does it justify differentiating finite NS ground energies before the volume limit. The local Ward identity is initially an identity for the local mass field. The [physical tangent-source theorem](tangent-mass-source.md) now relates its physical-band limit to the complete hybrid derivative $v_L$ on the entire near-ground family in (1), with the excess density sent to zero before the source cutoff is removed. This closes that ultraviolet-coordinate issue; it does not supply the boundary gluing or representation in (4).

## A concrete ambiguity if extra branches enter

The following is a logical nonimplication model for the listed symmetry and spectral data, **not** a counterexample to the stipulated Hamiltonian or a construction of its full local current net.

At $N=4$, take two copies of the canonical vacuum representation with the same defect and center action. Let their mass operators be $D$ and $-D/2$, where $D$ is the canonical subset mass operator. Both transform in exactly the same closed-loop mass channel (2); the two copies give two occurrences of that channel. No symmetry identity relates their real coefficients.

Use the already established canonical minima

$$
f(k)=-C+2\sin\frac{\pi k}{4},\qquad C=\cot\frac\pi8=1+\sqrt2.
$$

For positive mass, the second copy has sector minima $f(2-k)/2$, by the complement identity. The minimum over both copies is

$$
(s_0,s_1,s_2,s_3)=\left(-C,-1,-\frac C2,-1\right).
$$

After reference subtraction,

$$
\boxed{
(\alpha_0,\alpha_1,\alpha_2,\alpha_3)
=\left(0,\sqrt2,\frac{1+\sqrt2}{2},\sqrt2\right).
}
\tag{6}
$$

Every nonreference coefficient is positive, charge conjugation holds, and sector zero is the unique minimizing sector. Nevertheless $\alpha_2/\alpha_1\neq\sqrt2$. Thus closed-loop covariance and positive sector ordering alone do not force the sine profile when the actual mass-channel multiplicity is not controlled.

The exact finite-circle ground count does not remove this ambiguity by itself. As a purely spectral illustration at $g=1$, use two towers with energies $LmD$ and $\Delta+Lm(-D/2)$, where $\Delta>0$ is independent of $L$. At $m=0$ only the first tower contributes ground states, so there are exactly $2^{N-1}$ ground states with the canonical center multiplicities and a positive first-response matrix. The other tower has excess energy density $\Delta/L\to0$, so it belongs to (1). Taking $L\to\infty$ at fixed positive mass recovers (6). The energy functions are uniformly Lipschitz and semiconcave. Assigning identical density limits in the two spin structures imposes no further restriction on this example.

This spectral family is deliberately not asserted to satisfy locality, the complete affine-current net, or the current-cone dynamics. Its role is to identify the missing exclusion: additional $o(L)$-energy towers can change the tangent minimum while leaving all exact finite-circle ground data unchanged. A proof for the actual Hamiltonian must exclude their competing mass responses, rather than merely recount its exact massless ground states.

## A weaker alternative to complete vacuum counting

Even exhaustive vacuum counting is stronger than strictly necessary. For $N\geq3$, the canonical sector minimum $f_N(k)=-\cot(\pi/2N)+2\sin(\pi k/N)$ is nonpositive for every $k$. If all relevant branches are canonical copies with one common identity shift and **nonnegative** mass coefficients $\kappa_a$, then

$$
\min_a\kappa_a f_N(k)=\big(\max_a\kappa_a\big)f_N(k),
$$

so every sector chooses the same extremal coefficient and the sine shape survives extra copies. At odd rank either sign can be replaced by $|\kappa_a|$ through the complement relation, provided the copies carry the same grading and mass channel. At even rank the negative-orientation copy in (6) shows why global reference ordering does not impose the needed orientation separately on every copy.

Accordingly, a useful new mechanism would be one of the following: prove the canonical boundary representation on all minimizing tangent functionals; or prove that every additional relevant branch is a harmless canonical copy with the orientation property just described; or establish a direct Ward-derived lower bound for (1), saturated by canonical trial phases. None follows from equality of R/NS bulk energies alone. The present exploration establishes the precise Ward target and its obstruction, but does not yet prove (5).
