
def dls(graph, node, goal, limit, path):

    print(node, end=" ")

    if node == goal:
        return path + [node]

    if limit == 0:
        return None

    for child in graph[node]:

        if child not in path:
            result = dls(
                graph,
                child,
                goal,
                limit - 1,
                path + [node]
            )

            if result:
                return result

    return None


def ids(graph, start, goal, max_depth):

    for depth in range(max_depth + 1):

        print("\nDepth limit:", depth)
        result = dls(graph, start, goal, depth, [])

        if result:
            print("\nGoal found!")
            return result

    return None


graph = {
    'A': ['B', 'E'],
    'B': ['C', 'D'],
    'E': ['F', 'G'],
    'C': [],
    'D': [],
    'F': [],
    'G': []
}

start = 'A'
goal = 'G'

result = ids(graph, start, goal, 5)

print("\nPath:", result)
