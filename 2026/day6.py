from pathlib import Path
from collections import defaultdict
from collections import deque
with open(Path(__file__).parent / "inputs" / "day6.txt") as file:
    graph = defaultdict(list)
    for line in file:
        line = line.strip().replace('-', ',').split(',')
        for i in line[1:]:
            graph[line[0]].append(i)
            graph[i].append(line[0])
        #print(graph)

def BFS(graph, s):
    '''
    Breadth First Search where the neighbors come from pressing buttons

    '''
    Q = deque([s])
    dist = {s:0}
    while Q:
        vertex = Q.popleft()
        for i in graph[vertex]:
            if i not in dist:
                Q.append((i))
                dist[i] = dist[vertex] + 1
    sorted_dict = sorted(dist.items(), key = lambda x:-x[1])
    return sorted_dict[0]


print(BFS(graph, '840'))

best_node = None
best_far = float('inf')
for i in graph:
    big = BFS(graph, i)
    if big[1] < best_far:
        best_far = big[1]
        best_node = i

print(best_far)
print(best_node)