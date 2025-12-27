def factorial(n):
    if n == 1 or n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

def add(n):
    if n == 0:
        return 0
    return n + add(n-1)

print(add(5))

def print_n(n):
    if n == 0:
        return 1
    print_n(n-1)
    print(n)

print_n(10)