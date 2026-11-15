# Local current energy in a positive tangent family

Date: 2026-11-15. Status: a uniform-integrability theorem for fixed local current squares and shifted local stress in translation-averaged positive neutral tangent ensembles; awaiting independent review. A positive local energy defect would repeat at positive spatial density. The actual canonical block channel preserves the bounded spectral tests detecting that defect, while fixed-circle compact resolvent and the closed renormalized energy form turn it into a forbidden bulk energy gain. No higher current moment, modular inverse, spectral gap or primary-affinity lower bound is assumed or obtained.

## Input and conclusion

Use the ordinary neutral positive physical ensembles of [exterior-electric-metric.md](exterior-electric-metric.md), equations (10)–(13). Write their left coefficient states as

$$
\omega_L(A)=\sum_jp_{L,j}\operatorname{Tr}(P_{L,j}^2A),
\qquad P_{L,j}\geq0,\qquad
\sum_jp_{L,j}\|P_{L,j}\|_2^2=1,
\tag{1}
$$

with normalization absorbed into the probabilities when needed. The trace includes gauge coordinates and the actual finite Clifford factor. The ensemble is translation and parity averaged, retains its anchor-color covariance, and has

$$
\bar e_L=\frac1L\sum_jp_{L,j}q_{0,L}^{\rm loc}[P_{L,j}]
=\frac{E_*(L)}L+o_L(1)\longrightarrow e_*.
\tag{2}
$$

Fix a smooth current packet of fixed physical support, with the calibrated anchor and current connection of current-loop-refresh.md. For a Hermitian packet \(S\), or a complex packet \(J(f)\), the local positive forms

$$
A=S^2,\qquad A=J(f)^*J(f)
\tag{3}
$$

have the following conclusion:

$$
\boxed{\qquad
\lim_{M\to\infty}\limsup_{L\to\infty}
\omega_L\bigl((A-M)_+\bigr)=0.
\qquad}
\tag{4}
$$

The same statement holds for a positive QEI-shifted local covariant stress \(A=T(w)+c_wI\), where \(w\geq0\) is a fixed smooth compact profile. The packet and profile are held fixed before the limits. The operators in different circles are their actual local representatives, rather than global Fourier operators identified by their integer labels.

Equation (4) is equivalent to uniform vanishing of the spectral energy tail \(\omega_L(A\mathbf1_{A>M})\), after a harmless change of threshold:

$$
(A-M)_+\leq A\mathbf1_{A>M},
\qquad
A\mathbf1_{A>2M}\leq2(A-M)_+.
\tag{5}
$$

In particular it controls the actual occupied local current second moment. It is stronger than a first-moment bound, and does not follow merely from compactness of the local density in trace norm.

## A uniform packed form bound

The needed coercivity is already available in the complete physical scalar convention. Let \(F_{g,R}\) be the nonnegative smooth-reference free comparison form at circumference \(R\). The inherited massless stability estimate gives

$$
q_{0,R}^{\rm loc}+C_Ng^2R\geq c_NF_{g,R},
\qquad c_N>0,
\tag{6}
$$

with the positive rotor and low electric form retained if desired. Its hard Coulomb part is the renormalized closed form; the subtraction is not removed in (6).

Here is the local-to-global bound needed to subtract many current squares. Choose fixed profiles \(F,W\) with \(\operatorname{supp}F\Subset\{W>0\}\), \(0\leq W\leq1/2\), and translates at physical width \(\ell\asymp g^{-1}\), with disjoint \(W\)-supports. The accepted local current-variance inequality, used in current-loop-refresh.md, gives

$$
S_{f_i}^2\leq C_F\ell\,T(w_i)+C_FI.
\tag{7}
$$

Constants include the positive local stress shift. For complex packets, split into two Hermitian packets and use the corresponding quadratic form inequality. Let \(v=1-\sum_iw_i\geq1/2\). The cylinder QEI gives

$$
T(v)\geq-C_F M_R/\ell-C_N/R,
\qquad
\sum_{i=1}^{M_R}T(w_i)=T(1)-T(v),
\tag{8}
$$

where \(M_R\) is the number of cells. The derivative term in the QEI is additive over the disjoint supports and bounded by \(C_FM_R/\ell\). Covariant Sugawara and the smooth-reference comparison therefore yield

$$
\boxed{\quad
\sum_{i=1}^{M_R}S_{f_i}^2
\leq C_F\ell F_{g,R}
+C_F\bigl(R/\ell+g^2\ell R\bigr).
\quad}
\tag{9}
$$

The same calculation for the shifted stress forms gives
\(\sum_i[T(w_i)+c_{w_i}I]\leq C_FF_{g,R}+C_Fg^2R\).
The compact-holonomy linear current correction is absorbed using the zero-mode Sugawara bound; the common cylinder scalar costs only the displayed finite term. The smooth-reference change costs \(O_N(g^2R)\). These are form inequalities, not assertions of independence between spatial cells.

For a fixed anchor color, perform anchor-Haar averaging on the perturbing quadratic form when restricting it to the physical Gauss space. The bound (9) is uniform in that rotation. Input and output coefficient states are anchor-color invariant, so their expectations of this averaged form equal those of the chosen colored square. Bounded spectral tests are averaged only after functional calculus; no identity between the spectral function of a color sum and a sum of spectral functions is used.

Combining (6) and (9), KLMN gives a constant \(\gamma_A>0\), independent of large \(R\), such that

$$
Q_R:=q_{0,R}^{\rm loc}
-\gamma_A\sum_{i=1}^{M_R}\widetilde A_i
\tag{10}
$$

is closed and semibounded on the original physical form domain. Here \(\widetilde A_i\) denotes the anchor-Haar-averaged form when required. For a dimensionless current square one may take \(\gamma_A=\varepsilon_Fg\); for a local stress one may take a fixed dimensionless \(\varepsilon_F>0\). The lower-bound scalar may be proportional to \(R\), which is harmless at each fixed \(R\). It is essential that \(\gamma_A\) does not tend to zero as the number of cells grows.

Thus the hard Coulomb interaction and its scalar cancellation are retained inside one closed form throughout the argument. No comparison of separately divergent electric expectations is needed.

## The block channel preserves the spectral tests

Take the proper-block output of target circumference \(R\), with protected core \(J_R\). Pack the preceding fixed-size profiles inside \(J_R\), with

$$
\frac{M_R}{R}\longrightarrow d_A>0
\qquad(R\to\infty).
\tag{11}
$$

For the input ensemble define its ordinary positive canonical output

$$
Y_{L,R}
=\sqrt{\mathcal C_R\!\left(\sum_jp_{L,j}P_{L,j}^2\right)}.
\tag{12}
$$

The no-subtraction instance of exterior-electric-metric.md gives

$$
E_*(R)\leq q_{0,R}^{\rm loc}[Y_{L,R}]
\leq R\bar e_L+C_{N,g}.
\tag{13}
$$

The full local core algebra lies in the normal multiplicative domain of the dual channel. The affiliated current and stress operators are the same local operators in this representation. Therefore, for every bounded Borel spectral function \(h\),

$$
\operatorname{Tr}\bigl(Y_{L,R}^2h(A_i^{\rm out})\bigr)
=\omega_L\bigl(h(A_i^{\rm in})\bigr).
\tag{14}
$$

The bounded local-normal extension used here is precisely the one in canonical-primary-realization.md after equation (8d). It applies to the actual complete current, including its local gauge calibration. In particular one does not replace the current by a finite CAR compression. Normality then passes (14) monotonically to the positive first moment when finite. Translation averaging makes the input expectations independent of the packed cell \(i\).

At fixed \(R\), the target Hamiltonian has compact resolvent. Equation (13) consequently makes the normalized vectors \(Y_{L,R}\) precompact in the physical Hilbert space. Strong Hilbert–Schmidt convergence of these positive amplitudes implies trace-norm convergence of their coefficient densities. The limiting vector remains an ordinary neutral positive physical amplitude. The lower semicontinuity used below is that of the closed form (10), not continuity of an unbounded current expectation under trace-norm convergence.

## An energy defect would repeat in every cell

Suppose (4) fails. Choose a sequence \(L_j\to\infty\), thresholds \(M_j\to\infty\), and \(\delta>0\) such that

$$
\omega_{L_j}\bigl((A-M_j)_+\bigr)\geq\delta.
\tag{15}
$$

The accepted local first-moment bound permits a subsequence on which

$$
a_j:=\omega_{L_j}(A)\longrightarrow a<\infty,
\qquad
\omega_{L_j}(A\wedge m)\longrightarrow b_m
\quad(m=1,2,\ldots).
\tag{16}
$$

The \(b_m\) increase, and let \(b=\sup_m b_m\). For each fixed \(m\), equation (15) eventually implies
\(\omega_{L_j}(A)-\omega_{L_j}(A\wedge m)\geq\delta\).
Hence

$$
a-b\geq\delta.
\tag{17}
$$

Fix \(R\), then take a further subsequence for which \(Y_{L_j,R}\to Y_R\) strongly. Equations (14) and (16), followed by monotone spectral convergence, give in every packed core cell

$$
\operatorname{Tr}(Y_R^2A_i)=b,
\qquad
\operatorname{Tr}(Y_{L_j,R}^2A_i)=a_j.
\tag{18}
$$

The same \(a,b\) apply to every \(R\); they were fixed from input spectral expectations before choosing the output subsequence. Anchor-Haar averaging leaves these expectations unchanged.

Apply lower semicontinuity to \(Q_R\) in (10), and use (13), (16), and (18):

$$
\begin{aligned}
q_{0,R}^{\rm loc}[Y_R]-\gamma_AM_Rb
&\leq\liminf_j
\left(q_{0,R}^{\rm loc}[Y_{L_j,R}]-\gamma_AM_Ra_j\right)\\
&\leq Re_*+C_{N,g}-\gamma_AM_Ra.
\end{aligned}
\tag{19}
$$

Since \(Y_R\) is a normalized physical trial,

$$
\boxed{\quad
\frac{E_*(R)}R
\leq e_*+\frac{C_{N,g}}R
-\gamma_A\frac{M_R}{R}(a-b).
\quad}
\tag{20}
$$

Sending \(R\to\infty\), the accepted bulk limit and (11), (17) give
\(0\leq-\gamma_Ad_A\delta<0\), a contradiction. This proves (4).

The same proof quantifies the role of excess density. If the large-\(L\) ensemble excess density is at most \(\Delta\geq0\), its right side in (20) has the additional term \(\Delta\). Consequently

$$
\lim_{M\to\infty}\limsup_{L\to\infty}
\omega_L\bigl((A-M)_+\bigr)
\leq\frac{\Delta}{\gamma_Ad_A}.
\tag{20a}
$$

Constants are uniform on a fixed bounded-energy-density class. In particular the tightness also holds uniformly in the stipulated ordered limit of vanishing excess allowance: otherwise a diagonal sequence of allowances tending to zero and circumferences tending to infinity would contradict the same argument. This is an asymptotic tail statement, not a finite-\(M\) rate.

The order is fixed: continuum construction first; then \(L_j\to\infty\) with \(R\) and every bounded spectral test fixed; finally \(R\to\infty\). The first moments are allowed to lose energy in the intermediate compactness step. That possible loss is exactly what (19) detects and the bulk variational principle excludes.

## Graph-norm consequence and limit

For a Hermitian packet \(S\), set \(S_M=S\mathbf1_{|S|\leq M}\). Equations (4)–(5) give

$$
\boxed{\quad
\lim_{M\to\infty}\limsup_{L\to\infty}
\sum_jp_{L,j}
\left\|(S-S_M)P_{L,j}\right\|_2^2=0.
\quad}
\tag{21}
$$

The analogous right-action identity holds for the positive amplitudes. Thus actual local current second moments, and canonical quadratic current pairings controlled by them, can be approximated uniformly by bounded spectral tests on these minimizing families.

The same reasoning applies after a fixed word of smooth local current unitaries: its affine Ward action sends a smooth current packet to another smooth current packet plus its calibrated scalar, so the corresponding conjugated positive square has the same fixed-profile packed form bound. This is a statement for those actual energy-regular current words. It is not an automatic graph-domain theorem for every bounded element of the generated von Neumann algebra.

The proof does not give a power-law tail, higher local stress moments, or arbitrary current-polynomial moments. It also does not identify a noninvertible primary with the current algebra or prove a nonzero mass response. Its new content is the absence of positive local current/stress energy escape in an ordinary positive tangent ensemble. The inherited polar-modulus ensembles belong to that class, but their polar partial isometries require their own transport argument.
