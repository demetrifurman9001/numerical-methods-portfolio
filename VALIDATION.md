# Numerical validation

Run with Python 3.14.6, NumPy 2.5.0, SciPy 1.18.0, and Matplotlib 3.11.0.

Checks use independent residuals, analytic polynomial integrals, library references, and source hashes. Known issues are detected explicitly, not counted as passing implementations.

| Status | Check | Evidence |
| --- | --- | --- |
| PASS | Original computational cells preserved | All code-cell hashes match the source manifest. |
| PASS | Back substitution | 4-by-4 system residual: 0.000e+00. |
| PASS | Least-squares fit | Coefficient difference from lstsq: 1.208e-14; selected normal equations with Cholesky. |
| PASS | Both fitting routes | Compare both Cholesky and QR expressions with lstsq on the recovered data. |
| PASS | Cubic interpolation | Maximum residual at four interpolation nodes: 1.665e-16. |
| PASS | Multidimensional Newton examples | Maximum residual across four nonsingular starts: 6.304e-13. |
| CONFIRMED ISSUE | Early Newton derivative | Homework 1 cell 2(b) uses 3x-6; cell 2(d) uses 6x-6. |
| PASS | Householder similarity transform | Similarity residual: 1.008e-15. |
| CONFIRMED ISSUE | Custom QR eigensolver | Computed [2.128, 2.427543780470947, 4.444456219529053]; reference [0.9999999999999993, 2.267949192431123, 5.732050807568877]. |
| CONFIRMED ISSUE | Companion coefficient ordering | Original maximum root error: 1.308e+12; reversed-column comparison: 7.968e-06. This comparison does not alter the notebook. |
| PASS | Mesh-refinement convergence | Even-sequence error ratios: [3.657337675552928, 3.820922725802621, 3.9084005455508897]; odd-sequence ratios: [1.9999999999999005, 1.9999999999995879, 1.9999999999995026]. |
| PASS | FFT approximation convergence | Fitted sampled-error slope: -0.984038. |
| PASS | Three-point Gaussian quadrature | Exactness check through degree 5: max error 5.551e-17. |
| PASS | Composite Simpson quadrature | Exactness check through degree 3: max error 0.000e+00. |
| CONFIRMED ISSUE | Quadrature reference mismatch | Coded integral: 0.501923283960042; quad error estimate: 5.57e-15; notebook reference: 1.2668. |
| PASS | Trapezoidal error rates | Smooth interval slope -1.998076; endpoint-singular interval slope -1.488356. |

Full execution status is recorded separately in [EXECUTION.md](EXECUTION.md). The expensive timing sweep in notebook 04 is excluded; its small solver reference check above fails. These checks do not verify all assignment requirements or all input cases.
