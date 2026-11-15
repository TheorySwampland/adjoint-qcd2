# Finite Clifford trace with a retained seam

Date: 2026-11-15.

Status: an exact finite-CAR normalization and insertion statement. The ordinary trace, including both total fermion parities, is the Berezin Gaussian trace with the actual seam lift retained. Its temporal minus sign, mass coefficient, and all scalar factors are fixed before a continuum limit. The identity supplies the algebraic sewing input for a twisted mass cofactor; it does not by itself identify a new continuum spectral regulator with the stipulated Hamiltonian.

## Clifford convention and lift

Let \(c_i=\sqrt2\chi_i\), \(i=1,\ldots,2K\), so \(\{c_i,c_j\}=2\delta_{ij}\), acting on the full irreducible Clifford module of dimension \(2^K\). For a complex antisymmetric matrix \(A\), set

$$
X(A)=\frac14\sum_{i,j}c_iA_{ij}c_j.
\tag{1}
$$

It satisfies

$$
[X(A),c]=-Ac,
\qquad
[X(A),X(B)]=X([A,B]).
\tag{2}
$$

For \(S=e^{X(A_1)}\cdots e^{X(A_n)}\), define \(R\) by \(S^{-1}cS=Rc\). Then \(R=e^{A_1}\cdots e^{A_n}\), and

$$
\boxed{\quad
(\operatorname{Tr}S)^2=\det(1+R).
\quad}
\tag{3}
$$

The trace is the analytic branch on the actual lifted product, with \(\operatorname{Tr}1=2^K\); it is not a principal square root chosen from \(R\) alone. A block reduction proves (3) for one real antisymmetric matrix, and the Clifford Lie relation plus analytic continuation proves it for products and complex matrices. A primary derivation with the corresponding normalization is [Klich, equations (4), (6), and (37)–(43)](https://arxiv.org/html/1403.7824).

If a specified seam implementer is \(U=e^{i\varphi}\widetilde U\), with \(\widetilde U\) a chosen Spin lift, its trace and Pfaffian amplitude carry this same scalar \(e^{i\varphi}\). Replacing \(\widetilde U\) by its other lift changes the sign although the orthogonal boundary map is unchanged. A prescribed number-operator normalization can also supply a phase outside \(\{\pm1\}\). The actual calibrated operator, not only its action on the Majorana vector, is therefore necessary.

## Exact Berezin closing

Pair the \(2K\) Majoranas into \(K\) complex CAR modes. Choose coherent states and the Berezin orientation by

$$
\langle\bar\eta|\eta'\rangle=e^{\bar\eta\eta'},
\qquad
1=\int d\bar\eta\,d\eta\,
e^{-\bar\eta\eta}|\eta\rangle\langle\bar\eta|.
\tag{4}
$$

The corresponding trace identity is

$$
\boxed{\quad
\operatorname{Tr}B
=\int d\bar\eta\,d\eta\,
e^{-\bar\eta\eta}\langle-\bar\eta|B|\eta\rangle.
\quad}
\tag{5}
$$

In particular (5) gives \(2^K\) for \(B=1\). The minus sign is the ordinary fermionic trace closing, even though both total parity sectors are being summed.

Insert (4) between every factor of a time-sliced quadratic evolution and its seam \(U\). The result is an exact finite Berezin integral of their coherent kernels, with the single closing minus in (5). On any Gaussian chart where the vacuum matrix element is nonzero, each kernel is its exact scalar vacuum amplitude times the exponential of a quadratic Grassmann form. Combining the kernels gives

$$
\operatorname{Tr}(U S_n\cdots S_1)
=
\left(\prod_j\rho_j\right)\operatorname{Pf}\mathcal K,
\tag{6}
$$

where \(\mathcal K\) is the antisymmetric block matrix of the finite coherent Gaussian and the product includes the seam's actual scalar. No factor in (6) is independently adjustable. When a Gaussian chart becomes singular, the original coherent kernels are finite Grassmann polynomials; analytic continuation of their integral supplies the Pfaffian-line section through that chart boundary. No division by a possibly vanishing twisted trace is used.

Formula (6) is a normalized Gaussian sewing identity, not a claim that every exact finite-time kernel has unit vacuum prefactor. Discarding one of the \(\rho_j\) would change the answer. The same resolution and gluing normalization are used in the ordinary and twisted traces. Consequently there is no freely insertable positive constant depending on the twist at this finite regulator.

The boundary relation on the odd field is the temporal trace sign followed by the actual seam action:

$$
\psi(T)=-U\psi(0)U^{-1}.
\tag{7}
$$

Thus if \(U^{-1}cU=Oc\), this convention reads \(c(T)=-O^{-1}c(0)\). Reversing the convention for the cut reverses the displayed orthogonal map as well; the minus sign and the lifted operator are unchanged data.

## One insertion and zero trace

For a time-dependent quadratic Hamiltonian \(H_0(t)+mV(t)\), finite-dimensional Duhamel differentiation is exact:

$$
\left.\partial_m\operatorname{Tr}
\left[U\,\mathcal T e^{-\int_0^T(H_0+mV)dt}\right]\right|_{m=0}
=
-\int_0^T\operatorname{Tr}
\left[U\,S_0(T,t)V(t)S_0(t,0)\right]dt.
\tag{8}
$$

Differentiating the same finite Berezin integral inserts the mass quadratic in its exponent. Since the integral is polynomial in every Grassmann coefficient, (8) remains valid when the uninserted trace vanishes. It needs neither a fermion propagator inverse nor the logarithmic derivative of a determinant.

For an antisymmetric finite matrix \(K\) and perturbation \(B\),

$$
\left.\partial_m\operatorname{Pf}(K+mB)\right|_0
=
\sum_{i<j}(-1)^{i+j+1}B_{ij}
\operatorname{Pf}(K_{\widehat i\widehat j}).
\tag{9}
$$

The right side is the inverse-free inserted Pfaffian. All signs follow from the same ordered Berezin volume used in (4)–(6).

If a prescribed scalar normalization \(e^{s(m)}\) is retained and the uninserted twisted amplitude is zero at \(m=0\), its derivative contributes \(s'(0)Z(0)=0\). The one-insertion coefficient is therefore unchanged by that derivative. The massless value \(e^{s(0)}\) still multiplies the cofactor and must remain common and matched.

## Positive mass normalization

An abstract protected pair fixes the local coefficient at every gauge rank. Let

$$
a=\frac{\chi_L+i\chi_R}{\sqrt2},
\qquad
V=i\chi_L\chi_R=a^\dagger a-\frac12,
\qquad
P=(-1)^{a^\dagger a}.
\tag{10}
$$

For a scalar profile \(w(t)\), ordinary tracing over its two states gives exactly

$$
\boxed{\quad
\operatorname{Tr}\left[
P\,e^{-m(\int_0^T wdt)V}
\right]
=
2\sinh\left(\frac m2\int_0^T wdt\right),
\qquad
\left.\partial_m\right|_0=\int_0^T wdt.
\quad}
\tag{11}
$$

This is a normalization of one Clifford pair, not a fixed-rank gauge-theory example. It is the same convention in which the pair's positive-mass energy gap is \(m\).

Here \(P=-ic_1c_2\), while \(c_1c_2\) is a Spin lift of the orthogonal transformation \(-I\). Thus the prescribed \(P\) contains the scalar phase \(-i\) relative to that lift. In (7) the odd fields become periodic, giving the protected zero mode. The derivative in (11) fixes its zero-mode mass normalization together with the normalization of the invertible temporal complement. Normalizing the zero mode to unit \(L^2\) norm does not remove the complement's contribution; omitting it would miss the factor of temporal length.

A total-parity projection would replace (11) by one of its two individual terms and would leave a nonzero massless answer. It is not the trace required here.

## Odd chiral window

Let a real skew Euclidean matrix \(D\) anticommute with an orthogonal complex structure \(J\). In \(J\)-complex coordinates write \(Dz=B\bar z\), \(B^{\mathsf T}=-B\). For odd complex dimension \(2r+1\), set

$$
v_i=(-1)^{i+1}\operatorname{Pf}(B_{\widehat i}),
\qquad h=\bar v.
\tag{12}
$$

A scalar mass profile \(W\geq0\), complex-linear and Hermitian, is represented by the pencil \(D-mJW\) in the positive-mass convention. The Berezin minor expansion yields

$$
\boxed{\quad
\left.\partial_m\operatorname{Pf}_J(D-mJW)\right|_0
=h^\dagger Wh\geq0.
\quad}
\tag{13}
$$

In complex Grassmann variables the massless left and right Gaussian exponents each have even degree. Odd chiral dimension makes each uninserted top-degree integral zero. The mass insertion supplies one variable in each chiral factor. Their minors are paired by \(W\), producing (13). It is odd in each chiral determinant-line parity but even in total physical fermion parity.

The invertible difference between compatible spectral windows has even \(J\)-complex dimension and positive Pfaffian transition factor, as in massless-pfaffian-orientation.md. Thus the odd-window cofactor is compatible with enlarging the window. This observation does not permit forcing the same even-dimensional \(J\)-invariant cutoff onto two topologically different components. The actual seam, or a matched spectral-window construction, must carry the parity change.

## Scope for the canonical cofactor

The finite Gaussian identity determines exactly how a calibrated canonical seam and a scalar mass insertion are sewn, including magnitude, phase, ordinary temporal sign, and the protected-pair mass coefficient. The remaining sign between this lifted trace and the \(J\)-positive cofactor may be calibrated at one nonvanishing smooth background in the specified spin/bundle component; the orthogonal seam alone cannot determine it.

To pass from (6) to a continuum spectral Pfaffian, the actual fermion cutoff and common local subtraction must still be identified. The finite lemma does not assert equality merely because two regulators have the same leading symbol. It also supplies no uniform primitive-flux cap comparison or bulk lower bound. Its contribution is the exact regulator-level Gaussian sewing and mass normalization needed for that subsequent matching.
