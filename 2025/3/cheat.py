def best12(s):
    k = 12
    n = len(s)
    result = []
    start = 0

    for remaining in range(k):
        end = n - (k - remaining)
        window = s[start:end+1]
        max_digit = max(window)
        idx = s.index(max_digit, start, end+1)
        result.append(max_digit)
        start = idx + 1

    return int("".join(result))


total = 0
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if line:
            total += best12(line)

print(total)
