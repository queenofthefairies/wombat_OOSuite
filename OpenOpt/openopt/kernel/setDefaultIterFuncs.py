__docformat__ = "restructuredtext en"
import numpy as np

IS_MAX_ITER_REACHED = 1
SMALL_DELTA_X = 1e-6
SMALL_DELTA_F = 1e-6

def stopcase(istop_val):
    if istop_val == IS_MAX_ITER_REACHED:
        return 0
    return 1 # Placeholder, needs proper logic based on original code

def setDefaultIterFuncs(prob_type=None):
    # Returns default iteration functions for the problem type
    # This is a simplified implementation
    return {}

def denyingStopFuncs():
    # Returns empty dict instead of None
    return {}

USER_DEMAND_STOP = -1000 # Placeholder - original value unknown
USER_DEMAND_EXIT = -1000 # Placeholder - original value unknown
IS_NAN_IN_X = -1001
IS_MAX_CPU_TIME_REACHED = -1002
IS_MAX_TIME_REACHED = -1003
IS_MAX_FUN_EVALS_REACHED = -1004
BUTTON_ENOUGH_HAS_BEEN_PRESSED = -1005
FVAL_IS_ENOUGH = -1006
MAX_NON_SUCCESS = -1007
IS_LINE_SEARCH_FAILED = -1008
SOLVED_WITH_UNIMPLEMENTED_OR_UNKNOWN_REASON = -1009