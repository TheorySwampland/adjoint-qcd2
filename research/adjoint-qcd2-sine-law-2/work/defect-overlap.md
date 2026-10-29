# Defect covariance and the missing mass overlap

Date: 2026-10-29. The main result is a target-specific obstruction: the SU(2) ultraviolet normal-product algebra cannot be mapped multiplicatively into the proposed infrared vacuum algebra by setting currents to zero. The brief example below also shows why defect covariance alone cannot supply a nonzero reduced matrix element. Neither is a counterexample to the revised gauge-theory proposition.

## SU(2) normal-product obstruction

Use three left and three right adjoint Majoranas and define

$$
O=i\sum_{a=1}^3\psi_L^a\psi_R^a,
\qquad
J_\chi^a=-\frac i2\epsilon^{abc}:\psi_\chi^b\psi_\chi^c:,
\quad\chi=L,R.
$$

All products below are ultraviolet normal products. Anticommuting a right mover past a left mover gives

$$
:O^2:=\sum_{a,b}:\psi_L^a\psi_L^b\psi_R^a\psi_R^b:.
$$

Contracting $\epsilon^{abc}\epsilon^{ade}=\delta^{bd}\delta^{ce}-\delta^{be}\delta^{cd}$ therefore yields the exact identity

$$
\boxed{:O^2:=-2\sum_a:J_L^aJ_R^a:.}
\tag{1}
$$

This is a nonzero current descendant in the ultraviolet operator algebra. It is the component-normalized version of [Delmastro–Gomis, equation (2.64)](https://arxiv.org/html/2211.09036#S2.SS4), where the squared mass polynomial is removed from the list of surviving infrared operators because it contains gauge currents.

In the proposed SU(2) vacuum theory, the normalized mass channel has eigenvalues $-1,+1$, so $D^2=I$. The asserted nonzero mass map would give

$$
\mathcal R(O)=g\kappa_2D,\qquad
\mathcal R(O)^2=g^2\kappa_2^2I\neq0.
\tag{2}
$$

The proposed current-decoupling rule instead assigns zero to the nontrivial infrared projection of the ultraviolet descendant (1), in the source's normal-product convention. Consequently that rule cannot be a unital multiplicative map from ultraviolet normal products into the vacuum algebra. A polynomial quotient obtained by setting currents to zero does not calculate the infrared OPE coefficients, and squaring the mass primary through that quotient cannot prove $\kappa_2\neq0$.

There is no contradiction with a nonzero condensate. A coincident, ultraviolet-subtracted composite differs from taking two separated insertions to long distance and then multiplying their topological limits. Identity mixing, contact subtractions and massive intermediate states distinguish these operations. A valid argument using (1) must supply that composite-operator matching.

## Vacuum compression

Let $P$ be the ground projection and $Q=1-P$. Conserved defect operators commute with $P$, so compression preserves linear defect-covariance identities. If the allowed vacuum mass channel has multiplicity one, this implies $POP=\kappa D$ but permits $\kappa=0$. For a bounded operator, or a suitably smeared field on a common domain,

$$
PO^\dagger OP=(POP)^\dagger(POP)+PO^\dagger QOP.
\tag{3}
$$

The positive second term can exhaust the ultraviolet normalization. Even $O^\dagger O=I$ would not force $POP\neq0$. Likewise, in a multiplicity-one two-point channel the Ward identities fix a tensor structure but do not require an atom at zero in its positive spectral measure. This limitation is compatible with the constraints on infrared phases obtained from preserved fusion and crossing data in [Chang–Lin–Shao–Wang–Yin, §7](https://arxiv.org/html/1802.04445#S7).

## Exact field example

Tensor a unitary vacuum TQFT carrying $D$ and its full defect data with a neutral Majorana field of mass $\mu>0$. In the convention $S_\chi=\frac12\int\bar\chi(\gamma\cdot\partial+\mu)\chi$, choose

$$
\mathcal O=D\otimes\varepsilon_\mu,\qquad
\varepsilon_\mu=:\tfrac12\bar\chi\chi:_\mu,
\qquad
P_{\mathrm{tot}}\mathcal O P_{\mathrm{tot}}=0.
\tag{4}
$$

The last identity follows from normal ordering in the massive vacuum. Defects act only on the TQFT factor, so their fusion, junction and crossing identities with fixed ordinary insertion positions remain exact; $\mathcal O$ carries the same mass-channel multiplet as $D$. The mass channel itself is present in the vacuum theory, while the specified source has zero projection onto it.

For $r=|x|>0$, Wick contraction gives

$$
\langle\varepsilon_\mu(x)\varepsilon_\mu(0)\rangle
=\frac{\mu^2}{4\pi^2}[K_1(\mu r)^2-K_0(\mu r)^2]
\sim\begin{cases}(4\pi^2r^2)^{-1},&r\downarrow0,\\
e^{-2\mu r}/(8\pi r^2),&r\to\infty.
\end{cases}
\tag{5}
$$

The coefficient follows from $S_\mu(x)=\mu[K_0+\gamma\cdot\widehat x K_1]/(2\pi)$ and the fact that a Majorana mass-density contraction is half the Dirac result $-\operatorname{tr}[S_\mu(x)S_\mu(-x)]$. The integral representation of $K_\nu$ gives $K_1(z)>K_0(z)>0$, so (5) is strictly positive, has a nonzero dimension-one ultraviolet normalization, and has no infrared plateau. The genuine fermion-parity-even scalar primary of dimension one in the ultraviolet free-Majorana theory is its energy field; a multiplicity-one $D$ channel therefore also gives a unique leading primary at that dimension in this example.

This construction adds neutral ultraviolet degrees of freedom and uses a massive-vacuum subtraction. It does **not** preserve the specified regulator or its full affine conformal embedding. It only excludes an inference from defect covariance, channel multiplicity, a gap, positivity and leading UV normalization alone. Any successful use of the actual current-primary property needs an additional dynamical statement excluding the loss of its vacuum spectral weight.

## Consequence

The category determines the mass-response ratios conditional on nonzero overlap. To establish the overlap itself requires a positive vacuum matrix element, a quantitative bound on the excited-state term in (3), or an operator factorization with a proven nonzero massive-sector expectation. The SU(2) identity (1) shows concretely why replacing that input by a UV normal-product ring argument fails.
