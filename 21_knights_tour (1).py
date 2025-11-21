N=5
moves=[(2,1),(1,2),(-1,2),(-2,1),(-2,-1),(-1,-2),(1,-2),(2,-1)]

def valid(x,y,board):
    return 0<=x<N and 0<=y<N and board[y][x]==-1

def solve(x=0,y=0):
    board=[[-1]*N for _ in range(N)]
    board[y][x]=0
    if not backtrack(x,y,1,board): return None
    return board

def backtrack(x,y,step,board):
    if step==N*N: return True
    for dx,dy in moves:
        nx,ny=x+dx,y+dy
        if valid(nx,ny,board):
            board[ny][nx]=step
            if backtrack(nx,ny,step+1,board): return True
            board[ny][nx]=-1
    return False

if __name__=="__main__":
    b=solve()
    if b:
        for row in b: print(' '.join(f"{v:2d}" for v in row))
    else:
        print("No tour found")
