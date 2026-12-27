# Numerical Methods Portfolio
Documentation of the numerical methods implemented in my Honors Numerical Analysis(MATH-UA 358, Courant Instititue of Mathematics) coursework.

| Notebook | Problem explored |
| --- | --- |
| [01 — Root finding and floating-point arithmetic](notebooks/01-root-finding-and-floating-point.ipynb) | Compare direct compound-interest evaluation with a log1p formulation; implement secant and Newton iterations for x^3 - 3x^2 + 3; examine Newton convergence; bracket roots of x^5 - 4x^2 + 1; solve x^2 + y^2 = 1 and xy = 1/4 and map attraction basins; iterate the tent map. |
| [02 — Back substitution for triangular systems](notebooks/02-back-substitution.ipynb) | Implement backward substitution for an upper-triangular system, validate dimensions and diagonal entries, and solve a supplied 4-by-4 example. |
| [03 — Least squares and conditioning](notebooks/03-least-squares-and-conditioning.ipynb) | Fit y = a exp(x) + b x^2 + c x + d to seven observations, including repeated x = 2 measurements. Compare cond(A) and cond(A^T A), select a Cholesky or QR route, and plot the fitted curve. |
| [04 — Eigenvalues and sensitivity — work under review](notebooks/04-eigenvalues-and-sensitivity.ipynb) | Recover roots of the degree-15 Wilkinson polynomial from a companion matrix, perturb its x^14 coefficient, explore inverse iteration, and attempt a symmetric eigensolver using Householder reduction, QR iteration, and inverse iteration. |
| [05 — Cubic fitting versus interpolation](notebooks/05-cubic-fitting-comparison.ipynb) | Build a cubic design matrix for six given data points. Compare least-squares fits using six and five points with exact interpolation through four points; print coefficients and plot the curves. |
| [06 — Interpolation and finite-difference boundary-value problems](notebooks/06-interpolation-and-boundary-value-problems.ipynb) | Compare cubic fitting and interpolation; interpolate a discontinuous step function on equally spaced interior nodes; integrate its polynomial interpolant to approximate -u'' = f with zero boundary values; solve the same problem by finite differences and compare eigenvectors and mesh-dependent errors. |
| [07 — Fourier approximation with the FFT](notebooks/07-fft-fourier-approximation.ipynb) | Sample x^2 on 32768 equally spaced points over [-pi, pi), retain positive and negative Fourier modes up to N, reconstruct using the inverse FFT, and measure the maximum sampled error for N = 8 through 256. |
| [08 — Fourier series, approximation, and quadrature](notebooks/08-fourier-series-and-quadrature.ipynb) | Compare truncated Fourier series for x^2 and x^3; visualize endpoint oscillations; compare an L2-optimal quadratic approximation to sin(x) with a quadratic interpolant; implement Simpson and three-point Gaussian quadrature; fit trapezoidal-rule error rates for sqrt(x) on [0.1,1] and [0,1]. |

## Scope and review status

These eight notebooks are matched to the supplied LaTeX prompts for six assignments. They are not a complete recovery of every written solution or required subpart but capture the main problem to be solved. Notebook 05 overlaps an exercise in 06; notebook 07 is an FFT extension of an Assignment 6 problem. The [assignment map](ASSIGNMENT_MAP.md) identifies the questions, recovered work, and gaps.

Original computational code is preserved. **Notebook 04 contains an incorrect companion matrix and a custom QR solver that fails a reference check. Notebook 08 transcribes the assigned quadrature integrand incorrectly: exp(x^2) instead of (exp(x))^2.** Notebook 01 also has an early derivative/convergence-constant error corrected in a later cell. These issues are described at the top of the affected notebooks and in [REVIEW_NOTES.md](REVIEW_NOTES.md). They should be read as coursework under review.

