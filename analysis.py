import numpy as np
from methods import solve_numpy, solve_inverse, solve_lu, verify

def analizar_matriz(A_file, b_file):
    A = np.loadtxt(A_file, delimiter=",")
    b = np.loadtxt(b_file, delimiter=",")
    
    print(f"\nMATRIZ A ({A.shape[0]}x{A.shape[1]}):")
    print("-" * 40)
    print(A)
    
    print(f"\nVECTOR b ({len(b)} elementos):")
    print("-" * 40)
    print(b)
    
    print("-" * 40)

    resultados = {}

    print("\n1️.Método NumPy (np.linalg.solve):")
    x1, t1 = solve_numpy(A, b)
    e1 = verify(A, x1, b)
    print(f"   Solución: {x1}")
    print(f"   Tiempo: {t1:.6f}s, Error: {e1:.2e}")

    print("\n2️.Método Matriz Inversa (A^(-1) * b):")
    x2, t2 = solve_inverse(A, b)
    e2 = verify(A, x2, b)
    print(f"   Solución: {x2}")
    print(f"   Tiempo: {t2:.6f}s, Error: {e2:.2e}")

    print("\n3️.Método Factorización LU:")
    x3, t3 = solve_lu(A, b)
    e3 = verify(A, x3, b)
    print(f"   Solución: {x3}")
    print(f"   Tiempo: {t3:.6f}s, Error: {e3:.2e}")

    resultados["numpy"] = {"tiempo": t1, "error": e1, "solucion": x1}
    resultados["inversa"] = {"tiempo": t2, "error": e2, "solucion": x2}
    resultados["LU"] = {"tiempo": t3, "error": e3, "solucion": x3}
    
    print(f"\nRESULTADOS:")
    print("-" * 40)
    for metodo, valores in resultados.items():
        print(f"{metodo.upper()}: tiempo={valores['tiempo']:.6f}s, error={valores['error']:.2e}")

    return resultados


if __name__ == "__main__":
    res = analizar_matriz("datasets/rand_5_A.csv", "datasets/rand_5_b.csv")
    
