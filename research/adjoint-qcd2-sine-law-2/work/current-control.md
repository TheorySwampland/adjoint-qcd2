# Local current removal with a uniform ground return

Date: 2026-10-30. Status: an actual removable smooth-current channel, a global form construction, a uniform no-jump return bound, and a controlled finite-current-word approximation to the exact positive ground. The removed channel is unbounded; its finite ground expectation is sufficient. This improves the bounded-channel criterion in [gaussian-current.md](gaussian-current.md). It supplies neither a uniform nonempty-word weight nor an odd-fermion Gram bound. A separate one-particle calculation in [current-path-control.md](current-path-control.md) excludes the proposed direct endpoint reflection for regular finite-time current paths.

## A genuine local current channel

Let $X_L\geq0$ be the normalized current ground, with $H_LX_L=E_LX_L$. The trace and norm below include the physical holonomy measure. Choose a fixed real smooth profile $f$, supported in a physical interval of length $\ell$, with zero integral. Write

$$
f_n=\frac1L\int_0^L f(x)e^{-2\pi inx/L}\,dx,
\qquad J^a(f)=\sum_n f_{-n}J_n^a.
\tag{1}
$$

Use the covariant anchored profiles in the full gauge problem. They are orthogonal to covariantly constant modes, and summing the adjoint color index gives a gauge-compatible map. The coefficient-space extraction in [current-refresh.md](current-refresh.md) proves that

$$
\Phi_f(Z)=\kappa_f\sum_aJ^a(f)ZJ^a(f),
\qquad
\kappa_f=\varepsilon\frac{4\pi^2bg^2}{\int|f'|^2},
\qquad 0<\varepsilon\leq1,
\tag{2}
$$

is a CP subchannel of the actual current jump form. Its complement is CP on the common current core and on the positive form sandwiches used for closure. For a fixed-shape profile of width $\ell$, $\kappa_f=c_f\varepsilon g^2\ell$.

No finite-mode compression of $J(f)$ is made. In particular this statement retains its exterior and one-leg terms and does not encounter the Choi-span obstruction to a compressed Kraus operator.

## A small fixed fraction gives a global closed form

The following smooth-current energy estimate controls the unbounded perturbation. Let $F_L$ be the sum of the two chiral free comparison forms, with their bounded covariant zero-current correction absorbed. For fixed profile shape,

$$
\sum_a\bigl(\|J^a(f)Z\|_2^2+\|ZJ^a(f)\|_2^2\bigr)
\leq C_N\ell F_L[Z]+C_{N,f}\|Z\|_2^2.
\tag{3}
$$

Here the normalization of $F_L$ includes $L^{-1}L_0$. To see the scaling, split a real-color current into positive, negative, and zero Fourier parts. Cauchy–Schwarz and Sugawara give

$$
\left\|\sum_{n>0}f_{-n}J_n^a\psi\right\|^2
\leq\left(\sum_{n>0}|f_n|^2\right)
\sum_{n>0}\|J_n^a\psi\|^2
\leq C_N\frac{\|f\|_2^2}{L}\langle\psi,L_0\psi\rangle.
$$

The creator norm differs by the central contraction $\kappa\sum_{n>0}n|f_n|^2$. This contraction is bounded for a scaled smooth profile, independently of $L$ and $\ell$. The zero-current term has the same grade bound. Decomposing a smooth adjoint section into real color components gives (3); the fixed finite color sum and the bounded holonomy shifts change only its constants. The right and left Hilbert–Schmidt actions are treated separately.

Consequently the symmetric form of (2) obeys

$$
\begin{split}
|\langle Z,\Phi_fZ\rangle|
&\leq\frac{\kappa_f}{2}
\sum_a\bigl(\|J^a(f)Z\|_2^2+\|ZJ^a(f)\|_2^2\bigr)\\
&\leq C\varepsilon g^2\ell^2F_L[Z]
+C_f\varepsilon g^2\ell\|Z\|_2^2.
\end{split}
\tag{4}
$$

The physical stability estimate controls $F_L$ by $H_L+C_Ng^2L$. Fix $\ell=c/g$. Choose the fraction $\varepsilon>0$ sufficiently small, depending only on the profile and the fixed stability constants. Equation (4) then has relative form bound strictly smaller than one, uniformly for $gL\geq1$. KLMN defines the self-adjoint closed form

$$
H_L'=H_L+\Phi_f
\tag{5}
$$

on the original physical form domain. The notation in (5) is a form sum; $\Phi_fX_L$ need not be a Hilbert–Schmidt vector. Its rate remains a positive constant times $g$ at the chosen physical scale.

The local covariant profile is smooth through the gauge transitions. The form bound and the inherited wall-capacity core therefore permit the same global exhaustion as for $H_L$. No additional boundary trace condition is imposed.

## Positivity and domination retain all other currents

On a regular holonomy domain write the normal-ordered split as $H=K-\Phi_{\mathrm{all}}$, keeping its original one-chiral killing term. Then

$$
H'=K-(\Phi_{\mathrm{all}}-\Phi_f).
\tag{6}
$$

Both jump forms in this comparison are CP. The positive resolvent expansion in [current-cone.md](current-cone.md) therefore gives cone-preserving resolvents and

$$
(H+\lambda)^{-1}\geq_{\mathscr P}(H'+\lambda)^{-1}
$$

for sufficiently large $\lambda$. More explicitly, the sandwich $B'=(K+\lambda)^{-1/2}(\Phi_{\mathrm{all}}-\Phi_f)(K+\lambda)^{-1/2}$ is cone preserving and is dominated in cone order by $B$ for the complete jump form. For a self-adjoint Hilbert–Schmidt field $Z$,

$$
|\langle Z,B'Z\rangle|
\leq\langle|Z|,B'|Z|\rangle
\leq\langle|Z|,B|Z|\rangle.
$$

Thus the same strict sandwich norm bound controls the positive Neumann series. Comparing its terms and then using the resolvent product formula for the semigroup gives

$$
\boxed{
e^{-tH}Z\geq e^{-tH'}Z\geq0,
\qquad Z\geq0.
}
\tag{7}
$$

The global form construction (4)–(5), the current-tail limit, and holonomy exhaustion preserve (7). This removes an actual current jump and keeps the complete remaining evolution. It is not a replacement of the exterior by a scalar energy estimate.

## Translation invariance improves the ground expectation

The exact positive ground obeys $[L_0,X_L(h)]=0$, as shown in [current-barrier.md](current-barrier.md). Its stability and trial bounds give

$$
\int J(h)\,dh\,\operatorname{Tr}(X_L(h)^2L_0)
\leq C_N(gL)^2
\qquad(gL\geq1).
\tag{8}
$$

Let $a_n=\int\sum_a\operatorname{Tr}(X_L^2J_{-n}^aJ_n^a)$. Sugawara bounds $\sum_{n>0}a_n$ and the zero-current contribution by the left side of (8). Grade diagonality removes products with unequal Fourier indices. In an unshifted real-color frame,

$$
\sum_a\|J^a(f)X_L\|_2^2
\leq C_N\sup_n|f_n|^2\int\operatorname{Tr}(X_L^2L_0)
+C_N\sum_{n>0}n|f_n|^2.
\tag{9}
$$

The estimate uses the affine central term for the creator contribution. The covariant anchored version follows by the same grade and Cartan-weight selection, with a fixed finite color factor. Its shifted Fourier coefficients still obey the uniform bound $|f_n(h)|\leq\|f\|_1/L$; the shifted central contraction has the same smooth-profile bound.

For the fixed profile shape, $\|f\|_1=O(\ell)$ and $\sum n|f_n|^2=O_f(1)$. Equations (8)–(9) therefore yield

$$
\sum_a\|J^a(f)X_L\|_2^2
\leq C_{N,f}(1+g^2\ell^2).
\tag{10}
$$

This is the improvement over (3): translation invariance replaces a sum of squared Fourier coefficients by their supremum. It cannot be asserted for an arbitrary localized state solely from its global energy bound.

For a positive $X$, $\operatorname{Tr}(XJXJ)\geq0$, and Hilbert–Schmidt Cauchy–Schwarz bounds it by $\operatorname{Tr}(X^2J^2)$. Hence the actual removed-jump expectation satisfies

$$
\boxed{
0\leq a_{f,L}:=\langle X_L,\Phi_fX_L\rangle
\leq C_{N,f}g,
\qquad \ell=c/g.
}
\tag{11}
$$

No fourth current moment or operator-domain assumption on $\Phi_fX_L$ enters this estimate.

## Uniform no-jump return

Define the positive subamplitude

$$
Y_{L,t}=e^{tE_L}e^{-tH_L'}X_L.
\tag{12}
$$

The ground equation and (7) give $0\leq Y_{L,t}\leq X_L$. Because $X_L$ is in the form domain of $H_L'$, its spectral measure has a finite first moment. Spectral Jensen and Cauchy–Schwarz imply

$$
\begin{split}
\|Y_{L,t}\|_2
&\geq\langle X_L,Y_{L,t}\rangle\\
&=\langle X_L,e^{-t(H_L'-E_L)}X_L\rangle\\
&\geq\exp\bigl[-t\langle X_L,(H_L'-E_L)X_L\rangle\bigr]
=e^{-ta_{f,L}}.
\end{split}
\tag{13}
$$

Thus at a fixed physical time $t=\theta/g$,

$$
\boxed{
0\leq Y_{L,\theta/g}\leq X_L,
\qquad
\|Y_{L,\theta/g}\|_2\geq e^{-C_{N,f}\theta}>0.
}
\tag{14}
$$

The bound is uniform in circumference. It uses the form expectation in (11), replacing the unnecessary bounded-CP-operator hypothesis of the earlier return lemma. It does not assert that $H_L'X_L$ exists as a vector.

For every bounded $A$, positivity of $X_L-Y_{L,t}$ gives

$$
G_{X_L}(A)\geq G_{Y_{L,t}}(A).
\tag{15}
$$

Consequently a local fermion Gram saturation of the original exact ground is inherited by this normalized subamplitude with only the fixed factor from (14). This is stronger than knowing that a separately constructed state has vanishing excess energy density.

## A finite selected-word approximation

The construction also gives an exact count identity. Mark only the extracted jumps $\Phi_f$, leaving every other current and the exterior in $H_L'$. At a finite positive approximation the Dyson expansion is

$$
e^{-t(H_L'-z\Phi_f)}
=\sum_{j\geq0}z^j\mathcal S_{t,j},
\qquad \mathcal S_{t,j}\ \text{CP},
\qquad 0\leq z\leq1.
\tag{16}
$$

Each coefficient retains the ordered integrals of the actual current jumps between complete $H_L'$ heat intervals. The same positive form limits define these coefficients in the present setting. One can equivalently work first with a finite current/grade core, pass each positive coefficient, and use the count bound below to exclude loss to infinitely many marked jumps.

The two-path normalization associated with the exact ground has the probability generating function

$$
\mathbb E(z^{N_1+N_2})
=e^{2tE_L}\langle X_L,e^{-2t(H_L+(1-z)\Phi_f)}X_L\rangle.
\tag{17}
$$

Differentiating at $z=1$ in the form sense inserts $\Phi_f$. Both exterior heat factors act on the exact ground, so

$$
\boxed{
\mathbb E(N_1+N_2)=2ta_{f,L},
\qquad \mathbb EN_i=ta_{f,L}.
}
\tag{18}
$$

This first derivative requires precisely the finite form expectation already proved. It is not a claim about a second current moment.

Put

$$
Z_{L,t}^{(K)}=e^{tE_L}\sum_{j=0}^{K}\mathcal S_{t,j}X_L.
$$

Then $0\leq Z_{L,t}^{(K)}\leq X_L$. If $R=X_L-Z_{L,t}^{(K)}\geq0$, positivity gives $\|R\|_2^2\leq\langle X_L,R\rangle$. The latter pairing is the probability that the first path has more than $K$ marked jumps. Markov's inequality and (18) prove

$$
\boxed{
\|X_L-Z_{L,t}^{(K)}\|_2^2
\leq\frac{ta_{f,L}}{K+1}
\leq\frac{C_{N,f}\theta}{K+1},
\qquad t=\theta/g.
}
\tag{19}
$$

The same statement holds for any fixed finite family of extracted profiles, after choosing a common small positive extraction fraction and marking their total count. Then (19) is a uniform approximation by a finite sum of genuine current-word contributions of bounded length, with all intervening exterior dynamics retained.

The sum includes the empty word. A positive lower bound on $a_{f,L}$, available for suitable profiles from the reflected-current corollary in [current-occupation.md](current-occupation.md), does not alone give a uniform probability of a nonempty word: a fixed mean can be carried by rare arbitrarily large counts. A bound on a higher count moment, or a local relative ground-energy estimate under a strengthened jump, is still required for that inference.

For example, a uniform bound $\inf\operatorname{spec}(H_L-s\Phi_f)\geq E_L-C_sg$ at one fixed $s>0$, together with a valid positive jump expansion, would bound the generating function at $z=1+s$ by $e^{2C_sgt}$. A uniform positive mean and this exponential moment would give a positive nonempty-event probability. The global relative form estimate (4) supplies only an extensive lower-energy error and does not prove this local spectral estimate.

## The remaining odd-field step

The return and count estimates above concern current jumps, which are quadratic fermion operators. They do not provide the odd-field mass pairing. A conditional current refresh may remain entirely inside a parity block, and large reflected-current occupation can coexist with a vanishing extensive single-fermion Gram form. Neither (14) nor (19) turns the even current witness into a mass witness.

The direct Gaussian endpoint alternative has a stronger obstruction than equal-time gauge locality alone. The actual chiral one-particle drift $D$ and multiplication controls obey $[D,M_a]=M_{a'}$ and $[M_a,M_b]=M_{[a,b]}$. Thus regular finite-current paths remain complex adjoint multiplication followed by translation. [current-path-control.md](current-path-control.md) proves that their relative endpoint controls cannot realize the finite-rank Majorana or local-cubic reflection $-I+2P_W$, except on endpoints already invariant under that reflection. Its band-distance estimate is extensive. The note explicitly retains the analytic-domain and singular-limit caveats, so it does not exclude a comparison of whole positive path mixtures.

The actual advance is an exterior-retaining local subamplitude with uniform norm and a finite selected-word approximation, obtained without assuming a bounded local current or a uniform bulk gap. A nonempty-word return estimate and a mechanism linking those words to an odd mass Gram remain separate tasks.
