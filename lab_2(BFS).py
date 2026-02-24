def bfs(graph, start):
    queue = [[start]]
    visited = set() 
    while queue:
        path = queue.pop(0)
        node = path[-1]  
        if node not in visited:
            visited.add(node)  
            if node == goal:
                return path 
            for neighbor in graph[node]:
                new_path = list(path)    
                new_path.append(neighbor)  
                queue.append(new_path)

    return None 
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}
start = 'A'
goal = 'F'
result = bfs(graph, start)
if result:
    print(f"Path from {start} to {goal}: {' -> '.join(result)}")
else:
    print(f"No path found from {start} to {goal}")