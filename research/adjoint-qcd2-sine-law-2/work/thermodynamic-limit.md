# Thermodynamic limit and the ultraviolet seam

Date: 2026-10-29. Status: a direct fixed-spacing theorem for the specified untruncated Hamiltonian, plus sufficient continuum-first criteria. The required continuum-first thermodynamic limit is not established here. No spatial lattice diagonalization or tension fit is used.

## Result

Fix $N\ge2$, $a,g>0$, $m\in\mathbb R$ and revised sector $k$. Write

$$
E_{a,k}^{\mathrm{per}}(K)
=\mathcal E_{N,k}(2K,2aK;m,g).
$$

Then the following finite limit exists:

$$
\epsilon_{a,k}(m,g)
=\lim_{K\to\infty}\frac{E_{a,k}^{\mathrm{per}}(K)}{2aK}.
\tag{1}
$$

Every electric representation is retained. The proof accommodates both parities of $K$ and uses both fermion-parity sectors, as specified in the input. Consequently the fixed-spacing relative density $t_{a,k}:=\epsilon_{a,k}-\epsilon_{a,0}$ also exists. This theorem takes volume to infinity at fixed $a$ and must not be substituted for the input's opposite order.

An explicit surface estimate is available when $K$ is even. Put

$$
B_a=\frac{N^2-1}{4}|a^{-1}-m|.
\tag{2}
$$

Then

$$
\left|
E_{a,k}^{\mathrm{per}}(K)-E_{a,0}^{\mathrm{per}}(K)
-2aK\,t_{a,k}
\right|\le6B_a.
\tag{3}
$$

The same constant works for every $k$. Its $a^{-1}$ divergence identifies a specific missing estimate: cancellation of the ultraviolet boundary cost in a comparison between sectors.

## Open interval

Group the fine sites into cells $(2r,2r+1)$. Cuts are placed only on odd links, so every interval contains an even number of Majoranas per color and has an ordinary finite fermionic Fock space. Fermionic tensor products may equivalently be interpreted as graded tensor products; every Hamiltonian term used below is even.

Gauss law makes the bare link N-ality alternate. In the revised sector, odd links have N-ality $k$, while even links have N-ality $s_N+k$. This is the exact center conversion in the old unit's [blocking calculation](../../adjoint-qcd2-sine-law/work/blocked-gauge.md), not an infrared matching assumption.

Define the open interval Hamiltonian on $2n$ consecutive fine sites as follows.

* Retain every internal hopping term and internal electric term.
* At each endpoint include a dangling link representation, denoted $r_L,r_R$, of N-ality $k$.
* Assign half the original link electric energy to each dangling end: $g^2a C_2(r_L)/4$ and $g^2a C_2(r_R)/4$.
* Impose Gauss law at every fine site, including its dangling representation at an endpoint.
* Omit the hopping across either external cut.

Let $A_{a,k}(n;r_L,r_R)$ be its lowest energy and let

$$
A_{a,k}(n)=\inf_{p(r_L)=p(r_R)=k}A_{a,k}(n;r_L,r_R).
\tag{4}
$$

The boundary color spaces can be left explicit. At fixed endpoint representations the gauge-equivariant open Hilbert space has the form

$$
V_{r_L}\otimes\mathcal W_n(r_L,r_R)\otimes V_{r_R}^{*},
\tag{5}
$$

up to the harmless choice of orientation conventions. Endpoint gauge invariance makes the open Hamiltonian the identity on the two displayed color factors. The multiplicity space $\mathcal W_n$ contains the internal links and fermions. Equivalently one can contract each endpoint color factor with an auxiliary source and work directly on $\mathcal W_n$.

All internal and boundary electric coefficients are strictly positive. Compact-group Peter–Weyl decomposition therefore gives compact resolvent at fixed $n$ after the bounded hopping perturbation. In particular, the endpoint representations in a minimizing eigenspace range over a finite set: their half-Casimir energies tend to infinity, while the total negative hopping bound is finite. One may choose a minimizing pair $(r_L,r_R)$ in (4).

The open energies have linear upper and lower bounds at fixed $a$. Electric positivity and the bounded hopping give the lower bound immediately. For an upper bound choose one fixed representation $r$ of N-ality $k$ on every retained odd link, pair the two fine-site fermion modules as in exact blocking, and use a complex-adjoint Fock singlet in each cell. The remaining Gauss law is satisfied. The blocked electric form is

$$
\frac{g^2a}{2}\sum_r\big[(E_r-Q_{o,r})^2+E_r^2\big].
$$

On this trial family $C_2(r)$ is fixed and $Q_{o,r}$ is a bounded finite-dimensional matrix. Its energy is bounded above by a constant times the number of cells. Thus $-C_a n\le A_{a,k}(n)\le C'_a n$ for finite constants, with no requirement that they remain bounded as $a\to0$.

## Cut inequality

The hopping across an odd link is

$$
h_{\mathrm{cut}}=-\frac i2(a^{-1}-m)\chi_{2r+1}^{A}U_{2r+1}^{AB}\chi_{2r+2}^{B}.
$$

At fixed $U$, orthogonal rotation of the second Majorana vector and $\|\chi^A\|=1/\sqrt2$ give

$$
\|h_{\mathrm{cut}}\|\le B_a.
\tag{6}
$$

The estimate also holds on the physical subspace. Splitting a link's electric energy into two equal halves is exact, not an estimate involving an unbounded electric operator.

Cut an interval of $n+\ell$ cells at an odd link. In spin-network variables the cut Hamiltonian decomposes as a direct sum over the common boundary representation $r$ of tensor sums on $\mathcal W_n(r_L,r)$ and $\mathcal W_\ell(r,r_R)$. The Peter–Weyl factors $\sqrt{\dim r}$ make the contraction unitary. Its lowest energy is at least the sum of the two independently minimized open energies. Restoring the one bounded hopping term gives

$$
A_{a,k}(n+\ell)\ge A_{a,k}(n)+A_{a,k}(\ell)-B_a.
\tag{7}
$$

Therefore $A_{a,k}(n)-B_a$ is superadditive. Fekete's lemma and the linear bounds prove a finite cell-energy limit

$$
e_{a,k}=\lim_{n\to\infty}\frac{A_{a,k}(n)}n.
\tag{8}
$$

No tensor-product factorization of the gauge-invariant Hilbert space without edge indices has been assumed. It is precisely the direct sum over matching representations that makes (7) valid.

## Reflected gluing

A possible obstruction to an upper bound is that the minimizing endpoint representations need not agree. A reflection followed by charge conjugation removes this obstruction.

For an interval with sites $j=0,\ldots,2n-1$, let $f(j)=2n-1-j$. Spatial reflection reverses a bond $j$ to $2n-2-j$, which has the same parity. Use

$$
\chi_j\longmapsto(-1)^j\chi_{f(j)},
\qquad U_j\longmapsto U_{2n-2-j}^{-1}.
\tag{9}
$$

The adjacent Majorana signs multiply to $-1$. Reordering the two reflected Majoranas supplies a second minus sign. Thus (9) preserves the hopping operator, including its mass sign and staggered coefficient. It also preserves every electric Casimir and the endpoint half-electric terms. The reflection reverses link representations to their duals. Charge conjugation, implemented by $U\mapsto U^*$ and the corresponding real orthogonal outer automorphism on the adjoint Majoranas, dualizes them once more. The combined transformation preserves sector $k$ and maps

$$
(r_L,r_R)\longmapsto(r_R,r_L).
\tag{10}
$$

All orthogonal Majorana transformations have Pin implementations on the full Clifford module. A transformation that exchanges parity sectors is allowed here because the input includes both.

Take a minimizing open state with endpoints $(r_L,r_R)$ and its transformed copy. Normalized contraction of their matching color factors preserves both internal energy expectations: by (5), the open Hamiltonians act only on their multiplicity spaces. Gluing one interface produces an open interval of $2n$ cells with endpoints $(r_L,r_L)$. Closing the other interface produces a periodic circle of $2n$ cells. Hence

$$
A_{a,k}(2n)\le2A_{a,k}(n)+B_a,
\tag{11}
$$

$$
E_{a,k}^{\mathrm{per}}(2n)\le2A_{a,k}(n)+2B_a.
\tag{12}
$$

Iterating (11) along $2^j n$ and using (8) gives $ne_{a,k}\le A_{a,k}(n)+B_a$. Equation (7) and Fekete's formula give $A_{a,k}(n)-B_a\le ne_{a,k}$. Together,

$$
|A_{a,k}(n)-ne_{a,k}|\le B_a.
\tag{13}
$$

Conversely, cutting one odd-link hopping in a periodic circle and splitting its electric Casimir yields an open interval with equal endpoint representations. Minimizing over equal endpoints cannot lower the energy below the unrestricted open minimum. Therefore

$$
E_{a,k}^{\mathrm{per}}(K)\ge A_{a,k}(K)-B_a\ge Ke_{a,k}-2B_a.
\tag{14}
$$

For even $K$, (12) and (13) yield

$$
Ke_{a,k}-2B_a\le E_{a,k}^{\mathrm{per}}(K)\le Ke_{a,k}+4B_a.
\tag{15}
$$

This proves (3) and the limit along even $K$.

To obtain all $K$, fix an open tile of $n$ cells and its reflected tile, with exposed endpoint representation $r_L$ after pairing. Concatenate as many pairs as fit in the circle. Fill the remainder of fewer than $2n$ cells with the fixed-$r_L$ complex-adjoint singlet construction above. The remainder has finite energy for this fixed tile and finite representation; it is independent of the number of repeated pairs. There are two bounded interface terms per tile pair, plus a bounded number involving the remainder. Dividing the trial energy by $K$, sending $K\to\infty$ with the tile fixed, and then sending $n\to\infty$ gives $\limsup_K E_{a,k}^{\mathrm{per}}(K)/K\le e_{a,k}$. Equation (14) gives the reverse inequality. This proves (1), with $\epsilon_{a,k}=e_{a,k}/(2a)$.

## Why the order remains open

At fixed physical circumference $L=2aK$, (3) reads

$$
\left|\frac{E_{a,k}^{\mathrm{per}}(K)-E_{a,0}^{\mathrm{per}}(K)}L-t_{a,k}\right|
\le\frac{6B_a}{L}.
\tag{16}
$$

The right side is of order $1/(aL)$. The proof therefore loses all content when $a\to0$ at fixed $L$, exactly the input's inner limit. Merely knowing (1), even together with convergence at each fixed circumference, cannot repair this.

For a simple logical illustration unrelated to the gauge Hamiltonian, set

$$
d_a(L)=L\big[1+\tfrac12\sin\log(1+L)\big]e^{-aL}.
\tag{17}
$$

At every fixed $a>0$, $d_a(L)/L\to0$. At every fixed $L$, its $a\to0$ limit exists and is positive. The latter limit divided by $L$ has no limit as $L\to\infty$. Moreover, $|d_a(L)|\le3/(2ea)$, so any additive defect of this toy family is bounded by a constant times $1/a$. This shows concretely why a diverging surface bound of the form obtained above is insufficient; it is not a counterexample to the proposition.

## A sufficient continuum seam estimate

Let $D_k(L)$ denote the input's fixed-circle continuum difference, and suppose it has been constructed for all $L>0$. A useful sufficient replacement for (16) is the relative almost-additivity estimate

$$
|D_k(L_1+L_2)-D_k(L_1)-D_k(L_2)|\le C_k,
\qquad L_1,L_2\ge L_0,
\tag{18}
$$

where $C_k$ is independent of both lengths. Assume also local boundedness and a linear lower bound for $D_k$. The shifted functions $D_k+C_k$ and $D_k-C_k$ are respectively subadditive and superadditive. Tiling a long interval with blocks of any fixed length, with one remainder in a bounded length range, gives

$$
\frac{D_k(L)-C_k}{L}
\le\liminf_{R\to\infty}\frac{D_k(R)}R
\le\limsup_{R\to\infty}\frac{D_k(R)}R
\le\frac{D_k(L)+C_k}{L}.
\tag{19}
$$

Sending $L\to\infty$ proves existence of $T_k$. Once it exists, (19) also gives $|D_k(L)-LT_k|\le C_k$ for $L\ge L_0$.

One way to prove (18) is a cutoff estimate for the **difference** of the two gluing defects,

$$
\left|\big[\Delta E_{a,k}(L_1+L_2)-\Delta E_{a,k}(L_1)-\Delta E_{a,k}(L_2)\big]\right|\le C_k+o_a(1),
\tag{20}
$$

along compatible even lattices, together with the fixed-circle limits and sufficient continuity in the lengths. Here $\Delta E_{a,k}=E_{a,k}-E_{a,0}$. The derivation above bounds each sector's defect before subtracting, which costs $O(a^{-1})$; it does not prove (20). A sector-independent bulk vacuum-energy subtraction does not cancel a boundary operator-norm estimate by itself. A proof needs actual control of the sector-dependent seam response, potentially after spreading a seam over a fixed physical width.

A concrete candidate is a doubled-system construction. For two free Majorana copies, a smooth local rotation in copy space can exchange the copies on opposite sides of a buffer. The usual current-algebra calculation suggests a finite excitation cost proportional to $\int|\theta'(x)|^2dx$, hence $O(\ell^{-1})$ for a rotation spread over physical width $\ell$. This is an energy expectation in a special state, much stronger than the norm estimate for deleting one bond. The common mass bilinear is invariant under the copy rotation. This observation is a route, not a proof for the target Hamiltonian: independent gauge copies have independent local color frames, so plain copy rotation does not preserve their separate Gauss laws. A successful construction must supply gauge-covariant frame matching, control its electric cost, and preserve the prescribed endpoint N-alities. An additional cost of order $g^2\ell$ is a dimensional possibility, not an established bound. Even a finite un-subtracted buffer cost would first need to be compared in sectors $k$ and $0$ to obtain (20).

## Mass-response scale obstruction

Even a hypothetical uniform boundary estimate $|D_k(L,m)-LT_k(m)|\le C$ does not make ordinary finite-volume Kato perturbation theory sufficient. Suppose a physical-cutoff mass operator satisfies $\|V_L\|\le vL$ and the unperturbed vacuum cluster has a volume-independent gap $\Delta$. The elementary isolated-cluster perturbation bound is of order

$$
|R_L(m)|\lesssim m^2\|V_L\|^2/\Delta=O(m^2L^2),
\tag{21}
$$

and requires $mL\ll1$. After division by $mL$, it gives an error $O(mL)$. The boundary estimate, after the same division, gives $C/(mL)$ and requires $mL\to\infty$. No choice $L=L(m)$ makes both errors vanish. The incompatibility arises even before the bare ultraviolet divergence of $V_L$ is restored.

There are at least two genuinely stronger estimates that would remove this obstruction.

* An extensive renormalized response remainder $|R_L(m)|\le C'm^2L$, uniform in large $L$, allows $L\gg1/m$ while its relative error remains $O(m)$.
* A boundary response estimate that vanishes with mass, $|D_k(L,m)-LT_k(m)|\le C''m$, allows $L\to\infty$ with $mL\to0$, provided the massless circle difference vanishes or is separately controlled and the finite-volume first-response densities converge. In that case the boundary contribution to $T_k/m$ is only $C''/L$.

Neither estimate is established for this regulator. The first is naturally approached through clustering and integrated connected susceptibilities; the second concerns the mass response of the seam itself. The old unit's [spectral-bridge analysis](../../adjoint-qcd2-sine-law/work/spectral-bridge.md) explains why bare operator norms and a gap do not give the ultraviolet-uniform response estimate.

## Alternative external-source route

For a constructed reflection-positive relativistic gauge theory, [Bachas, *Concavity of the quarkonium potential*](https://doi.org/10.1103/PhysRevD.33.2723) proves monotonicity and concavity of the static potential. A finite concave potential has an asymptotic slope, so this offers a route to a Wilson-loop tension without a direct circular seam estimate. Its application here still requires construction of the continuum theory and a comparison between the circle flux energy and the external-source potential with sublinear endpoint cost. Those are substantive identifications; reflection positivity alone does not establish the input's circular spectral limit.

## Next step

The fixed-spacing theorem is complete within this record and awaits the normal later review of research results. The central thermodynamic target is now sharper: prove a finite sector-relative seam estimate after continuum subtraction, or compare the circle to a reflection-positive external-source potential with sublinear endpoint cost. Either would address the required order. For the subsequent sine slope, a mass-dependent boundary response or an extensive susceptibility bound is needed in addition to the infrared spectrum and its nonzero bilinear matching coefficient.
