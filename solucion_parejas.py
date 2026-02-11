import random
import math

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
    distancia = math.sqrt((x1-x2)**2+(y1-y2)**2)
    return distancia

# Algoritmo que encuentra la pareja más cercana de puntos. (devuelve la pareja y su distancia)
def algoritmoPareja(listaPuntos):
    numeroPuntos = len(listaPuntos)
    mejorDistancia = math.inf
    mejorPareja = ()
    for i in range(numeroPuntos):
        for j in range(numeroPuntos-i-1):
            distancia = pitagoras(listaPuntos[i], listaPuntos[j+i+1])
            if mejorDistancia > distancia:
                mejorDistancia = distancia
                mejorPareja = (listaPuntos[i], listaPuntos[j+i+1])
    return mejorDistancia, mejorPareja
    
def dibujarPlano(x, y):
    pass
    
def agregarPuntosPlano(plano):
    pass

def generarGraficaTiempo():
    pass

