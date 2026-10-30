# Quantitative witness for a bulk mass overlap

Date: 2026-10-29. The fixed-circle cone argument proves strict mass response but gives no circumference-uniform lower bound. This note records two sharper sufficient criteria: a cutoff-safe trial-state spectral witness, and an infinite-volume standard-form criterion that would avoid estimating a smallest finite-volume density-matrix eigenvalue. Neither criterion is verified for the thermodynamic ground state here.

## A bounded physical-band source in the actual regulator

The bare mass derivative has norm of order $L/a$. A physical-band version avoids that ultraviolet obstruction without replacing the specified Hamiltonian.

Use the exact two-site block, with real adjoint Majoranas $e,o$ and orthogonal coarse covariant shift $S$. The exact derivative is

$$
V=-\frac i2e^T(I+S^T)o.
$$

Let $0\leq f\leq1$ be smooth, equal to one near zero and supported in $[0,1]$, and define the gauge-covariant filter

$$
W_\Lambda=f\!\left(\frac{2I-S-S^T}{4a^2\Lambda^2}\right),
\qquad
A_\Lambda=-\frac{i}{2L}e^TW_\Lambda(I+S^T)W_\Lambda o.
\tag{1}
$$

It is an even gauge-invariant observable. A smooth filter also avoids a discontinuous holonomy dependence when a mode crosses the cutoff. Its role is an auxiliary mass witness; no term is added to the target Hamiltonian.

For $a\Lambda\leq1$, each adjoint holonomy eigenphase has at most $\Lambda L/2+2$ coarse Fourier modes in the filter's support. Indeed, their covariant Laplacian eigenvalues are $a^{-2}\sin^2(aq)$, and $\arcsin(a\Lambda)\leq\pi a\Lambda/2$. The real matrix $W_\Lambda(I+S^T)W_\Lambda$ has norm at most two and rank at most $d(\Lambda L/2+2)$, where $d=N^2-1$. Singular-value decomposition of the Majorana bilinear gives

$$
\boxed{\|A_\Lambda\|\leq B_\Lambda(L):=d\left(\frac\Lambda4+\frac1L\right).}
\tag{2}
$$

This bound retains every electric representation and is uniform in the spatial cutoff and holonomy. A corresponding continuum physical-band observable has the same bound. In the positive current cone, its mass-channel expectation is a nonnegative partial Gram sum. The projected-derivative limit in [current-cone.md](current-cone.md) explains how to recover the full source without dropping an undefined infinite commutator.

## A trial-state ground-projection certificate

Let $H$ be one of the fixed-circle massless operators, let $P$ be its complete ground projection, and suppose quantitative spectral information gives

$$
E_0\geq\ell,\qquad
\operatorname{spec}(H|_{1-P})\subset[b,\infty),\qquad b>\ell.
$$

For a normalized trial vector $\phi$, define

$$
\mu=\langle H\rangle_\phi<b,
\qquad
s_H^2=\|(H-\mu)\phi\|^2.
$$

Then its excited weight $q=\|(1-P)\phi\|^2$ obeys

$$
\boxed{
q\leq q_*:=\min\left\{
\frac{\mu-\ell}{b-\ell},
\frac{s_H^2}{s_H^2+(b-\mu)^2}
\right\}<1.
}
\tag{3}
$$

The first inequality is the spectral energy bound. For the second, apply

$$
q(b-\mu+t)^2\leq\|(H-\mu+t)\phi\|^2=s_H^2+t^2
$$

and minimize over $t\geq0$. This gives a variance certificate without assuming that the trial vector is an eigenvector. The same spectral information gives the useful Temple lower bound $E_0\geq\mu-s_H^2/(b-\mu)$, which can improve $\ell$.

Let $A=A_\Lambda$ or its negative, chosen so $a=\langle A\rangle_\phi\geq0$, and put $B=\|A\|$. The normalized projected vector $v=P\phi/\|P\phi\|$ has overlap $\langle\phi,v\rangle=\sqrt{1-q}$. The exact pure-state trace-distance bound yields

$$
\boxed{\|PAP\|\geq a-2B\sqrt{q_*}.}
\tag{4}
$$

Thus $a>2B\sqrt{q_*}$ proves a nonzero ground-space mass projection. A variance refinement can help when the density observable is sharply concentrated in the trial state. If $s_A^2=\langle(A-a)^2\rangle_\phi$, decomposing $v$ into its component along $\phi$ and an orthogonal unit vector gives

$$
\boxed{\|PAP\|\geq(1-q_*)a-q_*B-2s_A\sqrt{q_*}.}
\tag{5}
$$

Either positive right side is a certificate. Its use for the physical sine-law coefficient still requires the established mass-channel and sector identification; a nonzero arbitrary ground observable is not a substitute for that matching.

## A finite-time version

The trial expectation can be replaced by a spectral correlator that tests whether $A\phi$ reaches the vacuum space. Let

$$
C_\phi(t)=\langle A\phi,e^{-t(H-\ell)}A\phi\rangle,
\qquad C_\phi(0)=\|A\phi\|^2,
\qquad r=e^{-t(b-\ell)}.
$$

Writing $z=\|PA\phi\|^2$, the spectral theorem gives

$$
C_\phi(t)\leq z+r[C_\phi(0)-z],
$$

because the unknown ground factor $e^{-t(E_0-\ell)}$ is at most one. Hence

$$
z\geq z_*:=\max\left\{0,
\frac{C_\phi(t)-rC_\phi(0)}{1-r}\right\}.
$$

The possible excited component of the initial trial vector contributes at most $B\sqrt{q_*}$ to $PA\phi$. Therefore

$$
\boxed{\|PAP\|\geq\sqrt{z_*}-B\sqrt{q_*}.}
\tag{6}
$$

This is a trial-state extension of the two-time ground-correlator test in [mass-response.md](mass-response.md). It cannot mistake an excited-to-ground matrix element for a vacuum-to-vacuum response: the second term explicitly removes that possibility. The physical-band bound (2) makes all terms ultraviolet safe. A positive lower estimate for the finite-time correlator, together with (3), would be sufficient; none has been computed for the full ground problem here.

## What accuracy a bulk certificate needs

Take $\Lambda$ of order $g$, so $B=O_N(g)$, and suppose a trial mass density $a$ is of order $g$. A useful version of (4) needs $q_*$ bounded by a sufficiently small constant independent of $L$. If the only spectral information is a gap of order $g$, the energy route in (3) needs a **total** trial energy error of order $g$, not merely a bounded error of order $g^2$ per unit length. The latter produces $q_*=O(gL)$ and gives no information at large circumference. Similarly a variance of order $g^3L$ does not yield a small ground-projection error by itself.

This quantifies why the regularized boundary-state optimum, despite its nonzero mass density and finite variational energy, is not yet a proof of nonvanishing. It has not been shown to lie within a surface-sized energy error of the true ground.

Concavity alone does not repair this. For a sector ground energy $e(m)$, the positive-mass energy drop satisfies

$$
\frac{e(0)-e(m)}m\geq-e'(0^+).
$$

A variational lower bound on the finite-$m$ drop therefore has the wrong direction for bounding the zero-mass response from below. If an independent curvature bound $|e''(m)|\leq B_2$ is available on the selected branch, a trial intercept error $\varepsilon$ and a trial slope $a$ instead give

$$
-e'(0^+)\geq a-\frac\varepsilon m-\frac{B_2m}{2}
$$

for each admissible $m$. Choosing $m=\sqrt{2\varepsilon/B_2}$ when it lies in the controlled interval gives $-e'(0^+)\geq a-\sqrt{2B_2\varepsilon}$. For the full continuum bilinear, a useful curvature estimate must cancel the common ultraviolet susceptibility term before application. Positive Euclidean weights and ground-energy concavity do not supply that estimate automatically.

## Infinite-volume standard-form alternative

There is a qualitatively different sufficient condition that would avoid a circumference-uniform smallest eigenvalue of $X_L$.

Suppose the thermodynamic current vacuum is represented in the standard form of a chiral von Neumann algebra $\mathfrak A$, with cyclic and separating vector $\Omega$, modular conjugation $J$ and modular operator $\Delta$. Assume, in addition, that the **physical** right chiral field is the modular commutant partner of the left chiral field, with the mass-channel phase fixed as in the finite-circle Hilbert–Schmidt construction. For a nonzero bounded smeared chiral CAR operator $A\in\mathfrak A$,

$$
\boxed{
\langle\Omega,AJAJ\Omega\rangle
=\|\Delta^{1/4}A\Omega\|^2>0.
}
\tag{7}
$$

Indeed, Tomita's identity $JA\Omega=\Delta^{1/2}A^*\Omega$ equivalently gives $A^*\Omega=J\Delta^{1/2}A\Omega$. Inserting it into $\langle A^*\Omega,JA\Omega\rangle$ proves (7). Separatingness makes $A\Omega\ne0$, and $\Delta$ has no kernel. This is the standard-form version of the finite-circle sum of squares, not a finite-dimensional eigenvalue estimate.

If the state is also translation invariant, positivity of this smeared left-right pairing makes its two-point kernel a positive-type distribution. It therefore defines a nonnegative matrix-valued momentum measure. One strict smeared value implies that this measure is nonzero. If its total mass is finite and equals the mass-bilinear coincidence limit, the condensate is strictly positive. A single positive physical band already suffices, since the remaining measure cannot cancel it.

The missing identifications in this criterion are substantial. The left/right chiral decomposition is an internal split of equal-time degrees of freedom, not a geometric wedge split. Reeh–Schlieder or the split property for local gauge-invariant observable algebras does not automatically identify the physical right mover with $J\mathfrak A J$. Moreover an individual chiral adjoint fermion is gauge charged and does not act within the Gauss-invariant Hilbert space; the mass bilinear does. One must construct the appropriate field extension or an equivalent gauge-covariant standard form and prove separatingness there. The usual local-algebra modular framework, reviewed in [Witten, arXiv:1803.04993v6](https://arxiv.org/abs/1803.04993), does not supply these chiral and gauge-specific hypotheses.

Neither strict positivity at every finite circumference nor positivity preservation under the thermodynamic limit establishes the hypotheses of (7). This is an alternative proof target. It preserves the possibility that a genuine infinite-volume standard-form argument could prove nonvanishing without first deriving a numerical bound uniform in $L$.
