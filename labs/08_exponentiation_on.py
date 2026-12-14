# Exponentiation in O(N) time
# Calculates base raised to a non-negative integer exponent.
base = float(input("Enter base: "))
exponent = int(input("Enter non-negative exponent: "))

if exponent < 0:
    print("Please enter a non-negative exponent.")
else:
    result = 1
    for _ in range(exponent):
        result *= base
    print("Result:", result)
