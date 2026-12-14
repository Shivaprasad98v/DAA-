# Fast Exponentiation in O(log N) time
# Exponentiation by squaring.
base = float(input("Enter base: "))
exponent = int(input("Enter non-negative exponent: "))

if exponent < 0:
    print("Please enter a non-negative exponent.")
else:
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result *= base
        base *= base
        exponent //= 2
    print("Result:", result)
