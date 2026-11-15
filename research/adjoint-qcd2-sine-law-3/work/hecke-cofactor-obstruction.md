# Elementary Hecke transport and the cofactor

Date: 2026-11-15. Status: an all-rank obstruction, a finite-dimensional holomorphic reduction, and a positive cap-extension theorem, awaiting later independent review. A single positive elementary modification is too restrictive to prove the primitive-flux cap comparison in [odd-flux-cofactor.md](odd-flux-cofactor.md). On a smooth ordinary background with strictly positive fermion amplitude, every such modification has zero linear cofactor for all even $N\geq4$. A richer construction does complete every fixed smooth torus exterior to a stable flux-one connection with strictly positive local cofactor. This gives a pointwise positivity statement under explicit support and continuity hypotheses on cap integration. Its quantitative comparison constant, required for the bulk argument, remains uncontrolled.

## Positive modification

Let $X$ be the Euclidean torus, $S\ne\mathcal O_X$ its spin line, and $p\in X$. A positive elementary modification of a rank-$N$ degree-zero bundle $E$ is

$$
0\longrightarrow E\longrightarrow E_v\longrightarrow\mathbb C_p
\longrightarrow0,
\qquad 0\ne v\in E_p\otimes T_pX.
\tag{1}
$$

Its isomorphism as a modification depends only on the line of $v$. The middle sheaf is locally free for $v\ne0$ and has degree one. The definition is the positive version of the usual kernel construction; see, for example, [Choe–Hitching–Hong, §2.1](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.560.pdf). The calculations below use (1) directly at arbitrary rank.

Choose a local coordinate $z$ at $p$ and a frame whose first vector spans the modification line. Locally,

$$
E=\mathcal Oe_1\oplus\mathcal O^{N-1},
\qquad
E_v=\mathcal O(z^{-1}e_1)\oplus\mathcal O^{N-1}.
\tag{2}
$$

Thus $E_v$ and $E$ agree holomorphically outside $p$. The projective clutching changes the center obstruction by one. Hermitian metrics can be chosen to agree on the complement of a fixed disk: use the identification there, extend the metric smoothly in the modified bundle inside the disk, and interpolate in a collar. Their Chern connections then agree outside the disk. This construction has finite local curvature action. For a compact smooth family of modification directions and input data, a finite collection of frames gives bounded local connection and curvature norms.

These observations make (1) a concrete local surgery candidate. They do not establish a lower bound for the gauge-measure Jacobian or for its fermionic insertion.

## Exact zero on an ordinary positive background

Take the ordinary holomorphic bundle

$$
E=\mathcal O_X^{\oplus N}
\tag{3}
$$

with its trivial unitary connection. Since $S$ is a nontrivial degree-zero line,

$$
H^0(X,\operatorname{End}_0E\otimes S)=0.
\tag{4}
$$

The ordinary smooth adjoint Majorana amplitude is therefore strictly positive in the free-positive convention.

The extension space in (1) is the tensor product of the one-dimensional space $\operatorname{Ext}^1(\mathbb C_p,\mathcal O_X)$ with $\mathbb C^N$. Constant GL($N$) automorphisms act transitively on its nonzero vectors. Splitting the nonzero extension in one coordinate consequently gives, for every direction $v$,

$$
\boxed{E_v\simeq\mathcal O_X(p)\oplus\mathcal O_X^{\oplus(N-1)}.}
\tag{5}
$$

The adjoint bundle is explicit:

$$
\operatorname{End}_0E_v
\simeq
\mathcal O_X^{\oplus(N-1)^2}
\oplus\mathcal O_X(p)^{\oplus(N-1)}
\oplus\mathcal O_X(-p)^{\oplus(N-1)}.
\tag{6}
$$

After tensoring by $S$, the degree-zero and negative-degree terms have no section. Every degree-one term has exactly one section by Riemann–Roch. Hence

$$
\boxed{
h^0(X,\operatorname{End}_0E_v\otimes S)=N-1
\quad\text{for every }v.
}
\tag{7}
$$

By [torus-kernel-multiplicity.md](torus-kernel-multiplicity.md), this is the number of zero-mode doublets of the smooth adjoint Dirac operator, independently of the Hermitian metric used to implement the local surgery. For even $N\geq4$ it is at least three. The one-mass cofactor consequently satisfies

$$
\boxed{
W_0(A_{\rm triv})>0,
\qquad
C_{A_v}(w)=0
\quad\text{for every elementary direction }v
\text{ and every scalar profile }w.
}
\tag{8}
$$

The calculation is at general rank. At $N=2$ the same formula gives one doublet and does not obstruct a linear cofactor. For odd $N\geq3$, (7) also forces a zero linear coefficient, though the odd-flux linear mechanism was already unavailable there.

Equation (8) rules out a pointwise positive comparison along this surgery family. Even integrating its directions with an arbitrary finite positive measure cannot change the zero. Under any proposed common-boundary sewing, it also rules out a spanning identity for the ordinary cap by the once-inserted caps produced solely by this family: pairing such an identity with the exterior of (3) would give a nonzero ordinary amplitude on one side and zero on the other.

This does not set the full flux-one cap integral to zero. General flux-one connections compatible with the exterior need not be elementary modifications of the *given holomorphic bundle* in (3). They can change its holomorphic structure inside the disk before or after changing the degree.

## Stable modification of a regular split bundle

There is a useful repair at the level of holomorphic type. Let

$$
E=\bigoplus_{i=1}^N L_i
\tag{9}
$$

with pairwise nonisomorphic degree-zero line bundles, and write the extension vector as $v=(v_1,\ldots,v_N)$ in their fibers. Then

$$
\boxed{
E_v\text{ is stable of rank }N\text{ and degree }1
\quad\Longleftrightarrow\quad
v_i\ne0\text{ for every }i.
}
\tag{10}
$$

If $v_i=0$, the line $L_i$ remains a direct summand and its complement has positive degree one, so the complement destabilizes $E_v$.

Conversely, suppose every component is nonzero and a proper subbundle $F\subset E_v$ destabilizes it. Its integral degree must be at least one. The intersection $F_0=F\cap E$ has the same rank and loses at most one degree, so $\deg F_0\geq0$. Semistability of $E$ forces $\deg F_0=0$, $\deg F=1$, and a length-one quotient $F/F_0$. Its saturation in $E$ still has degree zero, so $F_0$ is a degree-zero subbundle. A degree-zero subobject of the direct sum of distinct stable lines is a direct sum of a subset of those lines. The modification vector must lie in this proper subset's fiber, contradicting the nonzero component hypothesis.

For even $N$, stability and coprime degree imply

$$
h^0(\operatorname{End}_0E_v\otimes S)=1.
\tag{11}
$$

Indeed, $E_v\otimes S\simeq E_v$ because $S^N=\mathcal O_X$, and stability makes its homomorphism space one-dimensional; $H^0(S)=0$ makes the homomorphism traceless. This is the same elliptic torsion criterion used in the torus kernel theorem.

Equation (10) gives an exact transversality condition for producing the protected single doublet. It has no quantitative lower bound on the cofactor norm.

## Degenerating comparison constant

Choose distinct degree-zero lines $L_i(\varepsilon)$ tending smoothly to $\mathcal O_X$ as $\varepsilon\to0$, and choose a modification vector with every component nonzero. They can be realized by smoothly varying flat unitary input connections. For small $\varepsilon$, their pairwise ratios avoid the fixed nontrivial line $S$, so the ordinary Dirac operator stays invertible and

$$
W_0(A_\varepsilon)\longrightarrow W_0(A_{\rm triv})>0.
\tag{12}
$$

For $\varepsilon\ne0$, (10) gives a stable degree-one modified bundle with precisely one doublet. At $\varepsilon=0$, its kernel instead has $N-1$ doublets by (7). The elementary modification and metrics can be chosen smoothly on one underlying degree-one smooth bundle, with the surgery confined to the same fixed disk.

A finite spectral window separating this kernel cluster from the nonzero complement has $2(N-1)$ real dimensions. After a smooth identification of these window spaces, its massless skew matrix is $O(\varepsilon)$ because the complete block is zero at $\varepsilon=0$. A Pfaffian term linear in mass uses one mass entry and $N-2$ entries from that massless block. The invertible complement has a smooth nonzero determinant factor. Therefore, for fixed bounded local profiles,

$$
\boxed{
C_{A_{\varepsilon,v}}(w)=O(|\varepsilon|^{N-2}),
\qquad
W_0(A_\varepsilon)\longrightarrow W_0(A_{\rm triv})>0.
}
\tag{13}
$$

This is an upper bound on the cofactor magnitude: its vanishing order is at least $N-2$, and additional cancellations may make it vanish faster. Local mass couplings between the cluster and its complement do not weaken it: after eliminating the complement, they contribute a bounded effective linear mass entry, while the effective massless cluster remains $O(\varepsilon)$.

With a smooth compact choice of direction-dependent metrics, the same spectral-window argument is uniform on the projective direction space, using finitely many charts. A finite direction average therefore still tends to zero. All local connection and curvature norms can remain bounded through this degeneration. Thus neither a compact direction average nor bounded collar regularity makes the single-modification comparison constant positive.

## First variation at the split limit

There is a further cancellation at the split bundle in (5), which makes the proposed Gaussian coefficient extraction more restrictive. This additional all-rank calculation awaits independent review. Put $r=N-1$ and $L=\mathcal O_X(p)$. The chiral kernel at $E_*=L\oplus\mathcal O_X^{\oplus r}$ is

$$
K=H^0(\operatorname{End}_0E_*\otimes S)
=H^0(L\otimes S)\otimes\mathbb C^r.
\tag{13a}
$$

Choose its basis $\phi_i$ as the upper-row maps from the $i$th trivial summand into $L$, multiplied by the unique section of $L\otimes S$. Their products vanish pointwise, so $[\phi_i,\phi_j]=0$.

Serre duality identifies the Dolbeault cokernel with $K^*$ through the trace pairing and $S^2=K_X$. For any smooth variation $a^{0,1}$ of the gauge connection, the first kernel-to-cokernel obstruction is therefore

$$
\begin{aligned}
\mathsf M^{(1)}_{ij}
&=\int_X\operatorname{tr}
\bigl(\phi_i[a^{0,1},\phi_j]\bigr)\\
&=\int_X\operatorname{tr}
\bigl(a^{0,1}[\phi_j,\phi_i]\bigr)=0.
\end{aligned}
\tag{13b}
$$

This holds for every direction, not only for a Cartan or a Hecke-parameter variation.

For the linear analytic family $D_t^+=D_*^++tV$, choose a complementary inverse $G$ of $D_*^+$, with $P$ the kernel projection and $Q$ the cokernel projection. The compatible finite skew Schur reduction gives

$$
\boxed{
\mathsf M(t)
=-t^2QVGVP+O(t^3).
}
\tag{13c}
$$

The linear term $tQVP$ is zero by (13b). The trace-dual skew pairing can be retained in the reduction, so $\mathsf M(t)$ is the actual odd skew matrix controlling the chiral small-mode block. For a general $C^2$ family the quadratic coefficient also contains its second connection variation, but $\mathsf M(t)=O(t^2)$ still follows from (13b).

For even $N$, the block has odd complex dimension $r$. Every chiral Pfaffian minor uses $(r-1)/2$ entries of this $O(t^2)$ matrix. Its magnitude is therefore $O(t^{r-1})$, and the real mass cofactor pairs the two chiral minors. With the finite nonzero complementary-spectrum factor and a bounded scalar profile retained,

$$
\boxed{C_{A_t}(w)=O\!\left(|t|^{\,2(N-2)}\right).}
\tag{13d}
$$

Equation (13) remains a valid coarse estimate. Equation (13d) sharpens it for a $C^2$ connection family through the split datum. Neither statement asserts that its displayed power is attained; higher cancellations are possible. The coefficient in (13c) contains the complementary Green operator, so it retains global exterior information rather than a universally normalized ordinary cap coefficient.

This is Taylor/Fredholm vanishing order, not Wiener-chaos order. Real Gaussian Hermite coefficients mix Taylor orders through Wick contractions; a quadratic Taylor term already has a nonzero Gaussian constant coefficient. Gaussian orthogonality therefore cannot be applied by simply identifying these Taylor minors with independent chaos coefficients. Any attempted ordinary-determinant extraction must compute those contractions and their Green-return normalization explicitly.

## Relative determinant line

The local algebra also shows exactly what a determinant-line construction retains. Put

$$
\mathcal F=\operatorname{End}_0E\otimes S,
\qquad
\mathcal F'=\operatorname{End}_0E_v\otimes S,
\qquad
\mathcal P=\mathcal F\cap\mathcal F'
\tag{14}
$$

inside their common meromorphic sheaf. In the frame (2), an ordinary adjoint matrix has blocks

$$
\begin{pmatrix}a&b\\c&D\end{pmatrix},
$$

while a modified adjoint matrix has blocks

$$
\begin{pmatrix}a&z^{-1}b\\zc&D\end{pmatrix}.
$$

Their intersection has regular upper-right entries and lower-left entries divisible by $z$. Consequently there are exact sequences

$$
0\longrightarrow\mathcal P\longrightarrow\mathcal F
\longrightarrow Q_-\longrightarrow0,
\qquad
0\longrightarrow\mathcal P\longrightarrow\mathcal F'
\longrightarrow Q_+\longrightarrow0,
\tag{15}
$$

where both $Q_\pm$ are skyscraper sheaves at $p$ of length $r=N-1$. They retain the appropriate fiber, tangent, and spin-line factors; no identification of these factors is needed for the following statement.

For $\lambda(\mathcal F)=\det H^0(\mathcal F)\otimes\det H^1(\mathcal F)^{-1}$, taking alternating determinants of the two long exact sequences gives the exact line isomorphism

$$
\boxed{
\lambda(\mathcal F')\otimes\lambda(\mathcal F)^{-1}
\simeq\det Q_+\otimes(\det Q_-)^{-1}.
}
\tag{16}
$$

It is a line isomorphism, not a nonzero pairing of the specific cap sections and not an estimate on their Quillen norms.

There is a finite-dimensional obstruction map when the ordinary operator is invertible. In this case $H^0(\mathcal F)=H^1(\mathcal F)=0$, and the first sequence gives an isomorphism

$$
\delta_-:Q_-\overset{\sim}{\longrightarrow}H^1(\mathcal P).
$$

The second sequence gives

$$
0\longrightarrow H^0(\mathcal F')
\longrightarrow Q_+\overset{\delta_+}{\longrightarrow}
H^1(\mathcal P)
\longrightarrow H^1(\mathcal F')
\longrightarrow0.
$$

Thus the $r$-dimensional map

$$
\boxed{
M_{E,v,S}:=\delta_-^{-1}\delta_+:Q_+\longrightarrow Q_-,
\qquad
\ker M_{E,v,S}\simeq H^0(\mathcal F')
}
\tag{17}
$$

contains the complete modified kernel information. At the trivial input (3), its kernel has dimension $r$, hence $M_{E,v,S}=0$ for every $v$. For the stable modification in (10), its kernel has dimension one. This connects the failure of the cap comparison to an actual finite-dimensional rank collapse, rather than only to an unspecified normalization.

The inverse in (17) is a cohomological isomorphism at the particular invertible input. There is no claim that its Hilbert-space norm is uniformly bounded as the exterior changes. Nor is an arbitrary choice of metrics on $Q_\pm$ identified with the physical boundary Gram. Those are precisely quantitative data that the holomorphic sequence does not determine.

## Stable cap with a prescribed exterior

The unrestricted smooth cap problem has a positive answer. Fix even $N$, a nontrivial torus spin line $S$, a disk $D\subset X$, and a smooth SU($N$) connection $A_{\rm ext}$ on a neighborhood of the closed exterior $X\setminus D$. Let $w$ be a smooth nonnegative function supported in $D$ which is positive somewhere. Then there is a smooth flux-one PSU($N$) connection $A_*$ which agrees with this actual exterior connection and satisfies

$$
\boxed{
\dim_{\mathbb C}(\ker D_{A_*},J)=1,
\qquad C_{A_*}(w)>0.
}
\tag{18}
$$

Here agreement retains an explicit exterior SU($N$) identification, including its determinant trivialization, rather than only equality after an unspecified PSU($N$) transformation.

Choose nested disks so that an open exterior $U$ containing $X\setminus D$ and an annular collar is inside the domain of $A_{\rm ext}$. Its associated holomorphic bundle is denoted $E_{\rm ext}$. Choose a point $p$ inside the removed disk and a stable bundle $F$ of rank $N$, degree one, and

$$
\det F=\mathcal O_X(p).
\tag{19}
$$

Such a stable bundle exists by the coprime elliptic classification already used above. The open Riemann surface $U$ is Stein and has the homotopy type of a graph. The Oka–Grauert principle consequently makes every holomorphic vector bundle on $U$ trivial, so there is a holomorphic isomorphism

$$
\phi_0:E_{\rm ext}\longrightarrow F|_U.
\tag{20}
$$

The single-surface triviality theorem is the result of [Grauert, *Analytische Faserungen über holomorph-vollständigen Räumen*](https://doi.org/10.1007/BF01351803), explicitly recalled in [Forstnerič, §2](https://link.springer.com/article/10.1007/s40627-025-00189-7#Sec2). No parameter-dependent trivialization theorem is needed here.

The determinant can be fixed exactly. Let $\sigma$ be the canonical section of $\mathcal O_X(p)$, which is nonzero on $U$, and use the given trivialization of $\det E_{\rm ext}$. Then

$$
\det\phi_0=f\sigma,\qquad f\in\mathcal O^*(U).
$$

In a holomorphic trivialization of $E_{\rm ext}$, the automorphism $\operatorname{diag}(f^{-1},1,\ldots,1)$ changes $\phi_0$ to an isomorphism $\phi$ with

$$
\det\phi=\sigma.
\tag{21}
$$

Let $H_{\rm ext}$ be the given Hermitian metric. Define $H_F=\phi_*H_{\rm ext}$ on a neighborhood of $X\setminus D$ and extend it smoothly and positively across the disk, using an interior metric and a partition of unity on a smaller annular collar. By uniqueness of the Chern connection, the Chern connection of $(F,H_F)$ is exactly the transported $A_{\rm ext}$ on the exterior. The determinant identification in (21) is also unitary and parallel there. The projective connection thus has flux one from (19), while the exterior SU($N$) data are retained under the specified identification. The cap action is finite because the completed connection is smooth on the compact torus; no exterior-uniform action estimate is asserted.

Since $N$ is even, the stable bundle satisfies $F\otimes S\simeq F$. Its space of holomorphic homomorphisms to $F\otimes S$ is one-dimensional, and any nonzero homomorphism is an isomorphism between stable bundles. It is therefore nowhere zero on $X$. Its trace vanishes because $H^0(S)=0$. Thus it is the unique chiral adjoint zero mode, and it has nonzero pointwise norm everywhere for the chosen smooth metric. The squared-minor formula gives

$$
C_{A_*}(w)=C_{A_*}(1)\langle u,wu\rangle>0,
\tag{22}
$$

where the nonzero-spectrum factor $C_{A_*}(1)$ is positive in the prescribed component orientation. This proves (18). Unique continuation would also give the needed positivity on the open set where $w>0$; the stable-bundle isomorphism proves the stronger nowhere-zero statement.

The construction includes the free exterior used in (8). It avoids that obstruction because the holomorphic isomorphism (20) is unrestricted on the punctured surface. It is not required to extend across $p$ with the single elementary divisor in (2). The resulting local connection can change the global holomorphic type beyond the single-modification family. This distinction is essential.

## Consequence for conditional integration

Fix one smooth exterior $\eta$ as above. Suppose its flux-one conditional cap measure has the following properties:

* The inserted amplitude is defined, nonnegative, and continuous at the completion $A_*$ in the topology used for support.
* Every neighborhood of $A_*$ in that topology has positive conditional measure.
* The inserted cap integral is finite.

Then (22) and continuity give a neighborhood $\mathcal V_\eta$ and a number $c_\eta>0$ with $C_A(w)\geq c_\eta$ on $\mathcal V_\eta$. Hence the actual scalar cap integral satisfies

$$
\boxed{
F_1^D(\eta)
=\int C_A(w)\,d\mu_1^\eta(A)
\geq c_\eta\,\mu_1^\eta(\mathcal V_\eta)>0.
}
\tag{23}
$$

If the ordinary conditional amplitude obeys $0<F_0(\eta)<\infty$, this proves a strictly positive ratio at that particular exterior. It does not bound that ratio uniformly. The holomorphic frame, the interpolated metric, the nonzero-spectrum factor, the local zero-mode weight, and the neighborhood probability can all depend on the entire exterior.

For a compact family of full exterior data, a uniform version follows only after establishing the corresponding continuity and support bounds. One sufficient formulation is that $F_1^D$ is positive and lower semicontinuous on that compact family and $F_0$ is bounded above there. The ratio then has a positive lower bound wherever $F_0>0$. Compactness of collar values alone is not such a statement: the construction solves a holomorphic extension problem on the whole punctured torus, and does not bound its frame from local collar regularity.

For the rough Yang–Mills law, positive probability of a smooth connection itself is not required and generally would be the wrong assertion. What is required is positivity of its neighborhoods in an enhanced topology in which the *inserted* amplitude has the stated continuity. Neither ordinary uninserted convergence nor abstract support of the unenhanced gauge law proves these hypotheses. The subsequent [rough holomorphic cap theorem](rough-holomorphic-cap.md) extends the kernel and local-mass construction to compatible $C^{-\epsilon}$ exterior charts with $\epsilon<1/2$, including identification with the closed Dirac kernel. Its finite nonzero-spectrum normalization and conditional enhanced-law support remain explicit requirements.

## Implication for the cap route

The primitive-flux comparison needs more than a degree-changing Hecke operation and its determinant-line isomorphism. Even a perfectly controlled positive Quillen conversion factor cannot turn (8) into a nonzero cofactor or prevent (13) from tending to zero. A successful transport must also create and control the rank-$N-2$ part of the obstruction map (17), or replace the pointwise transport by a lower bound after sufficiently rich cap integration. The complementary [sphere cap selection theorem](sphere-cap-selection.md) identifies the missing affine boundary channel; the present argument displays a smooth torus family in which the proposed elementary transport cannot supply its required cofactor.

The stable criterion (10) indicates one enlargement, and the unrestricted completion theorem (18) proves that every fixed smooth torus exterior actually admits a positive local cofactor. The remaining physical target is a quantitative lower bound on the relevant inserted minor together with the probability of its cap neighborhood on a set carrying uniformly positive ordinary fermion-weighted exterior measure. Holomorphic stability supplies pointwise existence, but does not supply those uniform bounds. In particular, the all-rank zero in (8) is a failure of the restricted elementary surgery mechanism, not a counterexample to the spectral sine-law proposition or to the unrestricted averaged cap criterion.
