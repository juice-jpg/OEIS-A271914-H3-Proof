#!/usr/bin/env python3
"""Read-only checks for the H3 proof; no third-party dependencies, no files.
Run: python3 -B check_h3.py
These finite tests supplement, but do not replace, the all-n proof.
"""
from itertools import combinations
from collections import Counter
from math import comb
if not __debug__:
    raise SystemExit("Do not use Python -O. The checks rely on assertions.")

# Column masks: A=1, B=2, C=4; X=AB=3, Z=BC=6.
A,B,C,X,Z=1,2,4,3,6
DOUBLE=(X,Z)
def bad(p,q,r):
    # Absolute geometric definition, with collinear triples discarded first.
    u,v=q[0]-p[0],q[1]-p[1]
    s,t=r[0]-p[0],r[1]-p[1]
    if u*t==v*s: return False
    x,y,z=u*u+v*v,s*s+t*t,(u-s)**2+(v-t)**2
    return x==y or y==z or z==x

def check_constructions():
    checked=0
    for n in list(range(5,30))+[38,49,72,101]:
        right=n-1
        P=[(0,0),(0,1)]
        if n%2==0: P.extend([(right,0),(right,1)])
        P.extend((j,2) for j in range(1,n-1+n%2))
        assert len(P)==len(set(P))==2*(n//2)+2
        assert all(0<=x<n and 0<=y<3 for x,y in P)
        assert not any(bad(*tri) for tri in combinations(P,3)),n
        checked+=comb(len(P),3)
    print("construction tests: 29 sizes,",checked,"triples")

def extend_masks(n):
    """Every forbidden triple spans at least two columns.
    For each final column x and earlier-column subset M, store the
    bitset of column masks that, when appended, would finish this triple.
    State used later is the union of all occupied point bits, 3 per column.
    """
    req=[{} for _ in range(n)]
    for tri in combinations(range(3*n),3):
        pts=[divmod(pt,3) for pt in tri]
        if not bad(*pts): continue
        x=tri[-1]//3
        bm=sum(1<<pt for pt in tri)
        tail=bm>>(3*x); earlier=bm&((1<<(3*x))-1)
        forbid=sum(1<<m for m in range(8) if m&tail==tail)
        req[x][earlier]=req[x].get(earlier,0)|forbid
    return req

def brute(n=10):
    req=extend_masks(n)
    # No theorem or conjectured maximum is used to prune this enumeration.
    words=[0]
    out=[]
    for x in range(n):
        nxt=[]; bit=3*x
        items=list(req[x].items())
        for word in words:
            free=255
            for earlier,forbid in items:
                if word&earlier==earlier: free&=~forbid
            while free:
                pos=free&-free;free^=pos
                nxt.append(word|((pos.bit_length()-1)<<bit))
        words=nxt
        count=Counter(w.bit_count() for w in words)
        b=max(count);out.append(b)
        print("n=%2d  valid=%7d  maximum=%2d  maximizers=%d"%(x+1,len(words),b,count[b]))
        if x+1>=5: assert b==2*((x+1)//2)+2
        if 3<=x+1<=9: yield x+1,words
    assert out==[3,4,4,5,6,8,8,10,10,12][:n]

def local_checks():
    # A legal subword need not start or end at a grid boundary.
    # Only interior columns with both neighbors in the window are tested.
    satcount=Counter(); tallies=Counter()
    for n,ws in brute():
        for w in ws:
            L=[w>>(3*i)&7 for i in range(n)]
            if any(c&5==5 for c in L): continue
            if n==3:
                if L[1] in DOUBLE: assert 0 in (L[0],L[2])
                if L[0] in DOUBLE and L[2] in DOUBLE: assert not L[1]
            if n==4 and L[1] in DOUBLE and L[3] in DOUBLE:
                assert L[0]==L[2]==0
            if n==5: assert not all(L[k] in DOUBLE for k in (0,2,4))
            sat=True
            for i in range(1,n-1):
                a,b,c=L[i-1:i+2]
                if b in DOUBLE and (a==0)+(c==0)!=1:sat=False
                if b==0 and (a in DOUBLE)+(c in DOUBLE)!=1:sat=False
            if not sat: continue
            satcount[n]+=1
            if n==4 and L[:2]==[X,C]:
                tallies["extension"]+=1
                assert L[2]==C and not (L[3]&(A|B))
            if n==5 and L[:2]==[X,C]:
                tallies["first 3"]+=1
                assert L[1:4]==[C,C,C]
            # Center e can be 2,3, or >=4 columns from each end.
            # Retain a radius-four window, truncating at true boundaries.
            # Radius four, not three: a vacant column at distance three
            # can require a matching double at distance four.
            for e in range(2,n-2):
                r=n-1-e
                if e>4 or r>4 or L[e]!=0: continue
                if e<4 and (L[0] not in DOUBLE or L[1]==0): continue
                if r<4 and (L[-1] not in DOUBLE or L[-2]==0): continue
                tallies["blank %d/%d"%(e,r)]+=1
                assert (L[e-2]|L[e+2])&(A|B),L
    assert tallies["extension"] and tallies["first 3"] and tallies["blank 4/4"]
    print("locally saturated windows:",dict(satcount))
    print("lemma tests:",dict(tallies))

if __name__=="__main__":
    check_constructions()
    local_checks()
    print("PASS. Finite tests only. See the proof for arbitrary n.")
