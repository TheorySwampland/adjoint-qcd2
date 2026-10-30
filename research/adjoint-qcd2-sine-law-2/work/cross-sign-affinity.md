# Weighted cross-sign affinity and the remaining lower-bound problem

Date: 2026-10-30. Status: an exact SU(2) cross-form identity, with a controlled passage to the actual sign-reduced tangent construction. Both the current and radial couplings between opposite covariant-supercharge signs are negative reflected fermion Grams weighted by $(|G_+|+|G_-|)^{-2}$. The current inverse-square denominator cancels exactly, and the rotor supplies the neutral fermion zero mode. Cauchy–Schwarz controls the unweighted mass affinity from above, not from below. The weighted affinity is small on the constructed tangent branches, consistently with an unweighted affinity of order $gL$. No positive bulk lower bound or actual neutral zero-response tangent state is established.

## Opposite-sign blocks

Use the physical SU(2) normalization of [covariant-supercurrent.md](covariant-supercurrent.md):

$$
G_z=G_0-zF_0^3,
\qquad G_z^2=L_0-zJ_0^3+\frac{z^2}{2}-\frac1{16},
\qquad \kappa_L=\frac{g^2L}{8\pi^2}.
\tag{1}
$$

The radial form coefficient is $\kappa_L$. For a nonduplicated adjoint current pair with covariant frequency $\lambda_\nu$, the symmetric pair coefficient is $2\kappa_L/\lambda_\nu^2$. The pairs are $J_n^3$, $n>0$, and one root orientation $J_n^-$, $n\in\mathbb Z$. Their Ward identity is

$$
[J_\nu,G_z]=\lambda_\nu F_\nu.
\tag{2}
$$

Let $P_+(z),P_-(z)$ be the positive and negative spectral projections of $G_z$. Initially work on a finite spectral core in the regular alcove and remove the one-dimensional crossing line near $z=1/2$. There the projections are differentiable. Let

$$
A=P_+AP_+\geq0,
\qquad B=P_-BP_-\geq0,
\qquad [A,L_0]=[A,J_0^3]=[B,L_0]=[B,J_0^3]=0.
\tag{3}
$$

The last conditions imply $[A,G_z]=[B,G_z]=0$ on their sign blocks, since $G_z^2$ is scalar on each grade/Cartan block. In particular $AB=0$ pointwise and $\langle A,B\rangle=0$. All traces below include the Haar-weighted holonomy integral when appropriate.

For an operator from the negative to the positive sign space define the positive Sylvester operator and its inverse,

$$
\mathcal S_z(T)=|G_+|T+T|G_-|,
\qquad
\mathcal S_z^{-1}(F)
=\int_0^\infty e^{-t|G_+|}F e^{-t|G_-|}\,dt.
\tag{4}
$$

On spectral entries with positive magnitudes $u,v$, this divides by $u+v$. Put

$$
T_\nu=\mathcal S_z^{-1}(P_+F_\nu P_-),
\qquad \widetilde T_\nu=\mathcal S_z^{-1}(P_+F_\nu^\dagger P_-),
\qquad
T_0=\mathcal S_z^{-1}(P_+F_0^3P_-).
\tag{5}
$$

The opposite-sign block of (2) and the derivative $G_z'=-F_0^3$ give

$$
P_+J_\nu P_-=-\lambda_\nu T_\nu,
\qquad
P_+P_+'P_-=-T_0.
\tag{6}
$$

The adjoint current orientation has the opposite coefficient sign, irrelevant after taking its Gram square. These formulas retain the covariant root shift, including at soft walls.

## The exact cross form

Every one-chiral anticommutator term has zero cross form between $A$ and $B$: cyclicity puts the product $AB$ next to its coefficient. This includes the free term and the Cartan normal-ordering drift. Common scalar terms vanish as well.

For the radial part, differentiate the support relations in (3). The diagonal derivative blocks have disjoint supports. The two off-diagonal derivative blocks give

$$
\boxed{
\operatorname{Tr}(A'B')
=-2\operatorname{Tr}(A P_+'B P_+')
=-2\|A^{1/2}T_0B^{1/2}\|_2^2.
}
\tag{7}
$$

There is no integration-by-parts or Haar-drift remainder in this identity; the Haar density simply multiplies it.

An adjoint current pair has cross form

$$
-\frac{2\kappa_L}{\lambda_\nu^2}
\left[\operatorname{Tr}(A J_\nu B J_\nu^\dagger)
+\operatorname{Tr}(A J_\nu^\dagger B J_\nu)\right].
$$

Substitution of (6) cancels the covariant denominator. Define the complete weighted affinity

$$
\begin{aligned}
\mathcal W_L(A,B)=\int J(z)\,dz\Bigl[
&\|A^{1/2}T_0B^{1/2}\|_2^2\\
&+\sum_\nu\bigl(
\|A^{1/2}T_\nu B^{1/2}\|_2^2
+\|A^{1/2}\widetilde T_\nu B^{1/2}\|_2^2
\bigr)\Bigr].
\end{aligned}
\tag{8}
$$

Then

$$
\boxed{
-\mathfrak q_{L,0}(A,B)
=2\kappa_L\mathcal W_L(A,B)\geq0.
}
\tag{9}
$$

The same identity holds with the ground energy subtracted because $\langle A,B\rangle=0$. The rotor term is essential: it supplies precisely the neutral zero mode absent from the inverse-derivative electric kernel.

First prove (9) with finitely many current pairs and on the regular spectral core. Every displayed weighted term is nonnegative. The inherited current-form closure then identifies their increasing sum with the finite cross form. This establishes the weighted sum without requiring an unregularized full mass expectation of an arbitrary form vector. For a physical band $Q$, insert its nonnegative weights to obtain $0\leq\mathcal W_{Q,L}\leq\mathcal W_L$.

If the center exchanges $A$ and $B$, their diagonal energies and norms coincide. Put $N_L=\|A\|^2+\|B\|^2$ and $V_\pm=(A\pm B)/\sqrt{N_L}$. Their center characters are $\pm1$, and

$$
\boxed{
q_{L,0}[V_-]-q_{L,0}[V_+]
=\frac{8\kappa_L}{N_L}\mathcal W_L(A,B)\geq0.
}
\tag{10}
$$

This is a precise energy comparison. It contains no positive lower bound for the right side.

## Passage to the actual tangent branches

The smooth instrument of [sign-coherence.md](sign-coherence.md) produces physical positive branches $Y_+,Y_-$ exchanged by the center, with norm squared $1/2$ each and total excess energy $o(g^2L)$. Its only overlap is on the fixed one-dimensional crossing line $P_v$ near $z=1/2$.

The crossing cannot be removed merely from a Hilbert–Schmidt norm estimate. Start instead from the allowed positive heat smoothing of the tangent input, so $\|h_LX\|\leq\eta_Lg^2L$ with $\eta_L\to0$. The weak fixed-low-grade test used in equations (40)–(44) of sign-coherence.md, on a fixed interior cutoff $\chi$ around the crossing, gives

$$
\mathcal R_g[\chi P_vX]
\leq Cg^2L\left[(1+\eta_L)\sqrt{p_0(X)}+p_0(X)\right]
=o(g^2L).
\tag{11}
$$

The estimate follows from the bounded low-to-high current-jump map on that patch, the residual term, and the radial IMS term. On $P_v$ the instrument is multiplication by a fixed smooth scalar function, so the same estimate holds for its branch components.

Cutting those components off in a fixed neighborhood of the crossing therefore changes branch energies and their cross form by $o(g^2L)$. The fixed-band mass density changes by $O_Q(\sqrt{p_0(X)})=o(1)$, using the $O(QL)$ norm of the band source. Use center-symmetric cutoffs so the two resulting sharp branches $A_L,B_L$ remain exchanged by the center. Their total squared norm tends to one, both remain tangent, and (9) applies. This passage does not assert that an arbitrary sharp spectral projector preserves the physical operator domain.

Positivity of $h_L$ bounds the cross form by the geometric mean of the branch excesses. Consequently the actual tangent construction implies only

$$
\boxed{
\mathcal W_L(A_L,B_L)=o(1),
\qquad
\mathcal W_{Q,L}(A_L,B_L)=o(1)
\quad\text{at every fixed physical band}.
}
\tag{12}
$$

Equivalently their weighted cross energy is $o(g^2L)$. This does not make the unweighted cross mass density zero: the inverse-supercharge weight itself decreases with the occupied grade.

## What Cauchy–Schwarz actually controls

On a fixed physical band, use the positive pair measure determined by the two sign blocks and each fermion mode:

$$
d\nu_{Q,L}(u,v)
=\sum_{F\ {m in\ band}}
\operatorname{Tr}\bigl(A E_u F E_{-v}B F^\dagger\bigr),
\qquad u,v>0.
\tag{13}
$$

The notation includes adjoint orientations, physical band weights and holonomy integration. Since $A,B$ commute with $G_z$, each summand is nonnegative. Its three moments are

$$
\Gamma_{Q,L}=\int d\nu_{Q,L},
\qquad
\mathcal W_{Q,L}=\int\frac{d\nu_{Q,L}}{(u+v)^2},
\qquad
\mathcal M_{Q,L}=\int(u+v)^2\,d\nu_{Q,L}.
\tag{14}
$$

Here $\Gamma_{Q,L}$ is the unweighted cross mass affinity, in the normalization of (8). Cauchy–Schwarz gives

$$
\boxed{\Gamma_{Q,L}^{\,2}\leq\mathcal W_{Q,L}\mathcal M_{Q,L}.}
\tag{15}
$$

Its direction is an **upper** bound on the unweighted affinity from the weighted one and a moment. It cannot supply the desired lower bound.

The positive moment can be bounded using only the existing occupation estimate. For one mode, $[G_z^2,F_\lambda]=-\lambda F_\lambda$, so a nonzero spectral block obeys $|u^2-v^2|=|\lambda|$. Apply Hilbert–Schmidt Cauchy–Schwarz to its $A,B$ factors and use $(u+v)^2\leq2(u^2+v^2)$. The CAR norm bound then gives

$$
\mathcal M_{Q,L}
\leq C\left[D_Q E_G+\sum_{\lambda\ {m in\ band}}|\lambda|\right],
\quad
E_G=\operatorname{Tr}[(A^2+B^2)G_z^2],
\quad D_Q\leq C(QL+1).
\tag{16}
$$

The branches have bounded reference-energy density, so $E_G=O((gL)^2)$. At fixed $Q/g$, (16) is $O((gL)^3)$ after fixing the dimensionless normalization. Thus an unweighted affinity $\Gamma_{Q,L}\asymp gL$ is consistent with

$$
\mathcal W_{Q,L}\asymp\frac1{gL},
\qquad
2\kappa_L\mathcal W_{Q,L}\asymp g.
\tag{17}
$$

A finite total energy splitting is subextensive. It is fully compatible with (12) and a nonzero bulk mass response. Replacing the inverse-grade weight in (9) by a fixed constant would erase exactly this scale separation.

There is a valid two-cutoff reconstruction inequality. Let $\mathcal W_{Q,L}^{<R}$ be the contribution from $u^2+v^2<R^2$. On its complement, $(u+v)^2\geq R^2$, so

$$
\boxed{
\Gamma_{Q,L}\geq
R^2\left(\mathcal W_{Q,L}-\mathcal W_{Q,L}^{<R}\right).
}
\tag{18}
$$

Taking $R$ of order $gL$ would be useful if there were both a positive lower bound of order $(gL)^{-1}$ for the weighted affinity and a sufficiently small low-pair contribution. Neither follows from mean occupation, fixed-grade escape, or the tangent equation alone. The required concentration concerns the **pair measure (13)**, not just the one-point density $A^2+B^2$.

## A finite-matrix check of the moment inference

The distinction can be exhibited without invoking a gauge-theory counterexample. Let $\ell\to\infty$ and take a low two-dimensional block and a high sign/label block. Set

$$
G=\sqrt\ell\,Z\ \oplus\ \ell(Z\otimes I),
\qquad
F=X/\sqrt2\ \oplus\ (X\otimes I)/\sqrt2,
\qquad
C=X\ \oplus\ (X\otimes X).
$$

The matrices $X,Z$ here are Pauli matrices. They satisfy $F^2=I/2$, $CGC=-G$, $CFC=F$ and $\{G,F\}=0$. Choose

$$
A=\tfrac12|+\rangle\langle+|_{\rm low}
+\tfrac12|+,0\rangle\langle+,0|_{\rm high},
\qquad B=CAC.
\tag{19}
$$

Then $A+B$ is positive, center neutral, commutes with $G$, and has Hilbert–Schmidt norm one. Its mean $G^2$ is $(\ell+\ell^2)/2$, and every fixed low-$G^2$ probability vanishes. Nevertheless its full symmetrized fermion Gram is $1/4$, while the corresponding inverse-square-weighted Gram is $1/(16\ell)$. The high occupation is carried by a label whose opposite-center partner is not connected by $F$.

Thus a weighted mixing scale of order $1/\ell$, mean occupation of order $\ell^2$, center exchange and the CAR normalization do not by themselves force an unweighted Gram of order $\ell$. This example does not implement the affine current algebra, its central term, or the actual ground equation. It isolates the invalid moment inference; it is not a counterexample to the Hamiltonian or to a possible stronger dynamical inequality.

## Result boundary

The exact model-specific result is (9), together with its actual tangent interpretation (12). It identifies the complete radial/current cross coupling as a positive inverse-supercharge-weighted fermion affinity. The total current coherence discussed in occupation-coherence.md can be carried by same-sign current blocks; the relation $\{G,F\}=J$ weights those blocks differently and does not convert that coherence into a positive cross-sign fermion density.

To complete the nonvanishing route one needs a lower bound on the unweighted cross affinity, or both ingredients of (18) at the occupied physical scale. The present ground/tangent equations provide no such lower bound. The neutral sign construction remains a candidate family with an undetermined cross mass response, rather than an actual zero-response tangent counterexample.
