# Local current extraction and the missing conditional refresh

Date: 2026-10-29. Status: an actual local-current extraction with a circumference-independent rate, a finite-mode controllability theorem, and an exact parity-block semigroup minorization. The passage from the full current dynamics to that finite-mode refresh is not proved. Its omitted exterior terms and their algebraic role are explicit below. In SU(2), a further estimate shows that a fixed physical current profile has only $O(L^{-1})$ oscillator-parity transfer strength. No positive scalar-current tangent Gram density is inferred.

## Scalar-current target

Equations (G1)–(G8) of [mass-saturation.md](mass-saturation.md) reduce neutral bulk nonvanishing, up to the fixed factor $N-1$, to a normalized positive current amplitude $X_L$ with vanishing excess energy density and a nonzero extensive physical-band Gram pairing. Multiplicity entanglement is no longer needed for this target.

The local theorem in [local-gram.md](local-gram.md) would apply if the actual current evolution supplied a sufficiently primitive local refresh and a uniform conditional bound on its exterior contribution. The following extraction supplies actual positive current directions at a fixed physical scale. It does not assume that the state commutes with those currents.

## Extracting a local jump from the Coulomb kernel

First display the identity in an unshifted current frame. Write the positive jump part of the current-cone split as

$$
\Phi(X)=\sum_{n\neq0,a}w_nJ_n^aXJ_n^{a\dagger},
\qquad w_n=\frac{bg^2L}{n^2},\quad b>0.
\tag{1}
$$

Let $f$ be real, smooth, supported in a fixed physical interval, and have integral zero. With

$$
f_n=\frac1L\int_0^Lf(x)e^{-2\pi inx/L}\,dx,
\qquad J^a(f)=\sum_{n\neq0}f_{-n}J_n^a,
$$

the coefficient-space Cauchy–Schwarz inequality gives a completely positive difference

$$
\boxed{
\Phi-\kappa_f\sum_a\operatorname{Ad}_{J^a(f)}\ \text{is completely positive},
\qquad
\kappa_f=\left(\sum_{n\neq0}\frac{|f_n|^2}{w_n}\right)^{-1}
=\frac{4\pi^2bg^2}{\int|f'(x)|^2dx}.
}
\tag{2}
$$

Here $\operatorname{Ad}_A(X)=AXA^\dagger$, not a commutator. For example, on a positive finite-rank $X$ and a core vector $u$, the left quadratic form in (1) is a sum of squared norms $w_n\|X^{1/2}J_n^{a\dagger}u\|^2$; Cauchy–Schwarz proves (2). The same coefficient inequality survives matrix amplification. Finite cutoffs give literal Kraus decompositions; the positive current-form limit gives the corresponding statement on the inherited core and its resolvent sandwiches.

For finitely many profiles $f_1,\ldots,f_s$, define

$$
\mathsf G_{ij}=\frac1{4\pi^2bg^2}\int f_i'(x)f_j'(x)\,dx.
$$

Any $\kappa\leq\|\mathsf G\|^{-1}$ permits their simultaneous extraction with coefficient $\kappa$. If all profiles are obtained by scaling fixed functions to a collar of width $\ell$, then $\kappa=c_{N,s}g^2\ell$. Thus $\ell\asymp g^{-1}$ gives an actual rate of order $g$, independent of $L$.

The covariant version is the same inverse-kernel identity. A smooth adjoint section $F$ contributes the precision norm $g^{-2}\int|D_AF|^2$. Choose $F(x)=\operatorname{Ad}_{U(x,x_*)}T^a f(x)$ with anchored parallel transport inside the collar. Then $D_AF=\operatorname{Ad}_{U(x,x_*)}T^a f'(x)$, giving the same norm. The zero integral makes it orthogonal to every covariantly constant mode: its inner product with a parallel section is a constant color pairing times $\int f$. Thus no inverse is taken on a covariant zero mode. All root-grid shifts and enhanced stabilizers are handled by this covariant statement.

This extraction concerns the jump part with its original diagonal/anticommutator and rotor terms retained. It does not permit those terms to be replaced by a local scalar killing rate.

## Finite orbital moments can be chosen nondegenerate

Choose $q\geq2$ real smooth orthonormal orbitals $\varphi_i$ supported strictly inside the collar. They can be chosen so that their products $\varphi_i\varphi_j$, $i\leq j$, are linearly independent. One explicit construction starts from $u_i(x)=\eta(x)e^{2^ix/\ell}$, with $\eta$ smooth compactly supported and positive on an open interval, and then orthonormalizes. The unordered exponent sums $2^i+2^j$ are distinct, and an invertible orbital change preserves independence of the symmetric products.

Consequently the map

$$
f\longmapsto S_f,\qquad (S_f)_{ij}=\int f(x)\varphi_i(x)\varphi_j(x)\,dx
\tag{3}
$$

is onto the real symmetric $q\times q$ matrices. A finite dual family is obtained by inverting the Gram matrix of the products. To impose the zero-mean condition of (2), subtract a suitable multiple of a smooth guard function supported in the collar but outside the supports of all $\varphi_i$. This changes no matrix in (3), and its derivative cost remains fixed.

On the selected real one-particle space $W\cong\mathbb R^q\otimes\mathbb R^d$, $d=N^2-1$, compressed current matrices therefore span

$$
\operatorname{Sym}(q)\otimes\operatorname{ad}\mathfrak{su}(N)
\subset\mathfrak{so}(qd).
$$

Their finite-dimensional Lie closure is in fact

$$
\boxed{
\operatorname{Lie}\bigl(\operatorname{Sym}(q)\otimes
\operatorname{ad}\mathfrak{su}(N)\bigr)=\mathfrak{so}(qd),
\qquad q\geq2.
}
\tag{4}
$$

Here is a direct proof. For $A\in\operatorname{ad}\mathfrak{su}(N)$, set $D_i(A)=E_{ii}\otimes A$ and $L_{ij}(M)=E_{ij}\otimes M-E_{ji}\otimes M^T$. The initial span contains $D_i(A)$ and $L_{ij}(A)$, and

$$
[D_i(A),L_{ij}(M)]=L_{ij}(AM).
$$

Summing over an orthonormal adjoint basis gives $L_{ij}(\sum_aA_a^2)=-c_{\mathrm{ad}}L_{ij}(I)$. Repeated commutators then give $L_{ij}(M)$ for every associative word in the adjoint matrices. The complexified adjoint representation is irreducible; the generated finite-dimensional star algebra is all of $M_d(\mathbb C)$. Since the matrices are real, their real associative algebra is all of $M_d(\mathbb R)$. Finally commutators of matrix-unit edges $L_{ij}(E_{ab})$ and $L_{ij}(E_{cb})$, $a\neq c$, isolate the diagonal skew matrix $E_{ii}\otimes(E_{ca}-E_{ac})$. This gives every diagonal and off-diagonal block of $\mathfrak{so}(qd)$.

## Exact refresh for the compressed quadratic diffusion

Let $B_1,\ldots,B_s$ be the Hermitian quadratic Clifford implementers of a generating family in (4), and consider the finite-dimensional channel semigroup

$$
\mathcal S_t=\exp\left[-\frac t2\sum_j\kappa_j
\operatorname{ad}_{B_j}^2\right],\qquad \kappa_j>0.
\tag{5}
$$

Its fixed algebra is the commutant of the spin representation. Let $\mathcal T$ be Haar conjugation by $\operatorname{Spin}(qd)$. The nonzero spectral gap $\delta$ of the finite positive generator in (5), on the orthogonal complement of that commutant, gives $\|\mathcal S_t-\mathcal T\|_{2\to2}\leq e^{-\delta t}$. This is finite-dimensional compactness, not a bulk spectral-gap assertion.

The parity restriction must be retained. If $qd=2r$ is even, the local spinor space is $S_+\oplus S_-$, with $d_+=d_-=2^{r-1}$, and

$$
\mathcal T(X)=\sum_{\epsilon=\pm}\frac{P_\epsilon}{d_\epsilon}
\operatorname{Tr}_{S_\epsilon}(P_\epsilon XP_\epsilon).
\tag{6}
$$

With an exterior factor, the partial traces in (6) are exterior operators. All Kraus operators of (5) are block diagonal in parity. Their Choi matrices and that of $\mathcal T$ are supported on the vectorized block-diagonal matrix algebra. On that support, the smallest eigenvalue of the Choi matrix of $\mathcal T$ is $1/d_{\max}$. If $D=\dim(S_+\oplus S_-)$, the elementary reshuffling bound gives

$$
\|\operatorname{Choi}(\mathcal S_t-\mathcal T)\|
\leq D e^{-\delta t}.
$$

Therefore

$$
\boxed{
\mathcal S_t-\tfrac12\mathcal T\ \text{is completely positive}
\quad\text{when}\quad
t\geq\delta^{-1}\log(2D d_{\max}).
}
\tag{7}
$$

The constants depend only on the fixed local mode family and rates, and (7) remains valid after tensoring any exterior system. At the scale in (2), $\delta=c_{N,q}g$ and the required time is $C_{N,q}/g$.

For odd $qd$, the spin representation is irreducible on a chosen odd-Clifford component, but a parity-complete CAR realization retains its additional Klein/multiplicity factor. Twirling refreshes the irreducible spin factor and leaves that factor untouched. Choosing even $q$ avoids this extra notation but does not remove the two parity blocks in (6).

Even (7) is not a full mass refresh. Write the twirled positive amplitude as $P_+\otimes Y_+/d_++P_-\otimes Y_-/d_-$. For an odd local matrix $A$, its Gram form is

$$
\frac{\|P_+AP_-\|_2^2+\|P_-AP_+\|_2^2}{d_+d_-}
\operatorname{Tr}(Y_+Y_-).
\tag{8}
$$

The two exterior positive operators can have orthogonal supports. Positive parity weights alone do not make (8) positive uniformly. This is the parity/exterior datum that a mass lower bound must retain.

## Compression is not an invariant subsystem

The matrices in (3) are compressions, not an invariant action of the full current on the chosen modes. If $P$ is the orbital projection and $P^\perp=I-P$, the actual current has the exact quadratic decomposition

$$
J(f)=B_f+E_f+C_f,
\tag{9}
$$

where $B_f$ is the selected-mode current, $E_f$ acts on the complementary modes, and $C_f$ has one leg in each. The latter two are retained by the physical current. $C_f$ has finite one-particle rank and is bounded for the fixed smooth mode family, but this does not make its cross terms positive.

For positive $X$, expanding $J(f)XJ(f)^\dagger$ gives the three diagonal CP maps and six mixed terms, such as $B_fXE_f^\dagger+E_fXB_f^\dagger$. Those mixed terms are not CP remainders. At any finite CAR cutoff, CP domination by a single compressed Kraus operator would require its vectorized matrix to lie in the Kraus span of the original current matrices. A generic $P fP$ has a bilocal kernel and is outside the span of the original multiplication-current matrices. The Choi test then rules out simply subtracting $\kappa\operatorname{Ad}_{B_f}$ from the original jump map.

The algebraic source of the problem is especially transparent for two scalar profiles. Since multiplication by $f$ and $g$ commutes,

$$
\boxed{
[PfP,PgP]
=PgP^\perp fP-PfP^\perp gP.
}
\tag{10}
$$

The noncommuting orbital directions used in (4) are therefore generated by leakage through the omitted modes. For the same color direction, the full current commutator is only its affine central term, whereas the compressed commutator contains the noncentral matrix $[S_f,S_g]\otimes A^2$. The exterior terms in (9) cancel this spurious replacement of the full commutator. If every profile preserved the finite orbital space exactly, all its orbital multiplication matrices would commute and the claimed full finite-mode controllability would disappear.

Thus (7) is a rigorous theorem for the compressed diffusion, not a minorization of the actual gauge-current semigroup. The latter still contains the full congruence evolution between the extracted jumps in (2). Obtaining (7) from it requires a controlled exterior conditioning or another argument retaining the mixed terms, not a projection of the current formula.

Even when the one-leg leakage $C_f$ vanishes, the conditional term is explicit. Write $J=B\otimes I+I\otimes E$ with $B,E$ self-adjoint, $Y=\operatorname{Tr}_B X$ and $Z=\operatorname{Tr}_B(BX)$. Then

$$
\operatorname{Tr}_B(JXJ)
=\operatorname{Tr}_B(BXB)+EYE+EZ+ZE.
\tag{10a}
$$

The $EYE$ term can be assigned to the exterior evolution, but the signed conditional term $EZ+ZE$ remains. Positivity gives $-\|B\|Y\leq Z\leq\|B\|Y$; it does not bound $EZ+ZE$ by a constant times $Y$ when $E$ is unbounded or does not commute with the conditional exterior density. Local energy estimates control traces of these terms, not the conditional Loewner inequality required in local-gram.md. The additional $C_f$ terms in (9) introduce further conditional moments. This is the concrete exterior estimate still missing from the extracted current directions.

## A specific SU(2) parity scaling

The oscillator-parity bridge in mass-saturation.md shows why the exterior is dynamically important. Let $\Pi$ be parity of the nonzero Ramond fermion modes. For SU(2), the parity-odd part of a nonzero current mode is

$$
J_{n,\mathrm{odd}}^A=-if^{ABC}F_0^BF_n^C.
$$

For the actual smooth local current in (2), the CAR and Parseval identity give

$$
\|J(f)_{\mathrm{odd}}\|^2
\leq\frac{C_N}{L}\int|f(x)|^2dx.
\tag{11}
$$

Here the zero modes are bounded and the smeared nonzero mode has norm squared at most a fixed multiple of $\sum_n|f_n|^2=L^{-1}\int|f|^2$. For fixed-shape width $\ell$, the extracted odd-jump strength is consequently

$$
\boxed{
\kappa_f\|J(f)_{\mathrm{odd}}\|^2
\leq C_N\frac{g^2\ell^2}{L}.
}
\tag{12}
$$

This is $O(L^{-1})$, even though the total extracted rate is $O(g)$ when $\ell\asymp g^{-1}$.

There is an exact one-current channel interpretation. In the convention of (5), the semigroup $\exp[-\kappa_ft\operatorname{ad}_{J(f)}^2/2]$ is the Gaussian average of conjugations by $e^{iuJ(f)}$, with $\mathbb E u^2=\kappa_ft$. Duhamel's formula around the parity-preserving self-adjoint part gives

$$
\|P_-e^{iuJ(f)}P_+\|
\leq |u|\,\|J(f)_{\mathrm{odd}}\|.
$$

Its parity-transfer probability from a parity-supported density is therefore at most $\kappa_ft\|J(f)_{\mathrm{odd}}\|^2$. A fixed physical time does not turn (12) into a uniform parity refresh. The long-wavelength Coulomb coefficients of order $g^2L$ in the frozen-holonomy parity bridge are not captured by this isolated local profile.

## Current result

The actual Coulomb form supplies local positive current directions with rate of order $g$. Suitable finite orbital compressions of those directions are fully controllable within the spin/parity representation, and their autonomous diffusion has the explicit CP minorization (7). These are concrete new ingredients.

The required physical conclusion still needs two additional estimates: an exterior-conditioned comparison that retains (9)–(10), and a positive overlap between the parity/exterior blocks in (8), or an alternative mechanism using the long-wavelength parity bridge. Existing local energy bounds control magnitudes of the mixed terms but not their conditional Loewner sign. The scalar-current reduction (G1)–(G8) removes Clifford multiplicity entanglement, but does not provide either missing estimate. No local refresh for the actual tangent state has been assumed, and no nonzero bulk Gram density is claimed.
