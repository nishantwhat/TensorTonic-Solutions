import numpy as np

def cosine_similarity(a, b):
    """
    Compute cosine similarity between two 1D NumPy arrays.
    Returns: float in [-1, 1]
    """
    # Write code here
    x,y=a,b # too bored 
    mag_x,mag_y= 0.0,0.0
    if (len(x) != len(y)):
    # 'return' gives None. The test wants an actual Error.
        raise ValueError("Lengths must match") 
    for i in range(len(x)):
        mag_x += x[i]**2
        mag_y += y[i]**2
    denominator = np.sqrt(mag_x) * np.sqrt(mag_y)
    if denominator == 0 :
        return 0
    res = 0.0
    for i in range(len(x)):
        res += (x[i]*y[i])/denominator
    return res
    pass