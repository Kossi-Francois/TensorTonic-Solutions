import numpy as np
from collections import Counter
import math

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    # let pi be the proba of class ci in set C
    # H = - Sum_i^C (pi * log2(pi))
    # max_(pi)H = - pmax * log2(pmax) * C, with pmax = 1/C (uniform distribution)
    # max_(pi)H = - log2(1/C) = log2(C)

    C = len( y )
    proba = Counter(y)
    H = - sum([pi/C * math.log(pi/C, 2)  for (ci, pi) in proba.items()])
    
    return H