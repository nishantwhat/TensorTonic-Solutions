import numpy as np

def manhattan_distance(x, y):
    """
    Compute the Manhattan (L1) distance between vectors x and y.
    Must return a float.
    """
    # Write code here
    if (len(x) != len(y)):
    # 'return' gives None. The test wants an actual Error.
        raise ValueError("Lengths must match") 

    res = 0.0
    for i in range(len(x)):
        res+=abs(x[i] - y[i])
    return res
    pass