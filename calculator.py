"""All calculates."""

# Minus-Rechnen
def subtract(a, b):
    return a - b


# Plus-Rechnen
def add(a, b):
    return a + b


# Division-Rechnen
def divide(a, b):
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a / b 


# Multiplikation-Rechnen
def multiply(a, b):
    return a * b


# Ganzzahlige-Division
def floor_divide(a, b):
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a // b


# Rest-Rechner
def modulo(a, b):
    if b == 0:
        raise ValueError("Eine Division durch 0 ist nicht möglich!")
    else:
        return a % b


# Potenzierung-Rechnen(Exponenten-Rechnung)
def power(a, b):
    return a ** b


def percent(a, b):
    pass


def absolut(a):
    pass

# Gerade Zahl, sonst ungerade(return False)
def is_even():
    pass


def factorial(a):
    pass
