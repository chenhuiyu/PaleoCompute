import random, json
def weights(patterns):
    n=len(patterns[0])
    return [[sum(p[i]*p[j] for p in patterns) if i!=j else 0 for j in range(n)] for i in range(n)]
def energy(w,s):
    return -sum(w[i][j]*s[i]*s[j] for i in range(len(s)) for j in range(len(s)))/2
def recall(w,s,sweeps=10):
    s=list(s); trace=[energy(w,s)]
    for _ in range(sweeps):
        old=s[:]
        for i in range(len(s)):
            h=sum(a*b for a,b in zip(w[i],s))
            if h: s[i]=1 if h>0 else -1
            trace.append(energy(w,s))
        if s==old: break
    return s,trace
def experiment():
    rng=random.Random(42); rows=[]
    for count in (1,4,8):
        patterns=[[rng.choice((-1,1)) for _ in range(32)] for _ in range(count)]
        w=weights(patterns)
        for flips in (0,4,8,12):
            hits=0
            for _ in range(40):
                p=rng.choice(patterns); q=p[:]
                for i in rng.sample(range(32),flips): q[i]*=-1
                s,e=recall(w,q)
                assert all(a>=b for a,b in zip(e,e[1:]))
                hits+=s==p
            rows.append(dict(patterns=count,flips=flips,trials=40,exact_hits=hits))
    return rows
if __name__=='__main__': print(json.dumps(experiment(),indent=2))
