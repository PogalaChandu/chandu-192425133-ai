N=8
sol=[]

def safe(queens, r, c):
    for rc, cc in enumerate(queens):
        if cc==c or abs(rc-r)==abs(cc-c):
            return False
    return True

def solve(r=0, queens=None):
    if queens is None: queens=[]
    if r==N:
        sol.append(queens[:]); return True
    for c in range(N):
        if safe(queens, r, c):
            queens.append(c)
            solve(r+1, queens)
            queens.pop()
    return False

if __name__=="__main__":
    solve()
    print(f"Solutions: {len(sol)} (showing first)")
    if sol:
        board=[['.' for _ in range(N)] for _ in range(N)]
        for r,c in enumerate(sol[0]):
            board[r][c]='Q'
        for row in board:
            print(' '.join(row))
