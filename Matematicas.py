import math


def area_circulo(radio: float) -> float:
    """Devuelve el área de un círculo dado su radio (pi * r^2)."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * (radio ** 2)


def perimetro_circulo(radio: float) -> float:
    """Devuelve el perímetro (circunferencia) de un círculo dado su radio (2 * pi * r)."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n: int) -> bool:
    """Devuelve True si n es un número primo, False en caso contrario."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limite = math.isqrt(n)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False
    return True


def factorial(n: int) -> int:
    """Devuelve el factorial de un entero no negativo n."""
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado