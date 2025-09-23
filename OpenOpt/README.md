# OpenOpt - Numerical Optimization Package for Python

OpenOpt is a free open-source Python package for numerical optimization that provides a unified interface to various optimization algorithms and solvers.

## Features

- **Multiple Problem Types**: Support for NLP (Non-Linear Programming), LP (Linear Programming), QP (Quadratic Programming), and more
- **Built-in Solvers**: Including the powerful `ralg` solver for non-linear optimization
- **External Solver Integration**: Interface to popular solvers like IPOPT, CVXOPT, and SciPy optimizers
- **NumPy 2.x Compatibility**: Updated to work with modern NumPy versions
- **Python 3.8+ Support**: Compatible with current Python versions

## Quick Start

### Installation

Install using uv (recommended):
```bash
uv add openopt
```

Or using pip:
```bash
pip install openopt
```

### Basic Usage

```python
import numpy as np
from openopt import NLP

# Define an objective function
def objective(x):
    return (x[0] - 1)**2 + (x[1] - 2)**2

# Set initial guess
x0 = np.array([0.0, 0.0])

# Create and solve optimization problem
problem = NLP(objective, x0)
result = problem.solve('ralg')

print(f"Solution: {result.xf}")
print(f"Objective value: {result.ff}")
```

### With Constraints

```python
import numpy as np
from openopt import NLP

# Objective function
f = lambda x: (x[0] - 2)**2 + (x[1] - 2)**2

# Initial guess
x0 = np.array([0.0, 0.0])

# Constraints
# Linear inequality: x[0] + x[1] <= 2
A = np.array([[1, 1]])
b = np.array([2])

# Box constraints
lb = np.array([0, 0])  # Lower bounds
ub = np.array([3, 3])  # Upper bounds

# Create and solve
problem = NLP(f, x0, A=A, b=b, lb=lb, ub=ub)
result = problem.solve('ralg')

print(f"Constrained solution: {result.xf}")
```

## Available Solvers

### Built-in Solvers
- **ralg**: R-algorithm with adaptive space dilation (recommended for NLP)
- **scipy_slsqp**: Sequential Least Squares Programming
- **scipy_cobyla**: Constrained Optimization BY Linear Approximation

### External Solvers (require separate installation)
- **ipopt**: Interior Point Optimizer
- **cvxopt**: Convex optimization package
- **nlopt**: Nonlinear optimization library

## Problem Types

- **NLP**: Non-linear Programming
- **LP**: Linear Programming
- **QP**: Quadratic Programming
- **MILP**: Mixed Integer Linear Programming
- **SDP**: Semi-Definite Programming
- **SOCP**: Second-Order Cone Programming
- **NSP**: Non-smooth Programming

## Requirements

- Python 3.8+
- NumPy >= 1.20.0
- SciPy >= 1.6.0

## NumPy 2.x Compatibility

This version has been updated to work with NumPy 2.x:
- Removed deprecated functions (`asfarray`, `asscalar`, `matrix`)
- Fixed string literal comparisons
- Updated time module usage
- All core functionality tested with NumPy 2.3.3

## Documentation

For comprehensive documentation, examples, and API reference, visit:
- [Official Documentation](http://openopt.org)
- [GitHub Repository](https://github.com/openopt/openopt)

## License

OpenOpt is released under the BSD 3-Clause License. See COPYING.txt for details.

## Contributing

Contributions are welcome! Please see the GitHub repository for guidelines on how to contribute to the project.

## Changelog

### Version 0.5402
- Added NumPy 2.x compatibility
- Fixed Python 3.8+ compatibility issues
- Updated ralg solver for modern NumPy
- Improved package structure with pyproject.toml
- Added comprehensive test suite