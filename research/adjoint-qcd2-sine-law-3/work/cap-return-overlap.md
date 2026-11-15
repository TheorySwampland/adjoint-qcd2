# Full cap overlap of a conjugate cup return

Date: 2026-11-15. Status: exact all-rank cap and repeated-return identities in the actual alpha-induced source, with its full-field duality cup and current-only mass cups distinguished; awaiting independent review. A charged cup followed by its inverse-oriented cup contains an ordinary identity-source branch of probability \(d_\lambda^{-2}\). Its orthogonal complementary branch is another genuine current/energy-intertwining neutral source isometry. The full mass insertion has no cross term between those two branches. Repetition of these standard cap decisions contracts the mass response; any cap-record selection approaching the neutral minimum loses the original charged leakage quantitatively. Alternative full caps and noncommuting junction selection retain a separate spectral-weight question. No bulk minimizing-source selection is inferred.

## Typed conjugate and current cup

Work in the strict endomorphism convention of [sine-structure.md](sine-structure.md), suppressing the inclusion \(\iota\) only when its target is unambiguous. Fix a current label \(\lambda\), put \(d=d_\lambda\), and choose the standard conjugate solutions

$$
R:1\longrightarrow\bar\lambda\lambda,
\qquad
\bar R:1\longrightarrow\lambda\bar\lambda,
\qquad
R^*R=\bar R^*\bar R=dI,
\tag{1}
$$

with

$$
\bar R^*\lambda(R)=I_\lambda,
\qquad
R^*\bar\lambda(\bar R)=I_{\bar\lambda}.
\tag{2}
$$

Define

$$
\rho=\alpha^+_{\bar\lambda},\qquad
\sigma=\alpha^-_\lambda,\qquad
\beta=\rho\sigma,
\qquad
\bar\rho=\alpha^+_\lambda,\qquad
\bar\sigma=\alpha^-_{\bar\lambda},
\qquad
\bar\beta=\bar\sigma\bar\rho.
\tag{3}
$$

Thus the full categorical conjugate is
\(\bar\beta=\alpha^-_{\bar\lambda}\alpha^+_\lambda\).
It is not being replaced by the differently ordered
\(\beta_{\bar\lambda}=\alpha^+_\lambda\alpha^-_{\bar\lambda}\).
The two cup maps have the same inverse modular character, but that alone would not identify their full sources.

Both current restrictions equal

$$
\beta\iota=\bar\beta\iota=\iota\bar\lambda\lambda.
\tag{4}
$$

Consequently the same underlying element of the current algebra gives two typed current intertwiners:

$$
v=\frac{\iota(R)}{\sqrt d}:1\longrightarrow\beta,
\qquad
u=\frac{\iota(R)}{\sqrt d}:1\longrightarrow\bar\beta.
\tag{5}
$$

Neither arrow in (5) is asserted to intertwine the full fermion algebra. They intertwine the whole current representation and its actual gauged source energy, by the closed-form cup theorem.

Their local UCP maps are

$$
\Phi(A)=v^*\beta(A)v,
\qquad
\widetilde\Phi(A)=u^*\bar\beta(A)u.
\tag{6}
$$

Reversing both alpha signs reverses the unitary monodromy in the cup calculation. The normalized partial trace therefore conjugates its character:

$$
\Phi(\psi_a)=r_{\lambda a}\psi_a,
\qquad
\widetilde\Phi(\psi_a)=\overline{r_{\lambda a}}\psi_a,
\qquad
r_{\lambda a}=\frac{S_{\lambda a}}{dS_{0a}}.
\tag{7}
$$

This follows by taking the inverse monodromy inside the same standard evaluation, rather than exchanging a cup column with its adjoint row. In particular the calibrated winding characters are opposite. The right fermion algebra is retained identically, so a centered physical mass test uses \(a=\mathrm{adj}\) and the two multipliers \(r\), \(\bar r\).

## The full conjugate cap

Alpha induction is a unitary tensor functor on each sign separately. Its inherited conjugate solutions are

$$
R_\rho=\iota(\bar R),\quad
\bar R_\rho=\iota(R),\qquad
R_\sigma=\iota(R),\quad
\bar R_\sigma=\iota(\bar R).
\tag{8}
$$

For \(\beta=\rho\sigma\), the standard full solution into \(\beta\bar\beta\) is

$$
\bar R_\beta=\rho(\bar R_\sigma)\bar R_\rho
\in\operatorname{Hom}(1,\beta\bar\beta).
\tag{9}
$$

Its norm squared is \(d_\beta=d^2\). By the current restriction in (4),

$$
\bar R_\beta
=\iota\bigl(\bar\lambda(\bar R)R\bigr).
\tag{10}
$$

All coupons in (1), (8), and (9) are even current morphisms in the spectator-stabilized construction and descend unchanged to the full graded fermion algebra. Possible q-type summands retain their full parity multiplicities; they do not add a sign to these even conjugate equations.

Let

$$
\Gamma=\beta\bar\beta,\qquad
z=\frac{\bar R_\beta}{d}
=\frac{\iota(\bar\lambda(\bar R)R)}d.
\tag{11}
$$

Unlike (5), \(z\) is a **full-field** isometry:

$$
\Gamma(A)z=zA,\qquad z^*z=I.
\tag{12}
$$

The normalization uses the statistical dimension \(d_\beta=d^2\), so the denominator in (11) is \(d\), not \(\sqrt d\).

## Exact overlap with the returning current cup

The actual sequential cup state \(\omega\Phi\widetilde\Phi\) has the \(\Gamma\)-source isometry

$$
W=\beta(u)v,\qquad
\Phi\widetilde\Phi(A)=W^*\Gamma(A)W.
\tag{13}
$$

The first operation carries center charge \(p(\lambda)\) and the second its negative. Equation (4), applied to the current coupon \(R\), gives

$$
W=\frac{\iota\bigl(\bar\lambda\lambda(R)R\bigr)}d.
\tag{14}
$$

Both (11) and (14) are maps from the tensor unit to the same current word \(\bar\lambda\lambda\bar\lambda\lambda\), but only (11) is a full-field identity junction. Their inner product is

$$
\begin{aligned}
z^*W
&=\frac1{d^2}\,
\iota\!\left(
R^*\bar\lambda(\bar R^*)\bar\lambda\lambda(R)R
\right)\\
&=\frac1{d^2}\,
\iota\!\left(R^*\bar\lambda(\bar R^*\lambda(R))R\right)\\
&=\frac1d I.
\end{aligned}
\tag{15}
$$

Only the snake equation (2) is used. No braiding exchange occurs in (15), so no monodromy or unexplained cup phase multiplies its right side. Changing the initial standard conjugate solutions consistently changes (11) and (14) together and preserves this overlap.

Set \(Q=zz^*\). Then

$$
QW=d^{-1}z,\qquad W^*QW=d^{-2}I.
\tag{16}
$$

For \(d>1\), define

$$
W_\perp=
\frac{W-d^{-1}z}{\sqrt{1-d^{-2}}}.
\tag{17}
$$

Equations (15)–(16) prove

$$
W_\perp^*W_\perp=I,\qquad
z^*W_\perp=0.
\tag{18}
$$

Both terms in the numerator of (17) intertwine the complete current generators, the associated electric connection and the common massless source Hamiltonian. Thus \(W_\perp\) does too. Both have zero total calibrated center shift, so the complementary isometry is neutral as well.

These are actual source isometries at each finite circumference, before any source reclosure or infinite-volume representation is chosen. Their source near-ground families are admissible under [source-mesoscopic-reclosure.md](source-mesoscopic-reclosure.md). The constant success probability \(1-d^{-2}\) causes no limiting conditioning loss.

## One-step cap action on the charged source

The second inverse-oriented cup is the actual current isometry

$$
J=\beta(u):\mathcal H_\beta\longrightarrow\mathcal H_\Gamma,
\qquad \Gamma=\beta\bar\beta,
\qquad W=Jv,
\tag{18a}
$$

with represented bundle maps understood. It intertwines the current Hamiltonians and carries the inverse calibrated charge. The same snake used in (15) gives the stronger rectangular identity

$$
\begin{aligned}
z^*J
&=\frac1{d\sqrt d}\,
\iota\!\left(R^*\bar\lambda(\bar R^*)\bar\lambda\lambda(R)\right)\\
&=\frac1{d\sqrt d}\,
\iota\!\left(R^*\bar\lambda(\bar R^*\lambda(R))\right)
=\frac1d\,v^*.
\end{aligned}
\tag{18b}
$$

Consequently

$$
\boxed{\qquad
QJ=\frac1d\,zv^*,
\qquad
\|QJw\|^2=d^{-2}\|v^*w\|^2.
\qquad}
\tag{18c}
$$

In particular, every first-source vector \(w\) with \(v^*w=0\) returns entirely into \(1-Q\). The probability of the full identity-cap outcome on its normalized returned state is exactly zero. This statement concerns the one-step map from \(\beta\) into \(\beta\bar\beta\); no exchange with the differently ordered source \(\bar\beta\beta\) is made.

The result survives the actual source energy windows. If \(P_1,P_\beta,P_\Gamma\) are spectral projections onto one common absolute-energy window, then

$$
P_\beta v=vP_1,\qquad
P_\Gamma J=JP_\beta,\qquad
P_\Gamma z=zP_1,\qquad [P_\Gamma,Q]=0.
\tag{18d}
$$

For a bounded centered mass test with the established cup compression, write its window compressions as \(A_1\) and \(A_\beta\). Thus \(v^*A_\beta v=rA_1\). If \(P_1\xi=\xi\) and \(A_1\xi=b\xi\), its charged mass-leakage direction

$$
w=(A_\beta-rb)v\xi
\tag{18e}
$$

satisfies \(P_\beta w=w\) and \(v^*w=r(A_1-b)\xi=0\). Equations (18c)–(18d) therefore give \(QJw=0\) exactly, including after the low-energy projection. More generally,

$$
\boxed{\qquad
\|QJ(A_\beta-rb)v\xi\|^2
=\frac{|r|^2}{d^2}\|(A_1-b)\xi\|^2.
\qquad}
\tag{18f}
$$

This formula separates an input stationarity residual from actual charged leakage. In an admitted limiting mass-response space, neutral minimality gives \(A_1\xi=\beta_0\xi\), so (18e) with \(b=\beta_0\) has exactly zero cap success. At finite circumference one instead uses the actual compressed eigenvalue \(b\), or retains the explicit residual in (18f). No exact finite-circle ground derivative is identified with \(\beta_0\).

## Exact CP splitting and mass margin

The projection \(Q\) commutes with the entire represented full-field algebra by (12). Therefore the decomposition

$$
W=d^{-1}z+\sqrt{1-d^{-2}}\,W_\perp
\tag{19}
$$

has no cross term for any represented local observable. It gives the exact UCP identity

$$
\boxed{\quad
\Phi\widetilde\Phi
=d^{-2}\operatorname{id}
+(1-d^{-2})\Psi_\perp,
\qquad
\Psi_\perp(A)=W_\perp^*\Gamma(A)W_\perp.
\quad}
\tag{20}
$$

The operation \(\Psi_\perp\) fixes the currents and retains the actual neutral winding character. For the centered mass primary, equations (7) and (20) give its multiplier

$$
\boxed{\qquad
r_\perp=\frac{|r|^2-d^{-2}}{1-d^{-2}}.
\qquad}
\tag{21}
$$

This is an actual complementary-source compression. It does not identify the full complementary source object with a single mixed cup labelled by a fusion summand. The full-object fusion mismatch recorded in physical-junction-module.md remains relevant.

Suppose an admitted ordinary neutral near-ground family has limiting centered mass response \(\beta_0=-A\), \(A>0\), and realizes the neutral minimum. The returning source and its two orthogonal branches have means

$$
\mu_{\rm ret}=-|r|^2A,\qquad
\mu_{\rm id}=-A,\qquad
\mu_\perp=-r_\perp A.
\tag{22}
$$

The source theorem and mesoscopic reclosure transfer these separately smeared mass identities to the fixed-band averaged response and then to its established source limit. In particular,

$$
\boxed{\qquad
\mu_\perp-\beta_0
=\frac{A(1-|r|^2)}{1-d^{-2}}.
\qquad}
\tag{23}
$$

For \(|r|<1\) this margin is strictly positive. Neutral minimality therefore allows mass improvement within the complementary branch; it does not make that branch stationary at the original minimum. The identity branch is exactly minimal, but its full-field projection has identically zero off-diagonal mass coupling to the complement.

At \(d=1\), the overlap in (15) is one and \(W=z\), so no complementary branch exists. When \(|r|=1\), the cup sends a normalized primary unitary to a unitary; the multiplicative-domain identity already eliminates that primary's cup leakage. These exceptional zero-margin cases do not supply a new argument for the noninvertible mass channel.

## Spectral and return boundary

The full source junction theorem gives

$$
H_\Gamma z=zH_1,\qquad [Q,H_\Gamma]=0.
\tag{24}
$$

Thus for any common absolute-energy window \(\Delta\),

$$
P_\Gamma(\Delta)z=zP_1(\Delta),\qquad
(1-Q)P_\Gamma(\Delta)M_QP_\Gamma(\Delta)zP_1(\Delta)=0,
\tag{25}
$$

where \(M_Q\) is any bounded physical mass-band integral with its puncture-avoiding localization retained. Its gauge and current transports are intertwined by the same parallel full-field junction. No finite-circle mass derivative or exact-ground/bulk exchange is used.

The same reduction holds for the complete identity-isotypic block, including every retained parity copy, because the mass insertion is even. Full-field junctions and represented local observables preserve that block. Consequently replacing the standard cap by another full identity channel or a coherent combination of such channels cannot create the missing cross term.

A return that does not reduce the full mass insertion would have to use a genuinely different current-only or source-changing operation, with its actual energy, center, success probability and normalized neutral response controlled. The inverse-oriented mixed cup is one such operation, and equations (20)–(23) show its precise response margin. Establishing that some different admissible return attains the neutral minimum while retaining the charged leakage would be new dynamical information; full duality, source admissibility and neutral stationarity do not establish it.

## Repeated standard cap and the actual source word

Put

$$
p=d^{-2},\qquad t_0=z,\qquad t_1=W_\perp,\qquad
c=r_\perp=\frac{|r|^2-p}{1-p}.
\tag{26}
$$

For \(n\) successive conjugate-pair returns the full object is \(\Gamma^n\), with its inherited source connection and Hamiltonian. Define

$$
W^{(n)}=\Gamma^{n-1}(W)\cdots\Gamma(W)W,\qquad
T_h=\Gamma^{n-1}(t_{h_n})\cdots\Gamma(t_{h_2})t_{h_1},
\quad h\in\{0,1\}^n.
\tag{27}
$$

These are actual current/energy isometries. In particular they intertwine every common absolute-energy spectral window. Every added pair is center neutral. The orthogonality \(t_0^*t_1=0\) gives \(T_h^*T_{h'}=\delta_{hh'}I\).

The standard cap decisions are represented on this full source by

$$
Q_j=\Gamma^j(Q),\qquad 0\leq j<n.
\tag{28}
$$

They are commuting full-field projections. Indeed \(Q\in\Gamma(A)'\), so \(Q_j\) commutes with \(\Gamma^{j+1}(A)\), which contains every later \(Q_k\), and hence with \(\Gamma^n(A)\). Each also reduces the actual source Hamiltonian. Their joint projections \(\Pi_h\) therefore retain the source, center, parity, and energy window, and obey

$$
\boxed{\quad
\Pi_hW^{(n)}
=p^{(n-|h|)/2}(1-p)^{|h|/2}T_h,\qquad
(W^{(n)})^*\Pi_hW^{(n)}
=p^{n-|h|}(1-p)^{|h|}I.
\quad}
\tag{29}
$$

Here \(|h|\) counts complementary outcomes. This proves the record probabilities from the represented caps; they are not an independently assigned Markov model. The orthogonal records have zero cross term for every full represented observable because the \(\Pi_h\) are in its commutant.

Let \(\mathsf M_s\) be the bounded ordered mass-response operators in [source-window-mass-return.md](source-window-mass-return.md). Equations (20)–(21), applied in the successive source representations, give

$$
\boxed{\qquad
T_h^*\mathsf M_{\Gamma^n}T_h=c^{|h|}\mathsf M_1,
\qquad
(W^{(n)})^*\mathsf M_{\Gamma^n}W^{(n)}
=|r|^{2n}\mathsf M_1.
\qquad}
\tag{30}
$$

For the deterministic complementary isometry \(T_{(1,\ldots,1)}\), the entire two-vector response pairing is multiplied by \(c^n\), while vector norms are unchanged. Implementing that same branch by postselecting all \(n\) complementary outcomes of the unmodified return has probability \((1-p)^n\); preparing its normalized current-source isometry directly has no probability loss. Neither implementation avoids the mass-response contraction in (30).

For the nontrivial antisymmetric cups at every \(N\geq3\), \(|c|<1\). Their quantum dimensions satisfy \(d_{\omega_k}\geq d_{\omega_1}=\csc(\pi/(2N))\geq2\): the quantum-binomial successive ratios are \(\cos((j-1)\theta)/\sin(j\theta)\geq1\) up to the midpoint, with conjugation symmetry supplying the other half. Their known mass characters obey \(0\leq r_{\omega_k}<1\). Hence \(p\leq1/4\) and

$$
-\frac13\leq c<1.
\tag{31}
$$

Thus repeated complementary preparation sends a neutral minimum's mean \(-A\) toward zero, not back toward \(-A\).

## Quantitative loss under a cap-record selection

Assume \(A>0\), \(\mathsf M_1\xi=-A\xi\), and \(\|\xi\|=1\). A record with \(k\) complementary outcomes has mean \(-Ac^k\). For \(-1<c<1\), put

$$
\gamma_*=\sup_{k\geq1}c^k=\max(c,c^2)<1,\qquad
\kappa=A(1-\gamma_*)>0.
\tag{32}
$$

Every record with at least one complementary outcome therefore has neutral-response excess at least \(\kappa\). This is the sharp uniform bound for the scalar means \(c^k\); when \(c<0\), a second complementary outcome can reduce the excess but cannot remove it.

For any acceptance rule depending only on these cap records, including random acceptance and finite-depth adaptive stopping, let \(p_E\) be its seed success probability and \(\delta_E\) the accepted seed's normalized excess above \(-A\). Terminal records can be padded by full identity isometries \(z\), so the same statement applies to different finite stopping depths. Positivity of the record weights yields

$$
\Pr_E\{k\geq1\}\leq\delta_E/\kappa.
\tag{33}
$$

The actual charged leakage has an additional exact dilution identity. Let

$$
\eta=v\xi,\qquad
w=(\mathsf M_\beta-r\beta_0)\eta,\qquad v^*w=0.
\tag{34}
$$

The first inverse cup \(J\) gives

$$
J\eta=\sqrt p\,z\xi+\sqrt{1-p}\,t_1\xi,
\qquad QJw=0,\qquad \|Jw\|=\|w\|.
\tag{35}
$$

Follow this by any number of the standard paired returns (27), retaining their cap records. Conditional on the first complementary outcome, each later record has the same scalar probability for the seed and the normalized leakage vector \(w/\|w\|\), by (29). The seed's first complementary probability is \(1-p\), while the leakage's is one. If \(q_E\) is the total success probability of the same cap-record acceptance rule on the normalized leakage input, then

$$
q_E=\frac{p_E}{1-p}
\Pr_E\{\text{first outcome is complementary}\}.
\tag{36}
$$

Every such seed record has at least one complementary outcome, so (33) proves

$$
\boxed{\qquad
\frac{q_E}{p_E}
\leq\frac{\delta_E}{(1-p)\kappa}.
\qquad}
\tag{37}
$$

Consequently a sequence of standard cap-record returns whose conditional seed response approaches the neutral minimum loses the charged leakage in normalized weight. In particular \(p_E\geq p_0>0\) cannot coexist with \(\delta_E\to0\) and \(q_E\) bounded below. This is stronger than observing that an all-identity record has small probability. Stopping at the first identity cap can have fixed positive success probability, but it already removes the leakage exactly.

These statements hold at each fixed finite source depth in the actual shrinking energy windows, followed by their ordered thermodynamic and band limits. The tower depth may then grow. No uniform identification of an arbitrary infinite categorical tower with a physical infinite-volume representation has been assumed.

Equation (37) concerns the specified commuting standard-cap records. It is not a theorem for an arbitrary additional full-junction postselection, which can act nontrivially within the cap multiplicity algebra. That distinction is essential.

## Alternative full cap

The limitation has a concrete source formula. Let \(S\) be a homogeneous full-field endomorphism of \(\beta\). Frobenius reciprocity gives the full cap

$$
z_S=(S\otimes1_{\bar\beta})z,\qquad
z_S^*z_T=\tau_\beta(S^*T)I,\qquad
\tau_\beta(B)=d_\beta^{-1}
\bar R_\beta^*(B\otimes1_{\bar\beta})\bar R_\beta.
\tag{38}
$$

Here \(\tau_\beta\) is the positive normalized spherical trace in the inherited ordinary spin convention. An odd \(S\) gives a parity-shifted identity channel; both types are retained. A homogeneous \(\tau_\beta\)-orthonormal basis gives orthogonal identity/parity-identity isometries \(z_{S_a}\).

Because the second cup \(u\) is even, \(S\) commutes with \(J=\beta(u)\), including for odd \(S\). The same one-step snake as (18b) therefore yields

$$
\boxed{\qquad
z_S^*J=d^{-1}v^*S^*,\qquad
\|Q_{\rm id}Jw\|^2
=d^{-2}\sum_a\|v^*S_a^*w\|^2,
\quad
Q_{\rm id}=\sum_a z_{S_a}z_{S_a}^*.
\qquad}
\tag{39}
$$

Thus \(v^*w=0\) kills the standard cap, not automatically every alternative cap. The full-cap multiplicity algebra can test other components of the charged vector. An invariance theorem for the first cup range under that whole algebra would remove this distinction, but no such theorem is assumed here.

Every cap in (38) nevertheless intertwines the full even mass insertion and the actual Hamiltonian. Its range is mass reducing. Recovering nonzero vector norm through (39) is therefore different from recovering a nonzero mass gradient about a neutral minimizing seed.

## Full-junction spectral budget

This distinction persists for noncommuting full-junction or genuine Jones-cap filtering. At one fixed circumference and one common actual energy window, every full junction \(T_j:s\to t_j\) obeys

$$
T_jP_s=P_{t_j}T_j,\qquad
T_jA_s=A_{t_j}T_j,\qquad
T_jf(A_s)=f(A_{t_j})T_j
\tag{40}
$$

for the centered bounded compressed mass band \(A_s\) and every bounded Borel function \(f\). The same relation holds for the limiting response operators \(\mathsf M_s\). It follows from actual full-field and closed-Hamiltonian intertwining; reclosure is not being claimed to preserve these finite-circle spectral projections.

For a complete instrument, \(\sum_jT_j^*T_j=P_s\). If its input mass spectral law is \(\mu\), its outcome probabilities are \(p_j\), and its normalized outcome laws are \(\mu_j\), then

$$
\boxed{\qquad
\sum_jp_j\mu_j(B)=\mu(B)
\quad\text{for every Borel set }B.
\qquad}
\tag{41}
$$

Finite adaptive words of full junctions remain full junctions and satisfy (41). Their effects need not commute with each other, but each commutes with the input mass operator. This includes genuine full Jones-cap coupons in their specified total sources. It does not apply to a current-only cup silently treated as a full junction.

For a sharp selection consequence, let \(D=\mathsf M_s-\beta_0\geq0\) in an admitted neutral response space, and let \(\mu_D\) be its input spectral law. A selected total effect \(0\leq F\leq I\) commutes with \(D\). If its success probability is \(p_F>0\) and its normalized response excess is \(\delta_F\), then, for every \(t>\delta_F\),

$$
\begin{aligned}
p_F(1-\delta_F/t)
&\leq\operatorname{Tr}\rho\,F\,
\mathbf1_{[0,t]}(D)\\
&\leq\mu_D([0,t]).
\end{aligned}
\tag{42}
$$

Consequently

$$
\boxed{\qquad
p_F\leq\frac{\mu_D([0,t])}{1-\delta_F/t},
\qquad t>\delta_F.
\qquad}
\tag{43}
$$

For one fixed input law, any sequence of such filters with \(\delta_F\to0\) has \(\limsup p_F\leq\mu_D(\{0\})\). Full-junction filtering can select a pre-existing neutral-minimum component; it cannot create its spectral weight. At finite circumference the same statement uses the actual lower endpoint of the compressed mass operator in place of \(\beta_0\).

Complementary current steps change the spectral law, so (41) cannot be applied across them. For changing tower input laws \(\mu_{D,n}\), excluding positive-success near-minimum selection would require, for example,

$$
\lim_{t\downarrow0}\limsup_{n\to\infty}
\mu_{D,n}([0,t])=0.
\tag{44}
$$

The exact mean multiplier \(c^n\) does not supply (44). A mean tending to zero can coexist with a nonzero mass-minimum atom and compensating positive-response weight. No such atom is asserted to occur in this theory.

The general conditional mass-gradient bound is also exact. For two input vectors \(a,b\), with \(\|a\|=1\), a selected full-junction effect \(F\), and \(0\leq D\leq2A\), define \(p_F=\langle a,Fa\rangle\) and \(p_F\delta_F=\langle a,DFa\rangle\). Then

$$
|\langle a,DFb\rangle|^2
\leq\langle a,DFa\rangle\langle b,DFb\rangle
\leq2A\,p_F\delta_F\,\|b\|^2.
\tag{45}
$$

Thus a bounded-probability selected seed approaching the neutral minimum has vanishing mass-gradient interference with every bounded retained variation. Its retained variation norm need not vanish: a full junction can select vectors within an already minimizing component. Equation (37) proves the stronger norm dilution only for the explicitly identified standard-cap record tower.

The repeated-return result therefore has a definite scope. Iterating \(W_\perp\), or selecting only its standard cap records, cannot force the original charged leakage to vanish through neutral stationarity: the response contracts or the leakage is discarded. More general full-junction selection is governed by the existing near-minimum spectral weight in (43)–(44), with the actual cap amplitudes (39). Determining that weight, or proving a lower bound on transmission of the charged mass gradient through an admissible minimizing return, is the additional dynamical input still required for this route to sine saturation.
