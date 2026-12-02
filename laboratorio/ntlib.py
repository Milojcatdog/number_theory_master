"""Pequeña biblioteca de funciones de teoría de números (solo biblioteca estándar).

Los laboratorios la importan. Léela: cada función es un algoritmo del curso.
"""
import sys
from math import gcd, isqrt

# La consola de Windows puede usar cp1252; forzamos UTF-8 para imprimir ≡, ≈, tildes, etc.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass


def egcd(a, b):
    """Euclides extendido: devuelve (d, x, y) con a*x + b*y = d = gcd(a, b), d >= 0."""
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, a, b = a // b, b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    if a < 0:
        a, x0, y0 = -a, -x0, -y0
    return a, x0, y0


def inverso(a, n):
    """Inverso de a módulo n (lanza ValueError si no existe)."""
    d, x, _ = egcd(a, n)
    if d != 1:
        raise ValueError(f"{a} no es invertible módulo {n}")
    return x % n


def criba(n):
    """Lista de primos <= n (criba de Eratóstenes)."""
    if n < 2:
        return []
    es = bytearray([1]) * (n + 1)
    es[0] = es[1] = 0
    for p in range(2, isqrt(n) + 1):
        if es[p]:
            es[p * p :: p] = bytearray(len(range(p * p, n + 1, p)))
    return [i for i, v in enumerate(es) if v]


def factorizar(n):
    """Factorización por división de prueba: dict {primo: exponente}."""
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def es_primo(n):
    if n < 2:
        return False
    return factorizar(n) == {n: 1}


def phi(n):
    r = n
    for p in factorizar(n):
        r -= r // p
    return r


def crt(restos, modulos):
    """Teorema Chino del Resto para módulos coprimos dos a dos: (x, M)."""
    x, M = 0, 1
    for r, m in zip(restos, modulos):
        d, s, _ = egcd(M, m)
        if d != 1:
            raise ValueError("módulos no coprimos")
        x = (x + (r - x) * s * M) % (M * m)
        M *= m
    return x, M


def orden(a, n):
    """Orden multiplicativo de a módulo n (requiere gcd(a, n) = 1)."""
    if gcd(a, n) != 1:
        raise ValueError("a y n no son coprimos")
    k, x = 1, a % n
    while x != 1 % n:
        x = x * a % n
        k += 1
    return k


def raiz_primitiva(p):
    """Menor raíz primitiva módulo un primo p."""
    if p == 2:
        return 1
    qs = list(factorizar(p - 1))
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in qs):
            return g
    raise ValueError("sin raíz primitiva")


def legendre(a, p):
    """Símbolo de Legendre por el criterio de Euler (p primo impar)."""
    t = pow(a, (p - 1) // 2, p)
    return -1 if t == p - 1 else t


def jacobi(a, n):
    """Símbolo de Jacobi (n impar positivo) usando reciprocidad."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("n debe ser impar positivo")
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0
