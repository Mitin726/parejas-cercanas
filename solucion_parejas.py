import random
import math

def generarPuntos(numeroPuntos):
    puntos = []
    for i in range(numeroPuntos):
        x = random.uniform(-100, 100)
        y = random.uniform(-100, 100)
        pareja = (x,y)
        puntos.append(pareja)
    return puntos

def pitagoras(puntoA, puntoB):
    x1, y1 = puntoA
    x2, y2 = puntoB
    distancia = math.sqrt((x1-x2)**2+(y1-y2)**2)
    return distancia

# Algoritmo Principal
def algoritmoPareja():
    pass
    
def dibujarPlano(x, y):
    pass
    
def agregarPuntosPlano(plano):
    pass

def generarGraficaTiempo():
    pass

