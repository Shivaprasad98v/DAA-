# Linear Search
arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
target = int(input("Enter the value to search: "))

position = -1
for i in range(len(arr)):
    if arr[i] == target:
        position = i
        break

if position == -1:
    print("Element not found")
else:
    print("Element found at index:", position)
