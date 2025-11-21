def dfs(graph, start, visited=None, order=None):
    if visited is None: visited=set()
    if order is None: order=[]
    visited.add(start); order.append(start)
    for nb in graph.get(start, []):
        if nb not in visited:
            dfs(graph, nb, visited, order)
    return order

if __name__=="__main__":
    g={'A':['B','C'],'B':['D','E'],'C':['F'],'D':[],'E':['F'],'F':[]}
    print("DFS from A:", dfs(g,'A'))
