# Equal-time oscillator factorization and its curvature

Date: 2026-10-29. Status: an exact Bogoliubov square factorization of the nonzero-mode equal-time current form, a proof that its proposed oscillator vacuum cannot exist, and an explicit negative commutator-curvature example on the actual current image of a Gauss singlet. Two positive Casimir compensation identities are isolated. These results do not establish or refute the physical bulk gap; they identify the operator estimate missing from an Abelian oscillator argument.

## Vector and axial current algebra

Use two commuting chiral affine algebras $J_n,K_n$ at level $k$, with $(J_n^a)^\dagger=J_{-n}^a$. Put

$$
Q_n^a=J_n^a+K_{-n}^a,\qquad
P_n^a=J_n^a-K_{-n}^a.
$$

Their exact equal-time brackets are

$$
[Q_n^a,Q_m^b]=if^{ab}{}_cQ_{n+m}^c,\qquad
[P_n^a,P_m^b]=if^{ab}{}_cQ_{n+m}^c,
$$

$$
[Q_n^a,P_m^b]
=if^{ab}{}_cP_{n+m}^c+2kn\delta^{ab}\delta_{n,-m}.
\tag{1}
$$

The central term has the expected canonical role, but the structure-current term is not a scalar correction. The color trace removes it only in diagonal traces, not as an operator matrix.

For clarity, first freeze the holonomy at zero and display only the nonzero current modes. The full reduced Hamiltonian also has the free zero-mode Casimirs, the holonomy potential, and the covariant electric rotor. Those terms are not being omitted from the physical problem; the following identities test whether the oscillator argument for its displayed current part can be used.

## Exact modewise square factorization

After the common vacuum contraction is subtracted, the $n>0$ current summand has the form

$$
H_n=(f+b_n)\mathcal N_n+b_n\mathcal P_n,
$$

$$
\mathcal N_n=\sum_a(J_{-n}^aJ_n^a+K_{-n}^aK_n^a),\qquad
\mathcal P_n=\sum_a(J_{-n}^aK_{-n}^a+K_n^aJ_n^a),
\qquad b_n=\beta/n^2,
\tag{2}
$$

where $f,\beta>0$. In the level-$N$, long-root-length-two normalization of bulk-gap.md, the inherited coefficients are $f=2\pi/[L(k+h^\vee)]$ and $\beta=g^2L/(8\pi^2)$, with $k=h^\vee=N$. Keeping $f,\beta$ explicit avoids a change of current normalization.

Define

$$
\gamma_n=\sqrt{f(f+2b_n)},\qquad
u_n^2-v_n^2=1,\qquad
\gamma_n(u_n^2+v_n^2)=f+b_n,\qquad
2\gamma_nu_nv_n=b_n,
$$

and

$$
A_n^a=u_nJ_n^a+v_nK_{-n}^a,\qquad
B_n^a=u_nK_n^a+v_nJ_{-n}^a.
$$

Then, on the finite-current core,

$$
\boxed{\quad
H_n=\gamma_n\sum_a(A_n^{a\dagger}A_n^a+B_n^{a\dagger}B_n^a)
-2kd\,n\gamma_nv_n^2,
\qquad d=\dim G.
\quad}
\tag{3}
$$

This identity does not replace the affine algebra by independent bosons. It follows by expanding the squares and using the exact diagonal color commutator $[J_n^a,J_{-n}^a]=kn$.

The scalar sum in (3) converges at fixed $L$:

$$
2n\gamma_nv_n^2=n(f+b_n-\gamma_n)=O(n^{-3}).
$$

Thus the factorization supplies a genuine square lower bound in the same fixed-circle subtraction convention. Its scalar lower bound need not equal the interacting ground energy.

Writing $\mu^2=2\beta/f$ gives the mixing ratio

$$
t_n=\frac{v_n}{u_n}
=\frac{\sqrt{n^2+\mu^2}-n}{\sqrt{n^2+\mu^2}+n}
=\exp[-2\operatorname{arsinh}(n/\mu)].
\tag{4}
$$

The Abelian frequencies would be proportional to $kn\gamma_n$, which has a positive limit of order $g$ as $n/L\to0$. Equation (3) alone does not make these the non-Abelian excitation energies.

## The first two modes already forbid a common oscillator vacuum

Suppose a nonzero finite-energy vector obeyed $A_n^a\psi=0$ for all positive $n$ and all colors. Then $J_n^a\psi=-t_nK_{-n}^a\psi$. The current algebra gives

$$
[A_n^a,A_m^b]\psi
=if^{ab}{}_c\,u_nu_m(t_nt_m-t_{n+m})K_{-n-m}^c\psi.
\tag{5}
$$

For $x,y>0$, strict concavity gives
$\operatorname{arsinh}x+\operatorname{arsinh}y>\operatorname{arsinh}(x+y)$. Hence

$$
t_nt_m<t_{n+m}\qquad(n,m>0,\ g>0).
\tag{6}
$$

Take $n=m=1$. If all $A_1^a$ and $A_2^a$ annihilated $\psi$, (5), the simplicity of the Lie algebra, and (6) would force $K_{-2}^c\psi=0$ for every color. But

$$
\sum_c\|K_{-2}^c\psi\|^2
=\sum_c\|K_2^c\psi\|^2+2kd\|\psi\|^2
\tag{7}
$$

makes that impossible. The argument may be read as a weak commutator identity against finite-grade test vectors, so it does not assume a finite-energy vector has two current derivatives.

Thus no normalized finite-energy vector saturates all the oscillator squares. The interacting ground-state energy cannot be obtained by simply taking the scalar in (3), and an excitation bound cannot be read off from its Abelian frequencies.

This is also an exact explanation of the special role of the regularized current-gluing family in current-gluing-response.md. Its ratios are exponential, $t_n=e^{-\tau n}$, and therefore satisfy the affine compatibility condition $t_{n+m}=t_nt_m$. The ratios that diagonalize the energy in (4) do not. Their discrepancy becomes small for fixed $n,m$ at large $\mu$,

$$
\log\frac{t_nt_m}{t_{n+m}}
=-\frac{nm(n+m)}{\mu^3}+O_{n,m}(\mu^{-5}),
$$

but this is not uniform over the physical band containing order $gL$ modes.

## Exact Weitzenböck terms

The annihilator span is not closed under brackets. Inverting the two-mode Bogoliubov map rewrites the commutator as

$$
[A_n^a,A_m^b]=if^{ab}{}_c
\left[
(u_nu_mu_{n+m}-v_nv_mv_{n+m})A_{n+m}^c
+u_nu_mu_{n+m}(t_nt_m-t_{n+m})B_{n+m}^{c\dagger}
\right].
\tag{8}
$$

The second term is a creator. A purely annihilator Lie-algebra complex therefore does not follow from this factorization.

For a finite set of modes, introduce auxiliary fermions $c_i$ and
$\mathscr Q=\sum_i c_i^\dagger D_i$, where $D_i$ are the appropriately weighted $A$ and $B$ operators. The exact square of $\mathscr D=\mathscr Q+\mathscr Q^\dagger$ is

$$
\mathscr D^2
=\sum_iD_i^\dagger D_i
+\sum_{i,j}c_i^\dagger c_j[D_i,D_j^\dagger]
+\frac12\sum_{i,j}c_i^\dagger c_j^\dagger[D_i,D_j]
+\frac12\sum_{i,j}c_ic_j[D_i^\dagger,D_j^\dagger].
\tag{9}
$$

Both the mixed commutator matrix and the two-creator curvature matter. Equation (8) shows that $\mathscr Q^2$ is nonzero. Dropping these terms is not a Weitzenböck estimate for the original Hamiltonian.

## Mixed curvature and Gauss law

At one mode, define the color matrix

$$
M_A^{ab}=[A_n^a,A_n^{b\dagger}]
=kn\delta^{ab}+if^{ab}{}_c(u_n^2J_0^c+v_n^2K_0^c).
\tag{10}
$$

Let $T^c$ be the adjoint matrices, $(T^c)_{ab}=-if^{cab}$. Then
$M_A=kn-T\cdot(u_n^2J_0+v_n^2K_0)$.

If $\psi$ is a total-color singlet, $\xi^a=A_n^a\psi$ obeys the combined constraint

$$
(T+J_0+K_0)\xi=0.
\tag{11}
$$

The auxiliary color index is therefore essential. On this actual current-output bundle,

$$
M_A=kn+v_n^2C_{\mathrm{adj}}-T\cdot J_0
=kn+(v_n^2+\tfrac12)C_{\mathrm{adj}}
+\tfrac12(C_J-C_K).
\tag{12}
$$

It follows that

$$
\boxed{
M_A+\tfrac12C_K
=kn+(v_n^2+\tfrac12)C_{\mathrm{adj}}+\tfrac12C_J
\geq kn+(v_n^2+\tfrac12)C_{\mathrm{adj}}.
}
\tag{13}
$$

This is a positive compensation identity, but it uses the *chiral* Casimir $C_K$. The existing electric zero-mode bound controls $(J_0+K_0)^2$, which equals $C_{\mathrm{adj}}$ on (11) and does not grow with $C_K$.

Likewise,

$$
M_A+M_B=2kn+(u_n^2+v_n^2)C_{\mathrm{adj}}
\tag{14}
$$

on the same auxiliary vector. The $A$ and $B$ outputs of a physical state are generally different vectors, so (14) does not bound their separate curvatures. The full block matrix also has

$$
[A_n^a,B_n^{b\dagger}]
=iu_nv_nf^{ab}{}_c(J_{2n}^c+K_{-2n}^c),
$$

which cannot be replaced by its vanishing color trace.

## Explicit negative curvature on an actual current image

Use SU(2) physical normalization in this subsection:
$f^{abc}=\epsilon^{abc}$ and central term $n\delta^{ab}$, corresponding to affine level two. The Cartan generators have ordinary spin eigenvalues. Rescaling all currents by $\sqrt2$ restores the normalization above and leaves every sign below unchanged.

Let

$$
\Omega_q=\psi^+_{-1}\cdots\psi^+_{-q}|\uparrow\rangle,
\qquad j=q+\tfrac12,
\qquad \psi^\pm=(\psi^1\pm i\psi^2)/\sqrt2.
$$

This generates a horizontal spin-$j$ multiplet at grade $q(q+1)/2$. For $q\geq n$, one has $J_n^+\Omega_q=J_n^3\Omega_q=0$ and

$$
\sum_a\|J_n^a\Omega_q\|^2=j-n.
\tag{15}
$$

To see the last identity, $J_n^-$ removes a filled root mode $s>n$ and creates a neutral mode $s-n$, giving $q-n$ orthogonal unit-norm terms. The term $s=n$ leaves the Cartan zero mode, with squared norm $1/2$. The other two current components vanish by Pauli filling and the highest-weight condition. Thus $J_n$ maps this spin-$j$ irrep only to spin $j-1$.

Couple identical left and right spin-$j$ multiplets into a normalized singlet $\psi_j$, and put $\xi=A_n\psi_j$. Its $u_nJ_n\psi_j$ and $v_nK_{-n}\psi_j$ components have distinct pairs of affine grades, so their curvature cross term vanishes. On the first component, $T\cdot J_0=j-1$; on the second it is bounded below by $-j-1$. The component squared norms are $j-n$ and $j+2n$, the latter following from the central trace.

For $n=1$ and $w=v_1^2$, these facts give

$$
\boxed{
\langle\xi,M_A\xi\rangle
\leq-j^2+(3+9w+4w^2)j+2(w^2-1).
}
\tag{16}
$$

This is negative for sufficiently large half-integer $j$, for every fixed finite $w$. Already at $v=0$, $j=5/2$ gives $-3/4$.

Thus matrix positivity fails on the actual $A_n$-image of a total-color singlet, not only on an unrelated colored test vector. A fixed smooth gauge-coordinate factor gives admissible current-input sections. In the output bundle, the matter total Casimir is the adjoint Casimir, independent of $j$; a fixed radial factor likewise has derivative cost independent of $j$. Neither that rotor control nor the known total-charge estimate repairs (16) by a universal constant. Other free and nonzero-mode electric terms grow with $j$ and remain relevant; this example is not a low-energy or gapless-state construction.

## Scope for a genuine gap estimate

At a regular nonzero holonomy, the coefficients acquire covariant momentum shifts and the exact square completion can also produce convergent Cartan-charge drift terms. The same compatibility issue persists: a nonlinear function of $n+\alpha(h)/(2\pi)$ is not multiplicative under affine-root addition. The rotor and enhanced-stabilizer conditions must remain in any actual global estimate.

The color bound from bulk-gap.md controls a chiral Casimir by affine grade. It can absorb terms like (12) into an extensive stability bound after Young's inequality, but that procedure permits an $O(g^2L)$ scalar loss. It supplies no lower bound relative to the *interacting* ground energy. An identity such as (13) is useful only if the compensating chiral contribution is supplied with the required coefficient and with that ground-relative normalization.

The remaining constructive target is therefore a ground-dependent curvature or Dirichlet estimate, for example the KMS Poincaré inequality in bulk-gap.md. The exact factorization (3), affine obstruction (8), and compensation identity (13) specify which terms such an estimate must retain. They do not establish a uniform physical mass gap.

