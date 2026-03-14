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


def graph_DFS(graph : list, current : int, visited : list):
    print(current, end=" ")
    visited[current] = True
    for i in range(len(graph[current])):
        edge = graph[current][i]
        if (not visited[edge.dest]):
            graph_DFS(graph, edge.dest, visited)
    return   # Optional : ye return nahi bhi lagaayenge toh chalega(Python returns None implicitly if nothing is returned)



graph = create_graph()
visited = [False] * len(graph)

current = 0

graph_DFS(graph, current, visited)

