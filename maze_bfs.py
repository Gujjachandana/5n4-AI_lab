from collections import deque
maze = [
    ['S','.','X','.','.'],
    ['.','.','X','.','X'],
    ['X','.','.','.','.'],
    ['X','X','X','.','X'],
    ['.','.','.','.','G'],
]
def shortest_path(maze):
    rows,col=len(maze),len(maze[0])
    start,goal=(0,0),(0,0)
    for r in range(rows):
        for c in range(col):
            if maze[r][c]=='S':
                start=(r,c)
            elif maze[r][c]=='G':
                goal=(r,c)
    queue=deque([(start,[start])])
    visited={start}
    directions=[(-1,0),(1,0),(0,-1),(0,1)]
    while queue:
        (r,c),path=queue.popleft()
        if(r,c)==goal:
            return path
        for dr,dc in directions:
            nr,nc=r+dr,c+dc
            if(0<=nr<rows and 0<=nc<col and 
                maze[nr][nc]!='X' and (nr,nc) not in visited):
                visited.add((nr,nc))
                queue.append(((nr,nc),path+[(nr,nc)]))
    return None
shortest_path =shortest_path(maze)
print("Shortest Path:", shortest_path)
print("Cost:", len(shortest_path) - 1)
