"""Two-action linear learning automaton."""
class Tsetlin:
    def __init__(self, depth=5):
        if depth < 1: raise ValueError("depth must be positive")
        self.depth = depth
        self.state = depth
    def action(self):
        return int(self.state > self.depth)
    def update(self, reward):
        direction = 1 if self.action() else -1
        self.state = max(1, min(2*self.depth, self.state + direction*(1 if reward else -1)))
