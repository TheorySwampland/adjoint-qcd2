# Neutral source and full field junction

Date: 2026-11-01. Status: an extension of the inherited massless source-form construction to neutral finite alpha-induced words and their full field junctions. The source Hamiltonians respect finite categorical direct sums and parity shifts. The companion temporal-source-trace.md supplies heat-trace finiteness and positive temporal coupon amplitudes. Identifying this construction with a rotated horizontal defect insertion remains a separate interface theorem.

## Neutral word

Use the stabilized local inclusion and spectator descent of [sine-structure.md](sine-structure.md). Let

$$
\beta=\alpha^{\varepsilon_1}_{\lambda_1}\cdots
\alpha^{\varepsilon_r}_{\lambda_r},
\qquad \varepsilon_i\in\{+,-\},
\qquad \sum_i p(\lambda_i)=0\pmod N,
\tag{1}
$$

where every \(\lambda_i\) has trivial spectator label. Alpha induction extends the current representation independently of its sign, so

$$
\beta\iota=\iota(\lambda_1\star\cdots\star\lambda_r).
\tag{2}
$$

On an ordinary NS or Ramond input, this is a finite sum of positive-energy level-\(N\) current modules, with the unchanged opposite chirality retained. Neutrality in (1) makes the constant vector center act trivially on the full matter fiber. The two vector affine cocycles cancel as in the input theory.

Both alpha inductions fix the spectator-even subnet when the inducing sector has spectator label one. Their finite words therefore descend to grading-preserving endomorphisms of the punctured full fermion algebra. The same argument applies to their finite subobjects and direct sums, with the grading retained.

The [associated source connection and closed form](source-bundle.md) use only the current representation, its vector gauge action, the actual represented collar winding operator, and the common level-dependent scalar subtraction. They consequently give a massless source Hamiltonian \(H_\beta\) for every neutral word (1). No Stinespring cup is required for this construction. The representation-independent current-tail estimate applies to its entire finite current envelope.

The source center is represented by the same calibrated even vector winding element as in the input, together with the holonomy pullback. Its coroot relation is preserved by the full field representation. Thus its order-\(N\) operator \(\mathsf C_\beta\) is defined without adding a freely chosen character.

## Full field junction

Let \(T:\beta\to\gamma\) be a bounded homogeneous full field intertwiner. In a supercategory convention, an odd intertwiner can have the usual sign on odd fields; no such sign occurs on the even current algebra or on the even vector winding normalizer. Consequently

$$
T U_\beta(u)=U_\gamma(u)T,
\qquad
T W_\beta=W_\gamma T
\tag{3}
$$

for the periodic vector gauge group and the calibrated vector winding operator. Finite current induction extends the punctured-current intertwining to the whole current circle, including its canonical stress implementation. In particular, \(T\) intertwines the current generators and their spectral form domains.

Equation (3) makes

$$
[A,\xi]_\beta\longmapsto[A,T\xi]_\gamma
\tag{4}
$$

a well-defined associated-bundle map. Both connections use the same electric mechanical connection. Differentiating (3) on smooth gauge vectors therefore gives

$$
\nabla_\gamma T=T\nabla_\beta.
\tag{5}
$$

The map preserves regular-alcove support and the residual Gauss constraint. It intertwines each retained soft current square before multiplication by its wall denominator. The renormalized hard current form has the same scalar subtraction in the two representations. Hence on the interior finite-current-energy core,

$$
q_\gamma(T\psi,\phi)=q_\beta(\psi,T^\dagger\phi).
\tag{6}
$$

The same relation holds for \(T^\dagger\). After a common lower-bound shift, the current intertwining and (5) give boundedness in the form norms, with bound controlled by \(\|T\|\). Closure extends (6) to the closed form domains. The representation theorem for closed forms then gives the resolvent and Hamiltonian intertwining relations

$$
(H_\gamma-z)^{-1}T=T(H_\beta-z)^{-1},
\qquad H_\gamma T=TH_\beta
\tag{7}
$$

on the corresponding operator domains. Also

$$
\mathsf C_\gamma T=T\mathsf C_\beta,
\qquad
\Gamma_\gamma T=(-1)^{|T|}T\Gamma_\beta.
\tag{8}
$$

The full field qualification is essential. A current intertwiner alone need not intertwine the represented winding normalizer or the source field transition at the puncture. No version of (8) is inferred for such a weaker morphism.

## Reducing summand and fusion

If \(p=p^\dagger=p^2\in\operatorname{End}(\beta)\) is an even full field projection, (6) proves that it reduces the closed form and its Hamiltonian. The associated source of its subobject is therefore the restriction to its actual reducing bundle. Its closure is not chosen separately.

Apply this to a finite graded categorical decomposition

$$
\beta\cong\bigoplus_Y
\left(Y^{\oplus n_Y}\oplus(\Pi Y)^{\oplus m_Y}\right).
\tag{9}
$$

The full field isometries implementing (9) produce a unitary direct-sum equivalence of \(H_\beta\) and of \(\mathsf C_\beta\). Parity reversal changes the grading and leaves the massless Hamiltonian and even center action unchanged. In particular, if the source heat traces are finite,

$$
Z_{\beta,k}(t,L)
:=\operatorname{Tr}_{\mathcal H_{\beta,\mathrm{phys}}}
\left(P_k^{(\beta)}e^{-tH_\beta(L)}\right)
=\sum_Y(n_Y+m_Y)Z_{Y,k}(t,L).
\tag{10}
$$

These are ordinary traces with both fermion parities included. There is no parity insertion. Every term is nonnegative. The [temporal trace estimate](temporal-source-trace.md#heat-trace-estimate) now supplies the required finiteness from the coercive current/radial comparison and the affine PBW character bound; compact resolvent alone is not used as a substitute.

For a simple physical super-defect \(X\), rigidity gives

$$
\operatorname{Hom}(\mathbf1,X^\vee X)
\cong\operatorname{End}(X).
$$

The latter has dimension \(1|0\) for m-type and \(1|1\) for q-type. In the physical normalization retained in the [inherited NS discussion](../../adjoint-qcd2-sine-law-2/work/ns-defect.md), the identity contributions are respectively \(\mathbf1\) and \(\mathbf1\oplus\Pi\mathbf1\). Therefore (10) implies

$$
\boxed{\quad
Z_{X^\vee X,k}(t,L)\ge r_X Z_{\mathbf1,k}(t,L),
\qquad r_X=1\text{ or }2.
\quad}
\tag{11}
$$

This statement concerns the neutral temporal source. A charged single source need not have a nonzero closed-circle Gauss-invariant space without compensating charge; (11) does not require one.

## Same-sign conjugate versus mixed cup

For \(X\) a subobject of \(\alpha^+_\lambda\), its conjugate is a subobject of \(\alpha^+_{\bar\lambda}\). Thus \(X^\vee X\) belongs to the same-sign neutral composition

$$
\alpha^+_{\bar\lambda}\alpha^+_\lambda
=\alpha^+_{\bar\lambda\lambda}.
\tag{12}
$$

The analogous statement holds with both signs negative. By contrast, the local mass cup uses

$$
\beta_\lambda^{\mathrm{mix}}
=\alpha^+_{\bar\lambda}\alpha^-_\lambda.
\tag{13}
$$

Its normalized current cup is not in general a full field identity junction. Indeed,

$$
\operatorname{Hom}(\mathbf1,\beta_\lambda^{\mathrm{mix}})
\cong\operatorname{Hom}(\alpha^+_\lambda,\alpha^-_\lambda),
\tag{14}
$$

which is the corresponding alpha-induction coupling space and can vanish. The mixed source is neutral and has its own positive heat trace, but (11) cannot be assigned to it merely because its current restriction contains the tensor unit.

## Orientation boundary

The construction supplies a unitary Hamiltonian source with a puncture fixed in space and propagated in time. Equations (7)–(11) establish junction and fusion compatibility in that orientation. They do not by themselves prove

$$
\operatorname{Tr}_{\mathcal H_{\mathrm{NS}}(L)}
\left(Y e^{-tH(L)}\right)
=Z_Y(L,t),\qquad Z_Y=\sum_k Z_{Y,k}.
\tag{15}
$$

Equation (15) requires a common Euclidean interface construction, its reflection properties, and its behavior under exchange of the two circles. It also requires the horizontal defect operator on the specified physical circle. A sector projector must first be expanded into center insertions; under rotation these become boundary twists, rather than automatically the same sector projector in the other transfer orientation. The required Fourier relation is stated in [current-network-rotation.md](current-network-rotation.md). Parallel current-bundle junctions and positive temporal traces alone do not supply those data.

For an NSNS torus, the inherited spin-defect convention makes the two q-type identity channels add after a valid rotation. This removes a possible sign issue; it does not establish the rotation. No assertion about primitive vacuum phases or their mass minima follows from the temporal fusion inequality alone.
