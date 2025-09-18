def fibonacci_recursivo(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        secuencia = fibonacci_recursivo(n - 1)
        secuencia.append(secuencia[-1] + secuencia[-2])
        return secuencia

# Ejemplo de uso
n = int(input("¿Cuántos números de Fibonacci quieres generar? "))
print(f"Secuencia (recursiva): {fibonacci_recursivo(n)}")