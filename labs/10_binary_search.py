# Binary Search - input array must be sorted
arr = list(map(int, input("Enter sorted numbers separated by spaces: ").split()))
target = int(input("Enter the value to search: "))

low, high = 0, len(arr) - 1
position = -1

while low <= high:
    middle = (low + high) // 2
    if arr[middle] == target:
        position = middle
        break
    elif arr[middle] < target:
        low = middle + 1
    else:
        high = middle - 1

if position == -1:
    print("Element not found")
else:
    print("Element found at index:", position)
