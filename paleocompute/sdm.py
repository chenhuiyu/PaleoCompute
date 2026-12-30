"""Binary sparse distributed memory with fixed Hamming-radius addressing."""
import numpy as np

class SparseDistributedMemory:
    def __init__(self, dimension=128, locations=4096, radius=48, seed=0):
        if dimension < 1 or locations < 1 or not 0 <= radius <= dimension:
            raise ValueError("invalid memory configuration")
        self.dimension = dimension
        self.radius = radius
        self.addresses = np.random.default_rng(seed).integers(0, 2, (locations, dimension), dtype=np.uint8)
        self.counters = np.zeros((locations, dimension), dtype=np.int64)

    def _bits(self, x):
        x = np.asarray(x)
        if x.shape != (self.dimension,) or not np.all((x == 0) | (x == 1)):
            raise ValueError("expected a binary vector of configured dimension")
        return x.astype(np.uint8)

    def active(self, address):
        return np.flatnonzero(np.count_nonzero(self.addresses != self._bits(address), axis=1) <= self.radius)

    def write(self, address, value):
        bits = self._bits(value).astype(np.int64)
        idx = self.active(address)
        self.counters[idx] += 2 * bits - 1
        return len(idx)

    def read(self, address):
        idx = self.active(address)
        if not len(idx):
            return None
        votes = self.counters[idx].sum(axis=0)
        return (votes > 0).astype(np.uint8)
