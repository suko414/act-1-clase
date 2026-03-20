import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv

def resolver_sistema():
    print("Resolviendo un sistema de ecuaciones lineales...")

    # Definir matriz A y vector b
    A = np.array([[3, 1, -1], [2, 4, 1], [-1, 2, 5]])
    b = np.array([4, 1, 1])

    # Resolver sistema Ax = b
    try:
        x = np.linalg.solve(A, b)
        print("Solución del sistema:")
        for i, valor in enumerate(x, start=1):
            print(f"x{i} = {valor:.4f}")
        return x
    except np.linalg.LinAlgError:
        print("El sistema no tiene solución o tiene infinitas soluciones.")
        return None

def graficar_soluciones(soluciones):
    if soluciones is not None:
        print("Generando gráfico de las soluciones...")

        etiquetas = [f"x{i}" for i in range(1, len(soluciones) + 1)]
        plt.bar(etiquetas, soluciones, color=['blue', 'green', 'red'])

        plt.title("Soluciones del Sistema de Ecuaciones")
        plt.xlabel("Variables")
        plt.ylabel("Valores")
        plt.grid(axis='y', linestyle='--', alpha=0.7)

        # Guardar imagen
        plt.savefig("soluciones.png")
        plt.close()
        print("Gráfico guardado como 'soluciones.png'")
    else:
        print("No se puede generar el gráfico debido a la falta de soluciones.")

def guardar_resultados_csv(soluciones):
    if soluciones is not None:
        print("Guardando resultados en un archivo CSV...")

        with open("resultados.csv", mode="w", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["Variable", "Valor"])
            for i, valor in enumerate(soluciones, start=1):
                escritor.writerow([f"x{i}", f"{valor:.4f}"])

        print("Resultados guardados en 'resultados.csv'")
    else:
        print("No se pueden guardar los resultados debido a la falta de soluciones.")

def main():
    print("=== Sistema de Ecuaciones Lineales ===")

    soluciones = resolver_sistema()
    graficar_soluciones(soluciones)
    guardar_resultados_csv(soluciones)

if __name__ == "__main__":
    main()