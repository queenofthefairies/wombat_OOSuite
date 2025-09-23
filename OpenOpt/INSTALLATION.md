# OpenOpt Installation Guide

This guide covers different ways to install OpenOpt, including the modern uv package manager.

## Prerequisites

- Python 3.8 or higher
- NumPy >= 1.20.0 (automatically installed)
- SciPy >= 1.6.0 (automatically installed)

## Installation Methods

### 1. Using uv (Recommended for modern Python projects)

[uv](https://github.com/astral-sh/uv) is a fast Python package installer and resolver.

#### Install uv first:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Add OpenOpt to your project:
```bash
uv add openopt
```

#### Or install globally:
```bash
uv tool install openopt
```

### 2. Using pip

```bash
pip install openopt
```

### 3. Development Installation

If you want to modify OpenOpt or install from source:

```bash
# Clone or download the OpenOpt source
git clone https://github.com/openopt/openopt.git
cd openopt

# Install in editable mode with pip
pip install -e .

# Or with uv
uv pip install -e .
```

## Verification

Test your installation:

```python
import openopt
import numpy as np

# Check version
print(f"OpenOpt version: {openopt.__version__}")

# Simple optimization test
from openopt import NLP

def objective(x):
    return (x[0] - 1)**2 + (x[1] - 2)**2

def gradient(x):
    return 2 * np.array([x[0] - 1, x[1] - 2])

x0 = np.array([0.0, 0.0])
problem = NLP(objective, x0, df=gradient)
result = problem.solve('ralg')

print(f"Solution: {result.xf}")
print(f"Objective value: {result.ff}")
```

Expected output:
```
OpenOpt version: 0.5402
Solution: [1. 2.]
Objective value: 0.0
```

## Optional Dependencies

### For automatic differentiation:
```bash
# Using pip
pip install DerApproximator

# Using uv
uv add DerApproximator
```

This allows you to omit the gradient function (`df`) parameter and have OpenOpt compute derivatives automatically.

### For enhanced performance:
```bash
# Using pip
pip install setproctitle

# Using uv
uv add setproctitle
```

This suppresses a warning about process titles and may improve performance in some cases.

## Package Structure

The OpenOpt package follows modern Python packaging standards:

- **pyproject.toml**: Modern package configuration
- **README.md**: Package description and usage
- **src layout**: Standard package structure
- **Dependencies**: Automatically managed
- **License**: BSD-3-Clause

## Compatibility

### Python Versions
- Python 3.8+
- Tested with Python 3.9, 3.10, 3.11, 3.12, 3.13

### NumPy Versions
- NumPy 1.20+ (including NumPy 2.x)
- Fully compatible with NumPy 2.3.3
- All deprecated functions have been updated

### Operating Systems
- Linux
- macOS
- Windows

## uv Benefits

Using uv provides several advantages:

1. **Fast**: Much faster than pip for dependency resolution
2. **Modern**: Built for contemporary Python development
3. **Reliable**: Better dependency resolution
4. **Project Management**: Integrated virtual environment management
5. **Lock Files**: Reproducible installations

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure you're using Python 3.8+
2. **NumPy Compatibility**: Update to NumPy >= 1.20.0
3. **Missing Derivatives**: Either provide `df` parameter or install DerApproximator
4. **Solver Not Found**: Some external solvers require separate installation

### Getting Help

- Check the [documentation](http://openopt.org)
- Review [examples](examples/)
- Open an issue on [GitHub](https://github.com/openopt/openopt/issues)

## Migration from Old Versions

If upgrading from older OpenOpt versions:

1. **Python 2 Support**: No longer supported, use Python 3.8+
2. **NumPy Changes**: All deprecated NumPy functions have been updated
3. **New Package Structure**: Now uses pyproject.toml for configuration
4. **Improved uv Support**: Modern package manager compatibility