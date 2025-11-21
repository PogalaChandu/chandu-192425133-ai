import itertools, math
cities=['A','B','C','D']
dist={('A','B'):10,('A','C'):15,('A','D'):20,
      ('B','C'):35,('B','D'):25,('C','D'):30}
def d(a,b):
    if a==b: return 0
    return dist.get((a,b), dist.get((b,a), 1e9))
best=None; bestc=1e9
start='A'
for perm in itertools.permutations([c for c in cities if c!=start]):
    path=[start]+list(perm)+[start]
    cost=sum(d(path[i],path[i+1]) for i in range(len(path)-1))
    if cost<bestc: bestc, best = cost, path
print("Best:", best, "Cost:", bestc)
