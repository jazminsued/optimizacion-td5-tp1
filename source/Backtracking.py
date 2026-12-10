import time
import math

def encontrar_seam_backtracking(energia):
    res = [-1]
    act = []
    costo_minimo = float('inf')  # Equivalente a INFINITY

    # Función auxiliar anidada para acceder fácilmente a res y costo_minimo
    def encontrar_seam_backtracking_aux(i, costo_actual):
        nonlocal res, costo_minimo
        
        if i >= len(energia):
            if costo_actual < costo_minimo:
                res = act.copy()  # IMPORTANTE: en Python hay que copiar la lista explícitamente
                costo_minimo = costo_actual
            return
            
        if len(act) == 0:
            # Itero en las columnas de la primera fila
            for j in range(len(energia[0])):
                act.append(j)
                # Paso el costo directamente en la llamada recursiva
                encontrar_seam_backtracking_aux(i + 1, energia[0][j])
                act.pop()
        else:
            # Poda: solo sigo si el costo actual es menor al mínimo encontrado
            if costo_actual < costo_minimo:
                j = act[-1]  # Entro a la última posición de act
                
                # Diagonal izquierda
                if j - 1 >= 0:
                    act.append(j - 1)
                    encontrar_seam_backtracking_aux(i + 1, costo_actual + energia[i][j - 1])
                    act.pop()
                
                # Diagonal derecha
                if j + 1 < len(energia[0]):
                    act.append(j + 1)
                    encontrar_seam_backtracking_aux(i + 1, costo_actual + energia[i][j + 1])
                    act.pop()
                
                # Centro
                act.append(j)
                encontrar_seam_backtracking_aux(i + 1, costo_actual + energia[i][j])
                act.pop()

    # Medición de tiempo (perf_counter es el más preciso en Python para esto)
    inicio = time.perf_counter()
    encontrar_seam_backtracking_aux(0, 0)
    fin = time.perf_counter()

    duracion = fin - inicio
    print(f"Backtracking tardo {duracion:.6f} segundos en correr.")
    
    return res