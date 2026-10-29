# Positive mass ordering with the raw SU2 flux label

Resolution update, 2026-10-29: the direct all-spacing fine-regulator inequality explored in this note is not needed for the completed [negative resolution](../output/counterexample.md). Exact Wilson ordering and the [uniform fine/coarse sector comparison](sector-form-limit.md) prove the required continuum limsup inequality. The calculations below preserve the alternative route and its limitations.

For the raw link-zero $N$-ality used in the input, an analytic strong-electric-coupling calculation selects sector $p=1$ at small positive mass in $\mathrm{SU}(2)$. This agrees with the positive-mass dimer orientation found separately in this exploration. It is a finite-cutoff result; it does not establish the ordering in the continuum sequence, where $ga\to0$.

The relevant integrated positivity conjecture is $-\operatorname{Tr}(Z_0e^{-\beta H(m)})\geq0$ at $m>0$, not positivity of the unshifted trace. A proof of that inequality for the exact regulator would immediately contradict the positive-tension conclusion of the input whenever the required limits exist. No such all-coupling proof has been obtained here.

## Center convention

Write $Z_0=(-1)^{2\ell_0}$ for the center action on link zero. Then the input's sector $p$ has $Z_0=(-1)^p$.

The original Hamiltonian paper defines its topological center generator by

$$
\mathcal U_n=(-1)^{(n+1)(N_c-1)}Z_n,
$$

so for $N_c=2$, $\mathcal U_0=-Z_0$; see [Dempsey et al., arXiv:2311.09334v2, equation (4.7)](https://arxiv.org/html/2311.09334v2#S4.SS2.SSS1). Its sector called $p=0$ has half-integer spins on even links and integer spins on odd links. This is the input's raw sector $p=1$.

The newer source and the input use a different overall center phase. The convention difference changes which sector the phrase neutral vacuum denotes. The following calculation labels sectors directly by $Z_0$, avoiding that terminology.

## Controlled small mass result at strong electric coupling

Set

$$
x=(ga)^{-2},\qquad \delta=ma,\qquad H=g^2a\,h,
$$

and write

$$
h=h_E+x\sum_j[1+(-1)^j\delta]B_j,
\qquad
h_E=\frac12\sum_jL_j^AL_j^A,
\qquad B_j=-\frac i2\chi_j^AU_j^{AB}\chi_{j+1}^B.
$$

At $x=0$, the lowest electric energy in either raw sector is $\epsilon_*=3M/16$. In sector one, its link spins are

$$
(\ell_0,\ell_1,\ldots)=(\tfrac12,0,\tfrac12,0,\ldots).
$$

The degeneracy is $2^{M/2}$, carried by gauge-singlet qubits. Let $P_1$ project onto this electric eigenspace. The exact projected bond action is

$$
P_1B_{2k}P_1=-\frac34\sigma_k^z,
\qquad P_1B_{2k+1}P_1=0.
$$

These are the elementary recoupling identities in [the original paper, equations (5.9)–(5.10)](https://arxiv.org/html/2311.09334v2#S5). The second identity holds because the odd bond changes its spin-zero link to spin one, leaving the lowest electric subspace.

For $|\delta|<1$, the first-order effective ground state is the unique state with every $\sigma_k^z=+1$. Consequently

$$
\epsilon_1(x,\delta)=\frac{3M}{16}-\frac{3M}{8}x(1+\delta)+O_M(x^2).
$$

One-site translation gives the exact identity $\epsilon_0(x,\delta)=\epsilon_1(x,-\delta)$, and hence

$$
\epsilon_1(x,\delta)-\epsilon_0(x,\delta)
=-\frac{3M}{4}x\delta+O_M(x^2\delta)
$$

uniformly for $\delta$ in a sufficiently small fixed interval around zero. The factor $\delta$ in the remainder follows from analyticity and the exact translation identity, rather than from subtracting two unrelated $O(x^2)$ bounds.

For each fixed even $M$, these expansions follow from bounded degenerate perturbation theory: $h_E$ has an isolated finite-dimensional lowest eigenspace, the bond perturbation is bounded, and its first-order ground eigenvalue is simple with a nonzero gap for $|\delta|<1$. No representation truncation or numerical diagonalization enters the argument.

Returning to physical units gives

$$
\boxed{
E_1(m)-E_0(m)
=-\frac{3M}{4}m\,[1+O_M((ga)^{-2})].
}
$$

Therefore for every fixed even $M$, sufficiently large $ga$ and sufficiently small positive $ma$, sector one lies strictly below sector zero. In particular,

$$
\partial_m E_1(0)=-\frac{3M}{8}+O_M((ga)^{-2}),
\qquad
\partial_m E_0(0)=+\frac{3M}{8}+O_M((ga)^{-2}).
$$

The positive sign printed for the leading condensate coefficient in equation (5.21) of the original paper conflicts with its own projected bond formula (5.9a) and the ground-state choice in (5.10). The calculation above uses the Hamiltonian and projected bond operator directly; it does not use that printed condensate sign.

The constants here may depend on $M$. More fundamentally, the desired continuum limit has $x\to\infty$, whereas this argument controls $x\to0$. Extrapolating its sign is not a proof.

## Exact trace reduction for the corrected orientation

Let $Z_p(\beta;m)=\operatorname{Tr}_{\mathcal H_p}e^{-\beta H(m)}$ and $W_1=Z_0-Z_1$. With the original center orientation,

$$
W'_1=\operatorname{Tr}((-Z_0)e^{-\beta H})=Z_1-Z_0.
$$

Thus

$$
W'_1\geq0\quad\Longleftrightarrow\quad Z_1\geq Z_0.
$$

If this holds for all sufficiently large $\beta$, then $E_1\leq E_0$. If it holds along the specified continuum sequence at every $L$ and small positive $m/g$, then any existing tension satisfies $T_{2,1}(m,g)\leq0$. This already excludes the proposition's strictly positive tension, whether or not the linear condensate is nonzero.

The translation symmetry implies only

$$
W'_1(-m)=-W'_1(m),\qquad W'_1(0)=0.
$$

It does not determine the sign at positive $m$. Likewise, the negative pointwise Trotter weights exhibited in [staggered-positivity.md](staggered-positivity.md) remain signed after multiplying an entire twisted sector by $-1$; that operation cannot replace a proof of the integrated inequality.

## Why the dimer endpoint does not prove the small mass sign

A finite-dimensional example isolates the limitation of concavity, spectral gaps, and mass-sign symmetry. Define two sector ground energies

$$
f_0(m)=-\sqrt{(m-2)^2+100}-\sqrt{(m+1)^2+0.01},
\qquad f_1(m)=f_0(-m).
$$

They are realized by two independent two-level Hamiltonians in each sector, each affine in $m$. They are analytic, strictly concave, and have nonzero within-sector gaps for all real $m$. Nevertheless,

$$
\left.\frac{d}{dm}(f_1-f_0)\right|_{0}
=2\left(\frac1{\sqrt{1.01}}-\frac2{\sqrt{104}}\right)>0,
$$

while

$$
\lim_{m\to+\infty}(f_1(m)-f_0(m))=-2<0.
$$

Thus the sector selected at large positive mass need not be selected at small positive mass, even with the exact exchange symmetry and no closing of a gap inside either sector. This is not a model of adjoint QCD. It shows why an ordering theorem or a controlled regulator matching is needed instead of an adiabatic assertion.

## Current boundary

The static fermion vacuum-line calculation in [holonomy-gluing.md](holonomy-gluing.md) gives a stronger calibration than the dimer endpoint alone. Its uniform positive-mass one-particle gap preserves the spin-lift monodromy when the weak bonds are continuously removed. This identifies the static vacuum-line center orientation without an adiabatic assumption about the interacting gauge theory. Coupling the quantum electric motion to all fermionic bands remains a separate problem.

An attempted exact comparison at $M=2$ did not close that problem. The gauge-invariant basis has adjacent link spins differing by $1/2$, and fixing fermion parity reduces each raw sector to a half-line Jacobi problem. Exchanging sectors swaps the two staggered hopping coefficients. The resulting diagonal differences are not sign definite along the half-line, while the off-diagonal strengths alternate. Thus neither an entrywise Perron comparison nor the direct min–max comparison used in this attempt orders the two operators. This records a failed route, not a claim that no more suitable comparison exists.

The microscopic raw-sector orientation is supported by the static vacuum line and by small mass at strong electric coupling. Neither result supplies the ground-energy inequality in the prescribed continuum sequence. The most decisive missing result remains positivity of the gauge-integrated twisted trace in the corrected orientation, or an equivalent variational/reflection inequality proving $E_1(m)\leq E_0(m)$ uniformly toward $ga=0$.

Status on 2026-10-29: the fixed-$M$ strong-electric small-mass ordering is established by perturbation theory. The all-coupling ordering and its continuum consequence are unresolved.
