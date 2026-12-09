# Coeficiente de fricción (λ) y caudal en tuberías

Script en Python para calcular el **coeficiente de fricción de Darcy-Weisbach (λ)** de un fluido en una tubería a partir de la **ecuación de Colebrook-White**, y para obtener el **caudal** cuando este depende de λ. Ambos cálculos se resuelven con métodos numéricos iterativos.

## Contenido

- [Fundamento teórico](#fundamento-teórico)
- [Requisitos](#requisitos)
- [Uso](#uso)
- [Ejemplos](#ejemplos)
- [Cómo funciona](#cómo-funciona)
- [Limitaciones](#limitaciones)
- [Posibles mejoras](#posibles-mejoras)

## Fundamento teórico

En régimen turbulento, el coeficiente de fricción λ viene dado por la ecuación de Colebrook-White, que es **implícita** (λ aparece a ambos lados y no se puede despejar):

```
1/√λ = -2 · log10( (ε/D)/3.7 + 2.51/(Re · √λ) )
```

donde:

| Símbolo | Significado |
|---------|-------------|
| λ | Coeficiente de fricción (adimensional) |
| ε | Rugosidad absoluta de la tubería |
| D | Diámetro interior de la tubería |
| Re | Número de Reynolds |

Para resolverla, el programa busca la raíz de la función:

```
f(λ) = 1/√λ + 2 · log10( (ε/D)/3.7 + 2.51/(Re · √λ) ) = 0
```

## Requisitos

- Python 3.8 o superior
- [SymPy](https://www.sympy.org/)

```bash
pip install sympy
```

## Uso

```bash
python lambda_v2.py
```

Al ejecutarlo aparece un menú:

```
1- Obtener coeficiente de fricción
2- Obtener el caudal
```

### Opción 1: coeficiente de fricción

Calcula λ conocidos la rugosidad, el diámetro y el número de Reynolds.

Datos que pide el programa:

1. Rugosidad de la tubería (ε)
2. Diámetro de la tubería (D), **en las mismas unidades que ε**, ya que solo interviene el cociente ε/D
3. Número de Reynolds (Re)

Resultado: coeficiente de fricción con 4 decimales.

### Opción 2: caudal

Calcula el caudal cuando este se puede expresar como función de λ (por ejemplo, a partir de la ecuación de energía entre dos puntos de la instalación). Como Re depende del caudal y λ depende de Re, hay que iterar.

Datos que pide el programa:

1. La **función del caudal en términos de `x`**, donde `x` representa λ. Se escribe con sintaxis de SymPy/Python (`sqrt(...)`, `**` para potencias, etc.). Los datos de la instalación (longitud, altura, diámetro, etc.) se sustituyen directamente por sus valores numéricos dentro de la expresión.
2. Rugosidad (ε)
3. Diámetro de la tubería (D)

Resultado: caudal, número de Reynolds y coeficiente de fricción convergidos.

> **Unidades en la opción 2:** el número de Reynolds se calcula como `Re = 4·Q·ρ / (π·D·μ)` con ρ = 1000 kg/m³ y μ = 0,001 Pa·s (agua a unos 20 °C). Por tanto, D debe introducirse **en metros** y el caudal Q resulta en **m³/s**. Para otro fluido hay que modificar esos valores en el código.

## Ejemplos

### Ejemplo 1: coeficiente de fricción

```
1- Obtener coeficiente de fricción
2- Obtener el caudal
1
Introduce la rugosidad de la tubería: 0.00015
Introduce el diámetro de la tubería: 0.05
Introduce Reynols: 100000
Coeficiente de fricción = ...
```

### Ejemplo 2: caudal

Para una tubería de D = 0,05 m y L = 100 m con una altura disponible H = 10 m, y despreciando pérdidas singulares, el caudal es:

```
Q = (π·D²/4) · √( 2·g·H·D / (λ·L) )   →   Q(x) = 0.0019635 · sqrt(0.0981 / x)
```

Entrada del programa:

```
Introduce la función en términos de "x": 0.0019635*sqrt(0.0981/x)
Introduce la rugosidad: 0.00015
Introduce el diámetro de la tubería: 0.05
```

## Cómo funciona

### Coeficiente de fricción: método de bisección

La función `c_friccion(e, d, re, a, b)` aplica el **método de bisección** sobre el intervalo `[a, b] = [0.008, 0.1]`:

1. Toma el punto medio `i = (a + b) / 2`.
2. Si `f(i)` y `f(a)` tienen el mismo signo, la raíz está en `[i, b]`; si no, en `[a, i]`.
3. Repite hasta que `|f(i)| ≤ 0.0001`.

### Caudal: iteración de punto fijo

1. Se parte de un Reynolds inicial `Re = 10⁶`.
2. Se calcula λ con bisección para ese Re.
3. Se evalúa el caudal `Q = g(λ)` y con él un nuevo Reynolds `Re₂`.
4. Se repite hasta que `|Re - Re₂| ≤ 0.0001`.

## Limitaciones

- La ecuación de Colebrook-White solo es válida en **régimen turbulento** (Re > ~4000). No sirve para flujo laminar (donde λ = 64/Re).
- La bisección solo busca λ en el intervalo `[0.008, 0.1]`, que cubre la mayoría de casos prácticos. Fuera de él el resultado no será válido.
- Las propiedades del fluido en la opción 2 están fijadas para agua a ~20 °C.
- No se validan las entradas: valores no numéricos o negativos provocarán errores.
- Se admite cualquier expresión en la opción 2 y esta se evalúa con SymPy, así que el programa debe usarse solo con entradas propias de confianza.

## Posibles mejoras

- Pasar `e`, `d` y `re` como argumentos a la función `f` en lugar de usar variables globales.
- Permitir elegir el fluido (densidad y viscosidad) en lugar de fijar agua.
- Validar las entradas del usuario y gestionar errores.
- Añadir pérdidas singulares (codos, válvulas...) al cálculo del caudal.
- Comparar con la aproximación explícita de Swamee-Jain y con el diagrama de Moody.
- Generar el diagrama de Moody con `matplotlib`.

## Autor

*Añade aquí tu nombre y enlace a tu perfil de GitHub.*

## Licencia

*Añade aquí la licencia que prefieras (por ejemplo, MIT).*
