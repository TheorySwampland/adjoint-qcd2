# True-ground root conductance and center rigidity

Date: 2026-10-29. Status: an exact ground-relative Dirichlet reduction for scalar charge/holonomy amplitudes, and an exact mass-defect formula for center-odd trial states. The conductances use the full faithful current ground, including all Heisenberg and parafermion components. They are not those of the minimal-charge compression. A one-dimensional Hardy criterion gives a quantitative target for charge-only amplitudes; the needed volume-uniform conductance bounds and the full internal-shape coercivity remain open.

## The actual ground blocks

At SU(2), the massless current ground is the faithful positive Hilbert–Schmidt field $X(z)$ from current-cone.md. Residual Cartan neutrality makes it block diagonal:

$$
X(z)=\bigoplus_{m\in\mathbb Z+1/2}X_m(z),
\qquad X_m(z)\geq0.
$$

Each block acts on the entire affine weight space, not just its state of smallest grade. Normalize

$$
\pi_m(z)=\operatorname{Tr}X_m(z)^2,
\qquad
\sum_m\int_0^1J(z)\pi_m(z)\,dz=1,
\qquad J(z)=4\sin^2(\pi z).
\tag{1}
$$

The radial coefficient is $\kappa_L=g^2L/(8\pi^2)$. On a compact regular subinterval, the current Hamiltonian has the normal-ordered form

$$
H_{\mathrm{cur}}=
-\kappa_LJ^{-1}\partial_zJ\partial_z
+\mathcal H_{\mathrm{diag}}(z)-\Phi_{\mathrm{root}}(z).
\tag{2}
$$

The diagonal part includes the free operator, all charge-preserving current terms, normal-ordering drifts and scalars. The root map is the sum of completely positive jumps between adjacent Cartan charges. For the orientation used in cartan-unfolding.md, its conductance between $m$ and $m-1$ is

$$
\boxed{
c_m(z)=\frac{g^2L}{4\pi^2}
\sum_{n\in\mathbb Z}\frac{
\operatorname{Tr}\!\left[
X_{m-1}(z)J_n^-X_m(z)J_n^{-\dagger}
\right]}{(n-z)^2}.
}
\tag{3}
$$

Every term is nonnegative, and the adjoint jump gives the same conductance in the reverse direction. All current images, including their excess-grade components, are retained.

On a compact regular subinterval the current-form bounds make these expressions legitimate on the ground energy domain. For formulas reaching a Weyl wall, use the inherited form closure and require the displayed weighted conductance integral to be finite. One must not assume that the two raw soft-current factors are separately integrable merely because their commutator is. Amplitude variations supported away from the walls provide an immediate form core for the identities below; admissible global variations follow by closure.

## Exact scalar-amplitude energy

Let $f_m(z)$ be bounded scalar amplitudes with the required gauge transitions and form integrability, and set

$$
Y_m(z)=f_m(z)X_m(z).
$$

The ground equation $H_{\mathrm{cur}}X=E_LX$ gives the exact identity

$$
\boxed{
\begin{split}
\langle Y,(H_{\mathrm{cur}}-E_L)Y\rangle
={}&\kappa_L\sum_m\int_0^1J\pi_m|\partial_zf_m|^2\,dz\\
&+\sum_m\int_0^1Jc_m|f_m-f_{m-1}|^2\,dz.
\end{split}
}
\tag{4}
$$

No thermal comparison is used. To derive it, subtract the ground equation paired with $|f_m|^2X_m$ from the quadratic form on $fX$. Radial integration by parts leaves only $\pi_m|\partial f_m|^2$; the cross term cancels because $\operatorname{Tr}(X_m\partial_zX_m)$ is real. Every charge-preserving fiber term cancels. An adjoint pair of root jumps leaves $c_m|f_m-f_{m-1}|^2$.

Normal-ordering scalars cancel in the same subtraction. The calculation can first be performed with a finite current set and compact regular holonomy support; the positive conductance expression and the established form limits then give (4). In particular, it does not split a logarithmically divergent raw electric norm into independent finite pieces.

The norm and ground overlap are

$$
\|Y\|^2=\sum_m\int J\pi_m|f_m|^2,
\qquad
\langle X,Y\rangle=\sum_m\int J\pi_mf_m.
\tag{5}
$$

Equation (4) is a concrete classical Dirichlet form inside the actual quantum energy form. It is a restriction, not a claim that the scalar-amplitude subspace is invariant under $H_{\mathrm{cur}}$. Variations of the internal block matrices remain outside it.

## Center-odd amplitudes are genuine charged trials

In unfolded coordinates $x=z-m$, the current center operation reflects $x$ and applies its inherited internal unitary. The ground is center even. Thus

$$
f_m(z)=F(z-m),\qquad F(-x)=-F(x),
\tag{6}
$$

produces a current-center-odd state whenever it is in the form domain. Keeping the neutral multiplicity vacuum then puts this trial in the nontrivial physical SU(2) sector. It is not a local adjoint screening operation; the center character is carried by the global amplitude.

A precise possible barrier is

$$
\mathcal E_L[f]\geq c\,g^2L\,\|fX\|^2
\tag{7}
$$

for all center-odd amplitudes, where $\mathcal E_L$ denotes the right side of (4). This is stronger than an ordinary particle-gap bound but concerns only this current-center sector. It is compatible with the physical massless ground degeneracy, which is supplied by the separate multiplicity space.

A broad charge distribution does not imply a small value of (4). The conductance $c_m$ is a current Gram form with its electric coefficient, not a probability of charge $m$. Large root transition matrix elements can make it much larger than $\pi_m$. Extensivity of the full ground energy does not separately bound the positive jump sum: the normal-ordered Hamiltonian contains a diagonal-current contribution minus that sum, and they may cancel.

For example, if $F$ varies on scale $w$ only within an interface set, (4) is bounded in terms of both the probability in that set and its **current conductance** divided by $w^2$. A width estimate for $\pi$ alone controls only the first quantity. No thermal width or conductance scaling of the actual ground is assumed here.

## A sharp charge-only criterion

For charge-only amplitudes, suppose the edge integrals are finite and define

$$
p_j=\int_0^1J(z)\pi_{j+1/2}(z)\,dz,
\qquad
a_j=\int_0^1J(z)c_{j+3/2}(z)\,dz,
\qquad j\in\mathbb Z.
$$

Then (4) becomes

$$
\mathcal E_{\mathrm{charge}}(f)
=\sum_{j\in\mathbb Z}a_j|f_{j+1}-f_j|^2,
\qquad
\|fX\|^2=\sum_jp_j|f_j|^2.
\tag{8}
$$

Center invariance gives $p_j=p_{-j}$ and $a_j=a_{-j-1}$. Center-odd amplitudes satisfy $f_{-j}=-f_j$, hence $f_0=0$. Set

$$
B_L=\sup_{n\geq1}
\left(\sum_{j\geq n}p_j\right)
\left(\sum_{j=0}^{n-1}\frac1{a_j}\right).
\tag{9}
$$

The weighted discrete Hardy inequality gives

$$
\boxed{
\frac1{4B_L}\leq
\inf_{\substack{f\ne0\\f_{-j}=-f_j}}
\frac{\mathcal E_{\mathrm{charge}}(f)}
{\sum_jp_j|f_j|^2}
\leq\frac1{B_L}.
}
\tag{10}
$$

See [Miclo, *An example of application of discrete Hardy's inequalities*, Proposition 1](https://perso.math.univ-toulouse.fr/miclo/files/2012/04/Hardy.pdf). The factor four arises from the half-line inequality with boundary value zero, applied to the two symmetric halves.

Thus $B_L=O((g^2L)^{-1})$ would prove the proposed extensive barrier for charge-only amplitudes. This is an exact capacity/resistance target involving the actual ground current Gram matrices. It does not require a global operator upper bound by a thermal density.

Equation (10) does not control amplitudes varying with $z$ or internal matrix directions. For those, the coupled form (4) and the full KMS form in bulk-gap.md are still needed. Infinite edge conductance also cannot be silently replaced by a finite birth–death rate; it means that the corresponding charge-only variation requires separate domain analysis.

## Exact mass defect of the charged amplitude

Include the fixed mass normalization in the following positive kernel. Let $F_r^a$ be the SU(2) current-factor fermion intertwiners of mass-matrix.md, and define

$$
b_{mm'}(z)=
\sum_{r,a}\operatorname{Tr}
\left[
X_m(z)F_{r;mm'}^aX_{m'}(z)F_{r;mm'}^{a\dagger}
\right].
\tag{11}
$$

After pairing conjugate modes, $b_{mm'}=b_{m'm}\geq0$. Fermion color permits only $m'-m=0,\pm1$. The nonnegative ultraviolet sum is finite after integration by the projected mass-form result in current-cone.md. Put $r_m=\sum_{m'}b_{mm'}$ and

$$
\mathcal M_L(X)=\sum_{m,m'}\int Jb_{mm'}.
$$

For real normalized $f$, $\|fX\|=1$, the corresponding quadratic mass functional is

$$
\mathcal M_L(fX)=\sum_{m,m'}\int Jb_{mm'}f_mf_{m'}.
$$

Its exact difference is

$$
\boxed{
\begin{split}
\mathcal M_L(X)-\mathcal M_L(fX)
={}&\sum_m\int Jr_m(1-f_m^2)\\
&+\frac12\sum_{m,m'}\int Jb_{mm'}(f_m-f_{m'})^2.
\end{split}
}
\tag{12}
$$

The neutral fermion channel contributes to the first term but not to the second. In the favorable multiplicity vacuum, the physical mass source has the negative of this CP functional, up to the common scalar, so (12) is precisely the increase in its first response.

For a sign-like profile, a small probability of the interface is insufficient to make (12) small: the relevant interface measure is $r_m$, and the crossing weights are $b_{mm'}$. A normalization adjustment can also change the first term away from the interface. Conversely, if both terms in (12) are $o(L)$ and (4) is $o(L)$, the construction gives a genuine charged sequence with the same first mass density as this neutral ground sequence.

That last statement is an exact trial-state diagnostic, not yet a counterexample to the sine law. The neutral finite-circle ground sequence must additionally realize the minimizing **bulk-first tangent** before such a charged sequence would force the two bulk slopes to agree. The existence of finite-circle derivatives alone does not identify that tangent class.

## The rigidity statement the tension needs

Within this amplitude family, a positive bulk coefficient requires a tradeoff preventing a center-odd normalized sequence from having both

$$
\frac{\mathcal E_L[f]}L\longrightarrow0,
\qquad
\frac{\mathcal M_L(X)-\mathcal M_L(fX)}L\longrightarrow0,
\tag{13}
$$

whenever the underlying neutral sequence realizes the minimizing bulk mass response. An extensive center barrier such as (7) would suffice, but is stronger than necessary. A weaker energy–mass tradeoff could also exclude (13).

There are therefore three distinct possible mechanisms: root/radial conductance gives an extensive current-center cost; the fermionic Gram measure forces an extensive mass loss at the sign interface; or the finite-circle ground is not the minimizing bulk tangent. None can be removed by assuming a broad thermal charge distribution.

The local modular-affinity and conditional-refresh criteria in [local-gram.md](local-gram.md) address a different part of this problem: they can bound a physical-width fermionic Gram form without controlling the entire chiral density. Those criteria do not by themselves establish (7), (10), or the tangent identification needed after (12).

The remaining task is now quantitative and ground relative: control the conductances in (3), the fermionic weights in (11), or the internal-shape contribution to the full form. The present identities preserve all root leakage and show exactly where such control enters.


## A counterexample to a global-spin angle bound

There is an exact obstruction to deriving the extensive current-center barrier only from global SU(2) conjugation and radial control. It does not use a thermal assumption about the interacting ground.

Work on the chiral dynamic Ramond module $V_\rho$ of SU(2)$_2$, in physical normalization $f^{abc}=\epsilon^{abc}$ and Cartan central coefficient one. Its three real fermions satisfy
$\{F_r^a,F_s^b\}=\delta^{ab}\delta_{r,-s}$. Define the free supercurrent and its zero mode by

$$
G(z)=-i:F^1F^2F^3:(z)=:J^3F^3:(z),\qquad G_0^\dagger=G_0.
$$

The canonical contractions give

$$
G(z)G(w)\sim\frac1{(z-w)^3}+\frac{2T(w)}{z-w},
\qquad
G(z)F^a(w)\sim\frac{J^a(w)}{z-w}.
$$

Thus, with chiral central charge $c=3/2$,

$$
[G_0,J_0^a]=0,\qquad
G_0^2=L_0-\frac1{16},\qquad
\{G_0,F_0^a\}=J_0^a.
\tag{14}
$$

These normalizations can also be checked in the zero-mode spinor:
$F_0^a=\sigma^a/\sqrt2$, $J_0^a=\sigma^a/2$ and
$G_0=I/(2\sqrt2)$. No interacting supercharge or supersymmetry assumption is made.

Let $S$ be the current-factor center implementer at the center-fixed holonomy. After the separate multiplicity Clifford sign is removed, its action is

$$
SF_n^3S^\dagger=F_n^3,\qquad
SJ_n^3S^\dagger=\delta_{n0}-J_n^3.
$$

The second identity is the Cartan charge shift from the charged-fermion spectral flow followed by Weyl reflection. Since $J^3$ and $F^3$ have no mutual contraction, it gives directly

$$
SG_0S^\dagger=F_0^3-G_0,\qquad
SL_0S^\dagger=L_0-J_0^3+\frac12.
\tag{15}
$$

For $\beta>0$, set

$$
C_\beta=G_0e^{-\beta L_0}.
$$

It is Hilbert–Schmidt and commutes exactly with every global SU(2) generator. The free Ramond character is

$$
Z(t)=\operatorname{Tr}e^{-tL_0}
=2e^{-3t/16}\prod_{n\geq1}(1+e^{-tn})^3.
\tag{16}
$$

Put $Q=J_0^3$ and $p_n=(1+e^{tn})^{-1}$. Independent charged-mode occupations give

$$
\langle L_0\rangle_t\asymp t^{-2},\qquad
\langle Q^2\rangle_t=\frac14+2\sum_{n\geq1}p_n(1-p_n)=O(t^{-1}),
$$

$$
\operatorname{Cov}_t(L_0,Q^2)
=2\sum_{n\geq1}n\,p_n(1-p_n)(1-2p_n)=O(t^{-2}).
\tag{17}
$$

Hence $\langle L_0Q^2\rangle_t=O(t^{-3})$. In particular,

$$
\|C_\beta\|_2^2
=\operatorname{Tr}(L_0-\tfrac1{16})e^{-2\beta L_0}
\asymp\beta^{-2}Z(2\beta).
\tag{18}
$$

To bound its center-even error, put $a=Q-\tfrac12$. Equations (15) imply $SaS^\dagger=-a$ and
$SG_0^2S^\dagger=G_0^2-a$. Since $G_0,L_0,Q$ commute,

$$
C_\beta+SC_\beta S^\dagger
=F_0^3e^{-\beta(L_0-a)}
+G_0e^{-\beta L_0}(1-e^{\beta a}).
$$

The first term has squared norm $Z(2\beta)/2$. Using
$|1-e^u|^2\leq u^2(1+e^{2u})$ and conjugating the second exponential by $S$ bounds the squared norm of the second term by

$$
\beta^2\operatorname{Tr}
\left(2G_0^2a^2-a^3\right)e^{-2\beta L_0}
=O(\beta^{-1}Z(2\beta)),
$$

where (17) and charge symmetry control the moments. Therefore

$$
\boxed{
\frac{\|C_\beta+SC_\beta S^\dagger\|_2^2}{\|C_\beta\|_2^2}
=O(\beta),\qquad
\frac{\operatorname{Re}\langle C_\beta,SC_\beta S^\dagger\rangle}
{\|C_\beta\|_2^2}
=-1+O(\beta).
}
\tag{19}
$$

This gives approximately center-odd vectors inside the exact global SU(2) commutant. Consequently there is no grade-independent $\delta>0$ for an inequality
$\operatorname{Re}\langle C,SCS^\dagger\rangle\geq-(1-\delta)\|C\|_2^2$
on that commutant. Finite-grade truncations approximate each $C_\beta$ in Hilbert–Schmidt norm while retaining global SU(2) invariance, so the obstruction is not an artifact of allowing an unnormalizable operator.

Equation (19) does not estimate the full Hamiltonian energy of this sequence. Nonzero-mode root currents and their renormalized contributions are still present. The vectors are also sign indefinite, so positivity of their mass Gram form cannot be inferred from the positivity of $X$.

There is a related exact covariant algebraic identity:

$$
Q_z=G_0-zF_0^3,\qquad
Q_z^2=L_0-zJ_0^3+\frac{z^2}{2}-\frac1{16},
\qquad
SQ_{1-z}S^\dagger=-Q_z.
\tag{20}
$$

Thus $Q_z$ is center odd and squares to the one-chiral covariant free expression. Controlling its full electric energy and mass defect would require a new ground-relative identity. Neither (20) nor the angle counterexample proves a low-energy charged tangent, an extensive barrier, or a counterexample to the sine law. It specifically rules out replacing the missing root-current coercivity by a uniform global-spin/center angle.


