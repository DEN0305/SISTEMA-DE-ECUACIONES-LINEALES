import numpy as np
import os
import csv

def generate_random_matrix(n, seed=None):
    if seed is not None:
        np.random.seed(seed)
    A = np.random.randn(n, n)
    b = np.random.randn(n)
    return A, b

def generate_diagonally_dominant_matrix(n, seed=None):
    if seed is not None:
        np.random.seed(seed)
    A = np.random.randn(n, n)
    for i in range(n):
        A[i, i] = np.sum(np.abs(A[i])) + 1.0
    b = np.random.randn(n)
    return A, b

def save_matrix_vector_csv(A, b, folder="datasets", name="matrix"):
    os.makedirs(folder, exist_ok=True)

    matrix_file = os.path.join(folder, f"{name}_A.csv")
    np.savetxt(matrix_file, A, delimiter=",")
    
    vector_file = os.path.join(folder, f"{name}_b.csv")
    np.savetxt(vector_file, b, delimiter=",")

    print(f"Guardado: {matrix_file}, {vector_file}")

def load_matrix_vector_csv(folder="datasets", name="matrix"):
    matrix_file = os.path.join(folder, f"{name}_A.csv")
    vector_file = os.path.join(folder, f"{name}_b.csv")

    A = np.loadtxt(matrix_file, delimiter=",")
    b = np.loadtxt(vector_file, delimiter=",")
    return A, b

if __name__ == "__main__":
    # Generar datasets para diferentes tamaños de matrices
    sizes = [3, 5, 10, 100]  
    
    print("Generando datasets para sistemas de ecuaciones lineales...")
    print(f"Tamaños: {sizes}")
    
    for n in sizes:
        print(f"\nGenerando matrices {n}x{n}...")
        
        # Generar matriz diagonalmente dominante
        A, b = generate_diagonally_dominant_matrix(n, seed=42)
        save_matrix_vector_csv(A, b, folder="datasets", name=f"dd_{n}")

        # Generar matriz aleatoria
        A, b = generate_random_matrix(n, seed=42)
        save_matrix_vector_csv(A, b, folder="datasets", name=f"rand_{n}")

    print("\n" + "="*50)
    print("Ejemplo de carga - matriz diagonalmente dominante 5x5:")
    A_loaded, b_loaded = load_matrix_vector_csv(folder="datasets", name="dd_5")
    print("Matriz A:\n", A_loaded)
    print("Vector b:\n", b_loaded)
    
    print("\n" + "="*50)
    print("Ejemplo de carga - matriz aleatoria 5x5:")
    A_loaded, b_loaded = load_matrix_vector_csv(folder="datasets", name="rand_5")
    print("Matriz A:\n", A_loaded)
    print("Vector b:\n", b_loaded)
