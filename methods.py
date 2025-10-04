import numpy as np
import time
from scipy.linalg import lu_factor, lu_solve

def solve_numpy(A, b):
    """
    Resuelve Ax = b usando el método de NumPy.
    
    Este es el método más rápido y confiable. NumPy internamente usa
    eliminación gaussiana optimizada para encontrar la solución.
    """
    start = time.time()
    x = np.linalg.solve(A, b)
    end = time.time()
    return x, end - start

def solve_inverse(A, b):
    """
    Resuelve Ax = b calculando la matriz inversa.
    
    Primero calcula A^(-1) y luego multiplica por b para obtener x.
    Es más lento que otros métodos pero conceptualmente simple.
    """
    start = time.time()
    invA = np.linalg.inv(A)
    x = invA.dot(b)
    end = time.time()
    return x, end - start

def solve_lu(A, b):
    """
    Resuelve Ax = b usando factorización LU.
    
    Descompone la matriz A en dos matrices triangulares (L y U)
    y luego resuelve el sistema paso a paso. Es eficiente cuando
    necesitas resolver muchos sistemas con la misma matriz A.
    """
    start = time.time()
    lu, piv = lu_factor(A)
    x = lu_solve((lu, piv), b)
    end = time.time()
    return x, end - start

def verify(A, x, b):
    """
    Verifica qué tan precisa es la solución calculada.
    
    Calcula el error entre Ax y b. Si el error es muy pequeño,
    significa que la solución es buena.
    """
    return np.linalg.norm(A.dot(x) - b)
