# What reflection positivity supplies for center contraction

Date: 2026-10-29. Status: exact integrated flux identities, a quantitative reduction of the vortex criterion to sector suppression, and a precise obstruction to obtaining that suppression from the presently proved reflection inequality. No strict string-tension lower bound is obtained. This note concerns the proposed use of [NS reflection positivity](ns-reflection.md) in the [vortex route](vortex-source.md).

## Integrated twist identity

At a finite Hamiltonian cutoff let $Z$ denote the revised center generator, chosen on an odd link so that its eigenvalue in sector $k$ is $\zeta^k$. Write

$$
\mathcal Z_k(\beta,L)=\operatorname{Tr}_{\mathcal H_k}e^{-\beta H},
\qquad
\mathcal Z(\beta,L)=\sum_{k=0}^{N-1}\mathcal Z_k(\beta,L),
$$

$$
\mathcal W_b(\beta,L)=\operatorname{Tr}_{\mathrm{phys}}(Z^b e^{-\beta H})
=\sum_k\zeta^{bk}\mathcal Z_k(\beta,L).
\tag{1}
$$

Every trace retains all electric representations. They exist at finite cutoff because the electric heat kernel is trace class and the hopping is bounded. A common scalar subtraction cancels from all ratios below. The same identities hold for any constructed continuum heat trace.

In a gauge-history representation, $\mathcal W_b$ is the center-twisted partition function. Since adjoint hopping is unchanged by $U\mapsto zU$, changing integration variables moves the twist without changing the fermion functional. This fact is valid after the fermions have been integrated out; it does not require factorization of their determinant.

The exact Fourier identity gives

$$
\boxed{\displaystyle
B(\beta,L):=1-\frac1N\sum_{b=0}^{N-1}
\frac{\mathcal W_b(\beta,L)}{\mathcal Z(\beta,L)}
=\frac{\sum_{k\ne0}\mathcal Z_k(\beta,L)}
{\sum_k\mathcal Z_k(\beta,L)}.}
\tag{2}
$$

Thus the electric-flux bracket in the Tomboulis–Yaffe inequality is the total nonneutral sector probability in the thermal trace. A finite nonzero twist ratio is not an exponential estimate on (2).

For comparison, [Kanazawa, Theorem 2 and Lemma 1](https://arxiv.org/html/0808.3442v3#S2.SS2) obtains a Wilson-loop bound in terms of $B^{A_C/A}$ and gives the movable-twist projector algebra. The theorem assumes its stated Euclidean reflection positivity. The Hamiltonian NS theorem proved in this unit gives a spatial bond reflection on the even algebra; an application of the full Euclidean theorem still needs the required reflected spacetime observable algebra and geometry. Merely having one spatial Schwarz inequality does not establish every hypothesis of that theorem.

## The missing area exponent is the energy gap

Suppose the sector Hamiltonians have compact resolvent and write $E_k(L)$ for their ground energies. Assume $E_0(L)\leq E_k(L)$; this is the ordering supplied by the positive Wilson comparator in the cases where the transfer has been established. Finite ground-state multiplicities and convergence of the excitation heat traces imply

$$
\lim_{\beta\to\infty}-\frac1\beta\log B(\beta,L)
=\min_{k\ne0}\bigl(E_k(L)-E_0(L)\bigr).
\tag{3}
$$

To prove this, factor $e^{-\beta E_0(L)}$ out of the denominator and $e^{-\beta\min_{k\ne0}E_k(L)}$ out of the numerator in (2). The remaining factors tend to finite strictly positive ground multiplicities. The formula includes the case of a degenerate neutral and nonneutral ground energy, when its right side is zero.

If the bulk sector-energy differences exist, the finite number of sectors gives

$$
\lim_{L\to\infty}\lim_{\beta\to\infty}
-\frac1{\beta L}\log B(\beta,L)
=\min_{k\ne0}T_{N,k}(m,g).
\tag{4}
$$

An annealed bound $B(\beta,L)\leq C_{\beta,L}e^{-\sigma\beta L}$ with $\log C_{\beta,L}=o(\beta L)$ in the relevant order would therefore prove a positive minimum tension. It is also a quantitatively equivalent form of that missing positivity claim. The reflection theorem does not itself estimate the exponent in (4).

If all twisted traces are nonnegative, Fourier inversion gives $\mathcal Z_k\leq\mathcal Z_0$ and hence

$$
0<B(\beta,L)\leq\frac{N-1}{N}
\tag{5}
$$

when every sector is nonempty. Even a bound strictly below one, uniform in the spacetime volume, gives no positive exponent after taking $-(\beta L)^{-1}\log$. An area bound requires decay of $B$, not only its separation from one.

## Reflection does not make flux blocks independent

At two odd links the physical Gauss law identifies the revised N-ality. Their sector projectors are therefore the same operator on the physical space. In particular,

$$
P_k(x_1)P_l(x_2)=\delta_{kl}P_k,
\qquad
\left\langle\prod_{j=1}^nP_k(x_j)\right\rangle
=\langle P_k\rangle.
\tag{6}
$$

The Euclidean Fourier transforms of homologous movable twists satisfy the identical relation. It holds with the determinant already integrated. Reflecting or disseminating the same global flux insertion therefore produces an idempotent, rather than independent center-refresh factors. In particular, $\langle P_k\rangle<1$ does not imply an $n$th power under insertion at $n$ locations.

The distinction from a Mack–Petkova container decomposition is concrete. A container must carry a resampled local twist variable with a conditional partition function. The global projection (6) has not constructed such variables or a positive conditional measure on their boundary data. A thick block changes the adjoint field in its interior; the fermion boundary Schur complement continues to couple different blocks. Center blindness moves a thin twist but does not remove that Schur complement.

The available NS expansion gives a Gram representation

$$
\mathcal Z_k(\beta,L_1+L_2)
=\int d\nu(\gamma)\,F_{k,1}(\gamma)
\overline{F_{k,2}(\gamma)},
\tag{7}
$$

where $d\nu\geq0$ and the half amplitudes can be complex. Hence it proves positivity of a sesquilinear pairing and Cauchy–Schwarz. It has not produced an entrywise nonnegative Markov transition kernel in the boundary label $\gamma$, a completely positive boundary channel, or a center-averaging minorization of either. These are different positivity statements.

For example, summing the sectorwise Schwarz inequalities and then applying ordinary Cauchy–Schwarz shows that both $\mathcal Z$ and $\sum_{k\ne0}\mathcal Z_k$ obey the corresponding length Schwarz inequality. Dividing these two upper bounds yields no multiplicative inequality for their ratio $B$. No denominator lower bound follows from the same calculation.

## Full-representation spectral diagnostic

There is an explicit transfer-operator example which isolates what the proved positivity statements leave undetermined. It is not the Hamiltonian in the input and has no claim to local fermion realization.

Use the full class-function space of $\mathrm{SU}(N)$, with one orthonormal character $\chi_r$ for every irreducible representation. Each N-ality class contains infinitely many irreducibles. Enumerate them as $r_{k,n}$, $n\geq0$, and choose $r_{k,0}$ as one representative in each class. Define a nonnegative diagonal operator $A$ by

$$
A\chi_{r_{k,0}}=0,
\qquad
A\chi_{r_{k,n}}=n^2\chi_{r_{k,n}}\quad(n\geq1),
$$

except that $A\chi_{r_{0,1}}=a\chi_{r_{0,1}}$ with $0<a<1$. The operator retains every representation and has compact resolvent and trace-class heat kernels. It commutes with the center. Put

$$
S(t)=1+\sum_{n\geq1}e^{-tn^2},
\qquad d(t)=e^{-ta}-e^{-t}>0.
$$

Then

$$
\operatorname{Tr}_{k}e^{-tA}=S(t)+\delta_{k0}d(t),
\qquad
\operatorname{Tr}(Z^be^{-tA})=
\begin{cases}NS(t)+d(t),&b=0,\\d(t),&b\ne0.\end{cases}
\tag{8}
$$

Every nontrivial twisted trace is strictly positive, and the neutral partition function strictly exceeds every other sector partition function at finite $t$. Nevertheless all sector ground energies are equal. The flux bracket tends to $(N-1)/N$ as $t\to\infty$.

The transfer $e^{-tA}$ is a positive self-adjoint operator and supplies reflected Gram inequalities: for bounded insertions for which the trace exists,

$$
\operatorname{Tr}\left(B^*e^{-tA}B e^{-tA}\right)
=\left\|e^{-tA/2}B e^{-tA/2}\right\|_{\mathrm{HS}}^2\geq0.
$$

Thus reflection-Gram positivity, center conservation, compactness, all representations, and strict positivity of finite twisted traces do not imply a strict sector gap. The example lacks the local structure of the target gauge Hamiltonian; using that structure quantitatively is exactly the additional work needed. It is not a counterexample to the research proposition or to a correctly stated local container theorem.

## A fixed-temperature contraction is still too weak

Suppose a spatial boundary-transfer construction were completed at temporal circumference $\beta$, and a strip of physical width $\ell$ had largest transfer eigenvalues $\lambda_k(\beta)$ in the center sectors. A bound

$$
\frac{\lambda_k(\beta)}{\lambda_0(\beta)}\leq1-\varepsilon_\beta<1
\tag{9}
$$

would imply exponential decay in the number of spatial strips. Its lower bound on the free-energy density difference is only

$$
\frac{-\log(1-\varepsilon_\beta)}{\beta\ell}.
\tag{10}
$$

A contraction bounded away from one by a constant independent of $\beta$ still makes (10) tend to zero. To obtain a positive zero-temperature tension from this strip construction one needs $-\log(\lambda_k/\lambda_0)\geq\sigma\beta\ell$ asymptotically. Equivalently, a two-dimensional fixed-block construction must justify multiplication with the number of spacetime blocks, rather than only with the number of strips in one direction.

This temperature dependence is an additional requirement beyond constructing a finite-$\beta$ positive transfer. It is not supplied by the resolvent locality estimate in [determinant-seam.md](determinant-seam.md), which is an operator-norm estimate and does not yet control the annealed seam determinant or a center-resolved boundary channel.

## Remaining local target

The NS reflection result removes a real algebraic obstruction and can support a future chessboard argument once a suitable local observable and its disseminated partition estimate are available. The presently available objects do not yet provide that estimate. A useful next theorem would construct a positive gauge-integrated boundary transfer on a physical spacetime block, retain the Majorana boundary state, and prove a center-averaging component with a contraction that composes in both spacetime directions. An alternative is a direct bound on (2) with a positive area exponent. Either must use more of the local gauge and mass dynamics than reflection positivity and center blindness alone.
