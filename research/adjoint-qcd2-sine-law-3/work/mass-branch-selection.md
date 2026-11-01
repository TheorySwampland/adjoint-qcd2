# Mass variance and branch selection

Status: new branch-selection criterion, 2026-11-01; awaiting independent review. The normalized cup's mass variance supplies a quantitative deficit below its sine upper envelope. This variance has an exact ordered two-point formula and an exact positive Stinespring-complement formula. The physical map input is supplied by the subsequent [output construction](endpoint-descent.md), within the inherited continuum framework. Saturation requires a specific mass channel to miss the source's additional translation-invariant vectors. The criterion's dynamical value has not been established for the specified Hamiltonian.

## Physical input

Take the preceding unit's compact tangent face and unique spatial ergodic disintegration from [tangent-ground.md](../../adjoint-qcd2-sine-law-2/work/tangent-ground.md). Write \(X_q\) for its ergodic phases in revised sector \(q\). The centered physical mass response is a bounded continuous affine functional \(f\) on the tangent face, with

$$
\beta_q=\min_{x\in X_q}f(x),
\qquad
\alpha_{N,q}=\frac{\beta_q-\beta_0}{g}.
\tag{1}
$$

The centered mass source is chosen odd under the chiral mass-sign transformation. A common identity contribution is removed before applying the formulas below. The inherited sector ordering gives \(\beta_q\geq\beta_0\).

Assume the local cups of [sine-structure.md](sine-structure.md) admit physical tangent reclosure and the physical mass-source matching needed in [antisymmetric-cup.md](antisymmetric-cup.md). Then their affine action has uniquely defined ergodic kernels

$$
K_a(x,dy),
\qquad
K_a(x,X_{q+p(a)})=1,
\qquad
K_af=r_af.
\tag{2}
$$

When the full normalized fusion action is used, assume also

$$
K_aK_b=\sum_c p_{ab}^{c}K_c,
\qquad
p_{ab}^{c}=\frac{N_{ab}^{c}d_c}{d_ad_b}.
\tag{3}
$$

The kernels are derived from the actual affine maps and the unique disintegration; they are not arbitrary choices of phase decompositions. The argument below uses this physical action as a stated input. The [output construction](endpoint-descent.md) supplies it beyond the positivity of the matter cups alone.

Choose an ergodic neutral minimizer \(x_0\), and set

$$
f(x_0)=\beta_0=-A,\qquad A\geq0.
\tag{4}
$$

The chiral involution sends \(X_q\) onto \(X_{q+s_N}\) and \(f\) to \(-f\). Sector ordering therefore gives the global bound

$$
-A\leq f(x)\leq A\qquad(x\in X).
\tag{5}
$$

In particular, \(\max_{X_q}f=-\beta_{q+s_N}\). Charge conjugation, when used, permits replacing \(q+s_N\) by \(s_N-q\); the argument below does not need that replacement.

## Deficit from a single cup

For the antisymmetric cup \(a=\omega_k\), put

$$
r_k=1-2\tan\frac{\pi}{2N}\sin\frac{\pi k}{N},
\qquad
\mu_k=K_{\omega_k}f(x_0)=-r_kA,
$$

$$
v_k(x_0)=K_{\omega_k}(f^2)(x_0)-r_k^2A^2\geq0.
\tag{6}
$$

This is the variance of the actual ergodic mass responses in the cup output. It is not the ultraviolet variance of a point field.

Let \(d_k=\mu_k-\beta_k\geq0\). Positivity of
\((f-\beta_k)(A-f)\) on the output support gives

$$
v_k(x_0)\leq(A-\mu_k)(\mu_k-\beta_k)
=A(1+r_k)d_k.
\tag{7}
$$

For \(N\geq3\), \(r_k>-1\). If \(A>0\), (7) yields the improved upper bound

$$
\boxed{\displaystyle
0\leq\alpha_{N,k}
\leq
\frac{2A}{g}\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}
-\frac{v_k(x_0)}{gA(1+r_k)}.}
\tag{8}
$$

The inequality holds for every ergodic neutral minimizer. Taking the supremum of \(v_k(x_0)\) over them gives the strongest version of this bound.

Retaining the sector-specific maximum gives a sharper coupled inequality:

$$
\boxed{\displaystyle
v_k(x_0)
\leq
\bigl[A(1+r_k)-g\alpha_{N,k+s_N}\bigr]
\bigl[A(1-r_k)-g\alpha_{N,k}\bigr].}
\tag{9}
$$

Both factors are nonnegative. For odd rank the first factor uses the same sector \(k\); for even rank it uses the sector shifted by \(N/2\).

If \(A=0\), all centered responses and all first tension coefficients vanish under the hypotheses. At \(N=2\), \(r_1=-1\), the image mean is the global maximum \(A\), so its variance is automatically zero; division by \(1+r_1\) is unavailable and gives no target-minimum information.

Nonzero variance in (8) excludes saturation of the *neutral-amplitude upper envelope*. It does not by itself refute the specified sine law: its coefficient \(c_N\) is unspecified and could be smaller than \(2A\tan(\pi/(2N))/g\). In fact

$$
\alpha_{N,k}
=C_N\sin\frac{\pi k}{N}-\frac{d_k}{g},
\qquad
C_N=\frac{2A}{g}\tan\frac{\pi}{2N}.
\tag{10}
$$

The specified sine shape is equivalent to \(d_k/\sin(\pi k/N)\) being independent of \(k\), with the resulting coefficient positive. A variance lower bound controls \(d_k\) from below; it does not determine that ratio. A nonproportional-deficit conclusion needs additional upper or exact information about the \(d_k\).

## One-point optimization over all fusion labels

The antisymmetric cup already gives the strongest neutral-state trial bound among all positive normalized fusion operations with the same center charge. This is an exact statement about the modular characters:

$$
\boxed{\displaystyle
p(\lambda)=k
\quad\Longrightarrow\quad
r_\lambda=\frac{S_{\lambda,\mathrm{adj}}}{d_\lambda S_{0,\mathrm{adj}}}
\leq r_{\omega_k}.}
\tag{10a}
$$

A short proof uses the previously established [all-rank positive fusion representation](../../adjoint-qcd2-sine-law/work/interpolation-category.md) purely as a mathematical representation, without identifying it with the physical tangent phases. Let \(n_\lambda\) be its nonnegative fusion matrices, \(w\) its positive dimension vector, and \(u\) its normalized adjoint mass column. Their exact relations are

$$
n_\lambda w=d_\lambda w,
\qquad
n_\lambda(uw)=d_\lambda r_\lambda(uw).
$$

Thus \(P_\lambda(a,b)=n_\lambda(a,b)w_b/(d_\lambda w_a)\) is stochastic and \(P_\lambda u=r_\lambda u\). Its row at the empty subset has mass \(-C\), where \(C=\cot(\pi/(2N))\), and is supported in flux \(k\) or \(-k\) according to the row/column orientation. The already proved minimum in either sector is \(-C+2\sin(\pi k/N)\). Consequently

$$
-Cr_\lambda
\geq-C+2\sin\frac{\pi k}{N},
$$

which is (10a). The antisymmetric character calculated in antisymmetric-cup.md attains equality. Equality for another label is equivalent to its empty-row support lying entirely in the corresponding sector-minimum mass level; no classification of all maximizing labels is needed.

Since the neutral minimizing response is negative, a smaller \(r_\lambda\) gives a weaker upper bound on \(\beta_k\). Convex mixtures, compositions, and retained fusion labels cannot improve that one-point bound: their normalized fusion coefficients are nonnegative and preserve total center charge. Postselected junction outcomes are different operations and may contain further information, but their normalization and energy cost must be controlled on the actual physical tangent states.

## Ordered two-point witness

Let \(B_Q\) be the bounded self-adjoint physical mass-band density, made energy smooth and local by the approximation in the inherited tangent construction. Work in the centered scalar convention. Its mass-source theorem gives

$$
\sup_{\omega\in\mathscr T}
|\omega(B_Q)-f(\omega)|\longrightarrow0
\qquad(Q\longrightarrow\infty).
\tag{11}
$$

Norm-local approximants can be taken first at fixed \(Q\), and their localization radius can be enlarged before the limits below. Let \(\tau_x\) be spatial translation and define

$$
B_{Q,R}=\frac1{2R}\int_{-R}^{R}\tau_x(B_Q)\,dx.
\tag{12}
$$

For the translation-invariant cup output
\(\eta_k=x_0\circ\Phi_{\omega_k}\), unique ergodic disintegration and the spatial mean-ergodic theorem imply

$$
\lim_{R\to\infty}\eta_k(B_{Q,R}^2)
=\int_X y(B_Q)^2\,K_{\omega_k}(x_0,dy).
\tag{13}
$$

The uniform convergence (11) then proves the exact formula

$$
\boxed{\displaystyle
v_k(x_0)=
\lim_{Q\to\infty}\lim_{R\to\infty}
\left[
x_0\!\left(\Phi_{\omega_k}(B_{Q,R}^2)\right)
-x_0\!\left(\Phi_{\omega_k}(B_Q)\right)^2
\right].}
\tag{14}
$$

Equivalently, the first term in (14) is the triangularly averaged two-point function

$$
\frac1{(2R)^2}\int_{-2R}^{2R}
(2R-|u|)
\,x_0\!\left(
\Phi_{\omega_k}
\left(\frac12\{B_Q,\tau_u(B_Q)\}\right)
\right)\,du.
\tag{15}
$$

The anticommutator makes the real ordering explicit. At sufficiently separated supports the even observables commute. No pointwise clustering or exchange of a coincident-field limit with a volume limit is assumed.

The order is essential: use the already constructed continuum theory, first take the long spatial average at fixed bounded band \(Q\), then remove the mass band using (11). A divergent coincident variance at fixed \(Q\), or the growing norm \(\|B_Q\|\), does not determine (14). It is the persistent macroscopic correlation of the *cup output* that measures competing mass branches.

## Positive source-complement formula

The same witness can be written directly in the cup's Stinespring source. Let

$$
V:\mathcal H_{x_0}\longrightarrow\mathcal H_{\mathrm s},
\qquad
V^\dagger V=I,\qquad
P=VV^\dagger,
$$

be a covariant dilation of the physical local map in the GNS representation of \(x_0\). Thus

$$
V^\dagger\pi_{\mathrm s}(B)V
=\pi_{x_0}(\Phi_{\omega_k}(B)).
\tag{16}
$$

The input phase is ergodic, so the spatial average of
\(\pi_{x_0}(\Phi_{\omega_k}(B_Q))\) on its invariant vector converges in norm to its expectation. The exact UCP Schwarz identity is

$$
\Phi_{\omega_k}(B^2)-\Phi_{\omega_k}(B)^2
=V^\dagger\pi_{\mathrm s}(B)(I-P)\pi_{\mathrm s}(B)V
\tag{17}
$$

in this representation. It follows that

$$
\boxed{\displaystyle
v_k(x_0)=
\lim_{Q\to\infty}\lim_{R\to\infty}
\left\|(I-P)\pi_{\mathrm s}(B_{Q,R})V\Omega_{x_0}\right\|^2.}
\tag{18}
$$

No minimality assumption is needed: unused summands in a nonminimal dilation cannot contribute to this cyclic expression.

Translation covariance constructs source unitaries satisfying
\(U_{\mathrm s}(x)V=VU_{x_0}(x)\). Hence \(P\) commutes with them. Let \(\Pi_{\mathrm s}^{\mathrm{inv}}\) be their invariant-vector projection. The mean-ergodic theorem gives the equivalent source-vacuum criterion

$$
\boxed{\displaystyle
v_k(x_0)=
\lim_{Q\to\infty}
\left\|(I-P)\Pi_{\mathrm s}^{\mathrm{inv}}
\pi_{\mathrm s}(B_Q)V\Omega_{x_0}\right\|^2.}
\tag{19}
$$

This turns mass determinism of the output into a specific dynamical selection statement: the physical mass channel must not connect the cup image of the neutral phase to additional translation-invariant source vectors. A uniform gap for the entire source is stronger than necessary. It would suffice to control this one invariant projection, or to prove a subquadratic large-interval bound for the positive numerator in (18).

The explicit current envelope
\(\pi_{\mathrm i}(\bar\omega_k\star\omega_k)\) identifies the available current representations, but does not prove that the projection in (19) vanishes. Its affine summands contain arbitrarily high grades, and their interacting infinite-volume invariant vectors have not been classified. Finite current-module content is therefore not itself a branch-selection theorem.

## Fusion law for the noise

For a general phase \(x\) and a normalized cup label \(a\), define

$$
v_a(x)=K_a(f^2)(x)-r_a^2f(x)^2.
\tag{20}
$$

Every \(v_a\) is nonnegative. Combining conditional variance with (3) gives the exact identity

$$
\boxed{\displaystyle
K_a v_b+r_b^2v_a
=\sum_c p_{ab}^{c}v_c
+\left[
\sum_c p_{ab}^{c}r_c^2-(r_ar_b)^2
\right]f^2.}
\tag{21}
$$

The bracket is the variance of the fusion-channel mass eigenvalues and is nonnegative. Equation (21) follows by expanding both sides as \(K_aK_b(f^2)-(r_ar_b)^2f^2\); it retains information beyond the one-point mass eigenvector.

It also shows why a proposed selection theorem must single out the neutral minimizing phases. Vanishing noise for every phase and every cup is generally too strong. For example, this conclusion can be derived uniformly for all \(N\geq3\), without fixed-rank constructions. Take \(a=\mathrm f\), \(b=\bar{\mathrm f}\), put \(r=2\cos(\pi/N)-1\), and use

$$
\mathrm f\star\bar{\mathrm f}=1\oplus\mathrm{adj},
\qquad
p_0=\sin^2 a,\quad p_{\mathrm{adj}}=\cos^2 a,
\qquad a=\frac{\pi}{2N}.
$$

If \(v_{\mathrm f}(x_0)=0\) and \(A>0\), (21) implies

$$
\boxed{\displaystyle
K_{\mathrm f}v_{\bar{\mathrm f}}(x_0)
\geq A^2\tan^2\frac{\pi}{2N}(1-r^2)^2>0.}
\tag{22}
$$

To obtain (22), use
\(r^2=p_0+p_{\mathrm{adj}}r_{\mathrm{adj}}\), so the fusion-channel variance is
\(p_0(1-r^2)^2/p_{\mathrm{adj}}\), and discard the nonnegative adjoint-noise term. Therefore even a mass-deterministic first cup from the neutral minimizer has output phases on which the return cup has nonzero noise. This is compatible with canonical sine saturation: the return can mix several neutral vacuum branches. It excludes an unjustified deterministic inverse for all phases.

## A sufficient selection theorem

Two additional physical statements would establish saturation of the neutral-amplitude envelope.

* **Mass determinism at the neutral minimum.** For every relevant ergodic neutral minimizer and each \(\omega_k\), the expression in (19) vanishes.
* **Intersection with the target minimum.** For each \(k\), at least one ergodic phase attaining \(\beta_k\) occurs with positive weight in \(K_{\omega_k}(x_0,\cdot)\) for some ergodic neutral minimizer \(x_0\).

The finite-orbit theorem in the inherited [defect-kernel analysis](../../adjoint-qcd2-sine-law-2/work/defect-kernel.md) makes “positive weight” literal on each orbit. Under these two statements, the covered target minimizer has mass \(r_k\beta_0\), so

$$
\beta_k=r_k\beta_0,\qquad
\alpha_{N,k}=\frac{2A}{g}\tan\frac{\pi}{2N}
\sin\frac{\pi k}{N}.
\tag{23}
$$

If \(A>0\), the coefficient is strictly positive. The intersection premise concerns only one minimizing phase per sector; it does not require classifying or exhausting all physical phases. Mere membership in some common fusion orbit does not suffice: the direct antisymmetric cup and a general sequence of fusion operations have different output measures and different noise.

Mass determinism alone does not exclude a competing target minimizer outside these cup outputs. Intersection with the target minimum alone does not prevent a cup output from containing phases both above and below its mean. The two requirements address different obstructions. Neither follows from the normalized fusion identities, finite source index, current-circle module count, or the one-point mass Ward relation already established.

The useful immediate target is (19), which can be attacked using the actual induced source dynamics and its current-module envelope. It requires a mass-channel invariant-vector estimate rather than a repetition of the category vacuum-minimization calculation. Physical endpoint reclosure is supplied by [endpoint-descent.md](endpoint-descent.md); the source selection estimate, intersection with the target minimizing face, and neutral nonvanishing remain open.
