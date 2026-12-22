maze=[
    [0,0,1,0,0],
    [0,0,1,0,1],
    [1,0,0,0,0],
    [1,1,1,0,1],
    [0,0,0,0,0]
]
start=(0,0)
goal=(4,4)
queue=[start]
visited=[start]
rows=5
cols=5
parent={}
directions=[
    (-1,0),
    (1,0),
    (0,-1),
    (0,1)
]
while len(queue) > 0:
    current=queue.pop(0)
    if current==goal:
        break
    r,c=current
    for dr,dc in directions:
        nr=r+dr
        nc=c+dc
        if 0<=nr<rows and 0<=nc<cols:
            if maze[nr][nc]==0 and (nr,nc) not in visited:
                visited.append((nr,nc))
                queue.append((nr,nc))
                parent[(nr,nc)]=current
if goal in visited:
    path=[]
    current=goal
    while current!=start:
        path.append(current)
        current=parent[current]
    path.append(start)
    path.reverse()
    print("Shortest path:")
    print(path)
    print("path length:",len(path)-1)
else:
    print("No path found")
