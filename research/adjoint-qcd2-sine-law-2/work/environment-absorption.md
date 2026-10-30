# Absorbing the short color environment

Date: 2026-10-29. Status: the actual short environment can be consumed once, without a fresh reset or double counting, by a two-buffer equivariant isometry with a uniform free-energy bound. Simply promoting its relative gauge coordinate to a physical link does not complete the construction: it gives the wrong graph, and the unchanged environment has the wrong electric ultraviolet correlation for a standard open buffer. The remaining task is an actual electric-dressed interface, not another representation or free-energy estimate.

## The environment that is actually present

The [two-anchor construction](two-anchor-sewing.md) produces

$$
\mathcal H_{\mathrm e}=L^2(G)_{\mathrm{center}\,0}\otimes\mathcal F_\perp,
\tag{1}
$$

where the complementary fermions occupy a periodic circle of fixed length $b_{\mathrm e}=2\ell$. The endpoint actions are

$$
J_A=Q_\perp-L_Z,\qquad J_B=R_Z.
\tag{2}
$$

Its established source and free-energy bounds are

$$
\langle J_A^2+J_B^2\rangle\leq C_{N,m,g,\ell},
\qquad
\langle F_{\perp,m}\rangle\leq C_{N,m,g,\ell}.
\tag{3}
$$

The second estimate is unconditional. The [local encoding-energy calculation](local-encoding-energy.md), equation (18), obtains it from the positive covariance bound for CAR sewing and the source excitation densities. It does not assume that the state conditioned on a source irrep is translation invariant.

One must not first decompose the combined action (2), extract a source factor, and then tensor a second copy of the original $\mathcal F_\perp$ onto it. That would duplicate degrees of freedom. There is, however, a useful exact factorization that consumes the original fermions only once.

## Peter–Weyl before combining the charges

Decompose only the relative group coordinate:

$$
L^2(G)_{\mathrm{center}\,0}
\simeq\bigoplus_{\lambda:\,p(\lambda)=0}
V_\lambda^*\otimes V_\lambda.
$$

With the sign convention in (2), the first factor carries the left endpoint action and the second carries the right endpoint action. Hence

$$
\boxed{\quad
\mathcal H_{\mathrm e}
\simeq\bigoplus_{\lambda:\,p(\lambda)=0}
\bigl(V_\lambda^*\otimes\mathcal F_\perp\bigr)\otimes V_\lambda.
\quad}
\tag{4}
$$

The first parenthesis transforms under $G_A$, and the last factor under $G_B$. No source–fermion independence is assumed in (4). In particular,

$$
C_2(\lambda)=J_B^2
\tag{5}
$$

on each block, whereas $J_A^2$ also depends on the way $\lambda^*$ couples to the occupied environment fermions.

Let $\mathcal W_{\lambda^*}^A$ be the occupied-buffer isometry on a fixed-size workspace and $\iota_\lambda^B$ the prepared-multiplet isometry in a second fixed-size workspace. The block map

$$
\boxed{\quad
\mathcal A_\lambda
=\mathcal W_{\lambda^*}^A\otimes\iota_\lambda^B:
\bigl(V_\lambda^*\otimes\mathcal F_\perp\bigr)\otimes V_\lambda
\longrightarrow
\mathcal F_A\otimes\mathcal F_B
\quad}
\tag{6}
$$

is a genuine $G_A\times G_B$ intertwining isometry. The direct sum over $\lambda$ is also isometric. The occupied construction's marker orbitals retain the representation label, and inequivalent right-end irreps are orthogonal. A source multiplicity or any exterior entanglement is carried along unchanged.

Thus (6) consumes the original $\mathcal F_\perp$, transfers both endpoint representations, and removes $L^2(Z)$ without a crossed projection. It does not reset the occupied environment. After this transfer, only any retained gauge-singlet multiplicity may be traced. The target Gauss law is satisfied in both anchors because the complete endpoint representations have been transferred.

## A free-energy bound without conditional translation

For a workspace circle of fixed size, the occupied isometry satisfies the operator inequality established in local-encoding-energy.md, equation (10):

$$
\mathcal W_{\lambda^*}^{A\dagger}F_A\mathcal W_{\lambda^*}^A
\leq C_NF_{\perp,m}
+C_{N,m,\ell}\bigl[1+C_2(\lambda)\bigr].
\tag{7}
$$

This holds for arbitrary correlation between $\lambda$ and the occupied fermions. It follows from the global one-particle defect bound for an even unilateral shift,

$$
\|S_J^\dagger\epsilon_m S_J-\epsilon_m\|
\leq C(J/\ell+m),
$$

combined with Pauli filling on the fixed workspace and Young's inequality. No translation property of a source-conditioned state is used.

The fresh right-end multiplet obeys the same Casimir-linear preparation bound. Therefore the complete map (6) has

$$
\boxed{\quad
\mathcal A^\dagger(F_A+F_B)\mathcal A
\leq C_NF_{\perp,m}
+C_{N,m,\ell}\bigl[1+C_2(\lambda)\bigr].
\quad}
\tag{8}
$$

Equations (3), (5), and (8) give a uniform finite expectation of the output workspace free energy. This closes the norm and free-energy part of consuming the actual environment. The workspaces have fixed sizes, so retaining them as extra physical length is compatible with the shifted subadditivity criterion.

The statement in (8) is about the free excitation forms of the supplied workspaces. It does not equate their tensor-product vacuum with the vacuum correlations of a single reconnected physical circle.

## Why keeping the relative link is not sufficient

There is a superficially simpler alternative: retain $Z$ as a physical link of length $b$ and pay $(g^2b/2)R_Z^2$. Its expectation is indeed finite by (3). But the target already has two long arcs from anchor $A$ to anchor $B$. Keeping a third path $Z$ between those anchors gives a theta graph with two independent cycles, not the one-dimensional circle in the proposition.

An edge slide or gauge choice does not change this graph's cycle number. Turning the parallel path into two serial junction buffers requires splitting endpoint constraints or transferring its endpoint color factors. That is precisely the operation performed by (6); it cannot be replaced by a relabeling of the group coordinate.

Even apart from topology, assigning the link's finite Casimir cost does not account for the electric field obtained when its fermions are spread along a physical interval. That issue already appears in an abelian current component and has an explicit ultraviolet test.

## The electric test for unchanged environment absorption

Fix a short periodic workspace of length $b$ and truncate its nonzero current modes at $|n|\leq K$. Let

$$
\rho_K(x)=\frac1b\sum_{n\ne0}Q_ne^{ip_nx},
\qquad p_n=\frac{2\pi n}{b},
$$

and define the zero-mean periodic electric solution

$$
E_{P,K}(x)=\frac1b\sum_{n\ne0}\frac{Q_n}{ip_n}e^{ip_nx}.
\tag{9}
$$

In the color-invariant massive free vacuum, write
$v_m(n)=\langle Q_{-n}\cdot Q_n\rangle$. Its ultraviolet behavior is $v_m(n)=c_N|n|+o(|n|)$ with $c_N>0$. Orthogonality gives

$$
V_P(K):=\int_0^b dx\,\|E_{P,K}(x)\Omega_m\|^2
=\frac1b\sum_{n\ne0}\frac{v_m(n)}{p_n^2}
=\gamma_N b\log K+O(1).
\tag{10}
$$

Now reinterpret the same periodic fermion state as an open interval with a fixed finite boundary field $B$. Its axial Gauss solution is

$$
E_{B,K}(x)=B+\int_0^x\rho_K(y)\,dy
=B+E_{P,K}(x)-E_{P,K}(0).
\tag{11}
$$

For $B=0$ in the free vacuum, the zero spatial mean in (9) yields the exact identity

$$
\boxed{\quad
\int_0^b dx\,\|E_{B,K}(x)\Omega_m\|^2=2V_P(K).
\quad}
\tag{12}
$$

The ordinary bulk subtraction removes $V_P(K)$, not $2V_P(K)$. Thus the unchanged open-buffer interpretation leaves an additional positive $\gamma_N b\log K$ divergence. This is the same anchor term exhibited by the rank-one kernel in [screening-electric.md](screening-electric.md), but (12) makes its coefficient transparent.

The obstruction is not limited to an independent fresh vacuum. Suppose a joint source–fermion state has uniformly bounded massive workspace energy and $\langle B^2\rangle$. Its short-distance current contraction has the same leading central term. One can see this without assuming Gaussian statistics: decompose a smeared current into auxiliary current annihilators, creators, and the massive quadratic correction. The annihilation norm is bounded by the finite workspace energy; the creator norm differs by the central contraction. For a bounded step smearing, the correction is bounded on the same fixed-circle energy form. Thus the deviation from the leading vacuum norm is at most $O(\sqrt{\log K})$ at fixed energy.

The cross term involving $B$ in (11) is likewise only $O(\sqrt{\log K})$ by Cauchy–Schwarz. It cannot cancel the extra leading logarithm. A finite zero-mode charge adds only finite or subleading terms and does not change this conclusion.

The actual environment satisfies precisely the finite quantities in (3), with $B=R_Z$ in the naive open-buffer interpretation. Therefore keeping its state unchanged and declaring $Z$ to be a physical interval does not automatically put the result in the required renormalized electric form domain. The missing ingredient is the ultraviolet correlation between the boundary field and the current, not a bound on the isolated link Casimir.

## What a successful electric absorption must preserve

The appropriate interface variable is the covariant mean electric field, coupled to the centered current. For an actual buffer the exact decomposition is

$$
H_{E,\mathrm{buffer}}
=\frac{g^2b}{2}\,\overline E^{\,2}
+\frac{g^2}{2}\int dx\,dy\,
G_D(x,y)\rho(x)\cdot\rho(y),
\qquad
G_D(x,y)=\min(x,y)-\frac{xy}{b}.
\tag{13}
$$

The centered current form has the ordinary bulk subtraction. The fixed-size estimate in screening-electric.md gives, for arbitrary output states in its form domain,

$$
\left|\left\langle
\left[\frac{g^2}{2}\int G_D\rho\rho\right]_{\mathrm{sub}}
\right\rangle\right|
\leq C_{N,m,g,b}\langle F_m+1+Q_0^2\rangle.
\tag{14}
$$

Equations (3) and (8), together with intertwining of the endpoint charges, control this part for the prepared workspace output. The mean term in (13) is different. Reconstructing it by the sharp boundary prescription (11) fails by (12).

A sufficient actual output estimate is a norm bound of the form

$$
\sum_{a=A,B}
\|\overline E_a^{\mathrm{out}}\mathcal A\Psi\|^2
\leq C\left[
1+\langle F_{\perp,m}+J_A^2+J_B^2\rangle_\Psi
+\sum_{a=A,B}\|\overline E_a^{\mathrm{sewn}}\Psi\|^2
\right],
\tag{15}
$$

where the output means are those of the physical gauge reconstruction, not independently assigned operators. The inherited sewn means on the right have already been bounded by the smooth collar construction. A stronger intertwining-defect estimate between the two means would also suffice.

The physical free Hamiltonian at the new buffer interfaces must be compared in the same reconstruction. A sharp tensor insertion creates new fermion seams, even if each separate workspace has finite free excitation energy. A smooth CAR or equivalent vacuum-compatible identification is required; a color isometry alone does not provide it.

## Current conclusion

The short environment can be consumed once with exact norm, both endpoint gauge actions, and a uniform free-energy bound. This is a concrete improvement over requiring a fresh reset or translation-invariant conditional source blocks.

The direct alternative of simply retaining its gauge coordinate as a physical buffer does not finish the task: it leaves the wrong graph and, under the standard sharp axial identification, an additional electric logarithm. The two-workspace construction in this note would still require the vacuum-compatible reconstruction satisfying (15), its fermion interface estimate, and preservation of the long electric cores.

The final [local absorption channel](local-absorption-channel.md) instead decomposes the genuine combined environment representation, transfers only its two source factors into existing target collars, and traces the singlet multiplicity. Its companion free and electric estimates avoid adding independent physical workspaces and supply the joining theorem in [continuum-thermodynamic.md](continuum-thermodynamic.md). The direct-insertion obstruction above remains valid for the route it analyzes.

