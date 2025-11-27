from math import isqrt


def is_prime(n: int) -> bool:
    """Return True if n is prime."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    limit = isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True


def primeiros_primos(qtd: int) -> list[int]:
    """Generate the first `qtd` prime numbers."""
    primos: list[int] = []
    numero = 2
    while len(primos) < qtd:
        if is_prime(numero):
            primos.append(numero)
        numero += 1
    return primos


if __name__ == "__main__":
    primeiros_20 = primeiros_primos(20)
    print(primeiros_20)

    gemeos = [
        (a, b) for a, b in zip(primeiros_20, primeiros_20[1:]) if b - a == 2
    ]
    print("Primos gemeos encontrados:", gemeos)
