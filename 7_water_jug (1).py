# Jugs: (x,y) capacities: (4,3). Target: 2 in 4-gal jug.
from collections import deque

CAP=(4,3)
def nexts(s):
    x,y=s
    out=set()
    # fill
    out.add((CAP[0], y))
    out.add((x, CAP[1]))
    # empty
    out.add((0,y)); out.add((x,0))
    # pour x->y
    t=min(x, CAP[1]-y)
    out.add((x-t, y+t))
    # pour y->x
    t=min(y, CAP[0]-x)
    out.add((x+t, y-t))
    return out

def bfs():
    start=(0,0)
    goal=lambda s: s[0]==2
    dq=deque([start])
    parent={start:None}
    while dq:
        s=dq.popleft()
        if goal(s):
            path=[]
            while s is not None:
                path.append(s)
                s=parent[s]
            return list(reversed(path))
        for ns in nexts(s):
            if ns not in parent:
                parent[ns]=s
                dq.append(ns)
    return None

if __name__=="__main__":
    p=bfs()
    print("Path:")
    for st in p: print(st)
