# Fractional Knapsack using Greedy Approach
n = int(input("Enter number of items: "))
items = []

for i in range(n):
    weight, value = map(float, input(
        f"Enter weight and value of item {i + 1}: ").split())
    if weight <= 0:
        raise ValueError("Weight must be positive.")
    items.append((value / weight, weight, value))

capacity = float(input("Enter knapsack capacity: "))
if capacity < 0:
    print("Capacity cannot be negative.")
else:
    items.sort(reverse=True)
    total_value = 0.0

    for ratio, weight, value in items:
        if capacity == 0:
            break
        taken_weight = min(weight, capacity)
        total_value += taken_weight * ratio
        capacity -= taken_weight

    print("Maximum value:", total_value)
