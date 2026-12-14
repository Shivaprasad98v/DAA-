# Karatsuba Large Integer Multiplication
def karatsuba(x, y):
    sign = -1 if (x < 0) != (y < 0) else 1
    x, y = abs(x), abs(y)

    if x < 10 or y < 10:
        return sign * x * y

    n = max(len(str(x)), len(str(y)))
    half = n // 2
    power = 10 ** half

    a, b = divmod(x, power)
    c, d = divmod(y, power)

    z0 = karatsuba(b, d)
    z2 = karatsuba(a, c)
    z1 = karatsuba(a + b, c + d) - z2 - z0

    return sign * (z2 * (10 ** (2 * half)) + z1 * power + z0)

x = int(input("Enter first integer: "))
y = int(input("Enter second integer: "))
print("Product:", karatsuba(x, y))
