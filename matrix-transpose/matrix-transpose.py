import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    rows=len(A)
    cols=len(A[0])
    result=[]
    for j in range(cols):
        new_row=[]
        for i in range(rows):
            new_row.append(A[i][j])
        result.append(new_row)
    return np.array(result)
    pass
