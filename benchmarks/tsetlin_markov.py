import numpy as np

def exact(depth, switch, high=.8, low=.2):
    if depth < 1 or not 0 < switch < 1 or not 0 < low < high < 1:
        raise ValueError("invalid parameters")
    n=2*depth
    P=np.zeros((2*n,2*n))
    for e in range(2):
        for s in range(n):
            a=int(s>=depth); p=high if a==e else low
            d=1 if a else -1
            for reward,pr in [(True,p),(False,1-p)]:
                ns=max(0,min(n-1,s+d*(1 if reward else -1)))
                for ne,pe in [(e,1-switch),(1-e,switch)]:
                    P[e*n+s,ne*n+ns]+=pr*pe
    A=P.T-np.eye(2*n); A[-1]=1
    b=np.zeros(2*n); b[-1]=1
    pi=np.linalg.solve(A,b).reshape(2,n)
    return float(high-(high-low)*(pi[0,depth:].sum()+pi[1,:depth].sum()))

if __name__=='__main__':
    for q in [.001,.01,.05,.1]:
        print(q,[round(exact(d,q),6) for d in [1,2,4,8,16,32]])
