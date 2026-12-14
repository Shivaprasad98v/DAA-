# Longest Common Subsequence using Dynamic Programming
a = input("Enter first string: ")
b = input("Enter second string: ")

m, n = len(a), len(b)
dp = [[0] * (n + 1) for _ in range(m + 1)]

for i in range(1, m + 1):
    for j in range(1, n + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

# Reconstruct one longest common subsequence.
i, j = m, n
sequence = []
while i > 0 and j > 0:
    if a[i - 1] == b[j - 1]:
        sequence.append(a[i - 1])
        i -= 1
        j -= 1
    elif dp[i - 1][j] >= dp[i][j - 1]:
        i -= 1
    else:
        j -= 1

sequence.reverse()
print("LCS length:", dp[m][n])
print("LCS:", "".join(sequence))
