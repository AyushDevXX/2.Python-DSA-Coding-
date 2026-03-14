class edge:

    def __init__(self, source, dest, weight):
        self.source = source
        self.dest = dest
        self.weight = weight


graph = []
nodes = 7

for i in range(nodes):
    graph.append([])

graph[0].append(edge(0, 1, 1))
graph[0].append(edge(0, 2, 1))

graph[1].append(edge(1, 0, 1))
graph[1].append(edge(1, 3, 1))

graph[2].append(edge(2, 0, 1))
graph[2].append(edge(2, 4, 1))

graph[3].append(edge(3, 1, 1))
graph[3].append(edge(3, 4, 1))
graph[3].append(edge(3, 5, 1))

graph[4].append(edge(4, 2, 1))
graph[4].append(edge(4, 3, 1))
graph[4].append(edge(4, 5, 1))

graph[5].append(edge(5, 3, 1))
graph[5].append(edge(5, 4, 1))
graph[5].append(edge(5, 6, 1))

graph[6].append(edge(6, 5, 1))


# ✅ Variation 1: Nested for-loop (explicit)
# for i in range(len(graph)):
#     print(f"{i} :", end = " ")
#     for j in range(len(graph[i])):
#         print(graph[i][j].dest, end = " ")
#     print()

# ✅ Variation 2: List comprehension inside f-string
# for i in range(len(graph)):
#     print(f"{i} : {[ e.dest for e in graph[i] ]}")


# ✅ Variation 3: Same logic as #2 but with index-based loop
# for i in range(len(graph)):
#     print(f"{i} : {[ graph[i][j].dest for j in range(len(graph[i])) ]}")

# ✅ Variation 4: Pythonic using enumerate()
for i, edges in enumerate(graph):
    print(f"{i} : {[e.dest for e in edges]}")



