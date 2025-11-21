# State: (monkey_pos, box_pos, has_banana?)
# positions: 'left','middle','right'
from collections import deque

positions = ['left','middle','right']
BANANA_POS='middle'

def actions(state):
    m,b,has = state
    if has: return []
    acts=[]
    # move monkey
    for p in positions:
        if p!=m: acts.append(('move_monkey', p))
    # push box if at same pos
    if m==b:
        for p in positions:
            if p!=b: acts.append(('push_box', p))
    # climb and grab if under banana and same as box
    if m==BANANA_POS and b==BANANA_POS:
        acts.append(('grab', None))
    return acts

def apply(state, act):
    m,b,has = state
    t, arg = act
    if t=='move_monkey':
        return (arg, b, has)
    if t=='push_box' and m==b:
        return (arg, arg, has)
    if t=='grab' and m==BANANA_POS and b==BANANA_POS:
        return (m,b,True)
    return state

def bfs():
    start=('left','right',False)
    goal=lambda s: s[2]==True
    dq=deque([start])
    parent={start:None}
    action_from={}
    while dq:
        s=dq.popleft()
        if goal(s):
            path=[]
            while s is not None:
                path.append((s, action_from.get(s)))
                s=parent[s]
            return list(reversed(path))
        for a in actions(s):
            ns=apply(s,a)
            if ns not in parent:
                parent[ns]=s
                action_from[ns]=a
                dq.append(ns)
    return None

if __name__=="__main__":
    path=bfs()
    for st,act in path:
        print("State:", st, "via", act)
