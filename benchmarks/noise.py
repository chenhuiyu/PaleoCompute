"""Synthetic paired-key recall; not an agent-memory benchmark."""
import json
import numpy as np
from paleocompute.sdm import SparseDistributedMemory

def run(seed=0, count=100):
    rng = np.random.default_rng(seed)
    d = 128
    keys = rng.integers(0, 2, (count, d), dtype=np.uint8)
    values = rng.integers(0, 2, (count, d), dtype=np.uint8)
    memory = SparseDistributedMemory(seed=seed)
    for k, v in zip(keys, values):
        memory.write(k, v)
    rows = []
    for noise in (0, .05, .1, .2, .3):
        scores = {"sdm": [], "nearest_neighbor": []}
        misses = 0
        for k, v in zip(keys, values):
            q = k.copy()
            q[rng.choice(d, round(d * noise), replace=False)] ^= 1
            pred = memory.read(q)
            misses += pred is None
            scores["sdm"].append(0.0 if pred is None else float(np.mean(pred == v)))
            nn = values[np.argmin(np.count_nonzero(keys != q, axis=1))]
            scores["nearest_neighbor"].append(float(np.mean(nn == v)))
        rows.append({"noise": noise, "sdm_misses": misses, **{k: float(np.mean(v)) for k,v in scores.items()}})
    return {"seed": seed, "count": count, "metric": "mean bit accuracy; misses scored zero", "rows": rows}

if __name__ == "__main__":
    print(json.dumps([run(seed) for seed in range(3)], indent=2))
