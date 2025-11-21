colors=['R','G','B','Y']
graph={
    'A':['B','C'],
    'B':['A','C','D'],
    'C':['A','B','D'],
    'D':['B','C']
}
assign={}

def valid(node, col):
    return all(assign.get(nb)!=col for nb in graph[node])

def backtrack(nodes):
    if not nodes: return True
    v=nodes[0]
    for c in colors:
        if valid(v,c):
            assign[v]=c
            if backtrack(nodes[1:]): return True
            assign.pop(v)
    return False

if __name__=="__main__":
    nodes=list(graph.keys())
    ok=backtrack(nodes)
    print("Solution?", ok, assign)
