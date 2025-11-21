from collections import deque

DIRS=[(1,0),(-1,0),(0,1),(0,-1)]

def bfs_dist(grid, start, target):
    R=len(grid); C=len(grid[0])
    q=deque([start]); dist={start:0}
    while q:
        i,j=q.popleft()
        if (i,j)==target: return dist[(i,j)]
        for di,dj in DIRS:
            ni,nj=i+di,j+dj
            if 0<=ni<R and 0<=nj<C and (ni,nj) not in dist:
                dist[(ni,nj)]=dist[(i,j)]+1; q.append((ni,nj))
    return 1e9

def plan(grid, start):
    dirty={(i,j) for i,row in enumerate(grid) for j,v in enumerate(row) if v==1}
    pos=start; total=0; path=[]
    while dirty:
        d, tgt = min((bfs_dist(grid,pos,t), t) for t in dirty)
        total+=d; path.append((pos,tgt,d))
        pos=tgt; dirty.remove(tgt)
    return total, path

if __name__=="__main__":
    grid=[[0,1,0,0],
          [0,0,1,0],
          [1,0,0,0]]
    start=(0,0)
    total, path = plan(grid, start)
    print("Total moves:", total)
    for step in path: print(step)
