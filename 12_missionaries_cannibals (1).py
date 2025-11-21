from collections import deque

def valid(m_left, c_left):
    m_right=3-m_left; c_right=3-c_left
    if m_left<0 or c_left<0 or m_right<0 or c_right<0: return False
    if (m_left and c_left>m_left) or (m_right and c_right>m_right): return False
    return True

def bfs():
    start=(3,3,1) # (M_left, C_left, boat_left?1:0)
    goal=(0,0,0)
    dq=deque([start])
    parent={start:None}
    moves=[(1,0),(2,0),(0,1),(0,2),(1,1)]
    while dq:
        m,c,b=dq.popleft()
        if (m,c,b)==goal:
            path=[]
            s=(m,c,b)
            while s is not None:
                path.append(s); s=parent[s]
            return list(reversed(path))
        for dm,dc in moves:
            if b==1: nm, nc, nb = m-dm, c-dc, 0
            else:    nm, nc, nb = m+dm, c+dc, 1
            if valid(nm, nc):
                ns=(nm,nc,nb)
                if ns not in parent:
                    parent[ns]=(m,c,b)
                    dq.append(ns)
    return None

if __name__=="__main__":
    p=bfs()
    print("Path:")
    for st in p: print(st)
