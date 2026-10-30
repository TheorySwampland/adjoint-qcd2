# Noncompact gauge coordinate and the mass vertex

Date: 2026-10-30. Status: the complex-gauge coordinate gives a useful local reduction of the massless adjoint Majorana measure and its mass two-point function. On a zero-free, globally trivialized plane chart, the bosonic weight is $\exp\{3N S(H)-S_{\rm YM}(H)\}$ with $H=M^\dagger M>0$. The mass insertion retains free chiral fermions. A positive mass-correlator plateau requires a quantitative, growing noncompact vertex moment; positivity alone gives only a decaying lower bound. An explicit SU(2) continuum family proves that the local action $S_{\rm YM}-3NS(H)$ is not geodesically convex. No infrared replacement by a pure noncompact WZW model, sectorwise bulk mass overlap, or sine profile is established.

## Local coordinate and determinant

Use anti-Hermitian gauge potentials and the fundamental trace normalization $\operatorname{tr}(t^at^b)=\delta^{ab}/2$. In a smooth complex frame,

$$
A_z=-\partial M M^{-1},\qquad
A_{\bar z}=M^{\dagger-1}\bar\partial M^\dagger,
\qquad H=M^\dagger M\in SL(N,\mathbb C)/SU(N).
\tag{1}
$$

The relevant primary calculation is [Karabali–Nair, hep-th/9510157, equation (2.4) and equations (3.6)–(3.8)](https://arxiv.org/pdf/hep-th/9510157). Its two-dimensional change-of-variable formula applies to a Euclidean gauge-field integral as well as to the spatial orbit measure for which it was derived. This use imports the coordinate Jacobian, not a claim about the spectrum of the paper's $2+1$-dimensional Hamiltonian.

Write $S(H)$ for that paper's Hermitian WZW functional, with sign chosen so that $S(e^\phi)$ has negative quadratic part. The two determinants are

$$
\frac{d\mu(A/\mathcal G)}{d\mu(H)}
=\det{}'(-D\bar D)\propto e^{2N S(H)},
\qquad
\frac{\operatorname{Pf}(\mathcal D_A)}{\operatorname{Pf}(\mathcal D_0)}
=e^{N S(H)}.
\tag{2}
$$

The second identity is on an oriented zero-free branch: an adjoint Dirac determinant contains the same chiral product, and one adjoint Majorana supplies its square root. Determinant constants, prime prescriptions, and finite-dimensional zero-mode factors have not disappeared. The local massless bosonic measure is therefore

$$
d\nu_g(H)=Z_g^{-1}\,d\mu(H)\,
\exp\!\left\{3N S(H)-S_{\rm YM}(H)\right\}.
\tag{3}
$$

The sign and representation factor in (2) matter. Replacing the annealed fermion Pfaffian by a quenched normalization would change (3). Likewise $2N$, $3N$, and an analytically continued compact WZW level are different quantities. The coefficient, independent Abelian sign check, and omitted global factors are detailed in [noncompact-measure.md](noncompact-measure.md).

For smooth positive $H$, with boundary terms absent, $S(H)$ is real and nonpositive. A direct triangular decomposition makes this stronger than a quadratic check: if

$$
H=L\,\operatorname{diag}(e^{\phi_1},\ldots,e^{\phi_N})L^\dagger,
\qquad \sum_i\phi_i=0,
$$

where $L$ is lower unitriangular, the Polyakov–Wiegmann identity gives

$$
S(H)=-\frac1{2\pi}\int\sum_i\partial\phi_i\bar\partial\phi_i
-\frac1\pi\int\sum_{i>j}e^{\phi_j-\phi_i}
\left|(L^{-1}\partial L)_{ij}\right|^2\leq0.
\tag{4}
$$

This gives a positive local weight. It does not by itself construct its infinite-dimensional probability measure or normalize its noncompact zero mode.

## The insertion and the required growth

Let $R=\operatorname{Ad}$ in an orthonormal real basis. Since the complexified adjoint representation preserves the invariant bilinear form, $R(M)^T=R(M^{-1})$. The substitutions

$$
\psi_z=R(M)\xi_z,\qquad
\psi_{\bar z}=R(M^{\dagger-1})\xi_{\bar z}
\tag{5}
$$

make the kinetic operators free in this frame, but transform the mass bilinear to

$$
\mathcal O(z)=i\psi_{\bar z}^{T}\psi_z
=i\xi_{\bar z}^{T}R(H(z))\xi_z.
\tag{6}
$$

Thus the mass operator is not $\operatorname{tr}_{\rm adj}H$ under (3). In a fixed plane frame with invertible scalar chiral Green kernels, the separated-point Wick contraction has the form

$$
\langle\mathcal O(z)\mathcal O(w)\rangle
=c_\psi\,|z-w|^{-2}\,
\left\langle\operatorname{tr}_{\rm adj}
\bigl(H(z)H(w)^{-1}\bigr)\right\rangle_{\nu_g},
\qquad c_\psi>0.
\tag{7}
$$

For free chiral kinetic operators $2\partial$ and $2\bar\partial$ and the insertion (6), $c_\psi=1/(4\pi^2)$. Equation (7) is an identity of regulated separated-point insertions in the stated chart; removing the regulator also requires the inherited composite-operator prescription. Chiral zero modes and nontrivial bundle kernels add information not represented by the scalar factor in (7). Their transition and zero-mode Gram formulas are retained in [noncompact-insertion.md](noncompact-insertion.md).

There is an exact pointwise inequality. The matrix $H(z)H(w)^{-1}$ is similar to a positive determinant-one Hermitian matrix with eigenvalues $\lambda_i>0$. Hence

$$
\operatorname{tr}_{\rm adj}\bigl(H(z)H(w)^{-1}\bigr)
=\left(\sum_i\lambda_i\right)
\left(\sum_i\lambda_i^{-1}\right)-1
\geq N^2-1.
\tag{8}
$$

For SU(2), writing the eigenvalues as $e^{\ell},e^{-\ell}$ gives $1+2\cosh(2\ell)\geq3$. After a positive integration, this only yields a lower bound proportional to $|z-w|^{-2}$. To obtain a nonzero plateau of order $g^2$ from (7), the actual missing estimate is

$$
\liminf_{r\to\infty}\frac1{g^2r^2}
\left\langle\operatorname{tr}_{\rm adj}
\bigl(H(z)H(w)^{-1}\bigr)\right\rangle_{\nu_g}>0,
\qquad |z-w|=r,
\tag{9}
$$

with control of the relevant volume, spin, regulator, and center-sector limits. An upper moment bound, a one-point trace inequality, or mere divergence of the target-space distance is insufficient for (9).

The free one-point function of (6) is zero in the invertible trivial chart. That statement does not exclude a condensate obtained through zero-mode saturation or a symmetry-breaking infinite-volume limit. It instead prevents identifying that condensate with the ordinary positive expectation of $\operatorname{tr}_{\rm adj}H$.

## What geodesic convexity supplies

For a fixed holomorphic bundle and compatible boundary condition, the negative WZW functional is a normalization of the Donaldson functional. Its geodesic second variation is a nonnegative covariant derivative norm. A precise primary reference is [Hashimoto–Keller, arXiv:1907.05770, Proposition A.1 and Lemma B.3](https://arxiv.org/pdf/1907.05770). This concerns the functional on Hermitian metrics; strictness depends on the absence of parallel endomorphisms and is not a volume-independent lower bound.

The distinction between that convexity and (9) has three concrete parts.

* The physical weight includes the Yang–Mills curvature square. If $\mu(H)=i\Lambda F_H$ denotes the Hermitian curvature in a parallel frame along a metric geodesic, then

    $$
    \frac{d^2}{dt^2}\frac{\|\mu(H_t)\|_2^2}{2g^2}
    =\frac1{g^2}\left(
    \|\nabla_t\mu\|_2^2+
    \langle\mu,\nabla_t^2\mu\rangle\right).
    \tag{10}
    $$

    Convexity of the Donaldson functional does not fix the sign of the second term in (10).

* A positive Hessian estimate, when it yields a valid Brascamp–Lieb type bound, controls fluctuations from above. Equation (9) asks for a lower bound on an unbounded exponential moment, with a specified growth exponent. Those are different estimates.

* In the commuting tangent direction at $H=I$, the quadratic symbol is of the form $a_N|p|^2+b|p|^4/g^2$ with $a_N,b>0$. Its lowest nonzero eigenvalue goes to zero as the region grows. Thus even the exact local Hessian has no positive lower bound in the flat $L^2$ metric independent of volume. The curvature carries two extra derivatives; a small-field screened-curvature calculation does not bound the full nonlinear vertex in (9).

There is also an explicit obstruction to convexity of the full local action, beyond the indefinite term in (10). The complete construction is in [noncompact-convexity.md](noncompact-convexity.md). On a periodic strip, take the genuine pointwise symmetric-space geodesic

$$
H_t(x)=G(nx)^T\begin{pmatrix}e^t&0\\0&e^{-t}\end{pmatrix}G(nx),
\qquad G\in SL(2,\mathbb R),
$$

with

$$
G'G^{-1}=\begin{pmatrix}a&b\\0&-a\end{pmatrix},\qquad
a=\tfrac14\sin(2x),\qquad
b=e^{\cos(2x)/4}\cos x.
$$

Such a smooth periodic $G$ is given explicitly in the linked derivation. Writing $J=H^{-1}\partial_xH$, direct matrix multiplication yields

$$
\frac12\operatorname{tr}(J^2)=4a^2+e^{2t}b^2,
\qquad
\frac12\operatorname{tr}\bigl((\partial_xJ)^2\bigr)
=4(a')^2+e^{2t}\bigl[(b'+2ab)^2-4a'b^2\bigr]
+e^{4t}b^4
$$

before the frequency rescaling. Crucially, the integrated middle coefficient is

$$
C:=\int_0^{2\pi}\bigl[(b'+2ab)^2-4a'b^2\bigr]dx
=-\pi\left[3I_1(1/2)+I_2(1/2)\right]<0,
$$

where $I_j$ are modified Bessel functions. Set $A=\int b^4>0$ and $B=\int b^2>0$. With $S_{\rm YM}=-g^{-2}\int\operatorname{tr}F_{12}^2$ and transverse length $\ell$, the $t$-dependent local action is

$$
\ell\left[
\frac{n^4 A}{2g^2}e^{4t}
+\left(\frac{n^4 C}{2g^2}+\frac{3Nn^2 B}{4\pi}\right)e^{2t}
\right].
\tag{10a}
$$

For any fixed $g$, first choose an integer $n$ making the $e^{2t}$ coefficient negative, and then take $t$ sufficiently negative. Its second derivative is strictly negative. A large-area smooth cutoff gives a plane family with $H=I$ at infinity: the negative bulk Hessian scales with area while the cutoff contribution scales with perimeter. Embedding this SU(2) block in SU($N$) gives the same obstruction for every $N\geq2$.

Thus blanket geodesic log-concavity of this local action cannot supply (9). This result does not exclude a different functional inequality, nor determine the Hessian of omitted global factors in a compact-surface measure.

## Global datum and the physical sector

The coordinate $M$ is ambiguous under a change of holomorphic frame. With a globally smooth plane frame and the boundary normalization at infinity, this can be fixed as in Karabali–Nair, equation (2.4). On a general compact surface or nontrivial bundle, $M$ is patchwise and the fermion kernels transform between patches. The isolated matrix trace in (7) is not invariant under a position-dependent holomorphic frame change; the full contraction, with the bundle kernel, is.

In particular, the local expression (3) contains no specification of the electric center character $k$. The center acts trivially in the adjoint representation and on a local positive Hermitian metric. The center sector is encoded by global gluing or a background center twist. In a Hamiltonian trace, projection uses

$$
Z_k=\frac1N\sum_{j=0}^{N-1}
e^{-2\pi i kj/N}\,
\operatorname{Tr}\!\left(\mathcal C^j e^{-\beta H}\right),
\tag{11}
$$

so a positivity statement for an untwisted local integrand is not automatically a positivity statement after sector projection. Holomorphic bundle moduli, spin structure, Pfaffian orientation and zero-mode saturation must be restored before (7) becomes an identity for the sector in the problem.

Even after such a reconstruction, a plateau gives mass spectral weight in the ground space only under the appropriate spectral limit. Converting it to the ordered small-mass ground-energy slope requires the vacuum selection and differentiability argument already separated in the Hamiltonian work. A local complex-gauge change of variables does not supply that final passage.

## Remaining target

The substantive reduction is to the noncompact moment (9) in the actual annealed measure (3), together with global sector reconstruction. Dropping $S_{\rm YM}$ and identifying the answer with a pure $SL(N,\mathbb C)/SU(N)$ WZW correlator would assume precisely the infrared matching and normalization that remain to be proved. The currently justified local positivity result (8) cannot yield a bulk lower bound by itself.
