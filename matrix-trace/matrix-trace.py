import numpy as np

def matrix_trace(A):
    """
    Compute the trace of a square matrix (sum of diagonal elements).
    """
    # Convert to numpy array
    A = np.array(A)
    
    # Check if square (Trace is only defined for square matrices)
    if A.shape[0] != A.shape[1]:
        raise ValueError("Matrix must be square")
        
    trace = 0.0

    for i in range(A.shape[0]):
        trace += A[i, i]
        
    return float(trace)
