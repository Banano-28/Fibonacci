def fibonacci_iterativo(n):
    secuencia = [0, 1]
    for i in range(2, n):
        secuencia.append(secuencia[i - 1] + secuencia[i - 2])
    return secuencia[:n]

# Ejemplo de uso
n = int(input("¿Cuántos números de Fibonacci quieres generar? "))
print(f"Secuencia (iterativa): {fibonacci_iterativo(n)}")
