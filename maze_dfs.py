maze = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0],
]

rows, cols = len(maze), len(maze[0])
graph = {}

for r in range(rows):
  for c in range(cols):
    if maze[r][c] == 0:
      neighbors = []
      for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == 0:
          neighbors.append((nr, nc))
      graph[(r, c)] = neighbors
def dfs_path(graph, start, goal):
  stack = [(start, [start])]
  visited = set()

  while stack:
    node, path = stack.pop()

    if node == goal:
      return path

    if node not in visited:
      visited.add(node)
      # Push neighbors in reverse so Up, Down, Left, Right is popped first
      for neighbor in reversed(graph[node]):
        if neighbor not in visited:
          stack.append((neighbor, path + [neighbor]))

  return None


path = dfs_path(graph, (0, 0), (4, 4))
print("Path found:", path)
print("Cost: ", len(path)-1)

