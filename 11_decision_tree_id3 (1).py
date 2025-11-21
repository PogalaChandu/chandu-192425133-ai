# Minimal ID3 implementation on a tiny dataset; shows rules and accuracy.
import math
from collections import Counter

def entropy(labels):
    n=len(labels); c=Counter(labels)
    return sum(-v/n*math.log2(v/n) for v in c.values())

def info_gain(rows, col, target_index):
    base=entropy([r[target_index] for r in rows])
    parts={}
    for r in rows:
        parts.setdefault(r[col], []).append(r)
    rem=0
    for k,rs in parts.items():
        rem += len(rs)/len(rows) * entropy([x[target_index] for x in rs])
    return base - rem

def id3(rows, cols, target_index):
    labels=[r[target_index] for r in rows]
    if len(set(labels))==1:
        return ('leaf', labels[0])
    if not cols:
        # majority
        return ('leaf', Counter(labels).most_common(1)[0][0])
    gains=[(info_gain(rows,c,target_index), c) for c in cols]
    gains.sort(reverse=True)
    best=gains[0][1]
    tree=('node', best, {})
    parts={}
    for r in rows:
        parts.setdefault(r[best], []).append(r)
    for v, rs in parts.items():
        subtree = id3(rs, [c for c in cols if c!=best], target_index)
        tree[2][v]=subtree
    return tree

def predict(tree, x):
    t=tree
    while t[0]=='node':
        c=t[1]; v=x[c]
        t=t[2].get(v, ('leaf', None))
    return t[1]

def print_tree(t, names, indent=''):
    if t[0]=='leaf':
        print(indent+"->", t[1]); return
    print(indent+f"[{names[t[1]]}]")
    for v,sub in t[2].items():
        print(indent+f"  = {v}:")
        print_tree(sub, names, indent+'    ')

if __name__=="__main__":
    # Tiny weather-like dataset: outlook, temp, humid, windy -> play
    names=['outlook','temp','humid','windy','play']
    data=[
        ['sunny','hot','high','false','no'],
        ['sunny','hot','high','true','no'],
        ['overcast','hot','high','false','yes'],
        ['rain','mild','high','false','yes'],
        ['rain','cool','normal','false','yes'],
        ['rain','cool','normal','true','no'],
        ['overcast','cool','normal','true','yes'],
        ['sunny','mild','high','false','no'],
        ['sunny','cool','normal','false','yes'],
        ['rain','mild','normal','false','yes'],
    ]
    target=4
    cols=list(range(0,target))
    tree=id3(data, cols, target)
    print_tree(tree, names)
    # accuracy on same data (demo)
    correct=sum(1 for r in data if predict(tree, r)==r[target])
    print("Accuracy:", correct, "/", len(data))
