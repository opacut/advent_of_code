from collections import defaultdict
from functools import lru_cache

graph = defaultdict(list)

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, sep, rest = line.partition(":")
        if not sep:
            continue
        for t in rest.strip().split():
            graph[name].append(t)

graph["out"]  # ensure sink exists


@lru_cache(None)
def count_paths(node, seen_dac, seen_fft):
    if node == "dac":
        seen_dac = True
    if node == "fft":
        seen_fft = True

    if node == "out":
        return 1 if (seen_dac and seen_fft) else 0

    return sum(
        count_paths(child, seen_dac, seen_fft)
        for child in graph[node]
    )


answer = count_paths("svr", False, False)
print(answer)
