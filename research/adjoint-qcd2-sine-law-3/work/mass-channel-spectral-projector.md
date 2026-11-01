# The mass fusion channel at every energy

Status: an exact spectral separation for the physical Haar ground representation and a quantitative low-energy bound for spatially averaged physical mass tests. Finite index and fusion adjointness place the complete mass spectral measure in the adjoint character channel, but do not distinguish its zero-energy atom. The actual local ground dynamics gives an \(O(R^{-1})\) energy moment for a mass average of length \(2R\), without a mass gap or boost assumption. No nonzero limiting fluctuation norm, neutral condensate, or sine lower bound is established.

## Physical Haar implementation

Start with a physical tangent ground state and average it by the constructed Haar operation. Denote the resulting ground state by \(\omega_H\), with GNS vector \(\Omega\) and time generator \(K\geq0\), \(K\Omega=0\). It is invariant under every physical cup \(\Phi_\lambda\). The [physical adjoint identity](physical-defect-adjoint.md) gives

$$
\omega_H(A^*\Phi_\lambda(B))
=\omega_H(\Phi_{\bar\lambda}(A)^*B).
\tag{1}
$$

On the dense test vectors define

$$
T_\lambda\pi(A)\Omega=\pi(\Phi_\lambda(A))\Omega.
\tag{2}
$$

Kadison's inequality and \(\omega_H\Phi_\lambda=\omega_H\) make \(T_\lambda\) a contraction. Equation (1) gives \(T_\lambda^*=T_{\bar\lambda}\). The normalized fusion law therefore yields a finite commuting family of normal operators. The physical source maps commute with time and space translations on the separating test algebra, so these contractions commute with the spectral projections of both translation generators.

Let \(a\) be an integrable current label. With the unitary modular matrix in the conventions of the cup construction, set

$$
\mathsf P_a
=S_{0a}\sum_\lambda d_\lambda\overline{S_{\lambda a}}\,T_\lambda.
\tag{3}
$$

These are orthogonal spectral projections, some of which can vanish in this physical representation. Indeed, the normalized fusion characters are

$$
r_{\lambda b}=\frac{S_{\lambda b}}{d_\lambda S_{0b}},
$$

and modular unitarity makes (3) act as \(\delta_{ab}\) on each character. Thus \(\mathsf P_a\) commutes with the complete physical translation spectrum, rather than selecting an energy level.

## The adjoint projector does not select the vacuum

Choose a bounded, centered physical mass-band density \(B_Q\), with compact time smoothing and the norm-local approximation from the inherited source theorem. Its two separately smeared fermion legs and the current/gauge multiplicative domain give

$$
\Phi_\lambda(B_Q)=r_{\lambda,\mathrm{adj}}B_Q.
\tag{4}
$$

The relation is retained when the local leg truncations are removed at fixed band. The identity component of the scalar subtraction is excluded from \(B_Q\). Hence

$$
\mathsf P_{\mathrm{adj}}\pi(B_Q)\Omega
=\pi(B_Q)\Omega,
\qquad \omega_H(B_Q)=0.
\tag{5}
$$

The second equality is the Haar mean of a nontrivial fusion character; it is not a statement that the individual orbit phases have zero mass response.

For \(t\geq0\) and real spatial displacement \(x\), define

$$
C_Q(t,x)=
\langle B_Q\Omega,e^{-tK}e^{ixP}B_Q\Omega\rangle.
$$

Commutation with translations gives the exact all-energy Ward factorization

$$
\boxed{\quad
\langle T_\lambda B_Q\Omega,
e^{-tK}e^{ixP}T_\mu B_Q\Omega\rangle
=\overline{r_{\lambda,\mathrm{adj}}},
r_{\mu,\mathrm{adj}}\,C_Q(t,x).
\quad}
\tag{6}
$$

Equivalently, the positive joint spectral measure

$$
C_Q(t,x)=\int_{[0,\infty)\times\mathbb R}
e^{-tE}e^{ipx}\,d\mu_Q(E,p)
\tag{7}
$$

lies wholly in the same adjoint fusion channel at every energy. Its atom at \((E,p)=(0,0)\) is not selected by (3). A finite-index positive or completely positive bound controls local norms and state comparisons before that spectral projection. It supplies no positive lower bound on this particular atom merely by locating the full vector in (5).

In a finite Haar orbit with weights \(\nu(y)\), the inherited spatial mean theorem identifies the atom seen by the mass average as

$$
\kappa_Q
=\sum_y\nu(y)|y(B_Q)|^2.
\tag{8}
$$

The [ground-channel argument](null-spectral-bridge.md#the-actual-mass-channel-needs-no-boost-hypothesis) puts this spatially invariant mass vector at zero energy, without a Poincaré assumption. Uniform physical mass-band convergence gives
\(\kappa_Q\to\sum_y\nu(y)|\mathfrak m(y)|^2\).
The [Haar atom bound](haar-index-bound.md) controls the positive \(\nu(y)\), but a positive response \(\mathfrak m(y)\) still has to be obtained dynamically. A nonzero value of (8) in the source-removed channel is likewise a statement about additional ground components, rather than a consequence of the excitation character.

## An actual spatial-average energy bound

The available local dynamics does give a quantitative spectral estimate. Let \(B=B^*\) be an energy-smooth physical local test and \(\delta(B)=i[K,B]\) its bounded derivation. Define

$$
B_R=\frac1{2R}\int_{-R}^{R}\sigma_x(B)\,dx,
\qquad
F_B(u)=\|[B,[K,\sigma_u(B)]]\|.
$$

For a strictly local test and its bounded local derivation, \(F_B\) has compact support by physical locality. The actual mass-band tests can instead be used with their Schwartz quasilocal tails: the leg truncation estimates apply to the compact time filter and to its derivative, so \(F_{B_Q}\) is integrable. Put

$$
\mathcal I_B=\int_{\mathbb R}F_B(u)\,du<\infty.
\tag{9}
$$

The ground relation and bounded commutator justify the exact first-moment identity

$$
\langle B_R\Omega,K B_R\Omega\rangle
=\frac12\omega_H([B_R,[K,B_R]]).
$$

Expanding the averages and using spatial invariance gives

$$
\begin{aligned}
0\leq\langle B_R\Omega,K B_R\Omega\rangle
&\leq\frac1{8R^2}
\int_{-2R}^{2R}(2R-|u|)F_B(u)\,du\\
&\leq\frac{\mathcal I_B}{4R}.
\end{aligned}
\tag{10}
$$

Consequently, for every \(\varepsilon>0\),

$$
\boxed{\quad
\|\mathbf1_{[\varepsilon,\infty)}(K)B_R\Omega\|^2
\leq\frac{\mathcal I_B}{4\varepsilon R}.
\quad}
\tag{11}
$$

This is a bound for the actual ground Hamiltonian and local physical mass channel. It uses neither a formal null current Hamiltonian nor an excitation gap. The constants depend on the fixed physical band and time filter; no uniform point-field cutoff removal is asserted.

The same estimate applies to a physical cup-output GNS state. If \(P_V=VV^*\) reduces its time translations, projecting the vector by \(I-P_V\) can only decrease the positive first moment. Thus (11) controls the positive-energy leakage of the exact extra-source vector used in the branch-variance criterion.

## The remaining estimate is a norm bound

Equations (10)–(11) show that large spatial mass averages have vanishing positive-energy content away from zero. They do not ensure that the vectors themselves retain nonzero norm. The strong spatial mean limit is

$$
B_R\Omega\longrightarrow\Pi_{\mathrm{sp}}B\Omega,
\qquad
\lim_{R\to\infty}\|B_R\Omega\|^2=\kappa_B.
\tag{12}
$$

The new energy estimate is compatible with \(\kappa_B=0\), including a fluctuation norm that decreases with \(R\). To prove a nonzero neutral mass response through this route, one still needs a lower bound on that limiting mass norm at some controlled physical band, followed by the physical source limit. To prove sine saturation, the corresponding **source-removed** norm instead has to vanish, together with the target-minimum selection requirement.

Thus exact finite index, fusion Ward identities, positive ground energy, and a finite local fluctuation-energy budget provide different pieces of information. The first two fix the representation channel; the last two give (11). None of the estimates established here supplies the missing nonzero vacuum mass atom or the required source-selection value. A proposed anomaly argument must determine that same atom of the specified mass source, rather than an unrelated higher composite order parameter.
