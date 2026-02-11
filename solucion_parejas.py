import random
import math
import matplotlib.pyplot as plt
import time

# Función para generar n puntos. (devuelve la lista de puntos con coordenadas (x,y))
def generarPuntos(numeroPuntos):
    puntos = []
    for i in range(numeroPuntos):
        x = random.uniform(-100, 100)
        y = random.uniform(-100, 100)
        pareja = (x,y)
        puntos.append(pareja)
    return puntos

# Función de pitagoras para encontrar la distancia entre dos puntos. (retorna la distancia)
def pitagoras(puntoA, puntoB):
    x1, y1 = puntoA
    x2, y2 = puntoB
    dx = x1-x2
    dy = y1-y2
    return dx*dx + dy*dy

# Algoritmo que encuentra la pareja más cercana de puntos. (devuelve la pareja y su distancia)
def algoritmoPareja(listaPuntos):
    numeroPuntos = len(listaPuntos)
    mejorDistanciaCuadrada = math.inf
    mejorPareja = ()
    for i in range(numeroPuntos):
        for j in range(numeroPuntos-i-1):
            distanciaCuadrada = pitagoras(listaPuntos[i], listaPuntos[j+i+1])
            if mejorDistanciaCuadrada > distanciaCuadrada:
                mejorDistanciaCuadrada = distanciaCuadrada
                mejorPareja = (listaPuntos[i], listaPuntos[j+i+1])
    mejorDistancia = math.sqrt(mejorDistanciaCuadrada)
    return mejorDistancia, mejorPareja
    
# Función que dibuja un plano en donde recibe x (ancho de x), y (ancho de y), parejas (lista de parejas de puntos dentro del plano).
def dibujarPlano(x, y, parejas):
    fig, ax = plt.subplots()
    ax.set_xlim(-x, x)
    ax.set_ylim(-y, y)
    ax.axhline(0)
    ax.axvline(0)
    ax.set_aspect('equal', adjustable='box')
    ax.grid(True)
    
    for A, B in parejas:
        x1, y1 = A
        x2, y2 = B
        ax.plot([x1, x2], [y1, y2])
        ax.scatter([x1, x2], [y1, y2])
    plt.show()
    
# Función que dibuja el plano con el número de puntos y la mejor pareja (unicamente para ejemplos)
def dibujarPlanoConPareja(x, y, puntos, mejorPareja):
    fig, ax = plt.subplots()
    ax.set_xlim(-x, x)
    ax.set_ylim(-y, y)
    ax.axhline(0)
    ax.axvline(0)
    ax.set_aspect('equal', adjustable='box')
    ax.grid(True)

    xs = [p[0] for p in puntos]
    ys = [p[1] for p in puntos]
    ax.scatter(xs, ys, s=10, alpha=0.6)

    A, B = mejorPareja
    x1, y1 = A
    x2, y2 = B
    ax.scatter([x1, x2], [y1, y2], s=60, color="red", zorder=3)
    ax.plot([x1, x2], [y1, y2], color="red", linewidth=2, zorder=3)

    plt.show()


# Función que genera grafica de número de puntos vs tiempo que se tardo en encontrar la pareja más cercana.
def generarGraficaTiempo(ns, tiempos):
    plt.figure()
    plt.plot(ns, tiempos, marker="o")
    plt.xlabel("Número de puntos (n)")
    plt.ylabel("Tiempo del algoritmo (s)")
    plt.title("n vs tiempo para encontrar la pareja más cercana")
    plt.grid(True)
    plt.show()
   
# Funcionamiento principal 
def main():
    parejas_minimas = []
    ns_medidos = []
    tiempos = []

    puntos_ultimo = None
    mejorPareja_ultimo = None
    mejorDistancia_ultimo = None

    ns = [3] + list(range(100, 10001, 100))

    for n in ns:
        puntos = generarPuntos(n)

        t0 = time.perf_counter()
        mejorDistancia, mejorPareja = algoritmoPareja(puntos)
        t1 = time.perf_counter()

        dt = t1 - t0

        parejas_minimas.append(mejorPareja)
        ns_medidos.append(n)
        tiempos.append(dt)

        if n == 10000:
            puntos_ultimo = puntos
            mejorPareja_ultimo = mejorPareja
            mejorDistancia_ultimo = mejorDistancia

        print(f"n={n} | pareja={mejorPareja} | distancia={mejorDistancia:.6f} | tiempo={dt:.6f}s")

    dibujarPlano(100, 100, parejas_minimas)
    generarGraficaTiempo(ns_medidos, tiempos)

    if puntos_ultimo is not None and mejorPareja_ultimo is not None:
        print(f"\nIteración n=10000 -> Mejor distancia: {mejorDistancia_ultimo:.6f} | Mejor pareja: {mejorPareja_ultimo}")
        dibujarPlanoConPareja(100, 100, puntos_ultimo, mejorPareja_ultimo)



if __name__ == "__main__":
    main()

