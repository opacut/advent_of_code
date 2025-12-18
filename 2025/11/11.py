from collections import defaultdict
import pdb

def count_paths(node):
    if node == "out":
        return 1
    return sum(count_paths(child) for child in graph[node])

graph = defaultdict(list)

with open("input.txt") as f:
    for line in f:
        line = line.strip()
        if not line or ":" not in line:
            continue
        name, rest = line.split(":",1)
        targets = rest.strip().split()
        for t in targets:
            graph[name].append(t)

#graph["out"]

print(count_paths("you"))
