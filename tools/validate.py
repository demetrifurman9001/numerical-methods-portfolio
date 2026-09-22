"""Check recovered coursework against independent numerical references."""
import ast
import contextlib
import hashlib
import io
import json
import platform
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
plt.show = lambda: plt.close('all')
results = []


def source(number, original_cell):
    entry = json.loads((ROOT / 'provenance.json').read_text())[number - 1]
    mapping = next(c for c in entry['code_cells'] if c['source_cell'] == original_cell)
    nb = json.loads((ROOT / entry['portfolio_file']).read_text(encoding='utf-8'))
    return ''.join(nb['cells'][mapping['portfolio_cell']]['source'])


def run(number, cell, definitions_only=False):
    tree = ast.parse(source(number, cell))
    if definitions_only:
        tree.body = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef))]
    scope = {'__name__': 'coursework_review'}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(tree, '<coursework>', 'exec'), scope)
    return scope


def check(name, condition, detail):
    results.append(('PASS' if condition else 'FAIL', name, detail))


def known(name, confirmed, detail):
    results.append(('CONFIRMED ISSUE' if confirmed else 'RECHECK ISSUE', name, detail))


def main():
    manifest = json.loads((ROOT / 'provenance.json').read_text())
    unchanged = True
    for item in manifest:
        nb = json.loads((ROOT / item['portfolio_file']).read_text(encoding='utf-8'))
        for cell in item['code_cells']:
            text = ''.join(nb['cells'][cell['portfolio_cell']]['source'])
            unchanged &= hashlib.sha256(text.encode()).hexdigest() == cell['sha256']
    check('Original computational cells preserved', unchanged, 'All code-cell hashes match the source manifest.')

    ns = run(2, 0)
    residual = np.linalg.norm(np.array(ns['U']) @ ns['x'] - ns['b'])
    check('Back substitution', residual < 1e-12, f'4-by-4 system residual: {residual:.3e}.')

    ns = run(3, 0)
    reference = np.linalg.lstsq(ns['A'], ns['Y'], rcond=None)[0]
    difference = np.linalg.norm(ns['coeffs'] - reference)
    check('Least-squares fit', difference < 1e-10, f'Coefficient difference from lstsq: {difference:.3e}; selected {ns["method"]}.')
    A, Y = ns['A'], ns['Y']
    Q, R = np.linalg.qr(A, mode='reduced')
    L = np.linalg.cholesky(A.T @ A)
    cholesky = np.linalg.solve(L.T, np.linalg.solve(L, A.T @ Y))
    qr = np.linalg.solve(R, Q.T @ Y)
    check('Both fitting routes', np.allclose(cholesky, reference, atol=1e-9) and np.allclose(qr, reference, atol=1e-9), 'Compare both Cholesky and QR expressions with lstsq on the recovered data.')

    ns = run(5, 0)
    coefficients = ns['results']['(iii) i = 0,1,2,3']
    residual = np.max(np.abs(ns['eval_poly'](coefficients, ns['x_all'][:4]) - ns['y_all'][:4]))
    check('Cubic interpolation', residual < 1e-12, f'Maximum residual at four interpolation nodes: {residual:.3e}.')

    ns = run(1, 9, True)
    roots = ns['known_roots']()
    residuals = []
    for start in ([1, .3], [-1, -.3], [.2, 1.2], [-.2, -1.2]):
        root, history = ns['newton_nd'](ns['F'], ns['J'], np.array(start))
        residuals.append(np.linalg.norm(ns['F'](root)))
    check('Multidimensional Newton examples', max(residuals) < 1e-10, f'Maximum residual across four nonsingular starts: {max(residuals):.3e}.')
    early = run(1, 3)
    known('Early Newton derivative', not np.isclose(early['d2fdx2'](2.1), 6*2.1-6), 'Homework 1 cell 2(b) uses 3x-6; cell 2(d) uses 6x-6.')

    ns = run(4, 6, True)
    A = np.array([[4., 1., -2.], [1., 2., 0.], [-2., 0., 3.]])
    T, Q = ns['householder_tridiagonal'](A)
    residual = np.linalg.norm(Q.T @ A @ Q - T)
    check('Householder similarity transform', residual < 1e-12 and np.allclose(Q.T @ Q, np.eye(3)), f'Similarity residual: {residual:.3e}.')
    eigenvalues, vectors = ns['full_eig'](A)
    expected = np.linalg.eigvalsh(A)
    known('Custom QR eigensolver', not np.allclose(eigenvalues, expected, atol=1e-8), f'Computed {eigenvalues.tolist()}; reference {expected.tolist()}.')
    ns = run(4, 0)
    original_error = np.max(np.abs(ns['eigvals'] - ns['exact']))
    corrected = ns['M'].copy()
    corrected[:, -1] = -ns['coef'][:0:-1]
    corrected_error = np.max(np.abs(np.sort(np.linalg.eigvals(corrected)) - ns['exact']))
    known('Companion coefficient ordering', original_error > 1 and corrected_error < 1e-2, f'Original maximum root error: {original_error:.3e}; reversed-column comparison: {corrected_error:.3e}. This comparison does not alter the notebook.')

    ns = run(6, 6)
    even = np.array(ns['errs_even'])
    odd = np.array(ns['errs_odd'])
    check('Mesh-refinement convergence', np.all(np.diff(even) < 0) and np.all(np.diff(odd) < 0), f'Even-sequence error ratios: {(even[:-1]/even[1:]).tolist()}; odd-sequence ratios: {(odd[:-1]/odd[1:]).tolist()}.')

    ns = run(7, 0)
    check('FFT approximation convergence', np.all(np.diff(ns['errors']) < 0) and -1.2 < ns['slope'] < -0.8, f'Fitted sampled-error slope: {ns["slope"]:.6f}.')

    ns = run(8, 4, True)
    errors = [abs(ns['gauss3'](lambda x, k=k: x**k, 0, 1) - 1/(k+1)) for k in range(6)]
    check('Three-point Gaussian quadrature', max(errors) < 1e-14, f'Exactness check through degree 5: max error {max(errors):.3e}.')
    errors = [abs(ns['composite_simpson'](lambda x, k=k: x**k, 0, 1, 9) - 1/(k+1)) for k in range(4)]
    check('Composite Simpson quadrature', max(errors) < 1e-14, f'Exactness check through degree 3: max error {max(errors):.3e}.')
    integral, estimate = quad(ns['f'], 0, 1)
    known('Quadrature reference mismatch', abs(integral - 1.2668) > .1, f'Coded integral: {integral:.15f}; quad error estimate: {estimate:.2e}; notebook reference: 1.2668.')
    ns = run(8, 6)
    check('Trapezoidal error rates', -2.1 < ns['kappa1'] < -1.9 and -1.6 < ns['kappa2'] < -1.4, f'Smooth interval slope {ns["kappa1"]:.6f}; endpoint-singular interval slope {ns["kappa2"]:.6f}.')

    report = '# Numerical validation\n\n'
    report += f'Run with Python {platform.python_version()}, NumPy {np.__version__}, SciPy {scipy.__version__}, and Matplotlib {matplotlib.__version__}.\n\n'
    report += 'Checks use independent residuals, analytic polynomial integrals, library references, and source hashes. Known issues are detected explicitly, not counted as passing implementations.\n\n'
    report += '| Status | Check | Evidence |\n| --- | --- | --- |\n'
    report += '\n'.join(f'| {status} | {name} | {detail} |' for status, name, detail in results)
    report += '\n\nFull execution status is recorded separately in [EXECUTION.md](EXECUTION.md). The expensive timing sweep in notebook 04 is excluded; its small solver reference check above fails. These checks do not verify all assignment requirements or all input cases.\n'
    (ROOT / 'VALIDATION.md').write_text(report, encoding='utf-8')
    for status, name, detail in results:
        print(f'{status}: {name}: {detail}')
    if any(status in ('FAIL', 'RECHECK ISSUE') for status, _, _ in results):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
