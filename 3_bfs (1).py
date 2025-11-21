from collections import deque
def bfs(graph, start):
    visited=set([start]); order=[]
    dq=deque([start])
    while dq:
        v=dq.popleft()
        order.append(v)
        for nb in graph.get(v, []):
            if nb not in visited:
                visited.add(nb); dq.append(nb)
    return order

if __name__=="__main__":
    g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':['F'],'F':[]}
    print("BFS from A:", bfs(g,'A'))
