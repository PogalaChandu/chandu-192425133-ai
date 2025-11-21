# Very small 4x4 checkers-like game to demonstrate minimax+alpha-beta.
# 'r' moves down, 'b' moves up, simple captures, no kings, terminal when no moves.
import math

N=4
def initial():
    # rows 0..3
    # r at top two rows on dark squares, b at bottom two rows
    board=[['.' for _ in range(N)] for _ in range(N)]
    for i in range(2):
        for j in range(N):
            if (i+j)%2==1: board[i][j]='r'
    for i in range(2,4):
        for j in range(N):
            if (i+j)%2==1: board[i][j]='b'
    return board

def clone(b): return [row[:] for row in b]

def moves(board, player):
    dirs = [(1,-1),(1,1)] if player=='r' else [(-1,-1),(-1,1)]
    res=[]
    # captures first
    for i in range(N):
        for j in range(N):
            if board[i][j]==player:
                for di,dj in dirs:
                    ci, cj = i+di, j+dj
                    li, lj = i+2*di, j+2*dj
                    if 0<=ci<N and 0<=cj<N and 0<=li<N and 0<=lj<N:
                        if board[ci][cj] in (('b' if player=='r' else 'r')) and board[li][lj]=='.':
                            nb=clone(board)
                            nb[i][j]='.'; nb[ci][cj]='.'; nb[li][lj]=player
                            res.append(nb)
    if res: return res
    # normal moves
    for i in range(N):
        for j in range(N):
            if board[i][j]==player:
                for di,dj in dirs:
                    ni, nj = i+di, j+dj
                    if 0<=ni<N and 0<=nj<N and board[ni][nj]=='.':
                        nb=clone(board); nb[i][j]='.'; nb[ni][nj]=player; res.append(nb)
    return res

def score(board):
    flat=sum(1 if c=='r' else -1 if c=='b' else 0 for row in board for c in row)
    return flat

def alphabeta(board, depth, alpha, beta, player):
    opp = 'b' if player=='r' else 'r'
    ms = moves(board, player)
    if depth==0 or not ms:
        return score(board), board
    best=None
    if player=='r':
        v=-math.inf
        for m in ms:
            val,_=alphabeta(m, depth-1, alpha, beta, opp)
            if val>v: v, best = val, m
            alpha=max(alpha, v)
            if beta<=alpha: break
        return v, best
    else:
        v=math.inf
        for m in ms:
            val,_=alphabeta(m, depth-1, alpha, beta, opp)
            if val<v: v, best = val, m
            beta=min(beta, v)
            if beta<=alpha: break
        return v, best

def show(b):
    for r in b: print(' '.join(r))
    print()

if __name__=="__main__":
    b=initial()
    show(b)
    player='r'
    for turn in range(40):
        ms=moves(b, player)
        if not ms:
            print("Winner:", 'b' if player=='r' else 'r')
            break
        _,b = alphabeta(b, 4, -1e9, 1e9, player)
        print(f"After {player} move:")
        show(b)
        player = 'b' if player=='r' else 'r'
