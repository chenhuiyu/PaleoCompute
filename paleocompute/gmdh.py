"""Validation-selected polynomial network, inspired by GMDH."""
import numpy as np
from itertools import combinations

def features(a,b):
    return np.column_stack([np.ones(len(a)),a,b,a*a,b*b,a*b])

class GMDH:
    def __init__(self,width=6,depth=4):
        self.width,self.depth=width,depth
    def fit(self,X,y,Xv,yv):
        X,Xv=np.asarray(X,float),np.asarray(Xv,float)
        self.layers=[]
        best=float("inf")
        for _ in range(self.depth):
            candidates=[]
            for i,j in combinations(range(X.shape[1]),2):
                a=features(X[:,i],X[:,j])
                w=np.linalg.lstsq(a,y,rcond=None)[0]
                p=features(Xv[:,i],Xv[:,j])@w
                candidates.append((float(np.mean((p-yv)**2)),i,j,w,a@w,p))
            if not candidates: break
            candidates.sort(key=lambda c:c[0])
            if candidates[0][0]>=best: break
            best=candidates[0][0]
            selected=candidates[:self.width]
            self.layers.append([(c[1],c[2],c[3]) for c in selected])
            X=np.column_stack([c[4] for c in selected])
            Xv=np.column_stack([c[5] for c in selected])
        if not self.layers: raise ValueError("need at least two features")
        return self
    def predict(self,X):
        X=np.asarray(X,float)
        for layer in self.layers:
            X=np.column_stack([features(X[:,i],X[:,j])@w for i,j,w in layer])
        return X[:,0]
