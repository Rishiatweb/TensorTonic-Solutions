import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    x=np.asarray(x,dtype=float)
    result = np.power((1+np.exp(-x)),-1)
    if result.ndim==0:
        return float(result)
    # Write code here
    return result