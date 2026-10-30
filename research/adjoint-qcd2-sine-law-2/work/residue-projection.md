# A logarithmic obstruction to the residue-projection graph bound

Date: 2026-10-29. Status: a concrete obstruction in the actual SU(2) massless current Hamiltonian, with an interior holonomy localization and exact neutral-center reconstruction. For every fixed integer $r\geq3$, projecting the nonzero oscillator number onto one residue class can turn a normalized positive amplitude with $O(g^2L)$ reference energy and Hamiltonian graph norm into a bridge output with energy at least $c_rg^2L\log(gL)$. The mode-two bridge does not remove this logarithm. Thus the operator estimate used for the robust parity argument cannot be transferred unchanged to these residue projections. This is not a counterexample to the research proposition, to the exact residue-support penalty, or to a possible approximate residue-support exclusion proved by another method.

## The estimate being tested

Use the fixed Ramond current frame on the open SU(2) alcove. Put

$$
s=g^2L,\qquad h_L=H_{0,L}^{\mathrm{loc}}-E_*(L),\qquad
\mathcal N_{\mathrm{osc}}=\sum_{n\geq1,a}F_{-n}^aF_n^a,
\tag{1}
$$

and fix

$$
p_a=\mathbf1_{\{\mathcal N_{\mathrm{osc}}=a\pmod r\}},
\qquad r\geq3.
\tag{2}
$$

The zero-mode spin is excluded from this number operator. Let $\mathcal B_2$ be the finite-CAR completely positive bridge of [mass-saturation.md](mass-saturation.md):

$$
B_2^a=-i\epsilon^{abc}F_0^bF_2^c,
\qquad
\mathcal B_2(Z)=\sum_a\left(B_2^aZB_2^{a\dagger}
+B_2^{a\dagger}ZB_2^a\right).
\tag{3}
$$

For a fixed smooth nonnegative interior holonomy cutoff $\chi$, consider

$$
\mathcal A_rX=\chi\,\mathcal B_2(p_aXp_a).
\tag{4}
$$

The proposed extension of the parity argument would bound

$$
\|h_L\mathcal A_rX\|\leq C_{\chi,r}s
\tag{5}
$$

on normalized inputs with $\mathcal R_g[X]\leq Cs$ and $\|h_LX\|\leq Cs$, with constants independent of $L\geq g^{-1}$. The construction below violates (5), already at any fixed $g>0$. All comparison scalars use the physical local convention at reference scale $g$.

## A normalized thermal input

In the Ramond realization of $V_\rho$, separate the two-dimensional zero spin and the three complex fermions at each positive mode. The oscillator grade is

$$
K=\sum_{n\geq1}n\mathcal N_n,
\qquad L_0=K+h_\rho I.
$$

Fix $\tau>0$, set $t=\tau/(gL)$, and define

$$
X_t=Z_t^{-1/2}e^{-tK},
\qquad
Z_t=\operatorname{Tr}e^{-2tK}
=2\prod_{n\geq1}(1+e^{-2tn})^3.
\tag{6}
$$

Thus $X_t\geq0$ and $\|X_t\|_2=1$. Its squared amplitude is the product state with occupation probability

$$
f_n=\frac1{1+e^{2tn}}
\tag{7}
$$

for each color at mode $n$. The harmless primary weight cancels from (6). Write $R=t^{-1}$; throughout the argument $R\asymp gL$, and constants may depend on $\tau$ and the fixed residue modulus $r$.

The exact thermal current identity from [current-gluing-response.md](current-gluing-response.md), in the chosen fixed current normalization, is

$$
\sum_a\|[J_n^a,X_t]\|_2^2
=\kappa d\,n\tanh(tn/2)
\leq C\min\{n^2/R,n\},
\qquad d=3.
\tag{8}
$$

The finite CAR calculation below is independent of the convention-dependent constant $\kappa d$. The low positive current form through a fixed physical scale is $O(s)$ by (8). Thermal grade moments satisfy

$$
\operatorname{Tr}(X_t^2K)=O(R^2),
\qquad
\operatorname{Tr}(X_t^2K^2)=O(R^4),
\tag{9}
$$

which follow directly by summing independent Bernoulli occupations. The free energy and its norm are consequently $O(R^2/L)=O(s)$. The fixed smooth reference energy differs from the physical free comparison by a bounded $O(s)$ quadratic correction. A fixed smooth radial bump therefore gives $\mathcal R_g=O(s)$.

## Uniform Hamiltonian graph norm of the input

For completeness, the stronger operator estimate needed in (5) follows from the Gaussian structure, rather than from an unspecified constant in a fixed-$t$ current-domain bound.

The normalized Ramond boundary amplitude $X_t\otimes I$ is a fermionic Gaussian vector. Use its thermofield Bogoliubov transformation to identify it with a vacuum $\Omega_t$. This transformation preserves physical spatial momentum. A vector-current mode is a quadratic CAR operator of the form

$$
Q_n=d\Gamma(A_n)+\frac12\left(a^\dagger B_na^\dagger
+a\widetilde B_na\right),
\tag{10}
$$

with the appropriate adjoint relation between $n$ and $-n$. There is no scalar current expectation. The original one-particle current matrix is a color matrix times a Fourier shift, so unitary Bogoliubov conjugation gives

$$
\|A_n\|_{\mathrm{op}}\leq C.
$$

Let $b_n$ be the norm of its two-particle creation kernel, absorbing the fixed antisymmetric-tensor normalization. Equation (8) gives

$$
b_n^2\leq C\min\{n^2/R,n\}.
\tag{11}
$$

Acting with $Q_{-n}Q_n$ on $\Omega_t$ produces only vacuum, two-particle and four-particle components. On a compact regular holonomy interval, every hard electric coefficient is bounded by $Cs/n^2$; the finitely many remaining coefficients are bounded by $C_I s$. The zero-mode vector charges annihilate $X_t$.

The two-particle component contains $A_{-n}$ acting on $B_n$. Its summed norm is bounded by

$$
C\sum_{n\geq1}\frac{s}{n^2}b_n
\leq Cs\frac{1+\log R}{\sqrt R}
\leq Cs,
\qquad R\geq1.
\tag{12}
$$

For the four-particle component, retain the ordered tensor product before antisymmetrization. The kernel $B_n$ has fixed total physical momentum $n$, up to the common sign convention for $Q_n$. Hence the tensors $B_{-n}\otimes B_n$ for different positive $n$ are orthogonal by the momentum of the first pair. Fermionic antisymmetrization is a bounded projection, so it cannot invalidate the bound

$$
\begin{aligned}
\left\|\sum_{n\geq1}\frac{s}{n^2}
B_{-n}\wedge B_n\right\|^2
&\leq C\sum_{n\geq1}\frac{s^2}{n^4}b_n^4\\
&\leq C\left[
\sum_{n\leq R}\frac{s^2}{R^2}
+\sum_{n>R}\frac{s^2}{n^2}\right]
\leq C\frac{s^2}{R}.
\end{aligned}
\tag{13}
$$

A finite color sum changes only the constant. Orthogonality is used before the wedge projection; the individual four-particle vectors after antisymmetrization need not be mutually orthogonal. A triangle bound on their norms would instead produce a false ultraviolet logarithm.

The vacuum component is the renormalized thermal energy. It is $O(s)$ by the thermal formula in current-gluing-response.md: the local scalar conversion cancels the circumference logarithm in the current-vacuum subtraction. Uniformity on a compact holonomy interval follows because the root-kernel correction is $O(n^{-3})$ and the scalar contraction is at most $Cn$. The free part is controlled by (9), and a fixed radial bump has rotor norm $O(s)$.

Equations (12)–(13) also prove norm convergence of the non-vacuum ultraviolet tails at every fixed $L$. Together with the convergent scalar subtraction, they identify the resulting vector with the closed form's Hamiltonian action. Thus the bumped amplitude belongs to the actual operator domain and obeys

$$
\|h_L(fX_t)\|\leq C_f s,
\qquad
\mathcal R_g[fX_t]\leq C_f s.
\tag{14}
$$

Here $f$ is any fixed normalized smooth bump supported in a regular alcove interval. Holonomy-dependent one-chiral free zero-current terms are also bounded by (9), uniformly on that interval. No unrenormalized Coulomb norm has been inserted into (14).

## Conditioning oscillator number costs a logarithm

The residue condition has a simple uniform product-state estimate. For $\zeta=e^{2\pi i/r}$ and $j\not\equiv0\pmod r$,

$$
\left|\operatorname{Tr}\left(X_t^2\zeta^{j\mathcal N_{\mathrm{osc}}}\right)\right|
=\prod_{n\geq1}|1-f_n+f_n\zeta^j|^3
\leq e^{-c_rR}.
\tag{15}
$$

There are order $R$ modes with occupation probabilities bounded away from zero and one. Removing mode two and any fixed number of individual color oscillators preserves the same estimate, with changed constants. Fourier inversion therefore makes every residue probability $1/r+O(e^{-c_rR})$, uniformly after those removals.

For example, one color component of the pair-annihilation part of $J_n$ is

$$
C_n^3=-i\sum_{j=1}^{n-1}F_{n-j}^1F_j^2.
\tag{16}
$$

It lowers $\mathcal N_{\mathrm{osc}}$ by two. In a diagonal occupation state, distinct summands in $(C_n^3)^\dagger C_n^3$ have zero cross expectation. If $6\leq n\leq\eta R$ for a fixed sufficiently small $\eta>0$, each relevant occupation probability is bounded below by a positive constant. Conditioning on one residue changes the remaining-oscillator probability by only the uniformly controlled factor in (15). Thus

$$
\operatorname{Tr}\left(X_t^2p_a(C_n^3)^\dagger C_n^3\right)
\geq c_rn.
\tag{17}
$$

For $r\geq3$, the two terms of $[C_n^3,X_tp_a]$ occupy different ordered residue blocks. Their Hilbert–Schmidt inner product vanishes. The number-preserving current terms occupy a third type of block. Consequently the pair-annihilation contribution cannot recover the thermal cancellation in (8).

This already explains the logarithm for the bare projection. The next finite-factor calculation shows that the subsequent bridge does not erase it.

## The mode-two empty corner survives the bridge

Separate the zero spin and mode two from the remaining oscillators, denoted by $\mathscr R$. Put

$$
X_t=X_{t,\mathrm f}\otimes X_{t,\mathscr R},
\qquad
X_{t,\mathrm f}
=\frac{I_2}{\sqrt2}\otimes
\frac{e^{-2t\mathcal N_2}}{(1+e^{-4t})^{3/2}},
\tag{18}
$$

where $X_{t,\mathscr R}$ is normalized. Let $Q_0=I_2\otimes|0\rangle_2\langle0|$ project the finite factor onto mode-two occupation zero. Only the annihilation Kraus operator $B_2^a$ can end in that occupation; its input has $\mathcal N_2=1$. The zero-spin identity

$$
\sum_a(B_2^aB_2^{a\dagger}+B_2^{a\dagger}B_2^a)
=3I-\sigma\cdot\mathsf j_2
$$

from mass-saturation.md reduces to $\sum_aB_2^aB_2^{a\dagger}=3I$ on $Q_0$. Therefore, exactly,

$$
\boxed{
Q_0\mathcal B_2(p_aX_tp_a)Q_0
=b_t\,Q_0\otimes X_{t,\mathscr R}p^{\mathscr R}_{a-1},
\qquad
b_t=\frac{3e^{-2t}}{\sqrt2(1+e^{-4t})^{3/2}}.
}
\tag{19}
$$

In particular $b_t\to3/4$, so this corner has a nonzero coefficient uniformly for large $L$. Oscillator Klein factors cancel in this diagonal corner because the remaining thermal amplitude and residue projector commute with their parity.

The entire bridge output is diagonal in $\mathcal N_2$. For $n\geq6$, compressing its current commutator to $Q_0$ removes current terms that touch mode two. In (16), omit $j=2$ and $j=n-2$ and write the remaining pair annihilator as $\widehat C_n^3$. It still has $n-3$ terms. It acts only on $\mathscr R$, and (15) gives

$$
\operatorname{Tr}\left(
X_{t,\mathscr R}^2p^{\mathscr R}_{a-1}
(\widehat C_n^3)^\dagger\widehat C_n^3\right)
\geq c_rn,
\qquad 6\leq n\leq\eta R.
\tag{20}
$$

One can isolate this contribution by Hilbert–Schmidt orthogonal projections: first onto the finite-factor corner $Q_0$, then onto the zero-spin identity, and finally onto the ordered remaining-number residue block $(a-3,a-1)$. The number-preserving current part has a different residue change. The zero-mode–fermion part has a traceless zero-spin matrix and is removed by the second projection. Thus there is no cancellation, including when $r=3$. Equations (19)–(20) imply

$$
\boxed{
\|[J_n^3,\mathcal B_2(p_aX_tp_a)]\|_2^2
\geq c_r n,
\qquad6\leq n\leq\eta R.
}
\tag{21}
$$

The lower bound uses the Cartan color alone, whose nonzero Fourier electric kernel has no holonomy shift. It does not rely on a root-mode pole.

## The actual positive low form retains the logarithm

The stability estimate of [bulk-mass-bound.md](bulk-mass-bound.md) retains the low positive Coulomb form $V_{<,0}^+$ and gives

$$
h_L[W]\geq V_{<,0}^+[W]-Cs\|W\|^2.
\tag{22}
$$

Choose $\eta$ so that the indices in (21) lie below its fixed physical splitting scale. For a nonzero fixed product of radial cutoffs $\chi f$, (21) yields

$$
V_{<,0}^+[\chi f\mathcal B_2(p_aX_tp_a)]
\geq c_{r,\chi,f}s\sum_{n=6}^{\lfloor\eta R\rfloor}\frac1n
\geq c_{r,\chi,f}s\log R-C_{r,\chi,f}s.
\tag{23}
$$

The output norm is bounded uniformly because $p_a$ is a projection and $\mathcal B_2$ is a fixed bounded superoperator. Its norm also stays away from zero by (19) and the residue probabilities. Equation (22) therefore gives

$$
\boxed{
h_L[\chi f\mathcal B_2(p_aX_tp_a)]
\geq c_{r,\chi,f}s\log R-C_{r,\chi,f}s.
}
\tag{24}
$$

This logarithm comes from the increasing number of modes with *small physical momentum*. It is present in a retained positive form and survives the common scalar convention. It is not the ultraviolet logarithm subtracted from every state.

At each fixed $L$, these amplitudes have finite form energy. Their operator-domain membership can also be obtained by writing $p_a$ as a finite Fourier sum of $e^{2\pi ij\mathcal N_{\mathrm{osc}}/r}$: the resulting thermal amplitudes are Gaussian vectors with occupation-dependent phases. Their high current pair kernels have $b_n^2=O_t(n)$, sufficient for the ultraviolet two- and four-particle convergence used in (12)–(13). The finite-CAR bridge and the interior cutoff preserve the operator domain by the bounded Ward-commutator argument used for the parity bridge. Constants in this fixed-$L$ statement need not be uniform in $L$.

In particular, Cauchy–Schwarz against the output itself and (24) show

$$
\|h_L\chi f\mathcal B_2(p_aX_tp_a)\|
\geq c_{r,\chi,f}s\log R-C_{r,\chi,f}s.
\tag{25}
$$

Even without the last operator-domain observation, (24) would contradict any proposed bound (5) that includes operator-domain preservation, since that bound would imply an $O(s)$ form expectation for this bounded-norm output.

## Neutral holonomy reconstruction

The construction can be placed in the actual neutral sector. Choose a regular interval $I$ whose affine-center image $\mathcal CI$ is disjoint, and a nonnegative normalized smooth bump $f$ supported in $I$. The center preserves the cone and commutes with $H_{0,L}^{\mathrm{loc}}$. Hence

$$
\Psi_{t,L}=\frac{fX_t+\mathcal C(fX_t)}{\sqrt2}
\tag{26}
$$

is a normalized positive current-center-neutral amplitude. Residual Cartan neutrality follows from the color-invariant thermal factor. Interior reconstruction and the established wall-capacity closure give the inherited gauge domain. Since the two supports are disjoint, (14) and center symmetry give

$$
\mathcal R_g[\Psi_{t,L}]\leq Cs,
\qquad
\|h_L\Psi_{t,L}\|\leq Cs.
\tag{27}
$$

Choose a fixed interior $\chi$ equal to one on $\operatorname{supp}f$ and zero on $\mathcal CI$. Then $\mathcal A_r\Psi_{t,L}$ is precisely the first-patch output of (24), divided by $\sqrt2$. It violates (5) on normalized positive neutral inputs. If desired, project this output back to the neutral sector. Its two center images have disjoint holonomy supports, so the same logarithmic energy lower bound and graph-norm growth persist after normalization. For a general nonzero interior cutoff, the unprojected graph bound already fails by retaining the contribution from a patch on which that cutoff is nonzero.

## Consequence for the support argument

The parity case is special: its current commutator contains only the bounded zero-mode–fermion bridge. A number-residue projection with $r\geq3$ also interrupts the pair-annihilation current, and the resulting low-momentum contributions accumulate logarithmically.

The example disproves the uniform projection/bridge graph estimate on the broad bounded-energy-density input class (27). These inputs have a fixed bounded excess density; they have not been shown to be tangent or to arise from a nearly ground-state sequence with arbitrarily small excess density. Thus the example does not disprove an approximate-support exclusion restricted to that smaller class. It shows that such an exclusion needs an additional low-current cancellation or ground-state estimate, rather than the parity proof's general operator bound. The exact residue-support variational exclusion and the research proposition are unchanged.
