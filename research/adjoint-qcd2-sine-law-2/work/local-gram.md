# Local conditional control of the mass Gram form

Date: 2026-10-29. Status: conditional local theorems and an exact obstruction to a finite-energy compactness shortcut. A uniform conditional-density or modular-energy bound gives a positive physical-width Gram bound. A local completely positive refresh lemma retains the exterior evolution; its direct Gram version needs only a uniform Hilbert–Schmidt return norm, not a conditional operator-order bound. The existing current estimates do not yet supply the full refresh and return-norm hypotheses. No positive bulk mass coefficient is established.

## The local quantity

Let $X\geq0$ be Hilbert–Schmidt with $\operatorname{Tr}X^2=1$, and put $\rho=X^2$. For a bounded chiral operator $A$, the reflection Gram form is

$$
G_X(A)=\operatorname{Tr}(XAXA^\dagger)
=\|X^{1/2}AX^{1/2}\|_2^2.
\tag{1}
$$

The current ground in [mass-matrix.md](mass-matrix.md) has precisely this form, with the holonomy integral included in the trace. Its finite-circle faithfulness makes (1) positive for nonzero $A$, but gives no uniform lower bound.

For a physical wavepacket of support length $\ell$, current-barrier.md proves that its Gram form is at most $\ell$ times the corresponding mass Gram density. Thus a lower bound independent of $L$ at $\ell\asymp g^{-1}$ would supply a positive finite-circle density. Relating that density to the minimizing tangent ground class remains a further step.

## Conditional density dominates the Gram form

Suppose a selected finite CAR algebra is a full matrix factor $\mathscr B(\mathbb C^d)$ on a chiral tensor decomposition $\mathbb C^d\otimes\mathcal E$. An additional smooth mode may be included to make the finite Clifford rank even. Let

$$
\rho_{\mathcal E}=\operatorname{Tr}_{\mathbb C^d}\rho.
$$

The genuinely conditional hypothesis is

$$
\rho\geq\varepsilon\frac{I_d}{d}\otimes\rho_{\mathcal E},
\qquad \varepsilon>0.
\tag{2}
$$

Operator monotonicity of the square root gives

$$
X\geq B:=\sqrt{\frac\varepsilon d}\,I_d\otimes\sqrt{\rho_{\mathcal E}}.
$$

If $X=B+C$ with $B,C\geq0$, then for every $A$ the expansion of $G_X(A)$ has the four terms $G_B(A)$, $G_C(A)$, $\operatorname{Tr}(CABA^\dagger)$ and $\operatorname{Tr}(BACA^\dagger)$, all nonnegative. Therefore, for a local matrix $A$,

$$
\boxed{\quad
G_X(A\otimes I)\geq\frac\varepsilon d\operatorname{Tr}(AA^\dagger).
\quad}
\tag{3}
$$

The dimension and the constant are local; the environment can be arbitrarily large. The same proof applies fiberwise to an unnormalized $X(h)$ and then integrates. It is enough for (2) to hold on a holonomy set carrying probability at least $p>0$, with a uniform $\varepsilon$; the right side of (3) then acquires a factor $p$.

A checkable sufficient version of (2) is a local modular Harnack inequality

$$
U\rho U^\dagger\leq C\rho
\quad\text{for every unitary }U\in\mathscr B(\mathbb C^d).
\tag{4}
$$

Haar averaging over the finite unitary group gives $(I_d/d)\otimes\rho_{\mathcal E}\leq C\rho$, so $\varepsilon=C^{-1}$. Equivalently, (4) bounds the imaginary modular transport $\rho^{-1/2}U\rho^{1/2}$ in operator norm. A bound on the physical commutator $[H_0,U]$ is a different statement.

## A weaker entropy criterion for a Majorana unitary

For a normalized real Majorana wavepacket, rescale its bounded operator to a self-adjoint unitary $U$. Set $\sigma=U\rho U^\dagger$. Then

$$
G_X(U)=\operatorname{Tr}(\sqrt\rho\sqrt\sigma).
$$

The following elementary entropy bound is useful:

$$
\boxed{\quad
G_X(U)\geq\exp\left[-\frac12D(\rho\|U\rho U^\dagger)\right].
\quad}
\tag{5}
$$

To prove it, diagonalize $\rho$ and $\sigma$ with eigenvalues $p_i,q_j$ and change-of-basis matrix $u_{ij}$. The probability arrays $P_{ij}=p_i|u_{ij}|^2$ and $Q_{ij}=q_j|u_{ij}|^2$ satisfy

$$
\sum_{ij}P_{ij}\log(P_{ij}/Q_{ij})=D(\rho\|\sigma),
\qquad
\sum_{ij}\sqrt{P_{ij}Q_{ij}}=\operatorname{Tr}\sqrt\rho\sqrt\sigma.
$$

Jensen's inequality applied to $e^{-x/2}$ proves (5); the usual monotone approximation covers infinite-dimensional trace-class densities whenever the relative entropy is finite. The same argument incorporates the holonomy variable as part of the probability space.

Writing $K_{\mathrm{mod}}=-\log\rho$, the entropy on the right is

$$
D(\rho\|U\rho U^\dagger)
=\operatorname{Tr}\rho\bigl(UK_{\mathrm{mod}}U^\dagger-K_{\mathrm{mod}}\bigr).
\tag{6}
$$

Thus a uniform **expected modular-energy cost** of this local flip is sufficient; a full operator-order Harnack estimate is unnecessary. This is weaker than (4), but it still concerns $-\log X^2$, not the physical current Hamiltonian. The present free, electric and bounded-commutator estimates do not bound (6).

For a finite family of color wavepackets, an average bound on the corresponding relative entropies also suffices for the averaged Gram form, by another application of Jensen. The fixed Majorana normalization multiplies (5) by its fixed squared norm when the original field has square $I/2$ rather than $I$.

## A local refresh lemma with the exterior retained

Here is an operator mechanism that yields a dimension-independent exterior comparison. It is stated separately so that the missing dynamical assumption is explicit.

Let $\mathcal K_{\mathrm{out}}$ be a self-adjoint operator on $\mathcal S_2(\mathcal E)$ with a completely positive semigroup and a positive ground vector. On $\mathcal S_2(\mathbb C^d\otimes\mathcal E)$ suppose

$$
H=\mathcal K_{\mathrm{out}}+\{h_B,\cdot\}
-\kappa\mathcal R_B-\Phi,
\qquad
\mathcal R_B(X)=\frac{I_d}{d}\otimes\operatorname{Tr}_B X,
\tag{7}
$$

where $h_B$ acts only on the finite local factor, $\|h_B\|\leq C_h$, $\kappa>0$, and $\Phi$ is a bounded self-adjoint completely positive map. The latter may have joint local/environment Kraus operators. Let $X\geq0$ be a normalized ground vector, and assume its partial trace $Y=\operatorname{Tr}_B X$ satisfies the conditional jump bound

$$
\operatorname{Tr}_B\Phi(X)\leq C_1Y.
\tag{8}
$$

For local Kraus operators this follows from $\sum_\nu A_\nu^\dagger A_\nu\leq C_1I_B$. A nontrivial joint example is $A_\nu=B_\nu\otimes U_\nu$, where $U_\nu YU_\nu^\dagger=Y$; then $C_1=\sum_\nu\|B_\nu\|^2$ suffices. Equation (8) is the conditional input to the operator Harnack inequality below. The subsequent direct Gram argument removes this order assumption.

Put $K=\mathcal K_{\mathrm{out}}+\{h_B,\cdot\}$ and let $E$ be the ground energy of $H$. A positive product ground vector of $K$ has refresh expectation $1/d$ and nonnegative $\Phi$ expectation. The variational principle gives $E\leq\inf\operatorname{spec}K-\kappa/d$. Thus $(K-E)^{-1}$ exists and is cone preserving. The ground equation yields

$$
X\geq\kappa(K-E)^{-1}\mathcal R_BX
\geq\frac{\kappa I_d}{d}\otimes
(\mathcal K_{\mathrm{out}}+2C_h-E)^{-1}Y.
\tag{9}
$$

The second inequality follows from the Laplace representation and $e^{-2th_B}\geq e^{-2tC_h}I_d$. It keeps the exterior evolution instead of replacing its extensive energy by a scalar bound.

Take the partial trace of the ground equation. The inequality $-C_hY\leq\operatorname{Tr}_B(h_BX)\leq C_hY$ and (8) give

$$
(\mathcal K_{\mathrm{out}}+2C_h-E)Y
\leq(\kappa+C_1+4C_h)Y.
$$

Applying its positive inverse in (9) proves

$$
\boxed{\quad
X\geq c\frac{I_d}{d}\otimes Y,
\qquad c=\frac\kappa{\kappa+C_1+4C_h}>0.
\quad}
\tag{10}
$$

All manipulations may first be made on finite cores and extended when (7) is a common closed-form split. The conditional inequality (8) must survive that extension; it is not supplied by bare faithfulness.

For positive $X$, finite-factor pinching gives $\|X\|_2^2\leq d\|Y\|_2^2$. Expanding the positive difference in (10), as in the proof of (3), therefore yields

$$
\boxed{\quad
G_X(A\otimes I)\geq\frac{c^2}{d^3}\operatorname{Tr}(AA^\dagger).
\quad}
\tag{11}
$$

In particular a local unitary has Gram form at least $c^2/d^2$. If $d$ is fixed by a physical cell of size $g^{-1}$ and $\kappa,C_h,C_1$ are comparable to $g$, this is a strictly positive constant independent of $L$.

## A return norm suffices without conditional order

Retain (7) and the bounded completely positive map $\Phi$, but drop (8). Suppose instead that its operator norm on the Hilbert–Schmidt space obeys

$$
\|\Phi\|_{2\to2}\leq C,
\tag{11a}
$$

with $C$ independent of the exterior size. The resolvent comparison (9) did not use (8). Define

$$
\mathcal A=\mathcal K_{\mathrm{out}}+2C_h-E,
\qquad Z=\mathcal A^{-1}Y\geq0.
$$

Since $\Phi$ and $\mathcal R_B$ are bounded, $D(H)=D(K)$. The finite-factor partial trace is bounded on Hilbert–Schmidt operators, has norm $\sqrt d$, and intertwines $\mathcal K_{\mathrm{out}}$. Thus the ground vector gives $Y\in D(\mathcal A)$, and the partially traced equation is an identity in that Hilbert space:

$$
\mathcal AY
=\kappa Y+\operatorname{Tr}_B\Phi(X)
-2T+2C_hY,
\qquad T=\operatorname{Tr}_B(h_BX).
\tag{11b}
$$

The Hermitian operator $T$ satisfies $-C_hY\leq T\leq C_hY$. On the support of $Y$ this means $T=Y^{1/2}D Y^{1/2}$ with $\|D\|\leq C_h$; Schatten Hölder therefore gives $\|T\|_2\leq C_h\|Y\|_2$. Also, positive-operator pinching gives $\|X\|_2\leq\sqrt d\|Y\|_2$, and hence

$$
\|\operatorname{Tr}_B\Phi(X)\|_2
\leq\sqrt d\,C\|X\|_2
\leq dC\|Y\|_2.
$$

It follows that

$$
\|\mathcal AY\|_2\leq C_*\|Y\|_2,
\qquad C_*=\kappa+4C_h+dC.
\tag{11c}
$$

The spectral inequality $\mathcal A\geq\kappa/d$ was already obtained in the proof of (9). Cauchy–Schwarz now gives the lower bound in the useful direction:

$$
\|Y\|_2^2
=\langle\mathcal A^{-1}Y,\mathcal AY\rangle
\leq\|Z\|_2\|\mathcal AY\|_2,
\qquad
\|Z\|_2\geq\frac{\|Y\|_2}{C_*}.
\tag{11d}
$$

Equation (9) says $X\geq(\kappa/d)I_d\otimes Z$. Expanding this positive difference in the Gram form and using $\|Y\|_2^2\geq1/d$ proves

$$
\boxed{\quad
G_X(A\otimes I)
\geq\frac{\kappa^2}{d^3(\kappa+4C_h+dC)^2}
\operatorname{Tr}(AA^\dagger).
\quad}
\tag{11e}
$$

This is a direct Gram estimate. It does not assert the stronger operator comparison $X\geq c(I_d/d)\otimes Y$ without (8). The exterior vector $Z$ may differ substantially from $Y$; only its Hilbert–Schmidt norm was needed. If $\kappa,C_h,C=O(g)$ with a positive lower bound on $\kappa/g$, the right side is uniform at a fixed physical cell.

The same calculation uses only $\|\Phi(X)\|_2\leq C_X\|X\|_2$, rather than the global norm (11a), once the ground equation, $X\in D(K)$, and the positive resolvent comparison have been established independently. This state-dependent extension is useful for an unbounded current return map, but these operator-domain and return-norm statements do not follow from a first energy-form bound.

## Why local marginal compactness does not suffice

The distinction between conditional control and a local marginal is exact, already in finite dimension. Let both factors have dimension $d\geq2$, let $P$ project onto a maximally entangled unit vector, and define

$$
X_\epsilon=\frac{P+\epsilon I}{\sqrt{Z_\epsilon}},
\qquad Z_\epsilon=1+2\epsilon+d^2\epsilon^2,
\qquad \epsilon>0.
\tag{12}
$$

Every $X_\epsilon$ is faithful and Hilbert–Schmidt normalized, while

$$
\operatorname{Tr}_{\mathcal E}X_\epsilon^2=I_d/d.
$$

For every local $A$, direct expansion gives

$$
G_{X_\epsilon}(A\otimes I)
=\frac{|\operatorname{Tr}A|^2/d^2
+(2\epsilon/d+d\epsilon^2)\operatorname{Tr}(AA^\dagger)}{Z_\epsilon}.
\tag{13}
$$

Thus the Gram form of every traceless local matrix tends to zero, despite a maximally mixed local marginal and constant expectation of every bounded local energy. Tensoring with an arbitrary normalized faithful positive environmental Hilbert–Schmidt operator preserves these statements.

Even an abstract uniform gap and complete positivity do not repair this implication. On the finite Hilbert–Schmidt space let $\mathcal P_\epsilon(Z)=\operatorname{Tr}(X_\epsilon Z)X_\epsilon$ and $H_\epsilon=I-\mathcal P_\epsilon$. The measure-and-prepare map $\mathcal P_\epsilon$ is completely positive and is the orthogonal projection onto the normalized vector $X_\epsilon$. Thus $e^{-tH_\epsilon}=e^{-t}I+(1-e^{-t})\mathcal P_\epsilon$ is completely positive, its ground is unique and faithful, and its gap is one. All bounded local commutator norms remain uniformly bounded, yet (13) still degenerates. This is not the current Hamiltonian or a fixed local thermodynamic model; it shows precisely why those abstract bounds alone do not supply a uniform local positivity constant.

## Relation to the physical current estimates

The existing massless stability bounds do prevent probability from escaping entirely into Weyl walls. The rotor coefficient is proportional to $g^2L$, so its $O(g^2L)$ ground bound gives a uniform radial form norm. Multiplication by $\sqrt J$ and the Hardy estimate in wall-capacity.md imply

$$
\int_{\operatorname{dist}(h,\partial\mathcal A)<\eta}
J(h)\operatorname{Tr}X_L(h)^2\,dh\leq C_N\eta^2.
\tag{14}
$$

One can therefore retain a fixed regular holonomy region carrying a fixed positive probability. Regional free-energy bounds similarly control any fixed finite set of smooth physical CAR modes. Neither estimate controls their conditional modular density, as (12)–(13) demonstrate.

For SU(2), the single Clifford channel makes a finite family of the current intertwiners $Y(f)$ itself a CAR family, up to its fixed normalization. The finite-factor criteria above apply directly once their conditional hypotheses are established. At higher rank, the full chiral physical CAR field has several intertwiner coefficients; a factor comparison controls its summed Gram form. A lower bound in every individual Cartan-intertwiner direction requires the corresponding matrix comparison or an operator-algebra inclusion for those directions. It is not implied merely by positivity of the sum.

The local ground-state criterion in [tangent-ground.md](tangent-ground.md) concerns gauge-invariant physical tests. A one-chiral CAR block is gauge covariant and may carry boundary color. Its conditional reset or local unitary is not automatically an allowed physical operation on that algebra. The source-absorption construction gives finite costs for such transfers, but not the full refresh in (7). The direct Gram improvement (11e) removes the need for conditional domination (8) when a return norm is available. It does not make the raw current return map bounded. Color averaging by itself generally mixes only representation blocks, whereas (7) requires a sufficiently primitive local refresh.

The actual extraction in [current-refresh.md](current-refresh.md) supplies smooth current jumps with rate $O(g)$, but their finite-mode compression leaves signed exterior terms such as $EZ+ZE$ and one-leg leakage. They cannot be included in a bounded CP return map merely by taking their absolute energy expectation. For a current Kraus operator, $\|JXJ^\dagger\|_2$ also involves higher reflected current moments than the already controlled first local energy. Thus (11e) materially weakens one hypothesis without resolving the actual split or its parity block.

The remaining task is quantitative and local: establish a modular cost such as (6), or a gauge-compatible refresh split (7) with either (8) or the weaker return control (11a)/(11c), uniformly on a fixed physical cell. Finite-circle faithfulness, radial compactness, local energy bounds and algebraic ground-state passivity do not yet establish it. Even a resulting finite-circle Gram density must still be connected to the minimizing tangent ground functionals before proving the required bulk coefficient.
