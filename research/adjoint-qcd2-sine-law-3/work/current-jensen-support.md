# Finite current mixing slope and spectral support

Date: 2026-11-15. Status: a new support theorem for normal states on arbitrary von Neumann algebras, with an unbounded affiliated generator and only a finite state second moment. Finite one-sided Wigner–Yanase mixing slopes along the complete generator orbit imply strong reduction of the state support. A positive resolvent response form, continuous-core dual-weight identity, and weak Lorentz-space differentiation supply the domain passage. The actual current-loop variational estimate supplies the slope hypothesis, so the physical current-vector constraint upgrades to strong current reduction. Under zero neutral mass response, the universal primary support is consequently central in the current algebra. Primary-sector absorption and mass nonvanishing remain open. The new derivation awaits independent review.

## The trace-class form

Let $S$ be self-adjoint on a Hilbert space, let $\rho\geq0$ be trace class with $\operatorname{Tr}\rho=1$, and suppose

$$
\operatorname{Tr}(\rho S^2)<\infty.
\tag{1}
$$

Put $X=\sqrt\rho$, $p=s(\rho)$, $U_s=e^{isS}$, and $\rho_s=U_s\rho U_s^*$. Use the finite-moment definitions

$$
\mathcal Q(\rho)=\operatorname{Tr}(X S X S),\qquad
\mathcal E(\rho)=2\left[\operatorname{Tr}(\rho S^2)-\mathcal Q(\rho)\right]
=\|[S,X]\|_2^2.
\tag{2}
$$

The congruence trace in (2) is nonnegative and finite. Its closed-product interpretation is the one in [the unbounded positive congruence calculation](square-root-support.md#the-unbounded-positive-congruence-weight).

For $0<t<1$ define

$$
D_s(t)=\mathcal E(\rho)-\mathcal E((1-t)\rho+t\rho_s)\geq0.
\tag{3}
$$

Both original orbit states have the same second moment and the same energy. Thus (3) is their exact density-convexity defect, not an estimate obtained by dropping a change of the second moment.

Assume there is a nonnegative locally bounded function $C(s)$ on $\mathbb R$ such that

$$
\limsup_{t\downarrow0}\frac{D_s(t)}t\leq C(s)
\qquad(s\in\mathbb R).
\tag{4}
$$

Then

$$
\boxed{\qquad [p,e^{isS}]=0\qquad(s\in\mathbb R).\qquad}
\tag{5}
$$

Local boundedness can be weakened to a measurable majorant with $\sqrt{\mathcal Q(\rho)+C(s)/2}$ locally integrable. There is no assumption on a lower density eigenvalue, a spectral gap, or a higher moment of $S$.

## The positive response form

Condition (1) implies that $X$ maps the entire Hilbert space into $\operatorname{Dom}S$ and that $SX$ is Hilbert–Schmidt, hence bounded. Its adjoint is the bounded extension of $XS$. This boundedness of $SX$ will matter later; merely belonging to a noncommutative $L^2$ space would not give it in a general semifinite representation.

Define

$$
T=\overline{X^{1/2}S},\qquad W=T^*T,
\qquad R_\lambda=(X^2+\lambda)^{-1}\quad(\lambda>0).
\tag{6}
$$

The operator $T$ is densely defined and closable. Indeed, its adjoint is the maximal product $SX^{1/2}$; that domain contains the finite positive spectral bands of $X$ and $\ker X$, hence is dense. Introduce the extended nonnegative closed form

$$
\boxed{\qquad
\mathfrak a[v]
=\frac2\pi\int_0^\infty
\lambda^{1/2}\|T R_\lambda v\|^2\,d\lambda.
\qquad}
\tag{7}
$$

An integrand is infinite when its vector is outside $\operatorname{Dom}T$. Closedness follows from closedness of $T$ and Fatou's lemma. Density of the form domain on the relevant orbit subspace will follow from the next estimate. Write $A$ for its associated positive operator there.

For any positive trace-class $\sigma$ with finite $S^2$ moment, set

$$
X_\tau=\sqrt{X^2+\tau\sigma},\qquad Z_\tau=X_\tau-X\geq0.
$$

Both $SX_\tau$ and $SZ_\tau$ are Hilbert–Schmidt. The finite-moment positive congruence identity gives

$$
\mathcal Q(\rho+\tau\sigma)-\mathcal Q(\rho)
=2\operatorname{Tr}(WZ_\tau)+\mathcal Q(Z_\tau^2)
\geq2\operatorname{Tr}(WZ_\tau).
\tag{8}
$$

All terms in the last inequality are nonnegative extended pairings; the left side is finite. The proof of this identity needs no trace-class inverse of $X$.

The positive square-root resolvent formula identifies the increasing limit of $Z_\tau/\tau$ as $\tau\downarrow0$. Explicitly, with $B_\lambda=R_\lambda^{1/2}\sigma R_\lambda^{1/2}$,

$$
\frac{Z_\tau}{\tau}
=\frac1\pi\int_0^\infty\lambda^{1/2}
R_\lambda^{1/2}
B_\lambda(1+\tau B_\lambda)^{-1}
R_\lambda^{1/2}\,d\lambda.
\tag{9}
$$

As $\tau$ decreases, the integrand increases in positive order. Its limit is $\lambda^{1/2}R_\lambda\sigma R_\lambda/\pi$. Pairing with $W$ and using monotone convergence gives

$$
2\lim_{\tau\downarrow0}\operatorname{Tr}\left(W\frac{Z_\tau}{\tau}\right)
=\frac2\pi\int_0^\infty\lambda^{1/2}
\operatorname{Tr}(W R_\lambda\sigma R_\lambda)\,d\lambda
=\operatorname{Tr}(\sigma A).
\tag{10}
$$

The equality is valid as an extended positive trace identity. It can be obtained first with finite-rank positive pieces of the weight $W$, and then by monotone convergence. This avoids asserting a bounded Fréchet derivative of the square root at a nonfaithful or noninvertible density. It also avoids identifying a possibly nonclosed formal Lyapunov product.

Take $\sigma=\rho_s$, and put $t=\tau/(1+\tau)$. Homogeneity of $\mathcal Q$ and equality of the orbit second moments imply

$$
\frac{\mathcal Q(\rho+\tau\rho_s)-\mathcal Q(\rho)}{\tau}
=\mathcal Q(\rho)+\frac{D_s(t)}{2t}.
\tag{11}
$$

Combining (4), (8), and (10) proves the new quantitative bound

$$
\boxed{\qquad
\operatorname{Tr}(\rho_s A)
\leq B(s):=\mathcal Q(\rho)+\frac12C(s)<\infty.
\qquad}
\tag{12}
$$

Thus the full finite mixing slope controls a positive response operator along every orbit state. The earlier complementary-vector condition does not contain this control.

## The complementary domain

Let

$$
r=\bigvee_{s\in\mathbb R}U_s pU_s^*.
\tag{13}
$$

This projection reduces $S$. Restrict everything to $r\mathcal H$; the conclusion on its orthogonal complement is automatic. In this restriction, the spans of the ranges of the $\rho_s^{1/2}$ are dense. Equation (12) therefore makes (7) densely defined. Write $q=1-p$ in this restricted space.

For any $v$ in the form domain of $A$, the part of (7) near $\lambda=0$ says

$$
\int_0^1\lambda^{-3/2}
\|T(\lambda R_\lambda v)\|^2\,d\lambda<\infty.
\tag{14}
$$

Consequently there is a sequence $\lambda_n\downarrow0$, drawn from the set where the integrand is defined, for which $T(\lambda_nR_{\lambda_n}v)\to0$. Spectral calculus gives $\lambda_nR_{\lambda_n}v\to qv$. Closedness of $T$ proves

$$
qv\in\ker T.
\tag{15}
$$

The form-domain vectors supplied by all the states in (12) span a dense subspace. Since $\ker T$ is closed, (15) yields

$$
\boxed{\qquad q\mathcal H\subset\ker T.\qquad}
\tag{16}
$$

In particular, $\operatorname{Ran}T^*\subset p\mathcal H$. Since $T^*=SX^{1/2}$ on its maximal domain and $SX=T^*X^{1/2}$ is everywhere defined, this also gives $qSX=0$. Equation (16) is obtained from the response form rather than by assuming that a support-cyclic domain is a current core.

## A resolvent commutator estimate

For $\varepsilon>0$ put

$$
p_\varepsilon=X(X+\varepsilon)^{-1},\qquad
F_\varepsilon=\frac{\varepsilon X}{(X+\varepsilon)^2}.
\tag{17}
$$

Then $p_\varepsilon\to p$ strongly, $0\leq F_\varepsilon\leq\tfrac14 I$, and $F_\varepsilon\to0$ strongly. Because $SX$ is bounded, $p_\varepsilon$ maps the entire Hilbert space into $\operatorname{Dom}S$, $Sp_\varepsilon$ is bounded, and the commutator $[S,p_\varepsilon]$ has a bounded extension.

The scalar Stieltjes identity

$$
\frac1{x+\varepsilon}
=\frac1\pi\int_0^\infty
\frac{\lambda^{1/2}}{\lambda+\varepsilon^2}
\frac1{x^2+\lambda}\,d\lambda
\qquad(x\geq0)
\tag{18}
$$

and (7) give, for every $v\in\operatorname{Dom}A^{1/2}$,

$$
a_\varepsilon:=(X+\varepsilon)^{-1}v\in\operatorname{Dom}T,
\qquad
\|Ta_\varepsilon\|^2\leq\frac{\mathfrak a[v]}{4\varepsilon}.
\tag{19}
$$

To see the constant, apply weighted Cauchy–Schwarz to the integral of $TR_\lambda v$ in (18). The second scalar factor is

$$
\frac1{2\pi}\int_0^\infty
\frac{\lambda^{1/2}}{(\lambda+\varepsilon^2)^2}\,d\lambda
=\frac1{4\varepsilon}.
$$

The vector integral converges in the graph norm of $T$, so (19) is an actual domain assertion.

Since $v=(X+\varepsilon)a_\varepsilon$ and $Xa_\varepsilon\in\operatorname{Dom}S$, the part $\langle Xa_\varepsilon,SXa_\varepsilon\rangle$ is real. Moreover $X^{1/2}a_\varepsilon\in\operatorname{Dom}T^*$ and $T^*X^{1/2}a_\varepsilon=SXa_\varepsilon$. Therefore

$$
\begin{aligned}
\left|\langle v,[S,p_\varepsilon]v\rangle\right|
&=2\varepsilon\left|\operatorname{Im}\langle a_\varepsilon,SXa_\varepsilon\rangle\right|\\
&\leq2\varepsilon\|Ta_\varepsilon\|\,\|X^{1/2}a_\varepsilon\|\\
&\leq\sqrt{\mathfrak a[v]}\,
\sqrt{\langle v,F_\varepsilon v\rangle}.
\end{aligned}
\tag{20}
$$

Applying Cauchy–Schwarz to a vector decomposition of $\rho_s$ now gives

$$
\boxed{\qquad
\left|\operatorname{Tr}(\rho_s[S,p_\varepsilon])\right|
\leq
\sqrt{\operatorname{Tr}(\rho_s A)}\,
\sqrt{\operatorname{Tr}(\rho_sF_\varepsilon)}
\leq\frac12\sqrt{B(s)}.
\qquad}
\tag{21}
$$

For each fixed $s$, the first right side tends to zero as $\varepsilon\downarrow0$. This is the support-preserving approximation that was missing from the vector-only argument. No bound comparing the Wigner–Yanase defect of $S$ with that of an arbitrary function of $S$ is used.

## Integration along the actual orbit

The finite second moment makes $s\mapsto\rho_s$ differentiable in trace norm. Thus $f_\varepsilon(s)=\operatorname{Tr}(\rho_sp_\varepsilon)$ is absolutely continuous and its derivative, up to the immaterial sign set by the orbit convention, is $i\operatorname{Tr}(\rho_s[S,p_\varepsilon])$.

Equation (21) has a locally integrable majorant. Dominated convergence therefore gives, for any finite $a<b$,

$$
\lim_{\varepsilon\downarrow0}
\left[f_\varepsilon(b)-f_\varepsilon(a)\right]=0.
\tag{22}
$$

Strong convergence of $p_\varepsilon$ and normality of each $\rho_s$ identify the limit as $\operatorname{Tr}(\rho_b p)-\operatorname{Tr}(\rho_a p)$. Taking $a=0$ shows

$$
\operatorname{Tr}(\rho_s p)=1,
\qquad U_s pU_s^*\leq p.
\tag{23}
$$

Applying the same inequality at $-s$ gives equality of the projections, proving (5).

## The general standard-form theorem

Let $M$ be a von Neumann algebra in standard form, let $\varphi$ be a normal state, and let $S=S^*$ be affiliated with $M$, with $\varphi(S^2)<\infty$. Put

$$
\alpha_s=\operatorname{Ad}e^{isS},\qquad
\varphi_s=\varphi\circ\alpha_{-s},\qquad p=s(\varphi),
$$

$$
\mathcal Q_\varphi(S)=\langle\xi_\varphi,SJSJ\xi_\varphi\rangle,
\qquad
\mathcal E_S(\varphi)=2\left[\varphi(S^2)-\mathcal Q_\varphi(S)\right].
\tag{24}
$$

The pairing is interpreted by the finite-moment positive congruence form. Assume

$$
0\leq \mathcal E_S(\varphi)
-\mathcal E_S((1-t)\varphi+t\varphi_s)
\leq C(s)t+o_s(t),
\tag{25}
$$

where $C$ is locally bounded. Then

$$
\boxed{\qquad[p,e^{isS}]=0\qquad(s\in\mathbb R).\qquad}
\tag{26}
$$

The locally integrable square-root majorant allowed after (5) also suffices here. No type I assumption is made in (24)–(26). The proof below replaces the type I domain step in (20); it does not assume that a bounded function of the Haagerup density preserves $\operatorname{Dom}S$.

We may restrict to $r=\bigvee_s\alpha_s(p)$, which reduces $S$. Strong continuity permits a countable dense set of angles in this join, so this corner is $\sigma$-finite. In the remainder of the argument $r=1$.

## The continuous-core response

Use the continuous core $\mathcal N$, its canonical semifinite trace $\tau$, and dual action $\theta_u$, normalized by

$$
\tau\circ\theta_u=e^{-u}\tau,
\qquad \theta_u(h_\omega)=e^{-u}h_\omega.
\tag{27}
$$

Here $h_\omega$ is the Haagerup density of a normal positive functional, and $\operatorname{tr}_{\!H}(h_\omega)=\omega(1)$. The fixed algebra of the dual action is $M$. The operator-valued weight and dual-weight conventions used below are those in [Haagerup–Junge–Xu, §1.1–1.2](https://arxiv.org/pdf/0806.3635).

Set

$$
X=h_\varphi^{1/2},\quad
T=\overline{X^{1/2}S},\quad W=T^*T,\quad
R_\lambda=(X^2+\lambda)^{-1}.
\tag{28}
$$

The established unbounded congruence construction gives this densely defined closed $T$. Its square $W$ may represent an unbounded normal weight rather than a bounded functional. Define the extended positive form

$$
A=\frac2\pi\int_0^\infty\lambda^{1/2}R_\lambda W R_\lambda\,d\lambda.
\tag{29}
$$

The integral means the integral of the closed nonnegative quadratic forms, as in (7). The scaling laws in (27) give

$$
\theta_u(X)=e^{-u/2}X,\quad
\theta_u(W)=e^{-u/2}W,\quad
\theta_u(R_\lambda)=e^uR_{e^u\lambda}.
$$

Changing variable in (29) therefore proves $\theta_u(A)=A$. Thus $A$ is an extended positive element of the original algebra $M$.

There is a genuine trace issue here: the individual integrands in (29) are not homogeneous, so the canonical Haagerup trace cannot be moved through that integral as if it were $\tau$. The following positive dual-weight calculation supplies the needed identity.

Write

$$
\mathsf T_\theta(B)=\int_{\mathbb R}\theta_u(B)\,du,
\qquad
\Gamma(C)=\int_{\mathbb R}e^u\theta_u(C)\,du.
\tag{30}
$$

If $C\geq0$ is $\tau$-trace class, its restricted functional $\omega_C(a)=\tau(Ca)$ on $M$ has dual weight

$$
\widehat\omega_C(B)
=\omega_C(\mathsf T_\theta(B))
=\tau(\Gamma(C)B).
$$

Consequently $\Gamma(C)=h_{\omega_C}$ and

$$
\operatorname{tr}_{\!H}\Gamma(C)=\tau(C).
\tag{31}
$$

Positive approximation extends this identity to positive weights, with either side allowed to be infinite.

Let $Y_\psi$ denote the extended positive right derivative of $\sqrt{h_\varphi+t h_\psi}$ at zero. The positive resolvent formula gives

$$
Y_\psi=\frac1\pi\int_0^\infty
\lambda^{1/2}R_\lambda h_\psi R_\lambda\,d\lambda.
\tag{32}
$$

For $C_\lambda=W^{1/2}R_\lambda h_\psi R_\lambda W^{1/2}$, the dual action satisfies $\theta_u(C_1)=e^{u/2}C_{e^u}$. Hence

$$
\Gamma(C_1)=\int_0^\infty\lambda^{1/2}C_\lambda\,d\lambda
=\pi W^{1/2}Y_\psi W^{1/2}.
\tag{33}
$$

On the other hand,

$$
A=\frac2\pi\mathsf T_\theta(R_1WR_1).
$$

The dual weight of $\psi$, together with (31)–(33), gives the exact extended positive identity

$$
\boxed{\begin{aligned}
\psi(A)
&=\frac2\pi\tau(h_\psi^{1/2}R_1WR_1h_\psi^{1/2})\\
&=2\operatorname{tr}_{\!H}(W^{1/2}Y_\psi W^{1/2}).
\end{aligned}}
\tag{34}
$$

Only positive operator-valued integrals and dual-weight identities occur in this derivation.

The congruence expansion (8), now in Haagerup $L^2$, and monotonicity of the positive square-root difference quotient imply

$$
\psi(A)\leq
\liminf_{t\downarrow0}
\frac{\mathcal Q_{\varphi+t\psi}(S)-\mathcal Q_\varphi(S)}t.
\tag{35}
$$

Applying (25) and homogeneity exactly as in (11) proves

$$
\boxed{\qquad
\varphi_s(A)\leq B(s):=\mathcal Q_\varphi(S)+\tfrac12C(s).
\qquad}
\tag{36}
$$

The infinite-value projection of the extended positive element $A$ is annihilated by every $\varphi_s$. Their support join is one in the restricted algebra, so that projection vanishes. Thus $A$ is a densely defined positive self-adjoint operator affiliated with $M$ on this corner.

## The measurable-product passage

The finite moment gives

$$
SX,XS\in L^2(M)\subset L^0(\mathcal N,\tau),
\tag{37}
$$

where products denote their finite-moment closures. The current $S$ itself need not be $\tau$-measurable. The required product identity is

$$
\boxed{\qquad \overline{T^*X^{1/2}}=SX.\qquad}
\tag{38}
$$

Here is the domain justification. Write $Y=SX$ in (37) and $F_n=1_{[-n,n]}(S)$. For any prescribed small trace complement, choose a projection $e\in\mathcal N$ on which both $Xe$ and $Ye$ are bounded. The finite-moment multiplication gives

$$
F_nYe=SF_nXe.
$$

For every vector $\eta$, the right inputs converge to $Xe\eta$ and their images converge to $Ye\eta$. Closedness of $S$ therefore puts $Xe\eta$ in $\operatorname{Dom}S$, with $SXe\eta=Ye\eta$. Thus the natural product $SX$ has a $\tau$-dense domain, and its closure is $Y$.

The product $T^*X^{1/2}$ extends that natural product. Its adjoint has a dense domain because it contains $X^{1/2}T$, whose domain contains the natural product domain of $XS$. The latter is Hilbert-space dense: cut $S$ by $F_n$ and use the densely defined measurable products $XSF_n$ on the exhausting spectral subspaces. Hence $T^*X^{1/2}$ is closable. Its closure has a $\tau$-dense domain and is $\tau$-measurable. Two closed $\tau$-measurable operators cannot be proper extensions of one another, so its extension of $Y$ equals $Y$, proving (38). This does not claim that the natural domain of $XS$ is $\tau$-dense, nor that a spectral function of $X$ preserves the domain of $S$.

The Stieltjes calculation (18)–(19) remains valid for unbounded positive $X$, because its resolvents are bounded and the integral converges in the graph norm of $T$. It gives the core form inequality

$$
r_\varepsilon W r_\varepsilon\leq\frac{A}{4\varepsilon},
\qquad r_\varepsilon=(X+\varepsilon)^{-1}.
\tag{39}
$$

For a bounded positive $\tau$-trace-class operator $R$ with $\tau(RA)<\infty$, the operators

$$
K=T r_\varepsilon R^{1/2},\qquad
B=X^{1/2}r_\varepsilon R^{1/2}
$$

belong to ordinary $L^2(\mathcal N,\tau)$. Equation (38), measurable-product closure, and trace Cauchy–Schwarz imply

$$
\begin{aligned}
\left|\tau\!\left(R\,i\varepsilon r_\varepsilon(SX-XS)r_\varepsilon\right)\right|
&=2\varepsilon|\operatorname{Im}\tau(K^*B)|\\
&\leq\sqrt{\tau(RA)}\,
\sqrt{\tau(RF_\varepsilon)},
\qquad
F_\varepsilon=\frac{\varepsilon X}{(X+\varepsilon)^2}.
\end{aligned}
\tag{40}
$$

The products on the first line agree with the closed measurable products by (38); both expressions are trace integrable. More explicitly, the outer factors $R^{1/2}r_\varepsilon$ and $r_\varepsilon R^{1/2}$ are bounded. Pulling a $\tau$-dense natural core for $T^*X^{1/2}$ back through the latter bounded factor still gives a $\tau$-dense domain: the complement of the preimage of a projection $e$ has trace at most $\tau(1-e)$, by the polar decomposition of $(1-e)r_\varepsilon R^{1/2}$. On that domain the two products agree algebraically; their measurable closures must therefore agree. This is the replacement for the vector-domain identity (20).

## Weak differentiation in the core

The orbit $s\mapsto\alpha_s(X)$ is differentiable in Haagerup $L^2$, with derivative

$$
\delta X=i(SX-XS).
\tag{41}
$$

That space embeds continuously into $L^{2,\infty}(\mathcal N,\tau)$. This follows from the dual homogeneity of its distribution functions. Use the Lorentz norms defined by generalized singular values; see [Akylzhanov–Ruzhansky, Definition 2.12](https://backoffice.biblio.ugent.be/download/8636236/8642844). The needed pairing is the elementary rearrangement Hölder inequality between $L^{2,\infty}$ and $L^{2,1}$.

Let $p_\varepsilon=X(X+\varepsilon)^{-1}$. The exact measurable resolvent identity gives

$$
\alpha_h(p_\varepsilon)-p_\varepsilon
=\varepsilon(\alpha_h(X)+\varepsilon)^{-1}
(\alpha_h(X)-X)(X+\varepsilon)^{-1}.
\tag{42}
$$

The bounded resolvents converge strongly, together with their adjoints. Multiplication by such a uniformly bounded convergent family is norm continuous on $L^{2,1}$. One can verify this first on bounded operators with finite trace support and then use their density in $L^{2,1}$. Thus (41)–(42), paired against any $L^{2,1}$ operator, prove the weak derivative

$$
\delta p_\varepsilon
=i\varepsilon r_\varepsilon(SX-XS)r_\varepsilon
\quad\text{in }\sigma(L^{2,\infty},L^{2,1}).
\tag{43}
$$

No assertion that $p_\varepsilon\operatorname{Dom}S\subset\operatorname{Dom}S$ occurs here.

Choose any normal positive extension $\widetilde\varphi$ of $\varphi$ to $\mathcal N$. Such an extension follows, for example, by representing a normal positive functional as a sum of vector functionals in a faithful normal representation. Write its $\tau$-density as $R\in L^1(\mathcal N,\tau)_+$, and set

$$
R_n=\min(R,n),\qquad R_{s,n}=\alpha_s(R_n).
\tag{44}
$$

Then $R_n\uparrow R$, $R_n\in L^1\cap L^\infty\subset L^{2,1}$, and the functional with density $R_{s,n}$ is dominated by $\widetilde\varphi\circ\alpha_{-s}$. In particular

$$
\tau(R_{s,n}A)\leq\varphi_s(A)\leq B(s),\qquad
\tau(R_{s,n}S^2)\leq\varphi(S^2).
\tag{45}
$$

The second inequality makes $s\mapsto R_{s,n}$ differentiable in ordinary $\tau$-$L^1$. Hence $f_{n,\varepsilon}(s)=\tau(R_{s,n}p_\varepsilon)$ is genuinely absolutely continuous. The weak derivative (43) identifies its derivative, with the sign fixed by the orbit convention. Equations (40) and (45) give

$$
|f'_{n,\varepsilon}(s)|
\leq\sqrt{B(s)}\sqrt{\tau(R_{s,n}F_\varepsilon)}
\leq\tfrac12\sqrt{B(s)}.
\tag{46}
$$

For fixed $s,n$, the first right side tends to zero because $F_\varepsilon\to0$ strongly and $R_{s,n}$ is trace class. Dominated convergence on any compact angle interval, followed by $p_\varepsilon\to p$, proves that $\tau(R_{s,n}p)$ is independent of $s$. Letting $n\to\infty$ gives

$$
\varphi_s(p)=\varphi(p)=1.
\tag{47}
$$

Therefore $\alpha_s(p)\leq p$ for every $s$, and using $-s$ proves (26). The support projection in (47) belongs to $M$, so the auxiliary normal extension has disappeared from the conclusion.

## The physical slope bound

The existing physical comparison gives the hypotheses of (25) for each actual full smooth anchored current packet. Retain the notation of [current-loop-defect.md](current-loop-defect.md): $\kappa_f>0$ is the extracted current-square coefficient, $C_{\rm rem}(s)$ is the residual refresh cost, and $C_{\rm col}(s)t$ is the color-average correction to the selected directional defect.

Apply the same fixed-angle, fixed-probability refresh at a positive density $d_f$ of disjoint packets in the canonical block realization of an admitted neutral tangent lift $\varphi$. The remainder estimate, directional Haar inequality, and nonnegativity of the final physical excess density imply

$$
0\leq d_f\left[
\bigl(C_{\rm rem}(s)+\kappa_f C_{\rm col}(s)\bigr)t
-\kappa_f\int_G D_{g,s}(t)\,dg
\right].
\tag{48}
$$

The anchored state is color invariant, so $D_{g,s}(t)$ is constant on the chosen adjoint orbit. With $S$ its fixed representative, (48) gives

$$
\boxed{\qquad
D_{S,s}(t)
\leq\left[\frac{C_{\rm rem}(s)}{\kappa_f}
+C_{\rm col}(s)\right]t.
\qquad}
\tag{49}
$$

These constants are locally bounded in $s$. The [complete loop estimate](current-loop-refresh.md) has an explicit quadratic free scalar in $s$ and smooth electric derivative profile $b-R_sb$; the remaining fixed-packet bounds are continuous on compact angle ranges. No uniformity as $|s|\to\infty$ is needed.

Thus the general theorem applies to the same full unbounded packet that was extracted from the actual electric form. It proves

$$
\boxed{\qquad
[p_\varphi,e^{isS_f^a}]=0
\quad\text{for every admitted neutral tangent lift and every full smooth packet.}
\qquad}
\tag{50}
$$

The physical conclusion uses the retained finite mixing slope, not a functional-calculus inequality transferring a defect estimate from $S$ to an arbitrary bounded function of $S$.

## The remaining primary component

Under $\beta_0=0$, [universal primary-support induction](tangent-support-induction.md) already puts the joint ordinary support $P$ in the current bidual and gives $PUP=0$ for every compact real primary unitary $U$. Equation (50) makes every individual support, and hence their join, commute with the generating full current unitaries. On the represented locally normal current algebra this upgrades the conclusion to

$$
\boxed{\qquad P\in Z(B^{**}),\qquad PUP=0.\qquad}
\tag{51}
$$

The represented interpretation of the bidual in (51) is the same one used for the common anchored folium in the support-induction note. The result does not assert faithfulness or uniqueness of that current representation.

The actual primary-induced current functional still satisfies $\mu_U(P)=0$ and $\mu_U(1-P)=1$. It now lies in a complementary central current component. A theorem placing that component in the normal current tangent folium, or another genuine primary-containing tangent operation, would exclude zero response. Local normality, finite index, and support-preserving cup or junction operations do not supply that return. Consequently this closes the current unitary-domain obstacle while leaving primary-sector absorption, $\beta_0<0$, and sine equality open.

There is also an exact limitation on reusing the new response weight. Strong reduction makes $S$ block diagonal for $p_\varphi$, while $X$ is supported there. Equations (28)–(29) therefore give $A=p_\varphi A p_\varphi$, and hence $\mu_U(A)=0$ under the zero-response hypothesis. More generally, let $\varphi_U=\varphi\circ\operatorname{Ad}U$ on the full anchored algebra. Its support lies in $1-P$, whereas $\varphi$ is supported in $P$. Since $P$ reduces every admitted current $S$, the square root of their mixture has orthogonal current blocks. For finite current moments this gives exactly

$$
\boxed{\quad
\mathcal E_S((1-t)\varphi+t\varphi_U)
=(1-t)\mathcal E_S(\varphi)+t\mathcal E_S(\varphi_U).
\quad}
\tag{52}
$$

Thus the primary refresh has zero extracted current Jensen defect under the same code hypothesis. This concerns the current term; no corresponding affine identity is asserted for the complete gauge/rotor energy. Further progress must use primary-sensitive sector information or a gauge comparison, rather than another iteration of these current response weights.
