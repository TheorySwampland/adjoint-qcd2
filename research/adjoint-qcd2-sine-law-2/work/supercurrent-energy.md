# Supercurrent square and the energy subtraction

Date: 2026-10-29. Status: the arbitrary-coefficient equal-time supercurrent algebra produces a quadratic energy expression and a sign-insensitive upper bound on the mass expectation. It does not produce a lower bound for the mass Gram at zero mass. A common ultraviolet scalar and the supercharge domain prevent treating the square as a positive ground-relative form without additional construction. The separate bounded local-cubic extension to all scalar positive tangent sequences is proved in [local-cubic-trial.md](local-cubic-trial.md).

## The arbitrary coefficient

Use the conventions of [Klebanov–Pufu–Søgaard–Witten, equations (2.11), (2.24), (2.34), and Appendix B](https://arxiv.org/html/2507.17138v2#S2.SS3). Their equal-time anticommutators include the gauge-invariant Wilson-line contact term. The field-strength term must therefore remain in the charge. Write

$$
Q_-(\alpha)=\frac1{\sqrt2}\int
\left(\frac13\operatorname{tr}\psi_-^3
+\alpha\operatorname{tr}(F\psi_+)\right)dx,
$$

with the parity-related expression for $Q_+(\alpha)$. Set

$$
\alpha_*^2=\frac{N}{4\pi g^2},\qquad
m_*=g\sqrt{\frac{N}{2\pi}},\qquad t=\alpha/\alpha_*.
$$

The conservation equation fixes $\alpha=\alpha_*$ and $m=m_*$. Equal-time multiplication of the two charge components can nevertheless be performed at arbitrary real $\alpha$ before imposing conservation. The following calculation concerns that algebra; conservation at $m=0$ is not assumed.

Define the canonical kinetic, electric and integrated mass expressions by

$$
H_F=\frac i{\sqrt2}\int\operatorname{tr}
(\psi_+D_1\psi_+-\psi_-D_1\psi_-)\,dx,
\quad
H_E=\frac1{g^2}\int\operatorname{tr}F^2\,dx,
\quad
V=i\sqrt2\int\operatorname{tr}(\psi_+\psi_-)\,dx.
$$

Expanding the charge squares, the cubic-cubic part supplies $H_F$, the field-strength-fermion part supplies $t^2H_E$, and their anomalous cross term supplies $tm_*V$. Hence in a mutually compatible composite-operator convention,

$$
\boxed{\quad
\frac{8\pi}{N\sqrt2}
\left(\{Q_-(\alpha),Q_-(\alpha)\}
+\{Q_+(\alpha),Q_+(\alpha)\}\right)
=H_F+t^2H_E+tm_*V+c_tI.
\quad}
\tag{1}
$$

The scalar $c_t$ records the vacuum convention when the expressions are compared with this unit's constructed Hamiltonian. On a periodic circle the integrated derivative central term vanishes; finite Casimir conventions and ultraviolet vacuum subtractions still have to agree. Equation (1) includes the covariant kinetic operator and electric flux. No root, rotor or Gauss-law term has been omitted.

At $t=1$, the nonscalar part is the Hamiltonian at the supersymmetric mass. Varying $t$ changes both the electric coefficient and the mass: formally it follows the ray $(g',m')=(|t|g,tm_*)$ with fixed supersymmetric mass-to-coupling ratio. It does not vary the physical mass at fixed coupling. Expressing (1) relative to $H(m,g)$ instead leaves

$$
H(m,g)+(t^2-1)H_E+(tm_*-m)V+c_tI.
\tag{2}
$$

## What optimization can imply

Even if all charge domains and scalars were already controlled, positivity of their squares would give an upper constraint on the magnitude of the response. Keep the same cutoff and reference scale for every $t$, so that all scalar terms in the square are polynomial of degree at most two. For a fixed state, collect the expectation of (1) as

$$
A+tB+t^2C\geq0\qquad(t\in\mathbb R).
$$

With $A,C\geq0$, minimizing the polynomial gives $B^2\leq4AC$. When no linear scalar is present, $B=m_*\langle V\rangle$. In particular

$$
m_*^2|\langle V\rangle|^2\leq4AC.
\tag{3}
$$

The case $\langle V\rangle=0$ satisfies every such inequality. Neither optimizing $t$ nor adding the two chiral inequalities excludes it. The formal consequence $A+C\geq m_*|\langle V\rangle|$ has the same direction. It cannot be rearranged into a positive lower bound for the neutral mass Gram.

Replacing the right side of (1) by $H-E_0$ is not legitimate: the ground energy is not a free scalar that can be subtracted from a positive square. A zero ground value would require an actual annihilation condition for the supercharge. The arbitrary-coefficient current is not conserved at zero mass, and the massless ground has not been shown to satisfy that condition.

## The massless ultraviolet domain

There is a further obstruction before applying even (3) to the actual massless ground. In the continuum construction used here, the raw nonzero-mode electric square contains the universal positive vacuum scalar

$$
C_{E,\Lambda}(L,g)
=c_Ng^2L\log(\Lambda/g)+O(g^2L),\qquad c_N>0.
\tag{4}
$$

The Hamiltonian's local electric form subtracts this scalar. The same raw electric contraction enters the square of the integrated field-strength-fermion component in (1). On the massless current ground, the covariant free first moment is finite and the physical-band mass expectation has a finite limit. Thus the mixed term cannot cancel an $\alpha^2 C_{E,\Lambda}$ contribution for a fixed nonzero $\alpha$ on that vector.

Consequently a construction retaining the raw positive charge norm does not give a finite norm for this charge on the massless ground merely from the known energy-form bounds. Conversely, replacing its raw electric contraction by the subtracted expression removes a positive divergent scalar from a square; positivity of that renormalized expression no longer follows from the Hilbert-space norm. The existing positive massless Hamiltonian construction does not supply this additional closed-supercharge theorem.

This does not dispute the conserved supercharge at the nonzero supersymmetric mass. Its operator domain and vacuum convention must be matched there. It explains why a formal supersymmetric normalization at that different mass cannot be evaluated on the massless ground and then used as a finite ground-relative inequality. All scalars in (4) are common to the center sectors, but that cancellation property does not preserve positivity of an absolute square.

The algebraic route therefore supplies no new nonvanishing estimate. A useful further result would need either a finite closed composite charge whose domain contains the massless tangent class with its scalar fixed, or another estimate with the opposite direction from (3). The bounded local cubic avoids this domain problem and yields the tangent transport theorem in local-cubic-trial.md, while still allowing its mass Gram to vanish.
