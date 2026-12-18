from pathlib import Path
import re
with open(Path(__file__).parent / "inputs" / "day5.txt") as file:
    output = []
    for line in file:
        matches = re.findall(r"\[([^\]]+)\]", line)
    output.extend(matches)
    print(output)


def press(A, button):
    if button == 'oct':
        return int(str(A), base = 8)
    if button == 'bksp':
        if len(A) > 1:
            return A[:-1]
        else:
            return 0
    if button.startswith('*'):
        return int(A) * int(button[1:])
    if button.startswith('/'):
        return int(A) // int(button[1:])
    if '->' in button:
        str(A).replace(button[0], button[-1])
    if A == 0:
        return int(button)
    return int(str(A)) + button

# def press(value, button):
#     if button == "oct":
#         return int(oct(value)[2:])
#     if button == "bksp":
#         return value // 10
#     if button.startswith("*"):
#         return value * int(button[1:])
#     if button.startswith("/"):
#         return value // int(button[1:])
#     if "->" in button:
#         old, new = button.split("->")
#         return int(str(value).replace(old, new))
#     # plain number: append its digits, or replace a 0
#     if value == 0:
#         return int(button)
#     return int(str(value) + button)

from collections import deque




def BFS_with_level(buttons):
    '''
    Breadth First Search where the neighbors come from pressing buttons

    '''
    Q = deque([0])
    E = {0}
    while Q:
        vertex = Q.popleft()
        for button in buttons:
            i = press(vertex, button)
            if i not in E:
                if len(str(i)) > 4:
                    continue
                Q.append((i))
                E.add(i)
    return E 


E = BFS_with_level(output)
print(E)
print(max(E), len(E))
print(sum(E))