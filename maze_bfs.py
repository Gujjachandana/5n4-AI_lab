from collections import deque

# --- STEP 0: Create the Grid ---
maze = [
    ['S','.','X','.','.'],
    ['.','.','X','.','X'],
    ['X','.','.','.','.'],
    ['X','X','X','.','X'],
    ['.','.','.','.','G'],
]

def find_shortest_path(maze):
    rows, cols = len(maze), len(maze[0])
    start, goal = None, None
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 'S':
                start = (r, c)
            elif maze[r][c] == 'G':
                goal = (r, c)
      
    queue = deque([(start, [start])])
    visited = {start}
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        (r, c), path = queue.popleft()

        if (r, c) == goal:
            return path

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if (0 <= nr < rows and 0 <= nc < cols and 
                maze[nr][nc] != 'X' and (nr, nc) not in visited):
                
                visited.add((nr, nc))
                queue.append(((nr, nc), path + [(nr, nc)]))

    return None  

shortest_path = find_shortest_path(maze)
print("Shortest Path:", shortest_path)
print("Total Steps:", len(shortest_path) - 1)
