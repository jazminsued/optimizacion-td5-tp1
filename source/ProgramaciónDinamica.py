import time

def encontrar_seam_pd(energia):
    inicio = time.perf_counter()
    
    n = len(energia)
    m = len(energia[0])

    # Inicializamos la matriz memo con ceros
    # Forma pythónica de crear una matriz 2D
    memo = [[0.0 for _ in range(m)] for _ in range(n)]

    # Caso base: primera fila igual que energía
    for j in range(m):
        memo[0][j] = energia[0][j]

    # Recorro energía y voy guardando los costos mínimos
    for i in range(1, n):
        for j in range(m):
            if j - 1 >= 0 and j + 1 < m:
                # En Python, min() acepta múltiples argumentos directo
                memo[i][j] = energia[i][j] + min(memo[i-1][j-1], memo[i-1][j], memo[i-1][j+1])
            elif j - 1 < 0 and j + 1 >= m:
                # Caso borde: imagen de 1 pixel de ancho
                memo[i][j] = energia[i][j] + memo[i-1][j]
            elif j - 1 < 0:
                # Borde izquierdo
                memo[i][j] = energia[i][j] + min(memo[i-1][j], memo[i-1][j+1])
            else:
                # Borde derecho
                memo[i][j] = energia[i][j] + min(memo[i-1][j], memo[i-1][j-1])

    # Busco la posición con costo mínimo en la última fila
    posicion_minima = 0
    for j in range(m):
        if memo[n-1][j] <= memo[n-1][posicion_minima]:
            posicion_minima = j

    # Reconstruyo la solución (el camino mínimo)
    res = [posicion_minima]
    
    # range(inicio, fin, paso) -> va desde n-1 hasta 1 (el 0 no se incluye)
    for i in range(n - 1, 0, -1):
        padre_minimo = posicion_minima
        
        # Chequeo diagonal izquierda
        if posicion_minima - 1 >= 0 and memo[i-1][posicion_minima-1] < memo[i-1][padre_minimo]:
            padre_minimo = posicion_minima - 1
            
        # Chequeo diagonal derecha
        if posicion_minima + 1 < m and memo[i-1][posicion_minima+1] < memo[i-1][padre_minimo]:
            padre_minimo = posicion_minima + 1
            
        posicion_minima = padre_minimo
        # En Python, insert(0, valor) agrega el elemento al principio de la lista
        res.insert(0, posicion_minima)

    fin = time.perf_counter()
    duracion = fin - inicio
    print(f"Programación dinámica tardó {duracion:.6f} segundos en correr.")
    
    return res