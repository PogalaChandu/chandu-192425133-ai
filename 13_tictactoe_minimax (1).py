WIN_LINES=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def win(b, p):
    return any(all(b[i]==p for i in line) for line in WIN_LINES)

def moves(b): return [i for i,v in enumerate(b) if v==' ']

def minimax(b, player):
    if win(b,'X'): return 1, None
    if win(b,'O'): return -1, None
    ms=moves(b)
    if not ms: return 0, None
    if player=='X':
        best=(-2,None)
        for m in ms:
            nb=b[:]; nb[m]='X'
            val,_=minimax(nb,'O')
            if val>best[0]: best=(val,m)
        return best
    else:
        best=(2,None)
        for m in ms:
            nb=b[:]; nb[m]='O'
            val,_=minimax(nb,'X')
            if val<best[0]: best=(val,m)
        return best

def show(b):
    for r in range(0,9,3):
        print(b[r:r+3])

if __name__=="__main__":
    b=[' ']*9
    turn='X'
    for _ in range(9):
        if turn=='X':
            _,m=minimax(b,'X')
            b[m]='X'
        else:
            # simple human-like: pick first free
            m=moves(b)[0]
            b[m]='O'
        show(b); print()
        if win(b,'X') or win(b,'O'): break
        turn='O' if turn=='X' else 'X'
    print("Winner:", "X" if win(b,'X') else "O" if win(b,'O') else "Draw")
