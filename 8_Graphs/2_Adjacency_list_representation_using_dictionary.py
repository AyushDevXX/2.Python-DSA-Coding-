
# # Example: Simple adjacency list using dictionary (without weights)
# graph = {
#     0: [1, 2],
#     1: [0, 3],
#     2: [0, 4],
#     3: [1, 4, 5],
#     4: [2, 3, 5],
#     5: [3, 4, 6],
#     6: [5]
# }


# # Example: With weights using dictionary of lists of tuples
# graph = {
#     0: [(1, 1), (2, 1)],
#     1: [(0, 1), (3, 1)],
#     2: [(0, 1), (4, 1)],
#     3: [(1, 1), (4, 1), (5, 1)],
#     4: [(2, 1), (3, 1), (5, 1)],
#     5: [(3, 1), (4, 1), (6, 1)],
#     6: [(5, 1)]
# }


class edge:

    def __init__(self, source, dest, weight):
        self.source = source
        self.dest = dest
        self.weight = weight


graph = {0 : [edge(0, 1, 1), edge(0, 2, 1)],
         1 : [edge(1, 0, 1), edge(1, 3, 1)],
         2 : [edge(2, 0, 1), edge(2, 4, 1)],
         3 : [edge(3, 1, 1), edge(3, 4, 1), edge(3, 5, 1)],
         4 : [edge(4, 2, 1), edge(4, 3, 1), edge(4, 5, 1)],
         5 : [edge(5, 3, 1), edge(5, 4, 1), edge(5, 6, 1)],
         6 : [edge(6, 5, 1)]}


for node, edges in graph.items():
    print(f"{node}: {[ (e.dest, e.weight) for e in edges ]}")
