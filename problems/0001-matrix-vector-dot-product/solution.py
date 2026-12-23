import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    a1=np.array(a)
    a2=np.array(b)
    n1=len(a1)
    n2=len(a2)
    if n1==n2:
        return np.dot(a1,a2).tolist()
    else:
        return -1
    
