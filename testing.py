import numpy as np
import matplotlib.pyplot as plt
import time
import os
from methods import solve_numpy, solve_inverse, solve_lu, verify

def probar_matriz_tamano(size, tipo="rand"):
    A_file = f"datasets/{tipo}_{size}_A.csv"
    b_file = f"datasets/{tipo}_{size}_b.csv"
    
    if not os.path.exists(A_file) or not os.path.exists(b_file):
        print(f"Archivos no encontrados para {tipo}_{size}")
        return None
    
    A = np.loadtxt(A_file, delimiter=",")
    b = np.loadtxt(b_file, delimiter=",")
    
    resultados = {}
    
    print(f"\nProbando matriz {tipo}_{size} ({size}x{size}):")
    print("-" * 40)
    
    try:
        x1, t1 = solve_numpy(A, b)
        e1 = verify(A, x1, b)
        resultados["numpy"] = {"tiempo": t1, "error": e1}
        print(f"NumPy: {t1:.6f}s, Error: {e1:.2e}")
    except Exception as e:
        print(f"NumPy fallo: {e}")
        resultados["numpy"] = {"tiempo": float('inf'), "error": float('inf')}
    
    try:
        x2, t2 = solve_inverse(A, b)
        e2 = verify(A, x2, b)
        resultados["inversa"] = {"tiempo": t2, "error": e2}
        print(f"Inversa: {t2:.6f}s, Error: {e2:.2e}")
    except Exception as e:
        print(f"Inversa fallo: {e}")
        resultados["inversa"] = {"tiempo": float('inf'), "error": float('inf')}
    
    try:
        x3, t3 = solve_lu(A, b)
        e3 = verify(A, x3, b)
        resultados["LU"] = {"tiempo": t3, "error": e3}
        print(f"LU: {t3:.6f}s, Error: {e3:.2e}")
    except Exception as e:
        print(f"LU fallo: {e}")
        resultados["LU"] = {"tiempo": float('inf'), "error": float('inf')}
    
    return resultados

def probar_todos_los_tamanos():
    sizes = [3, 5, 10, 100]
    tipos = ['dd', 'rand']
    
    todos_resultados = {}
    
    print("="*60)
    print("TESTING CON MATRICES DE DIFERENTES TAMANOS")
    print("="*60)
    
    for tipo in tipos:
        print(f"\nTIPO: {tipo.upper()}")
        print("="*30)
        todos_resultados[tipo] = {}
        
        for size in sizes:
            resultados = probar_matriz_tamano(size, tipo)
            if resultados:
                todos_resultados[tipo][size] = resultados
    
    return todos_resultados

def graficar_rendimiento_tamano(todos_resultados):
    os.makedirs('results', exist_ok=True)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    metodos = ['numpy', 'inversa', 'LU']
    colores = {'numpy': 'blue', 'inversa': 'red', 'LU': 'green'}
    
    sizes = [3, 5, 10, 100]
    
    for i, tipo in enumerate(['dd', 'rand']):
        if tipo not in todos_resultados:
            continue
            
        tiempos_ax = ax1 if i == 0 else ax2
        
        tiempos_ax.set_title(f'Tiempo vs Tamano - {tipo.upper()}', fontweight='bold')
        
        for metodo in metodos:
            tiempos = []
            sizes_validos = []
            
            for size in sizes:
                if size in todos_resultados[tipo] and metodo in todos_resultados[tipo][size]:
                    tiempo = todos_resultados[tipo][size][metodo]['tiempo']
                    
                    if tiempo != float('inf'):
                        tiempos.append(tiempo)
                        sizes_validos.append(size)
            
            if tiempos:
                tiempos_ax.plot(sizes_validos, tiempos, 'o-', 
                              label=f'{metodo.upper()}', 
                              color=colores[metodo], linewidth=2, markersize=6)
        
        tiempos_ax.set_xlabel('Tamano de Matriz')
        tiempos_ax.set_ylabel('Tiempo (segundos)')
        tiempos_ax.set_yscale('log')
        tiempos_ax.grid(True, alpha=0.3)
        tiempos_ax.legend()
    
    plt.tight_layout()
    plt.savefig('results/testing_tiempos.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    for i, tipo in enumerate(['dd', 'rand']):
        if tipo not in todos_resultados:
            continue
            
        errores_ax = ax1 if i == 0 else ax2
        
        errores_ax.set_title(f'Precision vs Tamano - {tipo.upper()}', fontweight='bold')
        
        for metodo in metodos:
            errores = []
            sizes_validos = []
            
            for size in sizes:
                if size in todos_resultados[tipo] and metodo in todos_resultados[tipo][size]:
                    error = todos_resultados[tipo][size][metodo]['error']
                    
                    if error != float('inf'):
                        errores.append(error)
                        sizes_validos.append(size)
            
            if errores:
                errores_ax.plot(sizes_validos, errores, 'o-', 
                               label=f'{metodo.upper()}', 
                               color=colores[metodo], linewidth=2, markersize=6)
        
        errores_ax.set_xlabel('Tamano de Matriz')
        errores_ax.set_ylabel('Error Absoluto')
        errores_ax.set_yscale('log')
        errores_ax.grid(True, alpha=0.3)
        errores_ax.legend()
    
    plt.tight_layout()
    plt.savefig('results/testing_precision.png', dpi=300, bbox_inches='tight')
    plt.show()


def main():
    print("INICIANDO TESTING DE MATRICES DE DIFERENTES TAMANOS")
    print("="*60)
    
    todos_resultados = probar_todos_los_tamanos()
    
    print("\nGenerando graficos de rendimiento...")
    graficar_rendimiento_tamano(todos_resultados)
    
    print("\nTESTING COMPLETADO!")
    print("="*60)
    print("Archivos generados:")
    print("• results/testing_tiempos.png")
    print("• results/testing_precision.png")

if __name__ == "__main__":
    main()
