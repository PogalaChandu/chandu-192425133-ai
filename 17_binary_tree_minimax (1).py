# A small perfect binary tree with 4 leaves, maximizing at root
def minimax(node, depth, maximizing, tree):
    if depth==0: return tree[node]
    left=node*2; right=node*2+1
    if maximizing:
        return max(minimax(left,depth-1,False,tree),
                   minimax(right,depth-1,False,tree))
    else:
        return min(minimax(left,depth-1,True,tree),
                   minimax(right,depth-1,True,tree))

if __name__=="__main__":
    # Full binary tree stored as dict: leaf values at depth 2
    # nodes: 1 root, 2/3 children, 4..7 leaves.
    tree = {4:3, 5:12, 6:8, 7:2}
    # For internal nodes we compute via minimax
    val = minimax(1, 2, True, tree)
    print("Best root value:", val, "(choose branch leading to", val,")")
