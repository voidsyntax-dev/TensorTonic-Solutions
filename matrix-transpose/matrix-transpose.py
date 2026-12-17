import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    if not A or not A[0]:
        return np.array([])

    rows = len(A)
    cols = len(A[0])

    transposed = [[A[r][c] for r in range(rows)] for c in range(cols)]

    return np.array(transposed)