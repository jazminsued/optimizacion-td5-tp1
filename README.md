# Seam Carving: fuerza bruta, backtracking y programación dinámica

Trabajo práctico de **Tecnología Digital V: Diseño de Algoritmos** (Licenciatura en Tecnología Digital, UTDT, 2026).
Trabajo grupal, hecho junto con [@ClaraSpr](https://github.com/ClaraSpr).

## Qué hace

Implementa *seam carving*, una técnica para achicar imágenes sin deformar su contenido: en cada paso
se busca el "seam" (un camino vertical de píxeles) de menor energía y se elimina.

El problema de encontrar el seam óptimo se resuelve con tres enfoques, para comparar sus tiempos:

- **Fuerza bruta**: prueba todos los caminos posibles.
- **Backtracking**: poda los caminos que ya no pueden mejorar la mejor solución encontrada.
- **Programación dinámica**: resuelve el problema en tiempo polinomial reutilizando subproblemas.

Hay una implementación en **C++** y otra en **Python**, y se comparan sobre matrices de energía
de distintos tamaños (`source/input/numericos`) y sobre imágenes reales (`source/input/imagenes`).

## Cómo correrlo

```bash
make          # compila el ejecutable "seam" (C++17)
./seam ...    # ver source/main.cpp para los argumentos
```

## Estructura

| Carpeta | Contenido |
|---|---|
| `source/` | Algoritmos en C++ (`.cpp`/`.h`) y en Python (`.py`) |
| `source/input/` | Matrices de energía de prueba e imágenes de entrada |
| `source/output/` | Resultados numéricos e imágenes reducidas (la cantidad de seams eliminados va en el nombre) |

**Tecnologías:** C++17, Python, Make, [stb_image](https://github.com/nothings/stb).
