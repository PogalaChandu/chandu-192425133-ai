# Small tree with Max at root, then Chance, then Min leaves.
def expectiminimax(node, kind, tree):
    t = tree[node]
    if t['type']=='leaf':
        return t['value']
    if t['type']=='max':
        return max(expectiminimax(c,'chance',tree) for c in t['children'])
    if t['type']=='min':
        return min(expectiminimax(c,'chance',tree) for c in t['children'])
    if t['type']=='chance':
        return sum(p*expectiminimax(c,'min',tree) for c,p in t['children'])

if __name__=="__main__":
    # Node structure
    tree={
        'root': {'type':'max','children':['c1','c2']},
        'c1': {'type':'chance','children':[('m1',0.6),('m2',0.4)]},
        'c2': {'type':'chance','children':[('m3',0.5),('m4',0.5)]},
        'm1': {'type':'min','children':['l1','l2']},
        'm2': {'type':'min','children':['l3','l4']},
        'm3': {'type':'min','children':['l5','l6']},
        'm4': {'type':'min','children':['l7','l8']},
        'l1': {'type':'leaf','value':3},
        'l2': {'type':'leaf','value':7},
        'l3': {'type':'leaf','value':2},
        'l4': {'type':'leaf','value':6},
        'l5': {'type':'leaf','value':5},
        'l6': {'type':'leaf','value':1},
        'l7': {'type':'leaf','value':4},
        'l8': {'type':'leaf','value':9},
    }
    val=expectiminimax('root','max',tree)
    print("Expected value at root:", val)
