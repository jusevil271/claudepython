import math

def resolver_ecuacion_segundo_grado(a, b, c):
    if a == 0:
        print("No es una ecuacion de segundo grado (el coeficiente 'a' no puede ser 0).")
        return

    discriminante = b**2 - 4*a*c

    if discriminante > 0:
        x1 = (-b + math.sqrt(discriminante)) / (2*a)
        x2 = (-b - math.sqrt(discriminante)) / (2*a)
        print("La ecuacion tiene dos soluciones reales:")
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")

    elif discriminante == 0:
        x = -b / (2*a)
        print("La ecuacion tiene una unica solucion real:")
        print(f"x = {x}")

    else:
        parte_real = -b / (2*a)
        parte_imaginaria = math.sqrt(-discriminante) / (2*a)
        print("La ecuacion no tiene soluciones reales.")
        print(f"Soluciones complejas: {parte_real} + {parte_imaginaria}i y {parte_real} - {parte_imaginaria}i")


if __name__ == "__main__":
    print("Resolver ecuacion ax^2 + bx + c = 0")
    a = float(input("Ingrese el valor de a: "))
    b = float(input("Ingrese el valor de b: "))
    c = float(input("Ingrese el valor de c: "))

    resolver_ecuacion_segundo_grado(a, b, c)
