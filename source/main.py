import sys
import os

# Importamos nuestras clases y funciones desde los otros archivos
from imagen import Imagen
from Backtracking import encontrar_seam_backtracking
from ProgramaciónDinamica import encontrar_seam_pd

# TODO: Descomentar esto cuando tengas el código de Programación Dinámica
# from programacion_dinamica import encontrar_seam_pd

def leer_matriz_energia(ruta):
    try:
        with open(ruta, 'r') as archivo:
            # Leemos todo el contenido y lo dividimos por espacios/saltos de línea
            tokens = archivo.read().split()
    except Exception as e:
        raise RuntimeError(f"No se pudo abrir: {ruta}") from e

    if not tokens:
        raise RuntimeError("El archivo está vacío.")

    filas = int(tokens[0])
    columnas = int(tokens[1])

    energia = []
    idx = 2
    for f in range(filas):
        fila = []
        for c in range(columnas):
            fila.append(float(tokens[idx]))
            idx += 1
        energia.append(fila)

    return energia

def ejecutar_algoritmo(energia, algoritmo):
    if algoritmo == "bt":
        return encontrar_seam_backtracking(energia)
    elif algoritmo == "pd":
        return encontrar_seam_pd(energia)
    
    raise RuntimeError(f"Algoritmo desconocido: {algoritmo}. Usar fb, bt o pd.")

def imprimir_matriz(matriz):
    for fila in matriz:
        # Formateamos con tabulaciones para que quede prolijo
        print("\t".join(f"{val:.2f}" for val in fila))

def imprimir_seam(seam, energia):
    print("Seam encontrado: ", end="")
    total = 0.0
    for f in range(len(seam)):
        col = seam[f]
        print(f"({f},{col}) ", end="")
        if col != -1: # Protección por si el algoritmo devuelve un seam vacío/inválido
            total += energia[f][col]
    print(f"\nEnergía total: {total}")

def modo_numerico(ruta_entrada, algoritmo):
    energia = leer_matriz_energia(ruta_entrada)

    print("Matriz de energía:")
    imprimir_matriz(energia)
    print()

    seam = ejecutar_algoritmo(energia, algoritmo)
    imprimir_seam(seam, energia)

    ruta_salida = f"output/numericos/seam_{algoritmo}.txt"
    # Nos aseguramos de que la carpeta exista antes de guardar
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    
    with open(ruta_salida, 'w') as salida:
        for f in range(len(seam)):
            salida.write(f"fila {f} -> columna {seam[f]}\n")
        print(f"Resultado guardado en {ruta_salida}")

def modo_imagen(ruta_imagen, algoritmo, iteraciones):
    img = Imagen(ruta_imagen)
    print(f"Imagen cargada: {img.ancho()}x{img.alto()} px")

    for i in range(iteraciones):
        seam = ejecutar_algoritmo(img.obtener_matriz_energia(), algoritmo)
        img.eliminar_seam(seam)

        if (i + 1) % 10 == 0 or i == iteraciones - 1:
            print(f"Iteración {i + 1}/{iteraciones} - Ancho actual: {img.ancho()} px")

    ruta_salida = f"output/imagenes/resultado_{algoritmo}.png"
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)
    
    img.guardar(ruta_salida)
    print(f"Imagen guardada en {ruta_salida}")

def imprimir_uso():
    print("Uso:")
    print("  Modo numérico: python main.py --numerico <archivo> --algoritmo <fb|bt|pd>")
    print("  Modo imagen:   python main.py --imagen <archivo> --algoritmo <fb|bt|pd> --iteraciones <N>\n")
    print("Ejemplos:")
    print("  python main.py --numerico input/ejemplo.txt --algoritmo pd")
    print("  python main.py --imagen img/foto.jpg --algoritmo pd --iteraciones 50")

def main():
    # sys.argv incluye el nombre del script en la posición 0
    if len(sys.argv) < 2:
        imprimir_uso()
        sys.exit(1)

    modo = ""
    ruta_archivo = ""
    algoritmo = "pd"
    iteraciones = 1

    # Parseo manual de argumentos (similar al de C++)
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "--numerico" and i + 1 < len(sys.argv):
            modo = "numerico"
            i += 1
            ruta_archivo = sys.argv[i]
        elif arg == "--imagen" and i + 1 < len(sys.argv):
            modo = "imagen"
            i += 1
            ruta_archivo = sys.argv[i]
        elif arg == "--algoritmo" and i + 1 < len(sys.argv):
            i += 1
            algoritmo = sys.argv[i]
        elif arg == "--iteraciones" and i + 1 < len(sys.argv):
            i += 1
            iteraciones = int(sys.argv[i])
        elif arg in ("--ayuda", "--help"):
            imprimir_uso()
            sys.exit(0)
        i += 1

    try:
        if modo == "numerico":
            modo_numerico(ruta_archivo, algoritmo)
        elif modo == "imagen":
            modo_imagen(ruta_archivo, algoritmo, iteraciones)
        else:
            imprimir_uso()
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()