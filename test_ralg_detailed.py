#!/usr/bin/env python
"""
Detailed test of ralg with bounds
"""

import sys
import os
import numpy as np

# Add OpenOpt to path
sys.path.insert(0, 'OpenOpt')

from openopt import NLP

# Quadratic with bounds
f = lambda x: (x[0]-1)**2 + (x[1]-2)**2
x0 = np.array([0.0, 0.0])
lb = np.array([0.5, 0.5])
ub = np.array([1.5, 1.5])

p = NLP(f, x0, lb=lb, ub=ub, iprint=1, maxIter=1000)
r = p.solve('ralg')

print(f"\nFinal solution: {r.xf}")
print(f"Lower bounds: {lb}")
print(f"Upper bounds: {ub}")
print(f"Bounds check: {r.xf >= lb - 1e-6} >= lb, {r.xf <= ub + 1e-6} <= ub")
print(f"Function value: {r.ff}")
print(f"Stop criterion: {r.stopcase}")
print(f"Iterations: {r.iterValues.f.size}")

# The solution should be [1.0, 1.5] since the unconstrained optimum is [1, 2]
# but x[1] is bounded by 1.5
expected = np.array([1.0, 1.5])
error = np.linalg.norm(r.xf - expected)
print(f"\nExpected: {expected}")
print(f"Error from expected: {error:.6f}")

# Check bounds more carefully
tol = 1e-5
bounds_ok = np.all(r.xf >= lb - tol) and np.all(r.xf <= ub + tol)
print(f"Bounds satisfied (with tolerance {tol}): {bounds_ok}")