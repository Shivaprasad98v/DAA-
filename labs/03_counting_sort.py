# Counting Sort (supports negative and positive integers)
arr = list(map(int, input("Enter integers separated by spaces: ").split()))

if not arr:
    print("Sorted array: []")
else:
    minimum, maximum = min(arr), max(arr)
    count = [0] * (maximum - minimum + 1)

    for number in arr:
        count[number - minimum] += 1

    result = []
    for i, frequency in enumerate(count):
        result.extend([i + minimum] * frequency)

    print("Sorted array:", result)
