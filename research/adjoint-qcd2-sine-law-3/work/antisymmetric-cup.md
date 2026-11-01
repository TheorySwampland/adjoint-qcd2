# Antisymmetric cup and the sine upper envelope

Status: new all-rank character and positive-operation calculation, 2026-11-01; awaiting independent review. Every antisymmetric fundamental weight supplies a positive full-fermion cup with a sine-dependent mass coefficient. The subsequent [output endpoint construction](endpoint-descent.md) supplies physical reclosure and mass matching on the complete bulk tangent class within the inherited continuum framework. Thus the sufficient hypotheses below now give a physical sine upper bound in terms of the neutral condensate. Its saturation and a nonzero amplitude remain unproved.

## Character calculation

Fix \(N\geq2\), let \(\omega_k\) be the \(k\)th fundamental weight for \(1\leq k<N\), and put

$$
a=\frac{\pi}{2N},
\qquad d_{\mathrm f}=\csc a,
\qquad
z_i=e^{i(N+1-2i)a},\quad 1\leq i\leq N.
\tag{1}
$$

The \(z_i\) are the \(N\) consecutive right-half-plane vertices used by the level-\(N\) vacuum modular character. Their sum is \(d_{\mathrm f}\). In orthogonal coordinates the weight \(\omega_k\) adds one to its first \(k\) entries and subtracts \(k/N\) from every entry. Thus the fundamental modular character at \(\omega_k\), up to an irrelevant common phase, is

$$
\chi_{\mathrm f}(\omega_k)
\sim d_{\mathrm f}+(e^{2ia}-1)A_k,
\qquad
A_k=\sum_{i=1}^kz_i
=e^{i(N-k)a}\frac{\sin(ka)}{\sin a}.
\tag{2}
$$

Since \(Na=\pi/2\),

$$
(e^{2ia}-1)A_k
=-2e^{i(1-k)a}\sin(ka).
$$

Consequently,

$$
\begin{aligned}
|\chi_{\mathrm f}(\omega_k)|^2
&=d_{\mathrm f}^2
-4\csc a\,\sin(ka)\cos((k-1)a)
+4\sin^2(ka)\\
&=d_{\mathrm f}^2-2\cot a\,\sin(2ka).
\end{aligned}
\tag{3}
$$

The second line follows by expanding \(\cos((k-1)a)=\cos(ka)\cos a+\sin(ka)\sin a\); the final \(\sin^2(ka)\) terms cancel.

The affine fusion identity \(\mathrm f\star\bar{\mathrm f}=1\oplus\mathrm{adj}\), unitarity, and symmetry of the modular matrix give

$$
\frac{S_{\omega_k,\mathrm{adj}}}
{d_{\omega_k}S_{0,\mathrm{adj}}}
=\frac{S_{\mathrm{adj},\omega_k}/S_{0,\omega_k}}
{S_{\mathrm{adj},0}/S_{00}}
=\frac{|\chi_{\mathrm f}(\omega_k)|^2-1}
{d_{\mathrm f}^2-1}.
\tag{4}
$$

Using \(d_{\mathrm f}^2-1=\cot^2 a\), equations (3)–(4) prove

$$
\boxed{\displaystyle
r_{N,k}:=
\frac{S_{\omega_k,\mathrm{adj}}}
{d_{\omega_k}S_{0,\mathrm{adj}}}
=1-2\tan\frac{\pi}{2N}\sin\frac{\pi k}{N}.}
\tag{5}
$$

This derivation is symbolic for arbitrary rank. It is not a numerical extrapolation from fixed-rank spectra. The fundamental case is \(r_{N,1}=2\cos(\pi/N)-1\), agreeing with [the preceding construction](sine-structure.md).

## Positive full-fermion operation

Apply the mixed-induction construction of sine-structure.md with \(\lambda=(\omega_k,1)\) in

$$
\mathrm{SU}(N)_N\otimes\mathrm{Ising}
\subset\mathrm{Spin}(N^2)_1.
$$

After spectator descent, it supplies a grading-preserving punctured endomorphism, a bounded normalized cup, and a compatible local UCP operation:

$$
\beta_k=\alpha^+_{\bar\omega_k}\alpha^-_{\omega_k},
\qquad
v_k=\frac{R_{\omega_k}}{\sqrt{d_{\omega_k}}},
\qquad
\phi_k(A)=v_k^\dagger\beta_k(A)v_k.
\tag{6}
$$

The alpha-induction and cup notation in (6) refers to the descended construction; the calculation is first performed in the stabilized local inclusion. The quantum dimension is finite and explicitly

$$
d_{\omega_k}
=\prod_{j=1}^{k}
\frac{\cos((j-1)a)}{\sin(ja)}.
\tag{7}
$$

Equation (5) gives the exact bounded-field relation

$$
\phi_k(\psi_L^A(f))=r_{N,k}\psi_L^A(f),
\qquad
\phi_k|_{\mathcal B}=\mathrm{id}.
\tag{8}
$$

Retain the right algebra identically. The same coefficient acts on a separately smeared left-right bilinear. The coincident renormalized mass-density identity requires the relevant physical mass-source convergence; it is not inferred from multiplying coincident distribution-valued fields.

For a punctured locally normal input \(\pi_{\mathrm i}\), the explicit source \(\pi_{\mathrm s,k}=\pi_{\mathrm i}\beta_k\) has current envelope

$$
\pi_{\mathrm s,k}|_{\mathcal B}
=(\pi_{\mathrm i}|_{\mathcal B})
(\bar\omega_k\star\omega_k).
\tag{9}
$$

There is an elementary all-rank fusion description:

$$
\boxed{\displaystyle
\bar\omega_k\star\omega_k
=\bigoplus_{j=0}^{\min(k,N-k)}
(\omega_j+\omega_{N-j}),}
\qquad \omega_0=\omega_N=0.
\tag{10}
$$

Indeed, the classical decomposition of
\(\operatorname{End}(\wedge^k\mathbb C^N)\) is multiplicity free, with these highest weights. It follows by contracting equal numbers of upper and lower antisymmetric indices and retaining the traceless component at each contraction level, equivalently by the exterior Pieri rule. Every nontrivial summand has affine level two. Since \(N\geq2\), the complete classical tensor decomposition lies inside the level-\(N\) alcove; the affine fusion quotient removes no summand. Equation (10) is therefore also the affine fusion decomposition.

In particular, the Ramond source current content is

$$
\bigoplus_{j=0}^{\min(k,N-k)}
V_\rho\star V_{\omega_j+\omega_{N-j}},
\tag{11}
$$

with the unchanged right and multiplicity factors. It extends to a finite integrable current-module sum on the circle, and the cup intertwines its current stress as in sine-structure.md. This finite list does not bound descendant compact charges or supply physical endpoint energy by itself.

For the simple-current collar normalizer \(u_J\), modular monodromy gives

$$
\phi_k(u_J)=\zeta^k u_J,
\qquad \zeta=e^{2\pi i/N}.
\tag{12}
$$

The parity correction in its definition remains \(N-1\pmod2\), independently of \(k\). After combining both chiralities with total fermion parity and the calibrated input phase, the even vector winding operator obeys

$$
\pi_{\mathrm s,k}(W_{\mathrm{vec}})V_k
=\zeta^k V_k\pi_{\mathrm i}(W_{\mathrm{vec}}).
\tag{13}
$$

Thus the matter transition character is \(q\mapsto\zeta^{kq}\). It is compatible with the periodic coroot relation because \((\zeta^k)^N=1\). The physical gauge-electric realization of this character and finite-cost reclosure are additional steps, supplied by [endpoint-descent.md](endpoint-descent.md).

## Conditional tangent consequence

Use a common centered renormalized mass source \(\mathcal M\) that is odd under the chiral mass-sign transformation. Let \(\mathscr T_q\) denote the complete physical massless tangent class in revised flux sector \(q\), and let

$$
\beta_q=\inf_{\xi\in\mathscr T_q}\mathfrak m(\xi),
\tag{14}
$$

where \(\mathfrak m\) is the limiting centered mass-response density. Assume the tangent formula for the ordered coefficient,

$$
\alpha_{N,q}=\frac{\beta_q-\beta_0}{g}.
\tag{15}
$$

The response density \(\beta_q\) has units of mass. Its centering matters for the next hypothesis, although it cancels in (15).

Suppose that, for every \(k\), the matter operation (6) can be realized after gauge-electric completion and reclosure by a normalized affine map on the entire physical tangent class, with

$$
\mathscr D_k:\mathscr T_q\longrightarrow\mathscr T_{q+k},
\qquad
\mathfrak m(\mathscr D_k\xi)=r_{N,k}\mathfrak m(\xi).
\tag{16}
$$

Apply \(\mathscr D_k\) to a neutral tangent sequence whose response approaches \(\beta_0\). The image provides an admissible trial family in sector \(k\), so

$$
\beta_k\leq r_{N,k}\beta_0.
\tag{17}
$$

This argument also works when \(r_{N,k}<0\): it uses an actual minimizing sequence, rather than moving a negative factor through an infimum. Combining (5), (15), and the inherited sector nonnegativity yields

$$
\boxed{\displaystyle
0\leq\alpha_{N,k}
\leq
\left[-\frac{2\beta_0}{g}\tan\frac{\pi}{2N}\right]
\sin\frac{\pi k}{N},
\qquad 1\leq k<N.}
\tag{18}
$$

Under (16), \(\beta_0\leq0\) also follows from (17) and \(\beta_k\geq\beta_0\), since \(r_{N,k}<1\). Independently, a chiral tangent symmetry reverses the centered response and shifts the flux by \(s_N\); combining it with sector ordering gives the same sign.

An arbitrary common scalar shift cannot be suppressed inside the Ward hypothesis. If the uncentered source is \(\mathcal M_{\mathrm u}=\mathcal M+bI\), its operation is

$$
\phi_k(\mathcal M_{\mathrm u})
=r_{N,k}\mathcal M_{\mathrm u}+(1-r_{N,k})bI,
$$

and (17) becomes

$$
\beta_{\mathrm u,k}
\leq r_{N,k}\beta_{\mathrm u,0}+(1-r_{N,k})b.
\tag{19}
$$

The coefficient in (18) is then \(-2(\beta_{\mathrm u,0}-b)\tan(\pi/(2N))/g\). This retains the scalar convention while leaving physical sector differences unchanged.

## Saturation gap

Equation (18) is a conditional upper envelope. If the centered neutral response vanishes, it would force every first tension coefficient to vanish. A nonzero negative neutral response allows a positive upper envelope but does not force sector separation. Equality requires proving that the cup image of a neutral minimizing tangent is itself minimizing in each target sector, or an equivalent lower bound excluding competing tangent branches. The local character calculation supplies no such minimizing property.

The established local part of this note is (5)–(13): all-rank positive cups, their finite current envelopes, and their calibrated matter characters. Equations (17)–(19) follow from the explicit physical tangent-map hypotheses (15)–(16). The [subsequent construction](endpoint-descent.md) now supplies those hypotheses; it does not supply saturation or neutral nonvanishing.
