from PIL import Image
import math

class Imagen:
    def __init__(self, ruta=None):
        self._ancho = 0
        self._alto = 0
        self._pixeles = []
        
        if ruta:
            self.cargar(ruta)

    def cargar(self, ruta):
        try:
            # Abrimos la imagen y forzamos el modo RGB (3 canales)
            img = Image.open(ruta).convert('RGB')
        except Exception as e:
            raise RuntimeError(f"No se pudo cargar la imagen: {ruta}") from e
        
        self._ancho, self._alto = img.size
        self._pixeles = []
        
        # Obtenemos los píxeles de forma lineal
        datos = list(img.getdata())
        
        # Construimos nuestra matriz 3D (lista de listas de listas)
        # Equivalente a: vector<vector<vector<unsigned char>>>
        for f in range(self._alto):
            fila = []
            for c in range(self._ancho):
                idx = f * self._ancho + c
                # Guardamos cada píxel como una lista [R, G, B] para poder mutarlo
                fila.append(list(datos[idx]))
            self._pixeles.append(fila)

    def guardar(self, ruta):
        if self.esta_vacia():
            raise RuntimeError("La imagen está vacía.")
        
        # Creamos una imagen vacía en PIL
        img = Image.new('RGB', (self._ancho, self._alto))
        datos = []
        
        # Aplanamos nuestra matriz de píxeles a una lista 1D de tuplas
        for f in range(self._alto):
            for c in range(self._ancho):
                # PIL requiere que los píxeles sean tuplas (R, G, B)
                datos.append(tuple(self._pixeles[f][c]))
        
        img.putdata(datos)
        
        try:
            # PIL detecta automáticamente el formato por la extensión (png, jpg, bmp)
            img.save(ruta)
        except Exception as e:
            raise RuntimeError(f"No se pudo guardar la imagen en: {ruta}. Verifica el formato.") from e

    def ancho(self):
        return self._ancho

    def alto(self):
        return self._alto

    def esta_vacia(self):
        return self._ancho == 0 or self._alto == 0

    def calcular_energia_pixel(self, fila, col):
        # Función anidada equivalente al lambda de C++
        def pixel(f, c):
            f = max(0, min(self._alto - 1, f))
            c = max(0, min(self._ancho - 1, c))
            return self._pixeles[f][c]

        energia = 0.0
        
        # Pre-calculamos los píxeles vecinos para no llamar a la función tantas veces
        p_der = pixel(fila, col + 1)
        p_izq = pixel(fila, col - 1)
        p_aba = pixel(fila + 1, col)
        p_arr = pixel(fila - 1, col)

        for canal in range(3):
            dx = float(p_der[canal]) - float(p_izq[canal])
            dy = float(p_aba[canal]) - float(p_arr[canal])
            energia += dx * dx + dy * dy
            
        return math.sqrt(energia)

    def obtener_matriz_energia(self):
        energia = []
        for f in range(self._alto):
            fila_energia = []
            for c in range(self._ancho):
                fila_energia.append(self.calcular_energia_pixel(f, c))
            energia.append(fila_energia)
        return energia

    def eliminar_seam(self, seam):
        if len(seam) != self._alto:
            raise RuntimeError("El seam debe tener exactamente una entrada por fila.")
        
        # Borramos el píxel correspondiente en cada fila
        for f in range(self._alto):
            col = seam[f]
            # Usamos pop() que es el equivalente a erase() iterador
            self._pixeles[f].pop(col)
            
        self._ancho -= 1