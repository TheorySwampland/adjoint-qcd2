# Second Griffiths inequality and the mass cone

Date: 2026-10-29. Status: a concrete obstruction to obtaining coupling monotonicity from the established current cone alone. The natural doubled Hilbert–Schmidt cone does not make mass differences positive. An exact quadratic Clifford example has a completely positive semigroup and a unique faithful positive ground, yet its total mass-channel expectation decreases over part of the current-coupling range. This is not a counterexample to the specified gauge Hamiltonian: its additional color, current-mode and Gauss constraints are not imposed in the example. No QCD coupling or volume monotonicity is claimed.

## The extra hypothesis in the second inequality

The relevant primary source is [Miyao, *Quantum Griffiths inequalities*, arXiv:1507.05355, §2.2–3](https://arxiv.org/html/1507.05355#S2.SS2). The earlier [arXiv:1504.06676](https://arxiv.org/abs/1504.06676) was withdrawn after being merged into that paper; it is not an independent theorem covering this model.

For $H_{\mathrm{ext}}=H\otimes I+I\otimes H$, one sufficient version requires a unitary identification $\mathscr U$ and a self-dual cone $\mathfrak P_{\mathrm{ext}}$ such that the transformed doubled semigroup preserves the cone and both

$$
\mathscr U^*(A\otimes I-I\otimes A)\mathscr U,
\qquad
\mathscr U^*(B\otimes I-I\otimes B)\mathscr U
\tag{1}
$$

preserve it. With the source's trace or ground-state hypotheses, its Theorem 2.12, Theorem 2.13 and Corollary 2.14 then give nonnegative connected time-ordered and Duhamel correlations. The single-copy positivity used in [current-cone.md](current-cone.md) does not establish (1).

For a bounded source $B$ entering as $H_\lambda=H-\lambda B$, finite-temperature differentiation gives

$$
\partial_\lambda\langle A\rangle_{\beta,\lambda}
=\beta\big[(A,B)_{\beta,\lambda}
-\langle A\rangle_{\beta,\lambda}\langle B\rangle_{\beta,\lambda}\big].
\tag{2}
$$

Thus the second inequality would imply a coupling monotonicity only after the actual derivative of the Hamiltonian and its doubled-cone sign have been identified. An equal-time connected inequality alone is insufficient for (2).

## Failure of the canonical doubled mass cone

The finite physical-band mass map in [tangent-cone.md](tangent-cone.md) is completely positive after its fixed overall sign is removed. Its Kraus fields are paired by conjugation. The CAR imply

$$
\Phi_Q^*(I)=c_QI,\qquad c_Q>0,
\tag{3}
$$

fiberwise at fixed holonomy, with the finite band scalar retained. The Clifford grading automorphism preserves the trace. Consequently $c_Q^{-1}\Phi_Q$ preserves the trace on trace-class operators.

On the natural regrouping
$\mathcal S_2(\mathcal V)\otimes\mathcal S_2(\mathcal V)
\cong\mathcal S_2(\mathcal V\otimes\mathcal V)$, consider

$$
\Delta\Phi_Q=\Phi_Q\otimes\mathrm{id}
-\mathrm{id}\otimes\Phi_Q.
\tag{4}
$$

For every positive finite-rank input $R$, (3) gives $\operatorname{Tr}\Delta\Phi_Q(R)=0$. If (4) preserved the positive-operator cone, its output would have to be zero on every such $R$. It would therefore be the zero map. Except for a scalar multiple of the identity channel, (4) is nonzero, so it is not positive on this cone.

This argument compares the two fibers at the same regular holonomy. A nonzero trace-zero self-adjoint output has a strictly negative finite-vector expectation. For a smooth physical band that negative expectation persists for nearby pairs of holonomies, so the obstruction is not confined to the measure-zero diagonal of the doubled gauge-coordinate space. Finite-grade Cartan-neutral inputs already detect the nontrivial action of a band containing fermion transitions between grades.

A copy rotation that acts only as an inner conjugation $R\mapsto WRW^*$ of this regrouped operator algebra cannot repair (4): it preserves both the cone and the trace. In particular, a simultaneous fermion-copy rotation on the left and contragredient right factors is only such a conjugation. A different Ginibre identification could in principle work, but its transformed current Hamiltonian and its anticommutator terms would need a new sign proof. They are not determined by complete positivity of $\Phi_Q$.

This is an obstruction to the natural proposed construction, not a proof that every possible doubled cone fails for QCD.

## Exact total-mass counterexample within the quadratic cone class

Use the irreducible complex Clifford algebra with three normalized Hermitian Majoranas $\gamma_i=\sigma_i$, so $\{\gamma_i,\gamma_j\}=2\delta_{ij}I$. On $\mathcal S_2(\mathbb C^2)$ define

$$
h=2I+\sigma_x+\sigma_z>0,\qquad J=\sigma_z,
$$

$$
H_\lambda X=\{h,X\}+\frac\lambda2[J,[J,X]],
\qquad
\mathcal M X=\sum_{i=x,y,z}\sigma_iX\sigma_i,
\qquad \lambda>0.
\tag{5}
$$

Both $h-2I$ and $J$ are quadratic Clifford operators: each Pauli matrix is, up to a fixed sign, $i\gamma_j\gamma_k$. The mass map $\mathcal M$ is the sum over **all** three Majoranas, not a selected sign-changing component.

The semigroup generated by the anticommutator is the positive congruence $X\mapsto e^{-th}Xe^{-th}$. The double-commutator semigroup is a Gaussian average of unitary conjugations by $e^{iuJ}$. Their Trotter product is completely positive. Also $J^2=I$, so the current term is exactly

$$
\frac\lambda2[J,[J,\cdot]]
=\lambda(\mathrm{id}-\operatorname{Ad}J).
\tag{6}
$$

There is no omitted coupling-dependent anticommutator in this example.

After dropping the scalar $4I$ and dividing by two, the invariant span of $I,\sigma_x,\sigma_z$ has matrix

$$
\begin{pmatrix}
0&1&1\\
1&\lambda&0\\
1&0&0
\end{pmatrix},
\tag{7}
$$

while $\sigma_y$ has eigenvalue $\lambda$. Its least eigenvalue is $-t$, where $1<t<\sqrt2$ is the unique solution of

$$
t=\frac1{\lambda+t}+\frac1t,
\qquad
\lambda=\frac{t(2-t^2)}{t^2-1}.
\tag{8}
$$

The corresponding unique ground operator is proportional to

$$
X_\lambda=I-\frac{\sigma_x}{\lambda+t}-\frac{\sigma_z}{t}.
\tag{9}
$$

Put $R^2=(\lambda+t)^{-2}+t^{-2}=t^2-2+2/t^2$. For every finite $\lambda>0$,

$$
R^2-1=\frac{(t^2-1)(t^2-2)}{t^2}<0.
$$

Thus (9) is strictly positive and faithful. The ground is simple because the negative eigenvalue in (7) is simple and lies below the remaining eigenvalue $\lambda$.

Using $\mathcal M I=3I$ and $\mathcal M\sigma_i=-\sigma_i$, its normalized mass expectation is

$$
\nu(\lambda)=
\frac{\langle X_\lambda,\mathcal M X_\lambda\rangle}
{\|X_\lambda\|_2^2}
=\frac{3-R^2}{1+R^2}.
\tag{10}
$$

This function is not monotone increasing. For example,

$$
\nu\!\left(\sqrt{\frac32}\right)=\frac{13}{11},
\qquad
\nu\!\left(\frac{3\sqrt5}{2}\right)=\frac{43}{37}
<\frac{13}{11}.
\tag{11}
$$

More precisely, differentiating (8)–(10) shows that $\nu'(\lambda)$ has the sign of $t^4-2$. It is strictly negative for $\lambda>2^{3/4}$.

## The failure is a Duhamel sign

Because of (6), the relevant perturbing positive map is $B=\operatorname{Ad}J$; its identity term does not enter a connected correlation. For the simple ground $x_\lambda=X_\lambda/\|X_\lambda\|_2$, ordinary finite-dimensional perturbation theory gives

$$
\nu'(\lambda)=2\operatorname{Re}\int_0^\infty
\left[
\langle x_\lambda,\mathcal M e^{-u(H_\lambda-E_\lambda)}B x_\lambda\rangle
-\langle\mathcal M\rangle\langle B\rangle
\right]du.
\tag{12}
$$

Thus two completely positive observables, $\mathcal M$ and $B$, have a negative integrated connected correlation in the range just identified. The obstruction is not cured by the ground's faithfulness.

It is even possible for the equal-time connected correlation to have the other sign. Normalize the coefficients of $I,\sigma_x,\sigma_z$ in (9), and denote their squared magnitudes by $u,x,z$, with $u+x+z=1$. A direct Pauli calculation gives

$$
\langle\mathcal M B\rangle
-\langle\mathcal M\rangle\langle B\rangle
=8ux>0.
\tag{13}
$$

Nevertheless (12) is negative for $\lambda>2^{3/4}$. Therefore at least one positive-time connected correlation has negative real part. The extended-semigroup and observable conditions of the second Griffiths theorem cannot all hold for this pair in this example.

No finite lattice Hamiltonian was diagonalized numerically here. Equations (7)–(13) are exact Clifford identities. They refute a deduction from the generic quadratic CP-cone structure, not the actual SU(N) current model: the example does not impose its color invariance, full affine mode coefficients, gauge rotor, or Gauss projection.

## The color-complete SU(2) electric identity

Color completion does give an exact Fierz identity, but not a ferromagnetic interaction between local mass densities. At two finite CAR cells, use $\{F_\chi^a,F_\chi^b\}=\delta^{ab}$ and $J_\chi^a=-(i/2)\epsilon^{abc}F_\chi^bF_\chi^c$. After transporting the right color frame to the left, put $M_{xy}=i\sum_aF_L^a(x)F_R^a(y)$. Direct Clifford multiplication gives

$$
J_L(x)\cdot J_R(y)=\frac38I-\frac12M_{xy}^2.
\tag{14}
$$

The common scalar is removed in the continuum normal product. The remaining square is **bilocal**; it is not $O_m(x)O_m(y)$ for the local mass $O_m(x)=iF_L(x)\cdot F_R(x)$.

Two exact facts obstruct that replacement. First, the mean-zero circle Coulomb kernel

$$
G_P(r)=\frac L{12}-\frac r2+\frac{r^2}{2L},\qquad 0\leq r\leq L,
\tag{15}
$$

changes pointwise sign, although its quadratic form on zero-mean densities is nonnegative. Thus the bilocal-square coefficients obtained from (14) do not have one ferromagnetic sign. A positive Dirichlet kernel differs by endpoint and mean terms that cannot be discarded from the full gauge reconstruction.

Second, the independent algebraic reflection $F_R^a(x)\mapsto-F_R^a(x)$ for every color at one cell leaves its vector charge $Q(x)=J_L(x)+J_R(x)$ invariant, but sends $O_m(x)$ to $-O_m(x)$. Hence the complete electric interaction $\sum_{x,y}G_{xy}Q(x)\cdot Q(y)$ cannot equal a nontrivial intercell sum $-\sum_{x\neq y}K_{xy}O_m(x)O_m(y)$ plus even on-site functions: independent cell reflections forbid every such pair coefficient. The bilocal squares in (14) are invariant and avoid this contradiction.

This finite-CAR statement does not assert a finite-energy sharp chiral-flip symmetry of the continuum kinetic form. The kinetic term breaks that local reflection freedom. Any useful color-specific Ginibre construction must therefore treat kinetic and electric terms jointly, with their actual covariant kernels; the attractive-looking Fierz square alone is insufficient.

## Consequence for the research target

For a fixed bounded mass-band source added linearly as $H-m\mathcal M_Q$, monotonicity of $\langle\mathcal M_Q\rangle$ in its **own** source follows from nonnegative self-susceptibility, or equivalently concavity of the ground energy. That statement supplies no positive value at zero source.

Varying $g$ changes the complete electric form, including its anticommutators and rotor, rather than merely adding a positive mass map. Varying $L$ changes the kinetic and current coefficients together. Neither operation has acquired a second-Griffiths sign here. Even monotonicity of an integrated mass overlap $\nu(L)$ would not imply a positive lower bound on $\nu(L)/L$.

The remaining possible route is a QCD-specific doubled identification for selected local mass observables and the full covariant current form, with its positive-time sign checked after all anticommutator and gauge terms are included. The natural doubled cone fails, and complete positivity alone cannot replace that construction. No bulk nonvanishing theorem or sine profile follows from the present analysis.
