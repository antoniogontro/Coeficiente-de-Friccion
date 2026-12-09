import math
import sympy as sp

# Programa para calcular el coeficiente de fricción y el caudal por método iterativo
op = int(input('1- Obtener coeficiente de fricción\n2- Obtener el caudal\n'))
a = 0.008
b = 0.1

# Funcion de colebrook
def f(x):
    return (1 / math.sqrt(x)) + 2 * math.log10(((e / d) / 3.7) + (2.51 / (re * math.sqrt(x))))

# Función para calcular el coeficiente de friccion
def c_friccion(e,d,re,a,b):
    error = 10
    while error > 0.0001:
        i = (a + b) / 2
        if f(i) == 0:
            break
        elif f(i) * f(a) > 0:
            a = i
        else:
            b = i
        error = abs(f(i))
    return i
if op == 1:
    e = float(input('Introduce la rugosidad de la tubería: '))
    d = float(input('Introduce el diámetro de la tubería: '))
    re = float(input('Introduce Reynols: '))
    print('Coeficiente de fricción = ' + ('%.4f' % c_friccion(e,d,re,a,b)))

if op == 2:
    g = input('Introduce la función en términos de "x": ')
    x = sp.symbols('x')
    g = sp.lambdify(x,g)
    continuar = True
    re = 1000000
    e = float(input('Introduce la rugosidad: '))
    d = float(input('Introduce el diámetro de la tubería: '))
    while continuar:
        cf = c_friccion(e, d, re, a, b)
        re2 = (4 * g(cf) * 1000) / (math.pi * d * 0.001)
        error = abs(re - re2)
        if error > 0.0001:
            re = re2
        else:
            continuar = False
    print('\n')        
    print('Caudal = ' + ('%.4f' % g(cf)))
    print('Número de Reynolds = ' + ('%.4f' % re2))
    print('Coeficiente de fricción = ' + ('%.4f' % cf))
        