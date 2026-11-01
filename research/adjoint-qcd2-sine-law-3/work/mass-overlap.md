# Mass overlap and a cyclic generator

Status: general-rank exploration. The inherited finite nonnegative coefficients are accepted as the starting point. No positive coefficient for the specified Hamiltonian is proved here. A complementary [spectral note](mass-spectral.md) supplies a microscopic criterion for a nonzero neutral response and identifies the information lost by center Fourier projection. This note adds an exact cyclic-generator reformulation of the sine profile and states the separate dynamical inputs it would require.

## What must be separated

Write the inherited bulk derivative as

$$
\alpha_k=\frac{s_k-s_0}{g},\qquad \alpha_0=0,\qquad \alpha_k\geq0,
$$

where $s_k$ is the minimum renormalized mass response over states with vanishing excess massless energy density, as specified in the inherited [tangent theorem](../../adjoint-qcd2-sine-law-2/work/mass-tangent.md). There are three distinct questions.

* Does the neutral tangent class have a nonzero physical mass overlap?
* Is $s_k>s_0$ in every charged sector?
* Do these differences have the common sine ratio?

The first question does not settle the second: several sectors can have equal nonzero mass minima. The inherited [mass-saturation reduction](../../adjoint-qcd2-sine-law-2/work/mass-saturation.md) makes one extensive positive scalar-current Gram witness sufficient for neutral nonvanishing. It does not identify the charged minima. This distinction persists in the Dirac spectral route.

The positive untwisted Pfaffian ensemble in [mass-spectral.md](mass-spectral.md), if matched to the canonical regulator, would imply a nonzero neutral response from a lower bound

$$
\nu_m((0,Rm])\geq c\,gm
$$

for the expected number of positive Dirac quartets per Euclidean area, in the ordered physical limits and for all sufficiently small sea masses. This avoids assuming a continuous spectral density at zero. The associated electric-sector resolvent is a complex Fourier ratio, however, so this positive bound alone gives no lower bound for $s_k-s_0$. Neither the necessary microscopic count nor that Fourier-resolved estimate has been established.

## Exact cyclic reformulation

Consider functions on $\mathbb Z/N\mathbb Z$ and the positive nearest-neighbor graph Laplacian

$$
(\Delta f)(b)=2f(b)-f(b+1)-f(b-1).
$$

The characters $f_k(b)=e^{2\pi i kb/N}$ diagonalize it:

$$
\Delta f_k=4\sin^2\!\frac{\pi k}{N}\,f_k.
$$

Consequently, the proposed slope vector is precisely the spectrum of a square-root Laplacian:

$$
\boxed{\quad
\alpha_k=c_N\sin\!\frac{\pi k}{N}
\quad\Longleftrightarrow\quad
A=\frac{c_N}{2}\sqrt\Delta,
\quad}
\tag{1}
$$

where $A$ denotes the circulant operator with eigenvalues $\alpha_k$. This is an algebraic equivalence at every $N\geq2$. The coordinate $b$ is Fourier-dual to electric flux $k$; no physical center-transition process is being assumed.

The corresponding symmetric jump rates can be evaluated exactly. With the inverse Fourier convention

$$
\widehat\alpha_b=\frac1N\sum_{k=0}^{N-1}\alpha_k e^{-2\pi i kb/N},
$$

the sine profile gives

$$
\widehat\alpha_0=\frac{c_N}{N}\cot\frac{\pi}{2N},
\qquad
\widehat\alpha_b
=-\frac{c_N\sin(\pi/N)}{N[\cos(\pi/N)-\cos(2\pi b/N)]},
\quad b\ne0.
\tag{2}
$$

To derive (2), the imaginary parts cancel by $k\leftrightarrow N-k$, and

$$
\frac1N\sum_k\sin\frac{\pi k}{N}\cos\frac{2\pi bk}{N}
=\frac1{2N}\left[
\cot\frac{(2b+1)\pi}{2N}
-\cot\frac{(2b-1)\pi}{2N}\right].
$$

The cotangent difference is

$$
-\frac{\sin(\pi/N)}{N[\cos(\pi/N)-\cos(2\pi b/N)]}.
$$

For $b\ne0$, the denominator is strictly positive. Thus $Q=-A$ is the generator of a continuous-time symmetric random walk with rates

$$
\boxed{\quad
r_b=\frac{c_N\sin(\pi/N)}{N[\cos(\pi/N)-\cos(2\pi b/N)]}>0,
\qquad
(Qf)(x)=\sum_{b\ne0}r_b[f(x+b)-f(x)].
\quad}
\tag{3}
$$

The diagonal equality follows from $\sum_b\widehat\alpha_b=\alpha_0=0$. Equivalently,

$$
\alpha_k=\sum_{b\ne0}r_b\left[1-\cos\frac{2\pi kb}{N}\right].
\tag{4}
$$

This gives an exact all-rank alternative to minimizing the already-known category spectrum: a physical derivation of the rates (3), with $c_N>0$, would determine the full profile at once.

## Why a square root is a plausible separate target

The square-root semigroup is obtained by subordinating ordinary cyclic diffusion. For $t>0$,

$$
e^{-t(c_N/2)\sqrt\Delta}
=\frac{tc_N}{4\sqrt\pi}
\int_0^\infty s^{-3/2}
\exp\!\left[-\frac{t^2c_N^2}{16s}\right]
e^{-s\Delta}\,ds.
\tag{5}
$$

The scalar integral follows from the elementary Laplace transform of $e^{-a\sqrt x}$; applying it to the finite spectrum of $\Delta$ proves (5). The integration measure is a probability measure, as is seen by setting $x=0$. Since $e^{-s\Delta}$ is a stochastic matrix, the kernel in (5) is positive and normalized.

Thus a possible dynamical mechanism would consist of an ordinary center-step diffusion together with a first-mass-response operation implementing this particular subordination. The algebra itself supplies no reason that the gauge theory realizes either step. A generic waiting-time distribution would produce a different function of $\Delta$ and hence different tension ratios.

## Positivity does not identify the generator

For an arbitrary real charge-conjugation-symmetric vector $\alpha_k$, define the formal kernel

$$
p_t(b)=\frac1N\sum_k e^{-t\alpha_k}e^{2\pi i kb/N}.
$$

It has total mass one and satisfies convolution composition. It is nonnegative for every $t\geq0$ if and only if

$$
\widehat\alpha_b\leq0\qquad (b\ne0).
\tag{6}
$$

Necessity follows by expanding $p_t(b)=-t\widehat\alpha_b+O(t^2)$ at $b\ne0$. Sufficiency follows by identifying $-A$ with the finite Markov generator whose off-diagonal rates are $-\widehat\alpha_b$. This is a stronger condition than the inherited $\alpha_k\geq0$.

Even (6), if established physically, would not imply the sine law. Any nonnegative symmetric rate family $r_b=r_{N-b}$ gives (4). For example, assigning the same rate $r>0$ to every nonzero $b$ gives $\alpha_k=Nr$ for every nonzero $k$. This is an all-rank algebraic family illustrating the freedom in the criterion, not a counterexample to the specified Hamiltonian.

Finally, positivity of a center-twisted finite-area trace does not establish (6). At large area the leading neutral contribution can dominate every twist, while different subleading Fourier components carry the charged tensions. Extracting $p_t$ from that trace would need a controlled mass-and-area scaling theorem. The prescribed order of physical limits cannot be replaced by such a scaling without proof. The [exact cancellation estimate](mass-spectral.md#fourier-precision-required-for-a-tension) quantifies this obstruction.

## Next estimate

The spectral route and the generator route isolate complementary missing information. The former needs a sea-mass-dependent near-zero Dirac count and can certify a neutral cusp. The latter needs an actual center operation on the bulk tangent family, its mass-scale generator, and identification of its off-diagonal rates with (3). A proof of only nonnegative rates would remain weaker than the sine law. No known identity of the stipulated Hamiltonian has supplied the square-root generator or its positive overall rate in this exploration.
