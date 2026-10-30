# Rigidity of selected low-Gram support classes

Date: 2026-10-29. Status: a new actual gauge-domain energy tradeoff excludes **every exact oscillator-number residue support** in the SU(2) positive neutral current class, with a common positive density penalty independent of the modulus. This extends the fixed-parity result to a wider family of single-fermion error-detecting codes. A separate canonical-mixture argument removes mixed and non-translation-invariant scalar amplitudes from neutral minimization. Finally, an exact-ground local saturation lemma identifies the stronger property needed from actual current-heat paths: cone domination with a uniform normalized local branch, rather than an arbitrary Gaussian mixture or a compressed-current noise model. General growing-grade low-Gram saturation is not excluded; the particular fixed grade-three code is now excluded energetically by current-occupation.md. No bulk nonvanishing or sine profile is proved.

## Exact oscillator-number residue support

Work with the actual SU(2) massless current form, in the fixed Ramond alcove chart of [current-saturation.md](current-saturation.md). Let

$$
h_L=H_{0,L}^{\mathrm{loc}}-E_*(L),\qquad s=g^2L,
\qquad \mathcal N=\mathcal N_{\mathrm{osc}}.
$$

Fix an integer $r\geq2$ and a residue $a\in\mathbb Z/r\mathbb Z$, and define

$$
p_{a,r}=\mathbf1_{\mathcal N\equiv a\ ({\rm mod}\ r)}.
\tag{1}
$$

The input is a normalized positive physical current section $X$, with current-center character zero, satisfying

$$
X=p_{a,r}Xp_{a,r}\quad\text{almost everywhere in the alcove}.
\tag{2}
$$

No global center symmetry of $p_{a,r}$ is assumed. For $r>2$, this projector is not a bounded finite-CAR polynomial like the oscillator parity. That distinction does not affect the exact-support theorem: the proof applies a fixed finite-CAR bridge to the already admissible input, and never applies $p_{a,r}$ to an arbitrary form-domain vector.

For each positive current index $n$, the CAR expansion separates the three oscillator-number changes:

$$
J_n^b=D_{n,0}^b+B_n^b+D_{n,-2}^b,
\qquad
[\mathcal N,D_{n,0}^b]=0,
\quad[\mathcal N,B_n^b]=-B_n^b,
\quad[\mathcal N,D_{n,-2}^b]=-2D_{n,-2}^b.
\tag{3}
$$

Here $D_{n,0}$ is the number-preserving oscillator term, $D_{n,-2}$ annihilates two nonzero oscillators, and

$$
B_n^b=-i\epsilon^{bcd}F_0^cF_n^d
\tag{4}
$$

is the zero-mode bridge. The adjoint current has changes $0,+1,+2$. The zero Fourier currents preserve oscillator number.

Use the same mode-two completely positive bridge as before,

$$
T=\mathcal B_2(X)
=\sum_b\left(B_2^bXB_2^{b\dagger}+B_2^{b\dagger}XB_2^b\right).
\tag{5}
$$

It is block diagonal between the two output residue classes $a-1$ and $a+1$; these coincide only for $r=2$. Both are disjoint from the input class. Thus $T\geq0$ and $\langle X,T\rangle=0$.

The cross-current estimate survives at every modulus. In a positive-index jump $J_nXJ_n^\dagger$, the components in (3) have output residues $a,a-1,a-2$. For $r\geq3$ these are distinct. Every mixed term is off-diagonal between residue blocks and therefore has zero trace pairing with the block-diagonal $T$. At $r=2$, the changes $0,-2$ combine in residue $a$, disjoint from the support of $T$, while the change $-1$ remains isolated. The same argument applies to $J_n^\dagger XJ_n$ with residues $a,a+1,a+2$.

At $r=3$, the diagonal pair-annihilation term lands in $a+1$ and can overlap one block of $T$; its contribution is nonnegative before the negative current-jump coefficient, so it only strengthens the bound. This is why the overlap of those two residues does not create a cancellation. No assumption of diagonality in the full number operator is needed: arbitrary coherences within the chosen residue are allowed.

Consequently the mode-two term gives exactly the same negative cross form as the parity proof:

$$
q_{L,0}(X,T)
\leq-\frac{s}{36\pi^2}\|T\|^2.
\tag{6}
$$

The radial cross form vanishes because the fixed residue projectors are independent of holonomy, and the one-chiral anticommutator and scalar cross forms vanish by orthogonal support. All other completely positive current jumps contribute with the same favorable sign.

The estimates for $\mathcal B_2$ in current-saturation.md are independent of $r$:

$$
\|T\|\geq\frac18,
\qquad
\mathcal R_g[T]\leq C\bigl(\mathcal R_g[X]+s\bigr).
\tag{7}
$$

In particular the divided-soft-charge error is still controlled by weighted radial Hardy, because the applied bridge is the same bounded finite-CAR map. Center-project only the output and normalize,

$$
Y=\frac{P_{\mathcal C}T}{\|P_{\mathcal C}T\|},
\qquad P_{\mathcal C}=(I+\mathcal C)/2.
$$

Cone positivity gives $\|P_{\mathcal C}T\|\geq\|T\|/\sqrt2$, while center invariance of the input preserves both the zero overlap and the negative cross form. For $h_L[X]\leq s$, the same extensive comparison estimates give

$$
h_L[Y]\leq C_*s,
\qquad h_L(X,Y)\leq-\frac{s}{288\pi^2}.
\tag{8}
$$

Positivity on $X+tY$ then proves

$$
\boxed{
h_L[X]\geq\varepsilon_*g^2L,
\qquad L\geq g^{-1},
\qquad X=p_{a,r}Xp_{a,r},
\qquad r\geq2.
}
\tag{9}
$$

The constant $\varepsilon_*>0$ can be chosen **uniformly in $r$ and $a$**. Inputs with larger excess already satisfy the inequality after decreasing $\varepsilon_*\leq1$. This is an actual density-energy tradeoff for a family of exact low-Gram supports, not a statement about a trial-state comparator or a frozen holonomy.

## Why the result is not yet a general code theorem

The code (1) kills compression of every nonzero single oscillator, because it changes $\mathcal N$ by one. The new theorem rules out all such residue codes as tangent supports, including the number-modulo-three example previously used to show the weakness of a purely algebraic argument.

It does not cover the distinct grade-three code in [center-support.md](center-support.md). That code combines vectors with oscillator numbers one and two at the same **affine grade**. It is not contained in one residue of $\mathcal N$ for any $r\geq2$. Nor can (3) be repeated with affine-grade residues: all components of $J_n$ lower affine grade by the same $n$, so the interference terms then remain in the same block. A distinct positive-band argument in [occupation-coherence.md](occupation-coherence.md), equations (12)–(13), now excludes exact affine-grade residues with a uniform $g^2L\log(gL)$ excess, even when their mean grade and modulus grow. It does not use that failed bridge-interference argument.

A small mass Gram density also need not mean exact residue support. For $r\geq3$, applying $p_{a,r}$ to a general input introduces the pair-annihilation terms into $[J_n,p_{a,r}]$. Their number grows with $n$. The companion [residue-projection construction](residue-projection.md) makes the obstruction concrete: on normalized positive neutral inputs with bounded reference density and Hamiltonian graph norm of order $g^2L$, the projected bridge can have energy of order $g^2L\log(gL)$. Thus the uniform projection bound used for the robust parity theorem is false on that broader bounded-density class. A sharper restriction to actual near-ground inputs remains possible. The exact-support theorem (9) does not require this missing projection estimate.

The neutral-minimum distinction remains essential. Ruling out some zero-response branches is useful only insofar as it controls all candidates for a zero minimum. Conversely, constructing one zero-response branch would not show that the neutral minimum vanishes; the complete saturation alternative in [mass-saturation.md](mass-saturation.md) is much stronger.

## Canonical merging of positive current amplitudes

There is an exact reduction of the remaining scalar-current search class. Let $X_j(h)\geq0$ be positive scalar current amplitudes, with probabilities $p_j$, and define

$$
R(h)=\left[\sum_jp_jX_j(h)^2\right]^{1/2}.
\tag{10}
$$

If each amplitude is physical and current-center neutral, so is $R$. Its norm squared is the weighted mean of their norm squares. The Lieb joint-concavity and Hellinger argument already used in equations (R2), (G2) of mass-saturation.md gives

$$
\boxed{
q_{L,0}[R]\leq\sum_jp_jq_{L,0}[X_j],
\qquad
\Gamma_{Q,L}[R]\geq\sum_jp_j\Gamma_{Q,L}[X_j],
}
\tag{11}
$$

where $\Gamma_{Q,L}[X]=-m_Q[X\otimes I]\geq0$ is the scalar physical-band Gram pairing. The energy comparison retains the actual current, radial and scalar terms: the first two contract under the square-root-affinity map, and the one-chiral anticommutator terms are linear in $R^2$. The mass comparison follows by applying joint concavity to each bounded intertwiner mode and summing its nonnegative band weight. Finite mixtures followed by the closed-form limit cover probability averages.

Thus positive mixtures provide no smaller neutral scalar mass minimum than a single canonical positive amplitude at the same energy constraint. This is stronger than merely allowing density matrices in the tangent variational principle.

Apply (10) to the spatial-translation orbit. In the current chart, physical translation on a Cartan-neutral section acts by $X\mapsto e^{i\theta L_0}Xe^{-i\theta L_0}$. It preserves energy, and each intertwiner mode acquires only its Fourier phase, which cancels in the Gram pairing. Set

$$
R^2=\frac1{2\pi}\int_0^{2\pi}
 e^{i\theta L_0}X^2e^{-i\theta L_0}\,d\theta.
\tag{12}
$$

Then

$$
\boxed{
[R,L_0]=0,
\qquad h_L[R]\leq h_L[X],
\qquad \Gamma_{Q,L}[R]\geq\Gamma_{Q,L}[X]
\quad\text{for every }Q.
}
\tag{13}
$$

The center condition is retained. A center spectral flow changes $L_0$ by a scalar and a zero-mode Cartan current; the latter acts trivially by commutator on these physical sections. Equivalently spatial translations and the center commute on the original physical Hilbert space. The radial Hellinger estimate applies before the holonomy integral, so the averaging does not create a domain issue.

The neutral nonvanishing problem can therefore be restricted to single positive, center-neutral, **affine-grade-diagonal** scalar current amplitudes. At SU(2) this is an exact minimizing restriction; at higher rank it follows after the previously proved scalar reduction with factor $N-1$. This does not force their support to be a number-residue code, as the grade-three example demonstrates.

## Local saturation of a dominated actual heat branch

A stronger notion of support transport is available for actual positive heat paths. Let $X_L$ be the normalized positive current-factor ground. Current-ground uniqueness and spatial-translation invariance make its local physical-band Gram density independent of position. Denote that nonnegative density by

$$
\gamma_{Q,x}(X_L)
=\sum_b\operatorname{Tr}\!left[
X_L F_{Q,x}^bX_LF_{Q,x}^{b\dagger}\right],
\tag{14}
$$

with the inherited positive normalization and holonomy integral understood. The smeared chiral legs $F_{Q,x}^b$ are bounded at fixed physical $Q$, and integrating (14) over $x$ gives the integrated band Gram. Thus, under the zero-neutral-minimum hypothesis $\mu_0=0$,

$$
\gamma_{Q,x}(X_L)=\Gamma_{Q,L}(X_L)/L\longrightarrow0
\tag{15}
$$

at every fixed physical band. This is an equal-time positive pairing; it is not assumed that time filtering preserves the cone for an arbitrary auxiliary vector.

For positive amplitudes ordered pointwise as $0\leq Y_L\leq cX_L$, positivity of the local completely positive mass map gives

$$
\boxed{\gamma_{Q,x}(Y_L)\leq c^2\gamma_{Q,x}(X_L).}
\tag{16}
$$

The comparison follows by replacing each positive factor in the quadratic trace pairing in turn. If $\|Y_L\|^2\geq p>0$ and $c$ is uniform, its normalized local pairing also tends to zero. This conclusion remains localized at $x$ even if $Y_L$ is not translation invariant. It is stronger than the statement that a localized insertion has zero **spatially averaged** response. No separate tangent-energy bound for the auxiliary subamplitude is needed.

In particular, let $\mathcal T_L$ be a cone-positive submap of the actual heat operator,

$$
0\leq_{\mathscr P}\mathcal T_L
\leq_{\mathscr P}e^{-t h_L}.
$$

Since $e^{-t h_L}X_L=X_L$, its output $Y_L=\mathcal T_LX_L$ satisfies $0\leq Y_L\leq X_L$. A sufficient nonvanishing certificate would be

$$
\|\mathcal T_LX_L\|^2\geq p>0,
\qquad
\gamma_{Q,0}(\mathcal T_LX_L)
\geq b\|\mathcal T_LX_L\|^2,
\tag{17}
$$

uniformly in large $L$ at fixed $Q$. Equations (14)–(17) would imply $-\mu_0\geq bp>0$. For scale-covariant choices, $b$ has the physical order $g$.

Both requirements in (17) concern the **actual** cone heat flow. A positive representation by arbitrary Gaussian amplitudes is insufficient. Nor does the raw probability of a path event give the required Hilbert–Schmidt branch norm: path amplitudes have different sizes and nontrivial positive cross overlaps. This is the precise connection to the local/background-relative current-path problem in [gaussian-current.md](gaussian-current.md).

## Bounded jump removal and bounded perturbation

There is one setting where a volume-uniform branch norm is immediate. Suppose an actual removable jump decomposition is available,

$$
H_0=K-\Phi,
\qquad \Phi=\Phi^\dagger,
\qquad\Phi\geq_{\mathscr P}0,
\qquad \|\Phi\|\leq B,
\tag{18}
$$

with $B$ independent of $L$ and with the semigroup of $K$ cone preserving. Positive Duhamel expansion makes the no-jump vector

$$
Y_t=e^{-t(K-E_*)}X_L
$$

a subamplitude of $X_L$. Jensen's inequality for the spectral measure of $K-E_*$ in $X_L$ gives

$$
\boxed{
\|Y_t\|
\geq e^{-t\langle X_L,(K-E_*)X_L\rangle}
=e^{-t\langle X_L,\Phi X_L\rangle}
\geq e^{-tB}.
}
\tag{19}
$$

This supplies a genuine relative normalization bound without a bulk exponential loss. It does not establish the second condition in (17), or manufacture the decomposition (18).

In particular, a compressed finite-CAR current is generally **not** a removable positive subchannel of the corresponding full current. For a single Kraus operator, complete positivity of $\operatorname{Ad}_J-\operatorname{Ad}_B$ forces $B$ into the one-dimensional Kraus span of $J$; the rank-one Choi support gives this directly on finite blocks. For a family, a dominated channel's Kraus operators must lie in the actual family span. Replacing $J$ by its finite-band compression without controlling the exterior cross terms does not satisfy this condition. This is why the local controllability of the compressed even Clifford algebra does not by itself supply (18).

Adding a bounded cone-positive perturbation is easier but has a weaker localization consequence. For normalized $X$ and $\lambda\geq0$, let

$$
Z_t=\frac{e^{-t(h_L-\lambda\Phi_L)}X}
{\|e^{-t(h_L-\lambda\Phi_L)}X\|},
\qquad \Phi_L=\Phi_L^\dagger,
\quad\Phi_L\geq_{\mathscr P}0.
$$

Spectral monotonicity of the mean perturbed energy under its own imaginary-time evolution gives, for every $t\geq0$,

$$
\boxed{
h_L[Z_t]\leq h_L[X]+2\lambda\|\Phi_L\|.
}
\tag{20}
$$

Thus $\lambda\|\Phi_L\|=o(L)$ preserves the tangent energy condition, even for long heat time. For uniformly bounded local $\Phi_L$ and fixed $t$, its positive Duhamel terms inherit zero global Gram density under $\mu_0=0$. But $Z_t$ is not a subamplitude of the original ground, so (16) cannot be applied locally. An $O(1)$ response near the insertion remains compatible with a vanishing spatial density. A positive density of insertions has norm bound $O(L)$ and (20) gives no vanishing excess-density estimate at fixed strength.

The distinction between (18) and (20) is substantive: adding a new positive refresh map and removing an actual current jump are different operations. The first is an allowed variational construction; only the second presently gives the simple local dominated-branch normalization (19).

## Remaining mechanism

The new model-specific exclusion is (9), and the exact search-class reduction is (13). They leave general growing-grade center-compatible error-detecting supports. The known mixed-number grade-three code is outside the number-residue theorem, but current-occupation.md separately excludes that fixed-grade physical family with logarithmically diverging excess density. The physical-band saturation alternative must still be related to an actual current-energy penalty or to a witness satisfying (17).

The positive lower free-energy density established separately in [current-occupation.md](current-occupation.md) constrains the occupied current scale but is not itself a fermion Gram lower bound. Likewise the covariant-supercharge sign analysis in [supercharge-support.md](supercharge-support.md) records how center projection restores cross-sign pairing in its explicit thermal family; that comparator has not been identified with a minimizing tangent state.

No statement here replaces the actual current paths by arbitrary Gaussian mixtures, drops their fermion-overlap weights, infers a local chiral purification from a physical marginal, or upgrades zero response of one branch to zero neutral minimum. Establishing the uniform local branch estimate in (17), or a different general density-energy inequality, remains the next dynamical step.
