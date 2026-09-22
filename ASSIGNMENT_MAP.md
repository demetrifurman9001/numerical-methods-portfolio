# Assignment map

Course: Spring 2026 Honors Numerical Analysis, NYU Courant, Prof. A. Kaptanoglu.

The user supplied the original assignment PDFs and LaTeX sources in a course-export folder. This map is based on the six LaTeX sources; the PDF versions have not been cross-checked. Notebook numbers are portfolio navigation labels, not homework numbers. Descriptions below paraphrase the prompts.

| Assignment | Required computational problem | Recovered notebook coverage |
| --- | --- | --- |
| 1 | Q1: stable compound-interest evaluation. Q2: secant and Newton iterates and quadratic convergence. Q5: polynomial bracketing/bisection and a two-variable Newton solve with basin and convergence plots. Q6(c): tent-map iteration. | [01](notebooks/01-root-finding-and-floating-point.ipynb). Partial coverage: the compound-interest code uses n=10^8; the prompt also requests n=10^16 and a Taylor approximation. The Newton example uses 2.1, while Q2(b) also asks for 1.5. A bracketing/bisection class is defined without a displayed root-list experiment. |
| 2 | Q5(a): backward substitution with compatible input dimensions, tested on the given upper-triangular system. Q5(b-e): operation counts, correctness discussion, a random size-100 experiment, and forward-substitution cost. | [02](notebooks/02-back-substitution.ipynb) contains the Q5(a) implementation and example. The remaining requested experiments and written analyses are not established by this notebook. |
| 3 | Q5(a-b): fit a exp(X)+bX^2+cX+d to seven measurements, explain the method, report coefficients, and plot. | [03](notebooks/03-least-squares-and-conditioning.ipynb). Earlier questions concern tridiagonal LU, pivoting, inverse computation, and elimination growth; they are not demonstrated by this notebook. |
| 4 | Q2(b-c): companion-matrix roots of Wilkinson's polynomial and coefficient sensitivity. Q3(a-b): inverse iteration and the supplied singular example. Q4(d-e): a symmetric eigensolver and timing experiment. | [04](notebooks/04-eigenvalues-and-sensitivity.ipynb). Companion-matrix ordering and custom QR implementation have confirmed errors. The timing sweep uses up to 512, while the prompt lists 1028 and permits sizes feasible on the computer. Hand calculations and proofs are not recovered here. |
| 5 | Q1: cubic fitting versus interpolation. Q3: interpolate step forcing and solve -u''=f with zero endpoint values. Q4(e-g): finite-difference eigensystems, solutions, and mesh-dependent error. | [05](notebooks/05-cubic-fitting-comparison.ipynb) covers Q1(a); [06](notebooks/06-interpolation-and-boundary-value-problems.ipynb) covers Q1(a-b), Q3(b,d), and Q4(e-g), with analytic formulas embedded in code. The notebooks do not constitute all requested derivations or Q2's explicit interpolation proofs. |
| 6 | Q1(a-c): Fourier series and error for x^2 and x^3. Q4: optimal L2 quadratic and interpolating quadratic for sine. Q5: Simpson and Gaussian integration. Q6(a-c): trapezoidal integration of sqrt(x), fitted error rates, and endpoint regularity. | [08](notebooks/08-fourier-series-and-quadrature.ipynb) contains these experiments; Q5 has a transcribed-integrand error. [07](notebooks/07-fft-fourier-approximation.ipynb) is an FFT-based extension related to Q1(a). Q2 and Q3 are written exercises not recovered in these notebooks. |

## Resolved quadrature mismatch

Assignment 6, Q5 specifies

$$\int_0^1 (\exp x)^2\sin^2 x\,dx = \int_0^1 e^{2x}\sin^2 x\,dx \approx 1.2668.$$

The notebook uses `np.exp(x**2) * np.sin(x)**2`, which is a different function. The intended integrand is `np.exp(2*x) * np.sin(x)**2`. The original code remains preserved and visibly flagged; its original quadrature error claims should not be used as evidence of solving the assigned integral.

The prompt also calls 1.267 a four-decimal-place target while specifying an absolute tolerance around 1e-4. A corrected experiment should state its tolerance explicitly and compare against a high-accuracy reference, rather than rely on the rounded number alone.

## Assistance and source versions

Assignment 1 explicitly allows ChatGPT for Q5(b-d), and asks students to include prompts with their submission. The original notebook's assistance disclosure is retained. Its internal question numbers differ from the supplied LaTeX prompt; the mappings above use the latter. This portfolio preserves the recovered work and does not create missing homework solutions on the student's behalf.

Source filenames and SHA-256 hashes appear in [assignment_sources.json](assignment_sources.json). Written-solution PDFs found earlier may contain additional work, but their scanned pages have not been comprehensively transcribed or matched here.
