from heapq import nlargest

graph={
    'S':['A','B'],
    'A':['C','D'],
    'B':['E','F'],
    'C':['G'],
    'D':['G'],
    'E':['G'],
    'F':['G'],
    'G':[]
}
h={'S':4,'A':3,'B':2,'C':1,'D':1,'E':1,'F':1,'G':0}

def beam_search(start, goal, k=2):
    frontier=[( -h[start], [start])]
    while frontier:
        # expand all in frontier, keep top-k by heuristic (lower h -> higher priority)
        candidates=[]
        for _,path in frontier:
            u=path[-1]
            if u==goal: return path
            for v in graph.get(u, []):
                candidates.append((-h[v], path+[v]))
        frontier = nlargest(k, candidates, key=lambda x: x[0])
    return None

def bfs(start, goal):
    from collections import deque
    dq=deque([[start]]); seen={start}
    while dq:
        p=dq.popleft()
        u=p[-1]
        if u==goal: return p
        for v in graph.get(u, []):
            if v not in seen:
                seen.add(v); dq.append(p+[v])
    return None

if __name__=="__main__":
    print("Beam (k=2):", beam_search('S','G',2))
    print("BFS:", bfs('S','G'))
