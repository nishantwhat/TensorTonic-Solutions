import numpy as np

def dot_product(x, y):
    """
    Compute the dot product of two 1D arrays x and y.
    Must return a float.
    """
    # Write code here
    if (len(x) != len(y)):
        # 'return' gives None. The test wants an actual Error.
        raise ValueError("Lengths must match")
    s=0.0
    for i in range(len(x)):
        s += x[i] * y[i]
    return s
    pass