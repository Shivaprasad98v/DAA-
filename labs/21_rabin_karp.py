# Rabin-Karp String Matching using a rolling hash
text = input("Enter the text: ")
pattern = input("Enter the pattern: ")

BASE = 256
MOD = 1_000_000_007
n, m = len(text), len(pattern)
positions = []

if m == 0:
    positions = list(range(n + 1))
elif m <= n:
    highest_power = pow(BASE, m - 1, MOD)
    pattern_hash = 0
    window_hash = 0

    for i in range(m):
        pattern_hash = (pattern_hash * BASE + ord(pattern[i])) % MOD
        window_hash = (window_hash * BASE + ord(text[i])) % MOD

    for i in range(n - m + 1):
        # Verify characters after a hash match to avoid collision errors.
        if pattern_hash == window_hash and text[i:i + m] == pattern:
            positions.append(i)

        if i < n - m:
            window_hash = (
                (window_hash - ord(text[i]) * highest_power) * BASE
                + ord(text[i + m])
            ) % MOD

if positions:
    print("Pattern found at indices:", positions)
else:
    print("Pattern not found")
