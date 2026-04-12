import numpy as np

def euclidean_distance(x, y):
    """
    Compute the Euclidean (L2) distance between vectors x and y.
    Must return a float.
    """
    # Write code here
    if (len(x) != len(y)):
        # 'return' gives None. The test wants an actual Error.
        raise ValueError("Lengths must match") 
        
    l = len(x)
    t = 0.0
    for i in range(l):    
        t += (x[i] - y[i]) ** 2

    t = np.sqrt(t)
    return float(t)