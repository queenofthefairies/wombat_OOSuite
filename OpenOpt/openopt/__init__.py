#! /usr/bin/env python

#from .ooVersionNumber import __version__



from .ooVersionNumber import __version__
from .oo import MILP, LP, STAB, MCP, DSP, TSP, KSP, BPP, LCP, EIG, SDP, SOCP, QP, NLP, MINLP, NSP, NLSP, NLLSP, MOP, IP, ODE, SLE, DFP, GLP

#from kernel.GUI import manage
#from kernel.oologfcn import OpenOptException
#from kernel.nonOptMisc import oosolver

from .kernel.GUI import manage
from .kernel.oologfcn import OpenOptException
from .kernel.nonOptMisc import oosolver
from .kernel.mfa import MFA


isE = False
try:
    import enthought
    isE = True
except ImportError:
    pass
try:
    import envisage
    import mayavi
    isE = True
except ImportError:
    pass
try:
    import xy
    isE = False
except ImportError:
    pass
  
if isE:
    s = """
    Seems like you are using OpenOpt from 
    commercial Enthought Python Distribution;
    consider using free GPL-licensed alternatives
    PythonXY (http://www.pythonxy.com) or
    Sage (http://sagemath.org) instead.
    """
    print(s)

    
#__all__ = filter(lambda s:not s.startswith('_'),dir())

#from numpy.testing import NumpyTest
#test = NumpyTest().test


