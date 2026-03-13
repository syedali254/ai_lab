from collections import deque

def bfs(graph, start, goal):
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        node, path = queue.popleft()
        if node == goal:
            return path
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None

# Test
graph = {
    'A': ['B', 'C'], 'B': ['D'], 'C': ['D'], 'D': []
}
print(bfs(graph, 'A', 'D'))  # Output: ['A', 'B', 'D'] or ['A', 'C', 'D']



import heapq

def ucs(graph, start, goal):
    pq = [(0, start, [start])]  # (cost, node, path)
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)
        if node == goal:
            return path, cost
        if node not in visited:
            visited.add(node)
            for neighbor, weight in graph.get(node, []):
                if neighbor not in visited:
                    heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))
    return None, None

# Test graph with costs
graph_cost = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

path, cost = ucs(graph_cost, 'A', 'D')
print(path, cost)  # Output: ['A', 'B', 'D'] 3

x
y

