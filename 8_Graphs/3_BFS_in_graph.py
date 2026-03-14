
class edge:

    def __init__(self, source, dest, weight):
        self.source = source
        self.dest = dest
        self.weight = weight


def create_graph():
    nodes = 7
    graph = []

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

    return graph


def  graph_BFS(graph):
    queue = list()
    visited = [False] * len(graph)
    queue.append(0)  # source = 0

    while (not len(queue) == 0):   # jab tak queue empty nahi hoo jaata 
        current = queue.pop(0)   

        if (not visited[current]):
            print(current, end=" ")
            visited[current] = True
            for i in range(len(graph[current])):
                edge = graph[current][i]
                queue.append(edge.dest)



graph = create_graph()

graph_BFS(graph)

