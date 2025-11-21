import heapq
graph={
    'A':{'B':2,'C':5},
    'B':{'C':1,'D':4},
    'C':{'D':1},
    'D':{}
}

def ucs(start, goal):
    pq=[]; heapq.heappush(pq,(0,start))
    dist={start:0}; parent={start:None}
    while pq:
        g,u=heapq.heappop(pq)
        if u==goal: break
        for v,w in graph[u].items():
            ng=g+w
            if v not in dist or ng<dist[v]:
                dist[v]=ng; parent[v]=u; heapq.heappush(pq,(ng,v))
    if goal not in dist: return None,None
    path=[]; cur=goal
    while cur is not None: path.append(cur); cur=parent[cur]
    return list(reversed(path)), dist[goal]

def dijkstra(start):
    pq=[]; heapq.heappush(pq,(0,start))
    dist={start:0}; parent={start:None}
    while pq:
        g,u=heapq.heappop(pq)
        if g>dist[u]: continue
        for v,w in graph[u].items():
            ng=g+w
            if v not in dist or ng<dist[v]:
                dist[v]=ng; parent[v]=u; heapq.heappush(pq,(ng,v))
    return dist,parent

if __name__=="__main__":
    path,c=ucs('A','D')
    print("UCS path:", path, "cost:", c)
    dist,_=dijkstra('A')
    print("Dijkstra distance to D:", dist.get('D'))
