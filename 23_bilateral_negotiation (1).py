# Two agents negotiate over 100 units, alternating offers with discounting.
def negotiate(deltaA=0.95, deltaB=0.95, max_rounds=10):
    total=100
    # utility: discounted amount they receive in their favor
    # simple strategy: proposer asks for share S that makes responder indifferent next round
    offers=[]
    for r in range(1, max_rounds+1):
        if r%2==1:  # A proposes
            # Offer x to A, (total-x) to B, B compares (total-x) vs next round deltaB * something
            x = total * (1 - deltaB)  # simple heuristic
            A, B = x, total-x
            offers.append(("A", A, B))
            # accept if B >= deltaB * (expected next B)
            if B >= deltaB * (total * (1 - deltaA)):
                return ("Agreement", r, A, B, offers)
        else:      # B proposes
            y = total * (1 - deltaA)
            A, B = total-y, y
            offers.append(("B", A, B))
            if A >= deltaA * (total * (1 - deltaB)):
                return ("Agreement", r, A, B, offers)
    return ("No agreement", max_rounds, None, None, offers)

if __name__=="__main__":
    res=negotiate(0.96,0.9, max_rounds=12)
    print(res)
