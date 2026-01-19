#Gael Andre Hueytlelt Villalobos
import math
from profile import main

import matplotlib.pyplot as plt
import numpy as np


def rango():
    a = float(input("Ingresa el valor de a: "))
    print(f"[{a},?]")
    b = float(input("Ingresa el valor de b: "))
    print(f"[{a},{b}]")
    rango_ba = b - a
    print(f"b - a = {rango_ba}")
    return rango_ba, a, b


def res_tr():
    respr = float(input("Ingresa el valor de resolucion De Problema: "))
    return respr

def dar_puntostr(x_rango, y_respr):
    ran_res = (x_rango/y_respr)
    if ran_res % 2 != 0:
        ran_res = math.ceil(ran_res)
    puntostr = ran_res + 1
    print(f"Puntos Problema = {puntostr}")
    return puntostr

def dar_bits(x_puntostr):
    bits = math.log2(int(x_puntostr))
    if bits % 2 != 0:
        bits = math.ceil(bits)
    print("Bits = ", bits)
    return int(bits)

def dar_puntos_sis(x_bits):
    puntos_sis = math.pow(2,x_bits)
    print(f"Puntos Sistema = {puntos_sis}")
    return int(puntos_sis)

def dar_res_sis(x_rango, y_puntsis):
    res_sis = (x_rango/(y_puntsis - 1))
    print(f"Res Sistema = {res_sis}")
    return res_sis


def calculoresbits(x_rango, y_restr):
    bits = dar_bits(dar_puntostr(x_rango, y_restr))
    res_sis = dar_res_sis(x_rango, dar_puntos_sis(bits))

    print(f"Res Sistema = {res_sis}")
    print(f"Bits = {bits}")

    return bits, res_sis



def indices(x_a, y_resis, z_puntsis):
    print("Índice (i)  |  Valor de x")
    print("-" * 10)

    for i in range(z_puntsis):
        x_i = x_a + (i * y_resis)
        print(f"Punto {i:2}    |  x = {x_i:.4f}")


def graficar(x_a_rango,x_b_rango, y_puntosis, z_resis):

    x_puntos = [
        x_a_rango + i * z_resis for i in range(y_puntosis)
    ]
    y_puntos = [
        x * (np.cos(7 * x) + np.sin(3 * x)) for x in x_puntos #cambiar funcion dependiendo cual sea
    ]

    x_curva = np.linspace(x_a_rango, x_b_rango, 500)
    y_curva = x_curva * (np.cos(7 * x_curva) + np.sin(3 * x_curva)) #cambiar funcion dependiendo cual sea pt2

    #Crear la gráfica
    plt.figure(figsize=(10, 6))
    plt.plot(x_curva, y_curva, label='Función Continua', color='blue', alpha=0.3)
    plt.scatter(x_puntos, y_puntos, color='red', label='Puntos de Muestreo (4 bits)')

    #Configuración de etiquetas
    plt.title(f'Muestreo de $f(x)$ con {y_puntosis} puntos')
    plt.xlabel('Valor de x')
    plt.ylabel('f(x)')
    plt.grid(True)
    plt.legend()
    plt.savefig('grafica_cuantizacion.png')


def principal():
    print("_" * 50)
    rango_ba, a, b = rango()
    restr = res_tr()
    puntos_problema = dar_puntostr(rango_ba, restr)
    bits, resolucion_sistema = calculoresbits(rango_ba, restr)
    puntos_sistema = dar_puntos_sis(bits)
    indices(a, resolucion_sistema, puntos_sistema)

    graficar(a, b, puntos_sistema, resolucion_sistema)


if __name__ == '__main__':
    principal()