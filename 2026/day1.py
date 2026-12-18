from pathlib import Path
from collections import Counter
with open(Path(__file__).parent / "inputs" / "day1.txt") as file:
    lines = [int(char) for char in file.read().split()]
    explored = Counter()
    for i in lines:
        explored[i] += 1
        sorted_e = sorted(explored.items(), key=lambda x: x[1])
    print(sorted_e[:3])

print(512*283*718)

