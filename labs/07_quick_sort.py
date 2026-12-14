# Quick Sort using Divide and Conquer
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    smaller = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]

    return quick_sort(smaller) + equal + quick_sort(greater)

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Sorted array:", quick_sort(numbers))
