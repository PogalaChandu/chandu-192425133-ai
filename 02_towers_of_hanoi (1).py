def hanoi(n, src='A', aux='B', dst='C', moves=None):
    if moves is None: moves=[]
    if n==1:
        moves.append((src,dst))
    else:
        hanoi(n-1, src, dst, aux, moves)
        moves.append((src,dst))
        hanoi(n-1, aux, src, dst, moves)
    return moves

if __name__=="__main__":
    n=3
    mv=hanoi(n)
    print(f"Moves for {n} disks:", len(mv))
    for i,(a,b) in enumerate(mv,1):
        print(i, f"{a}->{b}")
