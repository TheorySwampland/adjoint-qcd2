# The square-root response at a state-support boundary

Status: a strong natural-cone boundary expansion for arbitrary normal positive functionals, including type III algebras and nonfaithful states. An extended positive congruence weight gives the corresponding square-root gain for an unbounded current with a finite state second moment. Strict gain is established when the current has a nonzero component from the state's natural vector to the complementary support. Promoting the vanishing of that component to strong spectral support reduction still requires a domain argument. No physical mass nonvanishing is claimed here.

Update, 2026-11-15: [current-jensen-support.md](current-jensen-support.md) supplies that domain argument using the stronger finite current-loop mixing slope retained by the physical refresh estimate. It proves strong current-support reduction in general standard form. The boundary expansion here remains an input; primary-sector absorption and mass nonvanishing are still open.

## General boundary expansion

Let \((M,\mathcal H,J,\mathcal P)\) be a standard form, and let \(\varphi,\psi\in M_*^+\). Write \(\xi_\varphi,\xi_\psi\in\mathcal P\) for their canonical vectors, and put

\[
p=s(\varphi),\qquad q=1-p,\qquad
\psi_q(a)=\psi(qaq).
\tag{1}
\]

Then

\[
\boxed{\qquad
\xi_{\varphi+t\psi}
=\xi_\varphi+\sqrt t\,\xi_{\psi_q}+o_{\mathcal H}(\sqrt t),
\qquad t\downarrow0.
\qquad}
\tag{2}
\]

No semifinite trace, density eigenvalue gap, or uniform lower bound on the density is assumed. The case \(\varphi=0\) is immediate, so assume it is nonzero below.

## The affinity derivative

Use relative modular operators with the convention

\[
S^0_{\omega,\varphi}(a\xi_\varphi)=p a^*\xi_\omega,
\qquad
\Delta_{\omega,\varphi}=S_{\omega,\varphi}^*S_{\omega,\varphi}.
\tag{3}
\]

The support correction is the left projection \(p\). Consequently

\[
\Delta_{\varphi,\varphi}\xi_\varphi=\xi_\varphi,
\qquad
\|\Delta_{\psi,\varphi}^{1/2}\xi_\varphi\|^2=\psi(p).
\tag{4}
\]

Moreover, with \(p'=JpJ\),

\[
\Delta_{\omega,\varphi}^{1/2}\xi_\varphi
=Jp\xi_\omega=p'\xi_\omega,
\qquad
\langle\xi_\varphi,\Delta_{\omega,\varphi}^{1/2}\xi_\varphi\rangle
=\langle\xi_\varphi,\xi_\omega\rangle.
\tag{5}
\]

The relative modular form is additive in its first functional:

\[
\Delta_{\varphi+t\psi,\varphi}
=\Delta_{\varphi,\varphi}\dotplus t\Delta_{\psi,\varphi}.
\tag{6}
\]

Here \(\dotplus\) is the closed positive form sum. To include a nonfaithful denominator precisely, restrict to \(p'\mathcal H=\overline{M\xi_\varphi}\). The represented algebra is the faithful image of \(zM\), where \(z\) is the central support of \(p\), and its commutant is \(p'M'p'\). The vector functional of \(\xi_\varphi\) is faithful on that commutant. The corresponding spatial derivative has form value \(\omega(apa^*)\) on \(a\xi_\varphi\), exactly the form in (3). Spatial derivatives add as closed forms. The zero complement of \(p'\mathcal H\) causes no additional term in (5) or (6). These facts are the nonfaithful relative Tomita construction and the spatial-derivative form sum in [Hiai, Definition 12.1, Proposition 13.14(1), and Remark 13.15](https://arxiv.org/pdf/2004.02383).

For completeness, the following elementary perturbation fact handles the unbounded operators in (6). Suppose \(A,B\geq0\) are self-adjoint, \(A\xi=\xi\), and \(b=\|B^{1/2}\xi\|^2<\infty\). Then

\[
\left.\frac d{dt}\right|_{0+}
\langle\xi,(A\dotplus tB)^{1/2}\xi\rangle
=\frac b2.
\tag{7}
\]

Indeed, scalar spectral Jensen gives the upper bound

\[
\langle\xi,(A\dotplus tB)^{1/2}\xi\rangle
\leq\|\xi\|^2\sqrt{1+t b/\|\xi\|^2}.
\]

For the lower bound put \(B_n=\min(B,n)\). Form order and square-root operator monotonicity bound the left side below by its value with \(B_n\). The square-root resolvent representation gives, for bounded \(B_n\),

\[
\left.\frac d{dt}\right|_{0+}
\langle\xi,(A+tB_n)^{1/2}\xi\rangle
=\frac{\langle\xi,B_n\xi\rangle}{\pi}
\int_0^\infty\frac{\lambda^{1/2}}{(1+\lambda)^2}\,d\lambda
=\frac12\langle\xi,B_n\xi\rangle.
\]

The resolvent difference quotient is dominated, after multiplication by \(\lambda^{1/2}\), by
\(\|B_n\|\|\xi\|^2\lambda^{-1/2}/(1+\lambda)\), which is integrable. Thus the differentiated integral is justified even if \(A\) has a kernel. Letting \(n\to\infty\) proves (7).

Equations (4)–(7) yield the exact one-sided affinity derivative

\[
\boxed{\qquad
\langle\xi_\varphi,\xi_{\varphi+t\psi}\rangle
=\varphi(1)+\frac t2\psi(p)+o(t).
\qquad}
\tag{8}
\]

## Strong convergence to the complementary face

Set

\[
Z_t=\frac{\xi_{\varphi+t\psi}-\xi_\varphi}{\sqrt t}.
\]

Using (8) and the norms of the representing vectors gives

\[
\|Z_t\|^2
=\frac{2\varphi(1)+t\psi(1)
-2\langle\xi_\varphi,\xi_{\varphi+t\psi}\rangle}{t}
\longrightarrow\psi(q).
\tag{9}
\]

On the other hand \(q\xi_\varphi=0\), and hence

\[
\|qZ_t\|^2=\psi(q),
\qquad
\langle qZ_t,a qZ_t\rangle=\psi(qaq)
\quad(a\in M).
\tag{10}
\]

Thus \(\|pZ_t\|\to0\). Every \(Z_t\) is fixed by \(J\), so also \(\|(JpJ)Z_t\|\to0\). Consequently

\[
W_t=qJqJZ_t
=t^{-1/2}qJqJ\xi_{\varphi+t\psi}\in\mathcal P,
\qquad
\|Z_t-W_t\|\longrightarrow0.
\tag{11}
\]

The vector functional of \(qZ_t\) is exactly \(\psi_q\) by (10); replacing that vector by \(W_t\) changes its functional by a norm tending to zero. The norm continuity of the inverse natural-vector map therefore gives \(W_t\to\xi_{\psi_q}\), proving (2). The relevant standard-form continuity is [Hiai, Theorem 3.12](https://arxiv.org/pdf/2004.02383). Positivity of the difference \(Z_t\) is not needed for this proof; the compressed vector in (11) is positive directly.

For the normalized affine mixture \(\varphi_t=(1-t)\varphi+t\psi\), homogeneity gives the useful equivalent form

\[
\xi_{\varphi_t}
=\sqrt{1-t}\,\xi_\varphi+\sqrt t\,\xi_{\psi_q}
+o_{\mathcal H}(\sqrt t).
\tag{12}
\]

## A bounded support-moving direction

Let \(S=S^*\in M\) be bounded and let

\[
Q_\varphi(S)=\langle\xi_\varphi,SJSJ\xi_\varphi\rangle,
\qquad
\mathcal E_S(\varphi)=2\bigl[\varphi(S^2)-Q_\varphi(S)\bigr].
\tag{13}
\]

For \(U_s=e^{isS}\), put \(\psi_s(a)=\varphi(U_s^*aU_s)\), \(\eta_s=\xi_{(\psi_s)_q}\), and \(\varphi_{t,s}=(1-t)\varphi+t\psi_s\). The orbit preserves the \(S^2\) expectation. Substituting (12) into the bounded quadratic form in (13) gives

\[
\boxed{\qquad
\mathcal E_S(\varphi)-\mathcal E_S(\varphi_{t,s})
=4\sqrt t\,c_s+o(\sqrt t),
\qquad
c_s=\langle\xi_\varphi,SJSJ\eta_s\rangle\geq0.
\qquad}
\tag{14}
\]

The cross term is nonnegative because \(SJSJ\) preserves the natural cone. If \(qSp\ne0\), then \(c_s>0\) for some sufficiently small nonzero \(s\). To see this, let \(r_s=s((\psi_s)_q)\); it is the range-support projection of \(qU_sp\). The natural-cone support criterion gives

\[
c_s=0\quad\Longleftrightarrow\quad pS r_s=0.
\tag{15}
\]

But bounded functional calculus gives

\[
\frac{pSqU_sp}{s}\longrightarrow i\,pSqSp
=i\,(qSp)^*(qSp)\ne0
\]

in operator norm. Thus \(pS r_s\) is nonzero for sufficiently small nonzero \(s\), proving the claim.

The conclusion is qualitative and stronger than a finite-circle density expansion: a bounded direction that moves the support creates a gain of order \(\sqrt t\) in the intrinsic infinite-volume pairing. A cost bounded by \(Ct\) would be insufficient to offset that gain. A bounded function of the actual current packet is not automatically an extractable physical Coulomb direction. The following extension works with that unbounded packet itself.

## The unbounded positive congruence weight

Let \(S=S^*\) be affiliated with \(M\), and assume only

\[
\varphi(S^2)<\infty.
\tag{16}
\]

Use the Haagerup realization \(\mathcal H=L^2(M)\), write \(X=h_\varphi^{1/2}\), and retain its crossed product \(\widetilde M\), trace \(\tau\), and dual action \(\theta\). Condition (16) says that the closed product \(SX\) is in \(L^2(M)\). Set

\[
T=\overline{X^{1/2}S},\qquad W=T^*T.
\tag{17}
\]

These are actual densely defined operators on the crossed-product representation space. The dense-domain point can be checked without an inverse-density bound. The product \(X^{1/2}S\) is densely defined by first cutting \(S\) spectrally; multiplication of a \(\tau\)-measurable operator by a bounded operator has a \(\tau\)-dense domain. Its formal adjoint \(SX^{1/2}\) is also densely defined: on a bounded spectral band \(e_n=1_{[1/n,n]}(X)\), the \(\tau\)-dense domain of the measurable product \(SX\) intersects \(e_n\mathcal H_{\widetilde M}\) densely. Applying the bounded invertible \(X^{1/2}|_{e_n}\) gives a dense subset of that band in the domain of \(SX^{1/2}\). The union of the bands, together with \(\ker X\), is dense. Thus \(X^{1/2}S\) is closable, proving (17).

Since \(\theta_u(X)=e^{-u/2}X\) and \(\theta_u(S)=S\),

\[
\theta_u(W)=e^{-u/2}W.
\tag{18}
\]

The positive self-adjoint operator \(W^2\) therefore has dual degree one. It is the Haagerup density of a normal semifinite weight \(\vartheta\), possibly unbounded. This uses the weight correspondence of [Hiai, Lemma 11.2](https://arxiv.org/pdf/2004.02383), which does not require \(\tau\)-measurability of the weight density. Write \(\vartheta=\sum_i\vartheta_i\) as a sum of bounded normal positive functionals, using the normal-weight theorem. Finite partial sums \(\vartheta_F\) increase to \(\vartheta\), and

\[
W_F=h_{\vartheta_F}^{1/2}\in L^2(M)_+,
\qquad W_F\uparrow W
\quad\text{in positive-form order}.
\tag{19}
\]

The sum representation is [Hiai, Theorem 7.2(v)](https://arxiv.org/pdf/2004.02383). Equation (19) defines the extended positive pairing

\[
\mathcal K_{X,S}(Y)
=\sup_F\langle W_F,Y\rangle
\in[0,\infty],
\qquad Y\in L^2(M)_+.
\tag{20}
\]

It is independent of the chosen weight decomposition. Equivalently it is the extended trace pairing \(\operatorname{tr}(WY)\), obtained by monotone convergence of the corresponding relative modular forms. In particular, it is lower semicontinuous in the \(L^2\) norm, as a supremum of continuous positive linear functionals on the positive cone. Its zero set is exact:

\[
\mathcal K_{X,S}(Y)=0
\quad\Longleftrightarrow\quad s(W)s(Y)=0.
\tag{21}
\]

This follows first for each positive \(L^2\) vector \(W_F\) from natural-cone support orthogonality, and then from \(\bigvee_Fs(W_F)=s(W)\).

The extended pairing matches the finite-moment canonical current form. If \(Y\geq0\) also satisfies \(SY\in L^2(M)\), then

\[
\mathcal K_{X,S}(Y)
=\|\overline{X^{1/2}S Y^{1/2}}\|_2^2
=\langle SX,YS\rangle<\infty.
\tag{22}
\]

To justify the passage, use bounded spectral cutoffs \(S_n\). For every bounded Hermitian \(A\), Haagerup trace Cauchy–Schwarz gives

\[
\|X^{1/2}A Y^{1/2}\|_2^2
=\operatorname{tr}(XAYA)
\leq\|AX\|_2\|AY\|_2.
\tag{23}
\]

Taking \(A=S_n-S_m\) proves convergence of the middle products in \(L^2\). Their limit is the closed product in (22). Their squared norms converge to \(\langle SX,YS\rangle\). The closed positive form in (17) and monotone definition (20) give the same squared norm. No fourth current moment is used.

## The unbounded support-opening gain

Keep \(\psi_s(a)=\varphi(e^{-isS}ae^{isS})\) and \(\varphi_{t,s}=(1-t)\varphi+t\psi_s\). The \(S^2\) moment is unchanged. Put

\[
Z_t=\xi_{\varphi_{t,s}},\qquad
D_t=Z_t-\sqrt{1-t}\,X.
\tag{24}
\]

Square-root operator monotonicity in the Haagerup realization gives \(D_t\geq0\), and (12) gives \(D_t/\sqrt t\to\eta_s\). Both \(SZ_t\) and \(SX\) belong to \(L^2\), so \(SD_t\) does too. Equation (22) permits the exact finite-moment expansion

\[
Q_{Z_t}(S)
=(1-t)Q_X(S)
+2\sqrt{1-t}\,\mathcal K_{X,S}(D_t)
+Q_{D_t}(S),
\qquad Q_{D_t}(S)\geq0.
\tag{25}
\]

Here \(Q_Y(S)=\langle SY,YS\rangle\), agreeing with (13) where the latter is bounded. Lower semicontinuity in (20) therefore yields

\[
\boxed{\qquad
\liminf_{t\downarrow0}
\frac{\mathcal E_S(\varphi)-\mathcal E_S(\varphi_{t,s})}{\sqrt t}
\geq4\,\mathcal K_{X,S}(\eta_s).
\qquad}
\tag{26}
\]

The coefficient can be infinite; a positive coefficient is sufficient for the variational application.

A useful strictness condition is

\[
qSX\ne0\quad\text{as a vector in }L^2(M).
\tag{27}
\]

Indeed, the support of \(W=T^*T\) contains the left support of \(SX\): the range of \(SX\) is contained in the closure of the range of \(T^*\), since \(T^*X^{1/2}\) agrees with \(SX\) on its natural dense domain. If \(\mathcal K_{X,S}(\eta_s)=0\), (21) gives \(r_s SX=0\), where \(r_s=s(\eta_s)\) is the range-support of \(qe^{isS}p\). But \(qe^{isS}X\) has left support in \(r_s\). Thus that vanishing would imply

\[
\langle SX,qe^{isS}X\rangle=0.
\tag{28}
\]

The finite moment in (16) supplies ordinary strong differentiability of the unitary group on the vector \(X\), giving

\[
\frac1s\langle SX,qe^{isS}X\rangle
\longrightarrow i\,\|qSX\|_2^2\ne0.
\tag{29}
\]

Consequently \(\mathcal K_{X,S}(\eta_s)>0\) for all sufficiently small nonzero \(s\), and (26) gives a strict square-root gain for the actual unbounded direction.

Equations (16)–(29) establish the weighted passage missing from a bare use of (2). Their conclusion is stated in the vector-domain form (27). For an unbounded generator, the converse condition \(qSX=0\) must not be silently promoted to \([p,e^{isS}]=0\): that promotion requires a suitable invariant operator core or a separate domain-invariance argument. This distinction matters if the physical variational estimate rules out (27) for every smooth current packet. It would then prove vanishing of the complementary current vector, while strong reduction of the complete current algebra remains an additional step.
