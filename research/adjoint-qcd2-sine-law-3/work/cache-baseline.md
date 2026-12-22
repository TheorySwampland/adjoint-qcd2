# Additional source-electric and response baseline

Owner supplied the later research-atlas-cache attempt on 2026-11-01 and directed that its results be used as a starting point without extensive rechecking. Its authority is recorded in [input/README.md](../input/README.md). The local repository was read at the specified commit `e2eebb6e4c082f76f1e357648eac7e90867335c5`; the cache remains read-only.

The [complete attempt entry](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/ATTEMPT.md) continues the same revised reference sector and ordered limits as this unit. Its original research-atlas-cache problem file had the superseded bare-reference convention, but the attempt explicitly followed the revised `adjoint-qcd2-sine-law-2` objective. Its conclusions therefore belong to the present problem. They are imported research results with the review qualifications stated in that entry, not independently recertified here.

## Occupied-scale information

The cache [mass-coherence note](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/mass-coherence.md) gives logarithmic inverse-grade control and occupied-scale tightness for the SU(2) sign-pair construction. Its [annular-response continuation](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/annular-response.md) strengthens this on the exact positive current ground. With \(D_h=1+G_h^2\) and \(K\asymp gL\),

$$
\operatorname{Tr}(X_L^2D_h^{-\beta})
\leq e^{C_0\beta}(1-\beta)^{-C_1}K^{-2\beta},
\qquad 0\leq\beta<1.
$$

The canonical ground-derived sign family inherits the fractional moments and polynomial low-pair tails. Its particular even/odd combinations have a total splitting bounded by \(O(g\log^B(e+gL))\). The cache does not claim the critical inverse moment at exponent one, a positive annular pair measure, or that arbitrary zero-excess-density families obey the exact-ground estimate.

These bounds are stronger starting data than occupation alone. They support a general-rank extension using the covariant Sugawara weight and the finite collection of root-frequency grids. Such an extension must be derived, not inferred solely from the SU(2) statement. Grade inverse moments also cannot be substituted for inverse eigenvalue bounds on the chiral density \(X_L^2\); the two operators have different roles in refresh stationarity.

## Local current and source information

The cache [local current-variance theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/local-current-variance.md) is a local affine-current form estimate. For a real smooth test \(f\) supported where \(w=h^2>0\), it bounds

$$
J(f)^2\leq C A_w\mathcal P_w+C\sqrt{A_wB_w}\,I,
\quad
A_w=\int |f|^2/w,
\quad B_w=\int w|f'|^2,
$$

where \(\mathcal P_w\) is the locally shifted positive stress form. Its local-normality transfer supplies current and mixed-current moments without an ordinary global fermion mode expansion for the punctured source. This estimate is available directly for the current packet and collar work in this unit.

The [source-electric](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/source-electric.md) and [endpoint-transport](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/endpoint-transport.md) notes construct the auxiliary SU(4) current form, a genuine matter complement, and uniform complement-Casimir and smooth-electric moments. They leave the canonical cut-frame Ward identity and physical bridge realization open. This unit's later [output descent](endpoint-descent.md) addresses that interface at general rank. The cache's warning remains part of the construction: the transformed bridge is correlated with the input holonomies, and an initially fresh Haar variable cannot be treated as a zero-momentum product after the change of coordinates.

The cache's [adaptive-collar theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/adaptive-collar.md) is conditional on its stated representation-sensitive kinetic and source hypotheses. The fixed-width, bounded-first-Casimir construction already used here does not require replacing those hypotheses by an unsupported adjustable-width estimate.

## Selection information

The cache [defect-response](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/defect-response.md) and [joint-selection](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/work/joint-selection.md) notes quantify the SU(4) finite-orbit selection problem, including conditional Haar-atom deficits, competing orientations and sharp ratio stability. Those fixed-rank results are accepted rather than recalculated; they are not asserted as an all-rank classification.

An input especially relevant to the new physical cups is the local conditional-expectation-valued adjoint identity

$$
\mathscr E(x\phi_h(y))
=\mathscr E(\phi_{\bar h}(x)y).
$$

The cache establishes it on the local conformal extension and explains that a physical flux/phase-selector realization would yield detailed balance. It does not silently promote vacuum adjointness to that physical statement. The all-rank output construction in this unit makes that promotion a concrete next task: retain the actual winding normalizer, twisted Haar components and central flux action together.

Neither the supplied inverse moments, the source moment estimates, nor the finite-orbit algebra proves the positive common coefficient. Their unresolved lower bounds and interface qualifications are preserved. The ongoing routes now start from these stronger inputs and do not repeat their completed calculations.
