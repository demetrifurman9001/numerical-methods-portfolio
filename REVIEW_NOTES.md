# Numerical review notes

These notes distinguish the recovered code from later review. No code fixes have been silently substituted.

## 01 — Root finding and floating-point arithmetic

The early 2(b) cell has an incorrect second derivative (3x - 6 instead of 6x - 6) and an incorrect expression for the convergence constant. The later 2(d) cell uses the correct formulas. The sign-change scan cannot establish that every root has been found. The multidimensional solver has fixed damping and a pseudoinverse fallback on a failed solve; it does not implement adaptive line search or a general condition-number safeguard. Convergence estimates at floating-point precision need care. The source explicitly documents ChatGPT assistance for parts of this assignment; that attribution is retained.

## 02 — Back substitution for triangular systems

This notebook covers back substitution only. It does not contain a complete Gaussian elimination or LU implementation. It assumes an upper-triangular input; nonzero entries below the diagonal are not explicitly rejected.

## 03 — Least squares and conditioning

The condition-number threshold of 1000 is a heuristic in the original code. A single data set exercises only the branch it selects; the two branches are checked separately in tools/validate.py.

## 04 — Eigenvalues and sensitivity — work under review

Known incorrect results remain in this historical notebook. The companion matrix last column needs the polynomial coefficients in reverse order. The custom QR eigensolver fails a small reference case: for [[4,1,-2],[1,2,0],[-2,0,3]], its eigenvalues are approximately [2.128, 2.428, 4.444], versus [1, 2.268, 5.732]. Householder reduction passes its separate similarity check. The full timing experiment is not rerun in the portfolio validation and its complexity conclusion is not treated as evidence of correctness. See REVIEW_NOTES.md.

## 05 — Cubic fitting versus interpolation

This is retained as a distinct implementation. It overlaps the cubic-fitting exercise in notebook 06 rather than representing a separate confirmed homework number.

## 06 — Interpolation and finite-difference boundary-value problems

The discontinuous forcing equals zero at x = 1/2 and one to its right. A mesh node exactly at the jump changes the observed rate: the N = 15,31,63,127 sequence is not described by the same second-order conclusion as meshes avoiding the jump. Large monomial interpolants also suffer severe floating-point conditioning, in addition to oscillations from global interpolation.

## 07 — Fourier approximation with the FFT

Reported errors are maxima over a finite grid, not certified continuous sup norms. The fitted log-log slope describes this experiment.

## 08 — Fourier series, approximation, and quadrature

Question 5 has an unresolved mismatch: the code integrates exp(x^2) sin(x)^2 over [0,1], whose numerical reference is approximately 0.501923283960042, but compares against 1.2668. The resulting error and decimal-accuracy claims are invalid for the coded integral. The original problem statement is needed to establish whether the integrand, bounds, or reference was intended differently. The implementation and this warning are both preserved.