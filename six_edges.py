"""Check the six-edge case distinctions in Section 5.
Every unlabelled graph with no isolated vertices occurs among the outputs:
starting with an arbitrary edge ordering, number vertices on first use.
"""
from itertools import combinations
from collections import Counter,defaultdict
def extend(G):
    n=1+max((i for e in G for i in e),default=-1)
    for i,j in combinations(range(n+1),2):
        if (i,j) not in G:yield G|{(i,j)}
    yield G|{(n,n+1)}
def deg(T):
    return tuple(sorted(Counter(v for e in T for v in e).items()))
def kind(T):
    return {(1,1,1,3):'star',(2,2,2):'triangle',(1,1,2,2):'path',
        (1,1,1,1,2):'wedge',(1,1,1,1,1,1):'match'}[tuple(sorted(x[1] for x in deg(T)))]
def verify(F):
    groups=defaultdict(list)
    for x in combinations(F,3):
        T=frozenset(x)
        if kind(T)!='star' and kind(F-T)!='star':groups[deg(T)].append(T)
    if not groups:return 'empty'
    score={'triangle':0,'path':1,'wedge':2,'match':3}
    first=min((kind(ts[0]) for ts in groups.values()),key=score.get)
    for ts in groups.values():
        if kind(ts[0])!=first:continue
        assert len(ts)==len(groups[deg(F-ts[0])])
        if first=='path':
            assert len(ts)<=2
            if len(ts)==2:
                assert len(ts[0]&ts[1])==1
                assert len(deg(ts[0]^ts[1]))==4
        else:assert len(ts)==1
        if len(ts)==1:assert deg(ts[0])!=deg(F-ts[0])
        if first=='match':assert len(deg(F))==12
    return first
graphs={frozenset()}
for m in range(1,7):
    graphs={h for g in graphs for h in extend(g)}
    print("edges",m,"representatives (repeats allowed)",len(graphs))
print(Counter(verify(f) for f in graphs))

