# Ground-normalized primary pairing

Status: the exact current ground defines a legitimate unital completely positive Doob semigroup on bounded current observables. The fixed-band primary pairing becomes a positive two-leg functional whose total weight is conserved under that semigroup. Its conserved weight is precisely the unknown ground Gram. An actual packet-refreshed witness therefore requires increasing relative order amplification if the ground Gram density tends to zero. This calculation supplies no nondecaying lower bound for the cooled Gram and makes no imaginary-time monotonicity assumption.

The physical energy and cooled-state constructions in [primary-refresh-energy.md](primary-refresh-energy.md) and [refresh-cooling.md](refresh-cooling.md) are retained. In particular, the gauge domain and the scalar convention are not replaced by those of an auxiliary unconstrained matrix model.

## A bounded Doob transform despite the inverse density

Fix $N,L,g$. Let $X=X_L$ be the normalized faithful positive current ground, with

$$
h=H_{\mathrm{cur},L}^{\mathrm{loc}}-E_*(L)\geq0,
\qquad hX=0,\qquad S_s=e^{-sh}.
\tag{1}
$$

Let $\mathfrak A$ be the von Neumann algebra of bounded current-operator fields with the actual Cartan constraint and gauge transition law. Traces below include the holonomy integral. Define

$$
j_X(A)=X^{1/2}AX^{1/2},
\qquad
\omega_X(A)=\operatorname{Tr}(X^2A).
\tag{2}
$$

The inherited current semigroup is completely positive on these operator fields: its approximating current jumps are completely positive, its one-chiral evolution is a congruence, and its radial part is a positive operator-valued heat kernel. Their fixed matrix amplifications pass through the same closed-form construction.

For $0\leq A\leq cI$,

$$
0\leq S_sj_X(A)\leq cS_sX=cX.
$$

Faithfulness therefore defines a unique bounded positive operator field $T_s(A)$ through

$$
j_X(T_sA)=S_sj_X(A),\qquad 0\leq T_sA\leq cI.
\tag{3}
$$

This is the rigorous meaning of the formal expression
$X^{-1/2}S_s(X^{1/2}AX^{1/2})X^{-1/2}$.
It is defined by the order interval, not by asserting an unrestricted domain for multiplication by $X^{-1/2}$.

Applying the same argument at every finite matrix level proves that $T_s$ is unital and completely positive. It is normal: bounded increasing positive inputs converge after $j_X$ in Hilbert–Schmidt norm by domination by $cX$, and the heat map is Hilbert–Schmidt continuous. The semigroup law follows from (3).

The exact ground equation and Hilbert–Schmidt self-adjointness give

$$
\omega_X(T_sA)=\omega_X(A),
\qquad
\langle A,T_sB\rangle_X=\langle T_sA,B\rangle_X,
\tag{4}
$$

where

$$
\langle A,B\rangle_X
=\operatorname{Tr}(XA^\dagger XB)
=\langle j_X(A),j_X(B)\rangle_{\mathrm{HS}}.
$$

Thus this is the KMS-symmetric, ground-normalized semigroup of the actual current Hamiltonian. It retains the rotor and its gauge transitions as well as the current jumps.

## A positive two-leg primary functional

At a fixed physical band $Q$, write the scalar-current mass Gram as

$$
\Gamma_Q(Y)
=\sum_\mu\operatorname{Tr}(YF_\mu YF_\mu^\dagger),
\tag{5}
$$

where the bounded $F_\mu$ include the field intertwiners, color, Clifford-channel normalization, and positive covariant band weights. At fixed $L,Q$ the family can be chosen finite; a positive summable version gives the same statements. Define

$$
B_\mu=X^{1/2}F_\mu X^{1/2},
\qquad
\nu_Q(A\otimes B^{\mathrm{op}})
=\sum_\mu\operatorname{Tr}(A B_\mu B B_\mu^\dagger).
\tag{6}
$$

This is a positive functional. Indeed, left multiplication by $A$ and right multiplication by $B$ are commuting representations on the Hilbert–Schmidt space, and each summand in (6) is their vector functional with vector $B_\mu$. Hölder's inequality puts $B_\mu$ in Hilbert–Schmidt class.

The same construction with the single vector $X$ gives

$$
\nu_0(A\otimes B^{\mathrm{op}})
=\operatorname{Tr}(AXBX).
\tag{7}
$$

Their total weights are

$$
\boxed{\qquad
\nu_Q(I\otimes I)=\Gamma_Q(X),
\qquad
\nu_0(I\otimes I)=1.
\qquad}
\tag{8}
$$

The holonomy is shared between the two legs in (6), before integration. Consequently the functional need not be jointly normal on a tensor product with two independently distributed holonomy variables. A convenient precise setting is the maximal $C^*$ tensor product
$\mathfrak A\otimes_{\max}\mathfrak A^{\mathrm{op}}$, represented by the commuting left and right actions. The functionals are normal separately in each leg. Equivalently, first use finite current and gauge partitions, where the positive matrix construction is literal, and then retain the conditioned diagonal holonomy functional. No independent-gauge averaging is inserted.

## The primary weight is conserved

The unital completely positive maps $T_s$ and $T_s^{\mathrm{op}}$ give the product map on this tensor algebra. Put

$$
\nu_{Q,s}=\nu_Q\circ(T_s\otimes T_s^{\mathrm{op}}),
\qquad
\nu_{0,s}=\nu_0\circ(T_s\otimes T_s^{\mathrm{op}}).
\tag{9}
$$

They remain positive and

$$
\boxed{\qquad
\nu_{Q,s}(I\otimes I)=\Gamma_Q(X),
\qquad
\nu_{0,s}(I\otimes I)=1
\quad(s\geq0).
\qquad}
\tag{10}
$$

For a bounded positive $A$, put $P=j_X(A)$. The exact identities are

$$
\Gamma_Q(S_sP)
=\nu_{Q,s}(A\otimes A^{\mathrm{op}}),
\qquad
\|S_sP\|_2^2
=\nu_{0,s}(A\otimes A^{\mathrm{op}}).
\tag{11}
$$

Thus normalized cooling is a ratio of two positive two-leg evaluations with different conserved weights. The product evolution does not generate a new primary-pair weight. It redistributes the functional whose total weight already equals the ground Gram.

These are bookkeeping identities for the actual heat flow, not an assertion that a primary flip commutes with $T_s$. Unital complete positivity by itself supplies no ordering between $\nu_{Q,s}$ and $\nu_{0,s}$ and no sign for the derivative of their ratio.

## The actual refresh requires a limiting construction

A refreshed positive amplitude $P_L$ need not admit a bounded relative operator $A$ in (11). Nor should the formal inverse congruence $X^{-1/2}P_LX^{-1/2}$ automatically be declared a closable affiliated operator. Faithfulness of the compact chiral density gives no such domain theorem.

There is a safe approximation that suffices for (11). At fixed $L$, use the spectral projections of $X(h)$ onto $[1/n,n]$, together with increasing gauge-measurable sets on which the norms of $X(h)$ and $P_L(h)$ are bounded. Let the resulting projection field be $p_n$ and set

$$
P_{L,n}=p_nP_Lp_n=j_X(A_n),
\qquad
A_n=X^{-1/2}p_nP_Lp_nX^{-1/2}.
\tag{12}
$$

Then $A_n$ is bounded and positive, and $P_{L,n}\to P_L$ in the integrated Hilbert–Schmidt norm. The projections preserve the actual gauge transition law because they are spectral functions of the equivariant ground field. They are approximation devices, not a modification of the physical Hamiltonian or its sector.

For fixed $L,Q,s$, the bounded band map and the heat contraction therefore give

$$
\boxed{\quad
\Gamma_Q\!\left(\frac{S_sP_L}{\|S_sP_L\|_2}\right)
=
\lim_{n\to\infty}
\frac{\nu_{Q,s}(A_n\otimes A_n^{\mathrm{op}})}
{\nu_{0,s}(A_n\otimes A_n^{\mathrm{op}})} .
\quad}
\tag{13}
$$

The cooling construction ensures the limiting denominator is nonzero. No convergence of $A_n$ in operator norm or in an affiliated-operator topology is used.

## A quantitative amplification constraint

For any positive amplitude define its relative order constant

$$
\mathcal C_X(P)=\inf\{C>0:P\leq CX\},
\tag{14}
$$

with value $+\infty$ when no finite constant exists. If $P=j_X(A)$ with bounded $A\geq0$, this is exactly $\|A\|_\infty$. Positivity of every primary sandwich gives

$$
\boxed{\quad
\Gamma_Q(P)\leq\mathcal C_X(P)^2\Gamma_Q(X).
\quad}
\tag{15}
$$

The heat preserves the same order bound, so

$$
\Gamma_Q(S_sP)\leq\mathcal C_X(P)^2\Gamma_Q(X),
\qquad
\Gamma_Q(\widehat P_s)
\leq\frac{\mathcal C_X(P)^2}{\|S_sP\|_2^2}\Gamma_Q(X)
\tag{16}
$$

whenever the order constant is finite. Equivalently, $T_s$ contracts the bounded order-unit norm in (11). This is an upper comparison, not a lower retention estimate.

For the actual fixed-strength refreshed scalar family, the already proved initial band witness yields

$$
\boxed{\quad
\mathcal C_{X_L}(P_L)^2
\geq
\frac{b_NgL\sqrt t-o_L(L)}
{\Gamma_{Q(t)}(X_L)} .
\quad}
\tag{17}
$$

If the ground Gram density tends to zero, the refreshed amplitude must therefore have a diverging relative order constant, or no finite one at all. Its newly created coherence is concentrated in conditional directions that are small relative to the ground field. The empty refresh branch gives a lower order bound $P_L\geq a_LX_L$; it gives no upper bound and does not contradict (17).

This is a constraint on the actual constructed family. It identifies the conditional amplification that a useful Doob comparison must control, rather than inferring a nonzero mass from the mere existence of a unital transform.

## Scope of the available moment estimates

The all-rank [current-ground moment theorem](current-ground-moment.md) controls $D_h^{-\beta}$ with $D_h\asymp1+L_0$, for $\beta<1$, in the exact ground density. The relative order constants in (14), the bounded approximants in (12), and the Doob current/primary insertions instead contain inverse powers of the ground amplitude $X$.

Although $X$ commutes with grade and Cartan charge, its eigenvalues inside their joint blocks are additional data. An inverse-grade estimate does not bound those conditional density eigenvalues, and hence does not bound (14). Local current variance likewise controls actual current moments, rather than these modular ratios.

The present calculation therefore preserves a precise positive structure but obtains no nondecaying lower bound. A successful continuation must control the conditional primary-pair weight under the normalized two-leg flow, or prove a positive ground Gram by another mechanism. Replacing that task by unitality, a formal inverse-density formula, or an assumed primary-flip covariance would lose the essential dynamical information.

## Frequency-dependent modular quadratic

Update, 2026-11-15; awaiting independent review. The preceding unit's [thermal barrier calculation](../../adjoint-qcd2-sine-law-2/work/current-barrier.md) already excludes a global two-sided comparison of the actual ground with a scalar thermal exponential. Its actual ground has an algebraic integrated grade tail. A frequency-dependent modular quadratic avoids that particular scalar ansatz, but its non-Abelian commutator must be retained.

Work first in one affine current chart on the finite-grade core, with the present normalization

$$
[J_n^a,J_m^b]=if^{abc}J_{n+m}^c+\kappa n\delta^{ab}\delta_{n,-m},
\qquad \kappa=N/2,
\qquad
L_0=\frac1N\left(\frac{J_0^2}{2}+\sum_{n>0}A_n\right),
\quad A_n=\sum_aJ_{-n}^aJ_n^a.
\tag{18}
$$

For a bounded real sequence \(b_n\), define the grade-preserving quadratic form

$$
B=\frac{b_0}{2}J_0^2+\sum_{n>0}b_nA_n.
\tag{19}
$$

For nonnegative \(b_n\) its positive closure is well defined; the finite-grade blocks also define it directly. No trace-class assertion for \(e^{-B}\) is needed here. For \(m>0\), put

$$
F_p^b=if^{abc}J_{m-p}^aJ_p^c,
\qquad C_0=J_0^2/2.
$$

At a finite current cutoff the exact identity is
\([B_R,J_m^b]=b_0[C_0,J_m^b]+\sum_{n=1}^Rb_n(F_{m+n}^b-F_n^b)-\kappa m b_m\mathbf1_{m\leq R}J_m^b\).
Thus its upper-cutoff terms are retained before the cutoff is removed. On any fixed finite-grade vector the rearranged sums stabilize. Using
\(F_p^b+F_{m-p}^b=NJ_m^b\) and
\(F_m^b=[C_0,J_m^b]+(N/2)J_m^b\), one obtains

$$
\boxed{\begin{aligned}
[B,J_m^b]={}&-\left(\kappa m b_m+\frac N2\sum_{p=1}^m b_p\right)J_m^b+R_m^b,\\
R_m^b={}&(b_0-b_m)[C_0,J_m^b]
+\sum_{p>m}(b_{p-m}-b_p)F_p^b
-\frac12\sum_{p=1}^{m-1}(b_p-b_{m-p})F_p^b.
\end{aligned}}
\tag{20}
$$

For a constant sequence this reduces to \([B,J_m^b]=-NbmJ_m^b\), exactly the Sugawara relation. Thus the additional linear Casimir term in (20) is necessary, even before considering the quadratic remainder.

For example, the commuting-oscillator proposal with modular frequencies proportional to \(2\operatorname{arsinh}(cn/K)\), \(K\asymp gL\), suggests

$$
b_n=\frac{2\operatorname{arsinh}(cn/K)}{\kappa n},
\qquad b_0=\frac{2c}{\kappa K}.
\tag{21}
$$

These coefficients are bounded by \(C_N/K\), and their discrete differences over a displacement \(m\leq K\) are bounded by \(C_Nm/K^2\). This gives an actual form estimate, not an absolute sum of raw creation norms. Write \(E(\psi)=\langle\psi,(L_0+1)\psi\rangle\). Sugawara and Cauchy–Schwarz give

$$
\boxed{\quad
|\langle\phi,R_m^b\psi\rangle|
\leq C_N\frac m{K^2}
\sqrt{\bigl(E(\phi)+m^2\|\phi\|^2\bigr)E(\psi)},
\qquad 1\leq m\leq K.
\quad}
\tag{22}
$$

For the infinite tail \(p>m\), move \(J_{m-p}\) to the left vector; both resulting current factors are annihilation modes. Their squared norms sum to at most \(C_NE\), so the tail converges absolutely as a bilinear form. For \(1\leq p<m\), the corresponding creation sum on the left is at most \(C_N(E(\phi)+m^2\|\phi\|^2)\), by its affine central term. The zero-mode commutator has the same two-current form bound. These estimates extend (20)'s remainder from the finite-grade core to the displayed energy-form domain. They do not assert that its operator action is defined on every vector of that domain.

On the known occupied scale \(E\asymp K^2\), (22) is \(O_N(m)\). The linear current term has that same available energy-bound scale: its coefficient is \(O_N(m/K)\), while the current norm is bounded by \(O_N(K)\). In particular, for physical frequencies \(m\asymp K\), neither the added linear term nor the bound on the quadratic remainder carries a vanishing circumference factor. This does not prove that the remainder is large in the actual ground; it shows that the accepted first-grade control alone does not justify discarding it. Additional cancellation or a stronger conditional estimate would be needed for a modular comparison.

The nonconstant quadratic (19) is a chart calculation, not a constructed global gauge reference. Its coefficients are not automatically compatible with the inherited spectral-flow transitions; a covariant root-frequency completion would also have to retain the rotor and connection. No products of different \(A_n\)'s have been assumed to commute. Consequently (20)–(22) neither identify the physical Doob generator with a bosonic Ornstein–Uhlenbeck generator nor exclude other useful reference states or primary-specific modular estimates. They isolate the non-Abelian information missing from this frequency-dependent Gaussian attempt.
