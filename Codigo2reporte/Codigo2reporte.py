FILAS = 3
COLUMNAS = 3

def imprimir_matriz(matriz):
    print("Matriz resultante:")
    for fila in matriz:
        print("  ".join(f"{num:4}" for num in fila))
    print()


def capturar_matriz():
    matriz = []
    print(f"Captura de una matriz {FILAS}×{COLUMNAS}\n")
    
    for i in range(FILAS):
        fila = []
        for j in range(COLUMNAS):
            while True:
                try:
                    valor = int(input(f"Posición [{i}][{j}]: "))
                    fila.append(valor)
                    break
                except ValueError:
                    print("¡Error! Ingresa un número entero.")
        matriz.append(fila)
    return matriz


def main():
    matriz = capturar_matriz()
    imprimir_matriz(matriz)


if __name__ == "__main__":
    main()