import random, math
tasks=list(range(6))
slots=list(range(3))  # 3 time slots
capacity=3  # capacity per slot

def cost(assign):
    # penalize slot overflow
    counts={s:0 for s in slots}
    for t,s in assign.items():
        counts[s]+=1
    over=sum(max(0,counts[s]-capacity) for s in slots)
    return over

def neighbor(assign):
    a=assign.copy()
    t=random.choice(tasks)
    a[t]=random.choice(slots)
    return a

def anneal():
    cur={t:random.choice(slots) for t in tasks}
    T=5.0
    best=cur; bestc=cost(cur)
    for k in range(2000):
        nxt=neighbor(cur)
        dc=cost(nxt)-cost(cur)
        if dc<=0 or random.random()<math.exp(-dc/max(T,1e-6)):
            cur=nxt
            c=cost(cur)
            if c<bestc: best, bestc = cur, c
        T*=0.995
    return best, bestc

if __name__=="__main__":
    best, c = anneal()
    print("Best schedule:", best, "cost:", c)
