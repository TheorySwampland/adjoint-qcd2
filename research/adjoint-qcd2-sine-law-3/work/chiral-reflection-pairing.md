# Chiral reflection pairing on a physical tangent limit

Status: the positive-amplitude construction supplies a chiral reflection-positive kernel directly on bounded, properly anchored local field labels. Its Klein phase is the one already fixed in the physical Clifford representation. Common-anchor gauge averaging makes its paired tests physical, and their bounded local limits preserve positivity. This is distinct from the inherited spatial reflection theorem. The resulting kernel can have primary null vectors. The subsequent [canonical realization](canonical-primary-realization.md) constructs an actual tangent state realizing the full bounded canonical chiral joining through proper-block extraction and one-sided canonicalization. Purity and chiral commutant duality are not asserted or required by that construction. The primary null-space and multiplication questions below remain relevant to nonvanishing.

## The actual graded right action

Use the physical operator-field realization of [tangent-cone.md](../../adjoint-qcd2-sine-law-2/work/tangent-cone.md),

$$
Z(h)\in\mathcal S_2(V_\rho)\otimes\mathrm{Cl}_{N-1},
\qquad
\langle Z,Y\rangle=\int J(h)\operatorname{Tr}_{\tau}(Z^\dagger Y)\,dh.
\tag{1}
$$

The Clifford grading is the trace-preserving automorphism $\alpha$. It commutes with the vector gauge action and sends every odd chiral field to its negative. No implementation of $\alpha$ by an inner matrix is needed when the Clifford algebra has two simple components.

Let $A$ be a bounded homogeneous left field of parity $q\in\{0,1\}$, including a finite product of smoothly smeared fields in a common Wilson frame. Write $L_AZ=AZ$ and define the reflected right action by

$$
\boxed{\qquad
\Theta_\chi(A)Z=i^q\alpha^q(Z)A^\dagger.
\qquad}
\tag{2}
$$

The map is anti-linear in its field label. Its odd-generator action agrees with the inherited right Majorana convention $\gamma_{R,i}Z=i\alpha(Z)c_i/\sqrt2$. The adjoint in (2) includes the actual current contragredient and Wilson-frame conjugation; it is not an identification of independent gauge coordinates.

For homogeneous $A,B$, the sign from moving $\alpha$ through $B^\dagger$ gives

$$
\Theta_\chi(AB)=\Theta_\chi(A)\Theta_\chi(B),
\qquad
\Theta_\chi(A)^*=\Theta_\chi(A^*),
\tag{3}
$$

and

$$
\Theta_\chi(A)L_B=(-1)^{|A||B|}L_B\Theta_\chi(A).
\tag{4}
$$

For example, the product of two odd actions has the factor $i^2(-1)=1$, as required for an even product. These relations fix the Klein phase in the paired observable below. This construction is a chiral graded reflection of field labels; it does not assert that spatial reflection exchanges the two chiral algebras.

## The positive kernel

Take a normalized positive physical amplitude $P_L(h)\geq0$. For two labels $A,B$ of the same parity $q$, define

$$
\begin{aligned}
K_{P_L,q}(A,B)
&=i^{-q}\langle P_L,L_A\Theta_\chi(B)P_L\rangle\\
&=\int J(h)\operatorname{Tr}_{\tau}
\bigl(P_L A\alpha^q(P_L)B^\dagger\bigr)\,dh.
\end{aligned}
\tag{5}
$$

Since both $P_L$ and $\alpha^q(P_L)$ are positive,

$$
K_{P_L,q}(A,A)
=\int J(h)\left\|P_L^{1/2}A\alpha^q(P_L)^{1/2}\right\|_2^2dh\geq0.
\tag{6}
$$

In particular every finite matrix $[K_{P_L,q}(A_i,A_j)]$ is positive semidefinite. Schatten Hölder gives the uniform bound

$$
|K_{P_L,q}(A,B)|\leq\|A\|\,\|B\|.
\tag{7}
$$

Here and below operator norms are uniform over the actual compact gauge chart. Formula (5) is an expectation of a bounded operator with norm at most $\|A\|\|B\|$; it is not a coincident unsmeared field limit.

The two parity blocks are kept separately. Physical parity averaging replaces the state by the average of the vectors $P_L$ and $\alpha(P_L)$; both amplitudes remain positive. A paired test with different left and right parities is odd under this physical parity and has zero expectation after that averaging. Thus the direct sum of the two kernels is positive, with zero cross-parity block. Positive-vector mixtures and translations preserve the same statement.

For an odd Hermitian Majorana label, the physical product $L_A\Theta_\chi(A)$ is anti-Hermitian. The factor $i^{-1}=-i$ in (5) gives its real, nonnegative pairing. Consequently the physical mass convention has the opposite sign, exactly as in [mass-saturation.md](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md). No positivity of the mass operator on the physical Hilbert space is inferred.

## Gauge completion inside a proper interval

Choose all field smearings and their Wilson paths inside one proper retained interval, with a common anchor. The transported fields then transform only under the compact color action at that anchor. For an anchor element $g$, let $u_g$ be its even fiber implementer and $A^g=u_gAu_g^*$. Define the actual paired physical test by averaging

$$
\mathcal T_q(A,B)
=\int_{\mathrm{SU}(N)}dg\;i^{-q}L_{A^g}\Theta_\chi(B^g).
\tag{8}
$$

The normalized Haar integral is a bounded local Wilson-CAR operator. Its two chiral legs have even total parity, and all residual anchor indices are contracted. The actual gauge transformation of the operator field is conjugation by $u_g$, which commutes with $\alpha$. Hence its expectation is the average of the positive kernels in (5). For a finite family of labels, the same $g$ acts on every label before the Gram matrix is formed. Positivity therefore survives this averaging.

Changing the proper-interval Wilson frame conjugates the fields and the positive amplitude by the same actual gauge transition. Trace invariance and commutation with $\alpha$ leave (5) unchanged. The holonomy in its two legs remains the same conditioned variable throughout. No tensor product of two independent gauge distributions, no new center transition, and no independent endpoint action enter this calculation.

This proves reflection-kernel positivity for the physical paired tests (8) and common finite linear combinations of their field labels. An individual colored chiral field is still a field label in the retained extension, not an asserted gauge-invariant physical observable. The construction does not by itself provide separate global von Neumann algebras of left and right physical chiral fields.

## Passage to the tangent state

Let $P_L$, or a mixture of such positive amplitudes, be a translation-averaged neutral tangent family. The two-modulus theorem supplies such families in the stipulated Hilbert space. The inherited local-normal tangent construction supplies joint local limits for the bounded physical tests in (8); their norm bounds are independent of circumference.

For every fixed finite homogeneous family, pass its Gram matrix to a common local-limit subsequence. Positivity is closed under that limit, so the limiting physical state has

$$
\boxed{\quad
K_{\omega,q}(A,B):=\omega\bigl(\mathcal T_q(A,B)\bigr),
\qquad
[K_{\omega,q}(A_i,A_j)]\geq0.
\quad}
\tag{9}
$$

A countable dense family and the uniform norm estimate extend (9) to the admitted local field-label space. No time-reflection or spacetime RP theorem is needed. This is the direct chiral positivity of the actual bounded equal-time pairings.

One may also choose a neutral mass-minimizing tangent state with this property. Start with a neutral minimizing tangent sequence and take the average of its two positive moduli. Their mean energy does not increase and their mean mass response does not increase. A local limit therefore still attains the neutral minimum and has (9). This selection gives a possibly mixed ground state. Neither purity nor preservation of this chiral positivity under arbitrary ground or spatial ergodic decomposition has been proved: a physical phase selector need not be approximable within one chiral field-label algebra.

For a scalar-current amplitude $P_L=X_L\otimes I$, $\alpha(P_L)=P_L$ and the two parity kernels use the same sandwich. For a normalized real primary packet $U$, its diagonal value is precisely the full chiral affinity used in [primary-affinity.md](primary-affinity.md). A strictly positive limiting diagonal at one fixed physical packet width gives the existing extensive mass witness. Equation (9) presently proves its nonnegativity.

## The null space and the missing multiplication estimate

The kernel defines a reflection seminorm on field labels. It need not make the null space a left ideal. Already at finite circumference, for a faithful even positive scalar amplitude $P$ and a bounded field $C$,

$$
\|P^{1/2}CA P^{1/2}\|_2
\leq
\|P^{1/2}CP^{-1/2}\|\,
\|P^{1/2}A P^{1/2}\|_2
\tag{10}
$$

only when the indicated inverse-density multiplier is defined and bounded on the relevant support. There is no volume-uniform estimate for this multiplier in the accepted grade-moment bounds. A cutoff interpretation of (10) does not remove that issue.

The exact support relation makes the problem visible without an inverse. If $p=\operatorname{supp}P$ and $pAp=0$, then

$$
pCAp=pC(1-p)Ap
\tag{11}
$$

can be nonzero. A primary null sandwich can therefore return through the complementary support after another chiral insertion. The corresponding graded statement retains the two supports $p$ and $\alpha(p)$. Neither positivity of the Gram matrix nor the physical ground condition removes this return.

There is a useful source-specific sufficient criterion weaker than full chiral duality. In a scalar-current tangent limit let $U=U^*=U^{-1}$ be one normalized real primary packet. If left multiplication by this particular label acts on the reflection seminorm with a finite bound $C_U$,

$$
K_\omega(UA,UA)\leq C_U^2K_\omega(A,A),
\tag{12}
$$

at least for $A=U$, then the CAR identity gives

$$
\boxed{\qquad
1=K_\omega(I,I)=K_\omega(U^2,U^2)
\leq C_U^2K_\omega(U,U).
\qquad}
\tag{13}
$$

Thus a finite bound for one actual primary return would prove a positive packet pairing. In the anchored formulation the same covariant label and its gauge average must be used in (12). The estimate is not supplied by ordinary operator boundedness of $U$: (10) identifies the additional modular control it entails.

## Relation to a canonical joining

If the limiting chiral algebras could be represented as mutual graded commutants with a reflection-compatible cyclic and separating vector, the standard-form pairing would give an alternative route to strictness. For a faithful normal state $\varphi$ on a standard algebra and a nonzero retained operator $a$, that canonical diagonal is

$$
\|\Delta_\varphi^{1/4}a\xi_\varphi\|^2>0.
\tag{14}
$$

The new result (9) does not identify the physical joining with (14). The [support-pairing note](primary-support-pairing.md) separately explains why faithfulness after compressing a physical ground state only gives strictness for a primary whose ground compression is already nonzero.

The standard CAR duality theorem of [Baumgärtel–Jurke–Lledó](https://arxiv.org/abs/math-ph/0204029) applies in Fock representations. The existing tangent local-normality theorem does not establish global Fock or quasifree equivalence of the interacting bulk state. Spatial half-chain duality, such as the setting of [Keyl–Matsui–Schlingemann–Werner](https://arxiv.org/abs/math-ph/0703013), concerns a different partition: the two chiral algebras here overlap in every spatial interval. These theorems therefore do not supply the missing chiral joining identification from the established hypotheses.

The additional positivity in (9) is real and uses the actual field, Klein, and gauge construction. The remaining task is a strict primary-return estimate such as (12), or a physical chiral-duality/canonical-joining theorem that supplies nonzero pairing without losing its gauge and grading information.
