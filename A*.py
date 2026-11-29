
import heapq

def astar(graph, heuristic, start, goal):

    pq = [(heuristic[start], 0, start)]
    visited = {}
    parent = {}

    while pq:

        f, g, node = heapq.heappop(pq)

        if node in visited and visited[node] <= g:
            continue

        visited[node] = g

        print("Visiting:", node, "f =", f)

        if node == goal:

            path = []
            current = goal

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            print("Path:", path)
            print("Total Cost:", g)
            return

        for neighbor, cost in graph[node]:

            new_g = g + cost
            new_f = new_g + heuristic[neighbor]

            if neighbor not in visited or new_g < visited[neighbor]:
                parent[neighbor] = node

                heapq.heappush(
                    pq, (new_f, new_g, neighbor)
                )

    print("No solution found")


graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('E', 1)],
    'D': [('G', 5)],
    'E': [('G', 3)],
    'G': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 4,
    'E': 2,
    'G': 0
}

astar(graph, heuristic, 'A', 'G')
