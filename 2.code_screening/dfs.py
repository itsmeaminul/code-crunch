# DFS using stack
def dfs(graph, start):
    visited = set()
    stack = [start]
    result = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            # add neighbors in reverse to maintain DFS
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)
    return result


# # dfs using Recursion
# def dfs(graph, node, visited=None, result=None):
#     if visited is None:
#         visited = set()
#     if result is None:
#         result = []
    
#     if node in visited:
#         return result
    
#     visited.add(node)
#     result.append(node)

#     for neighbor in graph[node]:
#         dfs(graph, neighbor, visited, result)
    
#     return result



    

# Test
graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'E'],
    'D': ['A', 'E', 'B'],
    'E': ['C', 'D']
}

print(dfs(graph, 'A'))  # output: ['A', 'B', 'C', 'E', 'D']