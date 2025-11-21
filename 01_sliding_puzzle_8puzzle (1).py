# 8-puzzle solver (A* with Manhattan distance). Simple and small.
# Goal state: 1 2 3 / 4 5 6 / 7 8 0  (0 = blank)
from heapq import heappush, heappop

GOAL = (1,2,3,4,5,6,7,8,0)
moves = {0:[1,3],1:[0,2,4],2:[1,5],3:[0,4,6],4:[1,3,5,7],5:[2,4,8],6:[3,7],7:[4,6,8],8:[5,7]}

def manhattan(s):
    d=0
    for i,v in enumerate(s):
        if v==0: continue
        gi = (v-1)//3; gj=(v-1)%3
        i0 = i//3; j0=i%3
        d += abs(gi-i0)+abs(gj-j0)
    return d

def neighbors(s):
    z = s.index(0)
    for nz in moves[z]:
        lst = list(s)
        lst[z], lst[nz] = lst[nz], lst[z]
        yield tuple(lst)

def astar(start):
    pq=[]; heappush(pq, (manhattan(start), 0, start, None))
    seen={start:(0,None)}
    while pq:
        f,g,s,parent=heappop(pq)
        if s==GOAL:
            path=[]
            cur=s
            while cur is not None:
                path.append(cur)
                cur = seen[cur][1]
            return list(reversed(path))
        for nb in neighbors(s):
            ng = g+1
            if nb not in seen or ng<seen[nb][0]:
                seen[nb]=(ng, s)
                heappush(pq, (ng+manhattan(nb), ng, nb, s))
    return None

if __name__=="__main__":
    start = (1,2,3,4,0,6,7,5,8)  # simple solvable start
    path = astar(start)
    print("Moves:", len(path)-1 if path else "No solution")
    for i,s in enumerate(path or []):
        print(f"Step {i}:")
        for r in range(0,9,3):
            print(s[r:r+3])
