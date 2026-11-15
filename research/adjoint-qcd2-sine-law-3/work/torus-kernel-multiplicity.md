# Torus kernel multiplicity

Date: 2026-11-15. Status: a general-rank smooth-background theorem, obtained from elliptic bundle geometry and awaiting later independent review. On a torus, the adjoint Dirac kernel has a stronger lower bound than the mod-two index in some center-flux components. For a nontrivial spin line, flux $b$, $d=\gcd(N,b)$, and even $N/d$, every smooth connection has at least $d$ zero-mode doublets. The bound is sharp. In particular, the linear local cofactor in [odd-flux-cofactor.md](odd-flux-cofactor.md) vanishes identically for nonprimitive odd flux. Primitive flux remains available, but this theorem supplies no extensive lower bound for its cofactor.

## Gauge and spin bundle

Give the oriented flat torus its complex structure and denote the resulting elliptic curve by $X$. A spin structure is a holomorphic line bundle $S$ with $S^2\simeq\mathcal O_X$. Periodicity along both cycles gives $S=\mathcal O_X$; the other three spin structures give the nontrivial two-torsion lines.

Let $A$ be a smooth connection on a PSU($N$) bundle with obstruction $b\in\mathbb Z/N\mathbb Z$. Lift its projective bundle to a smooth U($N$) vector bundle $E$ of rank $N$ and degree equal to an integer representative of $b$. Such a lift exists on a surface: the obstruction to a U($N$) lift lies in $H^3(X;\mathbb Z)=0$. A central connection completes the lift of $A$, and the induced adjoint connection is independent of that choice. Changing the lift tensors $E$ by a line bundle and leaves $\operatorname{End}_0E$ unchanged.

The $(0,1)$ part of the lifted connection defines a holomorphic bundle, because there is no $(0,2)$ curvature on a complex curve. The positive-chirality complex Dirac kernel is therefore

$$
\ker D_A^+\simeq H^0(X,\operatorname{End}_0E\otimes S).
\tag{1}
$$

The bundle in (1) has degree zero and is self-dual, using the trace pairing and $S^2=\mathcal O_X$. Riemann–Roch and Serre duality give equal left and right kernel dimensions. Thus

$$
n_A:=h^0(X,\operatorname{End}_0E\otimes S)
\tag{2}
$$

counts the zero-mode doublets, or equivalently the complex dimension of the real Majorana kernel relative to the spin complex structure $J$. The real kernel dimension is $2n_A$. This is the convention used in the cofactor note.

## Elliptic input

Write

$$
d=\gcd(N,b),\qquad q=N/d,\qquad p=b/d,
\tag{3}
$$

with $d=N,q=1,p=0$ when $b=0$. These data are unchanged by replacing $b$ by $b+N\ell$, except for the harmless integer shift of $p$.

The elliptic classification supplies the following inputs. Every semistable bundle of slope $p/q$ decomposes into indecomposable summands $V_a\otimes F_{m_a}$, where $V_a$ is stable of coprime rank and degree $(q,p)$, and $F_m$ is the rank-$m$ degree-zero unipotent Atiyah bundle. Here $\sum_a m_a=d$. For a degree-zero line $L$, one has $V_a\otimes L\simeq V_a$ precisely when $L^q\simeq\mathcal O_X$, and $h^0(\operatorname{End}F_m)=m$. The relevant original statements are [Atiyah, Theorem 7 and its corollary, Lemma 17, and Lemma 24](https://math.berkeley.edu/~nadler/atiyah.classification.pdf); the semistable formulation is given explicitly in [Biswas–Schaffhauser, Theorems 3.3–3.4](https://msp.org/pjm/2016/283-1/pjm-v283-n1-p03-p.pdf).

The following lower bound is a deduction from these inputs. It does not assume that a generic bundle description already applies to an arbitrary connection.

## Semistable bound

Suppose first that $E$ is semistable, that $S\ne\mathcal O_X$, and that $q$ is even. Then $S^q=\mathcal O_X$, so choose an isomorphism

$$
u_a:V_a\longrightarrow V_a\otimes S.
$$

Tensoring $u_a$ with each element of $H^0(\operatorname{End}F_{m_a})$, and extending by zero on the other summands, gives $m_a$ independent sections of $\operatorname{End}E\otimes S$. Sections from different summands are independent. Consequently

$$
h^0(\operatorname{End}E\otimes S)\geq\sum_a m_a=d.
\tag{4}
$$

The trace lies in $H^0(S)=0$, so every section in (4) is automatically traceless. This proves $n_A\geq d$ on the entire semistable locus, including nonpolystable bundles and repeated stable factors.

For $S=\mathcal O_X$, use the identity of $V_a$ in the same construction. It gives $h^0(\operatorname{End}E)\geq d$. The trace splits off one scalar section, hence

$$
n_A=h^0(\operatorname{End}_0E)\geq d-1.
\tag{5}
$$

## Unstable bound

The unstable case admits a direct argument requiring neither density of the semistable locus nor continuation of a chosen zero-mode basis. Let $F\subset E$ be the first Harder–Narasimhan subbundle, of rank $r$ and degree $a$, and put $G=E/F$. Then $F$ is semistable and

$$
\mu_{\max}(G)<\mu(F),\qquad Na-rb>0.
\tag{6}
$$

For every degree-zero spin line $S$, the slope inequality gives

$$
H^1(\operatorname{Hom}(G,F\otimes S))
\simeq H^0(\operatorname{Hom}(F\otimes S,G))^*=0.
$$

Riemann–Roch on the elliptic curve therefore evaluates the dimension exactly:

$$
\dim\operatorname{Hom}(G,F\otimes S)
=(N-r)a-r(b-a)=Na-rb.
\tag{7}
$$

Every such homomorphism yields a section of $\operatorname{End}_0E\otimes S$ by the composition

$$
E\longrightarrow G\longrightarrow F\otimes S\longrightarrow E\otimes S.
\tag{8}
$$

This map on homomorphism spaces is injective. Its image is traceless: in a local splitting $E=F\oplus G$, the matrix has only the off-diagonal block $G\to F\otimes S$. Thus

$$
n_A\geq Na-rb.
$$

The positive integer on the right is divisible by $d=\gcd(N,b)$. It follows that every unstable $E$, for every torus spin structure, obeys

$$
\boxed{n_A\geq d.}
\tag{9}
$$

Equations (4), (5), and (9) cover every smooth connection. In particular, an unstable deformation cannot evade the semistable lower bound.

## Sharp minimum

Choose $d$ pairwise nonisomorphic stable bundles $V_1,\ldots,V_d$, all of rank $q$ and degree $p$, and set $E=\bigoplus_aV_a$. If $S\ne\mathcal O_X$ and $q$ is even, each $V_a\otimes S\simeq V_a$. Stability gives a one-dimensional diagonal homomorphism space and zero off-diagonal homomorphism spaces. Hence $n_A=d$.

If $S\ne\mathcal O_X$ and $q$ is odd, $V_a\otimes S\not\simeq V_a$. Choose the finite family so that no $V_a\otimes S\simeq V_c$ either. This is possible in the one-dimensional stable moduli space by avoiding finitely many points at each choice. Every homomorphism block then vanishes, giving $n_A=0$.

For $S=\mathcal O_X$, the same distinct stable summands have $h^0(\operatorname{End}E)=d$, so $n_A=d-1$. A Hermitian metric and its Chern connection realize each constructed holomorphic bundle by a smooth unitary connection; projection gives an admissible PSU($N$) connection of flux $b$. No finite-rank enumeration or gauge-field numerical solution is involved.

We have therefore proved the exact minimum over smooth connections in the fixed torus component:

$$
\boxed{
\min_A n_A=
\begin{cases}
d-1,&S=\mathcal O_X,\\[2pt]
d,&S\ne\mathcal O_X\text{ and }N/d\text{ even},\\[2pt]
0,&S\ne\mathcal O_X\text{ and }N/d\text{ odd}.
\end{cases}}
\tag{10}
$$

This is specific to genus one and to the adjoint bundle $\operatorname{End}_0E$. It refines a parity lower bound; it is not a stronger integer-valued index invariant on arbitrary surfaces. Kernel dimensions may rise above (10).

## Local mass consequence

For even $N$ and odd flux $b$, $d$ is odd and $N/d$ is even. With any nontrivial torus spin structure, (10) gives $n_A\geq d$. A finite spectral window containing the kernel has $2n_A$ real null directions. In the Pfaffian expansion of a scalar-mass perturbation, at least $n_A$ mass bilinears are required to saturate them. Thus every coefficient with fewer than $d$ local scalar-mass insertions vanishes:

$$
\left.
\partial_{m_1}\cdots\partial_{m_\ell}
\operatorname{Pf}\!\left(D_A-J\sum_{j=1}^{\ell}m_jW_j\right)
\right|_{m_1=\cdots=m_\ell=0}=0,
\qquad \ell<d.
\tag{11}
$$

The profiles $W_j$ need not be positive for this zero statement. Integrating out the invertible complement contributes a factor regular and nonzero at zero mass; a regular local renormalization factor cannot lower the vanishing order. Equation (11) is therefore the corresponding fixed-smooth-background restriction on any matched renormalized inserted amplitude.

In particular, for nonprimitive odd $b$, one has $d\geq3$ and

$$
\boxed{C_A(w)=0\quad\text{for every smooth }A\text{ and every local scalar profile }w.}
\tag{12}
$$

The positive quadratic-minor formula in the earlier cofactor note remains valid, but all its minors vanish in these components. Any positive cap comparison intended to produce a nonzero *linear* response must use primitive odd flux, such as $b=1$. For primitive flux, (10) permits exactly one doublet and agrees with the earlier strictly positive smooth cofactor construction. It does not control that cofactor relative to the ordinary partition function as area grows.

If a rough connection is obtained from smooth connections in this same spin and bundle component by norm-resolvent convergence to a compact-resolvent Dirac operator, the kernel lower bound also survives. Choose a small spectral window around zero with boundary outside the limiting spectrum. Norm convergence of its spectral projection preserves its finite rank; that rank is at least $2d$ on every approximant. Shrinking the window proves the same bound for the limiting kernel. Constructing that matched rough component and identifying its canonical inserted amplitude remain separate tasks. The ordinary untwisted construction is not silently relabelled as one of these flux components.

The [canonical center-mass selection theorem](center-mass-selection.md) obtains the matching vanishing order from Ramond multiplicity and Clifford degree. The present argument establishes the zero-mode mechanism directly for every smooth gauge connection, without first identifying a gauge integration law with a Hamiltonian trace. The new outcome restricts the viable cofactor flux. It neither supplies the missing uniform primitive-flux cap estimate nor determines the bulk sine profile.
