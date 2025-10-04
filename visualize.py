import numpy as np
import matplotlib.pyplot as plt
import time
import os
import sys
from io import StringIO
from methods import solve_numpy, solve_inverse, solve_lu, verify

def visualizar_matriz(resultados, A_file):
    os.makedirs('results', exist_ok=True)
    
    graficar_comparacion_tiempo(resultados, A_file)
    graficar_comparacion_precision(resultados, A_file)
    
    return resultados

def graficar_comparacion_tiempo(resultados, nombre_archivo):
    metodos = list(resultados.keys())
    tiempos = [resultados[metodo]['tiempo'] for metodo in metodos]
    
    plt.figure(figsize=(10, 6))
    barras = plt.bar(metodos, tiempos, color=['blue', 'red', 'green'], alpha=0.7)
    
    plt.title(f'Comparacion de Tiempos de Ejecucion\\n{nombre_archivo}', fontsize=14, fontweight='bold')
    plt.xlabel('Metodo', fontsize=12)
    plt.ylabel('Tiempo (segundos)', fontsize=12)
    
    for i, (barra, tiempo) in enumerate(zip(barras, tiempos)):
        if tiempo < 0.001:
            tiempo_texto = f'{tiempo*1000:.3f} ms'
        elif tiempo < 1:
            tiempo_texto = f'{tiempo*1000:.1f} ms'
        else:
            tiempo_texto = f'{tiempo:.3f} s'
        
        plt.text(barra.get_x() + barra.get_width()/2, barra.get_height() * 1.1, 
                tiempo_texto, ha='center', va='bottom', fontweight='bold')
    
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('results/comparacion_tiempos_matriz.png', dpi=300, bbox_inches='tight')
    plt.show()

def graficar_comparacion_precision(resultados, nombre_archivo):
    metodos = list(resultados.keys())
    errores = [resultados[metodo]['error'] for metodo in metodos]
    
    plt.figure(figsize=(10, 6))
    barras = plt.bar(metodos, errores, color=['blue', 'red', 'green'], alpha=0.7)
    
    plt.title(f'Comparacion de Precision (Errores)\\n{nombre_archivo}', fontsize=14, fontweight='bold')
    plt.xlabel('Metodo', fontsize=12)
    plt.ylabel('Error Absoluto', fontsize=12)
    plt.yscale('log')
    
    for i, (barra, error) in enumerate(zip(barras, errores)):
        plt.text(barra.get_x() + barra.get_width()/2, barra.get_height() * 1.1, 
                f'{error:.2e}', ha='center', va='bottom', fontweight='bold')
    
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('results/comparacion_precision_matriz.png', dpi=300, bbox_inches='tight')
    plt.show()



def generar_graficos_con_resultados(resultados, A_file="datasets/rand_5_A.csv"):
    visualizar_matriz(resultados, A_file)

def main():
    from analysis import analizar_matriz
    
    A_file = "datasets/rand_5_A.csv"
    b_file = "datasets/rand_5_b.csv"
    
    resultados = analizar_matriz(A_file, b_file)
    visualizar_matriz(resultados, A_file)

if __name__ == "__main__":
    main()