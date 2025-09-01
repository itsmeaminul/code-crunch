from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []


    while queue:
        # print(queue)
        node = queue.popleft()
        # print(node)
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return result

# Test
graph = {
    'A': ['B','D'],
    'B': ['A','C','D'],
    'C': ['B','E'],
    'D': ['A','B','E'],
    'E': ['C','D']
}
print(bfs(graph, 'A'))  # Output: ['A', 'B', 'D', 'C', 'E']