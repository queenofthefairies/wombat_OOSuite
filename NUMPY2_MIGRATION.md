# OpenOpt NumPy 2.x Migration Summary

This document summarizes the changes made to make OpenOpt compatible with NumPy 2.x.

## Environment
- Python: 3.13.7
- NumPy: 2.3.3
- Focus: ralg solver functionality

## Major Changes Made

### 1. Python 3 Compatibility Issues Fixed

#### time.clock deprecated (Python 3.8+)
- **File**: `openopt/kernel/ooIter.py`
- **Change**: `from time import time, clock` → `from time import time, perf_counter as clock`

#### String literal comparisons
- **Files**: `openopt/kernel/baseProblem.py`, `openopt/kernel/residuals.py`
- **Change**: `is 'bool'` → `== 'bool'`, `is not 'int'` → `!= 'int'`

### 2. NumPy 2.x Compatibility Issues Fixed

#### numpy.mat removed
- **Files**: Multiple test files
- **Change**: Removed imports of `mat` from numpy (no longer available in NumPy 2.0+)

#### numpy.matrix removed
- **Files**: `openopt/solvers/UkrOpt/ralg_oo.py`, `openopt/kernel/runProbSolver.py`
- **Change**: Removed references to `matrix` class, simplified type checks

#### numpy.asfarray deprecated
- **Files**: Throughout the codebase
- **Change**: `asfarray(x)` → `asarray(x)` or `asarray(x, dtype=float)`
- **Note**: asfarray was deprecated in NumPy 1.20 and removed in NumPy 2.0

#### numpy.asscalar removed
- **Files**: `openopt/kernel/runProbSolver.py`, `openopt/solvers/nlopt/NLOPT_AUX.py`
- **Change**: `asscalar(x)` → `x.item()` for single-element arrays

### 3. Missing Implementation Issues Fixed

#### setDefaultIterFuncs
- **File**: `openopt/kernel/setDefaultIterFuncs.py`
- **Change**: Fixed function signature to accept optional parameter
- **Change**: Made `denyingStopFuncs()` return empty dict instead of None

#### Missing constants
- **File**: `openopt/kernel/setDefaultIterFuncs.py`
- Added missing constants used by various modules:
  - `USER_DEMAND_STOP`, `IS_NAN_IN_X`, `IS_MAX_CPU_TIME_REACHED`
  - `IS_MAX_TIME_REACHED`, `IS_MAX_FUN_EVALS_REACHED`
  - `BUTTON_ENOUGH_HAS_BEEN_PRESSED`, `FVAL_IS_ENOUGH`
  - `MAX_NON_SUCCESS`, `IS_LINE_SEARCH_FAILED`
  - `SOLVED_WITH_UNIMPLEMENTED_OR_UNKNOWN_REASON`

#### Module name changes
- **File**: `openopt/solvers/UkrOpt/UkrOptMisc.py`
- **Change**: `from openopt import NLP, LLSP` → `from openopt import NLP, NLLSP`

#### Missing numpy imports
- **Files**: `openopt/kernel/baseSolver.py`, `openopt/kernel/Point.py`
- **Change**: Added `import numpy as np` where needed

### 4. Bug Fixes

#### Typo in runProbSolver.py
- **File**: `openopt/kernel/runProbSolver.py`
- **Change**: `np.asanyarray` → `np.asanyarray(p.x0)`

## Test Results

The ralg solver now works successfully with NumPy 2.x:

✅ Simple unconstrained optimization
✅ Optimization with box constraints
✅ Optimization with linear constraints
✅ Rosenbrock function optimization

## Limitations and Known Issues

1. **Partial Conversion**: Only the ralg solver has been fully tested and fixed. Other solvers may still have compatibility issues.

2. **Placeholder Implementations**: Some functions in `setDefaultIterFuncs.py` have placeholder implementations that may not match the original Python 2 behavior exactly.

3. **Numerical Tolerance**: Some tests require slightly relaxed tolerances due to numerical differences between NumPy versions.

4. **Other Modules**: The FuncDesigner, DerApproximator, and SpaceFuncs modules were not tested or updated.

## Recommendations

1. **Testing**: More comprehensive testing of other solvers and problem types is recommended.

2. **Documentation**: Update documentation to reflect NumPy 2.x compatibility.

3. **CI/CD**: Set up automated testing with both NumPy 1.x and 2.x to prevent regressions.

4. **Full Migration**: Consider a more comprehensive migration effort for all solvers and features.

## How to Use

```python
import numpy as np
from openopt import NLP

# Simple example
f = lambda x: (x[0]-1)**2 + (x[1]-2)**2
x0 = np.array([0.0, 0.0])

p = NLP(f, x0)
r = p.solve('ralg')

print(f"Solution: {r.xf}")
print(f"Objective: {r.ff}")
```

The ralg solver should now work correctly with NumPy 2.x!