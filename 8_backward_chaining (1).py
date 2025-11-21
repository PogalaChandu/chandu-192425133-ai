KB = [
    (('mammal', 'A'), ('vertebrate', 'A')),
    (('vertebrate','A'), ('animal','A')),
    (('vertebrate','A'), ('flying','A'), ('bird','A'))  # body -> head (last literal is head)
]
FACTS = {('vertebrate','duck'), ('flying','duck'), ('mammal','cat')}

def unify(x, y, subst):
    if x==y: return subst
    if isinstance(x,str) and x.isupper(): # variable
        return unify_var(x, y, subst)
    if isinstance(y,str) and y.isupper():
        return unify_var(y, x, subst)
    return None

def unify_var(var, val, subst):
    if var in subst: return unify(subst[var], val, subst)
    if (isinstance(val,str) and val in subst and subst[val]==var): return None
    subst = subst.copy(); subst[var]=val; return subst

def substitute(atom, subst):
    pred, arg = atom
    if isinstance(arg,str) and arg in subst: arg = subst[arg]
    return (pred,arg)

def bc(goal, facts, kb, theta=None, depth=0, seen=set()):
    if theta is None: theta={}
    # check facts
    for f in facts:
        s = unify(goal, f, theta.copy())
        if s is not None:
            yield s
    # apply rules
    for rule in kb:
        *body, head = rule
        s = unify(goal, head, theta.copy())
        if s is not None:
            # prove body
            def prove_all(goals, subst):
                if not goals:
                    yield subst
                    return
                first, *rest = goals
                first = substitute(first, subst)
                for s2 in bc(first, facts, kb, subst.copy(), depth+1):
                    yield from prove_all(rest, s2.copy())
            yield from prove_all(list(body), s.copy())

if __name__=="__main__":
    q = ('bird','duck')
    res = list(bc(q, FACTS, KB))
    print("Can derive", q, "?", bool(res))
    print("Substitutions:", res)
    q2=('animal','cat')
    print("animal(cat)?", bool(list(bc(q2, FACTS, KB))))
