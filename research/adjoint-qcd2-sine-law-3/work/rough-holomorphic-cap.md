# Rough holomorphic cap

Date: 2026-11-15. Status: a deterministic extension of the smooth cap construction to regular gauges of negative Hölder class, awaiting independent review. A unitary connection in $C^{-\epsilon}$, $0<\epsilon<1/2$, determines an ordinary holomorphic bundle through local invertible $C^{1-\epsilon}$ complex frames. Its holomorphic sections identify the kernel of the closed symmetrized Dirac realization. Every fixed such torus exterior at even rank admits a flux-one completion with exactly one zero-mode doublet, whose local scalar mass pairing is positive. Positivity of the complete renormalized cofactor additionally requires the finite nonzero-spectrum normalization, including its quadratic enhancement. No conditional gauge-law support or uniform bulk comparison is asserted.

Continuation: [conditional-cap-positivity.md](conditional-cap-positivity.md) uses these completions to prove minimal kernel almost surely under the actual conditional cap law. [canonical-primitive-cofactor.md](canonical-primitive-cofactor.md) supplies its calibrated finite cofactor normalization and all-area integrability. The exterior-uniform bulk comparison remains open.

## Local complex frame

Let $A_{\bar z}$ be a matrix-valued distribution of class $C^{-\epsilon}$ on a disk, with $0<\epsilon<1/2$. Set $s=1-\epsilon$. The dyadic product estimate

$$
\|AG\|_{C^{-\epsilon}}
\leq C_\epsilon\|A\|_{C^{-\epsilon}}\|G\|_{C^s}
\tag{1}
$$

holds because $s-\epsilon=1-2\epsilon>0$. In Bony's decomposition, the low-$G$/high-$A$ term has regularity $-\epsilon$; the other two terms have regularity at least $s-\epsilon>0$. Matrix multiplication changes only the finite-dimensional constant.

On a rescaled unit disk, the coefficient becomes $A^{(r)}(y)=rA_{\bar z}(z_0+ry)$. Its local distribution norm satisfies

$$
\|A^{(r)}\|_{C^{-\epsilon}}\leq C r^{1-\epsilon}
\|A_{\bar z}\|_{C^{-\epsilon}},
\tag{2}
$$

using the usual scale-dependent test-function characterization; a fixed interior cutoff changes the constant. Thus this norm can be made small by shrinking the disk.

Choose a cutoff which is one on a smaller disk and use a bounded extension operator to apply the Cauchy right inverse $T=\bar\partial^{-1}$. Its order-minus-one dyadic estimate gives

$$
T:C^{-\epsilon}_{\rm comp}\longrightarrow C^s_{\rm loc}.
\tag{3}
$$

On the rescaled disk, solve

$$
G=I-T(\chi A^{(r)}G).
\tag{4}
$$

Equations (1)–(3) make this a contraction on $C^s$ when $r$ is sufficiently small. Its solution is uniformly close to $I$, hence invertible. On the protected smaller disk,

$$
\boxed{
\bar\partial G=-A_{\bar z}G,
\qquad G,G^{-1}\in C^{1-\epsilon}.
}
\tag{5}
$$

The solution depends locally Lipschitz-continuously on the coefficient in the displayed norms while the contraction margin is retained. When smooth approximation is needed, work at a slightly weaker negative exponent than the available regularity, so mollification converges in norm. No product of two negative-regularity distributions occurs.

Chain and product rules used below hold in distributions. They follow by smoothing at this slightly weaker exponent and passing to the limit using (1). For a traceless connection, $\bar\partial\det G=0$; a local nonzero holomorphic root can normalize the determinant if desired.

## Actual holomorphic transition

Suppose $A$ is a connection on one fixed smooth unitary bundle, or is given by the compatible regular charts and their fixed-bundle identification from [rough-dirac-patching.md](rough-dirac-patching.md). Let $t_{ij}$ denote its transition on an overlap and let $G_i,G_j$ be the local frames (5). Then

$$
h_{ij}=G_i^{-1}t_{ij}G_j
\tag{6}
$$

has class $C^{1-\epsilon}$, satisfies the cocycle identity, and obeys $\bar\partial h_{ij}=0$ in distributions. Weyl's lemma therefore makes $h_{ij}$ an ordinary holomorphic invertible transition function. It defines a genuine holomorphic vector bundle, rather than merely a formal distributional complex gauge.

In these holomorphic frames the original Hermitian metric has class $C^{1-\epsilon}$ and is positive definite. The unitary connection is its Chern connection in the weak sense: the formulas involve a metric derivative in $C^{-\epsilon}$ multiplied by a $C^{1-\epsilon}$ inverse, which is legitimate by (1). This identification is local and compatible with (6).

## Closed operator and its kernel

The kernel statement can be made for the same closed operator used in the existing regular-gauge construction. Fix a smooth self-adjoint elliptic Dirac reference on the bundle, adding a finite-rank self-adjoint operator on its kernel if necessary to make the reference invertible. Write

$$
P=|D_{\rm ref}|^{-1/2},\qquad J=\operatorname{sgn}D_{\rm ref}.
$$

The finite-rank correction is then subtracted as part of the perturbation when defining the physical operator. It changes neither the target differential expression nor its symmetry.

For $0<\delta<1/2-\epsilon$, a dyadic Sobolev version of the product estimate gives

$$
\|Au\|_{H^{-\epsilon-\delta}}
\leq C_{\epsilon,\delta}\|A\|_{C^{-\epsilon}}\|u\|_{H^{1/2}}.
\tag{7}
$$

The resonant term uses $1/2-\epsilon>0$. The small loss $\delta$ sums the low-$u$/high-$A$ contribution. Since $P$ gains one half derivative, $C=PVP$, with $V$ the Hermitian connection perturbation, maps $L^2$ boundedly into $H^{1/2-\epsilon-\delta}$. It is consequently compact and self-adjoint. This argument works in a finite smooth atlas on any fixed smooth color bundle; smooth reference lower-order terms and the finite-rank correction cause no difficulty.

The resolvent construction of [rough-dirac-domain.md](rough-dirac-domain.md) therefore applies:

$$
(D_A-z)^{-1}=P(J+C-zP^2)^{-1}P,
\qquad z\notin\mathbb R.
\tag{8}
$$

It gives a self-adjoint compact-resolvent operator, continuous in norm resolvent under $C^{-\epsilon}$ convergence. Its domain is contained in $H^{1/2}$. On that space, the distributional expression is defined by (7), and

$$
u\in H^{1/2},\quad D_Au\in L^2
\quad\Longleftrightarrow\quad
u\in\operatorname{Dom}D_A.
\tag{9}
$$

Equation (9) follows directly from the domain formula in the cited note: $P^{-1}u$ belongs to $L^2$, and the requirement that $(J+C)P^{-1}u$ belong to $\operatorname{Ran}P$ is precisely the $L^2$ requirement on the distributional expression.

For a positive-chirality zero mode, the local equation is $\bar\partial_Au=0$. Because $1-\epsilon>1/2$, multiplication by $G$ and $G^{-1}$ is bounded on $H^{1/2}$. Equations (1), (7), and their smooth approximation give

$$
\bar\partial(G^{-1}u)=G^{-1}\bar\partial_Au=0.
\tag{10}
$$

Thus $G^{-1}u$ is holomorphic by Weyl's lemma. Conversely, a holomorphic section in the transitions (6) gives $u=Gv$ locally. It has class $C^{1-\epsilon}$, hence lies in $H^{1/2}$, and its distributional Dirac expression vanishes. Equation (9) places it in the actual operator domain.

For the adjoint bundle and spin line this proves

$$
\boxed{
\ker D_A^+\simeq
H^0(X,\operatorname{End}_0E\otimes S).
}
\tag{11}
$$

The full real Majorana kernel has twice this dimension, with the same convention as [torus-kernel-multiplicity.md](torus-kernel-multiplicity.md). No claim that a $C^{1-\epsilon}$ complex frame preserves the free $H^1$ domain has been used. Complex frame changes are also not being substituted for physical unitary gauge transformations in a determinant identity.

## Completion of a rough exterior

Fix a torus with nontrivial spin line, even $N$, and a disk $D$. Assume the prescribed exterior, including an open collar, has compatible regular unitary connection charts of class $C^{-\epsilon}$ with $\epsilon<1/2$. By (5)–(6), it has an ordinary holomorphic exterior bundle and a positive $C^{1-\epsilon}$ Hermitian metric.

Apply the single-surface Oka construction from [hecke-cofactor-obstruction.md](hecke-cofactor-obstruction.md#stable-cap-with-a-prescribed-exterior). Choose a stable rank-$N$ bundle $F$ with determinant $\mathcal O_X(p)$ for a point inside the removed disk. On the open exterior the two holomorphic bundles are isomorphic. Correct that isomorphism's determinant to the canonical nonvanishing section of $\mathcal O_X(p)$ there. Transport the exterior Hermitian metric, and extend it positively with class $C^{1-\epsilon}$ across the disk, using a smooth interior metric and a cutoff on a smaller collar.

Its weak Chern connection has class $C^{-\epsilon}$. Converting to a fixed smooth Hermitian reference uses a $C^{1-\epsilon}$ metric square root; all differentiated products are again legitimate by (1). The resulting unitary projective connection retains the original exterior under the specified determinant-preserving identification and has center flux one.

The global holomorphic bundle is still the chosen stable $F$. Equation (11), together with $F\otimes S\simeq F$, therefore gives exactly one zero-mode doublet. Its holomorphic representative is a nonzero isomorphism $F\to F\otimes S$, hence nowhere zero. In the physical metric it remains a continuous nowhere-zero section. For every nonzero nonnegative continuous profile $w$ supported in $D$,

$$
\boxed{
\dim_{\mathbb C}(\ker D_{A_*},J)=1,
\qquad
\langle u,wu\rangle>0.
}
\tag{12}
$$

The construction is deterministic. Its frame norms and the size of the local mass pairing may depend on the complete rough exterior. No uniform bound or measurability of a globally chosen Oka extension is needed for this pointwise existence statement.

## Smooth local perturbation after a rough extension

There is a useful strengthening at the operator level. Suppose $A_0$ is any rough flux-one extension of the same exterior on the same topological bundle, and both $A_0$ and the completion $A_*$ have slightly better regularity than $C^{-\epsilon}$. They may be identified by a bundle isomorphism which is the prescribed identity on the exterior. Arrange their agreement on an open collar, so their difference is supported strictly inside $D$.

Approximate that difference in $C^{-\epsilon}$ by smooth, compactly supported adjoint-valued one-forms $a_n$. Then

$$
A_0+a_n\longrightarrow A_*
\quad\text{in }C^{-\epsilon},
\tag{13}
$$

and (8) gives norm-resolvent convergence. The limiting kernel has real dimension two and is isolated. Its small spectral-window projection therefore has rank two for all sufficiently large $n$.

Each $A_0+a_n$ still has at least one doublet by (11) and the elliptic torus bound, or equivalently by the preserved odd mod-two component. Hence the whole window is its kernel. For large $n$,

$$
\boxed{
\dim_{\mathbb C}(\ker D_{A_0+a_n},J)=1.
}
\tag{14}
$$

Thus an existing rough extension can be moved to the minimal kernel by a *finite smooth perturbation supported in the cap*. This does not require smoothing away the prescribed rough exterior. The slightly better regularity assumption is the usual margin already available when the negative exponent is chosen below the construction's stated regularity.

## Amplitude and probability boundary

Equation (12) controls the kernel and its local mass matrix. To conclude positivity of the complete renormalized cofactor one must also have a well-defined finite nonzero normalization from the nonzero spectrum. At the small exponents used for the existing Schatten-three construction, a regularized determinant with the isolated zero mode removed is nonzero. But the complete physical amplitude also contains its prescribed finite centered-quadratic factor and the calibrated component orientation. Those data are not determined by the kernel or by the holomorphic bundle.

Consequently, if the completion belongs to an enhanced connection class for which the inserted amplitude has the form

$$
C_A(w)=\mathcal N(A)\langle u,wu\rangle,
\qquad 0<\mathcal N(A)<\infty,
\tag{15}
$$

with the physical positive-mass orientation, (12) proves $C_A(w)>0$. For the perturbation version (14), any previously constructed enhancement stable under smooth compactly supported connection shifts can be retained, with the finite smooth cross terms included. This is a useful sufficient setting for (15); it is not an identification with a conditional canonical measure.

The remaining probabilistic requirement is still that a neighborhood of such a completion have positive conditional measure in a topology where the actual inserted amplitude is continuous. A rough connection law's support, a choice of finite quadratic enhancement, and the physical scalar normalization are separate data. The present theorem supplies a holomorphic and operator construction for the actual negative-Hölder regularity range; it does not infer conditional-law positivity from the smooth support theorem or establish the exterior-uniform cap ratio needed for bulk nonvanishing.
