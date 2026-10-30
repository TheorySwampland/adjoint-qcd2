# Smooth CAR extraction from a punctured source

Date: 2026-10-30. Status: a normalized, normal matter extraction preserves a long source core exactly and produces an ordinary-spin CAR output. A local stress moment gives its free-energy criterion. This construction imposes no Gauss constraint and supplies no source electric estimate; physical charged reclosure remains open.

## The exact matter channel

Let $\pi_{\mathrm s}$ be the locally normal graded source of general-cup.md. Choose smooth real functions $\chi,\eta$ on an ordinary target circle with

$$
\chi^2+\eta^2=1,
\tag{1}
$$

such that $\chi=1$ on the retained core and $\chi=0$ near the source puncture. Both changes take place in fixed smooth collars. Put $\eta=1$ near the puncture and choose the profiles smoothly, for example $\chi=\cos\theta$, $\eta=\sin\theta$. Tensor the source with an independent ordinary fermion vacuum. In the graded tensor convention set

$$
\Psi_{\mathrm o}(f)
=\pi_{\mathrm s}(\psi(\chi f))\otimes I
+\Gamma_{\mathrm s}\otimes\psi_{\mathrm v}(\eta f).
\tag{2}
$$

The source term is defined because its smearing vanishes near the puncture. The grading makes the two terms anticommute. Equation (1) gives precisely the target CAR, including the ordinary target spin transition. Thus (2) defines a unital CAR representation, and composition with the independent vacuum state gives a unital completely positive map into the source algebra. Its dual is a trace-preserving matter channel wherever normality is established. On every field polynomial supported where $\chi=1$, it is exactly the original source representation. Exterior correlations within that core are retained.

## Normality of the output

The support of $\chi$ lies in one proper interval $I$ avoiding the puncture. Local normality realizes $\pi_{\mathrm s}|_{\mathcal F(I)}$ as a subrepresentation of an amplification of the ordinary vacuum representation of this local factor. This is a representation statement; it supplies no energy bound on the amplification vector.

On the two ordinary vacuum copies, complete the row $(\chi,\eta)$ to the smooth orthogonal multiplication matrix

$$
O(x)=\begin{pmatrix}\chi(x)&\eta(x)\\-\eta(x)&\chi(x)\end{pmatrix}.
\tag{3}
$$

Its off-diagonal part relative to the free circle polarization is Hilbert–Schmidt. Indeed the Fourier coefficients are rapidly decreasing, and the squared commutator norm is bounded by a constant times $\sum_n|n|\|\widehat O(n)\|^2$. Hence (3) has an ordinary Fock implementation. The first output copy gives a normal representation of the full target CAR weak closure. Restricting to the source subrepresentation preserves normality. For graded representations the same argument uses the graded amplification and its parity implementer.

Therefore every normal source density gives a normal ordinary-circle output density through (2). The source itself has not been extended across its puncture: only its smoothly extracted matter has been represented on the output circle.

## The free-energy criterion

Assume the source density is parity even and has a finite local stress-form moment for the nonnegative smearing $\chi^2$. The independent vacuum has zero odd one-point functions. Consequently the cross-copy terms in the point-split kinetic expectation vanish. The diagonal singularity is unchanged, because

$$
\chi(x)\chi(y)+\eta(x)\eta(y)
=1-\frac12\left[(\chi(x)-\chi(y))^2+(\eta(x)-\eta(y))^2\right].
\tag{4}
$$

It differs from one quadratically at coincidence. One spatial derivative therefore leaves a finite local scalar defect. With the physical cylinder stress convention and a fixed choice of vacuum spin, there is a finite constant such that

$$
\left|\omega_{\mathrm o}(H_{\mathrm{free}})
-\omega_{\mathrm s}(T(\chi^2))
-\omega_{\mathrm v}(T(\eta^2))\right|
\leq C_N\int\bigl(|\chi'|^2+|\eta'|^2\bigr).
\tag{5}
$$

One can prove (5) first with finite point-splitting and spectral truncations, use (4) to remove the common vacuum singularity, then close the positive shifted stress forms. In particular the source need only have the displayed local form moment; it need not have an ordinary-spin global free Hamiltonian. Two collars of width $\ell$ give a scalar cost $C_N/\ell$. The fixed auxiliary vacuum contributes its finite Casimir term. The same argument applies separately to both chiralities.

The local stress operator and its lower bound are established in [punctured-stress.md](punctured-stress.md). For a cup output its stress moment equals the input moment exactly. The stronger [current induction](current-cup-induction.md) also supplies a positive-energy source current stress operator. These facts make (5) a usable matter estimate whenever the retained local stress moment of the input is controlled.

A global first energy bound of order $L$ does not alone make a specified fixed collar cost bounded uniformly in $L$: energy may concentrate there. Translation averaging before applying the covariant cup, or a separate uniform local moment estimate, supplies the needed collar control. No state-dependent normalization is used.

## The physical reclosure requirement

Equations (2)–(5) do not construct a physical gauge output. The copied vacuum field is not an independent gauge singlet at each endpoint, and its insertion changes the local current. A physical construction must retain the resulting genuine source representations, their compact Casimir moments, the mean-electric integration constants and the source complement until its renormalized lower bound has been used.

A sufficient continuation therefore consists of the actual source gauge bundle realizing the calibrated winding cocycle, a closed renormalized current/electric form in the inherited scalar convention, and collar estimates for its electric derivative and genuine endpoint charges. After these are proved, the established physical-local absorption machinery can be applied to the normal matter extraction. Finite current branching, local normality and the free stress estimate do not supply those electric estimates by themselves.

This batch closes the punctured matter normality step and states its finite-free-energy condition. It leaves physical SU(4) charged reclosure unresolved.
