import random
def conflicts(state):
    n=len(state); c=0
    for i in range(n):
        for j in range(i+1,n):
            if state[i]==state[j] or abs(state[i]-state[j])==abs(i-j):
                c+=1
    return c

def best_neighbor(state):
    n=len(state); best=state[:]; bestc=conflicts(state)
    for col in range(n):
        orig=state[col]
        for row in range(n):
            if row==orig: continue
            state[col]=row
            cc=conflicts(state)
            if cc<bestc:
                bestc=cc; best=state[:]
        state[col]=orig
    return best, bestc

def hill_climb(n=8, max_restarts=20):
    for _ in range(max_restarts):
        state=[random.randrange(n) for _ in range(n)]
        curc=conflicts(state)
        while True:
            nb, nc = best_neighbor(state)
            if nc<curc:
                state, curc = nb, nc
            else:
                break
        if curc==0: return state, curc, True
    return state, curc, False

if __name__=="__main__":
    s,c,ok=hill_climb(8, max_restarts=50)
    print("Final:", s, "cost", c, "solved?", ok)
