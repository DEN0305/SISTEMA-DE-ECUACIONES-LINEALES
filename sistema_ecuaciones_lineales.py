import os
import sys

def mostrar_menu():
    print("="*60)
    print("SISTEMA DE RESOLUCION DE ECUACIONES LINEALES")
    print("="*60)
    print("1. Generar Datasets")
    print("2. Ejecutar Analisis")
    print("3. Generar Graficos")
    print("4. Ejecutar Todo (Analisis + Graficos)")
    print("5. Testing (Matrices de diferentes tamanos)")
    print("6. Salir")
    print("="*60)

def generar_datasets():
    print("\nGenerando datasets...")
    print("-" * 30)
    os.system("python datasets.py")

def ejecutar_analisis():
    print("\nEjecutando analisis...")
    print("-" * 30)
    os.system("python analysis.py")

def generar_graficos():
    print("\nGenerando graficos...")
    print("-" * 30)
    os.system("python visualize.py")

def ejecutar_testing():
    print("\nEjecutando testing...")
    print("-" * 30)
    os.system("python testing.py")

def ejecutar_todo():
    print("\nEjecutando analisis completo...")
    print("-" * 50)
    
    print("Paso 1: Ejecutando analisis...")
    from analysis import analizar_matriz
    from visualize import generar_graficos_con_resultados
    
    A_file = "datasets/rand_5_A.csv"
    b_file = "datasets/rand_5_b.csv"
    
    resultados = analizar_matriz(A_file, b_file)
    
    print("\nPaso 2: Generando graficos...")
    generar_graficos_con_resultados(resultados, A_file)
    
    print("\nProceso completado!")

def main():
    while True:
        mostrar_menu()
        
        try:
            opcion = input("Selecciona una opcion (1-6): ").strip()
            
            if opcion == "1":
                generar_datasets()
            elif opcion == "2":
                ejecutar_analisis()
            elif opcion == "3":
                generar_graficos()
            elif opcion == "4":
                ejecutar_todo()
            elif opcion == "5":
                ejecutar_testing()
            elif opcion == "6":
                print("\nSaliendo del sistema...")
                break
            else:
                print("\nOpcion invalida. Por favor selecciona 1-6.")
            
            input("\nPresiona Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')
            
        except KeyboardInterrupt:
            print("\n\nSaliendo del sistema...")
            break
        except Exception as e:
            print(f"\nError: {e}")
            input("Presiona Enter para continuar...")

if __name__ == "__main__":
    main()
