import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a=np.array(matrix)
    a=a.real
    eigenvalues,eigenvectors=np.linalg.eig(a)
    eigenvalues=eigenvalues.real
    return eigenvalues