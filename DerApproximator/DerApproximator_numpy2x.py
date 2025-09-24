"""
Numpy 2.x compatible derivative approximator
This replaces the problematic DerApproximator.py with a cleaner implementation
that handles numpy 2.x array behavior correctly.
"""

import numpy as np
from numpy import asarray, atleast_1d, empty, zeros, isfinite, all, isscalar, where


def get_d1(fun, vars, pointVal=None, diffInt=1e-6, stencil=1, exactShape=False, **kwargs):
    """
    Compute first derivatives using finite differences.

    Parameters:
    -----------
    fun : callable
        Function to differentiate
    vars : array_like
        Variables to differentiate with respect to
    pointVal : array_like, optional
        Pre-computed function value at vars
    diffInt : float or array_like, optional
        Finite difference step size
    stencil : int, optional
        Stencil order (1, 2, or 3)
    exactShape : bool, optional
        Whether to preserve exact shape

    Returns:
    --------
    array_like
        Derivative matrix
    """

    # Convert inputs to numpy arrays and flatten if needed
    x = asarray(vars, dtype=float).flatten()
    n = x.size

    # Handle diffInt
    diffInt = atleast_1d(asarray(diffInt))
    if diffInt.size == 1:
        h = np.full(n, diffInt[0])
    elif diffInt.size >= n:
        h = diffInt[:n]
    else:
        # If diffInt is smaller than n, repeat the pattern or use the first element
        h = np.full(n, diffInt[0])

    # Get function value at base point
    if pointVal is None:
        f0 = atleast_1d(fun(x))
    else:
        f0 = atleast_1d(asarray(pointVal))

    m = f0.size

    # Initialize derivative matrix
    jacobian = zeros((m, n))

    # Compute derivatives for each variable
    for i in range(n):
        hi = float(h[i])

        # Ensure step size is reasonable
        abs_xi = abs(x[i]).item() if hasattr(abs(x[i]), 'item') else float(abs(x[i]))
        min_step = 1e-12 * max(abs_xi, 1.0)
        if abs(hi) < min_step:
            hi = 1e-8 * max(abs_xi, 1.0)

        # Make sure hi is not too small
        if abs(hi) < 1e-10:
            hi = 1e-8

        # Create perturbed point
        x_plus = x.copy()
        x_plus[i] += hi

        if stencil == 1:
            # Forward difference
            f_plus = atleast_1d(fun(x_plus))
            if not isfinite(f_plus).all():
                # Try backward difference if forward fails
                x_minus = x.copy()
                x_minus[i] -= hi
                f_minus = atleast_1d(fun(x_minus))
                jacobian[:, i] = (f0 - f_minus) / hi
            else:
                jacobian[:, i] = (f_plus - f0) / hi

        elif stencil == 2:
            # Central difference
            x_minus = x.copy()
            x_minus[i] -= hi

            f_plus = atleast_1d(fun(x_plus))
            f_minus = atleast_1d(fun(x_minus))

            # Check for non-finite values and fall back if needed
            if not isfinite(f_plus).all():
                jacobian[:, i] = (f0 - f_minus) / hi
            elif not isfinite(f_minus).all():
                jacobian[:, i] = (f_plus - f0) / hi
            else:
                jacobian[:, i] = (f_plus - f_minus) / (2.0 * hi)

        elif stencil == 3:
            # Five-point stencil
            x_minus = x.copy()
            x_minus[i] -= hi
            x_plus2 = x.copy()
            x_plus2[i] += hi/2
            x_minus2 = x.copy()
            x_minus2[i] -= hi/2

            f_plus = atleast_1d(fun(x_plus))
            f_minus = atleast_1d(fun(x_minus))
            f_plus2 = atleast_1d(fun(x_plus2))
            f_minus2 = atleast_1d(fun(x_minus2))

            # Use five-point formula if all evaluations are finite
            if isfinite(f_plus).all() and isfinite(f_minus).all() and isfinite(f_plus2).all() and isfinite(f_minus2).all():
                jacobian[:, i] = (f_minus - f_plus + 8.0 * (f_plus2 - f_minus2)) / (6.0 * hi)
            else:
                # Fall back to central difference
                if isfinite(f_plus).all() and isfinite(f_minus).all():
                    jacobian[:, i] = (f_plus - f_minus) / (2.0 * hi)
                else:
                    # Fall back to forward difference
                    jacobian[:, i] = (f_plus - f0) / hi

    return jacobian


def check_d1(fun, fun_d, vars, **kwargs):
    """
    Check derivative computation against user-supplied derivatives
    """
    x = asarray(vars)

    # Compute numerical derivatives
    numerical = get_d1(fun, x, **kwargs)

    # Get user-supplied derivatives
    user_supplied = asarray(fun_d(x))

    # Compare
    diff = abs(user_supplied - numerical)
    max_diff = diff.max()
    max_idx = diff.argmax()

    print("func num         user-supplied     numerical               RD")
    for i in range(diff.size):
        ratio = abs(user_supplied.flat[i] / numerical.flat[i]) if numerical.flat[i] != 0 else float('inf')
        print(f"    {i:d}             {user_supplied.flat[i]:+.3e}     {numerical.flat[i]:+.3e}              {ratio:.0f}")

    print(f"max(abs(d_user - d_numerical)) = {max_diff}")
    print(f"(is registered in func number {max_idx})")
    print("*" * 75)

    return max_diff


# Compatibility functions
def get_d2(fun, vars, **kwargs):
    """Second derivatives - not implemented yet"""
    raise NotImplementedError("get_d2 not implemented in numpy2x version")


class DerApproximatorException(Exception):
    """Exception for derivative approximation errors"""
    pass