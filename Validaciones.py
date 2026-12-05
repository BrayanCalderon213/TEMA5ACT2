import re


def puede_votar(edad: int) -> bool:
    """Devuelve True si la edad es mayor o igual a 18, False en caso contrario."""
    return edad >= 18


def es_palindromo(texto: str) -> bool:
    """Devuelve True si el texto es palíndromo (ignorando espacios y mayúsculas)."""
    limpio = "".join(texto.split()).lower()
    return limpio == limpio[::-1]


def es_email_valido(email: str) -> bool:
    """Devuelve True si el email tiene un formato básico válido."""
    patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.match(patron, email.strip()))