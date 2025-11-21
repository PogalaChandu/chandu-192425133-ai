from heapq import heappush, heappop
graph={
    'A':{'B':1,'C':4},
    'B':{'D':3,'E':5},
    'C':{'F':2},
    'D':{'F':1,'E':1},
    'E':{'F':2},
    'F':{}
}
# heuristic (straight-line guess): admissible simple map
h={'A':3,'B':2,'C':1,'D':1,'E':1,'F':0}

def astar(start, goal):
    pq=[]; heappush(pq,(h[start],0,start,None))
    seen={start:(0,None)}
    while pq:
        f,g,u,parent=heappop(pq)
        if u==goal:
            path=[]; cur=u
            while cur is not None:
                path.append(cur); cur=seen[cur][1]
            return list(reversed(path)), g
        for v,w in graph[u].items():
            ng=g+w
            if v not in seen or ng<seen[v][0]:
                seen[v]=(ng,u); heappush(pq,(ng+h[v],ng,v,u))
    return None,None

if __name__=="__main__":
    path,cost=astar('A','F')
    print("Path:", path, "Cost:", cost)
