# Holonomy diffusion from the complete Coulomb frame

Date: 2026-11-15.

Status: an all-rank identification of the global holonomy marginal underlying the canonical current-history representation. The complete nonzero-mode Coulomb controls, together with the inherited Haar rotor, reconstruct ordinary group Brownian motion. Closing its temporal trace by the actual constant-gauge average gives the same two-holonomy commutator law used by the torus axial atlas. This removes the zero-mode and global-holonomy ambiguity at that marginal level. It does not identify the local rough connection or its critical quadratic enhancement, and consequently does not yet prove the canonical source-ratio identity. The derivation awaits independent review.

The result uses the actual curvature-aligned factorization in [white-current-frame.md](white-current-frame.md), including the soft modes through the regular-domain/full-linearization construction in [fixed-current-time-limit.md](fixed-current-time-limit.md). No new fermion representation or source normalization is introduced.

## Convention

Let $G=\mathrm{SU}(N)$ with the invariant metric fixed by the generators in the input, and let $\Delta_G\leq0$ be its Laplace--Beltrami operator. The heat kernel $K_s$ is normalized by

$$
\partial_sK_s=\frac12\Delta_GK_s,
\qquad \int_GK_s(U)\,dU=1.
\tag{1}
$$

Thus the pure electric holonomy Hamiltonian is $-g^2L\Delta_G/2$. Write a regular group element as

$$
U=V e^{ih}V^{-1},
\qquad h\in\mathcal A_{\mathrm{reg}},\quad V\in G/T,
\tag{2}
$$

where $h$ belongs to the open Weyl alcove in the Hermitian Cartan algebra. Up to a constant absorbed in the normalization of Haar measure, its Jacobian is

$$
J(h)=\prod_{\alpha>0}4\sin^2\frac{\alpha(h)}2.
\tag{3}
$$

All Cartan and real root bases below are orthonormal in that same metric. In particular, no additional root-length factor is inserted into the real root-plane projection.

The reference rotor in the canonical Feynman--Kac representation has Markov generator

$$
\mathcal L_{\mathrm{rad}}
=\frac{g^2L}{2}J^{-1}\operatorname{div}_h(J\nabla_h).
\tag{4}
$$

The free covariant fermion heat and source operators remain weights on this reference history. Equation (4) concerns the scalar gauge measure before those weights are applied; it does not assert that the interacting holonomy distribution is pure Yang--Mills.

## Basepoint covariance of the actual current control

In the constant-Cartan section $A_x=h/L$, the real skew covariant derivative is $D_h$. On a normalized complex root Fourier mode,

$$
e_{n,\alpha}(x)=L^{-1/2}e^{2\pi inx/L}E_\alpha,
\qquad
D_he_{n,\alpha}
=i\frac{2\pi n+\alpha(h)}L e_{n,\alpha}.
\tag{5}
$$

Use the actual curvature-aligned profile $gD_h^{-1}e_{n,\alpha}$, with its real and imaginary parts paired as in current-control-bundle.md. Evaluation at the basepoint gives

$$
g(D_h^{-1}e_{n,\alpha})(0)
=\frac{g\sqrt L}{i(2\pi n+\alpha(h))}E_\alpha.
\tag{6}
$$

Let $I_R(\alpha)$ be a nested real cutoff family containing every soft root index and exhausting all integers. It may be chosen as the symmetric canonical integer window; bounded shifts caused by the calibrated spectral flow do not affect the limit. The covariance on the real root plane is

$$
c_{R,\alpha}(h)
=g^2L\sum_{n\in I_R(\alpha)}
\frac1{(2\pi n+\alpha(h))^2}.
\tag{7}
$$

The real root-plane formula follows by combining conjugate $(-n,-\alpha)$ modes. It is the covariance of their real Gaussian coordinates, not a one-sided complex-current ordering. The residual-Gauss ordering drift discussed in current-control-bundle.md is therefore absent from (7).

Differentiate the absolutely locally convergent cotangent partial fraction after pairing its terms. This gives

$$
\boxed{\qquad
\sum_{n\in\mathbb Z}\frac1{(2\pi n+a)^2}
=\frac1{4\sin^2(a/2)},\qquad a\notin2\pi\mathbb Z.
\qquad}
\tag{8}
$$

Consequently,

$$
c_{\infty,\alpha}(h)
=\frac{g^2L}{4\sin^2(\alpha(h)/2)}.
\tag{9}
$$

This equality retains every soft term. A hard-band calculation by itself would not reconstruct the angular metric. Uniformly over the alcove, once the cutoff exceeds all possible soft indices,

$$
0\leq c_{\infty,\alpha}-c_{R,\alpha}
\leq \frac{C_Ng^2L}{R}.
\tag{10}
$$

The estimate is uniform near a wall because the pole is among the retained soft modes; every omitted denominator is bounded below by a fixed multiple of $|n|$.

The nonzero Cartan modes give a finite basepoint Cartan covariance. Their angular vector fields act trivially on $V e^{ih}V^{-1}$, and therefore do not enter its projected generator. The omitted *constant* Cartan mode is different: it changes $h$ and is precisely the independent radial noise in (4). It cannot be recovered by summing (7).

## Reconstructing the group variable

Let $h_t$ be the rotor diffusion (4), initially in the regular alcove. Independently drive a group frame $V_t$ with the basepoint values (6) of the same canonical current Brownian coordinates. Use right-frame Stratonovich increments, so a real root vector $E_{\alpha,r}$ acts by

$$
\mathscr X_{\alpha,r}f(h,V)
=\left.\frac d{ds}\right|_{s=0}
f(h,V e^{isE_{\alpha,r}}),\qquad r=1,2.
\tag{11}
$$

One can retain the harmless Cartan frame noise on $G$ and then project to $G/T$. The sum over each complete real root plane is invariant under the residual Cartan frame change, so it defines a diffusion on $G/T$. Individual frame vectors need not descend separately.

Current controls do not differentiate $h$, and their Brownian drivers are independent of the rotor driver. The finite-cutoff generator, on functions pulled back from $G$, is therefore exactly

$$
\mathcal L_R
=\mathcal L_{\mathrm{rad}}
+\frac12\sum_{\alpha>0}\sum_{r=1}^2
c_{R,\alpha}(h)\mathscr X_{\alpha,r}^{,2}.
\tag{12}
$$

There is no extra derivative of the coefficient in (12): a vertical vector field does not change $h$. The radial Haar drift is already retained in (4). Omitting that drift and merely declaring the radial noise to be free Cartan Brownian motion would give a different generator.

Set $U_t=V_t e^{ih_t}V_t^{-1}$. To identify its limit, pull back the group metric through (2). At $V=1$, a Cartan variation has norm $|dh|$, while a real root-frame variation $X$ has tangent

$$
\delta U\,U^{-1}=X-\operatorname{Ad}_{e^{ih}}X,
\qquad
\|\delta U\,U^{-1}\|^2
=4\sin^2\frac{\alpha(h)}2\,\|X\|^2.
\tag{13}
$$

Cartan and distinct real root-plane directions are orthogonal. The corresponding volume is (3). Thus the divergence-form Laplacian of this metric is

$$
\Delta_G
=J^{-1}\operatorname{div}_h(J\nabla_h)
+\sum_{\alpha>0}\sum_{r=1}^2
\frac{\mathscr X_{\alpha,r}^{,2}}
{4\sin^2(\alpha(h)/2)}
\tag{14}
$$

on pullbacks of smooth group functions. The angular expression is understood on the right-$T$-invariant lift; Haar invariance gives zero divergence for the generating group-frame fields, and the coefficients depend only on $h$.

Combining (9), (12), and (14) yields

$$
\boxed{\qquad
\mathcal L_\infty F(U)
=\frac{g^2L}{2}\Delta_GF(U).
\qquad}
\tag{15}
$$

This is a generator calculation with the actual basepoint covariance, not an identification based only on equality of an abstract white-noise norm. It shows where the missing Cartan mode and the root soft terms enter the compact group law.

## Cutoff and wall passage

For a smooth function $F$ on $G$, each derivative in (11) is a derivative of $F$ along a bounded conjugation vector field on the compact group. Equations (10) and (12) give

$$
\|\mathcal L_RF-\tfrac{g^2L}{2}\Delta_GF\|_\infty
\leq \frac{C_Ng^2L}{R}\|F\|_{C^2(G)}.
\tag{16}
$$

The bound remains valid as the diagonal coordinates approach a wall, because it concerns only the omitted regular tail. The apparent singular terms in the full radial/angular expression have already combined into the smooth operator in (15).

There is also a direct closed-form passage useful for a trace. Let $\mathcal E_R$ be minus the quadratic form of (12) on Haar $L^2(G)$, initially on smooth regular-coordinate functions, with the same zero-capacity closure as the inherited rotor. The complete form is

$$
\mathcal E_\infty[F]
=\frac{g^2L}{2}\int_G|\nabla F|^2\,dU.
\tag{17}
$$

Since $[4\sin^2(a/2)]^{-1}\geq1/4$, (10) gives, for all sufficiently large $R$,

$$
(1-C_N/R)\mathcal E_\infty
\leq\mathcal E_R\leq\mathcal E_\infty,
\qquad
\mathcal E_R\uparrow\mathcal E_\infty.
\tag{18}
$$

The lower bound and the inherited regular-wall exhaustion identify the limiting closure with the ordinary group form. Monotone form convergence gives strong heat convergence. The uniform comparison in (18), compactness of $G$, and min--max comparison give a common summable heat eigenvalue envelope. Therefore, for every $t>0$,

$$
e^{t\mathcal L_R}
\longrightarrow e^{tg^2L\Delta_G/2}
\quad\text{in trace norm}.
\tag{19}
$$

This conclusion can equally be obtained from the martingale problem using (16) and the corresponding uniform bounds on the carré du champ. The limit has the unique compact-group Brownian law. No additional scalar is permitted in this scalar gauge identification: every approximating Markov generator and (15) annihilate the constant function. Fermionic vacuum subtractions are separate and are unaffected by this observation.

## The actual torus closing law

The constant gauge action closes the temporal holonomy trace by conjugation. Let $C_V$ act on $L^2(G)$ by pullback under $U\mapsto VUV^{-1}$. For a bounded continuous test $b(U,V)$, use multiplication $M_{b(\cdot,V)}$ and then integrate $V$ with normalized Haar measure. Equation (19) permits the limit through

$$
\int_G\operatorname{Tr}
\left(M_{b(\cdot,V)}C_Ve^{T\mathcal L_R}\right)dV.
\tag{20}
$$

Indeed the error is at most $\|b\|_\infty$ times the trace-norm error in (19), uniformly in $V$. Evaluating the limiting heat kernel gives, with $\tau=g^2LT$,

$$
\int_{G^2}b(U,V)
K_\tau(U^{-1}VUV^{-1})\,dU\,dV
=\int_{G^2}b(U,V)
K_\tau(V^{-1}U^{-1}VU)\,dU\,dV.
\tag{21}
$$

The equality uses centrality of $K_\tau$; the two displayed arguments are conjugate. Dividing by the case $b=1$ yields exactly

$$
\boxed{\qquad
Z_\tau^{-1}K_\tau(\mu(U,V))\,dU\,dV,
\qquad \mu(U,V)=V^{-1}U^{-1}VU.
\qquad}
\tag{22}
$$

This is the two-holonomy law in [torus-axial-atlas.md](torus-axial-atlas.md). Its commutator convention is fixed by the actual closing action. A prescribed central closing multiplier $z$ changes the endpoint to $zVUV^{-1}$ and hence gives $K_\tau(z\mu(U,V))$. It is not a freely reassigned electric-sector phase. The existing matter winding normalization and spin lift must still be carried in a decorated amplitude.

The same trace-norm argument with finitely many positive heat intervals and bounded multiplication insertions identifies the cylinder distributions of the *spatial-circle holonomy process* with this closing. This is stronger than agreement only of the uninserted pure-gauge partition function. It does not yet determine holonomies of arbitrary contractible spacetime loops or a local connection representative.

## Remaining local comparison

The present theorem closes a definite piece of the canonical/geometric comparison: the complete Coulomb frame and Haar rotor have the correct global holonomy diffusion and commutator closing law, with the soft modes and constant Cartan mode retained. An independent holonomy law no longer needs to be guessed or appended to that construction.

What remains is to reconstruct the local rough connection jointly with this process and show that its approximants carry the same critical quadratic enhancement as the coupled axial atlas. Equality of (22), or even the cylinder holonomy histories just identified, does not determine that enhancement. In particular:

* The based part of the current loop transport still correlates the local gauge frame with the current noise. A Gaussian estimate conditional only on the rotor cannot independently whiten that based frame.
* Recutting a transported spatial projection requires an estimate on its actual range. A finite orthogonal change within the same range remains covered by white-current-frame.md.
* The temporal trace with fermion heat and full source coupons requires these local enhanced comparisons before the source variation and weak-area uniform-integrability theorem can be applied.

Once that local comparison is obtained, (22) supplies its global closing datum. The common source-independent finite scalar can then cancel in the normalized source ratio as already recorded in [weak-area-geometric-network.md](weak-area-geometric-network.md). No sine equality or nonzero mass coefficient follows from the present marginal theorem alone.
