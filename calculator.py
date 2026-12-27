"""All calculations."""


# Minus-Rechnen
def subtract(a, b):
    """Subtraction of a and b."""
    return a - b


# Plus-Rechnen
def add(a, b):
    """Addition of a and b."""
    return a + b


# Division-Rechnen
def divide(a, b):
    """Division of a and b, b can't be zero."""
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a / b 


# Multiplikation-Rechnen
def multiply(a, b):
    """Multiplication of a and b."""
    return a * b


# Ganzzahlige-Division
def floor_divide(a, b):
    """Floor divison of a and b and b can't be zero."""
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a // b


# Rest-Rechner
def modulo(a, b):
    """Remainder of a and b, b can't be zero."""
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a % b


# Potenzierung-Rechnen(Exponenten-Rechnung)
def power(a, b):
    """Power of a and b, a is the base and b ist exponent."""
    if a == 0 and b < 0:
        raise ValueError("0 darf keine negative Hochzahl haben!")
    return a ** b


# Prozentrechner
def percent(value, percentage):
    """Percentage of an input value."""
    one_percent = value / 100
    result = one_percent * percentage
    return result


# Betragsfunktion
def absolut(a):
    """	Turns a negative number into a positive number."""
    if a < 0:
        a = a * (-1)
        return a
    else:
        return a
        

# Gerade Zahl, sonst ungerade(return False)
def is_even(a):
    """Checks if a is even, returns True or False."""
    if a % 1 != 0:
        raise ValueError("Sie können nur ganze Zahlen eingeben!")
    return a % 2 == 0

# Fakultät
def factorial(n):
    """Factorial of n."""
    if n < 0:
        raise ValueError("Geben sie bitte eine Zahl größer oder gleich 0 ein!")
    else:
        result = 1
        for i in range(n, 0, -1):
            result = result * i
    return result


# Größter Gemeinsamer-Teiler
def gcd(a, b):
    """Greatest common divisor of a and b."""
    while b != 0:
        result = a % b
        a = b
        b = result
    return a


# Kleinster gemeinsames Vielfaches
def lcm(a, b):
    """Least common multiple of a and b, a and b can't both be zero."""
    if a == 0 and b == 0:
        raise ValueError("Das kgV von 0 und 0 gibt es nicht!")
    
    divisor = gcd(a, b)

    kgV = (a * b) // divisor
    return kgV


# Primzahlen Rechner
def is_prime(n):
    """Checks if n is prime or not."""
    if n < 2 or n % 1 != 0:
        return False

    for i in range(2, int(n)):
        if n % i == 0:
            return False

    return True
